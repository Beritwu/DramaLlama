"""Collapse adjacent string literals and wrap wizard UI strings in t()."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from installer.gui.i18n import _ZH  # noqa: E402

app = ROOT / "installer" / "gui" / "app.py"
src = app.read_text(encoding="utf-8")

LIT = r'([frb]?"(?:[^"\\]|\\.)*")'
collapse = re.compile(LIT + r'([ \t]*\n[ \t]*)' + LIT)
while True:
    new = collapse.sub(
        lambda m: m.group(1)[:-1] + m.group(3)[1:],
        src,
    )
    if new == src:
        break
    src = new

wrapped = 0
for key in sorted(_ZH, key=len, reverse=True):
    if '"' in key or "\\" in key:
        continue
    lit = f'"{key}"'
    out = []
    idx = 0
    while True:
        pos = src.find(lit, idx)
        if pos == -1:
            out.append(src[idx:])
            break
        before = src[max(0, pos - 2):pos]
        # Look back over whitespace: inside t(...) or mid-concatenation
        # (previous token is a quote) means the literal is already covered.
        back = src[:pos].rstrip()
        if back.endswith('"') or re.search(r"(?<![A-Za-z0-9_])t\($", back):
            out.append(src[idx:pos])
            out.append(lit)
            idx = pos + len(lit)
            continue
        out.append(src[idx:pos])
        out.append(f"t({lit})")
        wrapped += 1
        idx = pos + len(lit)
    src = "".join(out)

if "from .i18n import t" not in src:
    src = src.replace(
        "from .worker import CallableWorker, InstallWorker, UninstallWorker",
        "from .i18n import t\nfrom .worker import CallableWorker, InstallWorker, UninstallWorker",
    )
app.write_text(src, encoding="utf-8")
print("wrapped occurrences:", wrapped)
