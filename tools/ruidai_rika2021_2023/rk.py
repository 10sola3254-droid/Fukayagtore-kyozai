# -*- coding: utf-8 -*-
"""2021〜2023 理科 類題プリントの部品（ruidai_rika2026/rf.py の上に追加の図）"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(1, os.path.join(HERE, '..', 'ruidai_rika2026'))
from rf import *   # noqa
GRN = '#2e7d32'


def ns(s):
    """自動寸法線の対象から外す"""
    return s.replace('<svg ', '<svg data-sunpo="0" ', 1)


def blkf(B, B_NO, U, field):
    def blk(i, ttl, ans, *parts):
        return wrap(rhead(field, U + B_NO[i], ttl), mondai(B[i][0]), answer(ans), *parts)
    return blk


def pulley(F, d, w=120, h=150):
    """動滑車：天井・糸2本・物体"""
    s = line((10, 10), (110, 10), '#555', 3)
    s += line((40, 10), (40, 80)) + line((80, 80), (80, 40))
    s += circle((60, 80), 20, '#000', 1.8, '#eee') + dot((60, 80), 3)
    s += circle((80, 30), 10, '#000', 1.5, '#eee') + line((90, 30), (90, 60)) + text((98, 64), '引く', 11, RED, 'start')
    s += line((60, 80), (60, 108)) + '<rect x="40" y="108" width="40" height="26" fill="#fff" stroke="#000" stroke-width="1.5"/>' + text((60, 121), F, 12)
    return ns(svg(w, h, s, 150))


def mini_graph(pts, flat=None, w=120, h=95, xl='炭素', yl='CO₂'):
    x0, y0 = 16, h - 14
    s = line((x0, y0), (w - 6, y0), '#000', 1.2) + line((x0, y0), (x0, 6), '#000', 1.2)
    s += text((w - 6, y0 + 9), xl, 9, '#000', 'end') + text((x0 + 3, 8), yl, 9, '#000', 'start')
    s += pline([(x0 + a * (w - 26), y0 - b * (h - 26)) for a, b in pts], RED, 2.2)
    return ns(svg(w, h, s, 150))
