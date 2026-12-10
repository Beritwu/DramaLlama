from __future__ import annotations

import io
import re
import time
from pathlib import Path

import httpx
import numpy as np
import soundfile as sf

from ..audio import sha256_text, write_mono
from ..models import (
    ReferenceRequest,
    ReferenceResult,
    StemRenderRequest,
    StemRenderResult,
    Take,
)
from ..settings import resolve_fish
from .base import (
    BaseEngine,
    CancelCheck,
    EngineInfo,
    EngineNotAvailable,
    ProgressCallback,
    UnsupportedOperation,
)


def _slug(value: str, limit: int = 48) -> str:
    text = re.sub(r"[^a-zA-Z0-9]+", "_", value).strip("_").lower()
    return text[:limit] or "stem"


class FishEngine(BaseEngine):
    """Fish Audio Drama 3 through an OpenAI-compatible speech endpoint.

    ``POST {base}/audio/speech`` returns a WAV per request; reference cloning
    uploads the character's sample once to ``POST {base}/audio/voices`` and
    reuses the stored voice name afterwards.
    """

    info = EngineInfo(
        name="fish",
        languages=frozenset({"en", "zh", "de", "ja", "ko", "es", "fr", "ru"}),
        sample_rate=24000,
        supports_reference_clone=True,
        voice_mode="reference",
        description=(
            "Fish Audio Drama 3: multi-character director-level TTS with "
            "voice cloning via an OpenAI-compatible endpoint."
        ),
        language_agnostic=True,
    )

    def _settings(self):
        return resolve_fish()[0]

    def _client(self, timeout: float) -> httpx.Client:
        settings = self._settings()
        return httpx.Client(
            base_url=settings.base_url.rstrip("/") + "/",
            timeout=httpx.Timeout(timeout, connect=10.0),
            headers={"Authorization": f"Bearer {settings.api_key}"},
            # The Windows system proxy otherwise intercepts the 127.0.0.1 call.
            trust_env=False,
        )

    def available(self) -> bool:
        try:
            with self._client(5.0) as client:
                response = client.get("models")
                if response.status_code != 200:
                    return False
                models = [
                    str(item.get("id"))
                    for item in response.json().get("data", [])
                ]
                return self._settings().model in models
        except (httpx.HTTPError, ValueError):
            return False

    def design_reference(self, request: ReferenceRequest) -> ReferenceResult:
        self.unload()
        raise UnsupportedOperation(
            "Fish Audio clones an uploaded speech sample; upload a reference "
            "clip in the Voices step instead"
        )

    def _voice_name(self, client: httpx.Client, request: StemRenderRequest) -> str:
        """Upload (once) the character's reference clip and return its voice name."""
        if not request.ref_audio_path:
            return "default"
        name = f"dl-{_slug(request.speaker)}-{sha256_text(Path(request.ref_audio_path).read_bytes())[:12]}"
        try:
            existing = client.get("audio/voices").json()
        except (httpx.HTTPError, ValueError):
            existing = {}
        known = list(existing.get("voices") or []) + list(
            existing.get("uploaded_voices") or []
        )
        if name in known:
            return name
        sample = Path(request.ref_audio_path).read_bytes()
        response = client.post(
            "audio/voices",
            data={
                "name": name,
                "consent": "true",
                "ref_text": request.ref_text or "",
                "speaker_description": request.instruction or "",
            },
            files={"audio_sample": ("reference.wav", sample, "audio/wav")},
        )
        response.raise_for_status()
        return name

    def _speech(self, client: httpx.Client, payload: dict) -> bytes:
        """POST /audio/speech with retries: the bridge restarts and drops
        connections for up to a couple of minutes, so wait it out instead of
        failing the render."""
        last: Exception | None = None
        for _ in range(10):
            try:
                response = client.post("audio/speech", json=payload)
            except (httpx.ConnectError, httpx.TransportError) as exc:
                last = exc
                time.sleep(10.0)
                continue
            if response.status_code != 200:
                raise EngineNotAvailable(
                    f"Fish Audio speech failed: {response.text[:300]}"
                )
            return response.content
        raise EngineNotAvailable(f"Fish Audio speech failed: {last}")

    def render_stem(
        self,
        request: StemRenderRequest,
        *,
        progress: ProgressCallback | None = None,
        cancelled: CancelCheck | None = None,
    ) -> StemRenderResult:
        self.load()
        output_dir = Path(request.output_dir)
        take_dir = output_dir / "audio" / "takes"
        # One speech call per delivery piece; Drama 3 reads bracketed
        # directions as performance tags. Flat stems stay a single piece.
        pieces: list[tuple[str, str | None]] = [
            (segment.text, segment.instruction)
            for segment in request.segments
            if segment.text.strip()
        ] or [(request.text, None)]
        takes: list[Take] = []
        with self._client(600.0) as client:
            voice = self._voice_name(client, request)
            for index in range(max(1, request.candidates)):
                if cancelled and cancelled():
                    raise RuntimeError("cancelled")
                if progress:
                    progress(
                        index / max(1, request.candidates),
                        f"fish take {index + 1}/{request.candidates} ({voice})",
                    )
                chunks: list[np.ndarray] = []
                sample_rate = self.info.sample_rate
                text = request.text
                for piece_index, (piece_text, direction) in enumerate(pieces):
                    if cancelled and cancelled():
                        raise RuntimeError("cancelled")
                    if progress:
                        progress(
                            (piece_index + 1)
                            / (len(pieces) * max(1, request.candidates)),
                            f"fish piece {piece_index + 1}/{len(pieces)}",
                        )
                    text = f"[{direction}]\n{piece_text}" if direction else piece_text
                    content = self._speech(
                        client,
                        {
                            "model": self._settings().model,
                            "input": text,
                            "voice": voice,
                            "response_format": "wav",
                        },
                    )
                    samples, piece_rate = sf.read(
                        io.BytesIO(content), dtype="float32", always_2d=True
                    )
                    sample_rate = piece_rate
                    chunks.append(samples.mean(axis=1))
                    if piece_index + 1 < len(pieces):
                        chunks.append(np.zeros(int(0.12 * sample_rate), np.float32))
                mono = np.concatenate(chunks) if chunks else np.zeros(0, np.float32)
                filename = (
                    f"{_slug(request.stem_id)}_{request.seed}_{index}"
                    f"_{sha256_text(text)[:8]}.wav"
                )
                path = write_mono(take_dir / filename, mono, sample_rate)
                takes.append(
                    Take(
                        id=f"fish-{request.stem_id}-{request.seed}-{index}",
                        file=str(path.relative_to(output_dir)),
                        engine=self.info.name,
                        duration_s=len(mono) / sample_rate,
                        sample_rate=sample_rate,
                        seed=request.seed,
                        selected=index == 0,
                    )
                )
        if not takes:
            raise EngineNotAvailable("Fish Audio returned no takes")
        return StemRenderResult(
            stem_id=request.stem_id,
            engine=self.info.name,
            sample_rate=takes[0].sample_rate,
            takes=takes,
            selected_take_id=takes[0].id,
            text_sha256=sha256_text(text),
        )
