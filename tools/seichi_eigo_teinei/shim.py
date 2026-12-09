# -*- coding: utf-8 -*-
"""r6 の中身（r6data/y年_回a/b.py）を「部品のデータ」として読むための sg の身代わり。
r6 の部品（sl・link・ox …）は HTML を作らず、番号つきの印 \x02N\x03 を返して REG[N] に (種類, 引数) をためる。
conv.py が、その部品を「とてもていねいな解説」の形に組みかえて表示する。"""
import re

REG = []


def _r(kind, *a, **k):
    REG.append((kind, a, k))
    return f"\x02{len(REG) - 1}\x03"


MARK = re.compile(r"\x02(\d+)\x03")


def pieces(s):
    """文字列を [(種類, 引数, キーワード) または ('raw', 文字列)] に分ける（いちばん外側だけ）"""
    out, pos = [], 0
    for m in MARK.finditer(s or ""):
        if m.start() > pos:
            out.append(("raw", (s[pos:m.start()],), {}))
        out.append(REG[int(m.group(1))])
        pos = m.end()
    if pos < len(s or ""):
        out.append(("raw", (s[pos:],), {}))
    return out


def get(i):
    return REG[i]


# ---- r6 core / sg の名前 ----
def mk(s):
    return s


def mkt(s, label="問"):
    return s


def CH(*opts):
    return _r("CH", *opts)


def chip(n, text=None):
    return text or f"({n})"


for _k in ["sl", "para", "asklist", "words", "passage", "ph", "link", "bub", "ans", "ox", "miss", "chunks", "steps", "kata",
           "touan", "gen", "pic", "pre", "lis", "hint", "prob", "askline", "grp", "tbl", "flow", "note", "order_fig"]:
    globals()[_k] = (lambda kk: (lambda *a, **k: _r(kk, *a, **k)))(_k)


def card(n, ttl, body, no=None, pt=""):
    return _r("card", n, ttl, body, no=no, pt=pt)


def qcard(n, no, pt, ttl, body, color=None):
    return _r("card", n, ttl, body, no=no, pt=pt)


def Dai(n, title, head, qs, pt=""):
    return dict(n=n, title=title, head=head, qs=qs, pt=pt)


def daihead(n, title, pt, first=False):
    return ""


def G(n, ttl, problem, ask, how, a, rows, miss_=None, bub_=None, head=("", "入れたときの意味", "", "理由")):
    rows = [(r[0], r[1], r[2], ("合う" if r[3] == "○" else r[3]), r[4]) for r in rows]
    b = prob(problem) + askline(ask) + how + (bub(bub_) if bub_ else "") + ans(a) + ox(rows, head=head)
    if miss_:
        b += miss(miss_)
    return _r("card", n, ttl, b, no=None, pt="", ck="G")


def R(n, ttl, problem, ask, how, a, rows=None, miss_=None, bub_=None, extra="", pick=None):
    b = prob(problem) + askline(ask) + how + (bub(bub_) if bub_ else "") + extra + ans(a)
    if rows:
        if pick:
            rows = [tuple(r[:5]) + (r[0] == pick,) for r in rows]
        b += ox(rows, head=("", "選択肢の意味", "本文", "本文のどこ"))
    if miss_:
        b += miss(miss_)
    return _r("card", n, ttl, b, no=None, pt="", ck="R")


__all__ = [k for k in list(globals()) if not k.startswith("__")]
