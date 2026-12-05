# -*- coding: utf-8 -*-
"""東京成徳大深谷 2026年度 英語 くわしい解説（再設計版）の部品。WeasyPrint で A4 PDF にする。"""

import os
YEAR = os.environ.get("GT_YEAR", "2026")
MAIN = "#1F4E79"   # メインカラー（濃い青）
ACC = "#C00000"    # 強調カラー（赤）

CSS = f"""
@page {{
  size: A4; margin: 13mm 15mm 14mm 15mm;
  @top-left {{ content: "東京成徳大深谷 {YEAR}年度 英語　くわしい解説"; font-family: "BIZ UDPGothic"; font-size: 9pt; color: #666; }}
  @top-right {{ content: string(dai); font-family: "BIZ UDPGothic"; font-size: 9pt; color: #666; }}
  @bottom-center {{ content: counter(page); font-family: "BIZ UDPGothic"; font-size: 10.5pt; color: #333; }}
  @bottom-right {{ content: "© 2026 学習空間 深谷上柴教室"; font-family: "BIZ UDPGothic"; font-size: 7.5pt; color: #888; }}
}}
@page :first {{ @top-left {{ content: none; }} @top-right {{ content: none; }} }}
* {{ box-sizing: border-box; }}
body {{ font-family: "BIZ UDPGothic"; font-size: 12.5pt; line-height: 1.5; color: #222; margin: 0; }}
p {{ margin: 0 0 1.5mm; }}
b, strong {{ font-weight: bold; }}
.en {{ font-size: 14.5pt; }}
.small {{ font-size: 10.5pt; color: #444; }}
.acc {{ color: {ACC}; font-weight: bold; }}
.u {{ text-decoration: underline; text-decoration-thickness: 1.2pt; text-underline-offset: 2pt; }}
.pb {{ break-before: page; }}

/* 表紙 */
.cover h1 {{ font-size: 24pt; color: {MAIN}; margin: 8mm 0 2mm; line-height: 1.35; }}
.cover .sub {{ font-size: 14pt; margin-bottom: 8mm; }}
.cover h3 {{ font-size: 15pt; color: {MAIN}; margin: 7mm 0 2mm; border-bottom: 1.5pt solid {MAIN}; padding-bottom: 1mm; }}
.cover ol {{ margin: 0; padding-left: 7mm; }}
.cover li {{ margin-bottom: 2mm; }}
table.toc {{ border-collapse: collapse; width: 100%; font-size: 12pt; }}
table.toc td {{ border-bottom: 0.6pt solid #bbb; padding: 1.6mm 2mm; }}
table.toc td.pg {{ text-align: right; width: 22mm; }}
table.toc a {{ color: #222; text-decoration: none; }}
table.toc a::after {{ content: "p. " target-counter(attr(href), page); }}

/* 大問 */
h1.dai {{ string-set: dai content(text); font-size: 20pt; color: {MAIN}; border-bottom: 2pt solid {MAIN};
  margin: 0 0 2.5mm; padding-bottom: 1mm; break-after: avoid; }}
.how {{ border-left: 4pt solid {MAIN}; padding: 0.5mm 0 0.5mm 4mm; margin: 0 0 4mm; }}
.how .t {{ font-weight: bold; color: {MAIN}; font-size: 14pt; }}
.how ol {{ margin: 0.5mm 0 0; padding-left: 6mm; font-size: 12pt; line-height: 1.45; }}

/* 本文 */
.psg-h {{ font-size: 14pt; font-weight: bold; color: {MAIN}; margin: 2mm 0 2mm; break-after: avoid; }}
.para {{ font-size: 10.5pt; font-weight: bold; color: #555; margin: 3mm 0 1mm; break-after: avoid; }}
.ln {{ display: table; width: 100%; margin-bottom: 1.6mm; break-inside: avoid; }}
.ln .no {{ display: table-cell; width: 12.5mm; font-size: 10pt; color: #666; vertical-align: top; padding-top: 1mm; }}
.ln .tx {{ display: table-cell; }}
.ln .e {{ font-size: 13pt; line-height: 1.45; }}
.ln .j {{ font-size: 10.5pt; color: #444; line-height: 1.4; }}
.ln .tag {{ font-size: 9.5pt; font-weight: bold; border: 1pt solid #333; border-radius: 1.5pt; padding: 0 1mm; margin-left: 1mm; white-space: nowrap; }}
.notice {{ border: 1pt solid #777; padding: 2mm 3mm 1mm; margin: 2mm 0 2mm 10mm; }}
.notice .ln .no {{ width: 11mm; }}
table.voc {{ border-collapse: collapse; width: 100%; font-size: 11.5pt; margin: 1mm 0 4mm; }}
table.voc th {{ font-size: 10.5pt; text-align: left; color: #555; border-bottom: 1pt solid #555; padding: 0.8mm 2mm; }}
table.voc td {{ border-bottom: 0.5pt solid #ccc; padding: 0.8mm 2mm; }}
table.voc td.e {{ font-size: 13pt; }}

/* 小問 */
.q {{ break-inside: avoid; margin: 0 0 7mm; }}
.q.newpage {{ break-before: page; }}
.q h2 {{ font-size: 16pt; margin: 0 0 2.5mm; color: {MAIN}; break-after: avoid; }}
.q h2 .theme {{ font-size: 12.5pt; color: #333; font-weight: bold; margin-left: 3mm; }}
.lab {{ font-weight: bold; color: {MAIN}; font-size: 13.5pt; margin: 2.5mm 0 1mm; }}
.prob {{ border: 1pt solid #888; border-radius: 2pt; padding: 2.5mm 4mm; }}
.prob .ins {{ font-size: 12.5pt; margin-bottom: 1mm; }}
.prob .en {{ font-size: 15pt; line-height: 1.55; }}
.prob .ch {{ font-size: 13.5pt; margin-top: 1mm; }}
.prob .chj {{ font-size: 12.5pt; margin-top: 1mm; line-height: 1.6; }}
.prob .src {{ font-size: 10.5pt; color: #555; margin-top: 1.5mm; }}
.st {{ display: table; width: 100%; margin: 0 0 1.8mm; }}
.st .n {{ display: table-cell; width: 9mm; vertical-align: top; }}
.st .n span {{ display: inline-block; width: 6.5mm; height: 6.5mm; border-radius: 50%; background: {MAIN}; color: #fff;
  font-weight: bold; text-align: center; line-height: 6.5mm; font-size: 11.5pt; }}
.st .b {{ display: table-cell; }}
.st .b .h {{ font-weight: bold; }}
.ans {{ border: 2pt solid {ACC}; border-radius: 2pt; padding: 1.5mm 4mm; margin: 3mm 0 0; font-size: 13pt; }}
.ans .k {{ font-weight: bold; margin-right: 3mm; }}
.ans .v {{ color: {ACC}; font-weight: bold; font-size: 16pt; }}
.ans .why {{ font-size: 12pt; margin-top: 0.5mm; }}
.oboe {{ border-left: 4pt solid {MAIN}; padding: 0.3mm 0 0.3mm 4mm; margin: 3mm 0 0; }}
.oboe .t {{ font-weight: bold; color: {MAIN}; font-size: 13.5pt; }}
.oboe .it {{ margin: 1mm 0; }}
.oboe .it .en {{ font-weight: bold; font-size: 15.5pt; }}
.miss {{ margin: 2.5mm 0 0; }}
.miss .t {{ font-weight: bold; font-size: 13pt; }}
.kak {{ border: 1.2pt dashed #555; border-radius: 2pt; padding: 1.5mm 4mm; margin: 3.5mm 0 0; break-inside: avoid; }}
.kak .t {{ font-weight: bold; font-size: 13.5pt; }}
.kak .t .s {{ font-size: 10.5pt; font-weight: normal; color: #444; margin-left: 2mm; }}
.kak .en {{ font-size: 15pt; }}
.kak .ref {{ font-size: 10.5pt; color: #444; text-align: right; }}
.kak .ref a {{ color: #444; text-decoration: none; }}
.kak .ref a::after {{ content: "p. " target-counter(attr(href), page); }}

/* 図：意味のまとまり */
.fig {{ margin: 1.5mm 0 1.5mm; }}
.chunks {{ display: flex; flex-wrap: wrap; gap: 1.6mm 1.6mm; align-items: flex-end; }}
.c {{ border: 1pt solid #888; border-radius: 2pt; padding: 0.8mm 2.2mm 0.8mm; text-align: center; }}
.c .r {{ font-size: 10pt; font-weight: bold; color: {MAIN}; line-height: 1.3; }}
.c .e {{ font-size: 15pt; line-height: 1.35; }}
.c .j {{ font-size: 10.5pt; color: #444; line-height: 1.3; }}
.c.k {{ border: 2.2pt solid {MAIN}; }}
.c.k .e {{ font-weight: bold; }}
.c.blank .e {{ color: {ACC}; font-weight: bold; }}
.arrow {{ font-size: 13pt; font-weight: bold; color: {MAIN}; align-self: center; }}
.figcap {{ font-size: 10.5pt; color: #444; margin-top: 1mm; }}

/* 表 */
table.cmp {{ border-collapse: collapse; margin: 1.5mm 0 2mm; font-size: 12pt; }}
table.cmp th, table.cmp td {{ border: 0.8pt solid #888; padding: 1mm 2.5mm; vertical-align: middle; }}
table.cmp th {{ background: #EEF3F8; font-size: 11pt; }}
table.cmp td.m {{ text-align: center; font-weight: bold; font-size: 13pt; width: 12mm; }}
table.cmp tr.ok td {{ font-weight: bold; border: 2pt solid {MAIN}; }}
table.cmp td.en {{ font-size: 13pt; }}
table.cmp td:first-child {{ white-space: nowrap; }}

/* 年表 */
.tl {{ display: flex; align-items: stretch; margin: 2mm 0; }}
.tl .p {{ border: 1pt solid #888; border-radius: 2pt; padding: 1mm 2.5mm; text-align: center; min-width: 30mm; }}
.tl .p.k {{ border: 2.2pt solid {MAIN}; }}
.tl .p .y {{ font-size: 15pt; font-weight: bold; }}
.tl .p .d {{ font-size: 10.5pt; color: #333; line-height: 1.35; }}
.tl .ar {{ align-self: center; font-size: 15pt; color: {MAIN}; padding: 0 2mm; font-weight: bold; }}

/* 確認問題の答え */
.ka {{ margin: 0 0 4mm; break-inside: avoid; }}
.ka .h {{ font-weight: bold; }}
.ka .a {{ color: {ACC}; font-weight: bold; }}
table.key {{ border-collapse: collapse; width: 100%; font-size: 12pt; }}
table.key th, table.key td {{ border: 0.8pt solid #888; padding: 1mm 2mm; }}
table.key th {{ background: #EEF3F8; font-size: 11pt; }}
"""


def esc(s):
    return s


def chunks(items, cap=None):
    """items: (英語, 日本語, 役割, 強調?) のタプル。役割・強調は省略可。'->' は矢印。"""
    out = []
    for it in items:
        if isinstance(it, str):
            out.append(f'<div class="arrow">{it}</div>')
            continue
        e, j = it[0], it[1]
        r = it[2] if len(it) > 2 else ""
        k = it[3] if len(it) > 3 else ""
        cls = "c" + (" k" if k == "k" else "") + (" blank" if k == "b" else "")
        out.append(f'<div class="{cls}">' + (f'<div class="r">{r}</div>' if r else "")
                   + f'<div class="e">{e}</div>' + (f'<div class="j">{j}</div>' if j else "") + "</div>")
    c = f'<div class="figcap">{cap}</div>' if cap else ""
    return f'<div class="fig"><div class="chunks">{"".join(out)}</div>{c}</div>'


def table(head, rows, ok=None, mcols=()):
    h = "".join(f"<th>{x}</th>" for x in head)
    body = []
    for i, r in enumerate(rows):
        cls = ' class="ok"' if ok is not None and i == ok else ""
        tds = []
        for j, x in enumerate(r):
            c = ' class="m"' if j in mcols else ""
            tds.append(f"<td{c}>{x}</td>")
        body.append(f"<tr{cls}>{''.join(tds)}</tr>")
    return f'<table class="cmp"><tr>{h}</tr>{"".join(body)}</table>'


def timeline(points):
    out = []
    for i, (y, d, k) in enumerate(points):
        if i:
            out.append('<div class="ar">→</div>')
        out.append(f'<div class="p{" k" if k else ""}"><div class="y">{y}</div><div class="d">{d}</div></div>')
    return f'<div class="tl">{"".join(out)}</div>'


def step(n, body):
    return f'<div class="st"><div class="n"><span>{n}</span></div><div class="b">{body}</div></div>'


KAK = []   # 確認問題（答えは最後のページ）


def kakunin(q, a, why):
    n = len(KAK) + 1
    KAK.append((n, q, a, why))
    return (f'<div class="kak"><div class="t">確認問題 {n}<span class="s">入試問題ではありません。同じ知識で解けるか試そう</span></div>'
            f'<div>{q}</div><div class="ref"><a href="#ka{n}">答え → </a></div></div>')


def Q(no, theme, prob, steps, ans, why="", oboe=None, miss=None, kak="", newpage=False, qid=None):
    st = "".join(step(i + 1, s) for i, s in enumerate(steps))
    ob = ""
    if oboe:
        ob = '<div class="oboe"><div class="t">覚えること</div>' + "".join(f'<div class="it">{x}</div>' for x in oboe) + "</div>"
    ms = ""
    if miss:
        ms = '<div class="miss"><span class="t">よくある間違い　</span>' + miss + "</div>"
    w = f'<div class="why">{why}</div>' if why else ""
    idattr = f' id="{qid}"' if qid else ""
    return (f'<div class="q{" newpage" if newpage else ""}"{idattr}><h2>{no}<span class="theme">{theme}</span></h2>'
            f'<div class="prob">{prob}</div>'
            f'<div class="lab">解き方</div>{st}'
            f'<div class="ans"><span class="k">正解</span><span class="v">{ans}</span>{w}</div>'
            f'{ob}{ms}{kak}</div>')


def line(no, e, j, tag=""):
    t = f'<span class="tag">{tag}</span>' if tag else ""
    return f'<div class="ln"><div class="no">{no}</div><div class="tx"><div class="e">{e}{t}</div><div class="j">{j}</div></div></div>'


def clock(h, m, size=34):
    import math
    r = 40
    ticks = []
    for i in range(12):
        a = math.radians(i * 30)
        x1, y1 = 50 + 34 * math.sin(a), 50 - 34 * math.cos(a)
        x2, y2 = 50 + 39 * math.sin(a), 50 - 39 * math.cos(a)
        ticks.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#333" stroke-width="{2.2 if i % 3 == 0 else 1}"/>')
    nums = []
    for i, t in [(0, "12"), (3, "3"), (6, "6"), (9, "9")]:
        a = math.radians(i * 30)
        nums.append(f'<text x="{50 + 27 * math.sin(a):.1f}" y="{50 - 27 * math.cos(a) + 3.5:.1f}" font-size="10" text-anchor="middle" font-family="BIZ UDPGothic">{t}</text>')
    ha = math.radians((h % 12) * 30 + m * 0.5)
    ma = math.radians(m * 6)
    hand = (f'<line x1="50" y1="50" x2="{50 + 20 * math.sin(ha):.1f}" y2="{50 - 20 * math.cos(ha):.1f}" stroke="#222" stroke-width="4" stroke-linecap="round"/>'
            f'<line x1="50" y1="50" x2="{50 + 31 * math.sin(ma):.1f}" y2="{50 - 31 * math.cos(ma):.1f}" stroke="{MAIN}" stroke-width="2.5" stroke-linecap="round"/>')
    # 30分ぶん（半分）を薄く塗る
    arc = ""
    if m == 30:
        arc = '<path d="M50,50 L50,12 A38,38 0 0,1 50,88 Z" fill="#DCE6F0"/>'
    return (f'<svg width="{size}mm" height="{size}mm" viewBox="0 0 100 100"><circle cx="50" cy="50" r="{r}" fill="#fff" stroke="#333" stroke-width="2"/>'
            f'{arc}{"".join(ticks)}{"".join(nums)}{hand}<circle cx="50" cy="50" r="2.5" fill="#222"/></svg>')
