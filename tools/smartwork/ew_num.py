#!/usr/bin/env python3
"""□のない英語ワーク（めきめき English）：左の (1)(2)… を字の形でさがす。 nums(page) → [(番号, x, y)]（幅760px）
  python3 ew_num.py 1k 出力 [ページ…] → 目もり・番号の位置入りの画像"""
import sys, os, json
import numpy as np, cv2, pymupdf
H = os.path.dirname(os.path.abspath(__file__)); M = H + '/../../public/materials/'
_D = {}
def page(k, g):
    o = [(f, p) for f, n in json.load(open(f'{H}/src/e{k}.src.json')) for p in range(n)]; f, p = o[g - 1]
    return _D.setdefault(f, pymupdf.open(M + f))[p]
def img(pg, z=2, gray=True):
    s = 760 * z / pg.rect.width; m = pg.get_pixmap(matrix=pymupdf.Matrix(s, s), colorspace=pymupdf.csGRAY if gray else pymupdf.csRGB)
    a = np.frombuffer(m.samples, np.uint8).reshape(m.height, m.stride)[:, :m.width * m.n]; return a if gray else a.reshape(m.height, m.width, 3)
_T = None
def tpl():
    global _T
    if _T is None:
        _T = []; b = img(page('1k', 5)); c = img(page('2a', 2))
        for a, x, L in ((b, 159, {1: 176, 2: 304, 3: 820, 4: 953, 5: 1090, 6: 1227, 7: 1365, 8: 1503}), (c, 196, {1: 821, 2: 950, 3: 1081, 4: 1213})):
            for n, y in L.items():
                t = a[y + 100 - 24:y + 100 + 24, x - 26:x + 26]; ys, xs = np.where(t < 140); q = t[max(0, ys.min() - 2):ys.max() + 3, max(0, xs.min() - 2):xs.max() + 3]
                for s in (.92, 1, 1.08): _T.append((n, cv2.resize(q, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)))
    return _T
def nums(pg, th=.7, x1=330):
    a = img(pg)[:, :x1].copy(); C = []
    for n, t in tpl():
        r = cv2.matchTemplate(a, t, cv2.TM_CCOEFF_NORMED)
        for y, x in zip(*np.where(r > th)): C.append((r[y, x], n, x + t.shape[1] / 2, y + t.shape[0] / 2))
    C.sort(reverse=True); o = []
    for v, n, x, y in C:
        if not any(abs(x - q[1] * 2) < 24 and abs(y - q[2] * 2) < 24 for q in o): o.append((n, round(x / 2, 1), round(y / 2, 1)))
    return sorted(o, key=lambda q: q[2])
if __name__ == '__main__':
    k, out = sys.argv[1:3]; N = sum(n for _, n in json.load(open(f'{H}/src/e{k}.src.json'))); F = '/usr/share/fonts'
    for g in [int(x) for x in sys.argv[3:]] or range(1, N + 1):
        pg = page(k, g); a = cv2.cvtColor(img(pg, 1, False), cv2.COLOR_RGB2BGR).copy(); h, w = a.shape[:2]
        for y in range(0, h, 25):
            cv2.line(a, (0, y), (10 if y % 50 else 20, y), (255, 0, 0), 1)
            if y % 50 == 0: cv2.putText(a, str(y), (0, y + 13), 0, .42, (255, 0, 0), 1)
        for n, x, y in nums(pg): cv2.rectangle(a, (int(x) - 14, int(y) - 10), (int(x) + 14, int(y) + 10), (0, 0, 255), 2); cv2.putText(a, str(n), (int(x) - 26, int(y) + 5), 0, .5, (0, 0, 255), 2)
        cv2.imwrite(f'{out}/n{k}-{g}.jpg', a, [1, 82])
    print('OK')
