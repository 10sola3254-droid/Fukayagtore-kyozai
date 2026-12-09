# -*- coding: utf-8 -*-
"""使い方: python3 build.py y2026g out.pdf
y2026g/ の cover.py（COVER）と d1.py〜d5.py（CARDS）をつなげて PDF にする。"""
import sys, os, re, subprocess, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
d, out = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(HERE, d))
from tk import page
cv = importlib.import_module("cover")
mods = sys.argv[3].split(",") if len(sys.argv) > 3 else sorted(m[:-3] for m in os.listdir(os.path.join(HERE, d)) if re.match(r"d\d\.py$", m))
body = cv.COVER + "".join("".join(importlib.import_module(m).CARDS) for m in mods)
hp = f"/tmp/eigo-teinei-{d}.html"
open(hp, "w").write(page(body))
r = subprocess.run(["node", os.path.join(HERE, "render.js"), hp, out, cv.TITLE], capture_output=True, text=True)
print(r.stdout, r.stderr[-2000:])
