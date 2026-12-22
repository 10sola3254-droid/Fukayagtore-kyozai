"""理科の図の部品：電気（回路・オームの法則・電力・磁界・静電気・電子線）"""
from rg import *
def el(k, x, y, r=0, c=INK, s=1.0, t=''):
    """電気用図記号。k＝電池/電球/抵抗/スイッチ/電流計/電圧計。r＝90でたて"""
    W = {'電池': 5, '電球': 11, '抵抗': 17, 'スイッチ': 13, '電流計': 11, '電圧計': 11}[k]; bg = f'<rect x="{-W - 1}" y="-13" width="{2 * W + 2}" height="26" fill="#fff"/>'
    o = {'電池': lambda: bg + ln((-4, -6), (-4, 6), c, 4) + ln((4, -13), (4, 13), c, 2.4), '電球': lambda: bg + ci((0, 0), 11, c, 2.2, '#fff') + ''.join(ln(pol((0, 0), 11, a), pol((0, 0), 11, a + 180), c, 2) for a in (45, 135)), '抵抗': lambda: bg + f'<rect x="-17" y="-7" width="34" height="14" fill="#fff" stroke="{c}" stroke-width="2.2"/>', 'スイッチ': lambda: bg + dt((-13, 0), c, 2.6) + dt((13, 0), c, 2.6) + ln((-13, 0), (11, -12), c, 2.4),
         '電流計': lambda: bg + ci((0, 0), 11, c, 2.2, '#fff') + f'<g transform="rotate({-r})">{tx(0, .5, "A", 14, c, b=True)}</g>', '電圧計': lambda: bg + ci((0, 0), 11, c, 2.2, '#fff') + f'<g transform="rotate({-r})">{tx(0, .5, "V", 14, c, b=True)}</g>'}[k]()
    return f'<g transform="translate({x},{y}) rotate({r}) scale({s})">{o}</g>'
def symt(hl='', z=1.0):
    o = ''
    for i, k in enumerate(('電池', '電球', 'スイッチ', '抵抗', '電流計', '電圧計')):
        x, y = i % 3 * 86, i // 3 * 68; on = k in hl; o += (f'<rect x="{x - 40}" y="{y - 22}" width="80" height="62" rx="7" fill="{FY}"/>' if on else '') + ln((x - 28, y), (x + 28, y), INK, 2) + el(k, x, y, c=RED if on else INK) + tx(x, y + 28, {'抵抗': '抵抗器・電熱線', '電池': '電池（長い方が＋）'}.get(k, k), 10.5 if len(k) < 3 and k in ('抵抗', '電池') else 12.5, RED if on else INK, b=on)
    return fit(o, [(-48, -24), (220, 108)], 4, z)
def cir(kind='1', a='', b='', E='', I='', z=1.0, el1='抵抗', el2=None, hl='', V=None, amp=None, sw=False, W=190, na='A', nb='B', note='', cur=False):
    """回路図。kind＝1（1個）/直/並。a・b＝部品の横の文字、E＝電源電圧、I＝全体の電流。hl に a/b/E/I/P。cur＝電流の矢印"""
    el2 = el2 or el1; R = lambda k: RED if k in hl else INK; H = 78 if kind != '並' else 66; o = pg([(0, 0), (W, 0), (W, H), (0, H)], c=INK, w=2)
    o += el('電池', W * (.34 if sw else .5), 0, 180 if 0 else 0) + (el('スイッチ', W * .7, 0) if sw else '') + (tx(W * (.34 if sw else .5), -22, E, 13.5, R('E'), b=True) if E else '')
    if amp and amp != 'a': o += el('電流計', W, H / 2, 90) + (tx(W + 17, H / 2, amp, 13, R('I'), 'start', b=True) if amp is not True else '')
    if I and not amp: o += arrow((W, H * .28), (W, H * .72), R('I') if 'I' in hl else ORG, 3, 7) + tx(W + 10, H / 2, I, 13, R('I'), 'start', b=True)
    if kind == '1': o += el(el1, W / 2, H) + tx(W / 2, H + 21, a, 13, R('a'), b=True)
    if kind == '直':
        for x, k, t, n in ((W * .28, el1, a, 'a'), (W * .72, el2, b, 'b')): o += el(k, x, H) + tx(x, H - 18, na if n == 'a' else nb, 13, b=True) + tx(x, H + 20, t, 13, R(n), b=True)
    if kind == '並':
        x0, x1 = W * .2, W * .8; o += f'<rect x="{x0}" y="{H - 24}" width="{x1 - x0}" height="48" fill="#fff" stroke="{INK}" stroke-width="2"/>' + dt((x0, H), INK, 3.4) + dt((x1, H), INK, 3.4)
        for y, k, t, n in ((H - 24, el1, a, 'a'), (H + 24, el2, b, 'b')): o += el(k, W / 2, y) + tx(W / 2 - 26, y - 9, na if n == 'a' else nb, 12.5, b=True) + tx(W / 2 + 24, y + (-10 if n == 'a' else 14), t, 12.5, R(n), 'start', b=True)
        if amp == 'a': o += el('電流計', W * .69, H - 24)      # 枝の中（上の道）に電流計
        H += 24
    if V == 'ab' or (V and kind == '並'):      # 2つ全体に電圧計
        p, q, m = (W * .1, W * .9, H) if kind == '直' else (W * .1, W * .9, H - 24); o += pg([(p, m), (p, H + 34), (q, H + 34), (q, m)], c=INK, w=2, close=False) + el('電圧計', W / 2, H + 34); H += 28
    elif V: x = W / 2 if kind == '1' else W * .28 if V == 'a' else W * .72; o += pg([(x - 27, H), (x - 27, H + 32), (x + 27, H + 32), (x + 27, H)], c=INK, w=2, close=False) + el('電圧計', x, H + 32); H += 26
    return fit(o + (tx(W / 2, H + 40, note, 12.5, RED, b=True) if note else ''), [(-14, -30 if E else -14), (W + (62 if I or amp not in (None, True, 'a') else 16), H + (46 if note else 28 if (a or b) else 14))], 4, z)
def ohm(k='電流', z=1.0): return hajiki(k.split('(')[0], z, ('電圧', '抵抗', '電流'))
def watt(k='電力', z=1.0): return hajiki(k.split('(')[0], z, ('電力', '電圧', '電流'))
def joule(k='熱量', z=1.0): return hajiki(k if k in ('電力', '時間') else '熱量', z, ('熱量', '電力', '時間'))
def rule(k, z=1.0):
    """直列・並列のきまり"""
    return {'直': lambda: vsf(('直列（1本道）', '電流：どこでも同じ', '電圧：分け合う（たす）', '抵抗：たす → 大きくなる'), ('並列（分かれ道）', '電流：分かれる（たす）', '電圧：どこも同じ', '抵抗：小さくなる'), 1), '並': lambda: vsf(('直列（1本道）', '電流：どこでも同じ', '電圧：分け合う（たす）', '抵抗：たす → 大きくなる'), ('並列（分かれ道）', '電流：分かれる（たす）', '電圧：どこも同じ', '抵抗：小さくなる'), 2)}[k]()
def water(k='直', hl='', z=1.0):
    """水の流れのたとえ"""
    o = ''
    if k == '直': o += f'<rect x="0" y="0" width="220" height="22" fill="#9FD0EC"/>' + ''.join(f'<rect x="{x}" y="4" width="34" height="14" fill="#fff" stroke="{INK}"/>' for x in (54, 134)) + ''.join(arrow((x, 11), (x + 26, 11), RED, 4, 7) for x in (12, 98, 180)) + tx(110, 42, '1本道 → 流れる量は、どこも同じ', 13, RED, b=True)
    else: o += path('M0,22 L50,22 L74,0 L150,0 L174,22 L224,22 L224,42 L174,42 L150,64 L74,64 L50,42 L0,42 Z M80,20 L144,20 L156,32 L144,44 L80,44 L68,32 Z', '#9FD0EC', '#5FA8CC') + arrow((8, 32), (46, 32), RED, 7, 11) + arrow((92, 10), (132, 10), RED, 4, 8) + arrow((92, 54), (132, 54), RED, 4, 8) + arrow((182, 32), (220, 32), RED, 7, 11) + tx(112, 84, '分かれて流れ、また合わさる（たすと同じ）', 13, RED, b=True)
    return fit(o.replace('fill="#9FD0EC"', 'fill="#9FD0EC" fill-rule="evenodd"') if 0 else o, [(-4, -4), (228, 92 if k != '直' else 50)], 4, z)
def batt(k='直', hl=0, z=1.0):
    """乾電池のつなぎ方"""
    b = lambda x, y: f'<rect x="{x}" y="{y - 11}" width="44" height="22" fill="#F1DCA0" stroke="{INK}"/><rect x="{x + 44}" y="{y - 5}" width="5" height="10" fill="#777"/>' + tx(x + 9, y, '−', 14, BLU, b=True) + tx(x + 35, y, '＋', 13, RED, b=True); o = ''
    o += b(0, 0) + ln((49, 0), (66, 0), INK, 2) + b(66, 0) + pg([(0, 0), (-14, 0), (-14, 52), (44, 52)], c=INK, w=2, close=False) + pg([(115, 0), (128, 0), (128, 52), (66, 52)], c=INK, w=2, close=False) + ci((55, 52), 11, INK, 2, FY if k == '直' else '#fff') + ''.join(ln(pol((55, 52), 14, a), pol((55, 52), 21, a), ORG, 2.4) for a in (range(20, 170, 25) if k == '直' else ())) + tx(57, 80, '直列：1.5＋1.5＝3.0V → 明るい', 12.5, RED if k == '直' else INK, b=k == '直')
    X = 200; o += f'<g transform="translate({X},0)">' + b(34, -16) + b(34, 16) + pg([(34, -16), (14, -16), (14, 16), (34, 16)], c=INK, w=2, close=False) + pg([(83, -16), (102, -16), (102, 16), (83, 16)], c=INK, w=2, close=False) + pg([(14, 0), (-2, 0), (-2, 52), (46, 52)], c=INK, w=2, close=False) + pg([(102, 0), (118, 0), (118, 52), (68, 52)], c=INK, w=2, close=False) + ci((57, 52), 11, INK, 2) + tx(57, 80, '並列：1.5Vのまま → 1個と同じ', 12.5, RED if k == '並' else INK, b=k == '並') + '</g>'
    return fit(o, [(-40, -32), (354, 88)], 4, z)
def curdir(z=1.0):
    o = pg([(0, 0), (180, 0), (180, 70), (0, 70)], c=INK, w=2) + el('電池', 90, 0) + el('電球', 90, 70) + tx(110, -18, '＋', 17, RED, b=True) + tx(70, -18, '−', 17, BLU, b=True) + ''.join(arrow(p, q, RED, 4, 8) for p, q in (((122, 0), (160, 0)), ((180, 16), (180, 54)), ((160, 70), (118, 70)), ((62, 70), (22, 70)), ((0, 54), (0, 16)), ((22, 0), (60, 0))))
    return fit(o + tx(90, 98, '電流は、＋極から出て、−極へ入る', 13, RED, b=True), [(-20, -28), (200, 104)], 4, z)
def meter(kind, v, hl=0, z=1.0, note=True):
    """電流計・電圧計の目もり。kind＝A（50mA・500mA・5A）/V（3V・15V・300V）。v＝0〜1（ふれの割合）、hl＝使う端子の番号（0・1・2）"""
    S = {'A': (('5A', 5, 1, 'A'), ('50mA', 50, 10, 'mA'), ('500mA', 500, 100, 'mA')), 'V': (('300V', 300, 100, 'V'), ('15V', 15, 5, 'V'), ('3V', 3, 1, 'V'))}[kind]; n = 5 if kind == 'A' else 3; o = f'<rect x="-128" y="-122" width="256" height="112" rx="8" fill="#fff" stroke="{INK}"/>'
    A = lambda f: 145 - 110 * f
    for i in range(51 if kind == 'A' else 31): f = i / (50 if kind == 'A' else 30); big = i % 10 == 0; o += ln(pol((0, 0), 78, A(f)), pol((0, 0), 90 if big else 84, A(f)), INK, 1.6 if big else .9)
    for k, (nm_, mx, st, u) in enumerate(S):
        if k == hl:
            for i in range(n + 1): o += tx(*pol((0, 0), 103, A(i / n)), f'{st * i:g}', 13.5, RED, b=True)
    o += ln(pol((0, 0), 12, A(v)), pol((0, 0), 92, A(v)), BLU, 2.6) + dt((0, -4), INK, 6) + tx(0, -26, kind, 17, b=True)
    mx, st, u = S[hl][1:]; val = mx * v; o += tx(0, 10, f'{S[hl][0]}の端子 → 右はしが{mx}{u}の目もりを読む', 12.5, RED, b=True) if note else ''
    return fit(o, [(-150, -124), (150, 18 if note else -8)], 4, z)
def conn(k='V', z=1.0):
    """電流計は直列・電圧計は並列"""
    return hs(cap(cir('1', E='', amp=True, el1='電球', z=.85), '電流計：直列に入れる'), cap(cir('1', V=True, el1='電球', z=.85), '電圧計：並列につなぐ'))
def vi(L, W=230, xm=5, ym=.5, dx=1, dy=.1, marks=(), guide=(), z=1.0, yl='電流(A)', xl='電圧(V)', **k):
    """電圧と電流のグラフ。L=[(傾き, 名前, 色)]"""
    f = lambda n, d: [round(d * i, 5) for i in range(int(n / d + 1e-6) + 1)]; G = []
    for s, n, c in L: e = min(xm, ym / s); G.append(([(0, 0), (e, e * s)], c, n, (e * .82, e * s * .82 + ym * .08)))
    return graph((0, xm), (0, ym), f(xm, dx), f(ym, dy), G, marks=marks, guide=guide, xl=xl, yl=yl, W=W, H=150, z=z, **k)
def heatg(z=1.0, hl=''):
    G = [([(0, 0), (5, 13)], RED if 'A' in hl or not hl else GRY, 'A 18W', (4, 11.4)), ([(0, 0), (5, 6.5)], BLU, 'B 9W', (4.2, 6.5)), ([(0, 0), (5, 4.3)], GRN, 'C 6W', (4.2, 2.4))]
    return graph((0, 5), (0, 14), range(6), range(0, 15, 2), G, xl='時間(分)', yl='上昇温度(℃)', H=160, z=z)
def units(z=1.0, a='mA', b='A', ex=('300 mA', '0.3 A')):
    return fit(f'<rect x="0" y="0" width="96" height="34" rx="8" fill="#EEF4FB" stroke="{NAV}"/><rect x="180" y="0" width="96" height="34" rx="8" fill="{FY}" stroke="{RED}"/>' + tx(48, 17, ex[0], 15, b=True) + tx(228, 17, ex[1], 15, RED, b=True) + arrow((104, 17), (172, 17), ORG, 3, 8) + tx(138, 2, '小数点を', 11.5, ORG, b=True) + tx(138, 34, '3つ動かす', 11.5, ORG, b=True) + tx(138, 54, f'1 {b} ＝ 1000 {a}', 13.5, NAV, b=True), [(0, -8), (276, 60)], 4, z)
def cond(z=1.0): return vsf(('導体', '電流が流れやすい', '抵抗が小さい', '金・銀・銅・鉄…'), ('不導体（絶縁体）', '電流がほとんど流れない', '抵抗がとても大きい', 'ガラス・ゴム…'), 0)
# ---------------- 磁界
def bar(x, y, w=80, h=22, rev=False, v=False):
    c = (('S', BLU), ('N', '#D22')) if not rev else (('N', '#D22'), ('S', BLU)); o = ''
    for i, (t, k) in enumerate(c): o += (f'<rect x="{x - h / 2}" y="{y - w / 2 + i * w / 2}" width="{h}" height="{w / 2}" fill="{k}" stroke="{INK}"/>' + tx(x, y - w / 4 + i * w / 2, t, 14, '#fff', b=True)) if v else (f'<rect x="{x - w / 2 + i * w / 2}" y="{y - h / 2}" width="{w / 2}" height="{h}" fill="{k}" stroke="{INK}"/>' + tx(x - w / 4 + i * w / 2, y, t, 14, '#fff', b=True))
    return o
def magf(hl='', z=1.0):
    """棒磁石のまわりの磁力線（左がN）"""
    o = ''
    for h in (34, 66):
        for s in (-1, 1): o += path(f'M-42,{s * 8} C-{60 + h * .4:.0f},{s * h * 1.25:.0f} {60 + h * .4:.0f},{s * h * 1.25:.0f} 42,{s * 8}', c=BLU, w=1.8) + arrow((-7, s * h * .94), (9, s * h * .94), RED, 2.4, 7)
    o += arrow((-46, 0), (-92, 0), BLU, 1.8, 7) + arrow((92, 0), (48, 0), BLU, 1.8, 7) + bar(0, 0, 80, 22, True)
    if '強' in hl: o += lab(-66, -26, '間隔がせまい＝強い', True, 12, 'end') if 0 else tx(0, 82, '線の間隔がせまい所（極の近く）＝磁界が強い', 12.5, RED, b=True)
    else: o += tx(0, 82, '磁力線の向き：N極 → S極', 13, RED, b=True)
    return fit(o, [(-126, -72), (126, 88)], 4, z)
def needle(p, a, L=13):
    q, r = pol(p, L, a), pol(p, L, a + 180); n = pol((0, 0), 4, a + 90); return ci(p, L + 3, GRY, 1.2, '#fff') + pg([q, (p[0] + n[0], p[1] + n[1]), (p[0] - n[0], p[1] - n[1])], '#D22', '#D22', .5) + pg([r, (p[0] + n[0], p[1] + n[1]), (p[0] - n[0], p[1] - n[1])], '#fff', INK, .8)
def wire(up=True, hl='', z=1.0, nd=False):
    """まっすぐな導線のまわりの磁界。up＝電流が上向き（反時計回り）"""
    o = pg([(-96, 0), (-62, -34), (96, -34), (62, 0)], '#F4F6F9', GRY, 1.2) if 0 else pg([(-104, 26), (-66, -30), (104, -30), (66, 26)], '#F4F6F9', GRY, 1.2)
    for k in (1, 2, 3): o += ell((0, 0), 24 * k, 8 * k, BLU, 1.8)
    o += ln((0, -78), (0, 0), INK, 5) + ln((0, 28), (0, 62), INK, 5) + (arrow((14, 58), (14, 32), RED, 4, 8) if up else arrow((14, -74), (14, -46), RED, 4, 8)) + tx(24, 46 if up else -60, '電流', 13, RED, 'start', b=True)
    for k in (2, 3): x = 24 * k; o += arrow((-8, 8 * k), (10, 8 * k), RED, 2.6, 7) if up else arrow((10, 8 * k), (-8, 8 * k), RED, 2.6, 7)
    return fit(o + tx(0, 82, '上から見て' + ('反時計回り' if up else '時計回り') + 'の磁界（右ねじ）', 12.5, RED, b=True), [(-116, -82), (116, 88)], 4, z)
def screw(z=1.0):
    o = path('M-14,-40 L14,-40 L14,-30 L6,-30 L6,14 L0,28 L-6,14 L-6,-30 L-14,-30 Z', '#C9CDD6') + ''.join(ln((-7, y), (7, y + 4), INK, 1.4) for y in range(-24, 14, 7)) + arrow((26, -22), (26, 26), RED, 4, 9) + tx(38, 4, '進む向き＝電流', 13, RED, 'start', b=True) + path('M-34,-34 A34,12 0 0,0 34,-34', c=BLU, w=3) + pg([(-37, -44), (-28, -34), (-40, -31)], BLU, BLU, .5) + tx(44, -38, '回す向き＝磁界', 13, BLU, 'start', b=True)
    return fit(o, [(-38, -52), (142, 32)], 4, z)
def coil(right=True, z=1.0, hl='', pts_=()):
    """コイルの磁界（右手）。right＝コイルの中の磁界が右向き"""
    s = 1 if right else -1; o = ''
    for k in (44, 70):
        for v in (-1, 1): o += path(f'M{-64},{v * 6} C{-64 - k * .7:.0f},{v * k * 1.1:.0f} {64 + k * .7:.0f},{v * k * 1.1:.0f} 64,{v * 6}', c=BLU, w=1.7) + (arrow((9, v * k * .84), (-9, v * k * .84), RED, 2.4, 7) if right else arrow((-9, v * k * .84), (9, v * k * .84), RED, 2.4, 7))
    o += ''.join(ell((x, 0), 7, 22, '#B0702A', 3) for x in range(-54, 58, 12)) + ln((-100, 0), (100, 0), BLU, 1.8) + (arrow((66, 0), (100, 0), RED, 4, 9) if right else arrow((-66, 0), (-100, 0), RED, 4, 9)) + tx(80 * s, -14, 'N', 17, '#D22', b=True) + tx(-80 * s, -14, 'S', 17, BLU, b=True)
    for n, x, y in pts_: o += dt((x, y), INK, 4) + tx(x + 11, y - 9, n, 14, b=True, bg=True)
    return fit(o + tx(0, 88, '右手の4本の指＝電流、親指＝磁界（N極）', 12.5, RED, b=True), [(-132, -76), (132, 94)], 4, z)
def hand(z=1.0):
    o = ''.join(ell((x, 0), 7, 22, '#B0702A', 3) for x in range(-40, 44, 12)) + path('M-34,30 q-6,-60 0,-54 l60,0 l34,-10 q10,-2 10,8 q0,8 -10,8 l-24,6 l-6,40 Z', '#F6D5BC', INK, 1.6, op=.8) + ''.join(path(f'M{x},-26 q-8,22 0,48', c='#B98A60', w=1.4) for x in (-20, -6, 8)) + arrow((74, -26), (112, -26), RED, 4, 9) + tx(116, -26, '親指＝磁界', 13, RED, 'start', b=True) + arrow((-46, -20), (-46, 24), ORG, 4, 9) + tx(-54, 2, '4本の指＝電流', 13, ORG, 'end', b=True)
    return fit(o, [(-148, -44), (190, 42)], 4, z)
def forceB(cur='l', mag='u', z=1.0, note='', two=False):
    """電流・磁界・力の3つの向き（どれも垂直）。cur＝l/r、mag＝u（磁界が上向き）/d"""
    f = {('l', 'u'): 1, ('r', 'u'): -1, ('l', 'd'): -1, ('r', 'd'): 1}[(cur, mag)]; t, b = (('S', BLU), ('N', '#D22')) if mag == 'u' else (('N', '#D22'), ('S', BLU)); o = ''
    for y, (n, c) in ((-66, t), (54, b)): o += pg([(-50, y + 12), (-20, y - 8), (60, y - 8), (30, y + 12)], c, INK, 1.2) + pg([(-50, y + 12), (30, y + 12), (30, y + 22), (-50, y + 22)], c, INK, 1.2) + tx(4, y + 2, n, 16, '#fff', b=True)
    o += ln((-100, 4), (100, 4), '#777', 5) + (arrow((-30, 4), (-84, 4), RED, 4, 9) if cur == 'l' else arrow((30, 4), (84, 4), RED, 4, 9)) + tx(-66 if cur == 'l' else 66, 20, '電流', 13, RED, b=True, bg=True) + (arrow((5, 38), (5, -36), BLU, 4, 9) if mag == 'u' else arrow((5, -36), (5, 38), BLU, 4, 9)) + tx(-14, -26, '磁界', 13, BLU, b=True, bg=True)
    o += (arrow((5, 4), (54, -28), GRN, 6, 12) + tx(70, -36, '力', 16, GRN, b=True)) if f > 0 else (arrow((5, 4), (-44, 36), GRN, 6, 12) + tx(-58, 44, '力', 16, GRN, b=True))
    return fit(o + (tx(4, 94, note, 12.5, RED, b=True) if note else ''), [(-106, -78), (106, 100 if note else 80)], 4, z)
def flem(k='', z=1.0):
    """向きを変えると力の向きは？"""
    return vsf(('どちらか1つを逆に', '電流だけ逆 → 力は逆', '磁界だけ逆 → 力は逆'), ('両方とも逆に', '力の向きは変わらない'), 1 if k == '1' else 2 if k == '2' else 0)
def motor(half=False, z=1.0):
    """モーター：上下の辺が逆向きの力"""
    o = ''
    for y, n, c in ((-72, 'S', BLU), (66, 'N', '#D22')): o += f'<rect x="-86" y="{y - 11}" width="172" height="22" fill="{c}" stroke="{INK}"/>' + tx(-66, y, n, 15, '#fff', b=True)
    o += pg([(-46, 36), (-46, -36), (46, -36), (46, 36)], c='#B0702A', w=4.4, close=False) + ln((-46, 36), (-10, 36), '#B0702A', 4.4) + ln((10, 36), (46, 36), '#B0702A', 4.4) + f'<rect x="-10" y="28" width="20" height="16" fill="#D9C08E" stroke="{INK}"/>' + tx(34, 48, '整流子', 11.5)
    o += arrow((30, -36), (-26, -36), RED, 3.4, 8) + tx(0, -23, '電流', 12, RED, b=True) + arrow((60, -40), (100, -52), GRN, 5, 10) + tx(114, -48, '力', 14, GRN, b=True) + arrow((-60, 40), (-100, 52), GRN, 5, 10) + tx(-114, 50, '力', 14, GRN, b=True) + tx(58, -30, '上の辺', 11, INK, 'start') + tx(-58, 30, '下の辺', 11, INK, 'end')
    return fit(o + tx(0, 92, '半回転ごとに、整流子が電流の向きを逆にする', 12.5, RED, b=True) + tx(0, 108, '→ 同じ向きに回り続ける', 12.5, RED, b=True), [(-138, -86), (138, 114)], 4, z)
def induce(pole='N', mv='近', z=1.0, res=None):
    """電磁誘導：磁石とコイル"""
    d = mv != '止'; o = bar(0, -46, 56, 20, rev=pole == 'S', v=True) + ell((0, 24), 42, 13, '#B0702A', 4.4) + ell((0, 30), 42, 13, '#B0702A', 2.4) + (arrow((24, -60), (24, -28), RED, 5, 10) if mv == '近' else arrow((24, -28), (24, -60), RED, 5, 10) if mv == '離' else tx(30, -46, '止まっている', 12.5, RED, 'start', b=True)) + ci((122, 0), 30, INK, 1.8, '#fff') + pg([(42, 26), (92, 26), (104, 22)], c=INK, w=1.6, close=False) + pg([(38, 34), (110, 44), (122, 30)], c=INK, w=1.6, close=False)
    r = res if res is not None else (0 if not d else 1 if (pole == 'N') == (mv == '近') else -1); o += ln((122, 14), pol((122, 14), 34, 90 - 34 * r), BLU, 3) + tx(122, 22, 'G', 12, b=True) + tx(122, 50, {1: '右にふれる', -1: '左にふれる', 0: 'ふれない（0）'}[r], 13, RED, b=True)
    return fit(o, [(-46, -80), (166, 58)], 4, z)
def indt(z=1.0, hl=()):
    c = lambda t, k: f'<b class="r">{t}</b>' if k in hl else t
    return d1tbl([('', '近づける', '離す', '静止'), ('N極', c('右', 'N近'), c('左', 'N離'), c('0', '止')), ('S極', c('左', 'S近'), c('右', 'S離'), c('0', '止'))])
def acdc(hl='', z=1.0):
    o = ''
    for i, n in enumerate(('直流', '交流')):
        x = i * 134; on = n in hl; o += (f'<rect x="{x - 8}" y="-46" width="124" height="112" rx="8" fill="{FY}"/>' if on else '') + f'<rect x="{x}" y="-36" width="108" height="72" fill="#fff" stroke="{INK}"/>' + ln((x, 0), (x + 108, 0), GRY, 1.2) + (ln((x, -18), (x + 108, -18), '#C00000', 2.6) if i == 0 else pg([(x + 108 * k / 80, -26 * math.sin(2 * math.pi * 2.5 * k / 80)) for k in range(81)], c='#C00000', w=2.6, close=False)) + tx(x + 54, 48, n + ('：向きが一定' if i == 0 else '：向きが入れかわる'), 12.5, RED if on else INK, b=on)
    return fit(o, [(-8, -46), (256, 66)], 4, z)
def hz(z=1.0):
    X = lambda t: t / .05 * 220; o = ln((0, 0), (220, 0), INK, 1.4) + pg([(220 * k / 120, -30 * math.sin(2 * math.pi * 2.5 * k / 120)) for k in range(121)], c='#C00000', w=2.6, close=False) + ''.join(ln((X(t), -3), (X(t), 3)) + tx(X(t), 44, f'{t:g}', 11.5) for t in (0, .02, .04)) + arrow((44, -42), (0, -42), NAV, 1.8, 6) + arrow((44, -42), (88, -42), NAV, 1.8, 6) + tx(44, -55, '1回 ＝ 0.02秒', 13, RED, b=True) + tx(110, 60, '時間(秒)', 11.5, NAV)
    return fit(o, [(-10, -64), (230, 66)], 4, z)
def led(k='交', z=1.0):
    o = ''
    for x in range(8):
        if k == '交': o += ln((x * 30, 0 if x % 2 == 0 else 16), (x * 30 + 22, 0 if x % 2 == 0 else 16), '#D22' if x % 2 == 0 else BLU, 5)
    if k == '直': o += ln((0, 0), (232, 0), '#D22', 5)
    return fit(o + tx(116, 38, '直流：片方だけがつき続ける' if k == '直' else '交流：赤と青が、かわりばんこにつく', 13, RED, b=True), [(-6, -8), (238, 44)], 4, z)
# ---------------- 静電気・電子
def ball2(a, b, z=1.0, n=('', ''), note=None):
    """帯電したものどうし"""
    same = a == b; o = ''
    for x, s, t in ((-52, a, n[0]), (52, b, n[1])): c = RED if s == '＋' else BLU; o += ci((x, 0), 24, INK, 1.5, '#FBD9D9' if s == '＋' else '#D6E8F8') + tx(x, 0, s, 24, c, b=True) + tx(x, 38, t, 12.5)
    o += arrow((-80, 0), (-112, 0), ORG, 5, 10) + arrow((80, 0), (112, 0), ORG, 5, 10) if same else arrow((-24, 0), (-4, 0), ORG, 4, 8) + arrow((24, 0), (4, 0), ORG, 4, 8)
    return fit(o + tx(0, 58, note or ('同じ種類 → 反発し合う' if same else 'ちがう種類 → 引き合う'), 13.5, RED, b=True), [(-122, -30), (122, 64)], 4, z)
def rub(z=1.0, a='紙袋', b='ストロー'):
    o = ''
    for x, n, c in ((0, a, '#FBE3C5'), (130, b, '#CBE3F7')): o += f'<rect x="{x - 42}" y="-28" width="84" height="56" rx="8" fill="{c}" stroke="{INK}"/>' + tx(x, 42, n, 13, b=True)
    o += ''.join(tx(-24 + i * 24, -10, '＋', 15, RED, b=True) for i in range(3)) + tx(-24, 12, '−', 17, BLU, b=True) + ''.join(tx(106 + i * 24, -10, '＋', 15, RED, b=True) for i in range(3)) + ''.join(tx(100 + i * 15, 12, '−', 17, BLU, b=True) for i in range(5)) + path('M0,18 Q50,46 92,18', c=ORG, w=3) + pg([(96, 14), (84, 17), (92, 26)], ORG, ORG, .5) + tx(64, -40, '−の粒（電子）が移動', 12.5, ORG, b=True)
    return fit(o + tx(0, 62, '＋に帯電', 13, RED, b=True) + tx(130, 62, '−に帯電', 13, BLU, b=True), [(-50, -48), (180, 70)], 4, z)
def flash(z=1.0):
    o = f'<rect x="-96" y="-14" width="92" height="28" rx="6" fill="#444" stroke="{INK}"/>' + ''.join(tx(-84 + i * 16, 0, '−', 17, '#9FD0FF', b=True) for i in range(5)) + f'<rect x="14" y="-10" width="104" height="20" rx="8" fill="#FFF6B3" stroke="{INK}"/>' + arrow((0, 0), (12, 0), ORG, 3, 6) + ''.join(tx(34 + i * 26, 0, '−', 16, BLU, b=True) for i in range(3)) + tx(-50, 30, 'こすった管・下じき', 12) + tx(66, 30, '蛍光灯が光る', 12.5, RED, b=True)
    return fit(o + tx(10, 52, '−の粒（電子）が動く ＝ 電流が流れた', 13, RED, b=True), [(-118, -20), (136, 58)], 4, z)
def crookes(k='影', z=1.0, up=True):
    """クルックス管。影／曲"""
    if k == '影':
        o = path('M-110,-14 L-70,-14 Q-40,-50 40,-50 Q76,-50 76,0 Q76,50 40,50 Q-40,50 -70,14 L-110,14 Z', '#E8F3FA', INK, 1.6) + f'<rect x="-104" y="-10" width="6" height="20" fill="#777"/>' + ''.join(ray_e((-94, y), (-6, y * 2.1), BLU) for y in (-8, -3, 3, 8)) + path('M-4,-22 L6,-22 L6,-6 L16,-6 L16,6 L6,6 L6,22 L-4,22 L-4,6 L-14,6 L-14,-6 L-4,-6 Z', '#889') + path('M66,-28 L76,-24 L76,24 L66,28 Z', '#333') + tx(-104, 28, '−極', 14, BLU, b=True) + tx(24, 66, '＋極', 14, RED, b=True) + tx(98, 0, '影', 14, RED, b=True); t = '−極から出て、まっすぐ進む → 反対側に影'
    else:
        s = -1 if up else 1; o = f'<rect x="-104" y="-26" width="208" height="52" rx="16" fill="#E8F3FA" stroke="{INK}" stroke-width="1.6"/>' + f'<rect x="-40" y="-34" width="70" height="6" fill="#777"/><rect x="-40" y="28" width="70" height="6" fill="#777"/>' + tx(-5, -46, '＋極' if up else '−極', 14, RED if up else BLU, b=True) + tx(-5, 48, '−極' if up else '＋極', 14, BLU if up else RED, b=True) + path(f'M-94,0 L-40,0 Q20,{s * 2} 92,{s * 20}', c='#2E9E3A', w=4) + tx(-120, 0, '−極', 13, BLU, b=True) + tx(120, 0, '＋極', 13, RED, b=True); t = '電子は − → ＋極の方へ引かれて曲がる'
    return fit(o + tx(0, 86 if k == '影' else 68, t, 13, RED, b=True), [(-134, -56), (134, 92 if k == '影' else 74)], 4, z)
def ray_e(p, q, c): return arrow(p, q, c, 1.8, 6)
def elec(z=1.0, hl='', left=False):
    """導線の中の電子と電流。電子は − → ＋（右が＋）"""
    o = f'<rect x="-110" y="-24" width="220" height="48" rx="8" fill="#F6E9DA" stroke="{INK}"/>' + ''.join(ci((-88 + i * 35, -10 + (i % 2) * 20), 9, '#C66', 1.2, '#FBD0D0') + tx(-88 + i * 35, -10 + (i % 2) * 20, '＋', 11, RED, b=True) for i in range(6)); s = -1 if left else 1
    o += ''.join(dt((-70 + i * 35, 8 - (i % 2) * 18), BLU, 4) + arrow((-70 + i * 35, 8 - (i % 2) * 18), (-70 + i * 35 + 18 * s, 8 - (i % 2) * 18), BLU, 2, 5) for i in range(5)) + tx(-130 * s, 0, '−極側', 13, BLU, b=True) + tx(130 * s, 0, '＋極側', 13, RED, b=True)
    o += arrow((-50 * s, 42), (50 * s, 42), BLU, 4, 9) + tx(0, 57, '電子：−極 → ＋極', 13, BLU, b=True) + arrow((50 * s, -42), (-50 * s, -42), RED, 4, 9) + tx(0, -57, '電流：＋極 → −極（反対）', 13, RED, b=True)
    return fit(o, [(-156, -66), (156, 64)], 4, z)
def radi(z=1.0):
    o = ''
    for i, (n, x) in enumerate((('α線', 60), ('β線', 124), ('X線・γ線', 214))): y = i * 26; o += arrow((0, y), (x, y), [ORG, BLU, RED][i], 3, 7) + tx(-6, y, n, 12.5, [ORG, BLU, RED][i], 'end', b=True)
    for x, w, c, t in ((62, 5, '#F1DCA0', '紙'), (126, 9, '#C9CDD6', 'うすい金属'), (196, 20, '#77808C', '厚い鉛')): o = f'<rect x="{x}" y="-18" width="{w}" height="88" fill="{c}" stroke="{INK}"/>' + o + tx(x + w / 2, 84, t, 11.5)
    return fit(o + tx(96, 104, '放射線には、物を通りぬける性質（透過性）がある', 12.5, RED, b=True), [(-76, -20), (232, 110)], 4, z)
def xray(z=1.0): return fit(''.join(arrow((-90, y), (-34, y), ORG, 2.6, 6) for y in (-24, 0, 24)) + ell((0, 0), 26, 38, fill='#F6D5BC') + ''.join(ln((-14, y), (14, y), '#fff', 4) for y in (-18, -6, 6)) + ln((0, -26), (0, 26), '#fff', 4) + f'<rect x="60" y="-38" width="56" height="76" fill="#222" stroke="{INK}"/>' + ''.join(ln((74, y), (102, y), '#fff', 3) for y in (-18, -6, 6)) + ln((88, -26), (88, 26), '#fff', 3) + arrow((32, 0), (56, 0), ORG, 2.6, 6) + tx(-66, -42, 'X線', 13, ORG, b=True) + tx(10, 56, '体を通りぬける → 中のようすがわかる', 12.5, RED, b=True), [(-112, -50), (132, 62)], 4, z)
def hot(z=1.0):
    o = ''
    for x, n, w, t, r in ((0, '電力 小', 3, '少しあたたまる', 1), (130, '電力 大', 7, 'よくあたたまる', 3)): o += path(f'M{x - 34},-30 L{x - 28},34 L{x + 28},34 L{x + 34},-30', c=INK, w=2.2) + f'<rect x="{x - 31}" y="-14" width="62" height="47" fill="#CDE9F7"/>' + pg([(x - 18 + i * 6, 16 + (5 if i % 2 else -5)) for i in range(7)], c='#D22' if w > 4 else '#E8A07A', w=w * .7, close=False) + ''.join(path(f'M{x - 12 + i * 12},-34 q-5,-7 0,-13 q5,-6 0,-12', c=ORG, w=2) for i in range(r)) + tx(x, 50, n, 13.5, RED if w > 4 else INK, b=True) + tx(x, 67, t, 12)
    return fit(o, [(-48, -64), (184, 74)], 4, z)
def house(z=1.0, L=(('ストーブ', '1000W'), ('照明', '60W')), note='家のコンセントは並列 → どれも100V'):
    o = ln((0, 0), (200, 0), INK, 2.4) + ln((0, 70), (200, 70), INK, 2.4) + el('電池', 0, 35, 90) + ln((0, 0), (0, 26), INK, 2) + ln((0, 44), (0, 70), INK, 2) + tx(-16, 35, '100V', 13, RED, 'end', b=True)
    for i, (n, w) in enumerate(L): x = 62 + i * (138 / max(1, len(L) - 1) if len(L) > 1 else 0) * .9; o += ln((x, 0), (x, 70), INK, 2) + el('抵抗', x, 35, 90) + tx(x + 12, 28, n, 12, INK, 'start', b=True) + tx(x + 12, 44, w, 12, RED, 'start', b=True)
    return fit(o + tx(96, 90, note, 12.5, RED, b=True), [(-56, -10), (250, 96)], 4, z)
def cirV0(z=1.0):
    """電池の両はしに電圧計"""
    o = pg([(0, 0), (180, 0), (180, 70), (0, 70)], c=INK, w=2) + pg([(56, 0), (56, -36), (124, -36), (124, 0)], c=INK, w=2, close=False) + el('電池', 90, 0) + el('電圧計', 90, -36, c=RED) + el('電球', 90, 70)
    return fit(o, [(-10, -50), (190, 84)], 4, z)
def stairs(add_=False, z=1.0):
    """階段の照明のスイッチ"""
    o = tx(-50, 0, '電球 →', 13, b=True) + dt((0, 0), INK, 4) + dt((170, 0), INK, 4) + tx(222, 0, '→ 電池', 13, b=True) + ln((-20, 0), (0, 0), INK, 2) + ln((170, 0), (194, 0), INK, 2)
    for x, y, n in ((50, -30, 'A'), (50, 30, 'B'), (120, -30, 'C'), (120, 30, 'D')): o += dt((x, y), INK, 4) + tx(x, y - 13 if y < 0 else y + 14, n, 14, b=True)
    s = -1 if add_ else 1; o += ln((0, 0), (48, 29 * s), ORG, 4) + ln((170, 0), (122, 29 * s), ORG, 4) + ln((50, 30), (120, 30), INK, 2.4) + (ln((50, -30), (120, -30), RED, 4) if add_ else '') + tx(85, -56 if add_ else 60, 'A−Cをつなぐと、ここも通れる' if add_ else 'B−Dの道を通って、つく', 12.5, RED, b=True)
    return fit(o, [(-84, -64), (252, 66)], 4, z)
def ringmag(z=1.0):
    """真上から見た磁力線（時計回り・内側ほどせまい）"""
    o = f'<rect x="-86" y="-70" width="172" height="140" fill="#fff" stroke="{INK}"/>' + ''.join(ci((0, 0), r, BLU, 2) + pg([(r + 5, -5), (r - 5, -5), (r, 6)], RED, RED, .5) + pg([(-r - 5, 5), (-r + 5, 5), (-r, -6)], RED, RED, .5) for r in (12, 28, 54)) + dt((0, 0), INK, 4) + tx(0, -80, '北', 12.5) + tx(98, 0, '東', 12.5) + tx(-98, 0, '西', 12.5) + tx(0, 82, '南', 12.5)
    return fit(o, [(-108, -88), (108, 90)], 4, z)
