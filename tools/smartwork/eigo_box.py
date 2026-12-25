#!/usr/bin/env python3
"""英語スマートワーク：問題番号の左の□（チェック）の位置をさがして、src/e1.txt・e2.txt の問題数と照合する。
  python3 eigo_box.py 1|2   → src/e1.pos.json {"ページ:見出しのy": [[x,y],…]}（座標は幅760px）。合わない大問は「△」と出る → FIX に手で書く"""
import sys, os, re, json
import cv2, numpy as np, pymupdf
H = os.path.dirname(os.path.abspath(__file__)); W = 1900; S = W / 760
def heads(k):
    out = []; cur = None
    for l in open(f'{H}/src/e{k}.txt', encoding='utf-8'):
        l = l.rstrip('\n')
        if l.startswith('@'):
            m = re.match(r'@(\d+):(\d+) (\S+)', l); cur = [int(m[1]), int(m[2]), m[3], 0]; out.append(cur)
        elif l.startswith('=='): cur = None
        elif cur and l and l[0] != '#' and not l.startswith('P '): cur[3] += 1
    return out
def boxes(pg):
    px = pg.get_pixmap(matrix=pymupdf.Matrix(W / pg.rect.width, W / pg.rect.width), colorspace=pymupdf.csGRAY); a = np.frombuffer(px.samples, np.uint8).reshape(px.height, px.stride)[:, :px.width]
    b = (cv2.adaptiveThreshold(cv2.GaussianBlur(a, (3, 3), 0), 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY_INV, 41, 14))
    c, _ = cv2.findContours(b, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE); r = []
    for q in c:
        x, y, w, h = cv2.boundingRect(q)
        if 20 <= w <= 46 and 20 <= h <= 46 and .72 < w / h < 1.4 and x < 330 * S / 2.5 * 2.5 and cv2.contourArea(q) > .72 * w * h:
            inn = b[y + h // 4:y + h - h // 4, x + w // 4:x + w - w // 4]
            if inn.mean() < 25: r.append(((x + w / 2) / S, (y + h / 2) / S))
    r.sort(key=lambda p: p[1]); o = []
    for p in r:
        if not any(abs(p[0] - q[0]) < 8 and abs(p[1] - q[1]) < 8 for q in o): o.append(p)
    return o
if __name__ == '__main__':
    k = sys.argv[1]; L = heads(k); pos = {}; bad = 0
    sf = f'{H}/src/e{k}.src.json'      # 学校ワーク（2k など）：元のPDFが2つ以上。ページは通し番号
    if os.path.exists(sf):
        _ds = [(pymupdf.open(f'{H}/../../public/materials/{f}'), n) for f, n in json.load(open(sf))]; doc = [d[p] for d, n in _ds for p in range(n)]
    else: doc = pymupdf.open(f'{H}/../../public/materials/eigo-smart{k}.pdf')
    fixf = f'{H}/src/e{k}.fix.json'; FIX = json.load(open(fixf)) if os.path.exists(fixf) else {}
    B = {}
    for j, (p, y, n, c) in enumerate(L):
        if p not in B: B[p] = boxes(doc[p - 1])
        nx = L[j + 1][1] if j + 1 < len(L) and L[j + 1][0] == p else 1e9
        b = [q for q in B[p] if y + 6 < q[1] < nx - 6 and q[0] < 250]
        if os.path.exists(sf): b = [q for q in b if q[0] < 130]      # 学校ワーク：□は左はし
        if b:     # いちばん左の列だけ（語句の表などを除く）
            m = np.median([q[0] for q in b]); b = [q for q in b if abs(q[0] - m) < 25]
        key = f'{p}:{y}'
        if key in FIX: b = FIX[key]
        if len(b) != c: bad += 1; print('△', key, n, '問', c, '□', [(round(x), round(v)) for x, v in b], '次', nx if nx < 1e9 else '')
        pos[key] = [[round(x, 1), round(v, 1)] for x, v in b]
    json.dump(pos, open(f'{H}/src/e{k}.pos.json', 'w')); print('大問', len(L), '合わない', bad)
