#!/usr/bin/env python3
"""英語の学校ワーク：問題番号の位置 → src/e○.pos.json。 python3 ew_box.py 1k [確認画像フォルダ]
  @ の行に「| 位置…」があれば、その位置（y だけ、または x,y。y だけのときの x は x=数、なければ 92）を、近くの字の行に合わせる。なければ eigo_box と同じく□をさがす。"""
import sys, os, re, json
import numpy as np, pymupdf
from PIL import Image, ImageDraw
from eigo_box import boxes, H, W, S
k = sys.argv[1]; chk = sys.argv[2] if len(sys.argv) > 2 else None
doc = [pymupdf.open(f'{H}/../../public/materials/{f}')[p] for f, n in json.load(open(f'{H}/src/e{k}.src.json')) for p in range(n)]
L = []; cur = None
for l in open(f'{H}/src/e{k}.txt', encoding='utf-8'):
    l = l.rstrip('\n')
    if l.startswith('@'):
        m = re.match(r'@(\d+):(\d+) (\S+)([^|]*)(?:\| (.*))?', l); cur = dict(p=int(m[1]), y=int(m[2]), n=m[3], fl=m[4].split(), xy=m[5], c=0); L.append(cur)
    elif l.startswith('=='): cur = None
    elif cur and l and l[0] != '#' and not l.startswith('P '): cur['c'] += 1
FX = f'{H}/src/e{k}.fix.json'; FIX = json.load(open(FX)) if os.path.exists(FX) else {}
A = {}; B = {}
def ink(p):
    if p not in A:
        g = doc[p - 1]; z = 760 / g.rect.width; m = g.get_pixmap(matrix=pymupdf.Matrix(z, z), colorspace=pymupdf.csGRAY); A[p] = np.frombuffer(m.samples, np.uint8).reshape(m.height, m.stride)[:, :m.width] < 150
    return A[p]
def snap(p, x, y):
    a = ink(p)[max(0, int(y) - 16):int(y) + 17, max(0, int(x) - 9):int(x) + 34].any(1); r = []; s = None
    for i, v in enumerate(list(a) + [False]):
        if v and s is None: s = i
        if not v and s is not None:
            if i - s >= 7: r.append((s + i - 1) / 2 + max(0, int(y) - 16))
            s = None
    c = [q for q in r if abs(q - y) < 12]
    return round(min(c, key=lambda q: abs(q - y)), 1) if c else y
NUM = ('1k', '2a', '1h', '2w'); TH = .62 if k in ('1h', '2w') else .7      # □のないワーク
N_ = {}; pos = {}; bad = 0
for j, d in enumerate(L):
    p, y = d['p'], d['y']; key = f'{p}:{y}'; assert key not in pos, key
    if d['xy']:
        dx = next((float(f[2:]) for f in d['fl'] if f.startswith('x=')), None); b = []
        if dx is None:      # x を書いていないとき：同じページで見つかった (1)(2)… の x
            if k in NUM and p not in N_: N_[p] = __import__('ew_num').nums(doc[p - 1], TH)
            q = [x for _, x, v in N_.get(p, []) if x < 170 and any(',' not in t and abs(float(t) - v) < 9 for t in d['xy'].split())]; dx = float(np.median(q)) if q else 92.
        if d['xy'].startswith('2x='): t = d['xy'][3:].split(); d['xy'] = ' '.join(f'{x},{y_}' for y_ in t[1:] for x in t[0].split(','))      # 2列（左・右・左・右…の順）
        for t in d['xy'].split():
            v = [float(q) for q in t.split(',')]; x, yy = v if len(v) == 2 else (dx, v[0]); b.append((x, snap(p, x, yy)))
    elif key in FIX: b = FIX[key]
    else:
        rg = next((f[2:] for f in d['fl'] if f.startswith('r=')), None)
        nx = min([e['y'] for e in L if e['p'] == p and e['y'] > y], default=1e9)
        if p not in B: B[p] = [(x, v) for _, x, v in __import__('ew_num').nums(doc[p - 1], TH)] if k in NUM else boxes(doc[p - 1])
        b = [q for q in B[p] if y + 6 < q[1] < nx - 6 and q[0] < (170 if k in NUM else 130) and not (k in NUM and q[1] > 1035)]
        if rg: u, w = map(float, rg.split('-')); b = [q for q in B[p] if y + 6 < q[1] < nx - 6 and u < q[0] < w]
        if b: m = np.median([q[0] for q in b]); b = [q for q in b if abs(q[0] - m) < (8 if k in ('1h', '2w') else 25)]
    if 'up' in d['fl']: b = [(x, v - 15) for x, v in b]      # □が番号の下にある問題
    if len(b) != d['c']: bad += 1; print('△', key, d['n'], '問', d['c'], '位置', [(round(x), round(v)) for x, v in b])
    pos[key] = [[round(x, 1), round(v, 1)] for x, v in b]
json.dump(pos, open(f'{H}/src/e{k}.pos.json', 'w')); print('大問', len(L), '合わない', bad)
if chk:
    for p in sorted({d['p'] for d in L}):
        g = doc[p - 1]; z = 760 / g.rect.width; m = g.get_pixmap(matrix=pymupdf.Matrix(z, z)); im = Image.frombytes('RGB', (m.width, m.height), m.samples); dr = ImageDraw.Draw(im)
        for d in L:
            if d['p'] == p:
                dr.line([0, d['y'], 760, d['y']], fill='magenta', width=2)
                for x, y in pos[f"{p}:{d['y']}"]: dr.rectangle([x - 8, y - 8, x + 8, y + 8], outline='red', width=3)
        im.thumbnail((380, 560)); im.save(f'{chk}/c{k}-{p}.jpg')
