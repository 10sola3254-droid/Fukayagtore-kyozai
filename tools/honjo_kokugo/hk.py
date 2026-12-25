# -*- coding: utf-8 -*-
"""農大三の国語ツール（tools/nousan_kokugo）の部品を、本庄東のフォルダ（clean/・ocr/・img/）で動かすための設定。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'nousan_kokugo'))
import shots, locate
shots.CLEAN = os.path.join(HERE, 'clean', 'p%d.png')
locate.OCR = os.path.join(HERE, 'ocr', 'p%d.hocr')

import functools
@functools.lru_cache(None)
def _tiers(p):
    """本庄東の国語は1ページ1段・上下いっぱいまで本文（上に点線はなく、右はしに縦の点線）。"""
    H = shots.gray(p).shape[0]
    return [(12, H - 12)]
shots.tiers = _tiers

import json
locate._tiers = functools.lru_cache(None)(lambda: json.load(open(os.path.join(HERE, 'ocr', 'tiers.json'))))

if not os.path.exists(shots.FONT):
    for _f in ('/root/.fonts/BIZUDPGothic-Bold.ttf', '/home/claude/fonts/BIZUDPGothic-Bold.ttf'):
        if os.path.exists(_f): shots.FONT = _f; break
