"""PDF の全ページを小さく並べた画像を /tmp/sh_年度_N.png に出す（確認用）。"""
import sys, io, pymupdf
from PIL import Image
f, tag = sys.argv[1], sys.argv[2]
d = pymupdf.open(f)
ims = [Image.open(io.BytesIO(p.get_pixmap(dpi=40).tobytes('png'))) for p in d]
for k in range(0, len(ims), 6):
    g = ims[k:k + 6]; W = sum(i.width for i in g) + 10 * len(g); H = max(i.height for i in g)
    s = Image.new('RGB', (W, H), 'gray'); x = 0
    for i in g: s.paste(i, (x, 0)); x += i.width + 10
    s.save(f'/tmp/sh_{tag}_{k // 6}.png'); print(f'/tmp/sh_{tag}_{k // 6}.png')
