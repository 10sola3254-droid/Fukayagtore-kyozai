# -*- coding: utf-8 -*-
"""2022〜2025 の問題文・図を、くわしい解説 v3 の原稿（tokyoseitoku_sugaku2026_v5/v3_yYYYY.py）から読む"""
import sys
import importlib
import tl  # noqa: F401  （パスを通す）
import compat
sys.modules['engine'] = compat


def load(year):
    V = importlib.import_module('v3_y%d' % year)
    return {no: pr for no, d, pr in compat.groups(V.G)}, V


def Q(QS, no):
    """(問題文, 図)"""
    pr = QS[no]
    return compat.M(pr.q), pr.fig
