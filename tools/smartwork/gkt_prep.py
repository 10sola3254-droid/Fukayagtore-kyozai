#!/usr/bin/env python3
"""スキャン（CamScanner）を整える：向き・白くする・書きこみ／指／黒いふちを消す → public/materials の3つのPDF。
python3 gkt_prep.py 本 元.pdf 出力フォルダ   本＝rika / math / koku"""
import sys, os, numpy as np, cv2, pymupdf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src'))
import gktw
from PIL import Image, ImageDraw, ImageFont
b, src, out = sys.argv[1:4]; D = 180; S = D / 110
ROT = {}
if b == 'koku':
    ROT = {p: 90 for p in (*range(3, 17), 42, 43)}; ROT.update({p: 270 for p in range(35, 42)})
if b == 'math': ROT = {14: 270, 15: 270}
K = 40, 30
# 消す四角（110dpi）
ER = {'rika': {2: [(253, 947, 379, 986), (253, 991, 379, 1028), (641, 949, 697, 986), (733, 949, 846, 986), (647, 993, 699, 1031), (733, 993, 787, 1031), (647, 1037, 699, 1070), (733, 1037, 787, 1070), (424, 948, 580, 1072)],
  3: [(334, 374, 424, 410), (461, 374, 517, 411), (554, 374, 676, 409), (153, 651, 805, 734), (492, 636, 805, 655), (651, 1101, 811, 1139)], 4: [(220, 620, 674, 658)]},
 'koku': {5: [(322, 236, 366, 935), (274, 236, 317, 935)], 18: [(329, 304, 360, 356), (296, 306, 327, 360)], 69: [(0, 0, 225, 215)]}, 'math': {}}[b]
RING = {}
NUM = {2: [(216, 172, 1)], 3: [(124, 80, 2), (127, 497, 3), (133, 788, 4)], 4: [(182, 161, 1), (182, 837, 2)], 5: [(107, 81, 3), (108, 667, 4)], 6: [(147, 167, 1), (149, 771, 2)], 7: [(110, 73, 3), (116, 742, 4)], 8: [(206, 187, 1), (204, 661, 2)], 9: [(138, 107, 3), (140, 586, 4)]} if b == 'rika' else {}
DIG = {4: [(592, 217, '2'), (275, 214, '3')], 40: [(660, 229, '2'), (628, 229, '3'), (597, 229, '4')], 41: [(642, 228, '1'), (550, 228, '4')]} if b == 'koku' else {}
doc = pymupdf.open(src); new = pymupdf.open()
F = lambda z: ImageFont.truetype('/home/claude/fonts/BIZUDPGothic-Bold.ttf', int(z * S))
for p in gktw.pages(b):
    pg = doc[p - 1]; pm = pg.get_pixmap(dpi=D); a = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.width, pm.n)[:, :, :3].copy()
    r = ROT.get(p, 0)
    if r: a = np.ascontiguousarray(np.rot90(a, r // 90))
    g = a.min(axis=2) if b != 'koku' else a[:, :, 0].copy()          # 赤い線は消える
    bg = cv2.morphologyEx(cv2.resize(g, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), cv2.MORPH_CLOSE, np.ones((19, 19), np.uint8)); bg = cv2.resize(cv2.GaussianBlur(bg, (0, 0), 9), (g.shape[1], g.shape[0])).astype(np.float32)
    v = g / np.maximum(bg, 90); lo, hi = (.35, .93) if b != 'koku' else (.35, .9)
    if p == 69 and b == 'koku': lo, hi = .25, .99
    v = np.clip((v - lo) / (hi - lo), 0, 1); x0, y0, x1, y1 = [round(t * S) for t in gktw.WIN[b][p]]
    g = (v * 255).astype(np.uint8)
    for q in ER.get(p, []): q = [round(t * S) for t in q]; g[q[1]:q[3], q[0]:q[2]] = 255
    for cx, cy in RING.get(p, []):
        m = np.zeros_like(g); cv2.circle(m, (round(cx * S), round(cy * S)), round(13 * S), 255, round(9 * S)); g[m > 0] = 255
    im = Image.fromarray(g); d = ImageDraw.Draw(im)
    for cx, cy, t in NUM.get(p, []): d.ellipse([(cx - 10) * S, (cy - 10) * S, (cx + 10) * S, (cy + 10) * S], fill=20); d.text((cx * S, cy * S), str(t), 255, F(14), anchor='mm')
    for cx, cy, t in DIG.get(p, []): d.rectangle([(cx - 14) * S, (cy - 13) * S, (cx + 12) * S, (cy + 13) * S], fill=255); d.text((cx * S, cy * S), t, 20, F(14), anchor='mm')
    if b == 'koku' and p == 5: d.ellipse([(418 - 11) * S, (615 - 12) * S, (418 + 11) * S, (615 + 12) * S], fill=255); d.ellipse([(418 - 7) * S, (615 - 8) * S, (418 + 7) * S, (615 + 8) * S], outline=30, width=2); d.text((418 * S, 615 * S), 'C', 20, F(9), anchor='mm')
    if b == 'rika' and p == 2:          # 天気図記号の解答欄をかき直す
        import math
        for k in range(8):
            u = math.radians(45 * k); 
            for t in range(16, 56, 6): d.line([(516 + t * math.cos(u)) * S, (1011 + t * math.sin(u)) * S, (516 + (t + 3) * math.cos(u)) * S, (1011 + (t + 3) * math.sin(u)) * S], fill=60, width=2)
        d.ellipse([505 * S, 1000 * S, 527 * S, 1022 * S], outline=30, width=3); d.text((436 * S, 958 * S), '北', 20, F(12), anchor='mm'); d.line([436 * S, 968 * S, 436 * S, 1006 * S], fill=30, width=2); d.line([428 * S, 990 * S, 444 * S, 990 * S], fill=30, width=2); d.polygon([(436 * S, 966 * S), (432 * S, 975 * S), (436 * S, 973 * S)], fill=30)
    g = np.array(im)[y0:y1, x0:x1].copy(); H, W = g.shape
    # 黒いふち（スキャンのはし・ページのかげ）を消す：はしに接する大きなかたまり・細長い線
    n, lb, st, _ = cv2.connectedComponentsWithStats((g < 200).astype(np.uint8), connectivity=8)
    for i in range(1, n):
        x, y, w, h, ar = st[i]; edge = x <= 2 or y <= 2 or x + w >= W - 2 or y + h >= H - 2
        near = x + w > W * .94 or x < W * .035
        if b == 'rika' and (x + w >= W - 2 or w * h > 9000): continue
        if (edge and ar > 40) or (near and h > 60 * S and w < 14 * S) or ar <= 5: g[lb == i] = 255
    path = f'/tmp/gp.jpg'; Image.fromarray(g).save(path, quality=58, optimize=True)
    h = 595 * H / W; q = new.new_page(width=595, height=h); q.insert_image(q.rect, filename=path)
new.set_metadata({'title': {'rika': '川本中2年 理科 冬休み課題', 'math': 'GKT2026 学力アップ問題集 中2 数学', 'koku': 'GKT2026 学力アップ問題集 中2 国語'}[b]})
f = os.path.join(out, gktw.FILE[b]); new.save(f, garbage=4, deflate=True); print(f, len(new), os.path.getsize(f) // 1024, 'KB')
