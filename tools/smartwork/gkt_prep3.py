#!/usr/bin/env python3
"""GKT 数学 p.72〜78（大問35・36。2026-12-25 にもらった4つ目のスキャン）を整える：横むきの写真を起こし、ページに分け、紙のかげ・書きこみ（☆）を消して文字をこくする。
python3 gkt_prep3.py 元.png 出力フォルダ      元.png＝写真4枚を上からつないだもの（幅1406px）。座標は、左に90°起こしたあとのpx"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
import gktw, cv2, numpy as np, pymupdf
from PIL import Image, ImageDraw, ImageFont
src, out = sys.argv[1:3]; S = 2
A = np.ascontiguousarray(np.rot90(cv2.imread(src)))
ER = {1: [], 2: [(1505, 50, 1632, 172)], 3: [], 4: [(4640, 1330, 4860, 1385)], 5: [(5010, 0, 5165, 168)], 6: [], 7: []}
NO = {1: 72, 2: 73, 3: 74, 4: 75, 5: 76, 6: 77, 7: 78}          # ページ番号は全部同じ所に書きなおす（写真で切れているため）
LO = {1: (.62, .955), 2: (.5, .93), 3: (.6, .95), 4: (.5, .93), 5: (.62, .955), 6: (.52, .94), 7: (.58, .95)}
F = lambda s, b=1: ImageFont.truetype(f'/home/claude/fonts/BIZUDPGothic-{"Bold" if b else "Regular"}.ttf', round(s * S))
new = pymupdf.open()
for p in gktw.pages('m3'):
    x0, y0, x1, y1 = gktw.WIN['m3'][p]; g = A[max(0, y0 - 30):y1 + 30, x0 - 30:x1 + 30].min(2); oy = min(30, y0)
    bg = cv2.morphologyEx(cv2.resize(g, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8)); bg = cv2.resize(cv2.GaussianBlur(bg, (0, 0), 9), (g.shape[1], g.shape[0]))
    v = cv2.divide(g, bg, scale=255); v = cv2.resize(v, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC); b = cv2.GaussianBlur(v, (0, 0), 3); v = cv2.addWeighted(v, 1.9, b, -.9, 0)
    lo, hi = LO[p]; v = cv2.LUT(v, (np.clip((np.arange(256) / 255 - lo) / (hi - lo), 0, 1) ** 1.25 * 255).astype(np.uint8))
    v = v[oy * S:(oy + y1 - y0) * S, 30 * S:(30 + x1 - x0) * S].copy()
    for q in ER[p]: v[max(0, (q[1] - y0) * S):(q[3] - y0) * S, max(0, (q[0] - x0) * S):(q[2] - x0) * S] = 255
    H, W = v.shape; n, lb, st, _ = cv2.connectedComponentsWithStats((v < 225).astype(np.uint8), connectivity=8)
    for i in range(1, n):
        x, y, w, h, ar = st[i]
        if ar <= 60 and max(w, h) < 14 and (v[max(0, y - 22):y + h + 22, max(0, x - 22):x + w + 22] < 225).sum() <= ar + 2 or (x <= 2 or x + w >= W - 2 or y + h >= H - 2 or y <= 2) and ar > 20: v[lb == i] = 255
    im = Image.fromarray(v); d = ImageDraw.Draw(im); P = lambda x, y: ((x - x0) * S, (y - y0) * S)
    if p == 2: d.text(P(1540, 137), '(2)', 30, F(19, 0), anchor='lm'); d.text(P(1617, 139), '二', 25, F(23, 0), anchor='mm')
    if p == 5: d.rectangle([*P(5055, 20), *P(5150, 92)], outline=30, width=3); d.text(P(5102, 57), '36', 20, F(34), anchor='mm')
    d.text((W / 2, H - 20 * S), f'◇◆◇　{NO[p]}　◇◆◇', 20, F(19), anchor='mm')
    im.save('/tmp/gp3.jpg', quality=62); q = new.new_page(width=595, height=595 * H / W); q.insert_image(q.rect, filename='/tmp/gp3.jpg')
new.set_metadata({'title': 'GKT2026 学力アップ問題集 中2 数学 p.72〜78'}); f = os.path.join(out, gktw.FILE['m3']); new.save(f, garbage=4, deflate=True); print(f, len(new), os.path.getsize(f) // 1024, 'KB')
