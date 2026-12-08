# -*- coding: utf-8 -*-
"""農三 英語くわしい解説
python3 build.py 2026_1 out.pdf  → y2026_1/d1〜d5.py から HTML を作り、Chrome（playwright）で PDF にする。
解説解答.md の正答と1問ずつ照合して、ちがえば止まる。"""
import sys, os, subprocess, importlib, re
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
key = sys.argv[1]; year, kai = key.split("_")
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, f"y{key}"))
import core
from common import *
core.CSS += CSS_ADD
body = ""
for i in range(1, 6):
    m = f"d{i}"
    D = getattr(importlib.import_module(m), m.upper())
    body += daihead(D["n"], D["title"], D["pt"], first=(i == 1 or D.get("cont", False))) + D["head"] + "".join(D["qs"])
html = core.page(body)
# 正答照合
src = f"/mnt/project-files/農三_文字起こし/{year}/{year}_第{kai}回_解説解答.md"
t = open(src).read()
t = t[t.index("### 英語解答"):]
rows = re.findall(r"\| ［枠：(\d)］ \| (.+?) \|", t)[:5]
official = [x for _, r in rows for x in re.findall(r"[①②③④⑤⑥]", r)]
mine = build_answers(html)
print("正答:", "".join(official)); print("解説:", "".join(mine))
if official != mine:
    for i, (a, b) in enumerate(zip(official, mine), 1):
        if a != b: print("  ちがう", i, a, b)
    sys.exit("正答と合わない")
print("照合OK", len(mine), "問")
html_path = f"/tmp/nousan_eigo_{key}.html"
open(html_path, "w").write(html)
out = sys.argv[2] if len(sys.argv) > 2 else f"/tmp/nousan_eigo_{key}.pdf"
title = f"東京農業大学第三高校 {year}年度 第{kai}回 英語 くわしい解説"
r = subprocess.run(["node", "render.js", html_path, out, title], capture_output=True, text=True)
print(r.stdout.strip(), r.stderr[-500:])
