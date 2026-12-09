# -*- coding: utf-8 -*-
"""東京成徳大深谷 英語「とてもていねいな解説」の部品（2026-12-09 ひろの依頼）
公立入試 英語のとてもていねいな解説（../nyushi_eigo_teinei/tk.py）の部品をそのまま使い、
東京成徳用に「配点なし（学校が公表していない）」の大問の表と1問のカード card() を足す。"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "nyushi_eigo_teinei"))
from tk import *            # noqa
import tk as _tk

EXTRA = r"""
.ch { display:inline-block; margin-right:5mm; }
.mondai .en { font-size:11.5pt; }
table.ql td.star { white-space:nowrap; }
.mini { font-size:10.5pt; }
table.tb { border-collapse:collapse; width:100%; font-size:10.5pt; margin:1mm 0; }
table.tb th { background:#E8EEF5; color:#1F4E79; padding:0.5mm 2mm; border:0.8pt solid #c8d3e0; text-align:left; }
table.tb td { padding:0.5mm 2mm; border:0.8pt solid #c8d3e0; vertical-align:top; }
table.tb tr.on td { background:#FFF8E1; border:1.6pt solid #C00000; }
.vs { display:flex; flex-direction:column; gap:0.5mm; margin:1mm 0; }
body { font-size:11.5pt; line-height:1.5; }
.yaru > .b { font-size:12pt; }
.box > .b, .step > .b { padding:1mm 3mm; }
.box, .step { margin-bottom:1.5mm; }
.mondai { margin-bottom:1.8mm; padding:1.4mm 3mm; }
.qhead { margin-bottom:1.8mm; }
.wg { margin:0.6mm 0 1mm; }
.wg .c .e { font-size:13pt; }
.vs .lab { font-size:9pt; color:#fff; background:#666; padding:0 1.5mm; border-radius:0.6mm; margin-right:1.5mm; }
"""


def page(body):
    return f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><style>{_tk.CSS}{EXTRA}</style></head><body>{body}</body></html>'


def head(n, title, story, qrows, extra="", first_=False):
    """大問のはじめ（配点なし）。qrows: [(番号, やること, ★の数)]"""
    rows = "".join(f'<tr><td style="white-space:nowrap"><b>{a}</b></td><td>{mk(b)}</td><td class="star">{"★" * d}{"☆" * (3 - d)}</td></tr>' for a, b, d in qrows)
    return (f'<div class="dbar{"" if first_ else " np"}">大問{n}　{title}</div>'
            f'<div class="dmap"><div class="h">何の話？（先に日本語で知っておく）</div><div class="story">{mk(story)}</div>'
            f'<table class="ql"><tr><th>問題</th><th>やること</th><th>とりやすさ</th></tr>{rows}</table>'
            f'<div class="small" style="margin-top:0.8mm">★★★ ＝ 英語が苦手でも、このプリントのやり方で必ずとれる問題。ここから先にとろう。</div></div>' + extra)


TIGHT = {}   # {(大問, 小問): 段階} build.py が、次のページにはみ出した問題だけ小さくする


def card(d, n, title, mon, yaru_, dg, fst, sts, ans, mc=None, toan=None, note="", pre="", bun=None):
    """1問。d=大問, n=小問。dg=(道具の題, 中身) または None。fst=(やること, なぜ)。sts=[(題, 中身)]"""
    o = qhead(f"大問{d} ({n})", title, "") + mondai(mon) + yaru(yaru_) + pre
    if dg:
        o += dougu(dg[0], dg[1])
    if fst:
        o += first(fst[0], fst[1])
    for i, (t, b) in enumerate(sts, 1):
        o += step(i, t, b)
    o += kotae(ans, toan, note)
    if bun:   # 並べかえ：記号で答える問題の「できあがる文」
        o = o[:-12] + f'<div class="toan" style="border-color:#1F4E79"><div class="th" style="color:#1F4E79">できあがる文（答えは記号で書く）</div><p>{mk(bun)}</p></div></div></div>'
    if mc:
        o += machi(mc)
    z = {0: 1, 1: 0.94, 2: 0.88, 3: 0.82}[TIGHT.get((d, n), 0)]
    return f'<div class="card" style="zoom:{z}">{o}</div>' if z != 1 else o


def tb(headr, rows, on=(), only=False):
    """ふつうの表。on: 光らせる行の番号（0から）。only=True なら光らせる行だけ"""
    if only:
        rows = [r for i, r in enumerate(rows) if i in on]
        on = range(len(rows))
    h = "".join(f"<th>{x}</th>" for x in headr)
    b = "".join(f'<tr{" class=on" if i in on else ""}>' + "".join(f"<td>{mk(c)}</td>" for c in r) + "</tr>" for i, r in enumerate(rows))
    return f'<table class="tb"><tr>{h}</tr>{b}</table>'


def ch(*xs):
    """選択肢を横に並べる"""
    return "<br>" + "".join(f"<span class='ch'>{x}</span>" for x in xs)


def en(t):
    return f"<span class='en'>{t}</span>"


def two(a, b, la="上の文", lb="下の文"):
    """書きかえ：2つの文を上下に"""
    return f'<div class="vs"><div><span class="lab">{la}</span>{a}</div><div><span class="lab">{lb}</span>{b}</div></div>'


RULES = [
    ("全部読まなくていい。", "先に<b>問題</b>を読んで、本文で「さがす言葉」を決める。本文は、その言葉がある<b>1〜2文だけ</b>読めば答えが出る。"),
    ("問題の言葉と、本文の言葉は「同じ」か「言いかえ」。", "このプリントでは、問題と同じ言葉を<span style='background:#E3F2FD;color:#1E6FD9;font-weight:bold;padding:0 1mm'>青</span>、"
     "目じるしの言葉（because・so・But など）を<span class='hl'>黄色</span>、答えを<span class='r'>赤</span>にしています。"),
    ("英文は、1語ずつ下の意味を見ながら読む。", "かたまりの下に小さく意味を書いています。左から順に、意味だけつないで読めば大丈夫。"),
    ("選択肢は「消していく」。", "本文に<b>ない言葉</b>が入っている、本文と<b>逆</b>、<b>人・時</b>がちがう → ×。最後に残ったものが答え。"),
    ("大問4〜7は「形」で決まる。", "4 単語の説明は<b>条件を表</b>に、5 書きかえは<b>2つの文を上下に</b>、6 文法は<b>（　）の前後</b>、7 並べかえは<b>「だれが・どうする」から</b>。やり方は毎年同じ。"),
]

KINDS = [
    ("大問1", "長文・Eメール", "問題の言葉を本文でさがす。数字・人の名前に注意", "★★☆"),
    ("大問2", "案内・お知らせ（表）", "表の<b>行</b>をさがして、その行だけ読む", "★★★"),
    ("大問3", "会話・チャット（英語の質問）", "質問の<b>疑問詞</b>で、答える物を決める", "★★☆"),
    ("大問4", "単語の説明（定義）", "説明を<b>条件</b>に分けて表で○×", "★★★"),
    ("大問5", "書きかえ（同じ意味の文）", "2つの文を上下に並べ、変わった所を見る", "★★☆"),
    ("大問6", "文法の選択", "（　）の前後と「いつの話か」を見る", "★★★"),
    ("大問7", "並べかえ（記号で答える）", "日本文から骨組みを作り、残りを後ろへ", "★★☆"),
]


def cover(year):
    title = f"東京成徳大深谷 {year}年度 英語 とてもていねいな解説"
    rows = "".join(f'<tr><td style="white-space:nowrap"><b>{a}</b></td><td>{b}</td><td>{c}</td><td class="star">{d}</td></tr>' for a, b, c, d in KINDS)
    body = ('<div class="cover"><h1>英語が苦手な人のための とてもていねいな解説</h1>'
            f'<div class="sub">東京成徳大学深谷高校　{year}年度入試　英語　大問1〜7　／　1問ずつ、1つずつ進めます。</div></div>'
            + "".join(f'<div class="rule"><span class="n">{i}</span><div class="t"><b>{a}</b><br>{b}</div></div>' for i, (a, b) in enumerate(RULES, 1))
            + '<div class="dmap"><div class="h">7つの大問と、解き方（毎年同じ形）</div>'
            f'<table class="ql"><tr><th>大問</th><th>どんな問題</th><th>やること</th><th>とりやすさ</th></tr>{rows}</table>'
            '<p style="margin-top:1.2mm"><b>おすすめの順番：大問4 → 6 → 2 → 5 → 7 → 3 → 1</b>。短くて形で決まる問題から先にとる。'
            '<span class="small">（配点は学校が公表していないので、のせていません。）</span></p></div>')
    return title, body


def pmap(rows, on, here="ここを読む"):
    """本文の地図。on が空なら全部（大問のはじめ用）、on があればその行だけを見せる（ページを短くするため）"""
    on = {on} if isinstance(on, int) else set(on)
    if not on:
        return _tk.pmap(rows, on, here)
    o = '<div class="pmap">'
    for i in sorted(on):
        l, t = rows[i]
        o += f'<div class="pr on"><span class="pl">{l}</span><span>{mk(t)}</span><span class="here">{here}</span></div>'
    return o + "</div>"
