# -*- coding: utf-8 -*-
"""2024 学校選択 大問3（学力検査 大問3 と同じ問題）→ 学力検査の類題プリントと同じ中身"""
import r24g3 as G
T = '2024 数学（学校選択）類題プリント　大問3'


def blocks():
    return [b.replace(G.T, T) for b in G.blocks()]
