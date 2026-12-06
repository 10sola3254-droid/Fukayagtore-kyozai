# -*- coding: utf-8 -*-
"""r4 の中身（tools/seichi/r4/s年_回.py）を r5 の形（1問1ページ・途中式・間違えやすい！）で読みこむための置きかえ。
r4 の Q/ST/EQ/NOTE… を同じ名前で用意し、load("s2025_1") で r5 の PAGES（PG のリスト）を返す。
- 確認問題（CHK）は作らない（ひろさん 2026-12-06）。
- 「この問題で使う型」（focus）は入れない。
- 大問Ⅰの計算問題は、ステップを1つの「途中式」の箱にまとめる（①②…の小見出し）。
- NOTE（まちがえやすい）は、ページの最後の「間違えやすい！」にまとめる。"""
import os, sys, re, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
R4 = os.path.join(HERE, "..", "r4")
import kaisetsu5 as K5

_notes = {}

def tx(s, size=None):
    return K5.tx(s)

def P(s):
    return K5.P(s)

def EQ(rows, size=None):
    out = []
    for lhs, rhs, why in rows:
        if rhs is None:
            out.append((lhs, why))
        elif lhs:
            out.append((f"{lhs}={rhs}", why))
        else:
            out.append((f"={rhs}", why))
    return K5.L(*out)

def FIG(svg, cap=None, w=None):
    return K5.FIG(svg, cap, w)

def SIDE(left, right, rw="72mm"):
    return K5.SIDE(left, right, rw)

def NOTE(wrong, why, fix):
    k = f"@@NOTE{len(_notes)}@@"
    _notes[k] = (wrong, fix)
    return k

def TABLE(head, rows, cls="tb"):
    return K5.TABLE(head, rows)

def CHK(*a, **k):
    return None

def LADDER(n):
    return K5.LADDER(n)

def DICE(cond, rowlab="a", collab="b"):
    return K5.DICE(cond, rowlab, collab)

class _S:
    def __init__(self, title, parts):
        self.title, self.parts = title, parts

def ST(title, *parts):
    return _S(title, parts)

def Q(no, title, prob, focus, steps, ans, chk, kind="", pb=False, probfig=None):
    return dict(no=no, title=title, prob=prob, steps=steps, ans=ans, kind=kind, probfig=probfig)

CALC_KINDS = {"計算", "文字式", "式の値", "方程式"}
NUMS = "①②③④⑤⑥⑦⑧⑨"

def _strip(parts, miss):
    out = []
    for p in parts:
        for k in re.findall(r"@@NOTE\d+@@", p):
            miss.append(_notes[k]); p = p.replace(k, "")
        out.append(p)
    return out

def _ans(a):
    m = re.match(r"(.*?)　（(.*)）\s*$", a, re.S)
    return (m.group(1), f"（{m.group(2)}）") if m else (a, "")

def page(q, unit=None):
    miss = []
    calc = q["no"].startswith("Ⅰ(") and q["kind"] in CALC_KINDS
    if calc:
        parts = []
        for i, s in enumerate(q["steps"]):
            parts.append(K5.H(f"{NUMS[i]} {s.title}"))
            parts += _strip(s.parts, miss)
        blocks = [K5.CALC(*parts)]
    else:
        blocks = [K5.ST(s.title, *_strip(s.parts, miss)) for s in q["steps"]]
    if miss:
        blocks.append(K5.MISS(*miss))
    a, n = _ans(q["ans"])
    pf = q["probfig"]
    if pf and "<img" in pf:
        pf = re.sub(r'class="o" ', "", pf)
    return K5.PG(unit or q["kind"], "大問" + q["no"], q["title"], q["prob"], a, blocks, probfig=pf, ans_note=n,
                 pfw="34%")

def load(name):
    """r4 の s年_回 を読み、(META, {no: PG}, 並び順) を返す"""
    sys.modules["kaisetsu4"] = sys.modules[__name__]
    if R4 not in sys.path:
        sys.path.insert(0, R4)
    import importlib.util
    spec = importlib.util.spec_from_file_location("r4_" + name, os.path.join(R4, name + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    pages, order = {}, []
    for d in m.DAIMON:
        for q in d["qs"]:
            pages["大問" + q["no"]] = page(q)
            order.append("大問" + q["no"])
    return m, pages, order

def assemble(name, repl=None, extra_after=None, cont=None, drop=()):
    """r4 の中身を読み、repl={no: PG} で置きかえ、cont の問題は前のページにつづける。(META, PAGES) を返す"""
    m, pages, order = load(name)
    repl = repl or {}
    out = []
    for no in order:
        if no in drop:
            continue
        q = repl.get(no, pages[no])
        if cont is None:
            q["cont"] = no.startswith("大問Ⅰ(") and no != "大問Ⅰ(i)"
        else:
            q["cont"] = no in cont
        out.append(q)
        for e in (extra_after or {}).get(no, []):
            out.append(e)
    y, k = name[1:].split("_")
    META = dict(title=f"{y}年度 正智深谷高校 第{k}回（単願） 数学 くわしい解説", footer=f"{y} 正智深谷 第{k}回 数学 くわしい解説")
    return META, out
