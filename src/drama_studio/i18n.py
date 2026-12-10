"""Minimal en→zh translation for user-visible backend strings.

The frontend sends ``X-DL-Language: zh``; ``localize_json`` then rewrites the
``detail`` / ``message`` / ``error`` / ``msg`` fields of JSON responses (and
FastAPI 422 bodies) through the tables below. Anything not listed passes
through unchanged, so dynamic f-strings degrade to English instead of breaking.
"""

from __future__ import annotations

import re
from typing import Any

TRANSLATIONS: dict[str, str] = {
    # ---- api.py: fixed HTTPException details ----
    "project not found": "未找到项目",
    "character not found": "未找到角色",
    "stem not found": "未找到音轨",
    "take not found": "未找到录音版本",
    "scene not found": "未找到场景",
    "cue not found": "未找到音效点",
    "sfx not found": "未找到音效",
    "job not found": "未找到任务",
    "file not found": "未找到文件",
    "not found": "未找到",
    "anchor line not found": "未找到锚定台词",
    "reference voice not found": "未找到参考音色",
    "stem has no lines": "音轨没有台词",
    "stem has no selected take": "音轨没有选中的录音版本",
    "render the stem first": "先渲染音轨",
    "clip_id is required": "需要 clip_id",
    "take_id is required": "需要 take_id",
    "input_path is required": "需要 input_path",
    "input_path must be relative to the project": "input_path 必须是相对于项目的路径",
    "input_path escapes the project directory": "input_path 越出项目目录",
    "empty audio file": "音频文件为空",
    "unsupported audio format": "不支持的音频格式",
    "audio file is larger than 50 MB": "音频文件超过 50 MB",
    "method must be deterministic or llm": "method 必须为 deterministic 或 llm",
    "method must be llm for streaming": "流式解析时 method 必须为 llm",
    "method must be demucs or suno": "method 必须为 demucs 或 suno",
    "name must not be blank": "名称不能为空",
    "stem text must not be blank": "音轨文本不能为空",
    "transcript must not be blank": "转写文本不能为空",
    "reference text and instruction are required": "需要参考文本与指示",
    "prompt or lyrics is required": "需要 prompt 或歌词",
    "suno_vocal_gender must be m or f": "suno_vocal_gender 必须为 m 或 f",
    "spatial renderer is not installed": "空间渲染器未安装",
    "GPU is rendering; wait for the stem to finish before LLM parse": "GPU 正在渲染;等音轨渲染完再做 LLM 解析",
    "GPU is rendering; wait for the stem to finish before LLM lyrics": "GPU 正在渲染;等音轨渲染完再做 LLM 歌词",
    "GPU is rendering; wait for the stem to finish before LLM style": "GPU 正在渲染;等音轨渲染完再做 LLM 风格",
    # ---- handlers.py: fixed job messages ----
    "Demucs did not produce vocals.wav": "Demucs 未生成 vocals.wav",
    "Suno clip imported": "Suno 片段已导入",
    "Suno clips finished but no audio could be downloaded": "Suno 片段完成但未下载到音频",
    "Suno music ready": "Suno 音乐就绪",
    "Suno returned no clips": "Suno 未返回片段",
    "Suno returned no vocal stem": "Suno 未返回人声音轨",
    "aligning extracted vocal": "对齐提取的人声",
    "aligning stem with Whisper": "用 Whisper 对齐音轨",
    "alignment kept (manual edits beat queued realign)": "保留对齐(手动编辑优先于排队的重新对齐)",
    "alignment ready (estimated)": "对齐就绪(估算)",
    "alignment ready": "对齐就绪",
    "building dialogue timeline": "构建台词时间线",
    "downloading Suno clip": "下载 Suno 片段",
    "estimating line timing (imported Suno mix)": "估算台词时间(导入的 Suno 混音)",
    "estimating line timing (no vocal stem)": "估算台词时间(无人声音轨)",
    "formatting Suno lyric sheet": "格式化 Suno 歌词页",
    "loading Whisper": "加载 Whisper",
    "mix ready": "混音就绪",
    "preview ready": "预览就绪",
    "reference ready": "参考音色就绪",
    "saving reference": "保存参考音色",
    "stem extracted": "音轨已提取",
    "stem ready": "音轨就绪",
    "submitting music prompt to Suno": "向 Suno 提交音乐提示词",
    "take has no Suno clip id": "录音版本没有 Suno 片段 id",
    # ---- FastAPI / pydantic validation ----
    "Field required": "必填字段",
    "Input should be a valid number": "输入应为有效数字",
    "Input should be a valid integer": "输入应为有效整数",
    "Input should be a valid string": "输入应为字符串",
    "Input should be 'deterministic' or 'llm'": "输入必须为 'deterministic' 或 'llm'",
    "Input should be 'demucs' or 'suno'": "输入必须为 'demucs' 或 'suno'",
    "Input should be 'one_shot', 'bed' or 'music'": "输入必须为 'one_shot'、'bed' 或 'music'",
    "Input should be 'ollama' or 'openai'": "输入必须为 'ollama' 或 'openai'",
    "Input should be 'free' or 'pro'": "输入必须为 'free' 或 'pro'",
    "Input should be 'en' or 'de'": "输入必须为 'en' 或 'de'",
    "Input should be 'm' or 'f'": "输入必须为 'm' 或 'f'",
    "String should have at least 1 character": "字符串至少 1 个字符",
}

# (pattern, replacement) — replacement uses \g<name> group references.
# Covers the common f-string shapes; unmatched strings pass through as English.
TEMPLATES: list[tuple[re.Pattern[str], str]] = [
    # api.py
    (re.compile(r"unknown engine (?P<v>.+)"), r"未知引擎 \g<v>"),
    (re.compile(r"unknown scene (?P<v>\d+)"), r"未知场景 \g<v>"),
    (re.compile(r"unknown speaker (?P<v>.+)"), r"未知说话人 \g<v>"),
    (re.compile(r"stem (?P<v>.+) not found"), r"未找到音轨 \g<v>"),
    (re.compile(r"line (?P<v1>.+) does not belong to stem (?P<v2>.+)"), r"台词 \g<v1> 不属于音轨 \g<v2>"),
    (re.compile(r"take (?P<v>.+) not found on stem"), r"音轨上未找到录音版本 \g<v>"),
    (re.compile(r"take (?P<v>.+) audio missing"), r"录音版本 \g<v> 音频缺失"),
    (re.compile(r"empty cut for (?P<v>.+)"), r"台词 \g<v> 的剪辑为空"),
    (re.compile(r"stem (?P<v>.+) has no selected take"), r"音轨 \g<v> 没有选中的录音版本"),
    (re.compile(r"duplicate segment (?P<v>.+)"), r"重复片段 \g<v>"),
    (re.compile(r"unknown style fields: (?P<v>.+)"), r"未知风格字段:\g<v>"),
    (re.compile(r"(?P<v>.+) does not support language (?P<w>.+)"), r"\g<v> 不支持语言 \g<w>"),
    (re.compile(r"Suno lyrics LLM failed: (?P<v>.+)"), r"Suno 歌词 LLM 失败:\g<v>"),
    (re.compile(r"Suno style LLM failed: (?P<v>.+)"), r"Suno 风格 LLM 失败:\g<v>"),
    (re.compile(r"Suno preview failed: (?P<v>.+)"), r"Suno 预览失败:\g<v>"),
    (re.compile(r"Demucs failed: (?P<v>.+)"), r"Demucs 失败:\g<v>"),
    (re.compile(r"Suno clip (?P<v>.+) not ready: (?P<w>.+)"), r"Suno 片段 \g<v> 未就绪:\g<w>"),
    (re.compile(r"Suno download failed: (?P<v>.+)"), r"Suno 下载失败:\g<v>"),
    (re.compile(r"Suno queued (?P<v>\d+) clip\(s\); waiting for audio"), r"Suno 已排队 \g<v> 个片段;等待音频"),
    (re.compile(r"Suno stem extraction failed: (?P<v>.+)"), r"Suno 音轨提取失败:\g<v>"),
    # handlers.py
    (re.compile(r"project (?P<v>.+) not found"), r"未找到项目 \g<v>"),
    (re.compile(r"character (?P<v>.+) not found in project"), r"项目中未找到角色 \g<v>"),
    (re.compile(r"designing reference for (?P<v>.+)"), r"为 \g<v> 设计参考音色"),
    (re.compile(r"preparing reference for (?P<v>.+)"), r"为 \g<v> 准备参考音色"),
    (re.compile(r"loading (?P<v>.+)"), r"加载 \g<v>"),
    (re.compile(r"aligning (?P<v>\d+) lines"), r"对齐 \g<v> 条台词"),
    (re.compile(r"realigning (?P<v>\d+) lines"), r"重新对齐 \g<v> 条台词"),
    (re.compile(r"reading (?P<v>\d+) stage directions \(local model\)"), r"读取 \g<v> 条舞台指示(本地模型)"),
    (re.compile(r"rendering (?P<v>.+) / scene (?P<w>\d+)"), r"渲染 \g<v> / 场景 \g<w>"),
    (re.compile(r"rendering scene (?P<v>\d+) preview"), r"渲染场景 \g<v> 预览"),
    (re.compile(r"extracting stem \((?P<v>.+)\)"), r"提取音轨(\g<v>)"),
    (re.compile(r"reference file missing: (?P<v>.+)"), r"参考文件缺失:\g<v>"),
    (re.compile(r"no reference voice for (?P<v>.+); (?P<w>.+)"), r"\g<v> 没有参考音色;\g<w>"),
    (re.compile(r"reference voice for (?P<v>.+) has no transcript; ?(?P<w>.*)"), r"\g<v> 的参考音色没有转写文本;\g<w>"),
    (re.compile(r"invalid stem render payload: (?P<v>.+)"), r"音轨渲染 payload 无效:\g<v>"),
    (re.compile(r"invalid align payload: (?P<v>.+)"), r"对齐 payload 无效:\g<v>"),
    (re.compile(r"Line directions were not applied: (?P<v>.+)"), r"台词指示未生效:\g<v>"),
    (re.compile(r"audio conversion failed: (?P<v>.+)"), r"音频转换失败:\g<v>"),
    (re.compile(r"clip (?P<v>.+) failed: (?P<w>.+)"), r"片段 \g<v> 失败:\g<w>"),
    (re.compile(r"downloaded (?P<v>.+) but it was not indexed"), r"已下载 \g<v> 但未被索引"),
    (re.compile(r"GPU busy: (?P<v>[\d.]+) GB free, need about (?P<w>[\d.]+) GB for (?P<x>.+)"), r"GPU 繁忙:剩余 \g<v> GB,约需 \g<w> GB 用于 \g<x>"),
    # pydantic
    (re.compile(r"Value error, (?P<v>.+)"), r"值错误:\g<v>"),
    (re.compile(r"Input should be greater than or equal to (?P<v>.+)"), r"输入应大于等于 \g<v>"),
    (re.compile(r"Input should be less than or equal to (?P<v>.+)"), r"输入应小于等于 \g<v>"),
    (re.compile(r"String should have at least (?P<v>\d+) characters"), r"字符串至少 \g<v> 个字符"),
]

_TRANSLATABLE_KEYS = frozenset({"detail", "message", "error", "msg"})


def translate_value(value: str, lang: str) -> str:
    """Translate one known message; unknown strings pass through unchanged."""
    if lang != "zh" or not value:
        return value
    hit = TRANSLATIONS.get(value)
    if hit is not None:
        return hit
    for pattern, replacement in TEMPLATES:
        match = pattern.fullmatch(value)
        if match is not None:
            return match.expand(replacement)
    return value


def translate_json(obj: Any, lang: str) -> Any:
    """Recursively translate translatable keys of a decoded JSON body."""
    if lang != "zh":
        return obj
    if isinstance(obj, dict):
        return {
            key: (
                translate_value(val, lang)
                if key in _TRANSLATABLE_KEYS and isinstance(val, str)
                else translate_json(val, lang)
            )
            for key, val in obj.items()
        }
    if isinstance(obj, list):
        return [translate_json(item, lang) for item in obj]
    return obj
