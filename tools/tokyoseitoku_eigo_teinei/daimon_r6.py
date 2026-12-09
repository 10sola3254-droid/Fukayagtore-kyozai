# -*- coding: utf-8 -*-
"""東京成徳 英語 くわしい解説（tools/tokyoseitoku_eigo_r6 で作ったもの）の .daimon.json に marks を入れる。
大問の帯「大問N　…」（12.5pt）と、問カードの見出し「(n)」（10.5pt）を読む。
使い方: python3 daimon_r6.py public/materials/tokyoseitoku-YYYY-eigo-kaisetsu-vN.pdf"""
import sys, re, json
import pymupdf

for pdf in sys.argv[1:]:
    d = pymupdf.open(pdf)
    pages, marks, cur = [], [], 0
    for pi, p in enumerate(d):
        H = p.rect.height
        hs = []
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                sp = [s for s in l['spans'] if s['text'].strip()]
                if not sp:
                    continue
                t = ''.join(s['text'] for s in sp).strip()
                sz = max(s['size'] for s in sp)
                y = round(max(l['bbox'][1] / H - 0.008, 0), 4)
                m = re.match(r'^大問\s*([1-9])', t)
                if m and sz >= 12:
                    hs.append((y, int(m.group(1)), 0)); continue
                m = re.fullmatch(r'\(([0-9]{1,2})\)', t)
                if m and 10 <= sz < 11.5:
                    hs.append((y, None, int(m.group(1))))
        hs.sort(key=lambda h: h[0])
        top = None
        for y, n, k in hs:
            if n:
                cur = n
            if top is None:
                top = cur
            marks.append([pi + 1, y, cur, k])
        pages.append(top or cur)
    fz = next((x for x in pages if x), 1)
    pages = [x or fz for x in pages]
    json.dump({'pages': pages, 'marks': marks}, open(pdf[:-4] + '.daimon.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    from collections import Counter
    print(pdf, ''.join(map(str, pages)), len(marks), dict(Counter(m[2] for m in marks if m[3])))
