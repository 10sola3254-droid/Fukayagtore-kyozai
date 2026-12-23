#!/usr/bin/env python3
"""英語スマートワーク（CamScanner のスキャン）を整える：向き・白くする・指／黒いふちを消す。問題ページだけ（別冊の解答は出さない）。
python3 eigo_prep.py 学年(1|2) 元.pdf 出力.pdf"""
import sys, io, numpy as np, cv2, pymupdf
G, src, out = sys.argv[1:4]; D = 165
PAGES = {'1': [p for p in range(1, 54) if p != 14], '2': list(range(1, 59))}[G]      # 1年の14枚めは15枚めと同じページ
def clean(pg):
    pm = pg.get_pixmap(dpi=D); a = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.width, pm.n)[:, :, :3].copy()
    if a.shape[1] > a.shape[0]:
        a = np.ascontiguousarray(np.rot90(a, -1)); a = a[:, int(a.shape[1] * .032):]      # 横向き：左はしに CamScanner の字
    else: a = a[:int(a.shape[0] * .972)]                                                  # 下はしに CamScanner の字
    H, W = a.shape[:2]; hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV); g = a.min(axis=2)
    skin = ((hsv[..., 0] < 22) & (hsv[..., 1] > 45) & (hsv[..., 1] < 215) & (hsv[..., 2] > 60)).astype(np.uint8); dark = (a.max(axis=2) < 95).astype(np.uint8)
    m = cv2.morphologyEx(skin | dark, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    n, lb, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8); kill = np.zeros((H, W), np.uint8)
    for i in range(1, n):
        x, y, w, h, ar = st[i]; edge = x <= 3 or y <= 3 or x + w >= W - 3 or y + h >= H - 3
        band = x + w < W * .075 or x > W * .925 or y + h < H * .035 or y > H * .955 or (x + w < W * .3 and y + h < H * .1 and y <= 3)
        if edge and band: kill[lb == i] = 1
    kill = cv2.dilate(kill, np.ones((25, 25), np.uint8))
    bg = np.stack([cv2.resize(cv2.GaussianBlur(cv2.morphologyEx(cv2.resize(a[..., c], None, fx=.2, fy=.2, interpolation=cv2.INTER_AREA), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)), (0, 0), 6), (W, H)) for c in range(3)], 2).astype(np.float32)
    big = bg.max(axis=2, keepdims=True); bg = np.where(bg > big * .86, bg, big)           # 赤い帯は白くしない
    v = np.clip((a / np.maximum(bg, 100) - .12) / .80, 0, 1); r = (v * 255).astype(np.uint8); r[kill > 0] = 255
    e = int(W * .006); r[:, :e] = 255; r[:, -e:] = 255; r[:e] = 255; r[-e:] = 255
    # ページのはしの細長い線・はしに残ったかけらを消して、紙の余白で切る
    for _ in range(2):
        n, lb, st, _c = cv2.connectedComponentsWithStats((r.min(axis=2) < 215).astype(np.uint8), connectivity=8); sat = r.max(axis=2).astype(int) - r.min(axis=2)
        for i in range(1, n):
            x, y, w, h, ar = st[i]
            if (x > W * .86 or x + w < W * .1) and h > 45 and w < 34 and h > w * 3.2 or (y + h < H * .045 or y > H * .965 or x + w < W * .02 or x > W * .975) and ar > 12: r[lb == i] = 255
    t = (r.min(axis=2) < 150).astype(np.uint8); n, lb, st, _c = cv2.connectedComponentsWithStats(cv2.dilate(t, np.ones((9, 9), np.uint8)), connectivity=8); K = [s for s in st[1:] if s[4] > 320]
    x0 = max(0, min(s[0] for s in K) - 38); x1 = min(W, max(s[0] + s[2] for s in K) + 38); y0 = max(0, min(s[1] for s in K) - 30); y1 = min(H, max(s[1] + s[3] for s in K) + 30)
    return r[y0:y1, x0:x1].copy()
if __name__ == '__main__':
    doc = pymupdf.open(src); new = pymupdf.open()
    for p in PAGES:
        r = clean(doc[p - 1]); H, W = r.shape[:2]; _, j = cv2.imencode('.jpg', cv2.cvtColor(r, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 56, cv2.IMWRITE_JPEG_OPTIMIZE, 1])
        q = new.new_page(width=595, height=595 * H / W); q.insert_image(q.rect, stream=j.tobytes())
    new.set_metadata({'title': f'スマートワーク 英語 中{G}'}); new.save(out, garbage=4, deflate=True); print(out, len(new))
