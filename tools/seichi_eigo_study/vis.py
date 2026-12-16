# -*- coding: utf-8 -*-
"""文法問題の「目で見てわかる図解」（さらにくわしい解説の上に出す）。データは vis_data.py"""
try:
    from vis_data import V
except ImportError:
    V = {}


def get(book, X, n):
    return V.get((book, X, n))
