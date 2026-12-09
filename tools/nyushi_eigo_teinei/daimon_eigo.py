# -*- coding: utf-8 -*-
"""英語「とてもていねいな解説」の .daimon.json（pages と marks）を作る。
大きな字の見出し「大問N　…」（大問のはじめ）と「大問N No.M」「大問N 問M」（1問の始まり）を読む。
使い方: python3 daimon_eigo.py public/materials/xxx-teinei.pdf"""
import sys, re, json
import pymupdf

pat = re.compile(r'^大問\s*([1-9])(?:\s*(?:No\.\s*|問\s*)([0-9]{1,2}))?')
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
                    hs.append((round(l['bbox'][1] / H, 4), int(m.group(1)), int(m.group(2) or 0)))
        hs.sort()
        for y, n, k in hs:
            marks.append([pi + 1, y, n, k])
        top = [n for y, n, k in hs if y < 0.5]
        pages.append(top[0] if top else cur)
        if hs:
            cur = hs[-1][1]
    json.dump({'pages': pages, 'marks': marks}, open(pdf[:-4] + '.daimon.json', 'w'), ensure_ascii=False)
    print(pdf, ''.join(map(str, pages)), len(marks))
