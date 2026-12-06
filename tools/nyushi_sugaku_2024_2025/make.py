# -*- coding: utf-8 -*-
"""使い方: python3 make.py g2025|s2025|g2024|s2024 out.html
そのあと: cd <node_modules のある所> && node ../nyushi_sugaku2026_r4/render.js out.html out.pdf"""
import sys, importlib
import kit  # noqa  (r4 を path に入れる)
from build import build

if __name__ == '__main__':
    mod = importlib.import_module(sys.argv[1])
    open(sys.argv[2], 'w').write(build(mod.TITLE, mod.PROBS, mod.COVER))
