# -*- coding: utf-8 -*-
"""東京成徳深谷（2022〜2026）の分析から足した図の部品（SVG）。u17〜u20 と、既存単元への追加で使う。"""
import html, os, re
NAVY = '#1F3A6B'; RED = '#D6262B'; YEL = '#FFF2A8'; BLUE = '#2F6FD0'; GRN = '#2E8B57'; ORG = '#E8891C'
BASE = os.path.dirname(os.path.abspath(__file__))
KVG = os.path.join(BASE, 'kvg')
def esc(s):
    return html.escape(s, quote=False)


def bunsetsu(words, arcs=(), colors=None, w_unit=6.2, h=44, top=26, label_size=10, fs=15, sc=0.34):
    """words: 文節の文字列リスト。arcs: [(from, to, label, color, dash)]。from→to へ上に弧。"""
    colors = colors or {}
    xs = []; x = 4
    ws = []
    for wd in words:
        wpx = max(len(wd) * fs * 1.05 + 14, 34)
        xs.append(x); ws.append(wpx); x += wpx + 10
    W = x
    nlev = max([0] + [abs(t - f) for f, t, *_ in arcs])
    top = 18 + 14 * min(nlev, 4) if arcs else 6
    H = top + 34
    o = [f'<svg width="{W*sc:.1f}mm" height="{H*sc:.1f}mm" viewBox="0 0 {W} {H}" font-family="BIZ UDPGothic">',
         '<defs>' + ''.join(f'<marker id="ar{c[1:]}" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="{c}"/></marker>' for c in (NAVY, RED, BLUE, GRN, ORG, '#888888')) + '</defs>']
    for i, wd in enumerate(words):
        fill = colors.get(i, '#FFFFFF')
        o.append(f'<rect x="{xs[i]}" y="{top}" width="{ws[i]}" height="30" rx="5" fill="{fill}" stroke="{NAVY}" stroke-width="1.6"/>')
        o.append(f'<text x="{xs[i]+ws[i]/2}" y="{top+21}" font-size="{fs}" text-anchor="middle">{esc(wd)}</text>')
    for a in arcs:
        f, t, lab = a[0], a[1], a[2]
        col = a[3] if len(a) > 3 else RED
        dash = ' stroke-dasharray="5,4"' if len(a) > 4 and a[4] else ''
        x1 = xs[f] + ws[f] / 2; x2 = xs[t] + ws[t] / 2
        lv = min(abs(t - f), 4)
        yy = top - 6 - 14 * lv
        o.append(f'<path d="M{x1},{top-1} C{x1},{yy} {x2},{yy} {x2},{top-3}" fill="none" stroke="{col}" stroke-width="2.2"{dash} marker-end="url(#ar{col[1:]})"/>')
        if lab:
            lw = len(lab) * label_size * 1.0 + 6; cx = (x1 + x2) / 2; cy = top - 6 - 14 * lv * 0.75 - 2
            o.append(f'<rect x="{cx-lw/2}" y="{cy-label_size+1}" width="{lw}" height="{label_size+4}" fill="#fff" rx="3"/>')
            o.append(f'<text x="{cx}" y="{cy+1}" font-size="{label_size}" fill="{col}" text-anchor="middle" font-weight="bold">{esc(lab)}</text>')
    o.append('</svg>')
    return ''.join(o)


def kanji2(a, b, sym, col=NAVY, cap='', yomi=''):
    """sym: '＝' '⇔' '→' '←' '主' """
    W, H = 150, 92
    o = [f'<svg width="{W*0.28:.1f}mm" height="{H*0.28:.1f}mm" viewBox="0 0 {W} {H}" font-family="BIZ UDPGothic">']
    o.append(f'<rect x="4" y="8" width="44" height="44" rx="6" fill="#fff" stroke="{col}" stroke-width="2.4"/>'
             f'<text x="26" y="42" font-size="30" text-anchor="middle">{a}</text>'
             f'<rect x="102" y="8" width="44" height="44" rx="6" fill="#fff" stroke="{col}" stroke-width="2.4"/>'
             f'<text x="124" y="42" font-size="30" text-anchor="middle">{b}</text>')
    if sym in ('＝', '⇔'):
        o.append(f'<text x="75" y="42" font-size="30" text-anchor="middle" fill="{col}" font-weight="bold">{sym}</text>')
    elif sym == '→':
        o.append(f'<path d="M52 30 L94 30" stroke="{col}" stroke-width="4"/><path d="M92 21 L102 30 L92 39z" fill="{col}"/>')
    elif sym == '←':
        o.append(f'<path d="M58 30 L98 30" stroke="{col}" stroke-width="4"/><path d="M60 21 L50 30 L60 39z" fill="{col}"/>')
    elif sym == '主':
        o.append(f'<text x="75" y="27" font-size="13" text-anchor="middle" fill="{col}" font-weight="bold">が</text>'
                 f'<path d="M54 34 L94 34" stroke="{col}" stroke-width="4"/><path d="M92 26 L102 34 L92 42z" fill="{col}"/>')
    if cap:
        o.append(f'<text x="75" y="76" font-size="14" text-anchor="middle" fill="#333">{esc(cap)}</text>')
    o.append('</svg>')
    return ''.join(o)


def kvg_paths(ch):
    os.makedirs(KVG, exist_ok=True)
    fn = f'{KVG}/{ord(ch):05x}.svg'
    if not os.path.exists(fn):
        import urllib.request
        urllib.request.urlretrieve(f'https://raw.githubusercontent.com/KanjiVG/kanjivg/master/kanji/{ord(ch):05x}.svg', fn)
    s = open(fn, encoding='utf-8').read()
    return [(int(n), d) for n, d in re.findall(r'<path id="kvg:[0-9a-f]+-s(\d+)"[^>]*\sd="([^"]+)"', s)]


def stroke_steps(ch, target=None, size=15, maxn=None):
    """1画ずつ書きたしていく図。target 画目を赤。"""
    ps = kvg_paths(ch)
    n = len(ps) if maxn is None else min(maxn, len(ps))
    cells = []
    for k in range(1, n + 1):
        o = [f'<svg width="{size}mm" height="{size}mm" viewBox="0 0 109 109"><rect x="1" y="1" width="107" height="107" fill="#fff" stroke="#999" stroke-width="1.2"/>'
             '<line x1="54.5" y1="2" x2="54.5" y2="107" stroke="#e2e2e2" stroke-dasharray="3,3"/><line x1="2" y1="54.5" x2="107" y2="54.5" stroke="#e2e2e2" stroke-dasharray="3,3"/>']
        for m, d in ps:
            if m > k: col, w = '#E6E6E6', 3
            elif m == k: col, w = (RED if (target is None or m == target) else BLUE), 6.5
            elif target is not None and m == target: col, w = RED, 4.5
            else: col, w = '#222', 3.6
            o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
        o.append('</svg>')
        lab = f'<b style="color:{RED}">{k}</b>' if k == target else str(k)
        cells.append(f'<div style="display:inline-block;text-align:center;margin:0 0.6mm 1mm 0;font-size:8.5pt">{"".join(o)}<br>{lab}</div>')
    return '<div>' + ''.join(cells) + '</div>', len(ps)


def dan_chart():
    rows = [('ア段', 'あかさたなはまやらわ', RED, '五段活用'), ('イ段', 'いきしちにひみ　り　', BLUE, '上一段活用'),
            ('ウ段', 'うくすつぬふむゆる　', '#999999', ''), ('エ段', 'えけせてねへめ　れ　', GRN, '下一段活用'), ('オ段', 'おこそとのほもよろを', '#999999', '')]
    W, H = 520, 200
    o = [f'<svg width="{W*0.25:.0f}mm" height="{H*0.25:.0f}mm" viewBox="0 0 {W} {H}" font-family="BIZ UDPGothic">']
    for r, (lab, chars, col, kind) in enumerate(rows):
        y = 8 + r * 38
        strong = kind != ''
        o.append(f'<rect x="4" y="{y}" width="60" height="32" rx="5" fill="{col if strong else "#eee"}"/>'
                 f'<text x="34" y="{y+22}" font-size="16" text-anchor="middle" fill="{"#fff" if strong else "#777"}" font-weight="bold">{lab}</text>')
        for i, ch in enumerate(chars):
            if ch == '　': continue
            o.append(f'<rect x="{70+i*30}" y="{y}" width="27" height="32" rx="4" fill="{"#fff" if strong else "#f6f6f6"}" stroke="{col}" stroke-width="{2 if strong else 1}"/>'
                     f'<text x="{83.5+i*30}" y="{y+22}" font-size="16" text-anchor="middle" fill="{"#111" if strong else "#aaa"}">{ch}</text>')
        if strong:
            o.append(f'<text x="376" y="{y+22}" font-size="17" fill="{col}" font-weight="bold">＋ない → {kind}</text>')
    o.append('</svg>')
    return ''.join(o)


def katsuyou_flow():
    W, H = 560, 230
    o = [f'<svg width="{W*0.25:.0f}mm" height="{H*0.25:.0f}mm" viewBox="0 0 {W} {H}" font-family="BIZ UDPGothic">',
         '<defs><marker id="m" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8z" fill="#1F3A6B"/></marker></defs>']
    def bx(x, y, w, h, t, fill='#fff', col=NAVY, fs=15, tc='#111'):
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{col}" stroke-width="2"/>')
        lines = t.split('\n')
        for i, l in enumerate(lines):
            o.append(f'<text x="{x+w/2}" y="{y+h/2+fs*0.38+(i-(len(lines)-1)/2)*fs*1.25}" font-size="{fs}" text-anchor="middle" fill="{tc}" font-weight="bold">{l}</text>')
    def ar(x1, y1, x2, y2, lab=''):
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{NAVY}" stroke-width="2.4" marker-end="url(#m)"/>')
        if lab:
            if y1 == y2: o.append(f'<text x="{(x1+x2)/2}" y="{y1-7}" font-size="13" fill="{NAVY}" text-anchor="middle">{lab}</text>')
            else: o.append(f'<text x="{x1+8}" y="{(y1+y2)/2+5}" font-size="13" fill="{NAVY}">{lab}</text>')
    bx(10, 10, 150, 46, '「来る」？')
    bx(370, 10, 180, 46, 'カ行変格活用', '#FDE9EA', RED, tc=RED)
    ar(160, 33, 368, 33, 'はい（来る だけ）')
    ar(85, 56, 85, 84, 'いいえ')
    bx(10, 86, 150, 46, '「する」「～する」？')
    bx(370, 86, 180, 46, 'サ行変格活用', '#FDE9EA', RED, tc=RED)
    ar(160, 109, 368, 109, 'はい（勉強する なども）')
    ar(85, 132, 85, 160, 'いいえ')
    bx(10, 162, 250, 56, '「ない」をつけて\nすぐ前の音を見る', '#FFF8D6', ORG)
    ar(260, 190, 300, 190)
    bx(302, 156, 248, 70, 'ア段 → 五段\nイ段 → 上一段\nエ段 → 下一段', '#EEF2F9', NAVY, fs=14)
    o.append('</svg>')
    return ''.join(o)


def person(x, y, col='#2F6FD0', s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="0" cy="-30" r="11" fill="#FFE3C8" stroke="#333" stroke-width="2"/>'
            f'<path d="M-16 12 Q-16 -16 0 -16 Q16 -16 16 12Z" fill="{col}" stroke="#333" stroke-width="2"/></g>')


def scene(kind, k=0.27):
    W, H = 150, 92
    o = [f'<svg width="{W*k:.0f}mm" height="{H*k:.0f}mm" viewBox="0 0 {W} {H}" font-family="BIZ UDPGothic">']
    if kind == 'ukemi':
        o.append('<g transform="translate(28,62)"><ellipse cx="0" cy="0" rx="20" ry="11" fill="#C98B4E" stroke="#333" stroke-width="2"/>'
                 '<circle cx="18" cy="-10" r="9" fill="#C98B4E" stroke="#333" stroke-width="2"/><path d="M14 -18 l-2 -9 l7 5z" fill="#8a5a2b"/>'
                 '<line x1="-12" y1="9" x2="-12" y2="20" stroke="#333" stroke-width="3"/><line x1="10" y1="9" x2="10" y2="20" stroke="#333" stroke-width="3"/></g>')
        o.append(f'<text x="58" y="30" font-size="13" fill="{RED}" font-weight="bold">ワン！</text>')
        o.append(f'<path d="M50 50 L95 50" stroke="{RED}" stroke-width="3"/><path d="M93 44 L102 50 L93 56z" fill="{RED}"/>')
        o.append(person(122, 66, '#2F6FD0'))
        o.append(f'<text x="122" y="88" font-size="11" text-anchor="middle">される人</text>')
    elif kind == 'kanou':
        o.append(person(45, 66, GRN))
        o.append(f'<circle cx="105" cy="45" r="28" fill="#E9F6EE" stroke="{GRN}" stroke-width="3"/><path d="M90 45 L101 57 L122 33" fill="none" stroke="{GRN}" stroke-width="6" stroke-linecap="round"/>')
        o.append(f'<text x="105" y="88" font-size="11" text-anchor="middle">できる！</text>')
    elif kind == 'jihatsu':
        o.append(person(40, 66, ORG))
        o.append(f'<path d="M105 70 C70 45 85 18 105 34 C125 18 140 45 105 70Z" fill="#FFD6D6" stroke="{RED}" stroke-width="2.5"/>')
        o.append(f'<text x="70" y="22" font-size="13" fill="{ORG}" font-weight="bold">ふと…</text>')
        o.append(f'<text x="105" y="88" font-size="11" text-anchor="middle">自然に心が動く</text>')
    elif kind == 'sonkei':
        o.append(person(50, 70, NAVY, 1.1))
        o.append(f'<path d="M34 24 L40 10 L50 20 L60 10 L66 24Z" fill="#F2C230" stroke="#8a6d00" stroke-width="2"/>')
        o.append(f'<text x="50" y="90" font-size="11" text-anchor="middle">先生・目上</text>')
        o.append(f'<path d="M115 75 L115 25" stroke="{NAVY}" stroke-width="5"/><path d="M104 34 L115 18 L126 34z" fill="{NAVY}"/>')
        o.append(f'<text x="115" y="90" font-size="11" text-anchor="middle">うやまう</text>')
    o.append('</svg>')
    return ''.join(o)


def bushu_pos(kind):
    s = 70
    o = [f'<svg width="17mm" height="17mm" viewBox="0 0 {s} {s}"><rect x="3" y="3" width="64" height="64" fill="#fff" stroke="#888" stroke-width="2"/>']
    c = '#F7B9A8'
    shapes = {
        'へん': '<rect x="3" y="3" width="24" height="64"/>', 'つくり': '<rect x="43" y="3" width="24" height="64"/>',
        'かんむり': '<rect x="3" y="3" width="64" height="22"/>', 'あし': '<rect x="3" y="45" width="64" height="22"/>',
        'たれ': '<path d="M3 3 H67 V20 H20 V67 H3Z"/>', 'にょう': '<path d="M3 3 H20 V50 H67 V67 H3Z"/>',
        'かまえ': '<path d="M3 3 H67 V67 H3Z M18 18 V52 H52 V18Z" fill-rule="evenodd"/>',
    }
    o.append(f'<g fill="{c}" stroke="{RED}" stroke-width="2">{shapes[kind]}</g></svg>')
    return ''.join(o)


def eye_cross():
    return ('<svg width="16mm" height="10mm" viewBox="0 0 80 50"><path d="M5 25 Q40 -5 75 25 Q40 55 5 25Z" fill="#fff" stroke="#333" stroke-width="3"/>'
            '<circle cx="40" cy="25" r="10" fill="#333"/><line x1="10" y1="45" x2="70" y2="5" stroke="#D6262B" stroke-width="5"/></svg>')

