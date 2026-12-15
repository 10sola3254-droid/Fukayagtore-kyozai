# -*- coding: utf-8 -*-
"""使い方: python3 make.py g2023|s2023|g2022|s2022|g2021|s2021 out.html"""
import sys, importlib
import kit2  # noqa
from build import build

if __name__ == '__main__':
    mod = importlib.import_module(sys.argv[1])
    open(sys.argv[2], 'w').write(build(mod.TITLE, mod.PROBS, mod.COVER))
