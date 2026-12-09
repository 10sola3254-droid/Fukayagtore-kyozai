# -*- coding: utf-8 -*-
"""正智深谷 英語「とてもていねいな解説」（やさしい解説ボタン）
使い方: python3 build.py y2026_1 out.pdf
中身は r6data/（r6 くわしい解説の、学校の解答と照合ずみのデータ）を読み、conv.py で公立「とてもていねいな解説」の形に組みかえる。
大問ごとの「何の話？」や、1問ごとの直し（最初の一手など）は extra/y年_回.py に書く。"""
import sys, os, subprocess, importlib, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "r6data"))
import shim
sys.modules["sg"] = shim
sys.modules["core"] = shim
import conv, tk
from cover import cover, CSS2

book, out = sys.argv[1], os.path.abspath(sys.argv[2])
M = importlib.import_module(book)
try:
    EX = importlib.import_module("extra." + book).__dict__
except ModuleNotFoundError:
    EX = {}
kai = M.KAI
title = f"{M.YEAR}年度 正智深谷 {kai} 英語 とてもていねいな解説"
body = cover(M, EX)
for i, D in enumerate(M.DAI):
    body += conv.build_dai(D, i + 1, EX)
html = tk.page(body).replace("</style>", CSS2 + "</style>")
hp = f"/tmp/seichi-eigo-teinei-{book}.html"
open(hp, "w").write(html)
r = subprocess.run(["node", os.path.join(HERE, "..", "nyushi_eigo_teinei", "render.js"), hp, out, title], capture_output=True, text=True)
print(r.stdout.strip(), r.stderr[-1500:])
