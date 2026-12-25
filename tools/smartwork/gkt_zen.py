#!/usr/bin/env python3
"""GKT学力アップ問題集の「まるごと」：単元0（work-gkt2s-0-*.pdf・work-gkt2k-0-*.pdf）。問題＝表紙（名前などの書きこみは消す）＋大問ごとの問題＋模範解答（赤い字はそのまま）。
解説・やさしい解説＝大問ごとのPDFを全部つないだもの。位置データもつなぐので、［問題｜解説］で同じ番号へ切りかわる。大問ごとのPDFを作り直したら、これも作り直す。
python3 gkt_zen.py math|koku 元.pdf ../../public/materials      （2026-12-23 先生の指示：1ページ目から最後のページまで）
四角はすべて75dpiの座標（回転は切り取ったあと）"""
import sys, os, numpy as np, cv2, pymupdf
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src'))
import gktw
b, src, out = sys.argv[1:4]; D = 180; S = D / 75
# ページ：(先に回す回数, 切り取り, 消す所, あとで回す回数)
P = {'math': {1: (0, (30, 60, 595, 750), [], 0), 16: (3, (80, 40, 525, 720), [(145, 344, 506, 394)], 0), 17: (3, (84, 82, 475, 650), [], 0), 18: (3, (82, 45, 500, 660), [], 0),
              19: (3, (66, 50, 490, 800), [(0, 0, 118, 78)], 0), 20: (3, (62, 45, 480, 612), [], 0)},
     'koku': {1: (0, (30, 60, 595, 750), [(0, 0, 200, 80), (126, 662, 199, 714), (229, 662, 302, 714), (333, 662, 543, 714)], 0),
              86: (0, (50, 8, 575, 846), [(548, 0, 580, 30), (545, 775, 580, 846)], 1), 87: (0, (52, 18, 552, 834), [], 1), 88: (0, (34, 20, 585, 842), [(556, 0, 590, 32), (555, 780, 590, 846), (0, 820, 60, 846)], 1),
              89: (0, (108, 25, 572, 826), [], 1), 90: (0, (25, 12, 588, 842), [(562, 0, 590, 32), (560, 780, 590, 846), (0, 820, 50, 846)], 1)}}[b]
OLD = pymupdf.open(stream=open(os.path.join(out, {'math': 'work-gkt2s-0-mondai.pdf', 'koku': 'work-gkt2k-0-mondai.pdf'}[b]), 'rb').read()) if src == '-' else None      # 元.pdf のかわりに - ：表紙と模範解答は、今のまるごと版からそのまま写す（大問を足すとき。2026-12-25）
doc = None if OLD else pymupdf.open(src); new = pymupdf.open()
def add(p):
    if OLD: L = sorted(P); i = 0 if p == L[0] else len(OLD) - len(L) + L.index(p); new.insert_pdf(OLD, from_page=i, to_page=i); return
    r, w, er, r2 = P[p]; pm = doc[p - 1].get_pixmap(dpi=D); a = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.width, pm.n)[:, :, :3]
    a = np.ascontiguousarray(np.rot90(a, r)); o = []
    for c in range(3):
        g = a[:, :, c]; bg = cv2.morphologyEx(cv2.resize(g, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
        bg = cv2.resize(cv2.GaussianBlur(bg, (0, 0), 9), (g.shape[1], g.shape[0])).astype(np.float32); v = g / np.maximum(bg, 90)
        lo, hi = (.45, .985) if p > 1 and b == 'math' else (.35, .9); v = np.clip((v - lo) / (hi - lo), 0, 1)
        o.append((v ** (2.6 if p > 1 and b == 'math' else 1) * 255).astype(np.uint8))
    a = np.dstack(o)
    for q in er: q = [round(t * S) for t in q]; a[q[1]:q[3], q[0]:q[2]] = 255
    if b == 'math' and p == 16:      # 模範解答の 21(3) には 22(2) と同じ文がまちがって入っている → 正しい答えに直す（先生の2つ目のスキャンの直しと同じ）
        from PIL import ImageDraw, ImageFont
        im = Image.fromarray(a); d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, round(9 * S)); [d.text((148 * S, y * S), t, (190, 20, 90), f, anchor='lm') for y, t in ((353, '説明（例）【訂正】'), (372, '　A−Bの値は、選んだ2数の差の91倍になる。'))]; a = np.array(im)
    x0, y0, x1, y1 = [round(t * S) for t in w]; a = np.ascontiguousarray(np.rot90(a[y0:y1, x0:x1], r2)); H, W = a.shape[:2]
    if p == 1: a = np.dstack([cv2.cvtColor(a, cv2.COLOR_RGB2GRAY)] * 3)
    Image.fromarray(a).save('/tmp/gz.jpg', quality=62, optimize=True); q = new.new_page(width=595, height=595 * H / W); q.insert_image(q.rect, filename='/tmp/gz.jpg')
import json, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); PRE = {'math': 'gkt2s', 'koku': 'gkt2k'}[b]; W = importlib.import_module('wk_' + PRE); n = {'math': '数学', 'koku': '国語'}[b]
R = lambda no, k, e: os.path.join(out, f'work-{PRE}-{no}-{k}{e}')
FONT = '/home/claude/fonts/BIZUDPGothic-Regular.ttf'
def save(doc, k, J, t):
    doc.set_metadata({'title': f'GKT2026 学力アップ問題集 中2 {n} まるごと {t}'}); doc.save(R(0, k, '.pdf'), garbage=4, deflate=True)
    json.dump(J, open(R(0, k, '.daimon.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print(R(0, k, '.pdf'), len(doc), os.path.getsize(R(0, k, '.pdf')) // 1024, 'KB', len(J['marks']))
def join(new, k):
    """大問ごとのPDFと位置データを1つにつなぐ。大問の番号（位置データの大問）は冊子の大問番号にする"""
    J = {'keep': True, 'pages': [int(W.UNITS[0][0])] * len(new), 'marks': [], 'nav': [], 'btn': []}
    for u in W.UNITS:
        o = len(new); d = pymupdf.open(R(u[0], k, '.pdf')); new.insert_pdf(d); j = json.load(open(R(u[0], k, '.daimon.json'), encoding='utf-8')); no = int(u[0]); J['pages'] += [no] * len(d)
        for x in j['marks']: assert x[2] == 1; J['marks'].append([x[0] + o, x[1], no, *x[3:]])
        for x in j['nav']: J['nav'].append([x[0] + o, x[1], no, *x[3:]])
        for x in j['btn']: J['btn'].append([x[0] + o, x[1], x[2], no, *x[4:]])
    return J
add(1); J = join(new, 'mondai')
for p in sorted(P)[1:]: add(p); J['pages'].append(int(W.UNITS[-1][0]))
save(new, 'mondai', J, '問題'); M0 = [x[2:] for x in J['marks']]
for k, t in (('kaisetsu', 'くわしい解説'), ('yasashii', 'やさしい解説')):
    if k == 'yasashii' and not getattr(W, 'EASY', True): continue
    new = pymupdf.open(); J = join(new, k); i = 0
    assert [x[2:] for x in J['marks']] == M0, k
    for u in W.UNITS:                      # ページ番号を通し番号に
        for q in range(len(pymupdf.open(R(u[0], k, '.pdf')))):
            pg = new[i]; i += 1; r = [pymupdf.Rect(z['bbox']) for y in pg.get_text('dict')['blocks'] for l in y.get('lines', []) for z in l['spans'] if z['text'].strip() == f'- {q + 1} -' and z['bbox'][1] > pg.rect.height * .93]; assert len(r) == 1, (k, i, r); r = r[0]
            pg.add_redact_annot(r, fill=(1, 1, 1)); pg.apply_redactions(images=0, graphics=0)
            s = f'- {i} -'; z = 9.75; w = pymupdf.Font(fontfile=FONT).text_length(s, z); pg.insert_text((r.x1 - w, r.y1 - r.height * .22), s, fontsize=z, fontname='bz', fontfile=FONT, color=(.333, .333, .333))
    new.subset_fonts(); save(new, k, J, t)
