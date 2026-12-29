# -*- coding: utf-8 -*-
"""本庄東高校 国語（大問一・二）の読み方マップ。 python3 shk.py honjo 2026-1 out.pdf
根拠・傍線・題・解き方は、くわしい解説のデータ（tools/honjo_kokugo/h年_回.py）をそのまま使う。大問三（漢字・語句・文法）は本文がないので作らない。"""
import os
import sk_common as C
import sh_honjo as E

HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = E.KEYS
NAME = "本庄東"
QRE = r"[問間][一1]"
QWORD = r"記号で答え|答えなさい|書きなさい|抜き出し"
KIND = C.kinds("18分", "18分", "10分")


def src(key):
    return os.path.join(E.M, "honjo-%s-kokugo-mondai.pdf" % key)


def load(key):
    return C.load_api(os.path.join(HERE, "..", "honjo_kokugo"), "h" + key.replace("-", "_"), src(key))


def cover(key, dais):
    col = {"論説文": "2E7D32", "随筆": "2E7D32", "説明文": "2E7D32", "小説": "1565C0"}
    times = [("大問%d %s" % (d["n"], d["kind"]), 18, col.get(d["kind"], "2E7D32"), 1) for d in dais] + [("大問3 漢字・語句・文法", 10, "607D8B", 1), ("見直し", 4, "CFD8DC", 0)]
    return C.cover(NAME, E.label(key), 50, times, "・".join("大問%d %s" % (d["n"], d["kind"]) for d in dais), kobun=False)
