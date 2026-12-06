import sys, pymupdf
from PIL import Image
src, pre = sys.argv[1], sys.argv[2]
d = pymupdf.open(src); n = d.page_count
ims = []
for p in d:
    pm = p.get_pixmap(dpi=40); ims.append(Image.frombytes('RGB', (pm.width, pm.height), pm.samples))
w, h = ims[0].size
for k in range(0, n, 8):
    g = Image.new('RGB', (w * 4 + 30, h * 2 + 10), 'white')
    for i, im in enumerate(ims[k:k + 8]): g.paste(im, ((i % 4) * (w + 10), (i // 4) * (h + 10)))
    g.save(f'{pre}_{k // 8:02d}.png')
print(n)
