# -*- coding: utf-8 -*-
"""clean/pNNNN.png を縦書きOCR（tesseract jpn_vert）→ ocr/pNNNN_0.hocr・ocr/full_pNNNN.hocr・ocr/tiers.json
  python3 ocr.py [ページ…]     # 引数なし＝まだ OCR していないページ全部"""
import os, sys, json, glob, subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
import hk
from hk import HERE, shots
os.chdir(HERE)
PAGES = [int(a) for a in sys.argv[1:]] or sorted(int(f[7:-4]) for f in glob.glob('clean/p*.png') if not os.path.exists(f'ocr/full_p{f[7:-4]}.hocr'))
os.makedirs('ocr', exist_ok=True); os.makedirs('/tmp/ocrt', exist_ok=True)
info = {}; jobs = []
for p in PAGES:
    im = Image.open(f'clean/p{p}.png')
    for t, (y0, y1) in enumerate(shots.tiers(p)):
        y0 = max(0, int(y0) - 4); y1 = int(y1) + 4
        fn = f'/tmp/ocrt/p{p}_{t}.png'; im.crop((0, y0, im.width, y1)).save(fn)
        info[f'{p}_{t}'] = y0; jobs.append((fn, f'ocr/p{p}_{t}'))
    jobs.append((f'clean/p{p}.png', f'ocr/full_p{p}', '3'))
def run(j):
    subprocess.run(['tesseract', j[0], j[1], '-l', 'jpn_vert', '--psm', j[2] if len(j) > 2 else '5', 'hocr'], capture_output=True, env=dict(os.environ, OMP_THREAD_LIMIT='1'))
with ThreadPoolExecutor(2) as ex: list(ex.map(run, jobs))
old = json.load(open('ocr/tiers.json')) if os.path.exists('ocr/tiers.json') else {}
old.update(info); json.dump(old, open('ocr/tiers.json', 'w'), indent=0)
print('ok', len(jobs))
