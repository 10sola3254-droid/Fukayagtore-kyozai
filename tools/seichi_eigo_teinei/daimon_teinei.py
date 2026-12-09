# -*- coding: utf-8 -*-
"""正智深谷 英語「とてもていねいな解説」の .daimon.json（pages と marks）を作る。
見出し「大問X　…」（大問のはじめ）と「大問X (n)」（1問の始まり）を読む。X は A〜H（A=1…）。
使い方: python3 daimon_teinei.py public/materials/seichi-年-回-eigo-teinei.pdf"""
import sys, re, json
import pymupdf

pat = re.compile(r'^大問\s*([A-H])(?:\s*\(\s*(\d{1,2})\s*\))?')
for pdf in sys.argv[1:]:
    d = pymupdf.open(pdf)
    pages, marks, cur = [], [], 0
    for pi, p in enumerate(d):
        H = p.rect.height
        hs = []
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                sp = [s for s in l['spans'] if s['text'].strip()]
                if not sp or max(s['size'] for s in sp) < 12.5:
                    continue
                t = ''.join(s['text'] for s in sp).strip()
                m = pat.match(t)
                if m:
                    hs.append((round(max(l['bbox'][1] / H - 0.01, 0), 4), "ABCDEFGH".index(m.group(1)) + 1, int(m.group(2) or 0)))
        hs = sorted(set(hs))
        for y, n, k in hs:
            marks.append([pi + 1, y, n, k])
        top = [n for y, n, k in hs if y < 0.5]
        pages.append(top[0] if top else cur)
        if hs:
            cur = hs[-1][1]
    json.dump({'pages': pages, 'marks': marks}, open(pdf[:-4] + '.daimon.json', 'w'), ensure_ascii=False)
    print(pdf, ''.join(map(str, pages)), len(marks))
