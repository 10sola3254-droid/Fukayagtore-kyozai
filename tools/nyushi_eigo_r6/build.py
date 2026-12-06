# usage: python3 build.py <dir> <title> out.pdf [mods]
import sys, os, subprocess, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
d, title, out = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, os.path.join(HERE, d))
from core import *
mods = sys.argv[4].split(",") if len(sys.argv) > 4 else sorted(m[:-3] for m in os.listdir(os.path.join(HERE, d)) if re.match(r"d\d\.py$", m))
body = ""
for i, m in enumerate(mods):
    D = getattr(importlib.import_module(m), m.upper())
    body += daihead(D["n"], D["title"], D["pt"], first=(i == 0)) + D["head"] + "".join(D["qs"])
html_path = f"/tmp/eigo-{d}.html"
open(html_path, "w").write(page(body))
r = subprocess.run(["node", os.path.join(HERE, "render.js"), html_path, out, title], capture_output=True, text=True)
print(r.stdout, r.stderr[-2000:])
