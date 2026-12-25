# -*- coding: utf-8 -*-
"""本庄東 国語：元のスキャンPDF → clean/pYYNN.png（縦書きの向き・紙のムラや指を消したもの。原寸）。
  python3 prep.py 元PDFのフォルダ 2026 12-26      # → clean/p2612.png …（年の下2けた×100＋PDFのページ）
honjo_mondai の clean.py と rot.json を使う（問題用紙PDFと同じ整え方。ちがいは縮小しないこと）。"""
import sys, os, glob, json, subprocess, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'honjo_mondai'))
from clean import clean
ROT = json.load(open(os.path.join(HERE, '..', 'honjo_mondai', 'rot.json')))
ROTCV = {90: cv2.ROTATE_90_COUNTERCLOCKWISE, 180: cv2.ROTATE_180, 270: cv2.ROTATE_90_CLOCKWISE}
src, y = sys.argv[1], sys.argv[2]
pages = [p for r in sys.argv[3:] for p in range(int(r.split('-')[0]), int(r.split('-')[-1]) + 1)]
os.makedirs(f'{HERE}/clean', exist_ok=True); os.makedirs('/tmp/honjo_raw', exist_ok=True)
pdf = [f for f in glob.glob(f'{src}/*.pdf') if y in os.path.basename(f) or (y == '2026' and 'CamScanner' in f)][0]
for p in pages:
    raw = f'/tmp/honjo_raw/{y}-{p:02d}.jpg'
    if not os.path.exists(raw):
        subprocess.run(['pdftoppm', '-r', '72', '-f', str(p), '-l', str(p), '-jpeg', '-jpegopt', 'quality=95', pdf, f'/tmp/honjo_raw/t{y}'], check=True)
        os.rename(glob.glob(f'/tmp/honjo_raw/t{y}-*.jpg')[0], raw)
    im = cv2.imread(raw); r = ROT[f'{y}-{p:02d}']
    if r: im = cv2.rotate(im, ROTCV[r])
    g = clean(im)
    out = f'{HERE}/clean/p{int(y) % 100 * 100 + p}.png'
    cv2.imwrite(out, g); print(out, g.shape)
