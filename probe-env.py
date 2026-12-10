import os, subprocess, sys
root = r"C:\Users\admin\AppData\Local\Programs\DramaLlama"
internal = os.path.join(root, "_internal")
# how does the app find python?
for name in os.listdir(internal):
    if name.endswith((".pth", "._pth")) or name in ("python.exe", "pythonw.exe", "Lib", "site-packages"):
        print("INTERNAL:", name)
pth = [f for f in os.listdir(internal) if f.endswith("._pth")]
for f in pth:
    print("---", f)
    print(open(os.path.join(internal, f), encoding="utf-8", errors="replace").read())
# site-packages inside _internal?
sp = os.path.join(internal, "Lib", "site-packages")
print("site-packages exists:", os.path.isdir(sp))
if os.path.isdir(sp):
    names = sorted(os.listdir(sp))
    print("count:", len(names))
    print(names[:40])
# where is fastapi installed for system python?
r = subprocess.run([sys.executable, "-c", "import fastapi,sys;print(fastapi.__file__, sys.executable)"], capture_output=True, text=True)
print("system:", r.stdout.strip(), r.stderr.strip()[:200])
# launcher entry
entry = os.path.join(internal, "payload", "installer", "entry.py")
print("--- entry.py head")
print(open(entry, encoding="utf-8").read()[:1500])
