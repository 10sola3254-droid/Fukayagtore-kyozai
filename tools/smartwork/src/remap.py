"""同じワークを別の学校がスキャンしたとき：問題の番号の位置だけを、ページ画像を重ね合わせて移す（中身・答えは1回だけ書く）。
 remap({(元PDF,ページ): (先PDF,ページ), …}, 'キャッシュ名')  … rk.U の位置を先のPDFの座標（幅760）に変え、先にないページの単元は消す。
 重ね合わせ（SIFT＋射影変換）の結果は src/remap/名前.json に残すので、2回目からは opencv がなくても動く。"""
import json, os
import rk
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'remap')
def _fit(a, b):
    import pymupdf, cv2, numpy as np
    def feat(f, p):
        g = pymupdf.open(rk.M + f)[p - 1]; z = 1200 / g.rect.width; x = g.get_pixmap(matrix=pymupdf.Matrix(z, z), colorspace=pymupdf.csGRAY)
        k, d = cv2.SIFT_create(5000).detectAndCompute(np.frombuffer(x.samples, np.uint8).reshape(x.height, x.stride)[:, :x.width], None); return np.float32([q.pt for q in k]) * 760 / 1200, d
    (pa, da), (pb, db) = feat(*a), feat(*b); m = [x for x, y in cv2.BFMatcher().knnMatch(da, db, k=2) if x.distance < .72 * y.distance]
    A, B = pa[[x.queryIdx for x in m]], pb[[x.trainIdx for x in m]]; H, ok = cv2.findHomography(A, B, cv2.RANSAC, 6); ok = ok.ravel() > 0
    # 紙のそり：近くの点のずれを少しずつ足せるように、格子（40px）ごとの平均のずれも残す
    P = cv2.perspectiveTransform(A[ok][None], H)[0]; R = B[ok] - P; g = []
    for y in range(0, 1101, 50):
        for x in range(0, 761, 95):
            w = np.exp(-((A[ok] - [x, y]) ** 2).sum(1) / (2 * 60 ** 2)); s = w.sum(); g.append([x, y] + [round(float(v), 2) for v in ((R * w[:, None]).sum(0) / (s + .6))])
    return dict(H=H.tolist(), n=int(ok.sum()), g=g)
def remap(pm, name):
    p = os.path.join(HERE, name + '.json'); C = json.load(open(p)) if os.path.exists(p) else {}; new = False
    for a, b in pm.items():
        k = f'{a[0]}:{a[1]}'
        if k not in C: C[k] = _fit(a, b); new = True; print(k, '→', b, '一致', C[k]['n'])
    if new: os.makedirs(HERE, exist_ok=True); json.dump(C, open(p, 'w'))
    def mp(a, x, y):
        c = C[f'{a[0]}:{a[1]}']; H = c['H']; w = H[2][0] * x + H[2][1] * y + H[2][2]; q = min(c['g'], key=lambda g: (g[0] - x) ** 2 + (g[1] - y) ** 2)
        return (H[0][0] * x + H[0][1] * y + H[0][2]) / w + q[2], (H[1][0] * x + H[1][1] * y + H[1][2]) / w + q[3]
    U = [u for u in rk.U if all(tuple(s) in pm for s in u['src'])]; rk.U[:] = U
    for u in U:
        src = [tuple(s) for s in u['src']]
        for d in u['D']:
            for t in [d] + d['I']:
                a = src[t['p'] - 1]; x, y, xr, b, xl = t['x'], t['y'], t['xr'], t['b'], t['xl']; pg = t['p']
                R = xr or d['xr']; nx, ny = mp(a, x, y); mx = ((xl or x) + R) / 2
                if b: t['b'] = round((mp(a, x, b)[1] + mp(a, mx, b)[1]) / 2)
                if xr: t['xr'] = round(mp(a, xr, y)[0]) + 3
                if xl: t['xl'] = round(mp(a, xl, y)[0])
                t['x'], t['y'] = round(nx), round(ny)
            d['f'] = [(p_, *map(round, mp(src[p_ - 1], x0, y0)), *map(round, mp(src[p_ - 1], x1, y1))) for p_, x0, y0, x1, y1 in d['f']]
        u['src'] = [pm[s] for s in src]
