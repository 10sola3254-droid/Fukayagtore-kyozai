# -*- coding: utf-8 -*-
"""使う型・最初の一手の上書き用：K(型1,型2,型3, 一手=..., わけ=..., ask=...)"""
def K(a, b, c, first, why):
    return dict(kt=[a, b, c], _first=first, _why=why)
