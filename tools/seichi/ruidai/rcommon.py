# -*- coding: utf-8 -*-
"""類題プリント（形C）のデータを書くための共通部品"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "r5"))
sys.path.insert(0, HERE)
from kaisetsu5 import (PG, ST, P, G, L, H, FIG, SIDE, TABLE, PAIRS, LADDER, LADDERS, FORMULA, MISS, CALC, DICE, RENRITSU, ARCS, tx)
from fig5 import fig_sanhei, fig_enshu, fig_nitohen

TOP = ("A で型を確認してから、B で本番と同じ形の問題を解く。答えと解説は、それぞれの問題の次のページ。"
       "［ア］などのマスには数字や記号が1つずつ入る。本番の問題の解説は「くわしい解説」を見る。")

def META(year, kai, subj, dai, title):
    """dai 例 "大問Ⅳ"、title 例 "放物線と直線" """
    k = f"第{kai}回"
    return dict(title=f"類題プリント {year}年度 正智深谷 {k} {subj} {dai}",
                footer=f"類題プリント {year} 正智深谷 {k} {subj} {dai}",
                unit=f"{dai}　{title}", title2=f"類題プリント {year}年度 正智深谷 {k} {subj} {dai}　{title}", top=TOP)

def QA(n, title, kind, lead, qs, fig=None, space=100):
    return dict(label=f"A 型の確認{'①②③'[n - 1]}", title=title, kind=kind, kind_a=True, lead=lead, fig=fig,
                qs=[("", q) if isinstance(q, str) else q for q in qs], space=space)

def QB(title, lead, qs, fig=None, space=40, kind="本番と同じ形"):
    return dict(label="B 類題", title=title, kind=kind, lead=lead, fig=fig, qs=qs, space=space)

def F_SANHEI():
    return FORMULA("三平方の定理",
        SIDE(P("直角三角形で、直角をはさむ2辺を $a$、$b$、いちばん長い辺（斜辺）を $c$ とすると")
             + P(r"$\large a^2+b^2=c^2$") + P("^^短い2辺をそれぞれ2乗してたすと、斜辺の2乗になる。^^"),
             FIG(fig_sanhei(w=34)), "30%"))

def F_ENSHU():
    return FORMULA("円周角の定理",
        SIDE(P("① 1つの弧に対する円周角は、どこでも**等しい**。")
             + P("② 円周角は、同じ弧に対する中心角の**半分**。^^→ 中心角 ＝ 円周角 × 2^^")
             + P("③ **直径**に対する円周角は **90°**。"),
             FIG(fig_enshu(w=40)), "34%"))

def cont(pages, nos):
    for q in pages:
        if q["no"] in nos:
            q["cont"] = True
    return pages
