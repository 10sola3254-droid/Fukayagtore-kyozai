# -*- coding: utf-8 -*-
"""英語の類題プリント（形C）を書くための部品。データは e年_回_NN.py。
ページの部品は数学と同じ（kaisetsu5）。見出しの「中3 数学」は「英語」に置きかえる。"""
import re
from rcommon import *
import ruidai

_orig_page = ruidai.page_html
def _page_e(q, pre="", first=False):
    return _orig_page(q, pre, first).replace('<span class="tag">中3 数学</span>', '<span class="tag">英語</span>')
ruidai.page_html = _page_e

ruidai.C_CSS += """
.psg { border:1.4px solid #7A8699; border-radius:4px; padding:2.5mm 4mm; margin:1mm 0 2mm; font-size:11.5pt; line-height:1.62; }
.psg .pt0 { font-weight:bold; color:#1F3F73; margin-bottom:1mm; font-size:11pt; }
.psg p { margin:0 0 1.4mm; text-indent:1.2em; }
.psg p.sp { text-indent:0; padding-left:5.5em; text-indent:-5.5em; margin:0 0 0.8mm; }
.psg .nt { font-size:9.5pt; color:#444; margin-top:1.5mm; }
.ch { display:grid; grid-template-columns: 1fr 1fr; gap:0.4mm 6mm; margin:0.8mm 0 0 1em; font-size:12pt; }
.ch.one { grid-template-columns: 1fr; }
.ch.four { grid-template-columns: 1fr 1fr 1fr 1fr; }
.rqq .ch { font-size:12pt; }
.jt { font-size:11pt; line-height:1.7; }
.jt p { margin:0 0 1.6mm; }
.ox .o { color:#CC0000; font-weight:bold; } .ox .x { color:#777; }
table.tb.ox td { text-align:left; } table.tb.ox td:first-child, table.tb.ox td:nth-child(3) { text-align:center; }
table.tb { font-size: 11pt; }
"""

TOP_E = ("A で型（解き方）を確認してから、B で本番と同じ形の問題を解く。答えと解説は、それぞれの問題の次のページ。"
         "本番の問題の解説は「くわしい解説」を見る。")

NUM = "①②③④⑤⑥⑦⑧⑨⑩"

def EMETA(year, kai, letter, title):
    m = META(year, kai, "英語", f"大問{letter}", title)
    m["top"] = TOP_E
    return m

def CH(*opts, cols=2):
    cls = {1: " one", 2: "", 4: " four"}[cols]
    return f'<div class="ch{cls}">' + "".join(f"<span>{NUM[i]} {o}</span>" for i, o in enumerate(opts)) + "</div>"

def PSG(title, paras, note="", talk=False):
    """paras は段落の文字列のリスト。talk=True なら ("話す人", "せりふ") のリスト"""
    if talk:
        body = "".join(f'<p class="sp"><b>{a}：</b>{b}</p>' for a, b in paras)
    else:
        body = "".join(f"<p>{p}</p>" for p in paras)
    nt = f'<div class="nt">{note}</div>' if note else ""
    t = f'<div class="pt0">{title}</div>' if title else ""
    return f'<div class="psg">{t}{body}{nt}</div>'

def JT(paras):
    """段落ごとの日本語訳"""
    return '<div class="jt">' + "".join(f"<p>{tx(p)}</p>" for p in paras) + "</div>"

def OX(rows, head=("", "選択肢の意味", "", "理由")):
    """rows = [("①", "意味", True/False, "理由"), ...]"""
    h = "".join(f"<th>{x}</th>" for x in head)
    b = ""
    for n, m, ok, r in rows:
        mk = '<span class="o">○</span>' if ok else '<span class="x">×</span>'
        b += f'<tr{" class=hr" if ok else ""}><td>{n}</td><td>{tx(m)}</td><td>{mk}</td><td>{tx(r)}</td></tr>'
    return f'<table class="tb ox"><tr>{h}</tr>{b}</table>'

def AP(unit, no, title, prob, ans, steps, rows=None, miss=None, cont=False, note=""):
    """答えと解説の1問分。steps = [("見出し", "本文"), ...]（本文は文字列か文字列のリスト）"""
    bl = []
    for t, body in steps:
        if isinstance(body, str):
            body = [body]
        bl.append(ST(t, *[b if b.lstrip().startswith("<") else P(b) for b in body]))
    if rows:
        bl.append(ST("選択肢を1つずつ確かめる", OX(rows)))
    if miss:
        bl.append(MISS(*miss))
    return PG(unit, no, title, prob, ans, blocks=bl, ans_note=note, cont=cont)

def order(words):
    """並べかえの答えの並び：words = [("② too", False), ("③ me", True)...] → 4番目に赤"""
    cells = "".join(
        f'<td style="border:1px solid #7A8699;padding:1.2mm 2.5mm;{"background:#FFF0F0;color:#CC0000;font-weight:bold;" if i == 3 else ""}">'
        f'<div style="font-size:8.5pt;color:#888">{i + 1}番目</div>{w}</td>' for i, w in enumerate(words))
    return f'<table style="border-collapse:collapse;font-size:12pt;text-align:center;margin:1mm 0"><tr>{cells}</tr></table>'

def MC(unit, no, title, stem, opts, a, why, reasons, miss=None, cont=False, cols=4, steps=None, pos=None):
    """4択の1問：問題ページ用の (no, 問題文) と、答えページ PG を返す。
    a は正解の番号（1〜）、reasons = [(意味, 理由), ...]（選択肢の順）"""
    if pos:  # 正解を pos 番目に移す（ほかの選択肢の順はそのまま）
        i = a - 1
        o = [x for k, x in enumerate(opts) if k != i]; r = [x for k, x in enumerate(reasons) if k != i]
        o.insert(pos - 1, opts[i]); r.insert(pos - 1, reasons[i]); opts, reasons, a = o, r, pos
    q = (no, stem + CH(*opts, cols=cols))
    prob = stem + "　" + "　".join(f"{NUM[i]} {o}" for i, o in enumerate(opts))
    rows = [(NUM[i], f"{opts[i]}　{m}" if m else opts[i], i + 1 == a, r) for i, (m, r) in enumerate(reasons)]
    st = steps or [("どこを見て決めるか", why)]
    return q, AP(unit, f"B 類題{no}", title, prob, f"{NUM[a - 1]}　{opts[a - 1]}", st, rows=rows, miss=miss, cont=cont)

def READ(unit, meta_title, lead_html, items, jp, answers, kind="本番と同じ形"):
    """長文の B 類題：items = [MC(...), ...]（MC の no は "(1)" など）、jp = 段落ごとの訳、answers = 答えの一覧の文字列"""
    qb = QB(meta_title, lead_html, [q for q, _ in items], space=4, kind=kind)
    auto = "　".join(f"{q[0]} {b['ans'].split('　')[0]}" for q, b in items)
    if answers and answers != auto:
        raise SystemExit(f"答えの一覧がちがう: {answers} / {auto}")
    answers = auto
    first = PG(unit, "B 類題", "本文の訳", "本文を段落ごとに日本語にしたもの。わからなかった文を確かめてから、1問ずつの解説へ。", answers,
               blocks=[ST("本文の訳（段落ごと）", JT(jp))])
    pages = [first] + [b for _, b in items]
    pages[1]["cont"] = False
    return [("q", qb)] + [("a", p) for p in pages]

def RQ(unit, no, title, stem, opts, a, where, reasons, miss=None, cols=1, cont=True, pos=None):
    """長文の設問1つ。where＝本文のどこを見るか（根拠）"""
    return MC(unit, no, title, stem, opts, a, None, reasons, miss=miss, cont=cont, cols=cols, pos=pos,
              steps=[("本文のどこを見るか", where)])
