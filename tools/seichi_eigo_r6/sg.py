# -*- coding: utf-8 -*-
"""正智深谷 英語 r6 用の短い部品（core.py の部品を組み合わせる）"""
from core import *

def CH(*opts):
    """選択肢を1行に"""
    return "<br>" + "".join(f"<span class='ch'>{o}</span>" for o in opts)

def Dai(n, title, head, qs, pt=""):
    return dict(n=n, title=title, head=head, qs=qs, pt=pt)

def card(n, ttl, body, no=None, pt=""):
    return qcard(n, no or f"({n})", pt, ttl, body)

def G(n, ttl, problem, ask, how, a, rows, miss_=None, bub_=None, head=("", "入れたときの意味", "", "理由")):
    """文法・語い問題のカード：問題 → 聞かれていること → 見つけ方 → 答え → 選択肢の○× → まちがえやすい"""
    rows = [(r[0], r[1], r[2], ("合う" if r[3] == "○" else r[3]), r[4]) for r in rows]
    b = prob(problem) + askline(ask) + how + (bub(bub_) if bub_ else "") + ans(a) + ox(rows, head=head)
    if miss_:
        b += miss(miss_)
    return card(n, ttl, b)

def R(n, ttl, problem, ask, how, a, rows=None, miss_=None, bub_=None, extra="", pick=None):
    """読解問題のカード：問題 → 聞かれていること → つなぐ → 💬 → 答え → 選択肢の○× → まちがえやすい"""
    b = prob(problem) + askline(ask) + how + (bub(bub_) if bub_ else "") + extra + ans(a)
    if rows:
        if pick:
            rows = [tuple(r[:5]) + (r[0] == pick,) for r in rows]
            b += ox(rows, head=("", "選択肢の意味", "本文", "本文のどこ"))
        else:
            b += ox(rows)
    if miss_:
        b += miss(miss_)
    return card(n, ttl, b)

def order_fig(cells):
    """並べかえ：[(番号つきの語, 役わり, 色)] を番号つきで並べ、下に 1 2 3 … の順番"""
    o = '<div class="chunks">'
    for i, (e, j, c) in enumerate(cells, 1):
        o += f'<span class="chunk k{c}"><span class="no">{i}番目</span><span class="e">{mk(e)}</span>' + (f'<small>{mk(j)}</small>' if j else "") + '</span>'
    return o + "</div>"

def tbl(head, rows, widths=None):
    """シンプルな表（core の ox 表の見た目）"""
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{mk(str(c))}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="ox" style="margin:0.6mm 0 1.2mm">{"<tr>" + h + "</tr>"}{b}</table>'

def flow(*items):
    """場面の流れ：箱 → 箱 → 箱"""
    o = '<div class="flow">'
    for i, t in enumerate(items):
        if i:
            o += '<span class="ar">→</span>'
        o += f'<span class="bx">{mk(t)}</span>'
    return o + "</div>"

def note(t):
    return f'<div class="note2">{mk(t)}</div>'
