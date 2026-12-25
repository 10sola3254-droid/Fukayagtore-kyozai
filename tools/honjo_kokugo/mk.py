# -*- coding: utf-8 -*-
"""本庄東 国語 くわしい解説を作る（農大三の国語ツール tools/nousan_kokugo の組み立てをそのまま使う）。
  python3 mk.py h2026_1 out/h2026_1.pdf
中身は h年_回.py（Dai / Q / B / E）。問題文 prob・選択肢 choices・正解 ans も中身のファイルに書く
（農大三は文字起こしから自動だが、本庄東は文字起こしがないため）。PAGENO＝スキャンのページ → 冊子のページ番号。"""
import sys, os, importlib
import hk
from hk import HERE, shots
import build as nb
import api

_Q = api.Q
def Q(dai, no, ask, m=(), **kw):
    kw.setdefault('syms', 'アイウエオ')
    return _Q(dai, no, ask, m, **kw)
api.Q = Q

name, out = sys.argv[1], sys.argv[2]
spec = importlib.import_module(name)

class _Src:
    @staticmethod
    def questions(y, k): return {}
    @staticmethod
    def answers(y, k): return {}
    @staticmethod
    def pageno(y, k): return {p: str(n) for p, n in spec.PAGENO.items()}
nb.src = _Src
nb.tiers = hk._tiers
nb.IMG = os.path.join(HERE, 'img'); os.makedirs(nb.IMG, exist_ok=True)
nb.CSS += '\ntable.ans3 td.a { width: auto; white-space: nowrap; padding-right: 3mm; text-align: left; }\ntable.ans3 td.s { width: auto; white-space: nowrap; padding-right: 3mm; }\n'
nb.main(name, out)
if os.environ.get('HK_DEBUG'):
    for q in api.QS:
        print(q['dai'], q['no'], [(m.get('tag'), m.get('p'), m.get('err')) for m in q.get('marks', [])])
