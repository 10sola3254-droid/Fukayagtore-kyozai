#!/usr/bin/env python3
"""本庄東 英語：問題用紙とくわしい解説の .daimon.json（問題⇔解説の切りかえ・大問/番号へジャンプ）を作る。
  python3 tools/honjo_eigo/daimon.py 2026_1
解説：build.py が書いた y{key}/heads.json の見出しを、PDFの中で上から順にさがす。
問題用紙：スキャンなので、位置を下の MONDAI に手で書く（tesseract の行の位置から。ページ, 上からの割合, 大問, 小問）。
make_daimon_map.py・make_shomon_map.py・make_nav_map.py は使わない（keep）。
"""
import os, re, sys, json, glob
import pymupdf as fitz
BASE = os.path.dirname(os.path.abspath(__file__))
MAT = os.path.join(BASE, '..', '..', 'public', 'materials')
MONDAI = {
    '2026_1': [(1, 0.135, 1, 0), (2, 0.535, 1, 1), (2, 0.712, 1, 2), (2, 0.897, 1, 3), (3, 0.028, 1, 4), (3, 0.237, 1, 5), (3, 0.422, 1, 6), (3, 0.555, 1, 7), (3, 0.637, 1, 8), (3, 0.741, 1, 9),
               (4, 0.02, 2, 0), (4, 0.565, 2, 1), (4, 0.727, 2, 2), (5, 0.027, 2, 3), (5, 0.183, 2, 4),
               (6, 0.02, 3, 0), (6, 0.114, 3, 1), (6, 0.191, 3, 2), (6, 0.269, 3, 3), (6, 0.346, 3, 4),
               (6, 0.431, 4, 0), (6, 0.563, 4, 1), (6, 0.642, 4, 2), (6, 0.724, 4, 3), (6, 0.808, 4, 4),
               (7, 0.022, 5, 0), (7, 0.159, 5, 1), (7, 0.236, 5, 2), (7, 0.368, 5, 3), (7, 0.473, 5, 4),
               (7, 0.761, 6, 0), (7, 0.80, 6, 1)],
    '2026_2': [(1, 0.143, 1, 0), (2, 0.516, 1, 1), (2, 0.702, 1, 2), (2, 0.784, 1, 3), (3, 0.032, 1, 4), (3, 0.211, 1, 5), (3, 0.312, 1, 6), (3, 0.390, 1, 7), (3, 0.521, 1, 8), (3, 0.709, 1, 9), (4, 0.032, 2, 0), (4, 0.628, 2, 1), (4, 0.794, 2, 2), (5, 0.031, 2, 3), (5, 0.190, 2, 4), (6, 0.034, 3, 0), (6, 0.121, 3, 1), (6, 0.205, 3, 2), (6, 0.291, 3, 3), (6, 0.376, 3, 4), (6, 0.486, 4, 0), (6, 0.636, 4, 1), (6, 0.728, 4, 2), (6, 0.825, 4, 3), (6, 0.927, 4, 4), (7, 0.032, 5, 0), (7, 0.166, 5, 1), (7, 0.270, 5, 2), (7, 0.483, 5, 3), (7, 0.588, 5, 4), (7, 0.826, 6, 0), (7, 0.906, 6, 1)],
    '2025_1': [(1, 0.135, 1, 0), (2, 0.498, 1, 1), (2, 0.687, 1, 2), (2, 0.791, 1, 3), (3, 0.025, 1, 4), (3, 0.224, 1, 5), (3, 0.301, 1, 6), (3, 0.427, 1, 7), (3, 0.556, 1, 8), (3, 0.735, 1, 9),
               (4, 0.02, 2, 0), (4, 0.582, 2, 1), (4, 0.742, 2, 2), (5, 0.028, 2, 3), (5, 0.181, 2, 4),
               (6, 0.01, 3, 0), (6, 0.112, 3, 1), (6, 0.192, 3, 2), (6, 0.27, 3, 3), (6, 0.352, 3, 4), (6, 0.445, 4, 0), (6, 0.583, 4, 1), (6, 0.663, 4, 2), (6, 0.743, 4, 3), (6, 0.823, 4, 4),
               (7, 0.02, 5, 0), (7, 0.105, 5, 1), (7, 0.207, 5, 2), (7, 0.284, 5, 3), (7, 0.44, 5, 4), (7, 0.752, 6, 0), (7, 0.84, 6, 1)],
    '2025_2': [(1, 0.138, 1, 0), (2, 0.518, 1, 1), (2, 0.599, 1, 2), (2, 0.785, 1, 3), (3, 0.024, 1, 4), (3, 0.101, 1, 5), (3, 0.306, 1, 6), (3, 0.437, 1, 7), (3, 0.542, 1, 8), (3, 0.729, 1, 9),
               (4, 0.02, 2, 0), (4, 0.558, 2, 1), (4, 0.716, 2, 2), (5, 0.029, 2, 3), (5, 0.19, 2, 4),
               (6, 0.017, 3, 0), (6, 0.108, 3, 1), (6, 0.186, 3, 2), (6, 0.265, 3, 3), (6, 0.345, 3, 4), (6, 0.442, 4, 0), (6, 0.58, 4, 1), (6, 0.686, 4, 2), (6, 0.764, 4, 3), (6, 0.844, 4, 4),
               (7, 0.02, 5, 0), (7, 0.101, 5, 1), (7, 0.257, 5, 2), (7, 0.412, 5, 3), (7, 0.491, 5, 4), (7, 0.831, 6, 0), (7, 0.92, 6, 1)],
    '2024_1': [(1, 0.13, 1, 0), (2, 0.683, 1, 1), (2, 0.869, 1, 2), (3, 0.023, 1, 3), (3, 0.104, 1, 4), (3, 0.21, 1, 5), (3, 0.422, 1, 6), (3, 0.555, 1, 7), (3, 0.74, 1, 8), (4, 0.023, 1, 9),
               (5, 0.017, 2, 0), (5, 0.606, 2, 1), (5, 0.766, 2, 2), (6, 0.027, 2, 3), (6, 0.184, 2, 4),
               (7, 0.019, 3, 0), (7, 0.104, 3, 1), (7, 0.185, 3, 2), (7, 0.265, 3, 3), (7, 0.344, 3, 4), (7, 0.438, 4, 0), (7, 0.578, 4, 1), (7, 0.658, 4, 2), (7, 0.737, 4, 3), (7, 0.843, 4, 4),
               (8, 0.016, 5, 0), (8, 0.105, 5, 1), (8, 0.264, 5, 2), (8, 0.368, 5, 3), (8, 0.525, 5, 4), (8, 0.805, 6, 0), (8, 0.896, 6, 1)],
}


def latest(stem):
    c = glob.glob(os.path.join(MAT, stem + '.pdf')) + glob.glob(os.path.join(MAT, stem + '-r[0-9]*.pdf'))
    return max(c, key=lambda p: int((re.search(r'-r(\d+)\.pdf$', p) or [0, 1])[1])) if c else None


def pack(marks, labels, npages):
    marks = sorted(marks)
    pages, cur = [], marks[0][2]
    for p in range(1, npages + 1):
        on = [m for m in marks if m[0] == p]
        if on and on[0][1] < 0.2: cur = on[0][2]
        pages.append(cur)
        if on: cur = on[-1][2]
    nav = [[p, y, d, s, '' if s == 0 else labels[(d, s)]] for p, y, d, s in marks]
    return {'pages': pages, 'keep': True, 'marks': [list(m) for m in marks], 'nav': nav}


def kaisetsu(pdf, heads):
    doc = fitz.open(pdf); marks = []; cp, cy = 0, -1.0
    for d, s, no, ttl in heads:
        found = None
        for key in (ttl, ttl[:10], ttl[:6]):
            for pn in range(cp, len(doc)):
                hits = [r for r in doc[pn].search_for(key) if (pn > cp or r.y0 > cy + 2)]
                if hits:
                    r = min(hits, key=lambda r: r.y0); found = (pn, r.y0); break
            if found: break
        if not found:
            print('  ⚠ 見出しが見つからない', d, s, ttl); continue
        cp, cy = found
        marks.append((cp + 1, round(max(cy - 6, 0) / doc[cp].rect.height, 4), d, s))
    return marks, len(doc)


def main(key):
    y, k = key.split('_')
    heads = json.load(open(os.path.join(BASE, 'y' + key, 'heads.json')))
    labels = {(d, s): no for d, s, no, ttl in heads}
    out = []
    for kind in ('kaisetsu',):
        pdf = latest('honjo-%s-%s-eigo-%s' % (y, k, kind))
        if pdf:
            m, n = kaisetsu(pdf, heads); out.append((pdf, pack(m, labels, n)))
    q = os.path.join(MAT, 'honjo-%s-%s-eigo-mondai.pdf' % (y, k))
    out.append((q, pack(MONDAI[key], labels, len(fitz.open(q)))))
    keys = [sorted((m[2], m[3]) for m in d['marks']) for _, d in out]
    for (pdf, d), ks in zip(out, keys):
        json.dump(d, open(pdf[:-4] + '.daimon.json', 'w'), ensure_ascii=False)
        print(os.path.basename(pdf), len(d['marks']), '番号', 'pages', d['pages'], '' if ks == keys[-1] else '⚠ 問題用紙と番号の組がちがう')


if __name__ == '__main__':
    for a in sys.argv[1:]: main(a)
