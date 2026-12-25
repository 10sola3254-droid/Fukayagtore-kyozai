# -*- coding: utf-8 -*-
"""作るときの下調べ：1問ごとの 型・答え・（書く問題は問題文）・語句 を1行で出す。 python3 digest.py r2025"""
import sys, build, ext
for sid in sys.argv[1:]:
    data, qs, im = build.build(sid)
    print('=====', sid)
    for q in qs:
        t = q['type'] + ('*' if q.get('mix') else '')
        line = f"{q['i']}|{q['d']}{q['no']}|{t}{len(q.get('ch', [])) if t != 'self' else ''}|{q['ttl']}|A:{q['ans'][:110]}"
        if q['type'] == 'self' or q.get('always'): line += f"|Q:{q['qtext'][:170]}"
        if q.get('goku'): line += f"|G:{q['goku'][:120]}"
        print(line)
