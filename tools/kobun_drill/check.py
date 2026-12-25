# -*- coding: utf-8 -*-
"""public/drill/data/kobun-*.js を読んで、問題のまちがいをさがす。「まちがい 0」になるまで直す。"""
import os, re, json, glob
from common import ROOT
bad = 0; tot = dict(kana=0, shugo=0, bunpo=0, yaku=0, q=0)
def ng(*a):
    global bad; bad += 1; print('×', *a)
def norm(s): return re.sub(r'[、。「」『』（）()\s　・…]', '', s)
for f in sorted(glob.glob(os.path.join(ROOT, 'public', 'drill', 'data', 'kobun-*.js'))):
    if f.endswith('index.js'): continue
    D = json.loads(open(f, encoding='utf-8').read().split('=', 2)[2].rstrip(';\n'))
    i = D['id']
    for si, s in enumerate(D['S']):
        if len(s['o']) != len(s['t']): ng(i, '文', si, '原文と訳のかたまりの数がちがう')
        if any(not x.strip() for x in s['o'] + s['t']): ng(i, '文', si, '空のかたまり')
        tot['yaku'] += len(s['o'])
    for c in D['ck']:
        tot[c['k']] += 1
        if c['a'] in c['d']: ng(i, c['k'], c.get('w', ''), '正解がまちがいの選択肢に入っている')
        if len(set(c['d'])) != len(c['d']): ng(i, c['k'], c.get('w', ''), '同じ選択肢が2つ')
        if len(c['d']) < 1: ng(i, c['k'], c.get('w', ''), '選択肢が足りない')
        if c['s'] >= len(D['S']): ng(i, c['k'], '文の番号')
        if c['k'] == 'shugo' and c['c'] >= len(D['S'][c['s']]['o']): ng(i, 'shugo かたまりの番号')
        if c['k'] == 'kana':
            if re.search(r'[ゐゑ]', c['a']): ng(i, 'kana', c['w'], c['a'], '答えに ゐ・ゑ が残っている')
            if not any(norm(c['w'])[:1] in ''.join(s['o']) or (c['kj'] and c['kj'][:1] in ''.join(s['o'])) for s in [D['S'][c['s']]]): ng(i, 'kana', c['w'], 'その文に出てこない')
    for q in D['qs']:
        tot['q'] += 1
        if not (q.get('text') or '').strip(): ng(i, q['n'], '問題文がない')
        if q['kind'] == 'c':
            if not (0 <= q['a'] < len(q['opts'])): ng(i, q['n'], '正解の番号')
            if len(q['opts']) != len(q['labels']): ng(i, q['n'], '選択肢と記号の数')
            if len(q['opts']) < 2: ng(i, q['n'], '選択肢が1つ')
            if any(not o for o in q['opts']): ng(i, q['n'], '空の選択肢')
            js = [j for j in q.get('judge', []) if j[1] in '○×' and j[0] in q['labels']]
            if js and len(js) == len(q['labels']) and not q.get('neg'):
                o = [j[0] for j in js if j[1] == '○']
                if o != [q['labels'][q['a']]]: ng(i, q['n'], '解説の○（%s）と正解（%s）がちがう' % (o, q['labels'][q['a']]))
        elif not q.get('ans'): ng(i, q['n'], '答えがない')
        if not q.get('why') and not q.get('judge') and not q.get('miss') and not q.get('note'): ng(i, q['n'], '解説がない')
print('かなづかい %(kana)d　主語 %(shugo)d　文法 %(bunpo)d　現代語訳 %(yaku)d　過去問 %(q)d' % tot)
print('まちがい', bad)
