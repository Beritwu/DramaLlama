from __future__ import annotations

from fastapi.testclient import TestClient

from drama_studio.api import create_app
from drama_studio.i18n import translate_json, translate_value


def test_translate_value_exact_and_template():
    assert translate_value("stem has no lines", "zh") == "音轨没有台词"
    assert translate_value("unknown engine 'breeze'", "zh") == "未知引擎 'breeze'"
    assert translate_value("aligning 12 lines", "zh") == "对齐 12 条台词"
    # unknown strings and en mode pass through
    assert translate_value("some dynamic traceback", "zh") == "some dynamic traceback"
    assert translate_value("stem has no lines", "en") == "stem has no lines"


def test_translate_json_only_touches_message_keys():
    payload = {
        "detail": "project not found",
        "name": "project not found",  # content, not a message
        "jobs": [{"message": "mix ready", "error": "Demucs failed: boom"}],
    }
    out = translate_json(payload, "zh")
    assert out["detail"] == "未找到项目"
    assert out["name"] == "project not found"
    assert out["jobs"][0]["message"] == "混音就绪"
    assert out["jobs"][0]["error"] == "Demucs 失败:boom"


def test_middleware_localises_with_header(tmp_path):
    app = create_app(tmp_path / "jobs.sqlite3", tmp_path / "projects")
    client = TestClient(app)
    en = client.get("/api/projects/missing-id")
    zh = client.get("/api/projects/missing-id", headers={"X-DL-Language": "zh"})
    assert en.status_code == 404 and zh.status_code == 404
    assert en.json()["detail"] == "project not found"
    assert zh.json()["detail"] == "未找到项目"
