# -*- coding: utf-8 -*-
"""とてもていねいな解説PDFの .daimon.json（各ページの大問番号）を作る。
見出し「大問Ⅰ (i)」などのローマ数字を読む（make_daimon_map.py は (iii) などを数字と読みちがえるため、keep を付ける）。
使い方: python3 daimon.py ../../public/materials/seichi-2026-1-sugaku-teinei.pdf"""
import json, re, sys
import pymupdf as fitz
R = {'Ⅰ': 1, 'Ⅱ': 2, 'Ⅲ': 3, 'Ⅳ': 4, 'Ⅴ': 5, 'Ⅵ': 6, 'Ⅶ': 7}
for pdf in sys.argv[1:]:
    doc = fitz.open(pdf)
    cur, pages = 0, []
    for pg in doc:
        found = [R[c] for c in re.findall(r'大問\s*([ⅠⅡⅢⅣⅤⅥⅦ])', pg.get_text())]
        pages.append(found[0] if found else cur)
        if found:
            cur = found[-1]
    out = re.sub(r'\.pdf$', '.daimon.json', pdf)
    json.dump({'pages': pages, 'keep': True}, open(out, 'w'))
    print(out, ''.join(map(str, pages)))
