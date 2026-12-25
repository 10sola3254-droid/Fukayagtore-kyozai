#!/usr/bin/env python3
"""GKT 数学 p.16（大問15）・p.64〜67（大問33）を整える（2026-12-25 にもらった5つ目のスキャン。3ページの写真。1ページ目の左＝p.15 は前からあるので使わない）。
python3 gkt_prep4.py 元.pdf 出力フォルダ      座標は、写真を起こしたあとのpx（gktw の m4）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
import gktw, cv2, numpy as np, pymupdf
from PIL import Image, ImageDraw, ImageFont
src, out = sys.argv[1:3]; S = 1.5; doc = pymupdf.open(src)
def img(i, k): return np.ascontiguousarray(np.rot90(cv2.imdecode(np.frombuffer(doc.extract_image(doc[i].get_images()[0][0])['image'], np.uint8), 1), k))
I = [img(0, 1), img(1, 0), img(2, 3)]; SRC = {1: 0, 2: 1, 3: 1, 4: 2, 5: 2}; NO = {1: 16, 2: 64, 3: 65, 4: 66, 5: 67}
ER = {1: [(2200, 780, 2420, 890), (1905, 255, 1938, 290)], 2: [(55, 0, 279, 335)], 4: [(292, 575, 320, 602)]}
LO = {1: (.66, .9), 2: (.5, .9), 3: (.6, .92), 4: (.6, .92), 5: (.7, .95)}
F = lambda s, b=1: ImageFont.truetype(f'/home/claude/fonts/BIZUDPGothic-{"Bold" if b else "Regular"}.ttf', round(s * S))
R = lambda v: round(v * S)
new = pymupdf.open()
for p in gktw.pages('m4'):
    x0, y0, x1, y1 = gktw.WIN['m4'][p]; g = I[SRC[p]][y0 - 40:y1 + 40, x0 - 40:x1 + 40].min(2)
    bg = cv2.morphologyEx(cv2.resize(g, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), cv2.MORPH_CLOSE, np.ones((19, 19), np.uint8)); bg = cv2.resize(cv2.GaussianBlur(bg, (0, 0), 7), (g.shape[1], g.shape[0]))
    v = cv2.divide(g, bg, scale=255); v = cv2.resize(v, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC); v = cv2.addWeighted(v, 2.0, cv2.GaussianBlur(v, (0, 0), 4), -1.0, 0)
    lo, hi = LO[p]; v = cv2.LUT(v, (np.clip((np.arange(256) / 255 - lo) / (hi - lo), 0, 1) ** 1.15 * 255).astype(np.uint8)); v = v[R(40):R(40 + y1 - y0), R(40):R(40 + x1 - x0)].copy()
    for q in ER.get(p, []): v[max(0, R(q[1] - y0)):max(0, R(q[3] - y0)), max(0, R(q[0] - x0)):max(0, R(q[2] - x0))] = 255
    H, W = v.shape; n, lb, st, _ = cv2.connectedComponentsWithStats((v < 225).astype(np.uint8), connectivity=8)
    for i in range(1, n):
        x, y, w, h, ar = st[i]
        if ar <= (0 if p == 4 else 70) and max(w, h) < 16 and (v[max(0, y - 24):y + h + 24, max(0, x - 24):x + w + 24] < 225).sum() <= ar + 2 or (x <= 2 or x + w >= W - 2 or y + h >= H - 2 or y <= 2) and ar > 20: v[lb == i] = 255
    im = Image.fromarray(v); d = ImageDraw.Draw(im); P = lambda x, y: ((x - x0) * S, (y - y0) * S)
    if p == 1: d.text(P(1928, 274), '下', 30, F(25, 0), anchor='mm')
    if p == 2: d.rectangle([*P(90, 205), *P(230, 290)], outline=30, width=3); d.text(P(160, 249), '33', 20, F(44), anchor='mm')
    d.text((W / 2, H - R(26)), f'◇◆◇　{NO[p]}　◇◆◇', 20, F(27), anchor='mm')
    im.save('/tmp/gp4.jpg', quality=60); q = new.new_page(width=595, height=595 * H / W); q.insert_image(q.rect, filename='/tmp/gp4.jpg')
new.set_metadata({'title': 'GKT2026 学力アップ問題集 中2 数学 p.16・p.64〜67'}); f = os.path.join(out, gktw.FILE['m4']); new.save(f, garbage=4, deflate=True); print(f, len(new), os.path.getsize(f) // 1024, 'KB')
