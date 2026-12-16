# -*- coding: utf-8 -*-
"""図解の部品（短く書くための道具）。eigo.js の sceneHTML が表示する。
役わりの色：s 主語（青）・v 動詞（赤）・o 目的語（緑）・c 補語/説明（むらさき）・m 修飾・時・場所（オレンジ）・x 答え（赤ぬり）・n ふつう・g うすい
書き方：  "テキスト:役:ラベル|テキスト:役:ラベル*"   （* は答えの所を光らせる）"""


def _items(spec):
    out = []
    for it in spec.split("|"):
        it = it.strip()
        star = it.endswith("*")
        if star:
            it = it[:-1]
        f = it.split(":")
        t = f[0].strip()
        role = f[1].strip() if len(f) > 1 else "n"
        lab = f[2].strip() if len(f) > 2 else ""
        out.append([t, role, lab, star])
    return out


def B(t, spec, cap="", arr=None, ex=None):
    """文をかたまりに分けて色をつける。arr=[(from, to, '文字')] で上に矢印"""
    d = {"k": "blocks", "t": t, "b": _items(spec), "cap": cap}
    if arr:
        d["arr"] = [list(a) for a in arr]
    if ex:
        d["ex"] = ex
    return d


def P(t, spec, cap="", ex=None):
    """形（公式）を色のついた箱でならべる"""
    d = {"k": "pat", "t": t, "p": _items(spec), "cap": cap}
    if ex:
        d["ex"] = ex
    return d


def W(t, a, b, cap="", la="", lb="", eq=""):
    """2つの文をならべ、同じ意味の所を同じ色に（書きかえ）。a/b は "テキスト:色番号(1-5,0):ラベル|…"""
    def it(spec):
        r = []
        for x in spec.split("|"):
            x = x.strip()
            star = x.endswith("*")
            if star:
                x = x[:-1]
            f = x.split(":")
            r.append([f[0].strip(), int(f[1]) if len(f) > 1 and f[1].strip() else 0, f[2].strip() if len(f) > 2 else "", star])
        return r
    d = {"k": "pair", "t": t, "a": it(a), "b": it(b), "cap": cap, "la": la, "lb": lb}
    if eq:
        d["eq"] = eq
    return d


def T(t, pts, bar=None, cap=""):
    """時の線。pts="位置(0-100):ラベル:絵文字;…"  bar="から-まで:文字" """
    ps = []
    for x in pts.split(";"):
        f = x.split(":")
        ps.append([float(f[0]), f[1], f[2] if len(f) > 2 else ""] + ([f[3]] if len(f) > 3 else []))
    d = {"k": "time", "t": t, "pts": ps, "cap": cap}
    if bar:
        a, lab = bar.split(":", 1)
        x1, x2 = a.split("-")
        d["bar"] = [float(x1), float(x2), lab]
    return d


def TB(t, head, rows, hl="", cap=""):
    """表。head="a|b"  rows="x|y;x|y"  hl="行,列;行,列"（0から）"""
    h = [x.strip() for x in head.split("|")]
    r = [[c.strip() for c in row.split("|")] for row in rows.split(";")]
    H = []
    for z in hl.split(";") if hl else []:
        a, b = z.split(",")
        H.append([int(a), int(b)])
    return {"k": "tbl", "t": t, "h": h, "r": r, "hl": H, "cap": cap}


def PI(t, items, cap=""):
    """絵文字でイメージ。items="🍞:パン|＞|🍚:ごはん"（: のないものは記号）"""
    out = []
    for x in items.split("|"):
        f = x.strip().split(":")
        out.append(f if len(f) > 1 else [f[0]])
    return {"k": "pic", "t": t, "items": out, "cap": cap}


def C(t, bars, cap=""):
    """くらべる棒。bars="ラベル:長さ:棒の中の字;…" """
    out = []
    for x in bars.split(";"):
        f = x.split(":")
        out.append([f[0], float(f[1]), f[2] if len(f) > 2 else ""])
    return {"k": "cmp", "t": t, "bars": out, "cap": cap}
