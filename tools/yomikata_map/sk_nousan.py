# -*- coding: utf-8 -*-
"""東京農業大学第三高校 国語の読み方マップ。 python3 shk.py nousan 2026-1 out.pdf
根拠（E）・傍線（B）・題（theme）・解き方（how）は、くわしい解説のデータ（tools/nousan_kokugo/n年_回.py）をそのまま使う。"""
import importlib
import json
import os
import re
import sys
import types

import sk_common as C

HERE = os.path.dirname(os.path.abspath(__file__))
M = os.path.join(HERE, "..", "..", "public", "materials")
KEYS = ["2026-1", "2026-2", "2025-1", "2025-2", "2024-1", "2024-2", "2023-1"]
NAME = "東京農大三"
QRE = r"[問間][一1]"
QWORD = r"解答番号|マークしなさい|マークLなさい"      # 設問の決まり文句（本文の終わりを見つける）
KIND = C.kinds("16分", "15分", "10分")
KAN = {c: i for i, c in enumerate("一二三四五六七八九十", 1)}


def src(key):
    for suf in ("-r2", ""):
        p = os.path.join(M, "nousan-%s-kokugo-mondai%s.pdf" % (key, suf))
        if os.path.exists(p):
            return p


def label(key):
    y, k = key.split("-")
    return "%s年度 第%s回" % (y, k)


def load(key):
    return C.load_api(os.path.join(HERE, "..", "nousan_kokugo"), "n" + key.replace("-", "_"), src(key))


def cover(key, dais):
    names = "・".join("大問%d %s" % (d["n"], d["kind"]) for d in dais)
    col = {"論説文": "2E7D32", "随筆": "2E7D32", "小説": "1565C0", "古文": "E65100", "漢文": "E65100"}
    mins = [16, 15, 10]
    times = [("大問%d %s" % (d["n"], d["kind"]), mins[i], col[d["kind"]], 1) for i, d in enumerate(dais)] + [("見直し", 45 - sum(mins[:len(dais)]), "CFD8DC", 0)]
    return C.cover(NAME, label(key), 45, times, names)
