"""理科の図の部品（すべて自作）。hl＝赤く目立たせるもの。戻り値は svg。"""
import math, random
from d1 import *

import vz
def lab(x, y, s, on=False, size=12, a='middle'): return tx(x, y, s, size + (1 if on else 0), RED if on else INK, a, b=on, bg=on and a == 'middle')
def lead_(p, q, on=False): return ln(p, q, RED if on else GRY, 1.6 if on else 1)
def path(d, f='none', c=INK, w=1.5, op=1, dash=None): return f'<path d="{d}" fill="{f}" fill-opacity="{op}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>'
def hs(*f, gap=12): return f'<div style="display:flex;gap:{gap}px;justify-content:center;align-items:center">' + ''.join(f'<div>{x}</div>' for x in f) + '</div>'
def vs(*f, gap=6): return f'<div style="display:flex;flex-direction:column;gap:{gap}px;align-items:center">' + ''.join(f'<div>{x}</div>' for x in f) + '</div>'
def cap(f, s): return f'<div style="text-align:center;font-size:13px;font-weight:bold;color:#1F4E79">{f}<br>{s}</div>'
def flow(*w, hl=None):
    """言葉を → でつなぐ（横）。hl＝赤くする番号"""
    o = ''; x = 0; hl = [hl] if isinstance(hl, int) else (hl or [])
    for i, s in enumerate(w):
        L = s.split('\n'); W = max(sum(13 if ord(c) > 0x2fff else 7.5 for c in l) for l in L) + 14; H = 17 * len(L) + 10
        o += f'<rect x="{x}" y="{-H / 2}" width="{W}" height="{H}" rx="7" fill="{FY if i in hl else "#EEF4FB"}" stroke="{RED if i in hl else NAV}" stroke-width="{2 if i in hl else 1.4}"/>' + ''.join(tx(x + W / 2, (j - (len(L) - 1) / 2) * 17, l, 13, RED if i in hl else INK, b=i in hl) for j, l in enumerate(L)); x += W
        if i < len(w) - 1: o += arrow((x + 3, 0), (x + 24, 0), ORG, 2.4); x += 27
    h = max(17 * len(s.split('\n')) + 10 for s in w); return fit(o, [(0, -h / 2), (x, h / 2)], 3)
def vsf(a, b, hl=0, mid_='⇔'):
    """2つをくらべる箱。a,b＝(題, 文…)"""
    o = ''; x = 0
    for i, t in enumerate((a, b)):
        L = t[1:]; W = max(sum(12.5 if ord(c) > 0x2fff else 7.3 for c in l) for l in t) + 16; H = 24 + 18 * len(L); on = hl == i + 1
        o += f'<rect x="{x}" y="0" width="{W}" height="{H + 4}" rx="7" fill="#fff" stroke="{RED if on else NAV}" stroke-width="{2.4 if on else 1.4}"/><rect x="{x}" y="0" width="{W}" height="22" rx="7" fill="{RED if on else NAV}"/>' + tx(x + W / 2, 11.5, t[0], 13, '#fff', b=True) + ''.join(tx(x + W / 2, 34 + 18 * j, l, 12.5, b=on) for j, l in enumerate(L)); x += W
        if i == 0: o += tx(x + 13, 26, mid_, 17, ORG, b=True); x += 26
    return fit(o, [(0, 0), (x, max(len(a), len(b)) * 18 + 10)], 3)
# ---------------- 火山
def volc(hl='', z=1.0):
    """火山の断面と噴き出すもの"""
    on = lambda k: k in hl.split()
    o = path('M-130,60 L130,60 L130,150 L-130,150 Z', '#EBD9B8', 'none') + pg([(-92, 60), (-14, -30), (14, -30), (92, 60)], '#D9C08E') + ''.join(ln((-92 + 18 * i, 60), (-14, -30 + 9 * i), '#A88A50', 1) + ln((92 - 18 * i, 60), (14, -30 + 9 * i), '#A88A50', 1) for i in (1, 2, 3))
    o += path('M-6,-30 L-6,85 C-34,92 -34,132 0,136 C34,132 34,92 6,85 L6,-30 Z', '#E8604C', RED if on('溜') else '#8E2A1C', 3 if on('溜') else 1.3) + path('M6,-30 C28,-8 40,10 72,52 L58,56 C34,22 20,4 4,-14 Z', '#F0705A', RED if on('溶') else '#8E2A1C', 3 if on('溶') else 1.2)
    o += path('M-8,-34 C-34,-46 -46,-62 -30,-76 C-40,-96 -8,-108 4,-94 C22,-108 46,-92 34,-74 C46,-60 26,-44 8,-34 Z', '#E9EEF3', RED if on('気') else GRY, 2.6 if on('気') else 1.3)
    random.seed(3); o += ''.join(dt((random.uniform(40, 100), random.uniform(-70, -20)), RED if on('灰') else '#666', 1.9 if on('灰') else 1.4) for _ in range(34)) + ''.join(path(f'M{x - 7},{y} q7,-8 14,0 q-7,8 -14,0', '#6B4A3A', RED if on('弾') else INK, 2.4 if on('弾') else 1) for x, y in ((-52, -28), (-66, 4)))
    o += lab(68, 111, 'マグマだまり', on('溜')) + lead_((30, 111), (26, 111), on('溜')) + lab(108, 40, '溶岩', on('溶')) + lead_((92, 40), (64, 42), on('溶')) + lab(0, -76, '火山ガス', on('気')) + lab(98, -82, '火山灰', on('灰')) + lab(-96, -18, '火山弾', on('弾')) + (lab(0, 160, 'マグマ＝地下でとけた岩石', True) if on('マ') else '')
    return fit(o, [(-130, -104), (130, 160 if on('マ') else 150)], 8, z)
def volc3(hl='', z=1.0, show='ねばり 形 色 噴火'):
    """火山の3つの形。hl＝A（ゆるやか）B（円すい）C（ドーム）"""
    o = ''; ks = [('A', '傾斜がゆるやか', '小さい', 'おだやか', '黒っぽい'), ('B', '円すい状', '中間', '中間', '中間'), ('C', 'ドーム状', '大きい', '爆発的', '白っぽい')]
    for i, (k, sh, nb, fk, co) in enumerate(ks):
        x = i * 122; on = k in hl; f = ['#5B5148', '#A08B74', '#E6DED2'][i]; c = RED if on else INK; w = 2.8 if on else 1.4
        o += path([f'M{x - 54},60 Q{x},34 {x + 54},60 Z', f'M{x - 46},60 Q{x - 14},44 {x - 6},14 L{x + 6},14 Q{x + 14},44 {x + 46},60 Z', f'M{x - 38},60 C{x - 38},14 {x + 38},14 {x + 38},60 Z'][i], f, c, w) + ln((x - 56, 60), (x + 56, 60)) + tx(x, 73, sh, 12, c, b=on)
        y = 92
        for nm_, v in (('ねばり', nb), ('噴火', fk), ('色', co)):
            if nm_ in show: o += tx(x, y, v, 12.5, c, b=on, bg=False); y += 18
    y = 92
    for nm_ in ('ねばり', '噴火', '色'):
        if nm_ in show: o += tx(-96, y, {'ねばり': 'ねばり気', '噴火': '噴火', '色': '溶岩の色'}[nm_], 11.5, NAV, b=True); y += 18
    return fit(o, [(-122, 6), (300, y - 10)], 6, z)
MIN = {'石英': ('#F2F4F6', '無色・白', '不規則に割れる'), '長石': ('#F3E4D6', '白・うす桃色', '決まった方向に割れる'), '黒雲母': ('#3A3330', '黒・かっ色', 'うすくはがれる'), '角閃石': ('#3E4A3A', 'こい緑・黒', '長い柱の形'), '輝石': ('#5A6B45', '緑・かっ色', '短い柱の形'), 'カンラン石': ('#B8C46A', 'うす緑', '丸みのある粒'), '磁鉄鉱': ('#2A2A30', '黒', '磁石につく')}
def minerals(hl='', names='石英 長石 黒雲母 角閃石 輝石 カンラン石', z=1.0):
    S = {'石英': [(-10, 14), (-12, -4), (0, -17), (12, -4), (10, 14)], '長石': [(-17, 6), (-10, -10), (16, -12), (13, 8), (-6, 12)], '黒雲母': [(-14, 0), (-7, -11), (9, -11), (15, 1), (6, 11), (-8, 10)], '角閃石': [(-19, 9), (-15, 2), (14, -13), (19, -6), (-12, 14)], '輝石': [(-9, 13), (-9, -9), (0, -14), (9, -9), (9, 13)], 'カンラン石': [(-11, 6), (-9, -8), (2, -12), (12, -3), (8, 10), (-3, 12)], '磁鉄鉱': [(0, -15), (13, 0), (0, 15), (-13, 0)]}
    o = ''; N = names.split(); ip = [n for n in N if n in ('石英', '長石')]
    for i, n in enumerate(N):
        x = i % 3 * 104; y = i // 3 * 74; on = n in hl.split(); o += (f'<rect x="{x - 49}" y="{y - 24}" width="98" height="70" rx="8" fill="{FY}"/>' if on else '') + pg([(x + a, y + b) for a, b in S[n]], MIN[n][0], RED if on else INK, 2.4 if on else 1.2) + tx(x, y + 26, n, 13, RED if on else INK, b=True) + tx(x, y + 39, MIN[n][2 if on else 1], 9.5, '#444')
    return fit(o, [(-49, -22), (min(len(N), 3) * 104 - 55, (len(N) - 1) // 3 * 74 + 46)], 4, z)
def colm(hl='', z=1.0):
    """有色鉱物・無色鉱物"""
    a = 'カンラン石 輝石 角閃石 黒雲母'.split(); b = '石英 長石'.split(); f = lambda t, L, x, w, on, c: f'<rect x="{x}" y="0" width="{w}" height="{30 + 24 * ((len(L) + 1) // 2)}" rx="8" fill="{c}" stroke="{RED if on else NAV}" stroke-width="{2.6 if on else 1.3}"/>' + tx(x + w / 2, 14, t, 13.5, RED if on else INK, b=True) + ''.join(f'<circle cx="{x + 14 + (i % 2) * w / 2:.0f}" cy="{37 + i // 2 * 24}" r="6" fill="{MIN[n][0]}" stroke="#222"/>' + tx(x + 24 + (i % 2) * w / 2, 37 + i // 2 * 24, n, 12, a='start') for i, n in enumerate(L))
    return fit(f('有色鉱物（黒っぽい）', a, 0, 178, '有' in hl, '#E9E4DC') + f('無色鉱物（白っぽい）', b, 192, 150, '無' in hl, '#fff'), [(0, 0), (342, 78)], 4, z)
def wash(k='', z=1.0):
    """火山灰の洗い方"""
    d = lambda x, f: path(f'M{x - 34},0 Q{x},40 {x + 34},0 Z', f) + ell((x, 0), 34, 7, fill='#fff'); o = d(0, '#C9B79A') + d(110, '#EAF3FB') + arrow((42, 8), (68, 8)) + path('M-16,-34 q8,4 9,22 l7,0 q-2,-22 -4,-28', '#F6D5BC') + tx(0, 38, '水を加えて指でおし洗い', 11.5) + ''.join(dt((98 + 5 * i, 12 + (i % 2) * 5), INK, 2.2) for i in range(6)) + tx(118, 38, 'にごりを捨てる', 11.5)
    return fit(o + tx(55, 56, '水がきれいになるまで、くり返す', 12.5, RED, b=True), [(-60, -34), (165, 60)], 4, z)
# ---------------- 地層
LC = {'泥': '#EBC4B8', '砂': '#F1DCA0', 'れき': '#C9CDD6', '火山灰': '#8F8A72', '?': '#fff'}
def lay(x, y, w, h, k, c=INK, sw=1):
    """1つの層（もようつきの四角）"""
    o = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h:.1f}" fill="{LC[k]}" stroke="{c}" stroke-width="{sw}"/>'
    if k == '泥': o += ''.join(ln((x, y + t), (x + w, y + t), '#8A5A4A', .8) for t in range(4, int(h), 4))
    if k == '砂': o += ''.join(dt((x + 4 + (i * 7 + (j % 2) * 3.5) % (w - 6), y + 4 + j * 6), '#7A5A20', .9) for j in range(int((h - 3) // 6) + 1) for i in range(int((w - 4) // 7)) if y + 4 + j * 6 < y + h - 1)
    if k == 'れき': o += ''.join(ci((x + 6 + i * 10 + (j % 2) * 4, y + 6 + j * 9), 2.8, '#444', .9, '#fff') for j in range(max(1, int((h - 4) // 9) + (1 if (h - 4) % 9 > 6 else 0))) for i in range(int((w - 6) // 10)) if y + 6 + j * 9 < y + h - 1)
    if k == '火山灰': o += ''.join(tx(x + 7 + i * 11, y + h / 2, '∨', 9, '#fff', b=True) for i in range(int((w - 3) // 11)))
    return o
def cols(C, lo, hi, stp=2, u=13, mode='標高', hl=(), z=1.0, w=44, gap=34, marks=(), legend=True, link=()):
    """柱状図。C=[(名前, 上の値, [(層, 厚さ)…])…]。mode='標高' は上ほど大きい、'深さ' は下ほど大きい。hl=[(柱の番号, 上, 下)]赤わく、marks=[(柱, 値, 文字)]、link=[値…]点線でつなぐ"""
    up = mode == '標高'; Y = lambda v: (hi - v) * u if up else (v - lo) * u; n = len(C); X = lambda i: 14 + i * (w + gap); R = X(n - 1) + w + 14; o = ''
    v = lo
    while v <= hi + 1e-9: o += ln((0, Y(v)), (R, Y(v)), '#B5C0CC', .8) + (tx(-5, Y(v), f'{v:g}', 11, NAV, 'end') if abs((v - lo) / stp % 1) < 1e-6 or abs((v - lo) / stp % 1 - 1) < 1e-6 else ''); v += 1 if hi - lo <= 24 else stp
    for i, (nm_, t, L) in enumerate(C):
        y = t; o += tx(X(i) + w / 2, Y(hi if up else lo) - 11, nm_, 14, b=True)
        for k, h in L: a = Y(y); y = y - h if up else y + h; o += lay(X(i), a, w, abs(Y(y) - a), k)
    for v in link: o += ln((X(0) - 8, Y(v)), (R - 6, Y(v)), RED, 1.8, '5 3')
    for i, a, b in hl: o += f'<rect x="{X(i) - 2}" y="{min(Y(a), Y(b)):.1f}" width="{w + 4}" height="{abs(Y(b) - Y(a)):.1f}" fill="none" stroke="{RED}" stroke-width="3"/>'
    for i, v, s in marks: o += tx(X(i) + w + 5, Y(v), s, 12.5, RED, 'start', b=True, bg=False)
    H = (hi - lo) * u; o += tx(-40, H / 2 - 30, mode[0], 11.5, NAV) + tx(-40, H / 2 - 15, mode[1], 11.5, NAV) + tx(-40, H / 2, '(m)', 10.5, NAV)
    ks = [k for k in ('泥', '砂', 'れき', '火山灰') if any(k == a for _, _, L in C for a, _ in L)]; ex = R
    if legend:
        for j, k in enumerate(ks): o += lay(R + 24, 6 + j * 24, 24, 15, k) + tx(R + 53, 13.5 + j * 24, k, 11.5, a='start')
        ex = R + 92
    ex = max([ex] + [X(i) + w + 8 + 13 * len(s) for i, _, s in marks])
    return fit(o, [(-48, -20), (ex, H + 6)], 4, z)
def river(hl='', z=1.0):
    """山から海まで：侵食・運搬・堆積"""
    o = path('M-150,-50 C-110,-58 -80,-10 -30,14 S60,34 88,38 L88,70 L-150,70 Z', '#CFE0B8') + path('M88,38 L150,38 L150,70 L88,70 Z', '#BFE0F5', '#7FB2D6', 1) + path('M88,40 C104,54 124,60 150,63 L150,70 L88,70 Z', '#E3CC8E', '#8a6a2a', 1)
    o += path('M-128,-53 C-100,-50 -78,-8 -30,13 S60,33 88,37', c='#2F86C8', w=5)
    for k, x, y, (lx, ly), t in (('侵', -96, -34, (-60, -62), '①侵食 けずる'), ('運', -8, 20, (24, -10), '②運搬 はこぶ'), ('堆', 116, 57, (112, 14), '③堆積 つもる')):
        on = k in hl; o += ci((x, y), 11, RED if on else NAV, 2.8 if on else 1.4, dash=None if on else '3 2') + lab(lx, ly, t, on, 13)
    return fit(o + tx(-128, 60, '山', 13) + tx(140, 28, '海', 13), [(-150, -72), (156, 70)], 4, z)
def delta(hl='', z=1.0, name=('れき', '砂', '泥')):
    """河口から：れき→砂→泥"""
    o = path('M-150,0 L-90,0 L-90,60 L-150,60 Z', '#CFE0B8') + path('M-90,4 L160,4 L160,60 L-90,60 Z', '#CDE7F7', '#7FB2D6', 1); w = [(-90, -20), (-20, 66), (66, 160)]
    for i, k in enumerate(('れき', '砂', '泥')):
        a, b = w[i]; on = k in hl.split(); o += lay(a, 34 + i * 6, b - a, 26 - i * 6, k, RED if on else INK, 2.6 if on else 1) + tx((a + b) / 2, 20 + i * 3, name[i], 14 if on else 13, RED if on else INK, b=True)
        o += ci(((a + b) / 2, 82), (10, 5, 2)[i], INK, 1.2, LC[k])
    return fit(o + tx(-120, -10, '川・陸', 12) + arrow((-60, -12), (130, -12), ORG, 2) + tx(36, -22, '河口から遠いほど、粒は小さい', 12, ORG, b=True) + tx(-122, 82, '粒', 12), [(-150, -28), (160, 94)], 4, z)
def grains(hl='', z=1.0):
    o = ''
    for i, (k, s, r) in enumerate((('泥', '見えないくらい', 1.6), ('砂', '2mmより小さい', 5), ('れき', '2mm以上', 14))):
        on = k in hl.split(); x = i * 108; o += f'<rect x="{x - 48}" y="-24" width="96" height="76" rx="8" fill="{FY if on else "#fff"}" stroke="{RED if on else GRY}" stroke-width="{2.4 if on else 1.2}"/>' + (''.join(dt((x - 30 + j * 7, -4 + (j % 3) * 5), '#8A5A4A', 1.3) for j in range(9)) if i == 0 else ''.join(ci((x + a, b), r, INK, 1.2, LC[k]) for a, b in (((-16, 0), (0, -6), (14, 3), (-2, 8)) if i == 1 else ((-16, 0), (15, 0))))) + tx(x, 28, k, 14, RED if on else INK, b=True) + tx(x, 43, s, 10.5, '#444')
        if i < 2: o += tx(x + 54, 4, '＜', 14, ORG, b=True)
    return fit(o, [(-48, -24), (264, 52)], 4, z)
def outcrop(z=1.0):
    o = path('M-120,50 L-120,-10 Q-90,-44 -40,-46 L60,-46 Q100,-40 120,-6 L120,50 Z', '#B9D59B') + ''.join(lay(-62, -34 + i * 17, 124, 17, k) for i, k in enumerate(('泥', '砂', 'れき', '火山灰')))
    return fit(o + path('M-120,34 L120,34 L120,56 L-120,56 Z', '#8A8F98') + ln((-110, 45), (110, 45), '#fff', 2, '12 9') + tx(0, 74, '道路のわきで、しま もようが見える所＝露頭', 12.5, RED, b=True), [(-124, -48), (124, 80)], 4, z)
def weather(z=1.0):
    r = lambda x, c: path(f'M{x - 32},24 L{x - 30},-16 L{x - 6},-30 L{x + 26},-20 L{x + 34},24 Z', c)
    o = r(0, '#B8B0A2') + tx(0, 40, 'かたい岩石', 12) + arrow((44, 0), (72, 0)) + r(116, '#C8BFAE') + ''.join(path(d, c='#5A4A3A', w=1.4) for d in ('M108,-28 L114,-8 L106,6 L112,24', 'M130,-20 L122,0 L132,24', 'M88,-2 L104,4')) + tx(116, 40, 'ひびが入る', 12) + arrow((160, 0), (188, 0)) + ''.join(path(f'M{x},{y} l8,-6 l9,4 l-2,9 l-11,2 Z', '#CDBE9E') for x, y in ((200, 16), (216, 6), (222, 18), (238, 14), (208, 4), (252, 18))) + tx(230, 40, '土砂になる', 12)
    return fit(o + tx(116, -44, '温度の変化・水のはたらき（長い年月）', 12.5, ORG, b=True), [(-34, -52), (272, 46)], 4, z)
def fold(k='しゅう曲', z=1.0, arrows=True):
    """しゅう曲・断層（押す力）"""
    o = ''
    for i, c in enumerate(('#F1DCA0', '#C9CDD6', '#EBC4B8')):
        y = -24 + i * 18
        if k == 'しゅう曲': o += path(f'M-80,{y} C-50,{y - 34} -30,{y - 34} 0,{y} S50,{y + 34} 80,{y} L80,{y + 18} C50,{y + 52} 30,{y + 52} 0,{y + 18} S-50,{y - 16} -80,{y + 18} Z', c)
        else: o += pg([(-80, y + 6), (-6 + (y + 24) * .5, y + 6), (-6 + (y + 42) * .5, y + 24), (-80, y + 24)], c) + pg([(-4 + (y + 8) * .5, y - 14), (80, y - 14), (80, y + 4), (-4 + (y + 26) * .5, y + 4)], c)
    if k != 'しゅう曲': o += ln((-20, -46), (28, 48), RED, 2.6) + arrow((40, 14), (28, -12), RED) + arrow((-32, -14), (-20, 12), RED)
    if arrows: o += arrow((-124, 4), (-90, 4), ORG, 5, 10) + arrow((124, 4), (90, 4), ORG, 5, 10) + tx(-108, -14, '押す', 12, ORG) + tx(108, -14, '押す', 12, ORG)
    return fit(o + tx(0, 72, {'しゅう曲': '波のように曲がる＝しゅう曲', '断層': '割れて、ずれる＝断層'}[k], 13, RED, b=True), [(-128, -48), (128, 80)], 4, z)
ROCK = {'れき岩': '大きい粒(2mm以上)', '砂岩': '中くらいの粒', '泥岩': '見えない粒', '凝灰岩': '火山灰など', '石灰岩': '生物の死がい', 'チャート': '生物の死がい'}
def rocks(hl='', names='れき岩 砂岩 泥岩 凝灰岩 石灰岩 チャート', z=1.0, sub=None):
    o = ''; N = names.split()
    for i, n in enumerate(N):
        x = (i % 3) * 104; y = (i // 3) * 106; on = n in hl.split(); col = {'れき岩': '#E4E1D8', '砂岩': '#EFE0B4', '泥岩': '#D9C7BC', '凝灰岩': '#CFCBB8', '石灰岩': '#E9ECEF', 'チャート': '#D99A84'}[n]; random.seed(i)
        o += (f'<rect x="{x - 50}" y="{y - 34}" width="100" height="100" rx="8" fill="{FY}"/>' if on else '') + ci((x, y), 29, RED if on else INK, 2.6 if on else 1.3, col)
        if n == 'れき岩': o += ''.join(ell((x + a, y + b), c, d, fill='#B9B3A4') for a, b, c, d in ((-10, -11, 11, 8), (12, -8, 9, 10), (-8, 12, 12, 8), (14, 13, 8, 7)))
        if n == '砂岩': o += ''.join(ci((x + a, y + b), 3.4, '#6b5a2a', .9, '#D8C384') for a in range(-22, 24, 8) for b in range(-21, 24, 8) if a * a + b * b < 560)
        if n == '泥岩': o += ''.join(dt((x + random.uniform(-19, 19), y + random.uniform(-19, 19)), '#7A5A4A', .8) for _ in range(50))
        if n == '凝灰岩': o += ''.join(pg([(x + a, y + b), (x + a + 9, y + b + 3), (x + a + 3, y + b + 10)], '#8F8A72', w=1) for a, b in ((-20, -8), (-4, -20), (8, -8), (-10, 6), (7, 9)))
        if n == '石灰岩': o += ''.join(ci((x + a, y + b), r, '#777', 1.2) for a, b, r in ((-8, -7, 10), (-8, -7, 6), (-8, -7, 2.5), (11, 11, 8), (11, 11, 4)))
        o += tx(x, y + 42, n, 13.5, RED if on else INK, b=True) + tx(x, y + 57, (sub or ROCK)[n], 10.5, '#444')
    return fit(o, [(-50, -34), (min(3, len(N)) * 104 - 54, (len(N) - 1) // 3 * 106 + 66)], 4, z)
def acid(z=1.0):
    """石灰岩とチャートの見分け方"""
    o = ''
    for x, n, c, a, b in ((0, '石灰岩', '#E9ECEF', 'あわが出てとける', 'くぎで傷がつく'), (150, 'チャート', '#D99A84', '反応しない', 'くぎで傷がつかない')):
        o += path(f'M{x - 40},30 Q{x - 44},0 {x - 14},-4 Q{x + 30},-12 {x + 40},30 Z', c) + path(f'M{x - 5},-46 L{x + 5},-46 L{x + 2},-24 L{x - 2},-24 Z', '#CDE7F7') + dt((x, -17), BLU, 2.6) + tx(x, 16, n, 13.5, b=True) + tx(x, 46, a, 12, RED, b=True) + tx(x, 62, b, 12)
        if x == 0: o += ''.join(ci((x + p, q), r, BLU, 1.2, '#fff') for p, q, r in ((-12, -12, 4), (8, -14, 5), (18, -6, 3.5), (-22, -4, 3)))
    return fit(o + tx(75, -40, 'うすい塩酸を', 12, ORG) + tx(75, -25, 'かけると…', 12, ORG), [(-56, -48), (212, 68)], 4, z)
def rounds(z=1.0):
    """流水で角がとれる"""
    o = path('M-20,14 Q100,34 250,14 L250,44 L-20,44 Z', '#CDE7F7', '#7FB2D6') + pg([(0, 10), (10, -16), (32, -12), (40, 6), (24, 18)], '#B9B3A4') + pg([(98, 14), (102, -4), (118, -10), (132, 0), (130, 16), (112, 22)], '#B9B3A4') + ell((212, 12), 15, 11, fill='#B9B3A4') + arrow((52, 0), (84, 0)) + arrow((146, 4), (182, 4)) + tx(20, 58, '角ばっている', 12) + tx(212, 58, '丸くなった', 12.5, RED, b=True)
    return fit(o + tx(116, -30, '水に運ばれて、ぶつかり合う', 12.5, ORG, b=True), [(-22, -38), (252, 64)], 4, z)
ERA = [('古生代', '三葉虫・フズリナ', '#D9E6F4'), ('中生代', 'アンモナイト・恐竜', '#D5EDD5'), ('新生代', 'ビカリア・ナウマンゾウ', '#FBE3C5')]
def eras(hl='', z=1.0):
    o = ''
    for i, (n, f, c) in enumerate(ERA):
        on = n in hl; x = i * 122; o += pg([(x, 0), (x + 112, 0), (x + 120, 18), (x + 112, 36), (x, 36), (x + 8, 18)] if i else [(x, 0), (x + 112, 0), (x + 120, 18), (x + 112, 36), (x, 36)], FY if on else c, RED if on else INK, 2.6 if on else 1.2) + tx(x + 61, 18, n, 15, RED if on else INK, b=True)
        for j, s in enumerate(f.split('・')): o += tx(x + 60, 51 + j * 16, s, 12, RED if on else INK, b=on)
    return fit(o + tx(4, -12, '古い', 12, NAV, 'start') + tx(360, -12, '新しい（今）', 12, NAV, 'end') + arrow((40, -12), (276, -12), GRY, 1.6), [(0, -20), (366, 74)], 4, z)
def fossil(k='示相', z=1.0):
    """示相化石（環境）・示準化石（年代）"""
    a = ('示相化石', '何がわかる？ → 環境', 'サンゴ → あたたかく浅い海', 'シジミ → 湖や河口'); b = ('示準化石', '何がわかる？ → 年代', 'アンモナイト → 中生代', 'ビカリア → 新生代'); return vsf(a, b, 1 if k == '示相' else 2 if k == '示準' else 0)
def coral(z=1.0):
    o = path('M-110,-20 L110,-20 L110,40 L-110,40 Z', '#9FDCF0', '#5FA8CC') + path('M-110,28 Q0,16 110,30 L110,44 L-110,44 Z', '#EAD9A8') + ''.join(path(f'M{x},24 q-4,-18 -12,-22 M{x},24 q0,-20 2,-28 M{x},24 q6,-16 14,-18', c='#E0708A', w=4) for x in (-50, 10, 62)) + ci((84, -48), 13, ORG, 2, '#FFD257') + ''.join(ln(pol((84, -48), 17, a), pol((84, -48), 23, a), ORG, 2) for a in range(0, 360, 45))
    return fit(o + tx(-30, -36, 'サンゴ＝あたたかくて浅い海', 13, RED, b=True), [(-126, -74), (112, 44)], 4, z)
def live(z=1.0):
    """示準化石に向く生物：広い地域・短い時代"""
    o = ''
    for i, (n, w, h, on, c) in enumerate((('広い地域 × 短い時代', 116, 18, 1, FG), ('せまい地域 × 長い時代', 34, 66, 0, '#E6E6E6'))):
        x = i * 168; o += ln((x, 0), (x, 84)) + ln((x, 84), (x + 136, 84)) + f'<rect x="{x + 10}" y="{42 - h / 2}" width="{w}" height="{h}" fill="{c}" stroke="{RED if on else GRY}" stroke-width="{2.4 if on else 1.3}"/>' + tx(x + 68, 98, '地域の広さ →', 11, NAV) + tx(x + 66, -12, ('◎ ' if on else '× ') + n, 12, RED if on else INK, b=bool(on)) + tx(x + 4, 8, '時代', 11, NAV, 'start')
    return fit(o, [(-12, -20), (310, 104)], 4, z)
# ---------------- 火成岩
def igne(hl='', z=1.0, lab_=True):
    """火山岩（斑状組織）・深成岩（等粒状組織）。hl に 斑/石/等/火/深/状"""
    on = lambda k: k in hl.split(); a, b = (0, 0), (170, 0); o = ci(a, 46, INK, 1.6, '#D9DCE2'); random.seed(5)
    o += ''.join(dt((random.uniform(-32, 32), random.uniform(-32, 32)), '#667', .9) for _ in range(90)) + ''.join(pg([(x + p, y + q) for p, q in s], c, RED if on('斑') else INK, 2.2 if on('斑') else 1.1) for x, y, s, c in ((-20, -14, [(0, 0), (16, -4), (18, 8), (4, 12)], '#fff'), (10, -22, [(0, 0), (14, 6), (8, 18), (-4, 12)], '#3A3330'), (6, 12, [(0, 0), (20, -6), (24, 6), (6, 14)], '#fff'), (-26, 16, [(0, 0), (14, 2), (12, 12), (0, 10)], '#5A6B45')))
    o += '<clipPath id="igc"><circle cx="170" cy="0" r="46"/></clipPath><g clip-path="url(#igc)">' + ''.join(pg(s, c, RED if on('等') else INK, 1.8 if on('等') else 1.3) for s, c in (([(120, -50), (160, -50), (164, -18), (140, -4), (120, -10)], '#F2F4F6'), ([(160, -50), (200, -50), (196, -16), (164, -18)], '#F3E4D6'), ([(200, -50), (222, -50), (222, 4), (200, 8), (196, -16)], '#F2F4F6'), ([(120, -10), (140, -4), (148, 22), (120, 30)], '#F3E4D6'), ([(140, -4), (164, -18), (182, 0), (172, 20), (148, 22)], '#F2F4F6'), ([(164, -18), (196, -16), (200, 8), (182, 0)], '#3A3330'), ([(120, 30), (148, 22), (160, 50), (120, 50)], '#3A3330'), ([(148, 22), (172, 20), (190, 50), (160, 50)], '#F3E4D6'), ([(182, 0), (200, 8), (222, 4), (222, 50), (190, 50), (172, 20)], '#F2F4F6'))) + '</g>' + ci(b, 46, INK, 1.6)
    if lab_: o += lead_((-18, -14), (-58, -36), on('斑')) + lab(-78, -38, '斑晶', on('斑')) + lab(-78, -24, '大きい結晶', False, 10) + lead_((-30, 6), (-58, 18), on('石')) + lab(-78, 18, '石基', on('石')) + lab(-78, 32, '小さい粒', False, 10)
    o += lab(0, 60, '火山岩', on('火'), 13.5) + lab(0, 77, '斑状組織', on('状') or on('斑状'), 12.5) + lab(170, 60, '深成岩', on('深'), 13.5) + lab(170, 77, '等粒状組織', on('等'), 12.5)
    return fit(o, [(-104, -48), (218, 84)], 4, z)
def cool(hl='', z=1.0):
    """冷える場所と速さ"""
    o = path('M-120,0 L120,0 L120,96 L-120,96 Z', '#E5D3AE', 'none') + pg([(-60, 0), (-8, -42), (8, -42), (60, 0)], '#CDB07A') + path('M-5,-42 L-5,52 C-44,56 -44,90 0,92 C44,90 44,56 5,52 L5,-42 Z', '#E8604C', '#8E2A1C')
    for k, y, a, b in (('火', -26, '地表の近く → 急に冷える', '結晶が小さい（火山岩）'), ('深', 66, '地下の深い所 → ゆっくり冷える', '結晶が大きい（深成岩）')):
        on = k in hl; o += lead_((56 if k == '深' else 14, y + 4), (72, y + 4), on) + lab(76, y, a, on, 12.5, 'start') + lab(76, y + 17, b, on, 12.5, 'start')
    return fit(o, [(-90, -44), (282, 96)], 4, z)
def igtab(hl='', z=1.0, arrow_=True):
    """火成岩の分類表。hl＝赤くする言葉"""
    H = hl.split(); o = ''; W = 96; R = [('火山岩', ['玄武岩', '安山岩', '流紋岩']), ('深成岩', ['斑れい岩', '閃緑岩', '花こう岩'])]
    for j, (h, L) in enumerate(R):
        o += f'<rect x="-66" y="{j * 24}" width="66" height="24" fill="{FY if h in H else "#E3EAF5"}" stroke="#444"/>' + tx(-33, j * 24 + 12, h, 12.5, RED if h in H else INK, b=True)
        for i, n in enumerate(L): on = n in H; o += f'<rect x="{i * W}" y="{j * 24}" width="{W}" height="24" fill="{FY if on else "#fff"}" stroke="#444"/>' + tx(i * W + W / 2, j * 24 + 12, n, 13, RED if on else INK, b=on)
    o += path('M0,48 L288,48 L288,118 C230,112 180,106 150,96 S60,90 0,72 Z', '#FBF3DC') + path('M0,72 C60,90 120,86 150,96 S230,112 288,118 L288,124 L0,124 Z', '#77716A') + tx(190, 72, '無色鉱物（白っぽい）', 12.5, RED if '無' in H else INK, b=True) + tx(66, 106, '有色鉱物（黒っぽい）', 12.5, '#fff', b=True)
    o += tx(-33, 86, '鉱物の割合', 11.5)
    o += tx(24, 138, '黒っぽい', 13, RED if '黒' in H else INK, b=True) + arrow((56, 138), (226, 138), ORG, 2) + tx(262, 138, '白っぽい', 13, RED if '白' in H else INK, b=True) + (tx(24, 154, '小さい', 12.5, RED if '小' in H else INK) + tx(144, 154, 'マグマの粘り気', 12, NAV) + tx(262, 154, '大きい', 12.5, RED if '大' in H else INK) if arrow_ else '')
    return fit(o, [(-66, 0), (290, 160)], 4, z)
# ---------------- 地震
def quake(hl='', z=1.0):
    """震源・震央・震源域"""
    on = lambda k: k in hl.split(); o = path('M-110,0 L110,0 L110,110 L-110,110 Z', '#E5CFA8') + path('M-110,0 L-80,-24 L140,-24 L110,0 Z', '#B9D59B') + path('M110,0 L140,-24 L140,86 L110,110 Z', '#CDB488') + ''.join(ci((0, 66), r, '#fff', 1.4) for r in (20, 34, 42)) + f'<rect x="-30" y="56" width="60" height="20" fill="{FY if on("域") else "#F4E6C8"}" stroke="{RED if on("域") else INK}" stroke-width="{2.6 if on("域") else 1.2}"/>'
    X = lambda x, y, c: ln((x - 6, y - 6), (x + 6, y + 6), c, 3) + ln((x - 6, y + 6), (x + 6, y - 6), c, 3)
    o += ln((0, 58), (0, -6), RED if on('央') or on('真上') else NAV, 1.6, '4 3') + X(0, 66, RED if on('源') else BLU) + X(0, -11, RED if on('央') else NAV)
    o += lead_((8, -12), (52, -40), on('央')) + lab(58, -42, '震央（真上の地上）', on('央'), 12.5, 'start') + lead_((8, 66), (62, 66), on('源')) + lab(66, 66, '震源', on('源'), 12.5, 'start') + lead_((-30, 66), (-62, 88), on('域')) + lab(-66, 90, '震源域', on('域'), 12.5, 'end')
    return fit(o, [(-112, -50), (182, 110)], 4, z)
def seis(hl='', z=1.0, name=True, W=300, t=None):
    """地震計の記録：初期微動・主要動"""
    on = lambda k: k in hl.split(); random.seed(8); p = [(0, 0), (56, 0)]; x = 56
    while x < 126: x += 3; p.append((x, random.choice((-1, 1)) * random.uniform(1.5, 5)))
    s = 1
    while x < 272: x += 4; s = -s; p.append((x, s * (30 * math.exp(-(x - 150) ** 2 / 1500) + 7) * random.uniform(.75, 1.05)))
    o = f'<rect x="-6" y="-44" width="{W}" height="88" fill="#fff" stroke="#888"/>' + (f'<rect x="56" y="-43" width="70" height="86" fill="{FY}"/>' if on('初') or on('続') or on('P') else '') + (f'<rect x="126" y="-43" width="150" height="86" fill="{FO}"/>' if on('主') or on('S') else '') + pg(p, c='#B02418', w=1.5, close=False)
    for q, n, k in ((56, 'P波が届く', 'P'), (126, 'S波が届く', 'S')): o += ln((q, -44), (q, 58), RED if on(k) else GRY, 1.4, '4 3') + (lab(q, -54, n, on(k), 12) if name else '')
    o += arrow((90, 52), (126, 52), NAV, 1.4, 5) + arrow((92, 52), (56, 52), NAV, 1.4, 5) + arrow((190, 52), (126, 52), NAV, 1.4, 5) + ln((190, 52), (274, 52), NAV, 1.4)
    o += lab(91, 66, '初期微動', on('初'), 12.5) + lab(91, 81, '（小さいゆれ）', False, 10.5) + lab(204, 66, '主要動', on('主'), 12.5) + lab(204, 81, '（大きいゆれ）', False, 10.5)
    if on('続'): o += tx(91, 98, '↑この時間＝初期微動継続時間', 12.5, RED, b=True)
    return fit(o, [(-6, -60), (W - 6, 100 if on('続') else 86)], 4, z)
def graph(xr, yr, xt, yt, lines=(), marks=(), guide=(), xl='', yl='', W=250, H=170, z=1.0, fx=None, fy=None, grid=True, spans=(), sm=()):
    """グラフ。xr=(最小,最大), xt=目もりの値, lines=[(点の列, 色, 名前, 名前の点)], marks=[(x,y,文字,向き)], guide=[(x,y)] 赤い点線で軸へ, spans=[(x1,x2,y,文字)] 横の寸法線, sm=小さい目もり(dx,dy)"""
    X = lambda v: (v - xr[0]) / (xr[1] - xr[0]) * W; Y = lambda v: H - (v - yr[0]) / (yr[1] - yr[0]) * H; o = ''
    if sm:
        v = xr[0]
        while v <= xr[1] + 1e-9: o += ln((X(v), 0), (X(v), H), '#DDE4EC', .7); v += sm[0]
        v = yr[0]
        while v <= yr[1] + 1e-9: o += ln((0, Y(v)), (W, Y(v)), '#DDE4EC', .7); v += sm[1]
    for v in xt: o += (ln((X(v), 0), (X(v), H), '#B5C0CC', .9) if grid else '') + tx(X(v), H + 11, fx(v) if fx else f'{v:g}', 11.5)
    for v in yt: o += (ln((0, Y(v)), (W, Y(v)), '#B5C0CC', .9) if grid else '') + tx(-5, Y(v), fy(v) if fy else f'{v:g}', 11.5, a='end')
    o += ln((0, 0), (0, H), INK, 1.8) + ln((0, H), (W, H), INK, 1.8)
    for x, y in guide: o += ln((X(x), Y(y)), (X(x), H), RED, 1.8, '5 3') + ln((0, Y(y)), (X(x), Y(y)), RED, 1.8, '5 3')
    for L in lines:
        o += pg([(X(a), Y(b)) for a, b in L[0]], c=L[1], w=2.6, close=False)
        if len(L) > 2 and L[2]: o += tx(X(L[3][0]), Y(L[3][1]), L[2], 13, L[1], b=True, bg=True)
    for m in marks:
        o += dt((X(m[0]), Y(m[1])), RED, 4)
        if len(m) > 2 and m[2]: dx, dy, a = {'n': (0, -13, 'middle'), 's': (0, 14, 'middle'), 'e': (8, 0, 'start'), 'w': (-8, 0, 'end'), 'ne': (7, -10, 'start'), 'nw': (-7, -10, 'end'), 'se': (7, 11, 'start'), 'sw': (-7, 11, 'end')}[m[3] if len(m) > 3 else 'ne']; o += tx(X(m[0]) + dx, Y(m[1]) + dy, m[2], 12.5, RED, a, b=True)
    for a, b, y, s in spans: o += ln((X(a), Y(y)), (X(b), Y(y)), RED, 2.6) + ln((X(a), Y(y) - 5), (X(a), Y(y) + 5), RED, 2) + ln((X(b), Y(y) - 5), (X(b), Y(y) + 5), RED, 2) + tx((X(a) + X(b)) / 2, Y(y) - 12, s, 13, RED, b=True, bg=True)
    o += tx(W / 2, H + 28, xl, 12, NAV); ys = list(yl); mw = max([len(fy(v) if fy else f'{v:g}') for v in yt] or [1]) * 7 + 16
    if len(ys) > 13: o += tx(-mw + 10, -14, yl, 11.5, NAV, 'start')
    else: o += ''.join(tx(-mw, H / 2 + (i - (len(ys) - 1) / 2) * 13.5, c, 12, NAV) for i, c in enumerate(ys))
    return fit(o, [(-mw - 8, -8 if len(ys) <= 13 else -20), (W + 8, H + (34 if xl else 16))], 4, z)
def psg(P, S, T, D, z=1.0, **k):
    """P波・S波のグラフ。P・S＝秒速(km/s)、T＝横の最大、D＝縦の最大"""
    f = lambda v: [(0, 0), (min(T, D / v), min(D, T * v))]; a = f(P); b = f(S)
    return graph((0, T), (0, D), k.pop('xt', range(0, T + 1, 10)), k.pop('yt', range(0, D + 1, 40)), [(a, BLU, 'P波', (a[1][0] * .62, a[1][1] * .8)), (b, RED, 'S波', (b[1][0] * .86, b[1][1] * .72))], xl='地震が起きてからの時間(秒)', yl='震源からの距離', z=z, **k)
def race(t='P', z=1.0):
    """P波とS波の競走"""
    o = tx(0, 0, '震源', 13, a='end', b=True) + ln((8, 0), (8, 44), INK, 2)
    for y, n, l, c, s in ((8, 'P波', 220, BLU, '速い → 先に届く（小さいゆれ）'), (36, 'S波', 118, RED, 'おそい → 後から届く（大きいゆれ）')): o += arrow((12, y), (12 + l, y), c, 4 if (n[0] == t or t == 'PS') else 2.4, 9) + tx(18, y - 11, n, 13, c, 'start', b=True) + tx(48, y - 11, s, 11.5, INK, 'start', b=n[0] == t)
    return fit(o, [(-34, -16), (252, 46)], 5, z)
def ring(hl='', z=1.0):
    """ゆれの広がり：震央を中心に同心円"""
    o = ''.join(ci((0, 0), 24 * i, [RED, ORG, '#C9A400'][i - 1], 2, dash=None) + tx(24 * i * .72 + 8, -24 * i * .72 - 3, f'{10 * i}秒', 11.5, [RED, ORG, '#9A7D00'][i - 1], b=True, bg=True) for i in (1, 2, 3)) + tx(0, 0, '×', 18, RED, b=True) + tx(0, 14, '震央', 11.5)
    return fit(o + tx(0, 92, '中心が同じ円（同心円）→ 同じ速さで広がる', 12.5, RED, b=True), [(-128, -76), (128, 98)], 4, z)
def updown(k='隆起', z=1.0):
    o = ''; 
    for i, (n, d) in enumerate((('隆起', -1), ('沈降', 1))):
        x = i * 170; on = n == k; o += path(f'M{x - 60},30 L{x - 60},{14 + d * 12} L{x + 14},{14 + d * 12} L{x + 34},30 Z', '#D9C08E', RED if on else INK, 2.4 if on else 1.2) + path(f'M{x + (2 if d > 0 else 24)},{22 if d < 0 else 22} L{x + 70},22 L{x + 70},30 L{x + 34},30 Z', '#9FD0EC', '#5FA8CC') + arrow((x - 24, 6 if d < 0 else -20), (x - 24, -26 if d < 0 else 12), RED if on else GRY, 5, 9) + lab(x, 46, n + ('（もち上がる）' if d < 0 else '（しずむ）'), on, 13)
    return fit(o, [(-66, -30), (242, 54)], 4, z)
def terrace(k='海岸段丘', z=1.0):
    if k == 'リアス海岸':
        o = path('M-110,-46 L110,-46 L110,50 L-110,50 Z', '#9FD0EC', '#5FA8CC') + path('M-110,-46 L110,-46 L110,-14 L92,18 L84,-18 L62,-26 L48,26 L36,-16 L12,-24 L-2,30 L-14,-12 L-36,-26 L-52,22 L-62,-16 L-84,-22 L-98,20 L-110,-8 Z', '#B9D59B'); return fit(o + tx(60, 40, '海', 13) + tx(0, -38, '陸', 13) + tx(0, 66, 'のこぎりの歯のような海岸線（沈降してできる）', 12.5, RED, b=True), [(-136, -48), (136, 72)], 4, z)
    w = '海' if k == '海岸段丘' else '川'; o = path('M-110,40 L-60,40 L-52,22 L0,20 L8,0 L56,-2 L66,-22 L120,-24 L120,56 L-110,56 Z', '#D9C08E') + path('M-110,34 L-60,34 L-60,56 L-110,56 Z' if w == '海' else 'M-110,40 L-62,40 L-66,50 L-106,50 Z', '#9FD0EC', '#5FA8CC') + tx(-86, 26, w, 13) + arrow((96, 44), (96, -6), RED, 4, 8) + tx(76, 30, '隆起', 12.5, RED, b=True) + ''.join(tx(x, y, '平ら', 11, NAV) for x, y in ((-26, 10), (32, -12), (92, -34)))
    return fit(o + tx(4, 72, f'{w}ぞいの階段の形＝{k}', 13, RED, b=True), [(-112, -40), (122, 80)], 4, z)
def vsM(hl='', z=1.0): return vsf(('震度', 'その場所の「ゆれの大きさ」', '0〜7（10階級）', '場所によってちがう'), ('マグニチュード（M）', '地震そのものの「規模」', '1つの地震に1つの値', '場所が変わっても同じ'), 1 if '震' in hl else 2 if 'M' in hl else 0)
def plate(hl='', z=1.0, quake_=False):
    """プレートの断面。左＝大陸プレート（日本列島）、右＝海洋プレート"""
    on = lambda k: k in hl.split(); o = path('M-150,-6 L-100,-10 Q-70,-44 -46,-24 L-10,-4 L18,16 L-30,60 L-150,60 Z', '#A9BC8C', RED if on('陸') else INK, 2.8 if on('陸') else 1.3) + path('M160,-2 Q70,0 30,14 L-78,84 L-62,98 L46,34 Q80,20 160,20 Z', '#D3A989', RED if on('海') else INK, 2.8 if on('海') else 1.3) + path('M-12,-6 L160,-6 L160,-2 Q70,0 30,14 L18,16 Z', '#9FD0EC', '#5FA8CC', 1)
    o += arrow((128, 10), (84, 14), RED if on('動') else ORG, 3) + arrow((10, 38), (-30, 64), RED if on('動') else ORG, 3) + lab(-88, 24, '大陸プレート', on('陸')) + lab(112, 34, '海洋プレート', on('海')) + lab(-62, -50, '日本列島', on('日')) + lead_((24, 10), (30, -22), on('溝')) + lab(34, -28, '海溝', on('溝')) 
    if on('ひ'): o += arrow((-8, 6), (8, 22), RED, 2.6) + tx(-34, 4, '引きずられる', 11, RED, b=True)
    if quake_: o += ''.join(dt((22 - t * 11 + (t % 3) * 3, 18 + t * 7.2 + (t % 2) * 4), RED, 2.6) for t in range(9)) + ''.join(dt((x, y), RED, 2.4) for x, y in ((-60, -14), (-40, -10), (-84, -2), (-20, 2)))
    if on('山'): o += tx(-62, -64, '火山', 11.5, RED, b=True)
    return fit(o, [(-152, -68 if on('山') else -56), (162, 98)], 4, z)
def plate3(z=1.0, hl=1):
    """海溝の地震の3コマ"""
    o = ''
    for i, t in enumerate(('①海のプレートがしずむ', '②陸の先が引きずられる', '③はね返る → 地震')):
        x = i * 140; d = (0, 10, -8)[i]; o += path(f'M{x - 60},0 L{x - 20},0 Q{x},{d / 2:.0f} {x + 8},{10 + d} L{x - 26},40 L{x - 60},40 Z', '#A9BC8C') + path(f'M{x + 62},6 Q{x + 34},8 {x + 12},14 L{x - 44},54 L{x - 34},62 L{x + 20},28 Q{x + 40},20 {x + 62},18 Z', '#D3A989') + arrow((x + 54, 26), (x + 30, 28), ORG, 2.4, 6) + (arrow((x + 2, -12), (x + 2, 10), RED, 3, 7) if i == 1 else arrow((x + 2, 16), (x + 2, -18), RED, 3.6, 8) if i == 2 else '') + tx(x, 78, t, 12, RED if i == hl else INK, b=True)
    return fit(o, [(-66, -20), (346, 86)], 4, z)
def himal(z=1.0):
    o = path('M-120,20 L-50,18 L-36,2 L-26,-26 L-14,-10 L0,-46 L12,-16 L24,-30 L38,4 L50,18 L120,20 L120,44 L-120,44 Z', '#C9B48A') + arrow((-112, 32), (-60, 32), RED, 5, 9) + arrow((112, 32), (60, 32), RED, 5, 9) + tx(-84, 6, 'インド側', 12) + tx(86, 6, 'ユーラシア側', 12) + tx(0, 60, '大陸プレートどうしが ぶつかって、もり上がった', 12.5, RED, b=True)
    return fit(o, [(-140, -50), (140, 66)], 4, z)
def tsunami(z=1.0):
    o = path('M-120,40 L-20,40 L-4,28 L120,28 L120,60 L-120,60 Z', '#D3A989') + path('M-120,0 Q-80,0 -60,-2 T-10,-24 T40,0 L120,0 L120,28 L-4,28 L-20,40 L-120,40 Z', '#9FD0EC', '#5FA8CC') + arrow((-6, 26), (-6, -10), RED, 4, 8) + arrow((52, -14), (96, -14), BLU, 3) + arrow((-60, -14), (-100, -14), BLU, 3) + tx(0, 74, '海底が動く → 海水がもち上がる → 津波', 12.5, RED, b=True)
    return fit(o, [(-122, -30), (122, 80)], 4, z)
def hazard(z=1.0):
    o = f'<rect x="-90" y="-50" width="180" height="100" fill="#EEF5E6" stroke="{INK}"/>' + path('M-20,-40 C30,-50 60,-10 40,16 C16,44 -44,34 -50,0 C-52,-24 -40,-36 -20,-40 Z', '#F6B4A6', RED, 2) + tx(-4, 0, 'あぶない', 13, RED, b=True) + tx(-4, 16, '所', 13, RED, b=True) + pg([(64, -26), (76, -14), (52, -14)], GRN, GRN) + f'<rect x="56" y="-14" width="16" height="12" fill="{GRN}"/>' + tx(66, 8, 'ひなん', 11, GRN, b=True) + tx(66, 21, '場所', 11, GRN, b=True) + tx(0, 66, '被害の予測やひなん場所をかいた地図', 12.5, RED, b=True)
    return fit(o, [(-116, -52), (116, 72)], 4, z)
def onsen(z=1.0):
    o = ci((0, 74), 24, RED, 1.6, '#E8604C') + tx(0, 74, 'マグマ', 12, '#fff', b=True) + arrow((-12, 50), (-46, 18), RED, 3) + arrow((12, 50), (46, 18), RED, 3) + ell((-62, 4), 34, 11, fill='#9FD0EC') + ''.join(path(f'M{x},-10 q-6,-8 0,-15 q6,-7 0,-14', c=GRY, w=2) for x in (-76, -62, -48)) + tx(-62, 27, '温泉', 13, RED, b=True) + f'<rect x="38" y="-16" width="50" height="26" fill="#D9DEE5" stroke="{INK}"/>' + path('M72,-16 L74,-38 L84,-38 L86,-16 Z', '#D9DEE5') + tx(63, 27, '地熱発電', 13, RED, b=True)
    return fit(o + tx(0, 108, 'マグマの熱を利用', 12.5, NAV, b=True), [(-100, -42), (100, 114)], 4, z)
def japan4(z=1.0):
    o = pg([(-110, -60), (110, -60), (110, 60), (-110, 60)], '#EAF3FB', NAV) + path('M-16,-58 L-6,-14 L-24,12 L-70,20', c=RED, w=2.4) + path('M110,-34 L52,-24 L26,18 L-6,14', c=RED, w=2.4) + path('M26,18 L20,58 M-24,12 L-6,14 L-34,40 L-62,58', c=RED, w=2.4) + path('M22,-46 q18,0 14,14 q-12,8 -18,-2 Z M12,-26 L20,-8 L8,8 L-24,16 L-30,10 L0,0 L4,-24 Z M-34,18 l10,2 l-6,14 l-8,-4 Z', '#A9BC8C')
    for x, y, s in ((-66, -30, 'ユーラシア'), (72, -46, '北アメリカ'), (72, 16, '太平洋'), (-16, 48, 'フィリピン海')): o += tx(x, y, s, 11.5, b=True)
    return fit(o + tx(0, 74, '日本は4つのプレートが集まる所', 12.5, RED, b=True), [(-112, -62), (112, 80)], 4, z)
# ---------------- 計算・その他
def hajiki(k='速さ', z=1.0, w=('距離', '速さ', '時間')):
    """公式の三角（上＝かけ算の答え）。k＝求めるもの"""
    o = path('M0,-58 L74,58 L-74,58 Z', '#fff', INK, 1.8) + ln((-37, 0), (37, 0), INK, 1.8) + ln((0, 0), (0, 58), INK, 1.8)
    for (x, y), n in zip(((0, -18), (-30, 32), (30, 32)), w): on = n == k; o += (ci((x, y), 21, RED, 2.4, FY) if on else '') + tx(x, y, n, 13.5 if len(n) < 3 else 11.5, RED if on else INK, b=True)
    f = {w[0]: ('m', w[1], w[2]), w[1]: ('d', w[0], w[2]), w[2]: ('d', w[0], w[1])}[k]; o += tx(140, 0, k + ' ＝', 14, RED, 'end', b=True)
    o += tx(148, 0, f'{f[1]} × {f[2]}', 14, INK, 'start', b=True) if f[0] == 'm' else tx(168, -11, f[1], 14, b=True) + ln((146, 0), (190, 0), INK, 1.6) + tx(168, 12, f[2], 14, b=True)
    return fit(o + tx(0, 74, '求めるものを指でかくす', 11.5, ORG), [(-76, -60), (228 if f[0] == 'm' else 196, 80)], 4, z)
def diff2(a, b, dx, ta, tb, dt_, c=BLU, z=1.0):
    """2地点の差"""
    o = ln((0, 0), (220, 0), INK, 2) + dt((40, 0), c, 5) + dt((180, 0), c, 5) + tx(40, 18, a, 13, b=True) + tx(180, 18, b, 13, b=True) + tx(40, 36, ta + 'に到着', 11.5) + tx(180, 36, tb + 'に到着', 11.5) + arrow((46, -14), (176, -14), c, 3) + tx(110, -28, f'{dx} を {dt_} で進んだ', 13.5, RED, b=True)
    return fit(o + tx(-8, 0, '震源', 12, a='end'), [(-36, -38), (226, 44)], 4, z)
def numtr(s, hl=0, z=1.0):
    """値を順にならべる（空白区切り、\n で2段）"""
    L = s.split(' '); o = ln((-10, 0), (len(L) * 74 - 64, 0), INK, 2)
    for i, t in enumerate(L): on = i == hl; o += dt((i * 74, 0), RED if on else INK, 6 if on else 4) + ''.join(tx(i * 74, -30 + j * 16 if '\n' in t else -16, u, 13.5, RED if on else INK, b=on) for j, u in enumerate(t.split('\n')))
    return fit(o, [(-30, -40 if '\n' in s else -26), (len(L) * 74 - 44, 8)], 4, z)
def lay_(k, z=1.0): return fit(lay(0, 0, 60, 26, k) + tx(30, 42, k, 13, b=True), [(0, 0), (60, 48)], 4, z)
def d1tbl(R): return '<table class="tb">' + ''.join('<tr>' + ''.join(f'<{"th" if i == 0 or j == 0 else "td"}>{c}</{"th" if i == 0 or j == 0 else "td"}>' for j, c in enumerate(r)) + '</tr>' for i, r in enumerate(R)) + '</table>'
def shindo(z=1.0):
    o = ''.join(ci((0, 0), r, INK, 1, c) for r, c in ((92, '#D8E8F6'), (70, '#D5EDD5'), (46, '#FBE3C5'), (24, '#F2A08A'))) + tx(0, 0, '×', 16, RED, b=True) + ''.join(tx(r, 0, s, 12, b=True) for r, s in ((35, '5'), (58, '4'), (81, '3'))) + tx(0, 14, '震央 6', 11)
    return fit(o + tx(0, 106, '遠いほど、震度は小さい', 13, RED, b=True), [(-94, -94), (94, 112)], 4, z)
def tri3(z=1.0):
    o = path('M-20,0 L200,0 L200,100 L-20,100 Z', '#E5CFA8', 'none') + ln((-20, 0), (200, 0), INK, 2) + ln((0, 0), (0, 80), NAV, 1.6, '4 3') + ln((0, 80), (170, 0), RED, 3) + ln((0, -2), (170, -2), BLU, 3) + dt((0, 0), BLU, 5) + dt((0, 80), RED, 5) + dt((170, 0), INK, 5) + tx(0, -14, '震央', 13, BLU, b=True) + tx(2, 94, '震源', 13, RED, b=True) + tx(170, -14, 'B地点', 13, b=True) + tx(86, -14, '138kmより短い', 12.5, BLU, b=True) + tx(112, 56, '138km', 14, RED, b=True, bg=True)
    return fit(o, [(-24, -24), (204, 102)], 4, z)
def ridge(z=1.0):
    o = path('M-150,16 L-30,10 L-8,-14 L8,-14 L30,10 L150,16 L150,40 L-150,40 Z', '#D3A989') + path('M-6,-12 L6,-12 L16,62 L-16,62 Z', '#E8604C', '#8E2A1C') + arrow((-36, 26), (-100, 26), ORG, 4, 8) + arrow((36, 26), (100, 26), ORG, 4, 8) + tx(0, -26, '中央海嶺（ここで生まれる）', 13, RED, b=True) + tx(0, 74, 'マグマが上がる', 12)
    return fit(o, [(-152, -34), (152, 80)], 4, z)
MB = [('21', 86, 7), ('25', 159, 18), ('15', 67, 35), ('10', 98, 54), ('21', 161, 50), ('5', 75, 75), ('12', 37, 93), ('7', 113, 90), ('15', 142, 92), ('20', 6, 104), ('8', 74, 123), ('11', 118, 124), ('18', 147, 130), ('19', 100, 165), ('25', 10, 159)]
def mapB(n=20, A=False, z=1.0):
    o = f'<rect x="-14" y="-12" width="196" height="196" fill="#F4F8FC" stroke="{INK}"/>' + ell((87, 95), 42, 42, ORG, 2.6) + tx(56, 60, '10秒', 11.5, ORG, b=True, bg=True) + (ell((85, 92), 78, 79, RED, 2.6) + tx(26, 34, '20秒', 11.5, RED, b=True, bg=True) if n == 20 else '')
    for s, x, y in MB: o += dt((x, y), BLU, 2.6) + tx(x + 5, y, s, 11.5, a='start')
    for s, x, y in (('ア', 53, 57), ('イ', 85, 92), ('ウ', 25, 124)): o += tx(x, y, '×', 14, RED, b=True) + tx(x + 13, y, s, 12.5, RED if s == 'イ' and n == 20 else INK, b=True)
    if A: o += dt((119, 143), INK, 4.4) + tx(131, 147, 'A', 14, RED, b=True)
    return fit(o, [(-14, -12), (182, 184)], 4, z)
def threeS(z=1.0):
    o = ''
    for i, (n, x) in enumerate((('A', 26), ('B', 92), ('C', 60))):
        y = i * 38; random.seed(i); p = [(0, y)] + [(t, y + random.uniform(-2, 2)) for t in range(4, x, 4)] + [(t, y + (-1) ** (t // 5) * max(2, 14 * math.exp(-(t - x - 22) ** 2 / 700))) for t in range(x, 210, 5)]; on = n == 'B'
        o += pg(p, c='#B02418', w=1.4, close=False) + tx(-14, y, n, 14, RED if on else INK, b=True) + arrow((x, y + 21), (x, y + 7), BLU, 2.4, 5) + ln((0, y + 14), (x, y + 14), RED if on else ORG, 3)
    return fit(o + ln((0, -16), (0, 98), INK) + tx(0, 108, 'P波が届く', 11.5) + tx(130, 108, '赤い線＝初期微動継続時間', 12, RED, b=True), [(-28, -18), (212, 114)], 4, z)
class V:
    """数直線・テープ図"""
    @staticmethod
    def numline(lo, hi, stp, segs=(), pts=(), W=250, z=1.0, unit=''):
        X = lambda v: (v - lo) / (hi - lo) * W; o = ln((0, 0), (W, 0), INK, 2); v = lo; n = 0
        while v <= hi + 1e-9: o += ln((X(v), -4), (X(v), 4), INK, 1.4) + tx(X(v), 15, f'{v:g}{unit}', 11.5); v += stp
        for a, b, s in segs: o += f'<rect x="{X(a):.1f}" y="-7" width="{X(b) - X(a):.1f}" height="7" fill="{FY}" stroke="{ORG}"/>' + arrow((X(a), -18), (X(b), -18), RED, 1.6, 5) + arrow((X(b), -18), (X(a), -18), RED, 1.6, 5) + tx((X(a) + X(b)) / 2, -30, s, 14, RED, b=True)
        for a, s in pts: o += dt((X(a), 0), RED, 5) + tx(X(a), 32, s, 12, RED, b=True)
        return fit(o, [(-22, -40 if segs else -14), (W + 26, 38 if pts else 20)], 4, z)
    @staticmethod
    def tape(items, total='', w=280, z=1.0):
        """items=[(長さ, 文字, 色をつける)]"""
        s = sum(a for a, _, _ in items); x = 0; o = ''
        for a, t, on in items: q = a / s * w; o += f'<rect x="{x:.1f}" y="0" width="{q:.1f}" height="28" fill="{FY if on else "#EEF4FB"}" stroke="{RED if on else NAV}" stroke-width="{2 if on else 1.1}"/>' + tx(x + q / 2, 14, t, 12.5 if q > 28 else 10.5, RED if on else INK, b=bool(on)); x += q
        if total: o += arrow((w / 2, -12), (w, -12), NAV, 1.3, 5) + arrow((w / 2, -12), (0, -12), NAV, 1.3, 5) + tx(w / 2, -25, total, 13, NAV, b=True)
        return fit(o, [(-2, -34 if total else -2), (w + 2, 30)], 4, z)
# ================ 光
YL = '#D98A00'
def ray(P, c=YL, w=2.6, dash=None, heads=True):
    """折れ線の光。各区間のまん中に矢じり"""
    o = pg(P, c=c, w=w, dash=dash, close=False)
    if heads:
        for a, b in zip(P, P[1:]):
            if dist(a, b) > 16: m = add(a, mul(sub(b, a), .56)); u = norm(sub(b, a)); n = (-u[1], u[0]); t = add(m, mul(u, 6)); q = add(m, mul(u, -5)); o += pg([t, add(q, mul(n, 5)), add(q, mul(n, -5))], c, c, .5)
    return o
class Gr:
    """方眼。x・y はマスの数（y は上が＋）"""
    def __init__(s, x0, y0, x1, y1, u=17): s.b = (x0, y0, x1, y1); s.u = u; s.o = f'<rect x="{x0 * u}" y="{-y1 * u}" width="{(x1 - x0) * u}" height="{(y1 - y0) * u}" fill="#fff"/>' + ''.join(ln((x * u, -y0 * u), (x * u, -y1 * u), '#C9D3DE', .8) for x in range(x0, x1 + 1)) + ''.join(ln((x0 * u, -y * u), (x1 * u, -y * u), '#C9D3DE', .8) for y in range(y0, y1 + 1))
    def p(s, x, y): return (x * s.u, -y * s.u)
    def add(s, h): s.o += h; return s
    def ray(s, *P, **k): return s.add(ray([s.p(*q) for q in P], **k))
    def ln(s, a, b, c=INK, w=1.6, dash=None): return s.add(ln(s.p(*a), s.p(*b), c, w, dash))
    def dot(s, x, y, t='', d='ne', c=INK, r=4, b=True): return s.add(dt(s.p(x, y), c, r) + (nm(s.p(x, y), t, d, c, 13, 14, b) if t else ''))
    def tx(s, x, y, t, c=INK, size=12.5, bg=True): return s.add(tx(*s.p(x, y), t, size, c, b=True, bg=bg))
    def rect(s, x0, y0, x1, y1, f='#DCE8F2', c=INK): return s.add(f'<rect x="{x0 * s.u}" y="{-y1 * s.u}" width="{(x1 - x0) * s.u}" height="{(y1 - y0) * s.u}" fill="{f}" fill-opacity=".75" stroke="{c}"/>')
    def arw(s, x, y, dx, dy, t='', c=RED, w=3.4, d='e'): return s.add(arrow(s.p(x, y), s.p(x + dx, y + dy), c, w, 8) + dt(s.p(x, y), c, 4) + (nm(s.p(x + dx / 2, y + dy / 2), t, d, c, 12.5, 10 + 6 * len(t) if d in 'ew' else 13, True) if t else ''))
    def dim(s, a, b, t, off=12, c=NAV): return s.add(dim(s.p(*a), s.p(*b), t, off, c))
    def fig(s, z=1.0, pad=14): x0, y0, x1, y1 = s.b; return fit(s.o, [s.p(x0, y0), s.p(x1, y1)], pad, z)
def eye(p, r=1): return path(f'M{p[0] - 9},{p[1]} q9,-10 18,0 q-9,10 -18,0 Z', '#fff', INK, 1.4) + dt(p, INK, 3)
def refl(hl='', z=1.0):
    """反射：入射角＝反射角"""
    on = lambda k: k in hl.split(); o = f'<rect x="-100" y="0" width="200" height="12" fill="#B9D4E8" stroke="{INK}"/>' + tx(84, 22, '鏡', 12) + ln((0, 0), (0, -84), NAV, 1.3, '4 3') + rm((0, 0), (10, 0), (0, -10))
    o += arc((0, 0), 30, 90, 143, RED if on('入角') or on('等') else INK, 2.4, fill=FY, sector=True) + arc((0, 0), 30, 37, 90, RED if on('反角') or on('等') else INK, 2.4, fill=FB, sector=True) + ray([(-92, -69), (0, 0)], RED if on('入光') else YL, 3) + ray([(0, 0), (92, -69)], RED if on('反光') else YL, 3)
    o += lab(-94, -82, '入射光', on('入光'), 13) + lab(94, -82, '反射光', on('反光'), 13) + lab(-24, -50, '入射角', on('入角') or on('等'), 12) + lab(24, -50, '反射角', on('反角') or on('等'), 12) + tx(0, -92, '垂直な線', 11, NAV) + (tx(0, 38, '入射角 ＝ 反射角（いつも等しい）', 13, RED, b=True) if on('等') else '')
    return fit(o, [(-116, -98), (116, 44 if on('等') else 28)], 4, z)
def refr(k='in', hl='', z=1.0, lab2=('空気', 'ガラス・水'), cap_=True):
    """屈折。k：in＝空気→ガラス、out＝ガラス→空気、all＝全反射、st＝垂直"""
    on = lambda t: t in hl.split(); o = path('M-100,0 L100,0 L100,76 L-100,76 Z', '#CFE6F5', 'none') + ln((-100, 0), (100, 0), INK, 2) + ln((0, -76), (0, 76), NAV, 1.3, '4 3') + tx(-80, -66, lab2[0], 12) + tx(-74, 66, lab2[1], 12); R = lambda t: RED if on(t) else INK
    if k == 'in': a = pol((0, 0), 88, 143); b = pol((0, 0), 80, -65); o += arc((0, 0), 26, 90, 143, R('入'), 2.4, fill=FY, sector=True) + arc((0, 0), 30, 270, 295, R('屈'), 2.4, fill=FB, sector=True) + ln((0, 0), pol((0, 0), 84, -37), GRY, 1.3, '4 3') + ray([a, (0, 0), b], w=3) + lab(-28, -42, '入射角', on('入'), 12) + lab(30, 48 if 0 else 86, '', False) + lab(-26, 40, '屈折角', on('屈'), 12); c = '入射角 ＞ 屈折角（面から遠ざかる）'
    elif k == 'out': a = pol((0, 0), 80, 245); b = pol((0, 0), 88, 37); o += arc((0, 0), 30, 245, 270, R('入'), 2.4, fill=FY, sector=True) + arc((0, 0), 26, 37, 90, R('屈'), 2.4, fill=FB, sector=True) + ln((0, 0), pol((0, 0), 80, 65), GRY, 1.3, '4 3') + ray([a, (0, 0), b], w=3) + lab(30, 40, '入射角', on('入'), 12) + lab(30, -44, '屈折角', on('屈'), 12); c = '入射角 ＜ 屈折角（面に近づく）'
    elif k == 'all': a = pol((0, 0), 92, 212); b = pol((0, 0), 92, -32); o += ray([a, (0, 0), b], RED if on('全') else YL, 3) + arc((0, 0), 24, 212, 270, R('入'), 2.2, fill=FY, sector=True) + lab(-20, 44, '入射角', on('入'), 12) + tx(20, -30, '空気に出られない', 12, RED, 'start', b=True); c = '全部はね返る ＝ 全反射'
    else: o += ray([(0, -76), (0, 0), (0, 74)], w=3) + rm((0, 0), (10, 0), (0, -10)); c = '垂直に入る → まっすぐ進む（直進）'
    return fit(o + (tx(0, 94, c, 13, RED, b=True) if cap_ else ''), [(-108, -78), (112, 100 if cap_ else 78)], 4, z)
def slab(z=1.0, hl='', out=True):
    """直方体ガラスを通る光（入って曲がり、出て曲がる）"""
    on = lambda t: t in hl.split(); o = f'<rect x="-90" y="-30" width="190" height="60" fill="#CFE6F5" stroke="{INK}"/>' + ln((-20, -66), (-20, 14), NAV, 1.2, '4 3') + ln((8, -14), (8, 66), NAV, 1.2, '4 3') + ln((-20, -30), (76, 66), GRY, 1.3, '4 3') + ray([(-60, -70), (-20, -30), (8, 30)], w=3) + (ray([(8, 30), (46, 68)], RED if on('出') else YL, 3) if out else '')
    o += lab(-32, -58, 'A', on('A'), 13) + lab(-10, -6, 'B', on('B'), 13) + lab(-3, 12, 'C', on('C'), 13) + tx(-68, -60, '光', 12) + tx(72, 20, 'ガラス', 11.5)
    return fit(o + (tx(4, 84, '出る光は、入る光と平行', 13, RED, b=True) if on('出') else ''), [(-92, -74), (102, 90 if on('出') else 70)], 4, z)
def src(z=1.0):
    o = ci((0, 0), 17, ORG, 2, '#FFD257') + ''.join(ray([pol((0, 0), 22, a), pol((0, 0), 58, a)], w=2) for a in range(0, 360, 45)) + tx(0, 76, '自分で光を出す物 ＝ 光源', 13, RED, b=True) + tx(100, -12, '太陽', 12.5) + tx(100, 6, '電灯', 12.5)
    return fit(o, [(-84, -60), (122, 82)], 4, z)
def straight(z=1.0): return fit(f'<rect x="-96" y="-12" width="26" height="24" fill="#555"/>' + ray([(-68, 0), (110, 0)], w=4) + tx(-83, 26, '光源装置', 11.5) + tx(20, -20, 'まっすぐ', 14, RED, b=True), [(-112, -28), (114, 32)], 4, z)
def seeobj(hl=0, z=1.0):
    o = ci((-86, -40), 13, ORG, 2, '#FFD257') + tx(-86, -64, '電灯（光源）', 12, b=True) + path('M-20,14 L-20,56 M12,34 L12,56 M-20,34 L12,34', c='#7A5A30', w=5) + tx(-4, 70, '椅子', 12.5, b=True) + eye((100, -24)) + tx(100, -42, '目', 12.5, b=True) + ray([(-74, -34), (-12, 22), (90, -20)], RED, 3) + tx(28, -22, '①', 1, '#fff')
    return fit(o + tx(-52, 8, '①当たる', 11.5, RED, b=True, bg=True) + tx(46, 14, '②はね返る', 11.5, RED, b=True, bg=True), [(-124, -72), (122, 76)], 4, z)
def ranhan(z=1.0):
    o = path('M-100,14 q12,-18 25,0 q12,12 25,-2 q14,-14 25,2 q12,14 25,0 q14,-16 25,0 q12,10 25,-2 q14,-12 25,2 q12,8 25,0 L100,34 L-100,34 Z', '#D9CDB8') + ''.join(ray([(x - 34, -56), (x, y), (x + d, -52)], w=2.2) for x, y, d in ((-62, 5, -10), (-8, 6, 40), (40, 6, 8), (74, 6, 34)))
    return fit(o + tx(0, 52, 'でこぼこで、いろいろな向きに反射 ＝ 乱反射', 13, RED, b=True), [(-128, -60), (128, 58)], 4, z)
def mirimg(z=1.0):
    g = Gr(-6, -4, 6, 4, 15); g.rect(-.18, -4, .18, 4).dot(-4, -2, '物体', 's').dot(4, -2, '像', 's', RED).ln((-4, -2), (4, -2), NAV, 1.2, '4 3'); g.add(eye(g.p(-4, 2))); g.ray((-4, -2), (0, 0), (-4, 2)).ln((0, 0), (4, -2), RED, 1.8, '5 3').tx(-2, -2.7, '4マス', NAV, 11.5).tx(2, -2.7, '4マス', NAV, 11.5).tx(0, 4.6, '鏡', INK, 12.5)
    return g.fig(z, 18)
def lens(f, a, h, z=1.0, u=13, img=True, rays='12', W=None, sc=False, xr=None):
    """凸レンズの作図。f＝焦点距離、a＝物体の距離、h＝高さ（マス）"""
    v = None if a == f else 1 / (1 / f - 1 / a); H = None if v is None else -h * v / a; L = max(a, -v if v and v < 0 else 0, f) + 2; R = max(f + 2, (v if v and v > 0 else f * 2) + 2); top = max(h, H or 0, 3) + 1; bot = min(-3, H or 0) - 1
    if v and v < 0: R = f + 3
    L, R, top, bot = math.ceil(L), math.ceil(R), math.ceil(top), math.floor(bot); g = Gr(-L, bot, R, top, u); g.ln((-L, 0), (R, 0), INK, 1.4)
    g.add(path('M{0},{1} Q{2},0 {0},{3} Q{4},0 {0},{1} Z'.format(0, -top * u + 3, 14, -bot * u - 3, -14), '#BFE0F5', INK, 1.3)).dot(-f, 0, '焦点', 's', NAV, 3.4).dot(f, 0, '焦点', 's' if not (v and v > 0) else 'n', NAV, 3.4)
    g.add(arrow(g.p(-a, 0), g.p(-a, h), INK, 3, 7)).tx(-a, h + .9, '物体', INK, 12)
    cut = lambda m, y0, xe: (xe, y0 + m * xe) if bot <= y0 + m * xe <= top else ((bot if m < 0 else top) - y0) / m if 0 else (((bot if m < 0 else top) - y0) / m, bot if m < 0 else top)
    xe = R if (v is None or v < 0) else min(R, v + 1.6)
    if '1' in rays: m = -h / f; e = cut(m, h, xe); g.ray((-a, h), (0, h), e, c=BLU)
    if '2' in rays: m = -h / a; e = cut(m, 0, xe); g.ray((-a, h), e, c=ORG)
    if '3' in rays and a > f: y = -h * f / (a - f); g.ray((-a, h), (0, y), (xe, y), c=GRN)
    if img and v is not None:
        if v < 0: g.ln((0, h), (v, H), BLU, 1.6, '4 3').ln((-a, h), (v, H), ORG, 1.6, '4 3')
        g.add(arrow(g.p(v, 0), g.p(v, H), RED, 3.6, 8)).tx(v, H + (.9 if H > 0 else -.9), '像（虚像）' if v < 0 else '像（実像）', RED, 12.5)
    return g.fig(z, 12)
def lensray(kind, h=3, f=3, z=1.0, after=True):
    """1本の光だけ。kind：平行・中心・焦点・軸"""
    g = Gr(-6, -5, 6, 5, 14); g.ln((-6, 0), (6, 0), INK, 1.4).add(path('M0,-66 Q15,0 0,66 Q-15,0 0,-66 Z', '#BFE0F5', INK, 1.3)).dot(-f, 0, '焦点', 's' if h > 0 else 'n', NAV, 3.4).dot(f, 0, '焦点', 's' if h < 0 else 'n', NAV, 3.4); c = lambda P: g.ray(*P, c=RED, w=3.2) if after else None
    if kind == '平行': g.ray((-6, h), (0, h)); s = -h / f; x = min(6, (abs(h) + 5) / abs(s)); c([(0, h), (x, h + s * x)])
    if kind == '中心': g.ray((-6, 4.8), (0, 0)); c([(0, 0), (6, -4.8)])
    if kind == '焦点': x0 = -6 if abs(h) <= 5 * f / 3 and abs(h / f * 3) <= 5 else -6; g.ray((x0, -h * (abs(x0) - f) / f), (0, h)); c([(0, h), (6, h)])
    if kind == '軸': g.ray((-6, 0), (0, 0)); c([(0, 0), (6, 0)])
    return g.fig(z, 6)
def focus(hl='', z=1.0):
    on = lambda k: k in hl.split(); o = path('M0,-56 Q18,0 0,56 Q-18,0 0,-56 Z', '#BFE0F5', INK, 1.4) + ln((-90, 0), (150, 0), INK, 1.2) + ''.join(ray([(-90, y), (0, y), (140, y - y * 140 / 90)], w=2.2) for y in (-36, -18, 18, 36)) + dt((90, 0), RED, 5) + lab(92, 36, '焦点', on('点'), 13.5) + lead_((90, 5), (91, 27), on('点')) + dim((0, 0), (90, 0), '焦点距離', 68, RED if on('距') else NAV, 13) + tx(-62, -52, '光軸に平行な光', 12)
    return fit(o, [(-112, -60), (154, 78)], 4, z)
def prism(z=1.0):
    o = pg([(0, -44), (44, 34), (-44, 34)], '#DDEBF6', INK, 1.6) + ln((-104, 20), (-20, -8), '#999', 4) + tx(-90, 34, '白色光', 12.5) + ''.join(ln((18, -12 + i), (112, 0 + i * 9), c, 3.2) for i, c in enumerate(('#D22', '#E80', '#DB0', '#2A2', '#27C', '#63B'))) + tx(130, 0, '赤', 12, '#D22', b=True) + tx(130, 46, '紫', 12, '#63B', b=True)
    return fit(o + tx(8, 62, '色によって、曲がる角度がちがう', 13, RED, b=True), [(-114, -46), (138, 68)], 4, z)
def whitel(z=1.0):
    o = ''.join(ci(pol((0, 0), 17, a), 26, c, 1.2, c, op=.45) for a, c in ((90, '#E33'), (210, '#3B3'), (330, '#33E'))) + ci((0, 0), 9, 'none', 0, '#fff') + tx(0, 62, 'いろいろな色がまざる → 白', 13, RED, b=True)
    return fit(o, [(-90, -46), (90, 68)], 4, z)
def halfg(z=1.0, k='ア'):
    """半円形ガラス→空気"""
    o = path('M-60,0 L60,0 A60,60 0 0,1 -60,0 Z', '#CFE6F5', INK, 1.5) + ln((0, -70), (0, 56), NAV, 1.2, '4 3') + ray([(62, 62), (0, 0)], w=3)
    for n, a in (('ア', 160), ('イ', 135), ('ウ', 103), ('エ', 65)): q = pol((0, 0), 62, a); on = n == k; o += arrow((0, 0), q, RED if on else GRY, 3.4 if on else 1.8) + tx(*pol((0, 0), 76, a), n, 14, RED if on else INK, b=True)
    return fit(o + tx(-48, 66, 'ガラス', 11.5) + tx(82, -30, '空気', 11.5) + tx(0, 88, '面に近づくように曲がる（イがまっすぐ）', 12.5, RED, b=True), [(-122, -86), (122, 94)], 4, z)
def fullmir(z=1.0, hl=''):
    """全身を映す鏡：1マス8cm、身長160cm、目の高さ144cm"""
    u = 10; Y = lambda c: -c / 8 * u; o = f'<rect x="-2" y="{Y(152)}" width="4" height="{Y(72) - Y(152)}" fill="#6FA8D6" stroke="{INK}"/>' + ln((-70, 0), (74, 0), INK, 2)
    for x, c, d in ((-50, INK, None), (50, GRY, '4 3')): o += ci((x, Y(150)), 9, c, 1.6, '#fff', d) + ln((x, Y(142)), (x, Y(60)), c, 2.4, d) + ln((x, Y(60)), (x - 8, 0), c, 2.4, d) + ln((x, Y(60)), (x + 8, 0), c, 2.4, d)
    e = (-44, Y(144)); o += dt(e, RED, 3.4) + ray([(-50, Y(160)), (0, Y(152)), e], BLU, 2) + ray([(-50, 0), (0, Y(72)), e], ORG, 2.2) + ln((0, Y(72)), (50, 0), ORG, 1.4, '4 3') + ln((0, Y(152)), (50, Y(160)), BLU, 1.4, '4 3')
    o += dim((8, Y(152)), (8, Y(72)), '80cm', -14, RED, 13) + dim((8, Y(72)), (8, 0), '72cm', -14, NAV, 13) + dim((-60, Y(160)), (-60, 0), '160cm', 14, NAV, 12) + tx(0, -214, '鏡', 12.5) + tx(50, -222, '像', 12.5)
    return fit(o, [(-104, -226), (76, 6)], 4, z)
def pmir(z=1.0):
    """目→P→像の点C"""
    g = Gr(-6, 0, 6, 11, 14); g.rect(-.15, 0, .15, 11).dot(0, 6, 'P', 'nw', RED); g.add(eye(g.p(-5, 10))); g.tx(-5, 10.9, '目', INK, 12)
    for n, y in (('A', 9), ('B', 6), ('C', 2), ('D', .4 if 0 else 1)): 
        if n != 'D': g.dot(5, y, n, 'e', RED if n == 'C' else INK)
    g.ray((-5, 10), (0, 6), (5, 2), c=RED).tx(0, 11.8, '鏡', INK, 12); return g.fig(z, 20)
# ================ 音
def wave(L, z=1.0, w=92, h=30, tcap=True):
    """波形。L=[(名前, 振幅(1＝1目もり), 回数, 赤くする?, 下の文)…]"""
    o = ''
    for i, t in enumerate(L):
        n, a, c, on = t[:4]; x0 = i * (w + 22); o += (f'<rect x="{x0 - 6}" y="{-h - 26}" width="{w + 12}" height="{2 * h + 50}" rx="7" fill="{FY}"/>' if on else '') + f'<rect x="{x0}" y="{-h}" width="{w}" height="{2 * h}" fill="#fff" stroke="{INK}"/>' + ln((x0, 0), (x0 + w, 0), INK, 1.2) + ''.join(ln((x0 + w * k / 4, -h), (x0 + w * k / 4, h), '#AAB6C4', .9, '3 2') for k in (1, 2, 3)) + ''.join(ln((x0, s * h / 2), (x0 + w, s * h / 2), '#AAB6C4', .9, '3 2') for s in (-1, 1))
        o += pg([(x0 + w * k / 80, -h / 2 * a * math.sin(2 * math.pi * c * k / 80)) for k in range(81)], c=RED if on else BLU, w=2.4, close=False) + tx(x0 + w / 2, -h - 14, n, 13.5, RED if on else INK, b=True) + (tx(x0 + w / 2, h + 13, t[4], 11.5, RED if on else INK) if len(t) > 4 else '')
    return fit(o, [(-6, -h - 26), (len(L) * (w + 22) - 16, h + 22)], 4, z)
def wavep(hl='', z=1.0):
    """波形の読み方：振幅・1回の振動"""
    on = lambda k: k in hl.split(); w = 200; o = f'<rect x="0" y="-44" width="{w}" height="88" fill="#fff" stroke="{INK}"/>' + ln((0, 0), (w, 0), INK, 1.4) + pg([(w * k / 100, -28 * math.sin(4 * math.pi * k / 100)) for k in range(101)], c=BLU, w=2.6, close=False) + arrow((25, -14), (25, -28), RED if on('幅') else NAV, 2.4, 5) + arrow((25, -14), (25, 0), RED if on('幅') else NAV, 2.4, 5) + lab(44, -12, '振幅', on('幅'), 13)
    o += arrow((75, -37), (25, -37), RED if on('数') else NAV, 1.8, 5) + arrow((75, -37), (125, -37), RED if on('数') else NAV, 1.8, 5) + lab(160, -36, '1回の振動', on('数'), 12.5)
    return fit(o + lab(52, 60, '振幅が大きい → 音が大きい', on('幅'), 12) + lab(52, 78, '振動数が多い → 音が高い', on('数'), 12), [(-40, -48), (206, 86)], 4, z)
def onsa(z=1.0, t='音源がふるえる → 空気がふるえる → 耳へ'):
    o = path('M-92,-40 L-92,-4 Q-92,10 -80,10 Q-68,10 -68,-4 L-68,-40', c='#667', w=5) + ln((-80, 10), (-80, 36), '#667', 5) + ''.join(arc((-80, -16), r, -32, 32, YL if 0 else BLU, 2.2) for r in (34, 50, 66, 82, 98, 114)) + path('M70,-34 q22,0 20,22 q-2,12 -12,18 q-4,14 -14,12', c=INK, w=2.4) + tx(76, 36, '耳', 12.5) + tx(-80, 50, '音源', 13, b=True)
    return fit(o + tx(-4, 70, t, 13, RED, b=True), [(-140, -46), (134, 76)], 4, z)
def vac(z=1.0):
    o = ''
    for x, n, c, s in ((0, '空気がある', '#DCEBF7', '聞こえる'), (140, '空気をぬく', '#fff', '聞こえない')): o += f'<rect x="{x - 44}" y="-40" width="88" height="72" rx="8" fill="{c}" stroke="{INK}" stroke-width="1.6"/><rect x="{x - 12}" y="4" width="24" height="18" fill="#C9A34E" stroke="{INK}"/>' + (''.join(arc((x, 10), r, 30, 150, BLU, 2) for r in (18, 28, 38)) if x == 0 else tx(x, -14, '×', 22, RED, b=True)) + tx(x, -52, n, 13, b=True) + tx(x, 46, s, 13, RED, b=True) + tx(x, 13, 'ブザー', 8.5)
    return fit(o + tx(70, 66, '音を伝えていたのは「空気」', 13, RED, b=True), [(-46, -60), (186, 72)], 4, z)
def onsa2(z=1.0):
    o = ''
    for x, n in ((0, 'A'), (150, 'B')): o += path(f'M{x - 10},-44 L{x - 10},-6 Q{x - 10},4 {x},4 Q{x + 10},4 {x + 10},-6 L{x + 10},-44', c='#667', w=4.5) + ln((x, 4), (x, 20), '#667', 4.5) + f'<rect x="{x - 24}" y="20" width="48" height="16" fill="#D9C08E" stroke="{INK}"/>' + tx(x, -58, n, 14, b=True)
    o += ''.join(arc((0, -20), r, -24, 24, BLU, 2) for r in (40, 58, 76, 94, 112)) + tx(75, 32, '空気のふるえ', 12, BLU, b=True) + tx(0, 52, '指で止める', 12) + tx(150, 52, 'まだふるえている', 12.5, RED, b=True)
    return fit(o, [(-34, -64), (204, 58)], 4, z)
def speed2(z=1.0):
    o = tx(0, 0, '花火', 13, a='end', b=True) + ln((8, -14), (8, 40), INK, 2) + arrow((12, 0), (232, 0), YL, 5, 9) + arrow((12, 30), (92, 30), BLU, 4, 9) + tx(20, -14, '光：1秒に約30万km（一しゅん）', 12, YL, 'start', b=True) + tx(100, 30, '音：1秒に約340m', 12, BLU, 'start', b=True)
    return fit(o, [(-34, -22), (240, 40)], 4, z)
def koto(hl='短', z=1.0, w=('弦A（長い）', '弦B（短い）')):
    o = ''
    for i, (n, L, s) in enumerate(((w[0], 200, '振動数が少ない → 低い'), (w[1], 100, '振動数が多い → 高い'))): y = i * 62; on = i == 1; o += ln((0, y), (220, y), '#888', 1.4) + path(f'M0,{y} Q{L / 2},{y - 22} {L},{y} Q{L / 2},{y + 22} 0,{y} Z', FY, RED if on else BLU, 2) + pg([(L, y - 2), (L - 7, y + 14), (L + 7, y + 14)], '#D9C08E') + tx(L / 2, y, n, 12.5, RED if on else INK, b=True) + tx(110, y + 27, s, 12, RED if on else INK, b=on)
    return fit(o, [(-4, -14), (226, 98)], 4, z)
def wall(z=1.0):
    o = f'<rect x="150" y="-34" width="14" height="70" fill="#B9A68A" stroke="{INK}"/>' + ell((0, 0), 12, 20, fill='#E8604C') + tx(0, 36, 'たいこ', 12) + tx(158, 48, '壁', 12) + arrow((18, -10), (146, -10), BLU, 3) + arrow((146, 10), (18, 10), ORG, 3) + tx(82, -22, '行き 0.25秒', 12.5, BLU, b=True) + tx(82, 24, '帰り 0.25秒', 12.5, ORG, b=True)
    return fit(o, [(-22, -38), (170, 54)], 4, z)
# ================ 力
def f3(hl='', z=1.0):
    """力の3つのはたらき"""
    o = ''
    for i, (k, t) in enumerate((('動', '運動のようすを変える'), ('形', '形を変える'), ('支', '支える'))):
        x = i * 116; on = k in hl; o += f'<rect x="{x - 54}" y="-40" width="108" height="94" rx="8" fill="{FY if on else "#fff"}" stroke="{RED if on else GRY}" stroke-width="{2.4 if on else 1.2}"/>'
        o += (ci((x + 6, 0), 14, INK, 1.4, '#F6C9A0') + arrow((x - 40, 0), (x - 10, 0), RED, 4, 8) + arrow((x + 24, 0), (x + 44, 0), GRY, 2)) if i == 0 else (ell((x, 0), 22, 11, fill='#F6C9A0') + arrow((x, -34), (x, -13), RED, 4, 8) + arrow((x, 32), (x, 13), RED, 4, 8)) if i == 1 else (ci((x, -12), 13, INK, 1.4, '#F6C9A0') + path(f'M{x - 26},4 q26,8 52,0', c='#B98A60', w=6) + arrow((x, 34), (x, 12), RED, 4, 8))
        o += tx(x, 45, t, 10 if i == 0 else 12, RED if on else INK, b=True)
    return fit(o, [(-54, -40), (286, 54)], 4, z)
def farrow(hl='', z=1.0):
    """力の矢印の3要素"""
    on = lambda k: k in hl.split(); o = f'<rect x="-6" y="-30" width="70" height="60" fill="#E9EEF3" stroke="{INK}"/>' + arrow((0, 0), (130, 0), ORG, 5, 11) + dt((0, 0), RED if on('点') else INK, 6) + lab(-10, 42, '作用点', on('点'), 13) + lab(-10, 58, '（力がはたらく点）', False, 10.5) + dim((0, 0), (130, 0), '長さ＝力の大きさ', -24, RED if on('大') else NAV, 13) + lab(146, 18, '力の向き', on('向'), 13)
    return fit(o, [(-64, -36), (178, 64)], 4, z)
def gravity(z=1.0):
    o = ci((0, 0), 46, NAV, 1.8, '#BFE0F5') + path('M-20,-26 q16,-10 26,4 q-4,18 -20,14 Z M6,10 q18,-4 16,14 q-14,8 -18,-4 Z', '#A9CF8E', 'none') + ''.join(ci(pol((0, 0), 72, a), 7, INK, 1.2, '#E8604C') + arrow(pol((0, 0), 64, a), pol((0, 0), 30, a), RED, 3, 7) for a in (90, 210, 330)) + dt((0, 0), INK, 3) + tx(0, 14, '中心', 11)
    return fit(o + tx(0, 96 if 0 else 66, '地球の中心に向かって引かれる力 ＝ 重力', 12.5, RED, b=True), [(-126, -82), (126, 74)], 4, z)
def newton(g, z=1.0):
    """質量→重さ：100gごとに1N"""
    n = g / 100; k = math.ceil(n - 1e-9); o = ''; x = 0
    for i in range(k): f = min(1, n - i); w = 42 * max(f, .72) if f < 1 else 42; o += f'<rect x="{x:.1f}" y="0" width="{w:.1f}" height="28" fill="{FY}" stroke="{ORG}"/>' + tx(x + w / 2, 14, f'{100 * f:g}g', 11.5) + tx(x + w / 2, 40, f'{f:g}N', 12, RED, b=True); x += w + 6
    x -= 6; return fit(o + tx(x / 2, -14, '100gごとに 1N', 12.5, NAV, b=True) + tx(x / 2, 60, f'{g:g}g ＝ {n:g}N', 14, RED, b=True), [(min(-4, x / 2 - 56), -22), (max(x + 4, x / 2 + 56), 68)], 4, z)
def tsuri(k='', z=1.0):
    """つり合う条件"""
    o = ''
    for i, t in enumerate(('大きさが等しい', '向きが逆', '一直線上')):
        y = i * 34; on = str(i + 1) in k; o += f'<rect x="-26" y="{y - 13}" width="46" height="26" fill="#E9EEF3" stroke="{INK}"/>' + arrow((-26, y), (-70, y), RED if on else NAV, 3.4) + arrow((20, y), (64, y), RED if on else NAV, 3.4) + tx(76, y, f'{"①②③"[i]}{t}', 13, RED if on else INK, 'start', b=on)
    return fit(o, [(-74, -16), (182, 82)], 4, z)
def boxf(F, z=1.0, W=64, H=44, ground=True, obj='', lift=0):
    """箱にはたらく力。F=[(向き l r u d, 長さ, 名前, 赤?)]"""
    o = (ln((-110, H / 2), (110, H / 2), INK, 2.4) + ''.join(ln((x, H / 2), (x - 8, H / 2 + 8), GRY, 1) for x in range(-96, 112, 14)) if ground else '') + f'<rect x="{-W / 2}" y="{-H / 2}" width="{W}" height="{H}" fill="#E9EEF3" stroke="{INK}" stroke-width="1.6"/>' + tx(-W / 4 if obj else 0, -H / 2 + 11, obj, 12)
    for d, L, n, on in F:
        c = RED if on else NAV; s, e = {'l': ((-W / 2 + 6, H / 2 - 4), (-W / 2 + 6 - L, H / 2 - 4)), 'r': ((W / 2, 4), (W / 2 + L, 4)), 'u': ((7, H / 2 if ground else -H / 2), (7, (H / 2 if ground else -H / 2) - L)), 'd': ((-3, 0), (-3, L))}[d]
        o += arrow(s, e, c, 3.6, 8) + dt(s, c, 4) + {'l': lambda: tx(e[0] - 4, e[1] - 13, n, 12.5, c, 'middle', b=True, bg=True), 'r': lambda: tx(e[0] + 2, e[1] - 13, n, 12.5, c, 'middle', b=True, bg=True), 'u': lambda: tx(e[0] + 9, e[1] + 6, n, 12.5, c, 'start', b=True), 'd': lambda: tx(e[0] + 9, e[1] - 4, n, 12.5, c, 'start', b=True)}[d]()
    m = max([L for d, L, _, _ in F if d in 'ud'] + [20]); return fit(o, [(-124, -max(H / 2, (max([L for d, L, _, _ in F if d == 'u'] + [0]) - (H / 2 if ground else -H / 2))) - 8), (124, max([L for d, L, _, _ in F if d == 'd'] + [H / 2 + 8]) + 8)], 4, z)
def spr(x, y0, y1, n=7, c='#556'):
    s = (y1 - y0 - 12) / (n * 2); return pg([(x, y0), (x, y0 + 6)] + [(x + (9 if k % 2 else -9), y0 + 6 + s * (k + .5)) for k in range(n * 2)] + [(x, y1 - 6), (x, y1)], c=c, w=1.9, close=False)
def bane(L, z=1.0, base=40, k=1.0):
    """ばねをならべる。L=[(のび(px), 上の文, 下の文, 赤?)]"""
    o = ln((-26, 0), (len(L) * 74 - 40, 0), INK, 4); m = max(a for a, *_ in L)
    for i, (a, t, s, on) in enumerate(L): x = i * 74; o += spr(x, 0, base + a) + (f'<rect x="{x - 11}" y="{base + a}" width="22" height="18" fill="{FY if on else "#D9DEE5"}" stroke="{RED if on else INK}"/>' if a else '') + tx(x, base + a + (30 if a else 12), t, 12, RED if on else INK, b=on) + (dim((x + 12, base), (x + 12, base + a), s, -14, RED if on else NAV, 12) if a and s else '')
    o += ln((-20, base), (len(L) * 74 - 46, base), GRY, 1, '4 3'); return fit(o, [(-30, -4), (len(L) * 74 - 20, base + m + 38)], 4, z)
def bai(a, b, c, d, k, n=('力(N)', '伸び(cm)'), z=1.0, col=1):
    """比例の表：a→c が k倍なら b→d も k倍。col＝赤くするのは d(1) か c(0)"""
    o = ''
    for j, r in enumerate(((n[0], a, c), (n[1], b, d))):
        for i, v in enumerate(r): on = i == 2 and j == col; x = [0, 78, 158][i]; w = [78, 80, 80][i]; o += f'<rect x="{x}" y="{j * 28}" width="{w}" height="28" fill="{FY if on else ("#E3EAF5" if i == 0 else "#fff")}" stroke="#444"/>' + tx(x + w / 2, j * 28 + 14, v, 13 if i else 12, RED if on else INK, b=bool(i))
    o += path('M118,-3 Q158,-28 196,-4', c=ORG, w=2) + pg([(198, -2), (188, -5), (194, -13)], ORG, ORG, .5) + tx(158, -28, f'×{k}', 14, ORG, b=True) + path('M118,59 Q158,84 196,60', c=ORG, w=2) + pg([(198, 58), (188, 61), (194, 69)], ORG, ORG, .5) + tx(158, 84, f'×{k}', 14, ORG, b=True)
    return fit(o, [(0, -36), (238, 92)], 4, z)
def scale2(hl='', z=1.0):
    """上皿てんびん＝質量、ばねばかり＝重さ"""
    o = path('M-6,40 L6,40 L3,-6 L-3,-6 Z', '#C9A34E') + ln((-46, -6), (46, -6), INK, 3) + ''.join(path(f'M{x - 20},-14 q20,16 40,0 Z', '#D9DEE5') for x in (-46, 46)) + f'<rect x="-56" y="-30" width="18" height="16" fill="#E8604C" stroke="{INK}"/><rect x="38" y="-28" width="14" height="14" fill="#C9A34E" stroke="{INK}"/>' + f'<rect x="-30" y="40" width="60" height="8" fill="#C9A34E" stroke="{INK}"/>'
    o += lab(0, 62, '上皿てんびん → 質量(g)', '質' in hl, 12.5) + lab(0, 79, 'どこでも同じ', '質' in hl, 12) + f'<rect x="138" y="-34" width="16" height="44" rx="4" fill="#fff" stroke="{INK}"/>' + ''.join(ln((141, -28 + 6 * i), (149, -28 + 6 * i), INK, 1) for i in range(6)) + ln((146, 10), (146, 22), INK, 2) + f'<rect x="136" y="22" width="20" height="16" fill="#E8604C" stroke="{INK}"/>' + lab(150, 62, 'ばねばかり → 重さ(N)', '重' in hl, 12.5) + lab(150, 79, '月では6分の1', '重' in hl, 12)
    return fit(o, [(-78, -38), (228, 86)], 4, z)
def gbane(pts_, k, xm, ym, dx, dy, z=1.0, xl='力の大きさ(N)', yl='ばねの伸び(cm)', extra=(), **kw):
    """ばねのグラフ。pts_＝測定値、k＝伸び÷力"""
    e = min(xm, ym / k); f = lambda n, d: [round(d * i, 4) for i in range(int(n / d + 1e-6) + 1)]
    return graph((0, xm), (0, ym), f(xm, dx), f(ym, dy), [([(0, 0), (e, e * k)], RED, '')] + list(extra), marks=[(a, b, '') for a, b in pts_] + list(kw.pop('marks', ())), xl=xl, yl=yl, H=150, z=z, **kw)
def ryoku(k, z=1.0):
    """いろいろな力の絵"""
    if k == '張力': o = ln((-40, -50), (40, -50), INK, 4) + ln((0, -50), (0, 6), '#7A5A30', 2) + f'<rect x="-16" y="6" width="32" height="26" fill="#D9DEE5" stroke="{INK}"/>' + arrow((0, 6), (0, -34), RED, 4, 9) + tx(50, -14, '糸が引く力', 13, RED, b=True); b = [(-44, -54), (92, 36)]
    elif k == '垂直抗力': return boxf([('u', 58, '面が支える力', 1), ('d', 48, '重力', 0)], z)
    elif k == '摩擦力': return boxf([('l', 56, '摩擦力', 1), ('r', 50, 'おす力', 0)], z)
    elif k == '弾性力': o = ln((-60, -40), (-60, 40), INK, 4) + pg([(-60 + i * 9, -8 if i % 2 else 8) for i in range(12)], c='#556', w=2.2, close=False) + arrow((48, 0), (-6, 0), RED, 4, 9) + ci((52, 0), 6, INK, 1.4, '#F6C9A0') + tx(20, -26, 'もとに戻ろうとする力', 13, RED, b=True); b = [(-64, -42), (96, 42)]
    elif k == '磁力': o = ''.join(f'<rect x="{x}" y="-12" width="34" height="24" fill="{c}" stroke="{INK}"/>' + tx(x + 17, 0, t, 14, '#fff', b=True) for x, c, t in ((-96, '#1769AA', 'S'), (-62, '#D22', 'N'), (28, '#1769AA', 'S'), (62, '#D22', 'N'))) + arrow((-26, 0), (-4, 0), RED, 3.4) + arrow((26, 0), (4, 0), RED, 3.4) + tx(0, 30, 'ちがう極 → 引き合う、同じ極 → 反発', 12.5, RED, b=True); b = [(-116, -16), (116, 36)]
    else: o = ci((-50, 0), 18, INK, 1.4, '#FBD9B5') + ci((50, 0), 18, INK, 1.4, '#CBE3F7') + tx(-50, 0, '＋', 17, RED, b=True) + tx(50, 0, '−', 17, BLU, b=True) + arrow((-30, 0), (-6, 0), RED, 3.4) + arrow((30, 0), (6, 0), RED, 3.4) + tx(0, 34, 'ちがう電気 → 引き合う、同じ電気 → 反発', 12.5, RED, b=True); b = [(-128, -22), (128, 40)]
    return fit(o, b, 4, z)
def honbook(z=1.0):
    o = f'<rect x="-90" y="20" width="180" height="12" fill="#D9C08E" stroke="{INK}"/><rect x="-74" y="32" width="10" height="34" fill="#D9C08E"/><rect x="64" y="32" width="10" height="34" fill="#D9C08E"/><rect x="-36" y="-8" width="72" height="28" fill="#CBE3F7" stroke="{INK}"/>' + tx(-24, 6, '本', 13) + arrow((4, 20), (4, -36), RED, 4, 9) + arrow((-6, 6), (-6, 62), BLU, 4, 9) + tx(12, -30, '垂直抗力（机が本を）', 12.5, RED, 'start', b=True) + tx(2, 56, '重力（地球が本を）', 12.5, BLU, 'start', b=True)
    return fit(o, [(-94, -42), (146, 68)], 4, z)
