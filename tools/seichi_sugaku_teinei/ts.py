# -*- coding: utf-8 -*-
"""正智深谷 数学「とてもていねいな解説」の部品。
農三の「とてもていねいな解説」（tools/nousan_sugaku_teinei）と同じ形・同じ部品を使い、
図は正智のくわしい解説 r4/r5 の図（fig4.py・fig5.py・fig6.py、img/ の問題の図）を使い回す。"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'nousan_sugaku'))
sys.path.insert(0, os.path.join(HERE, '..', 'nousan_sugaku_teinei'))
sys.path.insert(0, HERE)
from tl import *  # noqa: F401,F403
from common import pairs, val_table, ratio, tree, bunpai, grid_table, fig_bags  # noqa: F401
from lib import ladder_pair, koushiki, angmark, rightmark, tick, lerp, circle, poly, pline, dot, text, line, svg  # noqa: F401

IMGD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'img')


def IM(yk, name, w=50):
    """問題の図（原本から切り出したもの）。yk='2026-1'"""
    return '<img src="file://%s/%s/%s" style="width:%dmm;display:block;margin:0 auto">' % (IMGD, yk, name, w)


def FW(s, w):
    """図を幅 w mm で置く"""
    return '<div style="width:%dmm;margin:1mm auto">%s</div>' % (w, s)


def mk_s(*pairs_):
    """マーク：mk_s((1,'3'),(2,'8')) → ［1］3 ［2］8"""
    return [('［%s］' % a, b) for a, b in pairs_]


def sban(n, t):
    """ステップの中の小さな番号つき見出し"""
    return '<p><b class="b">%s</b> %s</p>' % (n, t)


def big(s):
    return '<div style="font-size:15pt;text-align:center;margin:1mm 0">%s</div>' % s


def koushiki_box(title, body, fig='', figw=44):
    return dougu(title, body, fig, figw)


def sum_tbl(ok):
    """さいころ2回の表：マスに和、ok(和) のマスに赤○"""
    hd = '<table class="grid" style="font-size:12pt"><tr><th>1回目＼2回目</th>' + ''.join('<th>%d</th>' % b for b in range(1, 7)) + '</tr>'
    for a in range(1, 7):
        hd += '<tr><th>%d</th>' % a
        for b in range(1, 7):
            v = a + b
            if ok(v):
                hd += '<td><span style="display:inline-block;border:2.2px solid #c00000;border-radius:50%%;width:1.7em;line-height:1.6em;color:#c00000;font-weight:bold">%d</span></td>' % v
            else:
                hd += '<td>%d</td>' % v
        hd += '</tr>'
    return hd + '</table>'
