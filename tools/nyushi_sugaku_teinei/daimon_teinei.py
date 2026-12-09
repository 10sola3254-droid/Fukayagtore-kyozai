# -*- coding: utf-8 -*-
"""とてもていねいな解説の .daimon.json（各ページの大問番号）を作る。
1 問ごとにページの途中から始まることがあるので、make_daimon_map.py（ページ上 35% だけ読む）ではなく、
見出し「大問N ⑴」をページのどこでも読む。ページの上半分で始まる大問はそのページ、下半分ならつぎのページから。
使い方: python3 daimon_teinei.py public/materials/xxx-teinei.pdf … → このあと make_shomon_map.py で小問の位置を足す"""
import sys, re, json
import pymupdf

pat = re.compile(r'^大問\s*([1-9])\s*[⑴-⒇]')
for pdf in sys.argv[1:]:
    d = pymupdf.open(pdf)
    pages, cur = [], 0
    for p in d:
        H = p.rect.height
        hs = sorted((b[1] / H, int(pat.match(b[4].strip()).group(1))) for b in p.get_text('blocks') if pat.match(b[4].strip()))
        top = [n for y, n in hs if y < 0.5]
        pages.append(top[0] if top else (cur or (hs[0][1] if hs else 0)))
        if hs:
            cur = hs[-1][1]
    json.dump({'pages': pages}, open(pdf[:-4] + '.daimon.json', 'w'), ensure_ascii=False)
    print(pdf, ''.join(map(str, pages)))
