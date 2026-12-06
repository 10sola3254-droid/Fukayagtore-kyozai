import sys, os, subprocess, importlib
from core import *
which = sys.argv[1] if len(sys.argv) > 1 else "all"
mods = ["d1", "d2", "d3", "d4", "d5"] if which == "all" else which.split(",")
body = ""
for i, m in enumerate(mods):
    D = getattr(importlib.import_module(m), m.upper())
    body += daihead(D["n"], D["title"], D["pt"], first=(i == 0)) + D["head"] + "".join(D["qs"])
open("/tmp/eigo.html", "w").write(page(body))
out = sys.argv[2] if len(sys.argv) > 2 else "/tmp/eigo.pdf"
print(subprocess.run(["node", "render.js", "/tmp/eigo.html", out], capture_output=True, text=True).stdout)
