# -*- coding: utf-8 -*-
"""東京成徳 数学の解説（くわしい解説・とてもていねいな解説）の .daimon.json に小問の位置（marks）を足す。
問題用紙（スキャン）の marks は問題用紙の .daimon.json にあるものを使い、OCR（tesseract）はしない。
（OCR で読めなかった小問は 2026-12-09 に画像を見て手で足した。問題用紙の .daimon.json は書きかえない。）
大問の始まりの印は、pages（ページ→大問）と合うものだけ残す（途中の「(1)」で次の大問と読みちがえるのを防ぐ）。
使い方: python3 shomon_teinei.py 2022 2023 …（先に daimon_teinei.py）"""
import sys, os, json, glob
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import make_shomon_map as M

def clean(ms, pages):
    out, seen = [], set()
    for m in ms:
        if not m[3]:
            if (pages and pages[m[0] - 1] != m[2]) or m[2] in seen:
                continue
            seen.add(m[2])
        out.append(m)
    return out

for y in sys.argv[1:]:
    qj = sorted(glob.glob(os.path.join(M.ROOT, f'tokyoseitoku-{y}-sugaku-mondai*.daimon.json')))[-1]
    q = json.load(open(qj, encoding='utf-8')).get('marks', [])
    for js in sorted(glob.glob(os.path.join(M.ROOT, f'tokyoseitoku-{y}-sugaku-*.daimon.json'))):
        if 'mondai' in js:
            continue
        t = js[:-len('.daimon.json')] + '.pdf'
        data = json.load(open(js, encoding='utf-8'))
        a = M.make(t)
        ok = M.prune(q, a) if q else {}
        a = clean([m for m in a if not m[3] or m[3] in ok.get(m[2], ())], data.get('pages'))
        if len(a) >= 2:
            data['marks'] = a
        json.dump(data, open(js, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print(os.path.basename(js), '大問', len({m[2] for m in a}), '小問', sum(1 for m in a if m[3]),
              '／問題の小問', sum(1 for m in q if m[3]))
