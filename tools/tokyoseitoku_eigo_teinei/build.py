# -*- coding: utf-8 -*-
"""使い方: python3 build.py 2026 out.pdf
yYYYY/cover.py（COVER, TITLE）と d1.py〜d7.py（CARDS）をつなげて PDF にする。
1問が次のページに少しだけはみ出したら、その問題だけ少し小さくして作り直す（最大3回）。"""
import sys, os, re, subprocess, importlib
import pymupdf
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
y, out = sys.argv[1], sys.argv[2]
d = os.path.join(HERE, f"y{y}")
sys.path.insert(0, d)
import ts
cv = importlib.import_module("cover")
mods = sys.argv[3].split(",") if len(sys.argv) > 3 else sorted(m[:-3] for m in os.listdir(d) if re.match(r"d\d\.py$", m))
loaded = {}


def render():
    body = cv.COVER
    for m in mods:
        if m in loaded:
            importlib.reload(loaded[m])
        else:
            loaded[m] = importlib.import_module(m)
        body += "".join(loaded[m].CARDS)
    hp = f"/tmp/ts-eigo-teinei-{y}.html"
    open(hp, "w").write(ts.page(body))
    r = subprocess.run(["node", os.path.join(HERE, "render.js"), hp, out, cv.TITLE], capture_output=True, text=True)
    if "ok" not in r.stdout:
        print(r.stdout, r.stderr[-2000:])


def spills():
    """次のページにはみ出した問題 (大問, 小問) と、はみ出しの量（ページの割合）"""
    doc = pymupdf.open(out)
    cur, res = None, {}
    pat = re.compile(r"^大問(\d) \((\d+)\)")
    for p in doc:
        bl = sorted([b for b in p.get_text("blocks") if 40 < b[1] < p.rect.height - 40], key=lambda b: b[1])
        if not bl:
            continue
        first = bl[0][4].strip()
        m = pat.match(first)
        if m:
            cur = (int(m.group(1)), int(m.group(2)))
        elif not first.startswith("大問") and cur and p.number > 0:
            res[cur] = max(b[3] for b in bl) / p.rect.height
        for b in bl[1:]:
            m = pat.match(b[4].strip())
            if m:
                cur = (int(m.group(1)), int(m.group(2)))
    return res


for it in range(4):
    render()
    sp = {k: v for k, v in spills().items() if v < 0.45}
    if not sp:
        break
    for k in sp:
        ts.TIGHT[k] = min(3, ts.TIGHT.get(k, 0) + 1)
print("pages", len(pymupdf.open(out)), "tight", dict(ts.TIGHT), "残りのはみ出し", spills())
