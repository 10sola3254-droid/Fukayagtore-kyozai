# -*- coding: utf-8 -*-
"""2022 学校選択 大問4 の類題（本番の大問4は学力検査の大問4と同じ問題 → 類題も同じものを使う）"""
import r22g4 as G
from common import page

T = '2022 数学（学校選択）類題プリント　大問4'


def blocks():
    return page(T, '本番 大問4（学力検査の大問4と共通：円と接線の証明・共通接線）と同じ型', G.A, G.a_answers(), G.B, G.b_answers(), '大問4 全2問（11点）。時間のめやす 10分')
