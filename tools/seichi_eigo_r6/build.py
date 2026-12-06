# -*- coding: utf-8 -*-
"""正智深谷 英語くわしい解説 r6（公立英語 r6 と同じ形）
python3 build.py y2026_1 out.pdf  → HTML を作り、Chrome（playwright）で PDF にする。"""
import sys, os, subprocess, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
from core import *
book = sys.argv[1]
out = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else f"/tmp/{book}.pdf"
M = importlib.import_module(book)
body = ""
for i, D in enumerate(M.DAI):
    body += daihead(D["n"], D["title"], D.get("pt", ""), first=(i == 0)) + D["head"] + "".join(D["qs"])
html = f"/tmp/{book}.html"
open(html, "w").write(page(body))
title = f"{M.YEAR}年度 正智深谷 {M.KAI} 英語 くわしい解説"
r = subprocess.run(["node", "render.js", html, out, title], capture_output=True, text=True)
print(r.stdout.strip(), r.stderr[-800:])
