"""マーカーのない「国語' + G + '年 教科書本文」PDFを作品ごとに作る。 python3 src/kk_text.py 画像フォルダ(tb) 出力フォルダ   登録は register_work.py の TEXT"""
import sys, io, pymupdf
from PIL import Image
from kk_book import IDX
T = {'botchan': range(148, 159), 'tanka': range(166, 172), 'natsu': range(176, 185), 'gaia': (198, *range(200, 206)), 'manabu': range(228, 234), 'buta': (246, 247), 'merosu': range(250, 267),
     'bunpo2': range(294, 300), 'fuzokugo': (301, 302, 304, 305), 'hagaki': (317, 318, 319)}
T1 = {'kumo': range(134, 140), 'kappa': range(148, 151), 'otsuberu': range(154, 169), 'moji': range(270, 273), 'kenri': range(178, 183), 'isan': (208, 209, 210, 212, 213, 214, 215), 'monozukuri': range(218, 224), 'tango': (286, 287),
      'shiki': (242, 243), 'shonen': range(248, 261), 'hogen': range(274, 278), 'bunpo': (278, 279, *range(281, 286))}
G = '2'
if sys.argv[3:] == ['1']: import kk_book; kk_book.use1(); IDX = kk_book.IDX; T = T1; G = '1'          # 中1
for k, P in T.items():
    d = pymupdf.open()
    for p in P:
        i = Image.open(f'{sys.argv[1]}/c/{IDX[p]:03d}.png').convert('RGB'); i = i.resize((1240, round(i.height * 1240 / i.width)), Image.LANCZOS); b = io.BytesIO(); i.save(b, 'JPEG', quality=62, optimize=True)
        g = d.new_page(width=595, height=595 * i.height / i.width); g.insert_image(g.rect, stream=b.getvalue())
    d.set_metadata({'title': '国語' + G + '年 教科書本文 ' + k}); d.save(f'{sys.argv[2]}/kokugo-kyokasho{G}-{k}.pdf', garbage=4, deflate=True); print(k, len(P))
