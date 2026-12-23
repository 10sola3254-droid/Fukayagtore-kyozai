#!/usr/bin/env python3
"""eigo_prep.py のあとに残った、用紙のはしの黒いかけら・指の跡を白くする（場所は目で見て決めた。幅390pxの座標）。
  python3 eigo_clean.py 1|2 入力.pdf 出力.pdf"""
import sys, cv2, numpy as np, pymupdf
R = {"1": {6: [(371, 425, 390, 999), (0, 508, 390, 999)], 8: [(374, 440, 390, 999), (0, 503, 390, 999)], 27: [(372, 470, 390, 999), (0, 541, 390, 999)], 42: [(0, 0, 130, 27), (376, 480, 390, 999)],
           45: [(0, 0, 200, 22)], 50: [(371, 465, 390, 999), (0, 536, 390, 999)], 3: [(0, 0, 34, 37)], 22: [(382, 0, 390, 999)], 32: [(384, 0, 390, 999)], 37: [(382, 0, 390, 999)]},
     "2": {18: [(0, 0, 70, 26)]}}[sys.argv[1]]
d = pymupdf.open(sys.argv[2]); o = pymupdf.open()
for k, g in enumerate(d, 1):
    p = o.new_page(width=g.rect.width, height=g.rect.height); b = d.extract_image(g.get_images()[0][0])['image']
    if k in R:
        a = cv2.imdecode(np.frombuffer(b, np.uint8), 1); s = a.shape[1] / 390
        for x0, y0, x1, y1 in R[k]: a[int(y0 * s):int(y1 * s), int(x0 * s):int(x1 * s) + 1] = 255
        b = cv2.imencode('.jpg', a, [1, 84])[1].tobytes()
    p.insert_image(p.rect, stream=b)
o.save(sys.argv[3], garbage=4, deflate=True); print('OK', len(o))
