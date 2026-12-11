"""Wizard UI language: English (source strings) plus Chinese.

``t()`` mirrors the web app's i18n: the English literal is the key, the zh
table supplies the translation, and anything missing passes through. The
selected language persists in QSettings so the next wizard run keeps it.
"""

from __future__ import annotations

from PySide6.QtCore import QSettings

_LANG_KEY = "installer/lang"

_ZH: dict[str, str] = {
    # -- wizard chrome --
    "Drama Llama installer": "Drama Llama 安装器",
    "Continue": "继续",
    "Close": "关闭",
    "Cancel": "取消",
    "Cancel installation": "取消安装",
    "Interface language": "界面语言",
    # -- welcome --
    "Welcome": "欢迎",
    "Install Drama Llama": "安装 Drama Llama",
    "A local-first audio drama studio. This wizard installs a "
    "self-contained, per-user copy and can add the Breeze and "
    "Chatterbox voice engines.":
        "本地优先的广播剧工坊。本向导安装一份自包含的按用户副本,"
        "并可加装 Breeze 与 Chatterbox 语音引擎。",
    "Install or update Drama Llama": "安装或更新 Drama Llama",
    "Repair the existing installation": "修复现有安装",
    "Uninstall Drama Llama": "卸载 Drama Llama",
    "Update or reinstall Drama Llama": "更新或重装 Drama Llama",
    "Nothing is installed system-wide. The app lives in your user data "
    "directory and projects are stored inside it. Administrator rights "
    "are only requested if you ask the wizard to install Docker for "
    "Chatterbox, or the Vulkan loader for Breeze German.":
        "不装系统级组件:应用位于用户数据目录,项目也在其中。只有当"
        "向导需要为 Chatterbox 装 Docker、或为 Breeze German 装 Vulkan "
        "loader 时才请求管理员权限。",
    "Existing install found at <code>{prefix}</code>": "发现现有安装:<code>{prefix}</code>",
    "No existing Drama Llama installation was found.": "未发现现有 Drama Llama 安装。",
    "Updating is safe: the wizard re-checks files, keeps your projects "
    "and only re-downloads what is missing.":
        "更新是安全的:向导重检文件、保留项目,只补下缺失部分。",
    # -- detect --
    "This machine": "本机检测",
    "Check what the installer found": "检查安装器发现的内容",
    "The installer picks the right PyTorch build and warns about "
    "missing GPU or service prerequisites.":
        "安装器会挑选正确的 PyTorch 构建,并对缺失的 GPU/服务前置条件给出警告。",
    "detecting…": "检测中…",
    "GPU acceleration": "GPU 加速",
    "Automatic (use the GPU when one is available)": "自动(有 GPU 时使用)",
    "Force GPU (CUDA wheels)": "强制 GPU(CUDA wheels)",
    "CPU only": "仅 CPU",
    "No NVIDIA GPU detected — CPU only": "未检测到 NVIDIA GPU——仅 CPU",
    "Detect again": "重新检测",
    "Detecting hardware and services…": "检测硬件与服务…",
    "No NVIDIA GPU: voices will run on CPU where supported.": "无 NVIDIA GPU:语音在支持的引擎上走 CPU。",
    "Vulkan is not available; Breeze German will use its CPU backend.": "Vulkan 不可用;Breeze German 将走 CPU 后端。",
    "Docker is not installed; Chatterbox needs it.": "未安装 Docker;Chatterbox 需要它。",
    "Docker is installed but not running; start it before using Chatterbox.": "Docker 已装但未运行;用 Chatterbox 前先启动。",
    "Detection failed: {message}": "检测失败:{message}",
    # -- components --
    "Components": "组件",
    "Choose the optional voice engines": "选择可选语音引擎",
    "The core is always installed. Everything here can be added "
    "later by running the installer again.":
        "核心组件必装。其余均可事后重跑安装器补装。",
    "Drama Llama core (required)": "Drama Llama 核心(必装)",
    "App, web UI, Python and Node runtimes, PyTorch, Whisper large-v3 "
    "alignment, ffmpeg and the Suno bridge.":
        "应用、Web UI、Python 与 Node 运行时、PyTorch、Whisper large-v3 对齐、ffmpeg 与 Suno bridge。",
    "Breeze English (Breeze TTS 2)": "Breeze 英语(Breeze TTS 2)",
    "Voice design and reference cloning for English. Downloads the "
    "7.2 GiB checkpoint. Needs CUDA for practical speeds; CPU works "
    "but is very slow.":
        "英语语音设计与参考克隆。下载 7.2 GiB 检查点。实用速度需 CUDA;CPU 可跑但很慢。",
    "Breeze German (Articulatio-DE)": "Breeze 德语(Articulatio-DE)",
    "German Breeze sidecar with the Articulatio-DE Q8_0 GGUF. Runs on "
    "Vulkan, or on CPU when no Vulkan loader is available.":
        "德语 Breeze sidecar(Articulatio-DE Q8_0 GGUF)。走 Vulkan;无 Vulkan loader 时走 CPU。",
    "Chatterbox (Docker)": "Chatterbox(Docker)",
    "Multilingual voice cloning in Docker. Uses the NVIDIA image when "
    "CUDA is available, otherwise the smaller CPU image.":
        "Docker 内多语语音克隆。有 CUDA 用 NVIDIA 镜像,否则用较小的 CPU 镜像。",
    "CosyVoice 3": "CosyVoice 3",
    "German and English voice cloning that follows line directions. "
    "About 2 GB; already installed models and libraries are reused. "
    "Runs on Vulkan or CPU.":
        "德英语音克隆,跟随台词指示。约 2 GB;复用已装模型与库。走 Vulkan 或 CPU。",
    "Fish Audio Drama 3 (cloud)": "Fish Audio Drama 3(云端)",
    "Remote multilingual TTS, Chinese included, through an "
    "OpenAI-compatible speech endpoint. Downloads nothing; point the "
    "engine at your Fish Audio / Drama 3 server in Settings after "
    "installing.":
        "远程多语 TTS(含中文),经 OpenAI 兼容 speech 端点。零下载;装完在设置里指向你的 Fish Audio / Drama 3 服务。",
    "Install this component": "安装此组件",
    "Allow the wizard to request administrator permission to install Docker": "允许向导请求管理员权限安装 Docker",
    "<b>{device}</b> install": "<b>{device}</b> 安装",
    "download about <b>{size}</b>": "下载约 <b>{size}</b>",
    "on disk about <b>{size}</b>": "占盘约 <b>{size}</b>",
    "{free} GiB free": "空闲 {free} GiB",
    "<span style='color:#b45309'>Breeze English on CPU is very slow.</span>": "<span style='color:#b45309'>Breeze 英语走 CPU 非常慢。</span>",
    "<b>{exc}</b>": "<b>{exc}</b>",
    "<b>{error}</b>": "<b>{error}</b>",
    # -- location --
    "Install location": "安装位置",
    "Where should Drama Llama live?": "Drama Llama 装在哪?",
    "Use a local disk with several gigabytes free. The default is a "
    "per-user directory that needs no administrator rights.":
        "用空闲数 GiB 的本地盘。默认按用户目录,无需管理员权限。",
    "Browse…": "浏览…",
    "Install folder:": "安装目录:",
    "Projects folder:": "项目目录:",
    "default: <install folder>/data": "默认:<安装目录>/data",
    "Projects live in the projects folder. The rest of the install can be "
    "removed without losing them.":
        "项目在「项目目录」里。其余安装内容可移除而不丢项目。",
    "Choose the install folder": "选择安装目录",
    "Choose the projects folder": "选择项目目录",
    "{free} free at {path}": "{path} 空闲 {free}",
    "Could not read free disk space for that folder.": "读不到该目录的空闲磁盘空间。",
    "Invalid folder": "目录无效",
    "Choose a folder for the install.": "为安装选一个目录。",
    "Invalid projects folder": "项目目录无效",
    "The projects folder must not be the install root.": "项目目录不能与安装根目录相同。",
    "Folder is not empty": "目录非空",
    "{prefix} already contains files. Installing here will not delete "
    "them, but files with the same names may be replaced.\n\nContinue?":
        "{prefix} 已含文件。在此安装不会删除它们,但同名文件可能被替换。\n\n继续?",
    "Not enough disk space": "磁盘空间不足",
    "This selection needs about {needed} but only "
    "{free} is free.\n\nContinue anyway?":
        "本选择约需 {needed},仅空闲 {free}。\n\n仍要继续?",
    # -- licence --
    "Breeze licence": "Breeze 许可",
    "The Breeze voices are research releases": "Breeze 语音为研究发布",
    "Read the terms before downloading the weights. This page only "
    "appears when you selected a Breeze component.":
        "下载权重前先读条款。仅当选了 Breeze 组件时本页出现。",
    "I understand and accept the research/non-commercial terms for the "
    "Breeze components I selected.":
        "我理解并接受所选 Breeze 组件的研究/非商业条款。",
    # -- progress / finish --
    "Installing": "安装中",
    "Preparing…": "准备中…",
    "Starting…": "启动中…",
    "Removing Drama Llama…": "移除 Drama Llama…",
    "Installing Drama Llama…": "安装 Drama Llama…",
    "Uninstall failed: {error}": "卸载失败:{error}",
    "Installation cancelled.": "安装已取消。",
    "Done.": "完成。",
    "Installation failed: {error}": "安装失败:{error}",
    "Cancelling…": "取消中…",
    "Finished": "完成",
    "Launch Drama Llama now": "立即启动 Drama Llama",
    "Open install folder": "打开安装目录",
    "Drama Llama was removed": "Drama Llama 已移除",
    "Uninstall did not finish": "卸载未完成",
    "Removed {removed} item(s) from <code>{prefix}</code>.": "已从 <code>{prefix}</code> 移除 {removed} 项。",
    "Projects and settings remain in <code>{data}</code>.": "项目与设置保留在 <code>{data}</code>。",
    "Projects and settings were removed too.": "项目与设置也一并移除。",
    "Error: {error}": "错误:{error}",
    "Installation cancelled": "安装已取消",
    "Drama Llama is ready": "Drama Llama 就绪",
    "Installation did not finish": "安装未完成",
    "Installed at <code>{prefix}</code>. Launch it from the "
    "Start Menu or the desktop entry.":
        "已安装到 <code>{prefix}</code>。从开始菜单或桌面入口启动。",
    "Projects are stored in <code>{data}</code>.": "项目存储在 <code>{data}</code>。",
    "The install log below has the details. Fix the problem and run "
    "the installer again; finished steps are reused.":
        "下方安装日志有详情。修复后重跑安装器;已完成步骤会复用。",
    "Install log: {path}": "安装日志:{path}",
    # -- uninstall --
    "Uninstall": "卸载",
    "Remove Drama Llama": "移除 Drama Llama",
    "The app, runtimes and launchers are removed. Your projects can be kept.": "移除应用、运行时与启动器。项目可保留。",
    "Keep my projects and settings (recommended)": "保留我的项目与设置(推荐)",
    "Also delete downloaded models, Breeze checkpoints and the Chatterbox Docker image": "同时删除已下载模型、Breeze 检查点与 Chatterbox Docker 镜像",
    "Install folder: <code>{prefix}</code>": "安装目录:<code>{prefix}</code>",
    "Remove Drama Llama?": "移除 Drama Llama?",
    "Remove Drama Llama from {prefix}?": "从 {prefix} 移除 Drama Llama?",
    # -- core step titles (shown in the progress list) --
    "Unpack the app": "解包应用",
    "Install Python, uv and Node": "安装 Python、uv 与 Node",
    "Install the Python audio stack": "安装 Python 音频栈",
    "Download Whisper large-v3": "下载 Whisper large-v3",
    "Prepare ffmpeg": "准备 ffmpeg",
    "Install the spatial renderer": "安装空间渲染器",
    "Install the Breeze repo code": "安装 Breeze 仓库代码",
    """\
Drama Llama bundles and downloads several third-party components. The core app
and most dependencies are open source, but the Breeze voices are released for
research and non-commercial use only.

Breeze English — Breeze TTS 2 (BreezeBlue/Breeze-TTS-2)
  Model weights are released under a research/non-commercial licence. Read the
  full licence before use: https://huggingface.co/BreezeBlue/Breeze-TTS-2
  The inference code (breezeblue-ai/breeze-tts) is Apache-2.0.

Breeze German — Breeze-TTS-2.cpp + Articulatio-DE
  The sidecar binary and the Articulatio-DE Q8_0 GGUF are research releases.
  Check the upstream repositories before any commercial use.

Chatterbox
  Chatterbox Multilingual and the chatterbox-tts-api Docker image carry their
  own licences. The image is pulled from Docker Hub only if you select it.

CosyVoice 3
  The cosyvoice.cpp runtime and the GGML libraries are MIT, the CosyVoice 3
  model weights are Apache-2.0 and ONNX Runtime is MIT.

Drama Llama itself is provided as-is, without warranty. Third-party notices
are written to NOTICE.md inside the install directory.
""": """\
Drama Llama 打包并下载若干第三方组件。核心应用与多数依赖为开源;Breeze 语音仅以研究/非商业授权发布。

Breeze 英语 — Breeze TTS 2（BreezeBlue/Breeze-TTS-2）
  模型权重为研究/非商业授权。使用前阅读完整许可:https://huggingface.co/BreezeBlue/Breeze-TTS-2
  推理代码(breezeblue-ai/breeze-tts)为 Apache-2.0。

Breeze 德语 — Breeze-TTS-2.cpp + Articulatio-DE
  sidecar 二进制与 Articulatio-DE Q8_0 GGUF 为研究发布。商用前检查上游仓库。

Chatterbox
  Chatterbox Multilingual 与 chatterbox-tts-api Docker 镜像自带许可。镜像仅在选择时从 Docker Hub 拉取。

CosyVoice 3
  cosyvoice.cpp 运行时与 GGML 库为 MIT,CosyVoice 3 权重为 Apache-2.0,ONNX Runtime 为 MIT。

Drama Llama 本身按现状提供,无担保。第三方声明写入安装目录的 NOTICE.md。
""",
}

_cache: str | None = None


def _settings() -> QSettings:
    return QSettings("DramaLlama", "Drama Llama installer")


def get_lang() -> str:
    """Persisted language, falling back to the system locale."""
    global _cache
    if _cache in ("en", "zh"):
        return _cache
    stored = _settings().value(_LANG_KEY)
    if stored in ("en", "zh"):
        _cache = str(stored)
    else:
        from PySide6.QtCore import QLocale

        _cache = "zh" if QLocale.system().name().startswith("zh") else "en"
    return _cache


def set_lang(lang: str) -> None:
    global _cache
    _cache = lang if lang in ("en", "zh") else "en"
    _settings().setValue(_LANG_KEY, _cache)
    _settings().sync()


def t(text: str, **vars: object) -> str:
    """Translate a wizard string; ``{name}`` placeholders are filled in both languages."""
    out = _ZH.get(text, text) if get_lang() == "zh" else text
    if vars:
        out = out.format(**vars)
    return out
