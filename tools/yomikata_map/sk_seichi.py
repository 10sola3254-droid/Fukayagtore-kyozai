# -*- coding: utf-8 -*-
"""正智深谷高校 国語（大問一〜三）の読み方マップ。 python3 shk.py seichi 2026-1 out.pdf
根拠・傍線・解き方は、くわしい解説 r5 のデータ（tools/seichi_kokugo2026_r5/s年_回.py）をそのまま使う。大問四（国語の知識）は本文がないので作らない。"""
import os
import sk_common as C

HERE = os.path.dirname(os.path.abspath(__file__))
M = os.path.join(HERE, "..", "..", "public", "materials")
KEYS = ["2026-1", "2026-2", "2025-1", "2025-2", "2024-1", "2024-2", "2023-1", "2023-2"]
NAME = "正智深谷"
QRE = r"[問間][一1]"
QWORD = r"記号で答え|答えなさい|書きなさい|抜き出し|選びなさい|解答番号|マークしなさい"
KIND = C.kinds("15分", "15分", "10分")


def src(key):
    return os.path.join(M, "seichi-%s-kokugo-mondai.pdf" % key)


def label(key):
    y, k = key.split("-")
    return "%s年度 第%s回" % (y, k)


def load(key):
    d = os.path.join(HERE, "..", "seichi_kokugo2026_r5")
    k = key.replace("-", "_")
    out = C.load_api(d, "s" + k, src(key), apidir=d, mock=("kobun", "r4load", "kobun_data", "kd" + k))
    return [x for x in out if x["n"] <= 3]


def cover(key, dais):
    mins = {"古文": 10, "漢文": 10}
    times = [("大問%d %s" % (d["n"], d["kind"]), mins.get(d["kind"], 15), C.KCOL.get(d["kind"], "2E7D32"), 1) for d in dais]
    used = sum(t[1] for t in times)
    times += [("大問4 国語の知識", 5, "607D8B", 1), ("見直し", 50 - used - 5, "CFD8DC", 0)]
    return C.cover(NAME, label(key), 50, times, "・".join("大問%d %s" % (d["n"], d["kind"]) for d in dais))
