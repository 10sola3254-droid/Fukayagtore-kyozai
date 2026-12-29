# -*- coding: utf-8 -*-
"""画像だけの問題用紙を OCR して、語ごとの位置を ocr/<PDF名>/p<ページ>.json に保存する（読み方マップ用）。
  python3 ocr_pages.py ../../public/materials/xxx-mondai.pdf eng 6 3 4 5     # 英語（横書き）：言語 eng・psm 6・ページ（0はじまり）
  python3 ocr_pages.py ../../public/materials/xxx-mondai.pdf jpn_vert 5 0 1 2 # 国語（縦書き）
保存する形：{"w": 幅pt, "h": 高さpt, "words": [[x0,y0,x1,y1,"文字"], …]}（単位は pt）。要 tesseract。"""
import json
import os
import re
import subprocess
import sys
import tempfile
from html.parser import HTMLParser

import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))


def tiers(pm):
    """縦書きのページを段に分ける → 切る y（px）のリスト。ページの横はば全部が白い帯（8pt以上）を、まん中あたりでさがす。"""
    import numpy as np
    a = np.frombuffer(pm.samples, dtype=np.uint8).reshape(pm.height, pm.width)
    ink = a < 150
    H, W = ink.shape
    rows = ink[:, int(W * 0.08):int(W * 0.92)].sum(axis=1)
    ys = np.where(rows > W * 0.004)[0]
    if len(ys) < 50:
        return [0, H]
    top, bot = ys[0], ys[-1]
    blank = rows <= W * 0.0015
    need = int(8 * pm.height / 842)
    cuts, y = [], int(top + (bot - top) * 0.2)
    end = int(top + (bot - top) * 0.8)
    while y < end:
        if blank[y]:
            y2 = y
            while y2 < end and blank[y2]:
                y2 += 1
            if y2 - y >= need:
                cuts.append((y + y2) // 2)
            y = y2
        else:
            y += 1
    return [0] + cuts + [H]


def strips(pm):
    """縦書きのページを、列のかたまり（たてに白いすき間で分かれる帯）に切る → [(x0, y0, x1, y1)]（右から）。
    ページ全体で読むと列を落とすことがある（古文・ふりがなの多いページ）ので、帯ごとに読む方法も使う。"""
    import numpy as np
    a = np.frombuffer(pm.samples, dtype=np.uint8).reshape(pm.height, pm.width)
    H, W = a.shape
    ink = a < 150
    y0, y1 = int(H * 0.045), int(H * 0.925)
    on = ink[y0:y1].sum(axis=0) > 2
    k = max(2, int(1.2 * pm.height / 842))
    cols, x = [], 0
    while x < W:
        if on[x]:
            x2 = x
            while x2 < W and (on[x2] or on[x2:x2 + k].any()):
                x2 += 1
            cols.append((x, x2))
            x = x2
        else:
            x += 1
    if not cols:
        return []
    ws = sorted(c[1] - c[0] for c in cols)
    med = ws[len(ws) // 2]
    out = []
    for x0, x1 in cols:
        if x1 - x0 < med * 0.6 or x0 < W * 0.03 or x1 > W * 0.975:
            continue
        rows = np.where(ink[y0:y1, x0:x1].sum(axis=1) > 0)[0]
        if len(rows) < 5:
            continue
        out.append((max(0, x0 - 14), max(0, y0 + rows[0] - 14), min(W, x1 + 14), min(H, y0 + rows[-1] + 14)))
    return out[::-1]


def ocr_page(pdf, pi, lang, psm, dpi=300, mode="b"):
    doc = pymupdf.open(pdf)
    pg = doc[pi]
    out = os.path.join(HERE, "ocr", os.path.basename(pdf)[:-4])
    os.makedirs(out, exist_ok=True)
    fn = os.path.join(out, "p%d%s.json" % (pi, "" if mode == "b" else mode))
    if os.path.exists(fn):
        return fn
    with tempfile.TemporaryDirectory() as td:
        pm = pg.get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY)
        cuts = tiers(pm) if "vert" in lang else [0, pm.height]     # 縦書き：上段・下段に分けて読む
        words = []
        from PIL import Image
        im = Image.frombytes("L", (pm.width, pm.height), pm.samples)
        boxes = [(0, cuts[k], pm.width, cuts[k + 1]) for k in range(len(cuts) - 1)]
        if mode == "c":                                           # 列のかたまりごとに読む
            boxes = strips(pm)
        offs = []
        for k, bx in enumerate(boxes):
            png = os.path.join(td, "p%d.png" % k)
            im.crop(bx).save(png)
            subprocess.run(["tesseract", png, os.path.join(td, "o%d" % k), "-l", lang, "--psm", str(psm), "-c", "hocr_char_boxes=1", "hocr"],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            offs.append((bx[0], bx[1]))

        class P(HTMLParser):
            cur, inc = None, False

            def handle_starttag(s, tag, a):
                a = dict(a)
                c = a.get("class", "")
                if c == "ocrx_word":
                    m = re.search(r"bbox (\d+) (\d+) (\d+) (\d+)", a.get("title", ""))
                    v = [int(x) for x in m.groups()]
                    v[0] += s.off[0]
                    v[2] += s.off[0]
                    v[1] += s.off[1]
                    v[3] += s.off[1]
                    s.cur = [[x * 72 / dpi for x in v], []]
                    words.append(s.cur)
                elif c == "ocrx_cinfo":
                    s.inc = True

            def handle_endtag(s, tag):
                s.inc = False

            def handle_data(s, d):
                if s.inc and s.cur is not None and d.strip():
                    s.cur[1].append(d.strip())
        for k, off in enumerate(offs):
            ps = P()
            ps.off = off
            ps.feed(open(os.path.join(td, "o%d.hocr" % k), encoding="utf-8").read())
    ws = [[round(v, 1) for v in b] + ["".join(t)] for b, t in words if t]
    json.dump({"w": pg.rect.width, "h": pg.rect.height, "words": ws}, open(fn, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    return fn


if __name__ == "__main__":
    pdf, lang, psm = sys.argv[1], sys.argv[2], sys.argv[3]
    for p in sys.argv[4:]:
        print(ocr_page(pdf, int(p), lang, psm))
