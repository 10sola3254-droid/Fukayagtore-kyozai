# -*- coding: utf-8 -*-
"""とてもていねいな解説の .daimon.json に小問の位置（marks）を足す。
問題用紙（スキャン）の marks はすでに .daimon.json にあるのでそれを使い、OCR（tesseract）はしない。
問題用紙・ほかの解説の .daimon.json は書きかえない。
使い方: python3 shomon_teinei.py 2022 2023 …（先に daimon_teinei.py）"""
import sys, os, json, glob
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import make_shomon_map as M

for y in sys.argv[1:]:
    t = os.path.join(M.ROOT, f'tokyoseitoku-{y}-sugaku-teinei.pdf')
    qj = sorted(glob.glob(os.path.join(M.ROOT, f'tokyoseitoku-{y}-sugaku-mondai*.daimon.json')))[-1]
    q = json.load(open(qj, encoding='utf-8')).get('marks', [])
    a = M.make(t)
    ok = M.prune(q, a) if q else {}
    a = [m for m in a if not m[3] or m[3] in ok.get(m[2], ())]
    js = t[:-4] + '.daimon.json'
    data = json.load(open(js, encoding='utf-8'))
    if len(a) >= 2:
        data['marks'] = a
    json.dump(data, open(js, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(y, os.path.basename(qj), '大問', len({m[2] for m in a}), '小問', sum(1 for m in a if m[3]),
          '問題の小問', sum(1 for m in q if m[3]))
