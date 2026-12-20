# -*- coding: utf-8 -*-
"""使い方: python3 build.py 2026 out.pdf d1 d2 d3 d4 d5
         python3 build.py 2025 out.pdf y25_1 y25_2 y25_3 y25_4 y25_5
（年度と、中身のモジュールを並べた順に1冊にする。そのあと mkmap.py で .daimon.json を作る）"""
import sys, os, importlib, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rk
year, out = sys.argv[1], sys.argv[2]
TITLE = '%s 公立入試 理科　もっとやさしい解説' % year
secs = []
for name in sys.argv[3:]:
    secs += importlib.import_module(name).SECTIONS
html = '/tmp/rika_teinei_%s.html' % year
open(html, 'w').write(rk.build(TITLE, secs))
subprocess.run(['node', os.path.join(rk.HERE, 'render.js'), html, out, TITLE], check=True)
