# -*- coding: utf-8 -*-
"""とてもていねいな解説の .daimon.json（各ページの大問番号）を作る（../nyushi_sugaku_teinei/daimon_teinei.py と同じ考え方）。
見出し「大問N (k)」「大問N ①」「大問N」をページのどこでも読む。上半分で始まる大問はそのページ、下半分ならつぎのページから。
使い方: python3 daimon_teinei.py public/materials/tokyoseitoku-YYYY-sugaku-teinei.pdf … → このあと make_shomon_map.py"""
import sys, re, json
import pymupdf

pat = re.compile(r'^大問\s*([1-9])(?:\s*[\(（⑴-⒇]|\s*$|\s+[①②③])')
for pdf in sys.argv[1:]:
    d = pymupdf.open(pdf)
    pages, cur = [], 0
    for p in d:
        H = p.rect.height
        hs = []
        for b in p.get_text('blocks'):
            for ln in b[4].split('\n'):
                mm = pat.match(ln.strip())
                if mm:
                    hs.append((b[1] / H, int(mm.group(1))))
                    break
        hs.sort()
        top = [n for y, n in hs if y < 0.5]
        pages.append(top[0] if top else (cur or (hs[0][1] if hs else 0)))
        if hs:
            cur = hs[-1][1]
    json.dump({'pages': pages}, open(pdf[:-4] + '.daimon.json', 'w'), ensure_ascii=False)
    print(pdf, ''.join(map(str, pages)))
