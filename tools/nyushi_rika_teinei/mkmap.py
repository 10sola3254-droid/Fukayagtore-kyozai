# -*- coding: utf-8 -*-
"""もっとやさしい解説 PDF の .daimon.json（pages・marks・nav）を作る。
  python3 mkmap.py xxx-teinei.pdf
見出しの「大問N / 問M」（qhead）と、大問のはじめのページ「大問N　…」（dmap）の位置を読む。
問題⇔解説⇔やさしい解説で、見ている問題と同じ問題へ飛ぶために使う（app.js の whereAt / placeOf）。"""
import sys, re, json
import pymupdf as fitz

pdf = sys.argv[1]
d = fitz.open(pdf)
marks, pages = [], []
cur = 0
for pn, pg in enumerate(d, 1):
    H = pg.rect.height
    lines = []
    for b in pg.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            t = ''.join(s['text'] for s in l['spans']).strip()
            if t:
                lines.append((l['bbox'][1], l['bbox'][0], t, max(s['size'] for s in l['spans'])))
    lines.sort()
    for i, (y, x, t, sz) in enumerate(lines):
        m = re.fullmatch(r'大問(\d)', t)
        if m and y < H * 0.9:
            # 次の行が「問M」なら小問の見出し
            nxt = [l for l in lines if 0 < l[0] - y < 25 and abs(l[1] - x) < 20 and re.fullmatch(r'問(\d+)[⑴⑵⑶]?', l[2])]
            dd = int(m.group(1))
            if nxt:
                s = int(re.fullmatch(r'問(\d+)[⑴⑵⑶]?', nxt[0][2]).group(1))
                marks.append([pn, round(max(0, y - 6) / H, 4), dd, s])
                cur = dd
        m2 = re.match(r'大問(\d)\u3000', t)
        if m2 and sz > 15:
            dd = int(m2.group(1))
            marks.append([pn, round(max(0, y - 6) / H, 4), dd, 0])
            cur = dd
    pages.append(cur)
marks.sort(key=lambda m: (m[0], m[1]))
nav = [[m[0], m[1], m[2], m[3], ('問%d' % m[3]) if m[3] else ''] for m in marks]
out = pdf[:-4] + '.daimon.json'
json.dump({'pages': pages, 'marks': marks, 'nav': nav}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
print(out, len(marks), 'marks')
for m in marks: print(m)
