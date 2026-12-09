# -*- coding: utf-8 -*-
YEAR, KAI = 2026, "第1回（単願）"
from y2026_1a import A, B, C, D
try:
    from y2026_1b import E, F, G
    DAI = [A, B, C, D, E, F, G]
except ImportError:
    DAI = [A, B, C, D]
