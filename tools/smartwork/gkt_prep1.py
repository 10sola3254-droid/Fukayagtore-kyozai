#!/usr/bin/env python3
"""GKT 中2 数学 p.1〜35 のスキャンを整える：生徒の書きこみ（えんぴつ・赤ペン）を消し、書きこみと重なって読めない所だけ同じ文字・線をかき直す。
python3 gkt_prep1.py 元.pdf 出力フォルダ      座標はページの幅を900にしたもの"""
import sys, os, io, numpy as np, cv2, pymupdf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src'))
import gktw
from PIL import Image, ImageDraw, ImageFont
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
src, out = sys.argv[1:3]; S = 5 / 3; W0 = 1500
RY = [240, 278, 318, 358, 397, 437, 477, 516, 556, 596, 636, 676, 715, 755, 795, 834, 874]; CX = [190, 270, 351, 432, 512, 592, 673]
cell = [(CX[c] + 4, RY[r] + 297, CX[c + 1] - 3, RY[r + 1] + 292) for r in range(16) for c in (0, 2, 3, 5) if not (r == 15 and c >= 3)]
ER = {1: [(600, 300, 720, 392)] + cell, 2: [(300, 365, 470, 490)], 3: [(370, 285, 590, 390)], 4: [(140, 160, 745, 300)], 5: [(370, 268, 580, 375)], 6: [(312, 230, 580, 315)], 7: [(355, 288, 700, 392)],
      8: [(160, 135, 305, 292), (170, 280, 420, 385), (300, 238, 420, 300)], 9: [(430, 495, 560, 600)], 10: [(305, 375, 560, 475)], 11: [(420, 80, 740, 192), (420, 325, 680, 540)], 12: [(285, 207, 420, 300)], 14: [(365, 640, 470, 765)], 15: [(300, 636, 570, 735)],
      16: [(585, 245, 810, 355)], 19: [(250, 455, 440, 550)], 20: [(385, 390, 530, 555), (0, 0, 75, 300)], 21: [(110, 1022, 490, 1140)], 22: [(600, 1000, 725, 1115)], 23: [(222, 838, 604, 908)], 25: [(192, 840, 227, 899), (90, 1053, 222, 1175)],
      27: [(0, 1152, 900, 1302)], 29: [(165, 266, 480, 354)], 30: [(150, 1070, 900, 1323)], 31: [(130, 1083, 900, 1212)], 32: [(400, 830, 860, 960)], 33: [(90, 705, 900, 900)], 34: [(234, 872, 724, 905), (214, 905, 724, 1072), (200, 1101, 880, 1150), (748, 1000, 885, 1150), (205, 878, 236, 904)]}
F = lambda z, b=0: ImageFont.truetype(f'/home/claude/fonts/BIZUDPGothic-{"Bold" if b else "Regular"}.ttf', round(z * S))
def fix(p, d, im):
    P = lambda *a: [v * S for v in a]
    if p == 4:
        d.text(P(167, 182), '下の１から９までの数の中から素数をすべて選び、選んだ数のマー', 20, F(17.3), anchor='lm'); d.text(P(150, 212), 'ク欄を黒く塗りつぶしなさい。', 20, F(17.3), anchor='lm')
        for i in range(9): x = 288 + 41 * i; d.ellipse(P(x - 11, 247, x + 11, 277), outline=40, width=2); d.text(P(x, 262), str(i + 1), 20, F(17), anchor='mm')
    if p == 8:
        f = plt.figure(figsize=(3, 1), dpi=300); plt.rcParams['mathtext.fontset'] = 'cm'; f.text(.02, .5, r'$12\left(\frac{x}{4}+\frac{y}{6}\right)$', size=20, va='center'); b = io.BytesIO(); f.savefig(b, bbox_inches='tight', pad_inches=0); g = Image.open(b).convert('L'); a = np.array(g); ys, xs = np.where(a < 128); g = g.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
        w = round(128 * S); g = g.resize((w, round(g.height * w / g.width)), Image.LANCZOS); im.paste(g, (round(172 * S), round(213 * S - g.height / 2)))
    if p == 25: d.text(P(213, 868), 'ア', 15, F(15, 1), anchor='mm')
    if p in (27,): d.text(P(429, 1284), '◇◆◇　28　◇◆◇', 20, F(19, 1), anchor='mm')
    if p == 34: d.text(P(218, 891), '＝', 20, F(14), anchor='mm')
    if p == 30:
        d.text(P(214, 1085), '＝', 20, F(14), anchor='mm'); w = 3
        def dash(x0, y0, x1, y1):
            n = int(max(abs(x1 - x0), abs(y1 - y0)) / 7)
            for i in range(n): t, u = i / n, (i + .6) / n; d.line(P(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u), fill=30, width=2)
        dash(187, 1070, 187, 1201); dash(714, 1070, 714, 1201); dash(187, 1201, 714, 1201)
        d.line(P(168, 1069, 168, 1206), fill=30, width=w); d.line(P(730, 1069, 730, 1206), fill=30, width=w); d.line(P(180, 1218, 718, 1218), fill=30, width=w); d.arc(P(168, 1194, 192, 1218), 90, 180, fill=30, width=w); d.arc(P(706, 1194, 730, 1218), 0, 90, fill=30, width=w)
doc = pymupdf.open(src); new = pymupdf.open()
for p in gktw.pages('m1'):
    pg = doc[p - 1]; m = pg.get_pixmap(matrix=pymupdf.Matrix(W0 / pg.rect.width, W0 / pg.rect.width)); a = np.frombuffer(m.samples, np.uint8).reshape(m.height, m.width, m.n)[:, :, :3].copy()
    r, gb = a[:, :, 0].astype(int), a[:, :, 1:].astype(int).max(2); red = ((r - gb) > 28).astype(np.uint8)
    if p in (10, 32, 33, 34): a[cv2.dilate(red, np.ones((5, 5), np.uint8)) > 0] = np.maximum(a[:, :, :1], 0).repeat(3, 2)[cv2.dilate(red, np.ones((5, 5), np.uint8)) > 0]
    g = a[:, :, 0].copy() if p in (10, 32, 33, 34) else a.min(2) if p != 1 else a[:, :, 1].copy()
    bg = cv2.morphologyEx(cv2.resize(g, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8)); bg = cv2.resize(cv2.GaussianBlur(bg, (0, 0), 9), (g.shape[1], g.shape[0])).astype(np.float32)
    lo, hi = (.35, .82) if p in (10, 32, 33, 34) else (.5, 1) if p in (7, 9) else (.35, .92)
    g = (np.clip((g / np.maximum(bg, 90) - lo) / (hi - lo), 0, 1) * 255).astype(np.uint8)
    for q in ER.get(p, []): q = [max(0, round(t * S)) for t in q]; g[q[1]:q[3], q[0]:q[2]] = 255
    im = Image.fromarray(g); fix(p, ImageDraw.Draw(im), im); x0, y0, x1, y1 = [round(t * S) for t in gktw.WIN['m1'][p]]; g = np.array(im)[y0:y1, x0:x1].copy(); H, W = g.shape
    n, lb, st, _ = cv2.connectedComponentsWithStats((g < 215).astype(np.uint8), connectivity=8)
    for i in range(1, n):
        x, y, w, h, ar = st[i]
        if ar <= 20 and (g[max(0, y - 16):y + h + 16, max(0, x - 16):x + w + 16] < 215).sum() <= ar + 2: g[lb == i] = 255; continue      # まわりに何もない点だけ消す（点線は残す）
        if ((x <= 2 or y <= 2 or x + w >= W - 2 or y + h >= H - 2) and ar > 20) or ((x + w > W * .95 or x < W * .012 or y < H * .03) and (h > 45 * S and w < 16 * S or w > 45 * S and h < 16 * S)): g[lb == i] = 255
    Image.fromarray(g).save('/tmp/gp1.jpg', quality=60, optimize=True); q = new.new_page(width=595, height=595 * H / W); q.insert_image(q.rect, filename='/tmp/gp1.jpg')
new.set_metadata({'title': 'GKT2026 学力アップ問題集 中2 数学 p.1〜35'}); f = os.path.join(out, gktw.FILE['m1']); new.save(f, garbage=4, deflate=True); print(f, len(new), os.path.getsize(f) // 1024, 'KB')
