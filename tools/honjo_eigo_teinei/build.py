# -*- coding: utf-8 -*-
"""本庄東 英語「とてもていねいな解説」  python3 build.py 2026_1 out.pdf
y{key}/d1.py〜d6.py（CARDS）をつなげ、表紙をつけて PDF にする。答えは くわしい解説の ANS（出版社の解答と照合ずみ）と同じか確かめる。"""
import sys, os, re, subprocess, importlib, importlib.util
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B)
key, out = sys.argv[1], sys.argv[2]
year, kai = key.split('_')
import nt2
nt2.KEY = key
KAI = {'2024': '推薦第%s回', '2023': '推薦第%s回'}.get(year, '第%s回') % kai
def load(p, n):
    sp = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
body = ''
for i in range(1, 7):
    p = os.path.join(B, 'y' + key, f'd{i}.py')
    if os.path.exists(p): body += ''.join(load(p, f'_t{i}').CARDS)
name = f'本庄東高校 {year}年度 {KAI} 英語'
html = nt2.page(nt2.cover(name, name + '　大問1〜6', nt2.RULES, 'ここから練習すれば、英語が苦手でも点は上がります。') + body)
want = load(os.path.join(B, '..', 'honjo_eigo', 'y' + key, 'ans.py'), '_ans').ANS
mine = ''.join(re.sub(r'<[^>]+>', '', m).strip()[0] for m in re.findall(r'<div class="kv">(.*?)</div>', html) if '例' not in m)
print('正答:', want); print('解説:', mine, 'OK' if want == mine else '×ちがう')
if want != mine and not os.environ.get('PARTIAL'): sys.exit(1)
if nt2.MISS: print('⚠ カタカナがない語（kana.txt に足す）:', ' '.join(sorted(nt2.MISS)))
hp = f'/tmp/honjo-eigo-teinei-{key}.html'; open(hp, 'w').write(html)
r = subprocess.run(['node', os.path.join(B, '..', 'nousan_eigo_teinei', 'render.js'), hp, out, name + ' とてもていねいな解説'], capture_output=True, text=True)
print(r.stdout.strip(), r.stderr[-600:])
