import pathlib, re
root = pathlib.Path(r"C:\Users\admin\DramaLlama-zh")
h = (root / "src/drama_studio/handlers.py").read_text(encoding="utf-8")
m = re.search(r"def _cosyvoice_segments.*?(?=\ndef |\nclass )", h, re.S)
print(m.group(0)[:2600] if m else "NOT FOUND")
print("=== line.direction in models ===")
mo = (root / "src/drama_studio/models.py").read_text(encoding="utf-8")
for mm in re.finditer(r".*direction.*", mo):
    print(mm.group(0).rstrip())
print("=== autoEngine ===")
mu = (root / "src/drama_studio/utils.py").read_text(encoding="utf-8") if (root/"src/drama_studio/utils.py").exists() else None
print((mu or "")[:400])
