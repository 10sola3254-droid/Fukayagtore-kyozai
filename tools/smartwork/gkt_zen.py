#!/usr/bin/env python3
"""GKT学力アップ問題集の「全ページ」PDF：表紙（名前などの書きこみは消す）＋問題（gkt_prep.py の整えたPDF）＋模範解答（赤い字はそのまま）。
python3 gkt_zen.py math|koku 元.pdf ../../public/materials      （2026-12-23 先生の指示：1ページ目から最後のページまで）
四角はすべて75dpiの座標（回転は切り取ったあと）"""
import sys, os, numpy as np, cv2, pymupdf
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src'))
import gktw
b, src, out = sys.argv[1:4]; D = 180; S = D / 75
# ページ：(先に回す回数, 切り取り, 消す所, あとで回す回数)
P = {'math': {1: (0, (30, 60, 595, 750), [], 0), 16: (3, (80, 40, 525, 720), [], 0), 17: (3, (84, 82, 475, 650), [], 0), 18: (3, (82, 45, 500, 660), [], 0),
              19: (3, (66, 50, 490, 800), [(0, 0, 118, 78)], 0), 20: (3, (62, 45, 480, 612), [], 0)},
     'koku': {1: (0, (30, 60, 595, 750), [(0, 0, 200, 80), (126, 662, 199, 714), (229, 662, 302, 714), (333, 662, 543, 714)], 0),
              86: (0, (50, 8, 575, 846), [(548, 0, 580, 30), (545, 775, 580, 846)], 1), 87: (0, (52, 18, 552, 834), [], 1), 88: (0, (34, 20, 585, 842), [(556, 0, 590, 32), (555, 780, 590, 846), (0, 820, 60, 846)], 1),
              89: (0, (108, 25, 572, 826), [], 1), 90: (0, (25, 12, 588, 842), [(562, 0, 590, 32), (560, 780, 590, 846), (0, 820, 50, 846)], 1)}}[b]
doc = pymupdf.open(src); new = pymupdf.open()
def add(p):
    r, w, er, r2 = P[p]; pm = doc[p - 1].get_pixmap(dpi=D); a = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.width, pm.n)[:, :, :3]
    a = np.ascontiguousarray(np.rot90(a, r)); o = []
    for c in range(3):
        g = a[:, :, c]; bg = cv2.morphologyEx(cv2.resize(g, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
        bg = cv2.resize(cv2.GaussianBlur(bg, (0, 0), 9), (g.shape[1], g.shape[0])).astype(np.float32); v = g / np.maximum(bg, 90)
        lo, hi = (.45, .985) if p > 1 and b == 'math' else (.35, .9); v = np.clip((v - lo) / (hi - lo), 0, 1)
        o.append((v ** (2.6 if p > 1 and b == 'math' else 1) * 255).astype(np.uint8))
    a = np.dstack(o)
    for q in er: q = [round(t * S) for t in q]; a[q[1]:q[3], q[0]:q[2]] = 255
    x0, y0, x1, y1 = [round(t * S) for t in w]; a = np.ascontiguousarray(np.rot90(a[y0:y1, x0:x1], r2)); H, W = a.shape[:2]
    if p == 1: a = np.dstack([cv2.cvtColor(a, cv2.COLOR_RGB2GRAY)] * 3)
    Image.fromarray(a).save('/tmp/gz.jpg', quality=62, optimize=True); q = new.new_page(width=595, height=595 * H / W); q.insert_image(q.rect, filename='/tmp/gz.jpg')
m = pymupdf.open(os.path.join(out, gktw.FILE[b])); add(1); o = list(range(len(m)))
if b == 'math': o = o[12:] + o[:12]          # スキャンの順ではなく、冊子のページ順（p.18・19 → p.52〜63）
for i in o: new.insert_pdf(m, from_page=i, to_page=i)
for p in sorted(P)[1:]: add(p)
n = {'math': '数学', 'koku': '国語'}[b]; new.set_metadata({'title': f'GKT2026 学力アップ問題集 中2 {n} 全ページ'})
f = os.path.join(out, {'math': 'gkt2-2026-sugaku-zen.pdf', 'koku': 'gkt2-2026-kokugo-zen.pdf'}[b]); new.save(f, garbage=4, deflate=True); print(f, len(new), os.path.getsize(f) // 1024, 'KB')
