"""マーカーのない「国語2年 教科書本文」PDFを作品ごとに作る。 python3 src/kk_text.py 画像フォルダ(tb) 出力フォルダ   登録は register_work.py の TEXT"""
import sys, io, pymupdf
from PIL import Image
from kk_book import IDX
T = {'botchan': range(148, 159), 'tanka': range(166, 172), 'natsu': range(176, 185), 'gaia': (198, *range(200, 206)), 'manabu': range(228, 234), 'buta': (246, 247), 'merosu': range(250, 267),
     'bunpo2': range(294, 300), 'fuzokugo': (301, 302, 304, 305), 'hagaki': (317, 318, 319)}
for k, P in T.items():
    d = pymupdf.open()
    for p in P:
        i = Image.open(f'{sys.argv[1]}/c/{IDX[p]:03d}.png').convert('RGB'); i = i.resize((1240, round(i.height * 1240 / i.width)), Image.LANCZOS); b = io.BytesIO(); i.save(b, 'JPEG', quality=62, optimize=True)
        g = d.new_page(width=595, height=595 * i.height / i.width); g.insert_image(g.rect, stream=b.getvalue())
    d.set_metadata({'title': '国語2年 教科書本文 ' + k}); d.save(f'{sys.argv[2]}/kokugo-kyokasho2-{k}.pdf', garbage=4, deflate=True); print(k, len(P))
