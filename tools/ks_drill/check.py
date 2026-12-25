# -*- coding: utf-8 -*-
"""検品（機械でできる所）： python3 check.py   → 「問題 0」になるまで直す"""
import json, re, os, sys, collections, build
bad = []
def B(*a): bad.append(' '.join(str(x) for x in a))
sets = [s + str(y) for s in 'rs' for y in range(2026, 2020, -1)]
tot = collections.Counter()
for sid in sets:
    f = os.path.join(build.DRILL, 'data', sid + '.js')
    raw = open(f, encoding='utf-8').read()
    D = json.loads(raw.split('=', 2)[2].rstrip(';\n'))
    if 'file://' in raw: B(sid, 'file:// が残っている')
    for m in re.findall(r'src="(img/[^"]+)"|href="(img/[^"]+)"', raw):
        p = m[0] or m[1]
        if not os.path.exists(os.path.join(build.DRILL, p)): B(sid, '画像がない', p)
    for d, ps in D['pages'].items():
        for p in ps:
            if not os.path.exists(os.path.join(build.DRILL, p)): B(sid, 'ページ画像がない', p)
    ds = {d['n'] for d in D['daimon']}
    for i, q in enumerate(D['qs']):
        tot[q['type']] += 1
        t = q['type']
        if q['d'] not in ds: B(sid, i, '大問の名前がない')
        if str(q['d']) not in D['pages']: B(sid, i, '問題用紙のページがない')
        if not q.get('kai'): B(sid, i, '解説がない')
        if t == 'choice':
            if not (0 <= q['a'] < len(q['ch'])): B(sid, i, '正解の番号が範囲の外')
            txt = [re.sub(r'<[^>]+>', '', c) for c in q['ch'] if c]
            if len(set(txt)) != len(txt): B(sid, i, '同じ選択肢がある', txt)
            if q.get('mix') and len(q['ch']) != 4: B(sid, i, '4択になっていない')
            if not q.get('mix') and not any(q['ch']) and '<img' not in q['q']: B(sid, i, '記号だけで図がない')
        elif t == 'multi':
            if not q['a'] or max(q['a']) >= len(q['ch']) or len(q['a']) >= len(q['ch']): B(sid, i, 'すべて選ぶ：正解がおかしい')
        elif t == 'order':
            if sorted(q['a']) != list(range(len(q['ch']))): B(sid, i, '並べかえ：記号がそろっていない')
        elif t == 'self':
            if not q.get('model'): B(sid, i, '答えの例がない')
        for k in ('q', 'kai', 'more', 'model'):
            s = re.sub(r'<svg.*?</svg>', '', q.get(k, ''), flags=re.S); s = re.sub(r'<[^>]+>', '', s)
            if re.search(r'\d\s*px', s): B(sid, i, k, 'px が文に入っている', re.findall(r'.{6}\d\s*px', s)[:2])
    es = [w.get('e') or 'Q:' + w['q'] for w in D['words']]
    for e, n in collections.Counter(es).items():
        if n > 1: B(sid, '語が重なっている', e)
    for j, w in enumerate(D['words']):
        tot['w' + w['k']] += 1
        txt = ' '.join(str(v) for v in w.values() if isinstance(v, str)) + ' '.join(w.get('ch', []))
        if '÷' in txt: B(sid, 'words', j, '÷ がある', txt[:40])
        if re.search(r'\d\s*/\s*\d', re.sub(r'\{[^{}]*\}', '', txt)): B(sid, 'words', j, '/ の割り算がある', txt[:50])
        if w['k'] == 'Q':
            if len(set(w['ch'])) != 4: B(sid, 'words', j, '選択肢が4つちがっていない', w['ch'])
        else:
            if not w['m'] or not w['e']: B(sid, 'words', j, '空の所がある')
            if w['e'] in w['m']: B(sid, 'words', j, '説明の中に答えの語がある', w['e'])
            if not w['r'] and w['k'] != '式': B(sid, 'words', j, '読みがない', w['e'])
            same = [x for x in D['words'] if x['k'] == w['k'] and x['c'] == w['c'] and x is not w]
            pool = D['pool'].get(w['c'] + w['k'], [])
            if len(set([x['e'] for x in same] + pool) - {w['e']}) < 3 and len([x for x in D['words'] if x['k'] != 'Q' and x['c'] == w['c']]) < 4: B(sid, 'words', j, '選択肢に使う語が足りない', w['e'])
        if not re.match(r'大問\d', w['s']): B(sid, 'words', j, '出た所がない')
        d = int(w['s'][2])
    cover = collections.Counter(int(w['s'][2]) for w in D['words'])
    for d in ds:
        if cover[d] < 3: B(sid, f'大問{d} の語が少ない（{cover[d]}）')
print(dict(tot))
print('問題', len(bad)); print('\n'.join(bad[:60]))
