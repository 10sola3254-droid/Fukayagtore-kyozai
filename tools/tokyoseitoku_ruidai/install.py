# -*- coding: utf-8 -*-
"""類題プリントを Gトレに入れる：python3 tools/tokyoseitoku_ruidai/install.py 年度 出力フォルダ
materials.json の旧 masterNN を ruidaiNN に置きかえ、_redirects を足し、PDFをコピー（圧縮は別に compress_pdfs.py）"""
import sys, os, re, json, shutil, glob
Y, SRC = sys.argv[1], sys.argv[2]
TITLES = json.load(open(os.path.join(os.path.dirname(__file__), 'titles.json'), encoding='utf-8'))[Y]
K = {'sugaku': '数学', 'eigo': '英語', 'kokugo': '国語'}
F = f'東京成徳深谷高校/{Y}年度/類題プリント（大問別）/'
p = 'public/materials.json'
lines = open(p, encoding='utf-8').read().split('\n')
out, done, redir = [], set(), []
for l in lines:
    m = re.search(rf'tokyoseitoku-{Y}-(sugaku|eigo|kokugo)-master(\d\d)(-\d)?\.pdf', l)
    if m:
        sub = m.group(1)
        redir.append(f'/materials/{m.group(0)} /materials/tokyoseitoku-{Y}-{sub}-ruidai{m.group(2)}.pdf 302')
        if sub not in done:
            done.add(sub)
            for i, t in enumerate(TITLES[sub], 1):
                out.append(f'  {{"教科": "私立入試対策", "フォルダ": "{F}{K[sub]}", "単元": "{Y}年度", "細かい単元": "{t}", "URL": "materials/tokyoseitoku-{Y}-{sub}-ruidai{i:02d}.pdf"}},')
        continue
    out.append(l)
open(p, 'w', encoding='utf-8').write('\n'.join(out))
json.load(open(p, encoding='utf-8'))
with open('public/_redirects', 'a') as f:
    f.write('\n'.join(redir) + '\n')
for s in sorted(glob.glob(os.path.join(SRC, f'tokyoseitoku-{Y}-*-ruidai0*.pdf'))):
    shutil.copy(s, 'public/materials/')
for o in glob.glob(f'public/materials/tokyoseitoku-{Y}-*-master*.pdf'):
    os.remove(o)
print(len(done), 'subjects', len(redir), 'redirects')
