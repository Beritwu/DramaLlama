import ast
import re
import sys

sys.path.insert(0, ".")
from installer.gui.i18n import _ZH, get_lang, t

src = open("installer/gui/app.py", encoding="utf-8").read()
keys = set()
for m in re.finditer(r'\bt\(\s*"((?:[^"\\]|\\.)*)"', src):
    keys.add(m.group(1))
missing = sorted(k for k in keys if k not in _ZH)
print("t() literal keys:", len(keys), "| missing:", missing)

tree = ast.parse(src)
lic = None
for node in ast.walk(tree):
    if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "LICENSE_TEXT":
        lic = node.value.value
print("license in table:", lic in _ZH)
print("get_lang:", get_lang())
print("t('Continue'):", t("Continue"))
print("t('Components'):", t("Components"))
print("t('Done.'):", t("Done."))
print("format:", t("Detection failed: {message}", message="boom"))
# every _ZH key reachable from app.py? (informational)
unused = [k for k in _ZH if k not in keys and not k.startswith("Drama Llama bundles")]
print("table keys not wrapped in app.py:", len(unused))
for k in unused[:12]:
    print("  ", k[:70])
