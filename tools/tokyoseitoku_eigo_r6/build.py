# -*- coding: utf-8 -*-
"""東京成徳大深谷 英語くわしい解説（公立英語 r6 と同じ形）
python3 build.py 2025 out.pdf  → yYYYY/d1〜d7.py から HTML を作り、Chrome（playwright）で PDF にする。"""
import sys, os, subprocess, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
year = sys.argv[1]
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, f"y{year}"))
from core import *
body = ""
for i in range(1, 8):
    m = f"d{i}"
    D = getattr(importlib.import_module(m), m.upper())
    body += daihead(D["n"], D["title"], D["pt"], first=(i == 1)) + D["head"] + "".join(D["qs"])
html_path = f"/tmp/ts_eigo_{year}.html"
open(html_path, "w").write(page(body))
out = sys.argv[2] if len(sys.argv) > 2 else f"/tmp/ts_eigo_{year}.pdf"
r = subprocess.run(["node", "render.js", html_path, out, f"東京成徳大深谷 {year}年度 英語 くわしい解説"], capture_output=True, text=True)
print(r.stdout.strip(), r.stderr[-500:])
