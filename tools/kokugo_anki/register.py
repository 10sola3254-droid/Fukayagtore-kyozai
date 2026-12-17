# -*- coding: utf-8 -*-
"""国語「入試に出る暗記」を materials.json に登録（同じ URL があれば書きかえ、なければ最後に足す）
使い方: python3 tools/kokugo_anki/register.py
"""
import json, os
from units import UNITS

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
P = os.path.join(ROOT, 'public', 'materials.json')
lines = open(P, encoding='utf-8').read().rstrip().split('\n')
assert lines[0] == '[' and lines[-1] == ']'
body = [l.rstrip(',') for l in lines[1:-1]]
rows = [json.loads(l) for l in body]
for u in UNITS:
    if not os.path.exists(os.path.join(ROOT, 'public', u['url'])):
        continue
    e = {'教科': '国語', '単元': u['tangen'], '細かい単元': u['name'], 'URL': u['url']}
    hit = [i for i, r in enumerate(rows) if r.get('URL') == u['url'] or (r.get('教科') == '国語' and r.get('細かい単元', '').startswith(u['no'] + ' '))]
    if hit:
        rows[hit[0]] = e
    else:
        # 同じ単元の最後のうしろ（なければ国語の最後、なければ全体の最後）
        idx = [i for i, r in enumerate(rows) if r.get('教科') == '国語']
        rows.insert((idx[-1] + 1) if idx else len(rows), e)
out = '[\n' + ',\n'.join('  ' + json.dumps(r, ensure_ascii=False) for r in rows) + '\n]\n'
json.loads(out)
open(P, 'w', encoding='utf-8').write(out)
print('国語:', sum(1 for r in rows if r.get('教科') == '国語'), '件')
