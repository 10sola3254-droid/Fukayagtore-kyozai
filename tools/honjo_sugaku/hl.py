# -*- coding: utf-8 -*-
"""本庄東高校 数学 くわしい解説の共通部品（農大三のツール tools/nousan_sugaku をそのまま使う）"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'nousan_sugaku'))
from nl import *
from common import _sunpo as sunpo


def tbl(head, rows, hl=(), ng=(), fs=11, w=None):
    """かんたんな表。hl の行は薄い黄色、ng の行は灰色"""
    st = 'border-collapse:collapse;margin:1mm 0;font-size:%gpt;%s' % (fs, 'width:%s;' % w if w else '')
    td = 'border:1px solid #888;padding:0.5mm 2.5mm;text-align:center'
    h = '<table style="%s"><tr>%s</tr>' % (st, ''.join('<th style="%s;background:#e3ecf6;color:#1f4e79">%s</th>' % (td, c) for c in head))
    for i, r in enumerate(rows):
        bg = ';background:#fff6b3' if i in hl else (';background:#eee;color:#777' if i in ng else '')
        h += '<tr>%s</tr>' % ''.join('<td style="%s%s">%s</td>' % (td, bg, c) for c in r)
    return h + '</table>'


def P(s, cls=''):
    return '<p%s>%s</p>' % (' class="%s"' % cls if cls else '', s)
