# -*- coding: utf-8 -*-
"""公立入試 理科「もっとやさしい解説」の部品（2026-12-20 ひろの依頼）

ねらい：くわしい解説を読んでもわからない・文字だけだと読まない生徒が、1つずつ目で見て理解できるようにする。
1 問の流れ：
  問題（原文と問題の図） → ひとことで言うと → 先生と生徒の会話（つまずく所を先に言う）
  → 覚える道具（図つき） → ステップ①②③（1ステップ＝1つの図＋2行まで） → 答え（答案の書き方）
  → ここで間違える → できたかチェック（同じ考え方の1問、答えはさかさま）
計算は「番号つき計算レシピ」：①何を求める ②使う数字 ③公式 ④数字を入れる ⑤1行に1つの計算 ⑥単位
"""
import os
import base64
import fitz

HERE = os.path.dirname(os.path.abspath(__file__))
KYOSHITSU = '学習空間　深谷上柴教室'
NAVY = '#1f4e79'
RED = '#c00000'
GRN = '#2e7d32'
ORG = '#e07b00'
BLU = '#1f6fb5'
PUR = '#6a1b9a'
GRY = '#666'
MARU = '①②③④⑤⑥⑦⑧⑨⑩'
FONT = "font-family:'BIZ UDPGothic',sans-serif;"

# ---------------- 問題PDFの図を切り出す ----------------
_PDF = {}
CROP_DIR = '/tmp/rika_teinei_crop'


def crop(pdf, page, rect, name, dpi=220):
    """問題PDF（1 始まりのページ）の rect=(x0,y0,x1,y1) を PNG にして <img> を返す"""
    os.makedirs(CROP_DIR, exist_ok=True)
    if pdf not in _PDF:
        _PDF[pdf] = fitz.open(pdf)
    out = os.path.join(CROP_DIR, name + '.png')
    if not os.path.exists(out):
        _PDF[pdf][page - 1].get_pixmap(dpi=dpi, clip=fitz.Rect(*rect)).save(out)
    return out


def img(path, w):
    data = base64.b64encode(open(path, 'rb').read()).decode()
    return '<img src="data:image/png;base64,%s" style="width:%smm;display:block;margin:0 auto">' % (data, w)


# ---------------- SVG ----------------
def svg(w, h, body, mw=None):
    st = 'width:%smm;' % mw if mw else 'width:100%;'
    return '<svg viewBox="0 0 %d %d" style="%sheight:auto;display:block;margin:0 auto;%s" xmlns="http://www.w3.org/2000/svg">%s</svg>' % (w, h, st, FONT, body)


def T(x, y, s, size=15, color='#000', anchor='middle', weight='bold'):
    return '<text x="%.1f" y="%.1f" font-size="%s" fill="%s" text-anchor="%s" font-weight="%s" style="%s">%s</text>' % (x, y, size, color, anchor, weight, FONT, s)


def L(x1, y1, x2, y2, color='#000', w=2, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s stroke-linecap="round"/>' % (x1, y1, x2, y2, color, w, d)


def R(x, y, w, h, fill='none', stroke='#000', sw=2, rx=0, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (x, y, w, h, rx, fill, stroke, sw, d)


def C(x, y, r, fill='none', stroke='#000', sw=2):
    return '<circle cx="%.1f" cy="%.1f" r="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (x, y, r, fill, stroke, sw)


def AR(x1, y1, x2, y2, color='#000', w=2.5, head=10, dash=None):
    """矢印（x2,y2 が先）"""
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - head * math.cos(a), y2 - head * math.sin(a)
    p1 = (bx + head * 0.5 * math.sin(a), by - head * 0.5 * math.cos(a))
    p2 = (bx - head * 0.5 * math.sin(a), by + head * 0.5 * math.cos(a))
    return L(x1, y1, bx, by, color, w, dash) + '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], color)


def DAR(x1, y1, x2, y2, color='#000', w=2, head=9):
    """両矢印"""
    return AR((x1 + x2) / 2, (y1 + y2) / 2, x2, y2, color, w, head) + AR((x1 + x2) / 2, (y1 + y2) / 2, x1, y1, color, w, head)


def face(kind, size=42):
    """先生（緑・めがね）と生徒（オレンジ）の顔"""
    if kind == 'T':
        b = (C(21, 21, 19, '#e8f5e9', GRN, 2.5) + C(14, 19, 5, 'none', '#333', 1.8) + C(28, 19, 5, 'none', '#333', 1.8)
             + L(19, 19, 23, 19, '#333', 1.5) + C(14, 19, 1.6, '#333', '#333', 1) + C(28, 19, 1.6, '#333', '#333', 1)
             + '<path d="M14 29 Q21 34 28 29" stroke="#333" stroke-width="2" fill="none"/>')
    else:
        b = (C(21, 21, 19, '#fff3e0', ORG, 2.5) + C(14, 19, 2.2, '#333', '#333', 1) + C(28, 19, 2.2, '#333', '#333', 1)
             + '<path d="M15 29 Q21 27 27 29" stroke="#333" stroke-width="2" fill="none"/>'
             + '<path d="M33 8 q3 -5 6 0" stroke="#1f6fb5" stroke-width="2" fill="none"/>')
    return '<svg viewBox="0 0 42 42" style="width:%dpx;height:%dpx;flex:none">%s</svg>' % (size, size, b)


# ---------------- ブロック ----------------
def qhead(dai, no, title, stars, pts):
    st = '★' * stars + '<span style="color:#ccc">' + '★' * (3 - stars) + '</span>'
    return ('<div class="qh"><span class="qno">大問%s<br><b>問%s</b></span><span class="qt">%s</span>'
            '<span class="qs">むずかしさ <span class="st">%s</span><br>%s点</span></div>' % (dai, no, title, st, pts))


def daimon(no, title, scene_html):
    """大問のはじめ：どんな場面か（図で）"""
    return ('<section class="dm"><div class="dmh">大問%s　%s</div>%s</section>' % (no, title, scene_html))


def mondai(text, fig='', figw=60):
    if fig and not fig.startswith('<'):
        fig = img(fig, figw)
    f = '<div class="mfig">%s</div>' % fig if fig else ''
    return '<div class="mon"><div class="mh">問題</div><div class="mb">%s</div>%s</div>' % (text, f)


def hitokoto(s):
    return '<div class="hito"><div class="hh">ひとことで言うと</div><div class="hb">%s</div></div>' % s


def talk(lines):
    """[(T|S, 文)]  T=先生 S=生徒"""
    h = ''
    for who, s in lines:
        cls = 'tl' if who == 'T' else 'tr'
        nm = '先生' if who == 'T' else '生徒'
        h += '<div class="tk %s">%s<div class="bub"><span class="nm">%s</span>%s</div></div>' % (cls, face(who), nm, s)
    return '<div class="talk">%s</div>' % h


def dougu(title, body, fig='', figw=70):
    f = '<div class="dfig" style="width:%smm">%s</div>' % (figw, fig) if fig else ''
    return '<div class="dg"><div class="dgh">覚える道具　%s</div><div class="dgb"><div class="dtx">%s</div>%s</div></div>' % (title, body, f)


def step(n, title, body, fig='', figw=78, wide=False):
    """ステップ。wide=True なら図を下に大きく"""
    if wide:
        inner = '<div class="stx">%s</div><div class="sfw">%s</div>' % (body, fig)
    elif fig:
        inner = '<div class="sfl"><div class="stx">%s</div><div class="sfg" style="width:%smm">%s</div></div>' % (body, figw, fig)
    else:
        inner = '<div class="stx">%s</div>' % body
    return '<div class="stp"><div class="sh"><span class="sn">%s</span><span class="sttl">%s</span></div>%s</div>' % (n, title, inner)


def down():
    return '<div class="down">▼</div>'


def recipe(rows):
    """番号つき計算レシピ。rows=[(番号ラベル, 式HTML, していること)]"""
    h = ''
    for i, (lab, ex, note) in enumerate(rows):
        h += '<tr><td class="rn">%s</td><td class="rl">%s</td><td class="rx">%s</td><td class="rnote">%s</td></tr>' % (MARU[i], lab, ex, note)
    return '<table class="rcp">%s</table>' % h


def kotae(ans, toan=None):
    h = '<div class="ko"><div class="koh">答え</div><div class="kob"><div class="kov">%s</div>' % ans
    if toan:
        h += '<div class="toan"><div class="toh">答案の書き方（このとおり書けば点になる）</div>%s</div>' % ''.join('<p>%s</p>' % t for t in toan)
    return h + '</div></div>'


def machigai(items):
    h = ''.join('<div class="mi"><span class="bx">×</span>%s</div><div class="mi"><span class="ok">○</span>%s</div>' % (a, b) for a, b in items)
    return '<div class="mc"><div class="mch">ここで間違える！</div>%s</div>' % h


def check(q, a, choices=None):
    c = ''
    if choices:
        c = '<div class="chc">%s</div>' % '　'.join(choices)
    return ('<div class="ck"><div class="ckh">できたかチェック（同じ考え方で解いてみよう）</div><div class="ckb"><p>%s</p>%s'
            '<div class="cka"><span>答え</span>%s</div></div></div>' % (q, c, a))


def problem(parts):
    return '<section class="q">%s</section>' % ''.join(parts)


def p(s, cls=''):
    return '<p class="%s">%s</p>' % (cls, s)


def big(s, size=17):
    return '<p class="big" style="font-size:%dpt">%s</p>' % (size, s)


def frac(a, b, color=''):
    st = ' style="color:%s"' % color if color else ''
    return '<span class="fr"%s><span class="fa">%s</span><span class="fb">%s</span></span>' % (st, a, b)


def tag(s, color=BLU):
    return '<span class="tag" style="border-color:%s;color:%s">%s</span>' % (color, color, s)


def hl(s):
    return '<span class="hl">%s</span>' % s


def r(s):
    return '<b style="color:%s">%s</b>' % (RED, s)


def b(s):
    return '<b style="color:%s">%s</b>' % (BLU, s)


def g(s):
    return '<b style="color:%s">%s</b>' % (GRN, s)


def tbl(head, rows, hl_rows=(), fs=12.5):
    h = '<tr>%s</tr>' % ''.join('<th>%s</th>' % x for x in head)
    for i, rw in enumerate(rows):
        cls = ' class="y"' if i in hl_rows else ''
        h += '<tr%s>%s</tr>' % (cls, ''.join('<td>%s</td>' % x for x in rw))
    return '<table class="tb" style="font-size:%spt">%s</table>' % (fs, h)


def erabu(rows, title='選択肢を1つずつ調べる'):
    """消去法の表。rows=[(記号, 文, ok(bool), 理由)]"""
    h = '<tr><th>記号</th><th>書いてあること</th><th>判定</th><th>理由（ここを見る）</th></tr>'
    for k, t, ok, why in rows:
        mk = '<span class="okm">○</span>' if ok else '<span class="ngm">×</span>'
        h += '<tr class="%s"><td class="ek">%s</td><td class="et">%s</td><td class="ej">%s</td><td class="ew">%s</td></tr>' % ('eok' if ok else '', k, t, mk, why)
    return '<table class="er">%s</table>' % h


def dmap(no, title, flow, qs):
    """大問のはじめ：場面の流れ（図の箱）＋ 問題の一覧"""
    f = ''
    for i, (ic, t) in enumerate(flow):
        if i:
            f += '<div class="fa">▶</div>'
        f += '<div class="fb"><div class="fi">%s</div><div class="ft">%s</div></div>' % (ic, t)
    q = '<tr><th>問</th><th>聞かれていること</th><th>むずかしさ</th><th>形</th></tr>'
    for n, t, st, kind in qs:
        q += '<tr><td class="cen"><b>問%s</b></td><td>%s</td><td class="cen" style="color:#e0a000">%s<span style="color:#ddd">%s</span></td><td class="cen">%s</td></tr>' % (n, t, '★' * st, '★' * (3 - st), kind)
    return ('<section class="dm"><div class="dmh">大問%s　%s</div><div class="dms">この大問の流れ</div><div class="flow">%s</div>'
            '<div class="dms">問題の一覧（★が少ない問題から取ろう）</div><table class="tb ql">%s</table></section>' % (no, title, f, q))


def row(*cols):
    return '<div class="row">%s</div>' % ''.join('<div>%s</div>' % c for c in cols)


CSS = r'''
@page { size: A4; margin: 11mm 11mm 13mm 11mm; }
* { box-sizing: border-box; }
body { margin: 0; font-family: 'BIZ UDPGothic', sans-serif; font-size: 13pt; line-height: 1.65; color: #111; }
p { margin: 0.6mm 0; }
b { font-weight: bold; }
section.q { break-before: page; }
section.dm { break-before: page; }
.qh { display: flex; align-items: stretch; background: #1f4e79; color: #fff; border-radius: 3mm; overflow: hidden; margin-bottom: 2.5mm; }
.qh .qno { background: #ffd54f; color: #1f4e79; padding: 1mm 3.5mm; font-size: 11pt; line-height: 1.25; text-align: center; }
.qh .qno b { font-size: 17pt; }
.qh .qt { flex: 1; font-size: 16.5pt; font-weight: bold; padding: 2mm 4mm; display: flex; align-items: center; }
.qh .qs { font-size: 10.5pt; padding: 1.5mm 3.5mm; text-align: right; line-height: 1.5; }
.qh .st { color: #ffd54f; font-size: 13pt; }
.mon { border: 1.5px solid #9e9e9e; background: #f5f5f5; border-radius: 2.5mm; padding: 2mm 3.5mm; margin-bottom: 2.5mm; break-inside: avoid; }
.mon .mh { display: inline-block; background: #616161; color: #fff; font-size: 10.5pt; padding: 0 2.5mm; border-radius: 1mm; font-weight: bold; }
.mon .mb { font-size: 12pt; line-height: 1.7; margin-top: 1mm; }
.mon .mfig { margin-top: 1.5mm; }
.hito { display: flex; border: 3px solid #ffb300; border-radius: 3mm; background: #fffde7; margin-bottom: 2.5mm; break-inside: avoid; }
.hito .hh { background: #ffb300; color: #fff; font-weight: bold; writing-mode: vertical-rl; padding: 1.5mm 1mm; font-size: 11pt; letter-spacing: 1px; }
.hito .hb { padding: 2mm 4mm; font-size: 15pt; font-weight: bold; line-height: 1.55; align-self: center; }
.talk { margin-bottom: 2.5mm; break-inside: avoid; }
.tk { display: flex; align-items: flex-start; gap: 2.5mm; margin: 1.2mm 0; }
.tk.tr { flex-direction: row-reverse; }
.bub { position: relative; border-radius: 3mm; padding: 1.5mm 3.5mm; max-width: 86%; font-size: 12.5pt; line-height: 1.55; }
.tl .bub { background: #e8f5e9; border: 1.5px solid #2e7d32; }
.tr .bub { background: #fff3e0; border: 1.5px solid #e07b00; }
.bub .nm { display: block; font-size: 9pt; font-weight: bold; color: #666; line-height: 1.2; }
.dg { border: 2.5px solid #6a1b9a; border-radius: 3mm; margin-bottom: 2.5mm; overflow: hidden; break-inside: avoid; }
.dg .dgh { background: #f3e5f5; color: #6a1b9a; font-weight: bold; padding: 0.8mm 3.5mm; font-size: 13pt; }
.dg .dgb { display: flex; gap: 4mm; padding: 2mm 4mm; align-items: center; }
.dg .dtx { flex: 1; min-width: 0; }
.dg .dfig { flex: none; }
.stp { border: 2px solid #1f6fb5; border-radius: 3mm; padding: 1.8mm 3.5mm 2.2mm; margin-bottom: 1mm; break-inside: avoid; background: #fff; }
.stp .sh { display: flex; align-items: center; gap: 2.5mm; margin-bottom: 1mm; }
.stp .sn { background: #1f6fb5; color: #fff; font-weight: bold; font-size: 13pt; border-radius: 2mm; padding: 0 3mm; white-space: nowrap; }
.stp .sttl { font-weight: bold; font-size: 14.5pt; color: #1f4e79; }
.sfl { display: flex; gap: 4mm; align-items: center; }
.stx { flex: 1; min-width: 0; }
.sfg { flex: none; }
.sfw { margin-top: 1.5mm; }
.down { text-align: center; color: #1f6fb5; font-size: 13pt; line-height: 1; margin: 0 0 1mm; }
table.rcp { border-collapse: separate; border-spacing: 0 1.2mm; width: 100%; }
table.rcp td { vertical-align: middle; }
table.rcp td.rn { color: #fff; background: #c00000; font-weight: bold; text-align: center; border-radius: 50%; width: 8mm; height: 8mm; font-size: 12pt; }
table.rcp td.rl { font-size: 10.5pt; color: #1f6fb5; font-weight: bold; padding: 0 2mm; white-space: nowrap; width: 1%; }
table.rcp td.rx { font-size: 16pt; font-weight: bold; padding: 0.5mm 2mm; background: #f7fbff; border-radius: 1.5mm; white-space: nowrap; }
table.rcp td.rnote { color: #2e7d32; font-size: 11pt; padding-left: 3mm; line-height: 1.4; }
.ko { display: flex; border: 3px solid #c00000; border-radius: 3mm; overflow: hidden; margin: 2.5mm 0; break-inside: avoid; }
.ko .koh { background: #c00000; color: #fff; font-weight: bold; writing-mode: vertical-rl; padding: 2mm 1.5mm; font-size: 13pt; letter-spacing: 3px; }
.ko .kob { padding: 2mm 4mm; flex: 1; }
.ko .kov { font-size: 20pt; font-weight: bold; color: #c00000; }
.toan { border: 1.5px dashed #c00000; border-radius: 2mm; padding: 1mm 3mm; margin-top: 1.5mm; }
.toan .toh { color: #c00000; font-weight: bold; font-size: 10.5pt; }
.toan p { font-size: 12.5pt; line-height: 1.75; margin: 0.2mm 0; }
.mc { border: 2.5px solid #e07b00; border-radius: 3mm; padding: 1.5mm 4mm; margin-bottom: 2.5mm; break-inside: avoid; }
.mc .mch { color: #e07b00; font-weight: bold; font-size: 13pt; }
.mc .mi { display: flex; gap: 2mm; align-items: baseline; margin: 0.6mm 0; font-size: 12.5pt; }
.mc .bx, .mc .ok { flex: none; display: inline-block; width: 6mm; height: 6mm; line-height: 6mm; border-radius: 50%; color: #fff; text-align: center; font-weight: bold; font-size: 10.5pt; }
.mc .bx { background: #1f6fb5; } .mc .ok { background: #c00000; }
.ck { border: 2.5px solid #2e7d32; border-radius: 3mm; overflow: hidden; break-inside: avoid; margin-bottom: 2mm; }
.ck .ckh { background: #2e7d32; color: #fff; font-weight: bold; padding: 0.8mm 3.5mm; font-size: 12.5pt; }
.ck .ckb { padding: 2mm 4mm; position: relative; }
.ck .chc { margin: 1mm 0; font-size: 12.5pt; }
.ck .cka { transform: rotate(180deg); text-align: right; color: #888; font-size: 11pt; margin-top: 2mm; }
.ck .cka span { border: 1px solid #888; border-radius: 1mm; padding: 0 1.5mm; margin-left: 2mm; font-size: 9.5pt; }
.big { text-align: center; font-weight: bold; margin: 1.5mm 0; }
.fr { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; margin: 0 0.6mm; line-height: 1.15; }
.fr .fa { border-bottom: 2px solid currentColor; padding: 0 1mm; }
.fr .fb { padding: 0 1mm; }
.tag { display: inline-block; border: 2px solid; border-radius: 1.5mm; padding: 0 2mm; font-weight: bold; margin: 0 0.5mm; background: #fff; line-height: 1.5; }
.hl { background: #fff59d; padding: 0 0.5mm; border-radius: 1mm; }
table.tb { border-collapse: collapse; margin: 1.5mm auto; }
table.tb th { background: #e3f2fd; border: 1.5px solid #90caf9; padding: 1mm 3mm; }
table.tb td { border: 1.5px solid #90caf9; padding: 1mm 3mm; text-align: center; }
table.tb tr.y td { background: #fff9c4; }
.row { display: flex; gap: 4mm; align-items: center; }
.row > div { flex: 1; min-width: 0; }
.dm .dmh { background: #1f4e79; color: #fff; font-size: 19pt; font-weight: bold; padding: 2.5mm 5mm; border-radius: 3mm; margin-bottom: 3mm; }
.small { font-size: 10.5pt; color: #555; }
.cen { text-align: center; }
table.er { border-collapse: collapse; width: 100%; font-size: 12pt; margin: 1mm 0; }
table.er th { background: #e3f2fd; border: 1.5px solid #90caf9; padding: 0.8mm 2mm; font-size: 11pt; }
table.er td { border: 1.5px solid #90caf9; padding: 1mm 2mm; vertical-align: middle; line-height: 1.45; }
table.er td.ek { text-align: center; font-weight: bold; width: 8mm; }
table.er td.ej { text-align: center; width: 12mm; font-size: 16pt; font-weight: bold; }
table.er td.ew { color: #2e7d32; font-size: 11.5pt; }
table.er tr.eok td { background: #fff3f3; }
.okm { color: #c00000; } .ngm { color: #1f6fb5; }
.dms { font-weight: bold; color: #1f4e79; font-size: 14pt; border-left: 6px solid #1f4e79; padding-left: 2.5mm; margin: 3mm 0 2mm; }
.flow { display: flex; align-items: stretch; gap: 1mm; flex-wrap: nowrap; }
.flow .fb { flex: 1; border: 2px solid #90caf9; border-radius: 3mm; background: #f7fbff; padding: 1.5mm; text-align: center; }
.flow .fi { height: 26mm; display: flex; align-items: center; justify-content: center; }
.flow .fi svg { max-height: 26mm; }
.flow .ft { font-size: 11pt; line-height: 1.4; font-weight: bold; }
.flow .fa { align-self: center; color: #1f6fb5; font-size: 14pt; }
table.ql { width: 100%; font-size: 12.5pt; }
table.ql td { text-align: left; }
.memo { background: #fffde7; border-left: 5px solid #ffb300; padding: 1mm 3mm; margin: 1.5mm 0; font-size: 12.5pt; }
'''


def build(title, sections):
    return ('<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>%s</title><link rel="stylesheet" href="/home/claude/build/node_modules/@fontsource/biz-udpgothic/400.css"><link rel="stylesheet" href="/home/claude/build/node_modules/@fontsource/biz-udpgothic/700.css"><style>%s</style></head><body>%s</body></html>'
            % (title, CSS, ''.join(sections)))
