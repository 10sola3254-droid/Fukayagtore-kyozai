# -*- coding: utf-8 -*-
"""文法の「目で見てわかる図解」の部品（HTML。見た目は public/study/study.css の .z-*）
1つの図解 = コマ（koma）をいくつか並べたもの。文字だけの説明にしないで、色・箱・矢印・時間の線・絵文字で見せる。"""
import re, html as _h

esc = _h.escape


def mk(s):
    """{{赤}} [[黄色]] ##太字## <<青>>"""
    s = re.sub(r"\{\{(.+?)\}\}", r'<b class="z-r">\1</b>', s)
    s = re.sub(r"\[\[(.+?)\]\]", r'<span class="z-hl">\1</span>', s)
    s = re.sub(r"<<(.+?)>>", r'<b class="z-b">\1</b>', s)
    s = re.sub(r"##(.+?)##", r"<b>\1</b>", s)
    return s


def zukai(*komas, title="目で見る図解"):
    return f'<div class="z-zukai"><div class="z-title">🔍 {title}</div>' + "".join(
        f'<div class="z-koma"><span class="z-n">{i}</span><div class="z-kb">{k}</div></div>' for i, k in enumerate(komas, 1)) + "</div>"


def cap(t):
    return f'<div class="z-cap">{mk(t)}</div>'


def say(t, icon="💡"):
    """これだけ覚える（大きな1行）"""
    return f'<div class="z-say"><span>{icon}</span><div>{mk(t)}</div></div>'


def strip(items, arrows=True):
    """横にならぶ箱。items: [(上の字, 下の字, 色)] 色: r 赤（答え）／ b 青（手がかり）／ g 灰／ y 黄／ o 緑"""
    o = '<div class="z-strip">'
    for i, it in enumerate(items):
        e, j, c = (list(it) + ["", ""])[:3]
        if i and arrows:
            o += '<span class="z-ar">→</span>'
        o += f'<span class="z-box z-{c or "w"}"><b>{mk(e)}</b><small>{mk(j)}</small></span>'
    return o + "</div>"


def blocks(parts, mark=""):
    """文を色の箱で。parts: [(英語, 役わり, 色)]  mark: 行の左に ○ / ×"""
    m = f'<span class="z-mark z-{"ok" if mark == "○" else "ng"}">{mark}</span>' if mark else ""
    o = f'<div class="z-blocks">{m}'
    for e, role, c in parts:
        if e == "+":
            o += '<span class="z-plus">＋</span>'
            continue
        o += f'<span class="z-blk z-{c or "w"}"><small>{mk(role)}</small><b>{mk(e)}</b></span>'
    return o + "</div>"


def vs(*cards):
    """くらべるカード。cards: (絵文字, 見出し, 中身, ○/×/'')"""
    o = '<div class="z-vs">'
    for em, h, b, m in cards:
        cls = {"○": " z-okc", "×": " z-ngc"}.get(m, "")
        mm = f'<span class="z-cm">{m}</span>' if m else ""
        o += f'<div class="z-card{cls}">{mm}<div class="z-em">{em}</div><div class="z-ch">{mk(h)}</div><div class="z-cb">{mk(b)}</div></div>'
    return o + "</div>"


def timeline(marks=(), spans=(), left="前", right="今", h=92):
    """時間の線（SVG）。x は 0〜100。marks: [(x, 字, 色)] spans: [(x1, x2, 字, 色)]"""
    col = {"r": "#D32F2F", "b": "#1E6FD9", "g": "#2E9E3E", "o": "#E07B00", "k": "#555"}
    W = 340
    X = lambda x: 20 + x * 3.0
    s = f'<svg class="z-tl" viewBox="0 0 {W} {h}" role="img"><defs><marker id="za" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#555"/></marker></defs>'
    y = h - 30
    s += f'<line x1="10" y1="{y}" x2="{W - 10}" y2="{y}" stroke="#555" stroke-width="2.5" marker-end="url(#za)"/>'
    s += f'<text x="12" y="{y + 22}" font-size="12" fill="#555">{esc(left)}</text><text x="{W - 12}" y="{y + 22}" font-size="12" fill="#555" text-anchor="end">{esc(right)}</text>'
    for x1, x2, t, c in spans:
        c = col.get(c, c)
        s += (f'<rect x="{X(x1)}" y="{y - 9}" width="{X(x2) - X(x1)}" height="18" rx="5" fill="{c}" opacity=".25"/>'
              f'<line x1="{X(x1)}" y1="{y - 16}" x2="{X(x2)}" y2="{y - 16}" stroke="{c}" stroke-width="2"/>'
              f'<line x1="{X(x1)}" y1="{y - 21}" x2="{X(x1)}" y2="{y - 11}" stroke="{c}" stroke-width="2"/>'
              f'<line x1="{X(x2)}" y1="{y - 21}" x2="{X(x2)}" y2="{y - 11}" stroke="{c}" stroke-width="2"/>'
              f'<text x="{min(max((X(x1) + X(x2)) / 2, 90), W - 90)}" y="{y - 24}" font-size="13" font-weight="bold" fill="{c}" text-anchor="middle">{esc(t)}</text>')
    for x, t, c in marks:
        c = col.get(c, c)
        an = "end" if x >= 75 else "start" if x <= 20 else "middle"
        tx = X(x) + (8 if an == "end" else -8 if an == "start" else 0)
        s += (f'<circle cx="{X(x)}" cy="{y}" r="7" fill="{c}"/>'
              f'<text x="{tx}" y="{y - 14}" font-size="13" font-weight="bold" fill="{c}" text-anchor="{an}">{esc(t)}</text>')
    return s + "</svg>"


def slots(words, picks=(3, 5), cap_="並べたら、左から番号を数える"):
    """並べかえ：完成した順に箱をならべ、picks の番目を赤で囲む。words: [(語, 語群の番号, 意味)]"""
    o = f'<div class="z-slots">'
    for i, (w, num, j) in enumerate(words, 1):
        c = " z-pick" if i in picks else ""
        nn = f'<span class="z-gn">{num}</span>' if num else ""
        o += f'<span class="z-slot{c}"><span class="z-pos">{i}番目</span><b>{mk(w)}</b>{nn}<small>{mk(j)}</small></span>'
    return o + f'</div><div class="z-cap">{mk(cap_)}</div>'


def table(head, rows):
    h = "".join(f"<th>{mk(x)}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{mk(c)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="z-tbl"><tr>{h}</tr>{b}</table>'


def arrow(a, b, lab=""):
    """「A ──lab──▶ B」"""
    return f'<div class="z-arrow"><span class="z-box z-b"><b>{mk(a)}</b></span><span class="z-al"><small>{mk(lab)}</small><i></i></span><span class="z-box z-r"><b>{mk(b)}</b></span></div>'


def sent(en, ja=""):
    """例文（英語を大きく・下に意味）"""
    return f'<div class="z-sent"><div class="z-se">{mk(en)}</div>' + (f'<div class="z-sj">{mk(ja)}</div>' if ja else "") + "</div>"
