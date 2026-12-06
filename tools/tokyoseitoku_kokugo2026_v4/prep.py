"""問題用紙PDF（スキャン）から国語のページ（14〜21ページ）を取り出し、90度回して rot/ に置く。"""
import sys, io, os, pymupdf
from PIL import Image
src = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/tokyoseitoku-mondai/東京成徳大学2026.pdf'
here = os.path.dirname(os.path.abspath(__file__)); os.makedirs(f'{here}/rot', exist_ok=True)
d = pymupdf.open(src)
for i in range(13, 21):
    xref = [x for x in d[i].get_images() if x[2] > 1000][0][0]
    Image.open(io.BytesIO(d.extract_image(xref)['image'])).rotate(270, expand=True).save(f'{here}/rot/p{i}.png')
print('ok')
