# -*- coding: utf-8 -*-
"""2024 理科 もっとやさしい解説：共通（問題PDFはスキャンなので、上からの位置の割合で切り出す）"""
from rk import *

PDF = '/home/claude/repo/public/materials/nyushi-2024-rika-mondai-c.pdf'
H = 725.04


def qc(page, y0, y1, w=150, x0=0.06, x1=0.94, name=None):
    """page（1始まり）の y0〜y1（ページの高さに対する割合）を切り出す"""
    nm = name or 'r24_%d_%d_%d_%d_%d' % (page, y0 * 1000, y1 * 1000, x0 * 100, x1 * 100)
    return img(crop(PDF, page, (505.08 * x0, H * y0, 505.08 * x1, H * y1), nm, dpi=200), w)
