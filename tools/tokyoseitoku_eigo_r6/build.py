# -*- coding: utf-8 -*-
"""東京成徳大深谷 2026年度 英語くわしい解説（公立英語 r6 と同じ形）
python3 build.py all out.pdf  → HTML を作り、Chrome（playwright）で PDF にする。"""
import sys, os, subprocess, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
from core import *
which = sys.argv[1] if len(sys.argv) > 1 else "all"
mods = [f"d{i}" for i in range(1, 8)] if which == "all" else which.split(",")
body = ""
for i, m in enumerate(mods):
    D = getattr(importlib.import_module(m), m.upper())
    body += daihead(D["n"], D["title"], D["pt"], first=(i == 0)) + D["head"] + "".join(D["qs"])
open("/tmp/ts_eigo.html", "w").write(page(body))
out = sys.argv[2] if len(sys.argv) > 2 else "/tmp/ts_eigo.pdf"
r = subprocess.run(["node", "render.js", "/tmp/ts_eigo.html", out], capture_output=True, text=True)
print(r.stdout, r.stderr[-500:])
