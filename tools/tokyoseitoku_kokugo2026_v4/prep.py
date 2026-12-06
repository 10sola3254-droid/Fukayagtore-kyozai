"""問題用紙PDF（スキャン）から国語のページ（14〜21ページ）を取り出し、90度回して rot/ に置く。
スキャンのとき写りこんだ指（右上の赤っぽい所とそのまわりの影）を白くぬる。黒い文字・点線は残す。"""
import sys, io, os, pymupdf, numpy as np
from PIL import Image, ImageFilter
src = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/tokyoseitoku-mondai/東京成徳大学2026.pdf'
here = os.path.dirname(os.path.abspath(__file__)); os.makedirs(f'{here}/rot', exist_ok=True)

def grow(mask, r):
    """mask（bool）を r px 太らせる（4分の1に縮めて MaxFilter）。"""
    h, w = mask.shape
    s = Image.fromarray((mask * 255).astype('uint8')).resize((w // 4, h // 4), Image.BOX)
    s = s.point(lambda v: 255 if v > 0 else 0).filter(ImageFilter.MaxFilter(2 * (r // 4) + 1))
    return np.array(s.resize((w, h), Image.NEAREST)) > 0

def erase_finger(im):
    a = np.array(im.convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    red = (r - g > 40) & (r - b > 40)
    red[:, : a.shape[1] - 400] = False; red[600:, :] = False   # 指は右上だけ
    if red.sum() < 500: return im, 0
    near = grow(red, 90)                                 # 指のまわりの影も入れる
    light = a.min(axis=2) > 150                          # 白っぽい所（灰色の文字・点線は残す）
    tinted = ((a.max(axis=2) - a.min(axis=2)) > 18) & (a.min(axis=2) > 90)  # 肌色・影
    paint = (grow(red, 12) | (near & (light | tinted) & ~(a.max(axis=2) < 90)))
    a[paint] = 255
    return Image.fromarray(a.astype('uint8')), int(red.sum())

d = pymupdf.open(src)
for i in range(13, 21):
    xref = [x for x in d[i].get_images() if x[2] > 1000][0][0]
    im = Image.open(io.BytesIO(d.extract_image(xref)['image'])).rotate(270, expand=True)
    im, n = erase_finger(im)
    if n: print(f'p{i}: 指を消した（{n}px）')
    im.save(f'{here}/rot/p{i}.png')
print('ok')
