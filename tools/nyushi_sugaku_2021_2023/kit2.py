# -*- coding: utf-8 -*-
"""2021〜2023 公立入試 数学くわしい解説：2024・2025 の kit（＝2026 r4 の lib）をそのまま使う"""
import os, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'nyushi_sugaku_2024_2025')
sys.path.insert(0, os.path.abspath(D))
from kit import *  # noqa
from y25k import pairs_table  # noqa
