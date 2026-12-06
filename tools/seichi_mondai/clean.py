import cv2, numpy as np, sys
src, dst = sys.argv[1], sys.argv[2]
im = cv2.imread(src); H, W = im.shape[:2]
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
skin = ((hsv[..., 1] > 60) & (hsv[..., 2] > 40)).astype(np.uint8)
skin = cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(skin)
fmask = np.zeros_like(skin)
for i in range(1, n):
    if st[i, 4] > 1500: fmask[lab == i] = 1
fmask = cv2.dilate(fmask, np.ones((45, 45), np.uint8))
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
bg = cv2.morphologyEx(g, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61)))
bg = cv2.GaussianBlur(bg, (0, 0), 20)
nrm = np.clip(g.astype(np.float32) / np.maximum(bg, 1) * 255, 0, 255)
lo, hi = 50, 242   # 白は白のまま、薄い印字を濃くする（中間の濃さを強める）
nrm = (np.clip((nrm - lo) / (hi - lo), 0, 1) ** 1.8 * 255).astype(np.uint8)
b = cv2.GaussianBlur(nrm, (0, 0), 1.0)
out = cv2.addWeighted(nrm, 1.25, b, -0.25, 0)
out[fmask > 0] = 255
# 外周の影の線（とじ目・紙の端）を消す
dark = out < 110
ew, eh = int(W * 0.045), int(H * 0.03)
LOG = []
def longrun(v):
    best = cur = 0
    for d in v:
        cur = cur + 1 if d else 0
        if cur > best: best = cur
    return best
# 文字は途切れるので、長くつながった黒い線（影・紙の端）だけを消す
for x in list(range(ew)) + list(range(W - ew, W)):
    col = dark[:, x]
    if col.mean() > 0.2 and longrun(col) > H * 0.2: out[:, x] = 255; LOG.append(('x', x))
for y in list(range(eh)) + list(range(H - eh, H)):
    row = dark[y, :]
    if row.mean() > 0.6 and longrun(row) > W * 0.5: out[y, :] = 255; LOG.append(('y', y))
# 余白を切る
ink = (out < 140).astype(np.uint8)
ink = cv2.morphologyEx(ink, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
m = int(min(H, W) * 0.025)
ink[:m, :] = 0; ink[-m:, :] = 0; ink[:, :m] = 0; ink[:, -m:] = 0
rows = np.where(ink.sum(1) > 3)[0]; cols = np.where(ink.sum(0) > 3)[0]
pad = 40
y0, y1 = max(rows[0] - pad, 0), min(rows[-1] + pad, H)
x0, x1 = max(cols[0] - pad, 0), min(cols[-1] + pad, W)
out = out[y0:y1, x0:x1]
s = 1600 / out.shape[1]
if s < 1: out = cv2.resize(out, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
cv2.imwrite(dst, out, [cv2.IMWRITE_JPEG_QUALITY, 80])

if LOG: print(src, 'edge-lines', len(LOG), LOG[0], LOG[-1])
