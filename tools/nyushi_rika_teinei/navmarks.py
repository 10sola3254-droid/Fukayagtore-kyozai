# -*- coding: utf-8 -*-
"""問題・くわしい解説の .daimon.json の marks を、小問まで入った nav から作る（marks が大問だけのとき）。
  python3 navmarks.py a.daimon.json b.daimon.json ...
問題⇔解説⇔やさしい解説の切りかえで、大問の始まりではなく同じ小問へ飛ぶようにするため。"""
import sys, json
for f in sys.argv[1:]:
    d = json.load(open(f))
    mk = d.get('marks') or []
    if any(m[3] for m in mk) or not d.get('nav'):
        print(f, 'skip'); continue
    d['marks'] = [n[:4] for n in d['nav']]
    json.dump(d, open(f, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(f, len(d['marks']), 'marks')
