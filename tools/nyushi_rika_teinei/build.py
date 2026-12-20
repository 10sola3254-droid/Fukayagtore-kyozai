# -*- coding: utf-8 -*-
"""使い方: python3 build.py out.pdf d5 [d1 d2 ...]   （中身のモジュールを並べた順に1冊にする）"""
import sys, os, importlib, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rk
TITLE = '2026 公立入試 理科　もっとやさしい解説'
out = sys.argv[1]
secs = []
for name in sys.argv[2:]:
    secs += importlib.import_module(name).SECTIONS
html = '/tmp/rika_teinei.html'
open(html, 'w').write(rk.build(TITLE, secs))
subprocess.run(['node', os.path.join(rk.HERE, 'render.js'), html, out, TITLE], check=True)
