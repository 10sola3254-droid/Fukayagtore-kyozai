"""問題用紙スキャン（正智深谷2026）から国語ページを取り出し、写りこんだ指を消して、紙の灰色・裏写りを白くする。
文字・傍線・点線はそのまま（2値化しない）。出力: clean/pNN.png（グレースケール）"""
import sys, io, os, numpy as np, cv2, pymupdf
from PIL import Image
SRC = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/正智深谷2026.pdf'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'clean'
PAGES = list(range(11, 19)) + list(range(43, 51))
os.makedirs(OUT, exist_ok=True)

def erase_finger(a):
    r, g, b = [a[..., i].astype(int) for i in range(3)]
    red = ((r - g > 40) & (r - b > 40)).astype('uint8')
    n, lab, st, _ = cv2.connectedComponentsWithStats(red)
    m = np.zeros(red.shape, 'uint8')
    for k in range(1, n):
        if st[k][4] > 2000: m[lab == k] = 1        # 大きい赤いかたまり＝指
    if not m.any(): return a, 0
    near = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (301, 301)))
    sat = a.max(axis=2).astype(int) - a.min(axis=2)
    dark_ink = (a.max(axis=2) < 110) & (sat < 40)  # 黒い文字・点線は残す
    paint = (cv2.dilate(m, np.ones((25, 25), 'uint8')) > 0) | ((near > 0) & ~dark_ink)
    a = a.copy(); a[paint] = 255
    return a, int(m.sum())

def clean(a):
    g = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY)
    bg = cv2.morphologyEx(g, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41)))
    bg = cv2.GaussianBlur(bg, (0, 0), 15)
    n = np.clip(g.astype(np.float32) / np.maximum(bg, 1) * 255, 0, 255)
    lo, hi = 70, 215
    out = (np.clip((n - lo) / (hi - lo), 0, 1) ** 1.1 * 255).astype(np.uint8)
    # とじ目の影（ページの左右のはしの黒い縦の帯）を白くする
    H, W = out.shape
    for y0 in range(0, H, 250):
        blk = out[y0:y0 + 500]
        frac = (blk < 128).mean(axis=0)
        for x in list(range(0, 160)) + list(range(W - 160, W)):
            if frac[x] > 0.6: out[y0:y0 + 500, max(0, x - 4):x + 5] = 255
    return out

d = pymupdf.open(SRC)
for p in PAGES:
    x = [x for x in d[p - 1].get_images() if x[2] > 1000][0][0]
    a = np.array(Image.open(io.BytesIO(d.extract_image(x)['image'])).convert('RGB'))
    a, n = erase_finger(a)
    if n: print(f'p{p}: 指を消した（{n}px）')
    Image.fromarray(clean(a)).save(f'{OUT}/p{p}.png')
print('ok')
