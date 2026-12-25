# -*- coding: utf-8 -*-
"""本庄東 英語 くわしい解説（農大三のツール tools/nousan_eigo の core・common・render.js を使う）
  python3 build.py 2026_1 out.pdf
y2026_1/d1.py〜d6.py（D1〜D6：n・title・pt・head・qs）と ans.py（ANS＝答えの頭文字を順につないだもの。出版社の解答と照合して書く）。"""
import sys, os, re, json, subprocess, importlib
BASE = os.path.dirname(os.path.abspath(__file__))   # （HERE は core が上書きするので使わない）
NE = os.path.join(BASE, '..', 'nousan_eigo')
key = sys.argv[1]; year, kai = key.split('_')
sys.path.insert(0, NE); sys.path.insert(0, BASE); sys.path.insert(0, os.path.join(BASE, 'y' + key))
import core
from common import *
core.QC[9] = ('#F3E3C8', '#9A6B1F')
core.CSS += CSS_ADD + '.sl .spk{min-width:9mm}'
KAI = {'2026': '第%s回', '2025': '第%s回', '2024': '推薦第%s回', '2023': '推薦第%s回'}[year] % kai
body = ''
heads = []
i = 1
while os.path.exists(os.path.join(BASE, 'y' + key, 'd%d.py' % i)):
    D = getattr(importlib.import_module('d%d' % i), 'D%d' % i)
    body += daihead(D['n'], D['title'], D['pt'], first=(i == 1)) + D['head'] + ''.join(D['qs'])
    heads.append([D['n'], 0, '', '大問%d　%s' % (D['n'], D['title'])])
    for k, q in enumerate(D['qs'], 1):
        m = re.search(r'<div class="qh"><span class="nm"[^>]*>(.*?)</span><span>(.*?)</span>', q)
        heads.append([D['n'], k, m.group(1).replace(' ', ''), re.sub(r'<[^>]+>', '', m.group(2))])
    i += 1
html = core.page(body)
want = importlib.import_module('ans').ANS
mine = ''.join(build_answers(html))
print('正答:', want); print('解説:', mine)
if want != mine: sys.exit('正答と合わない')
json.dump(heads, open(os.path.join(BASE, 'y' + key, 'heads.json'), 'w'), ensure_ascii=False)   # daimon.py が使う（大問・番号・見出し）
hp = '/tmp/honjo_eigo_%s.html' % key
open(hp, 'w').write(html)
out = sys.argv[2] if len(sys.argv) > 2 else '/tmp/honjo_eigo_%s.pdf' % key
r = subprocess.run(['node', os.path.join(NE, 'render.js'), hp, out, '本庄東高校 %s年度 %s 英語 くわしい解説' % (year, KAI)], capture_output=True, text=True)
print(r.stdout.strip(), r.stderr[-400:])
