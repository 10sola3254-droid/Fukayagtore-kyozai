# -*- coding: utf-8 -*-
"""農三 英語「とてもていねいな解説」
使い方: python3 build.py 2026_1 out.pdf
y{key}/d1.py〜d5.py（CARDS）をつなげ、表紙をつけて PDF にする。
解説解答.md の英語の正答と1問ずつ照合し、ちがえば止まる。"""
import sys, os, re, subprocess, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
key, out = sys.argv[1], sys.argv[2]
year, kai = key.split("_")
import nt
nt.KEY = key
sys.path.insert(0, os.path.join(HERE, f"y{key}"))
body = "".join("".join(importlib.import_module(f"d{i}").CARDS) for i in range(1, 6))
title = f"東京農大三 {year}年度 第{kai}回 英語 とてもていねいな解説"
html = nt.page(nt.cover(title, f"東京農業大学第三高校 {year}年度 第{kai}回 英語　大問1〜5") + '<div class="np"></div>' + body)
t = open(f"/mnt/project-files/農三_文字起こし/{year}/{year}_第{kai}回_解説解答.md").read()
t = t[t.index("### 英語解答"):]
rows = re.findall(r"\| ［枠：(\d)］ \| (.+?) \|", t)[:5]
official = [x for _, r in rows for x in re.findall(r"[①②③④⑤⑥]", r)]
mine = nt.kv_answers(html)
print("正答:", "".join(official)); print("解説:", "".join(mine))
if official != mine and not (os.environ.get("PARTIAL") and official[:len(mine)] == mine):
    for i, (a, b) in enumerate(zip(official, mine), 1):
        if a != b: print("  ちがう", i, a, b)
    sys.exit("正答と合わない")
print("照合OK", len(mine), "問")
hp = f"/tmp/nousan-eigo-teinei-{key}.html"
open(hp, "w").write(html)
r = subprocess.run(["node", os.path.join(HERE, "render.js"), hp, out, title], capture_output=True, text=True)
print(r.stdout.strip(), r.stderr[-1500:])
