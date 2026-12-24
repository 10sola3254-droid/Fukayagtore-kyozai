#!/usr/bin/env python3
"""スキャンの元PDF（1見開き＝2ページ×38）から、Section ごとの問題PDF（2ページ）と位置データ .daimon.json を作る。
   python3 make_mondai.py 元.pdf 出力フォルダ [--check 画像フォルダ]"""
import sys, os, io, json
import pymupdf
from PIL import Image, ImageDraw, ImageOps
from marks import table, study_y, DNAME, SET, PRE, GRADE
W, H = 910, 1286          # 110dpi の A4（marks.py の座標のもと）
OX, OY = (.03 * W, .03 * H) if SET == "2" else (0, 0)   # 中1 の座標はページ全体の画像のまま
SC, MX, MY = .94, .06, .012   # 左に「解」ボタンの余白をとる


def upright(page):
    pm = page.get_pixmap(dpi=165)
    im = Image.frombytes("RGB", (pm.width, pm.height), pm.samples)
    return im.rotate(90 if SET == "2" else 270, expand=True) if im.width > im.height else im


def main():
    src, out = sys.argv[1:3]
    chk = sys.argv[4] if len(sys.argv) > 4 else None
    doc = pymupdf.open(src)
    for i, (sec, ds) in enumerate(table().items()):
        new = pymupdf.open()
        for k in (0, 1):
            im = upright(doc[i * 2 + k])
            w, h = im.size
            land = doc[i * 2 + k].rect.width > doc[i * 2 + k].rect.height
            d = ImageDraw.Draw(im)      # スキャンアプリの透かしを消す
            if land: d.rectangle([w * .955, 0, w, h * .2] if SET == "2" else [0, h * .78, w * .04, h], fill="white")
            else: d.rectangle([w * .82, h * .968, w, h], fill="white")
            if k == 1: d.rectangle([0, 0, w * .26, h * .034], fill="white")   # 指の写りこみ
            b = io.BytesIO(); im.save(b, "JPEG", quality=62)
            pg = new.new_page(width=595, height=842)
            pg.insert_image(pymupdf.Rect(595 * MX, 842 * MY, 595 * (MX + SC), 842 * (MY + SC)), stream=b.getvalue())
        marks, nav, btn = [], [], []
        fx = lambda x: round(MX + SC * (x + OX) / W, 4)
        fy = lambda y: round(MY + SC * (y + OY) / H, 4)
        for d, y in zip((4, 5), study_y(sec)):      # 左ページの Study・Check（study_y は、できた問題PDFの 118dpi の px）
            y0 = round(y / 1380 - .012, 4)
            marks.append([1, y0, d, 0]); nav.append([1, y0, d, 0, DNAME[d]]); btn.append([1, fx(0), round(y / 1380, 4), d, 0, DNAME[d]])
        for d, y, L in ds:
            if d > 3: continue
            y0 = max(0, fy(y) - .012)
            marks.append([2, y0, d, 0]); nav.append([2, y0, d, 0, DNAME[d]])
            if not L: btn.append([2, fx(0), fy(y), d, 0, DNAME[d]])
            for c, lb, x, yy in L:
                m = max(0, fy(yy) - .014)
                marks.append([2, m, d, c]); nav.append([2, m, d, c, lb]); btn.append([2, fx(x), fy(yy), d, c, lb])
        name = f"{PRE}-{sec}-mondai"
        new.set_metadata({"title": f"スマートワーク{GRADE} Section {sec} 問題"})
        new.save(f"{out}/{name}.pdf", garbage=4, deflate=True)
        json.dump({"keep": True, "pages": [4, 1], "marks": marks, "nav": nav, "btn": btn},
                  open(f"{out}/{name}.daimon.json", "w"), ensure_ascii=False, separators=(",", ":"))
        if chk:
            pm = new[1].get_pixmap(dpi=75)
            im = Image.frombytes("RGB", (pm.width, pm.height), pm.samples); dr = ImageDraw.Draw(im)
            for p, x, y, d, c, lb in btn:
                X, Y = x * im.width, y * im.height
                dr.ellipse([X - 12, Y - 6, X, Y + 6], outline="red", width=2); dr.text((X - 22, Y - 5), str(c), fill="blue")
            im.save(f"{chk}/{sec}.png")
    print("OK", i + 1)


main()
