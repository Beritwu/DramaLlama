import re, pathlib
src = pathlib.Path(r"C:\Users\admin\DramaLlama-zh\src\drama_studio")
cli = (src / "cli.py").read_text(encoding="utf-8")
# how does the UI launch?
for m in re.finditer(r".*(webbrowser|open|ui|serve|port).*", cli):
    line = m.group(0)
    if any(k in line for k in ("webbrowser", "open_browser", "def cmd_ui", "def cmd_serve", "start")):
        print(line.rstrip())
print("--- webview/qwebengine/pywebview in src?")
for p in src.rglob("*.py"):
    t = p.read_text(encoding="utf-8", errors="replace")
    for kw in ("pywebview", "QWebEngine", "webview", "tkinter", "electron", "tauri"):
        if kw.lower() in t.lower():
            print(p.name, kw)
print("--- PySide6 usage outside installer?")
root = pathlib.Path(r"C:\Users\admin\DramaLlama-zh")
for p in list(root.rglob("*.py")):
    if "installer" in p.parts or "vendor" in p.parts or "third_party" in p.parts:
        continue
    t = p.read_text(encoding="utf-8", errors="replace")
    if "PySide6" in t or "QtWidgets" in t:
        print(p)
print("--- launcher ui command")
lp = pathlib.Path(r"C:\Users\admin\AppData\Local\DramaLlama\launch.py")
print(lp.read_text(encoding="utf-8")[:600])
