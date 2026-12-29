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


def ocr_page(pdf, pi, lang, psm, dpi=300):
    doc = pymupdf.open(pdf)
    pg = doc[pi]
    out = os.path.join(HERE, "ocr", os.path.basename(pdf)[:-4])
    os.makedirs(out, exist_ok=True)
    fn = os.path.join(out, "p%d.json" % pi)
    if os.path.exists(fn):
        return fn
    with tempfile.TemporaryDirectory() as td:
        png = os.path.join(td, "p.png")
        pg.get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY).save(png)
        subprocess.run(["tesseract", png, os.path.join(td, "o"), "-l", lang, "--psm", str(psm), "-c", "hocr_char_boxes=1", "hocr"],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        words = []

        class P(HTMLParser):
            cur, inc = None, False

            def handle_starttag(s, tag, a):
                a = dict(a)
                c = a.get("class", "")
                if c == "ocrx_word":
                    m = re.search(r"bbox (\d+) (\d+) (\d+) (\d+)", a.get("title", ""))
                    s.cur = [[int(v) * 72 / dpi for v in m.groups()], []]
                    words.append(s.cur)
                elif c == "ocrx_cinfo":
                    s.inc = True

            def handle_endtag(s, tag):
                s.inc = False

            def handle_data(s, d):
                if s.inc and s.cur is not None and d.strip():
                    s.cur[1].append(d.strip())
        P().feed(open(os.path.join(td, "o.hocr"), encoding="utf-8").read())
    ws = [[round(v, 1) for v in b] + ["".join(t)] for b, t in words if t]
    json.dump({"w": pg.rect.width, "h": pg.rect.height, "words": ws}, open(fn, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    return fn


if __name__ == "__main__":
    pdf, lang, psm = sys.argv[1], sys.argv[2], sys.argv[3]
    for p in sys.argv[4:]:
        print(ocr_page(pdf, int(p), lang, psm))
