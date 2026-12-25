#!/usr/bin/env python3
"""英語の学校ワーク：ページ画像（幅760px）に、□の位置と y の目もりを書いて確かめる。 python3 eigo_ruler.py 2k 出力フォルダ [ページ…]"""
import sys, os, json
import pymupdf
from PIL import Image, ImageDraw
from eigo_box import boxes, H
def pages(k):
    o = []
    for f, n in json.load(open(f'{H}/src/e{k}.src.json')): o += [(f, p) for p in range(1, n + 1)]
    return o
if __name__ == '__main__':
    k, out = sys.argv[1:3]; P = pages(k); want = [int(x) for x in sys.argv[3:]] or range(1, len(P) + 1); docs = {}
    for g in want:
        f, p = P[g - 1]; d = docs.setdefault(f, pymupdf.open(f'{H}/../../public/materials/{f}')); pg = d[p - 1]; z = 760 / pg.rect.width
        px = pg.get_pixmap(matrix=pymupdf.Matrix(z, z)); im = Image.frombytes('RGB', (px.width, px.height), px.samples); dr = ImageDraw.Draw(im)
        for y in range(0, im.height, 50): dr.line([0, y, 14 if y % 100 else 26, y], fill='blue', width=2); dr.text((2, y + 1), str(y), fill='blue')
        for x, y in boxes(pg): dr.rectangle([x - 7, y - 7, x + 7, y + 7], outline='red', width=2); dr.text((x - 44, y - 5), f'{round(x)},{round(y)}', fill='red')
        im.save(f'{out}/r{k}-{g}.jpg', quality=72)
    print('OK', len(list(want)))
