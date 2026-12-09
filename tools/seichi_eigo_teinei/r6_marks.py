# -*- coding: utf-8 -*-
"""正智深谷 英語 r6 くわしい解説の .daimon.json に、大問・小問の位置（marks）を書く（2026-12-09）。
見出し「大問X　…」（12pt 以上）と、1問のカードの番号「(n)」（10.5pt・左はし）を読む。
使い方: python3 r6_marks.py public/materials/seichi-年-回-eigo-r6-kaisetsu.pdf …"""
import sys, re, json
import pymupdf

for pdf in sys.argv[1:]:
    d = pymupdf.open(pdf)
    marks, pages, cur = [], [], 0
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
                y = round(max(l['bbox'][1] / H - 0.01, 0), 4)
                m = re.match(r'^大問\s*([A-H])', t)
                if m and sz >= 12:
                    hs.append((y, "ABCDEFGH".index(m.group(1)) + 1, 0))
                    continue
                m = re.fullmatch(r'\((\d{1,2})\)', t)
                if m and 10 <= sz < 11.5 and l['bbox'][0] < 60:
                    hs.append((y, None, int(m.group(1))))
        hs.sort()
        for y, dn, n in hs:
            if dn:
                cur = dn
                marks.append([pi + 1, y, dn, 0])
            elif cur:
                marks.append([pi + 1, y, cur, n])
        top = [m for m in marks if m[0] == pi + 1 and m[3] == 0 and m[1] < 0.5]
        pages.append(top[0][2] if top else (pages[-1] if pages else 0))
        if [m for m in marks if m[0] == pi + 1 and m[3] == 0]:
            pass
    js = pdf[:-4] + ".daimon.json"
    data = json.load(open(js)) if __import__("os").path.exists(js) else {}
    data["marks"] = marks
    data["pages"] = data.get("pages") or pages
    json.dump(data, open(js, "w"), ensure_ascii=False, separators=(",", ":"))
    print(pdf.split("/")[-1], len(marks))
