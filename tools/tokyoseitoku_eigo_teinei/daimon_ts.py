# -*- coding: utf-8 -*-
"""東京成徳 英語「とてもていねいな解説」の .daimon.json（pages と marks）を作る。
大きな字の見出し「大問N　…」（大問のはじめ）と「大問N (M)」（1問の始まり）を読む。
使い方: python3 daimon_ts.py public/materials/tokyoseitoku-YYYY-eigo-teinei.pdf"""
import sys, re, json
import pymupdf

pat = re.compile(r'^大問\s*([1-9])(?:\s*\(\s*([0-9]{1,2})\s*\))?')
for pdf in sys.argv[1:]:
    d = pymupdf.open(pdf)
    pages, marks, cur = [], [], 0
    for pi, p in enumerate(d):
        H = p.rect.height
        hs = []
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                sp = [s for s in l['spans'] if s['text'].strip()]
                if not sp or max(s['size'] for s in sp) < 11:
                    continue
                t = ''.join(s['text'] for s in sp).strip()
                m = pat.match(t)
                if m and l['bbox'][1] / H < 0.2:
                    hs.append((round(l['bbox'][1] / H, 4), int(m.group(1)), int(m.group(2) or 0)))
        hs.sort()
        for y, n, k in hs:
            marks.append([pi + 1, y, n, k])
        top = [n for y, n, k in hs if y < 0.5]
        pages.append(top[0] if top else cur)
        if hs:
            cur = hs[-1][1]
    fz = next((x for x in pages if x), 1)
    pages = [x or fz for x in pages]
    json.dump({'pages': pages, 'marks': marks}, open(pdf[:-4] + '.daimon.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print(pdf, ''.join(map(str, pages)), len(marks))
