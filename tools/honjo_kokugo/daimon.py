#!/usr/bin/env python3
"""本庄東 国語：問題用紙とくわしい解説の .daimon.json（問題⇔解説の切りかえ・大問/番号へジャンプ）を作る。
  python3 tools/honjo_kokugo/daimon.py 2026_1
解説：各ページの上の見出し「一　問三 …」を読む（1問＝1ページの始まり）。
問題用紙：縦書きなのでページだけ合わせる（農大三の国語と同じ。位置は 0）。どのページに何問があるかは下の MONDAI に書く。
make_daimon_map.py・make_shomon_map.py・make_nav_map.py は使わない（keep）。
"""
import os, re, sys, json, glob
import pymupdf as fitz
BASE = os.path.dirname(os.path.abspath(__file__))
MAT = os.path.join(BASE, '..', '..', 'public', 'materials')
KAN = '一二三四五六七八九十'
# 問題用紙PDFのページ → [(大問, [小問…])]。大問の始まりのページは ('一', 0)。
MONDAI = {
    '2026_1': {1: [('一', [0])], 4: [('一', [1, 2, 3])], 5: [('一', [4, 5, 6])], 6: [('一', [7, 8, 9])],
               7: [('二', [0])], 10: [('二', [1, 2])], 11: [('二', [3, 4, 5])], 12: [('二', [6, 7, 8])], 13: [('二', [9])],
               14: [('三', [0, 1, 2, 3])], 15: [('三', [4, 5])]},
    '2025_2': {1: [('一', [0])], 5: [('一', [1, 2, 3, 4, 5])], 6: [('一', [6, 7, 8])], 7: [('一', [9])], 8: [('二', [0])],
               11: [('二', [1, 2, 3, 4, 5])], 12: [('二', [6, 7, 8, 9])], 13: [('三', [0, 1, 2, 3])], 14: [('三', [4, 5])]},
    '2023_1': {1: [('一', [0])], 4: [('一', [1, 2, 3, 4])], 5: [('一', [5, 6, 7])], 6: [('二', [0])], 8: [('二', [1, 2, 3, 4, 5])],
               9: [('二', [6, 7])], 10: [('三', [0, 1, 2, 3])], 11: [('三', [4, 5])]},
    '2023_2': {1: [('一', [0])], 5: [('一', [1, 2, 3, 4])], 6: [('一', [5, 6, 7])], 7: [('二', [0])], 11: [('二', [1, 2, 3, 4, 5, 6])],
               12: [('二', [7])], 13: [('三', [0, 1, 2, 3, 4])], 14: [('三', [5, 6, 7])]},
    '2024_1': {1: [('一', [0])], 5: [('一', [1, 2, 3, 4])], 6: [('一', [5, 6, 7])], 7: [('二', [0])], 10: [('二', [1, 2, 3])],
               11: [('二', [4, 5, 6, 7])], 12: [('三', [0, 1, 2])], 13: [('三', [3, 4, 5])]},
    '2024_2': {1: [('一', [0])], 4: [('一', [1, 2, 3])], 5: [('一', [4, 5, 6, 7])], 6: [('二', [0])], 9: [('二', [1, 2, 3, 4])],
               10: [('二', [5, 6, 7])], 11: [('三', [0, 1, 2])], 12: [('三', [3, 4])], 13: [('三', [5])]},
    '2025_1': {1: [('一', [0])], 4: [('一', [1])], 5: [('一', [2, 3, 4, 5])], 6: [('一', [6, 7, 8, 9])],
               7: [('二', [0])], 10: [('二', [1, 2])], 11: [('二', [3, 4, 5, 6])], 12: [('二', [7, 8, 9])],
               13: [('三', [0, 1, 2, 3])], 14: [('三', [4, 5])]},
    '2026_2': {1: [('一', [0])], 4: [('一', [1])], 5: [('一', [2, 3, 4, 5])], 6: [('一', [6, 7, 8, 9])],
               7: [('二', [0])], 10: [('二', [1, 2, 3, 4, 5])], 11: [('二', [6, 7, 8, 9])],
               12: [('三', [0, 1, 2, 3])], 13: [('三', [4, 5])]},
}


def latest(stem):
    c = glob.glob(os.path.join(MAT, stem + '.pdf')) + glob.glob(os.path.join(MAT, stem + '-r[0-9]*.pdf'))
    return max(c, key=lambda p: int((re.search(r'-r(\d+)\.pdf$', p) or [0, 1])[1])) if c else None


def pages_of(marks, n):
    pages, cur = [], marks[0][2]
    for p in range(1, n + 1):
        on = [m for m in marks if m[0] == p]
        if on: cur = on[0][2]
        pages.append(cur)
        if on: cur = on[-1][2]
    return pages


def kaisetsu(pdf):
    doc = fitz.open(pdf); marks = []; seen = set()
    for pn, page in enumerate(doc, 1):
        H = page.rect.height
        for b in sorted(page.get_text('blocks'), key=lambda b: b[1]):
            t = re.sub(r'\s+', '', b[4]); y = b[1] / H
            m = re.match(r'大問([一二三四五])', t)
            if m and '本文（' not in t and y < 0.3:
                d = KAN.index(m.group(1)) + 1
                if (d, 0) not in seen: seen.add((d, 0)); marks.append((pn, round(max(y - 0.01, 0), 4), d, 0))
            m = re.match(r'([一二三四五])問([一二三四五六七八九十])', t)
            if m and y < 0.1:
                d, s = KAN.index(m.group(1)) + 1, KAN.index(m.group(2)) + 1
                if (d, s) not in seen: seen.add((d, s)); marks.append((pn, round(max(y - 0.01, 0), 4), d, s))
    for d in sorted({m[2] for m in marks}):          # 大問の見出しがない大問（知識問題だけの大問）は、最初の問の所を始まりにする
        if (d, 0) not in seen:
            f = min(m for m in marks if m[2] == d)
            marks.append((f[0], round(max(f[1] - 0.005, 0), 4), d, 0))
    return sorted(marks), len(doc)


def main(key):
    y, k = key.split('_')
    q = os.path.join(MAT, 'honjo-%s-%s-kokugo-mondai.pdf' % (y, k))
    nq = len(fitz.open(q))
    mm = []
    for p in sorted(MONDAI[key]):
        for dai, subs in MONDAI[key][p]:
            for s in subs: mm.append((p, 0.0, KAN.index(dai) + 1, s))
    lab = lambda s: '' if s == 0 else '問' + KAN[s - 1]
    dq = {'pages': pages_of(mm, nq), 'keep': True, 'nav': [[p, yy, d, s, lab(s)] for p, yy, d, s in mm]}
    json.dump(dq, open(q[:-4] + '.daimon.json', 'w'), ensure_ascii=False)
    print(os.path.basename(q), len(mm), '番号', 'pages', dq['pages'])
    pdf = latest('honjo-%s-%s-kokugo-kaisetsu' % (y, k))
    if pdf:
        km, n = kaisetsu(pdf)
        dk = {'pages': pages_of(km, n), 'keep': True, 'marks': [list(m) for m in km], 'nav': [[p, yy, d, s, lab(s)] for p, yy, d, s in km]}
        json.dump(dk, open(pdf[:-4] + '.daimon.json', 'w'), ensure_ascii=False)
        same = sorted((m[2], m[3]) for m in km) == sorted((m[2], m[3]) for m in mm)
        print(os.path.basename(pdf), len(km), '番号', 'pages', dk['pages'], '' if same else '⚠ 問題用紙と番号の組がちがう')


if __name__ == '__main__':
    for a in sys.argv[1:]: main(a)
