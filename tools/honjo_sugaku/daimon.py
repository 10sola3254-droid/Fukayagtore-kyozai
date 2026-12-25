#!/usr/bin/env python3
"""本庄東 数学：問題用紙とくわしい解説の .daimon.json（問題⇔解説の切りかえ・大問/番号へジャンプ）を作る。
  python3 tools/honjo_sugaku/daimon.py 2026-1
解説は見出し「大問1(3)」をPDFから読む。問題用紙はスキャンなので、位置（ページ, 上からの割合）を下の MONDAI に手で書く。
make_daimon_map.py・make_shomon_map.py・make_nav_map.py は使わない（keep を付けてある）。
"""
import os, re, sys, json, glob
import pymupdf as fitz
MAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'public', 'materials')
# 試験 → [(ページ, 上からの位置, 大問, 小問), ...]  小問0＝大問の始まり
MONDAI = {
    '2026-1': [(1, 0.04, 1, 0), (1, 0.08, 1, 1), (1, 0.125, 1, 2), (1, 0.18, 1, 3), (1, 0.23, 1, 4), (1, 0.305, 1, 5), (1, 0.39, 1, 6), (1, 0.495, 1, 7),
               (1, 0.58, 1, 8), (1, 0.80, 1, 9), (2, 0.02, 1, 10), (2, 0.365, 2, 0), (2, 0.45, 2, 1), (2, 0.50, 2, 2), (2, 0.555, 2, 3),
               (3, 0.02, 3, 0), (3, 0.115, 3, 1), (3, 0.165, 3, 2), (3, 0.215, 3, 3), (3, 0.42, 4, 0), (3, 0.58, 4, 1), (3, 0.635, 4, 2), (3, 0.69, 4, 3),
               (4, 0.02, 5, 0), (4, 0.125, 5, 1), (4, 0.18, 5, 2), (4, 0.235, 5, 3), (4, 0.50, 6, 0), (4, 0.66, 6, 1), (4, 0.715, 6, 2), (4, 0.77, 6, 3)],
    '2026-2': [(1, 0.05, 1, 0), (1, 0.095, 1, 1), (1, 0.165, 1, 2), (1, 0.23, 1, 3), (1, 0.295, 1, 4), (1, 0.36, 1, 5), (1, 0.455, 1, 6), (1, 0.585, 1, 7),
               (1, 0.685, 1, 8), (1, 0.755, 1, 9), (2, 0.02, 1, 10), (2, 0.37, 2, 0), (2, 0.50, 2, 1), (2, 0.555, 2, 2), (2, 0.61, 2, 3),
               (3, 0.025, 3, 0), (3, 0.155, 3, 1), (3, 0.205, 3, 2), (3, 0.255, 3, 3), (3, 0.415, 4, 0), (3, 0.62, 4, 1), (3, 0.675, 4, 2), (3, 0.73, 4, 3),
               (4, 0.03, 5, 0), (4, 0.135, 5, 1), (4, 0.19, 5, 2), (4, 0.24, 5, 3), (4, 0.455, 6, 0), (4, 0.565, 6, 1), (4, 0.615, 6, 2), (4, 0.725, 6, 3)],
    '2025-1': [(1, 0.045, 1, 0), (1, 0.095, 1, 1), (1, 0.145, 1, 2), (1, 0.20, 1, 3), (1, 0.255, 1, 4), (1, 0.308, 1, 5), (1, 0.36, 1, 6), (1, 0.44, 1, 7),
               (1, 0.52, 1, 8), (1, 0.60, 1, 9), (1, 0.72, 1, 10), (2, 0.025, 2, 0), (2, 0.168, 2, 1), (2, 0.22, 2, 2), (2, 0.27, 2, 3),
               (3, 0.025, 3, 0), (3, 0.178, 3, 1), (3, 0.23, 3, 2), (3, 0.283, 3, 3), (3, 0.425, 4, 0), (3, 0.55, 4, 1), (3, 0.60, 4, 2), (3, 0.653, 4, 3),
               (4, 0.02, 5, 0), (4, 0.143, 5, 1), (4, 0.195, 5, 2), (4, 0.246, 5, 3), (4, 0.385, 6, 0), (4, 0.48, 6, 1), (4, 0.533, 6, 2), (4, 0.586, 6, 3)],
    '2025-2': [(1, 0.05, 1, 0), (1, 0.097, 1, 1), (1, 0.146, 1, 2), (1, 0.207, 1, 3), (1, 0.266, 1, 4), (1, 0.325, 1, 5), (1, 0.395, 1, 6), (1, 0.478, 1, 7),
               (1, 0.585, 1, 8), (1, 0.665, 1, 9), (2, 0.02, 1, 10), (2, 0.325, 2, 0), (2, 0.438, 2, 1), (2, 0.492, 2, 2), (2, 0.545, 2, 3),
               (3, 0.015, 3, 0), (3, 0.072, 3, 1), (3, 0.119, 3, 2), (3, 0.172, 3, 3), (3, 0.31, 4, 0), (3, 0.49, 4, 1), (3, 0.57, 4, 2), (3, 0.65, 4, 3),
               (4, 0.015, 5, 0), (4, 0.17, 5, 1), (4, 0.275, 5, 2), (4, 0.327, 5, 3), (4, 0.46, 6, 0), (4, 0.588, 6, 1), (4, 0.641, 6, 2), (4, 0.695, 6, 3)],
}


def latest(stem):
    c = glob.glob(os.path.join(MAT, stem + '.pdf')) + glob.glob(os.path.join(MAT, stem + '-r[0-9]*.pdf'))
    return max(c, key=lambda p: int((re.search(r'-r(\d+)\.pdf$', p) or [0, 1])[1])) if c else None


def pack(marks, npages):
    marks = sorted(marks)
    pages, cur = [], marks[0][2]
    for p in range(1, npages + 1):
        first = [m for m in marks if m[0] == p]
        if first and first[0][1] < 0.2: cur = first[0][2]
        pages.append(cur)
        if first: cur = first[-1][2]
    nav = [[p, y, d, s, '' if s == 0 else '(%d)' % s] for p, y, d, s in marks]
    return {'pages': pages, 'keep': True, 'marks': [list(m) for m in marks], 'nav': nav}


def kaisetsu(pdf):
    doc = fitz.open(pdf); marks = []
    for pn, page in enumerate(doc, 1):
        H = page.rect.height
        for b in page.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                t = ''.join(s['text'] for s in l['spans']); size = max((s['size'] for s in l['spans']), default=0)
                y = round(max(l['bbox'][1] - 4, 0) / H, 4)
                m = re.search(r'大問\s*(\d+)\s*[(（](\d+)[)）]', t)
                if m and size >= 13: marks.append((pn, y, int(m.group(1)), int(m.group(2))))
                elif re.match(r'^大問\s*(\d+)[\s　]', t) and size >= 12: marks.append((pn, y, int(re.match(r'^大問\s*(\d+)', t).group(1)), 0))
    return pack(sorted(set(marks)), len(doc))


def main(key):
    y, k = key.split('-')
    out = []
    for kind in ('kaisetsu', 'teinei'):
        pdf = latest('honjo-%s-%s-sugaku-%s' % (y, k, kind))
        if pdf: out.append((pdf, kaisetsu(pdf)))
    q = os.path.join(MAT, 'honjo-%s-%s-sugaku-mondai.pdf' % (y, k))
    out.append((q, pack(MONDAI[key], len(fitz.open(q)))))
    keys = [sorted((m[2], m[3]) for m in d['marks']) for _, d in out]
    for (pdf, d), ks in zip(out, keys):
        json.dump(d, open(pdf[:-4] + '.daimon.json', 'w'), ensure_ascii=False)
        print(os.path.basename(pdf), len(d['marks']), '番号', 'pages', d['pages'], '' if ks == keys[-1] else '⚠ 問題用紙と番号の組がちがう')


if __name__ == '__main__':
    for a in sys.argv[1:]: main(a)
