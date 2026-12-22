"""理科の図の部品：天気（気圧・天気図・前線・雲・湿度・日本の四季）"""
from rg import *
WC = {'快晴': '', '晴れ': '|', 'くもり': 'o', '雨': '#', '雪': '*'}
D16 = dict(zip('北 北北東 北東 東北東 東 東南東 南東 南南東 南 南南西 南西 西南西 西 西北西 北西 北北西'.split(), range(16)))
def wsym(p, w, r=9, c=INK):
    x, y = p; o = ci(p, r, c, 1.8, INK if w == '雨' else '#fff')
    if w == '晴れ': o += ln((x, y - r), (x, y + r), c, 1.8)
    if w == 'くもり': o += ci(p, r * .5, c, 1.6)
    if w == '雪': o += ''.join(ln(pol(p, r, a), pol(p, r, a + 180), c, 1.6) for a in (90, 30, 150))
    return o
def tenki(w, d=None, f=0, hl='', z=1.0, u=1.0, note=True):
    """天気図の記号。w＝天気、d＝風向、f＝風力、hl に 天/向/力"""
    on = lambda k: k in hl; o = ''.join(ln(pol((0, 0), 16, a), pol((0, 0), 62, a), '#B9C9DA', .9, '3 3') for a in [i * 22.5 for i in range(16)]); r = 13
    if d:
        a = 90 - D16[d] * 22.5; L = 62; e = pol((0, 0), L, a); o += ln(pol((0, 0), r, a), e, RED if on('向') else INK, 3)
        for k in range(f): q = pol((0, 0), L - k % 6 * 8.5, a); v = pol((0, 0), 19, a - 62 if k < 6 else a + 62); o += ln(q, (q[0] + v[0], q[1] + v[1]), RED if on('力') else INK, 2.4)
    o += wsym((0, 0), w, r, RED if on('天') else INK) + tx(0, -76, '北', 12) + (tx(84, -30, f'天気：{w}', 13, RED if on('天') else INK, 'start', b=on('天')) + (tx(84, -8, f'風向：{d}', 13, RED if on('向') else INK, 'start', b=on('向')) + tx(84, 14, f'風力：{f}', 13, RED if on('力') else INK, 'start', b=on('力')) if d else '') if note else '')
    return fit(o, [(-70, -82), (180 if note else 70, 70)], 4, z)
def symb(hl='', z=1.0, names='快晴 晴れ くもり 雨 雪'):
    o = ''
    for k, n in enumerate(names.split()): on = n in hl; o += (f'<rect x="{k * 56 - 26}" y="-22" width="52" height="60" rx="7" fill="{FY}"/>' if on else '') + wsym((k * 56, 0), n, 13, RED if on else INK) + tx(k * 56, 28, n, 13, RED if on else INK, b=on)
    return fit(o, [(-28, -24), (len(names.split()) * 56 - 28, 38)], 4, z)
def dir16(d='北東', z=1.0):
    a = 90 - D16[d] * 22.5; o = ci((0, 0), 52, GRY, 1) + ''.join(tx(*pol((0, 0), 66 if k % 4 else 64, 90 - k * 22.5), n, 13 if k % 4 == 0 else 9.5, RED if n == d else INK, b=k % 4 == 0 or n == d) for n, k in D16.items() if k % 2 == 0 or n == d) + arrow(pol((0, 0), 50, a), pol((0, 0), 4, a), RED, 5, 10) + dt((0, 0), INK, 4)
    return fit(o + tx(0, 92, f'{d} から ふいてくる → 風向は「{d}」', 12.5, RED, b=True), [(-120, -76), (120, 98)], 4, z)
def swirl(x, y, k, on=False, s=1.0):
    """高（下降・時計回りにふき出す）／低（上昇・反時計回りにふきこむ）"""
    hi = k == '高'; c = BLU if hi else '#D0457A'; o = ell((x, y), 50 * s, 13 * s, GRY, 1.2) + ell((x, y), 30 * s, 8 * s, GRY, 1.2)
    for a in (-7, 7): o += arrow((x + a, y - 52 * s), (x + a, y - 8), c, 4.4, 8) if hi else arrow((x + a, y - 6), (x + a, y - 52 * s), c, 4.4, 8)
    for a in (20, 160, 250, 320): p, q = pol((x, y), 20 * s, a), pol((x, y), 58 * s, a - 28 if hi else a + 28); p, q = (p[0], y + (p[1] - y) * .3), (q[0], y + (q[1] - y) * .34); q0 = pol((x, y), 58 * s, a - 28); o += arrow(p, q, c, 3, 7) if hi else arrow(q, p, c, 3, 7)
    return o + tx(x, y + 30, k + '気圧', 14, RED if on else INK, b=True)
def hilo(hl='', z=1.0, text=True):
    """高気圧・低気圧のまわりの風と気流。hl に 高/低/降/昇/風/雲"""
    on = lambda k: k in hl; o = swirl(0, 0, '高', on('高')) + swirl(168, 0, '低', on('低')) + path('M148,-62 q-14,-14 4,-20 q6,-16 22,-8 q18,-4 14,14 q8,14 -10,14 Z', '#E9EEF3', RED if on('雲') else GRY, 2.4 if on('雲') else 1.3) + arrow((58, 8), (112, 8), RED if on('風') else ORG, 4, 8)
    if text: o += lab(0, -64, '下降気流', on('降'), 12.5) + lab(212, -34, '上昇気流', on('昇'), 12.5, 'start') + lab(0, 48, '晴れやすい', False, 12) + lab(168, 48, '雲ができ、雨がふりやすい', on('雲'), 12) + lab(85, -8, '風', on('風'), 13)
    return fit(o, [(-62, -84), (264, 56)], 4, z)
def toatsu(hl='', z=1.0, gap=False):
    """等圧線の間隔と風の強さ"""
    o = ''.join(path(f'M{x},-44 Q{x - 20},0 {x},44', c=NAV, w=1.8) for x in (0, 11, 22, 33)) + ''.join(path(f'M{x},-44 Q{x - 20},0 {x},44', c=NAV, w=1.8) for x in (120, 152, 184)) + arrow((-26, 0), (44, 0), RED, 5, 10) + arrow((118, 0), (150, 0), BLU, 3, 6) + tx(12, 60, '間隔がせまい → 強い風', 13, RED, b=True) + tx(152, 60, '広い → 弱い風', 13, b=True)
    return fit(o, [(-62, -46), (202, 68)], 4, z)
def isob(marks=(), z=1.0, kind='高', lines=None, note=''):
    """等圧線を数える図。lines=[(値, 半径)]、marks=[(名前, 半径, 角度)]"""
    L = lines or ([(1020, 22), (1016, 40), (1012, 58), (1008, 76)] if kind == '高' else [(996, 22), (1000, 40), (1004, 58), (1008, 76)]); o = ''
    for v, r in reversed(L): o += ell((0, 0), r * 1.25, r, NAV, 3 if v % 20 == 0 else 1.6) + tx(0, r - 1, str(v), 12, NAV, b=v % 20 == 0, bg=True)
    o += tx(0, 0, kind, 15, RED if kind == '高' else BLU, b=True)
    for n, r, a in marks: p = (r * 1.25 * math.cos(math.radians(a)), -r * math.sin(math.radians(a))); o += dt(p, RED, 5) + tx(p[0] + (13 if p[0] >= 0 else -13), p[1] - 8, n, 14, RED, b=True, bg=True)
    R = L[-1][1] if L[-1][1] > L[0][1] else L[0][1]; return fit(o + (tx(0, R + 18, note, 12.5, RED, b=True) if note else ''), [(-R * 1.25 - 12, -R - 4), (R * 1.25 + 12, R + (24 if note else 6))], 4, z)
def fsym(k, x=0, y=0, w=110, c=None):
    """前線の記号"""
    o = ln((x, y), (x + w, y), INK, 2.4); n = 4
    for i in range(n):
        q = x + w * (i + .5) / n; t = lambda s, f: pg([(q - 8, y), (q + 8, y), (q, y + s * 12)], f, f, .5); h = lambda s, f: path(f'M{q - 8},{y} A8,8 0 0,{1 if s < 0 else 0} {q + 8},{y} Z', f, f, .5)
        o += {'寒冷': lambda: t(1, BLU), '温暖': lambda: h(-1, RED), '停滞': lambda: t(1, BLU) if i % 2 else h(-1, RED), '閉塞': lambda: t(-1, '#7B2D8E') if i % 2 else h(-1, '#7B2D8E')}[k]()
    return o
def fsyms(hl='', z=1.0):
    o = ''
    for j, k in enumerate(('温暖', '寒冷', '停滞', '閉塞')): x, y = j % 2 * 150, j // 2 * 62; on = k in hl; o += (f'<rect x="{x - 10}" y="{y - 20}" width="130" height="56" rx="7" fill="{FY}"/>' if on else '') + fsym(k, x, y) + tx(x + 55, y + 26, k + '前線', 13.5, RED if on else INK, b=on)
    return fit(o, [(-12, -22), (272, 98)], 4, z)
def front(k='寒冷', hl='', z=1.0, W=230):
    """前線の断面。hl に 面/線/雲/雨/昇/寒/暖"""
    on = lambda t: t in hl; cc, wc = '#CFE3F6', '#FBDCCB'; o = f'<rect x="0" y="-104" width="{W}" height="104" fill="{wc}"/>'; cl = lambda d, s: path(d, '#EEF1F5', RED if s else GRY, 2.4 if s else 1.3)
    if k == '寒冷':
        o += path('M0,0 L0,-84 C70,-78 112,-50 120,0 Z', cc, 'none') + path('M0,-84 C70,-78 112,-50 120,0', c=RED if on('面') else INK, w=3 if on('面') else 1.8) + cl('M92,-34 q-10,-14 2,-22 q-12,-16 6,-24 q-2,-18 18,-18 q20,-6 26,10 q14,8 4,22 q8,16 -8,22 q2,10 -12,10 Z', on('雲')) + ''.join(ln((x, -22), (x - 3, -4), BLU, 1.6) for x in range(88, 122, 7)) + arrow((22, -20), (84, -20), BLU, 6, 11) + arrow((176, -16), (134, -46), RED, 5, 10)
        o += lab(44, -36, '寒気（重い）', on('寒'), 12.5) + lab(192, -10, '暖気', on('暖'), 12.5) + lab(126, -66, '積乱雲', on('雲'), 12) + lab(200, -70, '強い', on('昇'), 12) + lab(200, -55, '上昇気流', on('昇'), 12); t = '寒気がもぐりこんで、暖気をおし上げる'
    elif k == '温暖':
        o += path(f'M70,0 L{W},-74 L{W},0 Z', cc, 'none') + ln((70, 0), (W, -74), RED if on('面') else INK, 3 if on('面') else 1.8) + cl('M96,-16 q-2,-14 14,-14 q8,-14 24,-10 q12,-14 28,-10 q14,-14 30,-10 q14,-10 26,-8 l0,8 Z', on('雲')) + ''.join(ln((x, -(x - 70) * .4 + 4), (x - 3, -4), BLU, 1.3) for x in range(104, 172, 9) if (x - 70) * .46 > 12) + arrow((14, -14), (92, -38), RED, 6, 11) + arrow((182, -12), (216, -12), BLU, 5, 10)
        o += lab(34, -48, '暖気', on('暖'), 12.5) + lab(196, -28, '寒気', on('寒'), 12.5) + lab(140, -66, '乱層雲（広い）', on('雲'), 12); t = '暖気が、寒気の上をゆっくり はい上がる'
    else:
        o += path(f'M0,0 L0,-84 C70,-74 106,-44 115,0 Z', cc, 'none') + path('M0,-84 C70,-74 106,-44 115,0', c=INK, w=1.8) + cl('M86,-52 q0,-18 20,-16 q12,-14 30,-4 q16,4 8,18 q-4,10 -16,8 l-30,2 q-12,0 -12,-8 Z', on('雲')) + ''.join(ln((x, -40), (x - 3, -8), BLU, 1.4) for x in range(98, 142, 8)) + arrow((26, -20), (92, -20), BLU, 6, 11) + arrow((206, -20), (136, -20), RED, 6, 11) + lab(46, -36, '寒気', on('寒'), 12.5) + lab(182, -36, '暖気', on('暖'), 12.5); t = '同じくらいの強さ → ほとんど動かない'
    x = {'寒冷': 120, '温暖': 70, '停滞': 115}[k]; o += ln((0, 0), (W, 0), INK, 3) + dt((x, 0), RED if on('線') else INK, 5) + lab(x, 14, k + '前線', on('線'), 13)
    if on('面'): o += tx(30, -94, '前線面', 13, RED, b=True)
    return fit(o + tx(W / 2, 32, t, 12.5, RED, b=True), [(-6, -106), (W + 6, 38)], 4, z)
def lowf(hl='', z=1.0, pts_=()):
    """温帯低気圧と前線（上から見た図）。hl に 寒冷/温暖/進/通"""
    on = lambda t: t in hl; o = path('M0,0 L-58,70 L-30,86 L60,82 L96,34 Z', '#FBDCCB', 'none') + ''.join(ell((0, 0), 26 * k * 1.15, 20 * k, GRY, 1.1) for k in (1, 2, 3))
    def fr(P, k, c, side):
        s = path('M' + ' L'.join(f'{x},{y}' for x, y in P), c=c, w=3 if on(k) else 2.4)
        for a, b in zip(P, P[1:]):
            m = mid(a, b); u = norm(sub(b, a)); n = (-u[1] * side, u[0] * side); p, q = add(m, mul(u, -7)), add(m, mul(u, 7)); s += pg([p, q, add(m, mul(n, 12))], c, c, .5) if k == '寒冷' else path(f'M{p[0]:.1f},{p[1]:.1f} A7,7 0 0,{1 if side < 0 else 0} {q[0]:.1f},{q[1]:.1f} Z', c, c, .5)
        return s
    o += fr([(0, 0), (-14, 24), (-34, 48), (-60, 72)], '寒冷', BLU, -1) + fr([(0, 0), (28, 8), (62, 22), (96, 36)], '温暖', RED, -1) + tx(0, -12, '低', 15, BLU, b=True) + arrow((36, -34), (84, -54), RED if on('進') else ORG, 4, 9) + lab(98, -66, '西→東へ進む', on('進'), 12) + lab(-94, 84, '寒冷前線', on('寒冷'), 13) + lab(124, 50, '温暖前線', on('温暖'), 13) + tx(24, 58, '暖気', 13, '#B0402A', b=True) + tx(-66, 14, '寒気', 13, BLU, b=True) + tx(66, -12, '寒気', 13, BLU, b=True)
    for n, x, y in pts_: o += dt((x, y), RED, 5) + tx(x + 12, y - 9, n, 15, RED, b=True, bg=True)
    return fit(o, [(-128, -76), (156, 92)], 4, z)
def pass_(k='寒冷', z=1.0):
    """前線の通過：前と後"""
    R = {'寒冷': (('雨', '強い雨が短い時間'), ('気温', '下がる'), ('風', '北寄りに変わる'), ('雲', '積乱雲')), '温暖': (('雨', 'おだやかな雨が長い時間'), ('気温', '上がる'), ('風', '南寄りに変わる'), ('雲', '乱層雲'))}[k]
    return '<table class="tb"><tr><th colspan="2">' + k + '前線が通ると…</th></tr>' + ''.join(f'<tr><th>{a}</th><td>{"<b class=r>" + b + "</b>"}</td></tr>' for a, b in R) + '</table>'
def westerly(hl='', z=1.0):
    o = path('M-100,0 A100,100 0 0,1 100,0 Z', '#CDE9F7', INK, 1.6) + path('M-50,-20 q10,-40 40,-46 q30,10 14,30 q-14,26 -54,16 Z', '#B9D59B', 'none') + path('M-104,-44 C-70,-70 -50,-20 -16,-46 S40,-66 62,-40 S96,-54 104,-44', c=RED if '偏' in hl or not hl else ORG, w=4.4) + pg([(112, -40), (98, -36), (102, -52)], RED, RED) + tx(0, 12, '赤道', 12.5) + tx(0, -112, '北極', 12.5) + tx(10, -78, '偏西風（西 → 東）', 14, RED, b=True, bg=True)
    if '天' in hl: o += tx(0, 32, '日本の天気は、西から東へ変わる', 13, RED, b=True)
    return fit(o, [(-116, -118), (120, 38 if '天' in hl else 18)], 4, z)
def sun(z=1.0):
    """太陽のエネルギー：赤道と極"""
    o = ci((0, 0), 50, INK, 1.6, '#CDE9F7') + ''.join(arrow((-150, y), (-math.sqrt(max(1, 2500 - y * y)) - 3, y), ORG, 2.4, 6) for y in (-44, -36, -10, 0, 10, 36, 44)) + tx(20, 0, '赤道', 12.5, b=True) + tx(14, -36, '極', 12.5, b=True) + tx(-158, 0, '太陽', 13, ORG, 'end', b=True) + tx(60, 0, '光がまっすぐ → 多い（あたたかい）', 12, RED, 'start', b=True) + tx(60, -38, '光がななめ → 少ない（寒い）', 12, BLU, 'start', b=True)
    return fit(o, [(-190, -54), (262, 54)], 4, z)
JP = 'M22,-46 q18,0 14,14 q-12,8 -18,-2 Z M12,-26 L20,-8 L8,8 L-24,16 L-30,10 L0,0 L4,-24 Z M-34,18 l10,2 l-6,14 l-8,-4 Z'
def kidan(hl='', z=1.0):
    """日本のまわりの気団。hl に シベリア/オホーツク/小笠原"""
    o = pg([(-130, -84), (130, -84), (130, 84), (-130, 84)], '#EAF5FC', NAV, 1.4) + path('M-130,-84 L-20,-84 L-40,-40 L-60,-10 L-92,20 L-130,30 Z', '#E9E4CF', 'none') + f'<g transform="translate(-6,2)">{path(JP, "#A9CF8E")}</g>'
    for n, x, y, rx, ry, c, t in (('シベリア', -82, -52, 44, 26, '#BFDDF5', '冷たい・乾燥'), ('オホーツク海', 82, -56, 44, 24, '#CFEAD8', '冷たい・しめっている'), ('小笠原', 74, 54, 50, 26, '#FBD3B5', 'あたたかい・しめっている')): on = n[:4] in hl or n in hl; o += ell((x, y), rx, ry, RED if on else GRY, 2.8 if on else 1.2, fill=c) + tx(x, y - 5, n + '気団', 12, RED if on else INK, b=True) + tx(x, y + 10, t, 9.5 if len(t) < 9 else 8, RED if on else INK, b=on)
    return fit(o, [(-130, -84), (130, 84)], 4, z)
def kisetsu(s='冬', z=1.0):
    """季節風。冬：大陸（高）→ 海（低）、夏：海（高）→ 大陸（低）"""
    w = s == '冬'; o = pg([(-130, -70), (130, -70), (130, 74), (-130, 74)], '#DCEFFA', NAV, 1.4) + path('M-130,-70 L-10,-70 L-34,-30 L-60,0 L-92,26 L-130,34 Z', '#E9E4CF', 'none') + f'<g transform="translate(4,2)">{path(JP, "#A9CF8E")}</g>' + tx(-84, -30, ('冷たい' if w else 'あたたかい') + '大陸', 12.5, BLU if w else RED, b=True) + tx(-84, -12, '高気圧' if w else '低気圧', 14, b=True) + tx(84, 40, ('あたたかい' if w else '冷たい') + '海', 12.5, RED if w else BLU, b=True) + tx(84, 58, '低気圧' if w else '高気圧', 14, b=True)
    o += arrow((-46, -36), (52, 34), BLU, 9, 15) if w else arrow((56, 38), (-42, -32), RED, 9, 15); return fit(o + tx(0, 90, f'{s}：{"北西" if w else "南東"}の季節風（高気圧 → 低気圧）', 13, RED, b=True), [(-132, -72), (132, 96)], 4, z)
def umikaze(k='昼', z=1.0):
    """海風・陸風"""
    d = k == '昼'; o = f'<rect x="-120" y="-64" width="240" height="64" fill="{"#E3F2FB" if d else "#3C4A72"}"/>' + path('M-120,40 L-120,-22 Q-70,-30 -20,0 L0,6 L0,40 Z', '#B9D59B') + path('M0,6 L120,6 L120,40 L-20,40 L0,6 Z', '#7FBCE0', '#5FA8CC'); t = INK if d else '#fff'
    o += (ci((96, -44), 11, ORG, 2, '#FFD257') if d else path('M96,-56 a12,12 0 1,0 10,18 a10,10 0 0,1 -10,-18 Z', '#FFE79A', 'none')) + tx(-70, 14, '陸', 15, b=True) + tx(-70, 30, 'あたたかい' if d else '冷たい', 12, RED if d else BLU, b=True) + tx(62, 18, '海', 15, b=True) + tx(62, 34, '冷たい' if d else 'あたたかい', 12, '#123' if d else RED, b=True) + (arrow((50, -14), (-30, -14), RED, 7, 12) if d else arrow((-30, -14), (50, -14), '#FFD257', 7, 12)) + arrow((-70, -26) if d else (70, -4), (-70, -54) if d else (70, -44), '#D0457A', 4, 8) + tx(10, -32, '海風' if d else '陸風', 16, RED if d else '#FFE79A', b=True)
    return fit(o + tx(0, 56, ('昼：海 → 陸（海風）' if d else '夜：陸 → 海（陸風）'), 13.5, RED, b=True), [(-122, -66), (122, 62)], 4, z)
def heat(z=1.0):
    """陸と海のあたたまり方"""
    return vsf(('陸（岩石）', 'あたたまりやすい', '冷めやすい'), ('海（水）', 'あたたまりにくい', '冷めにくい'), 0)
def wmap(k, z=1.0, hl=''):
    """季節の天気図の略図。冬・つゆ・夏・春"""
    o = pg([(-110, -72), (110, -72), (110, 72), (-110, 72)], '#F4FAFE', NAV, 1.4) + f'<g transform="translate(0,2) scale(1.1)">{path(JP, "#CFE3BE", "#7a9a6a", 1)}</g>'; H = lambda x, y: tx(x, y, '高', 20, RED, b=True); Lw = lambda x, y: tx(x, y, '低', 20, BLU, b=True)
    if k == '冬': o += ''.join(path(f'M{x},-72 C{x + 8},-20 {x - 10},20 {x - 4},72', c=NAV, w=1.5) for x in range(-44, 74, 15)) + H(-84, -10) + Lw(88, -14); t = '西高東低（等圧線がたて・せまい）'
    elif k == 'つゆ': o += path('M-110,34 C-60,40 -30,18 10,22 S70,8 110,2', c=INK, w=2.4) + ''.join(pg([(x - 7, y), (x + 7, y), (x, y + 11)], BLU, BLU, .5) if j % 2 else path(f'M{x - 7},{y} A7,7 0 0,1 {x + 7},{y} Z', RED, RED, .5) for j, (x, y) in enumerate(((-88, 36), (-60, 34), (-32, 25), (-4, 21), (26, 21), (56, 12), (86, 5)))) + H(70, -44) + H(60, 52); t = '停滞前線（梅雨前線）がのびる'
    elif k == '夏': o += ''.join(ell((86, 50), a, b, NAV, 1.5) for a, b in ((34, 22), (74, 44), (116, 70))) + H(86, 50) + Lw(-70, -48); o = o; t = '南高北低（南の海の高気圧がおおう）'
    else: o += ''.join(ell((x, y), a, b, NAV, 1.5) for x, y in ((-66, 8), (74, 14)) for a, b in ((18, 14), (32, 24))) + ''.join(ell((4, -26), a, b, NAV, 1.5) for a, b in ((14, 12), (26, 22))) + H(-66, 8) + H(74, 14) + Lw(4, -26) + arrow((-30, 60), (40, 60), ORG, 4, 8); t = '高気圧と低気圧が、かわるがわる通る'
    o = f'<clipPath id="wm{k}"><rect x="-111" y="-73" width="222" height="146"/></clipPath><g clip-path="url(#wm{k})">{o}</g>'; return fit(o + tx(0, 88, {'春': '春・秋'}.get(k, k) + '：' + t, 12.5, RED, b=True), [(-124, -74), (124, 94)], 4, z)
def fuyu(hl='', z=1.0):
    """冬の季節風と天気"""
    on = lambda t: t in hl; o = path('M-160,20 L-116,20 L-100,34 L-20,34 L8,-6 L24,-22 L40,-6 L70,34 L150,34 L150,50 L-160,50 Z', '#C9A97A') + path('M-104,30 L-18,30 L-14,34 L-100,34 Z M68,30 L150,30 L150,34 L70,34 Z', '#6FB4DC', '#5FA8CC') + arrow((-156, -2), (-112, -2), BLU, 5, 9) + arrow((-64, 0), (-8, -26), BLU, 5, 9) + arrow((46, -26), (96, 4), ORG, 5, 9) + path('M-34,-30 q-8,-14 10,-16 q4,-18 24,-12 q18,-10 26,6 q16,4 6,18 q-2,8 -14,8 l-40,2 q-12,0 -12,-6 Z', '#EEF1F5', GRY) + ''.join(tx(x, y, '＊', 11, BLU, b=True) for x, y in ((-22, -18), (-10, -8), (2, -20))) + ''.join(arrow((x, 28), (x, 8), '#5FA8CC', 2, 5) for x in (-88, -74, -50)) + ci((126, -42), 11, ORG, 2, '#FFD257')
    o += tx(-138, 40, '大陸', 12, '#fff', b=True) + tx(-58, 42, '日本海', 12, '#fff', b=True) + tx(24, 40, '日本列島', 12, '#fff', b=True) + tx(114, 42, '太平洋', 12, '#fff', b=True) + tx(-134, -18, '乾いた風', 12, RED if on('乾') else INK, b=True) + lab(-84, -46, 'A しめった風', on('A'), 12.5) + lab(82, -34, 'B 乾いた風', on('B'), 12.5) + lab(-70, 66, '日本海側：雪', on('雪'), 13) + lab(100, 66, '太平洋側：晴れ', on('晴'), 13)
    return fit(o, [(-162, -62), (152, 72)], 4, z)
def taifu(z=1.0, hl=''):
    o = pg([(-90, -74), (110, -74), (110, 74), (-90, 74)], '#EAF5FC', NAV, 1.4) + f'<g transform="translate(10,-20)">{path(JP, "#A9CF8E")}</g>' + path('M70,62 C10,50 -40,40 -36,10 C-30,-20 20,-30 70,-62', c=RED, w=4) + pg([(78, -68), (62, -64), (72, -52)], RED, RED) + ''.join(arc((-34, 24), r, 20, 250, BLU, 3) for r in (6, 12, 18)) + arrow((-84, -52), (-30, -52), ORG, 6, 11) + tx(-54, -66, '偏西風', 13, ORG, b=True) + tx(-62, 50, '台風', 14, BLU, b=True) + tx(56, 40, 'はじめは北西へ', 11)
    return fit(o + tx(10, 90, '偏西風に流されて、東寄りに進路を変える', 12.5, RED, b=True), [(-112, -76), (132, 96)], 4, z)
def move1(z=1.0, a='高', b='低'):
    o = arrow((-100, -30), (100, -30), ORG, 6, 11) + tx(0, -46, '偏西風', 13, ORG, b=True) + tx(-104, 10, '西', 14, b=True) + tx(104, 10, '東', 14, b=True)
    for x, t in ((-64, '高'), (0, '低'), (64, '高')): o += ell((x, 10), 24, 18, NAV, 1.6, fill='#fff') + tx(x, 10, t, 16, RED if t == '高' else BLU, b=True)
    return fit(o + tx(0, 46, '晴れ → 雨 → 晴れ …と、短い周期で変わる', 13, RED, b=True), [(-132, -56), (132, 52)], 4, z)
# ---------------- 大気圧・水
def atu(hl='', z=1.0):
    """大気圧：高い所ほど小さい"""
    o = path('M-120,40 L-30,40 L20,-34 L70,40 L120,40 L120,54 L-120,54 Z', '#A9CF8E') + ''.join(f'<rect x="{x - 13}" y="-96" width="26" height="{h}" fill="#BFE0F5" fill-opacity=".8" stroke="{BLU}"/>' for x, h in ((-80, 136), (20, 62))) + tx(-80, 26, 'A', 14, b=True) + tx(20, -46, 'B', 14, b=True) + tx(-60, -30, '空気が多い', 12, RED, 'start', b=True) + tx(40, -70, '空気が少ない', 12, BLU, 'start', b=True)
    return fit(o + tx(0, 70, '低い所ほど、上にのる空気が多い → 大気圧が大きい', 12.5, RED, b=True), [(-148, -98), (148, 76)], 4, z)
def atu2(k='A', z=1.0):
    """圧力：面積が小さいほど大きい"""
    o = ''
    for x, w, h, t, on in ((0, 34, 70, '面積が小さい', 1), (130, 76, 32, '面積が大きい', 0)): d = 16 if on else 6; o += f'<rect x="{x - 56}" y="0" width="112" height="30" fill="#F6E3A8" stroke="{INK}"/><rect x="{x - w / 2}" y="{d - h}" width="{w}" height="{h}" fill="#CBE3F7" stroke="{RED if on else INK}" stroke-width="{2.4 if on else 1.4}"/>' + arrow((x, d - h / 2 - 8), (x, d - 4), RED, 4, 8) + tx(x, 44, t, 13, RED if on else INK, b=True) + tx(x, 61, '深くへこむ（圧力 大）' if on else '圧力 小', 12)
    return fit(o, [(-62, -58), (196, 68)], 4, z)
def sokan(k, z=1.0):
    """圧力の公式の三角"""
    return hajiki(k, z, ('力(N)', '圧力', '面積'))
VP = {0: 4.8, 5: 6.8, 10: 9.4, 11: 10.0, 14: 12.1, 15: 12.8, 16: 13.6, 18: 15.4, 20: 17.3, 22: 19.4, 24: 21.8, 25: 23.1, 26: 24.4, 30: 30.4}
def vapor(t=25, w=12.8, z=1.0, note='', dew=True):
    """飽和水蒸気量のグラフ。t＝気温、w＝ふくまれている水蒸気"""
    X = lambda v: v * 7.4; Y = lambda v: -v * 4.6; c = [(0, 4.8), (5, 6.8), (10, 9.4), (15, 12.8), (20, 17.3), (25, 23.1), (30, 30.4)]; o = ln((0, 0), (X(31), 0), INK, 1.8) + ln((0, 0), (0, Y(31)), INK, 1.8) + ''.join(tx(X(v), 12, str(v), 11.5) + ln((X(v), 0), (X(v), -3)) for v in (0, 10, 20, 30)) + ''.join(tx(-6, Y(v), str(v), 11.5, a='end') + ln((0, Y(v)), (3, Y(v))) for v in (10, 20, 30))
    if t is not None:
        m = next(a[1] + (b[1] - a[1]) * (t - a[0]) / (b[0] - a[0]) for a, b in zip(c, c[1:]) if a[0] <= t <= b[0]); o += f'<rect x="{X(t) - 9}" y="{Y(m):.1f}" width="18" height="{-Y(m):.1f}" fill="#fff" stroke="{RED}" stroke-dasharray="4 2" stroke-width="1.8"/><rect x="{X(t) - 9}" y="{Y(min(w, m)):.1f}" width="18" height="{-Y(min(w, m)):.1f}" fill="#7FBCE0" stroke="{BLU}"/>'
        if dew and w < m: d = next(a[0] + (b[0] - a[0]) * (w - a[1]) / (b[1] - a[1]) for a, b in zip(c, c[1:]) if a[1] <= w <= b[1]); o += arrow((X(t) - 10, Y(w)), (X(d) + 2, Y(w)), ORG, 2.6, 7) + ln((X(d), Y(w)), (X(d), 0), RED, 1.8, '4 3') + dt((X(d), Y(w)), RED, 4.5) + tx(X(d), 26, '露点', 12.5, RED, b=True)
    o += path('M' + ' '.join(f'{"L" if k else ""}{X(a):.1f},{Y(b):.1f}' for k, (a, b) in enumerate(c)), c=RED, w=2.4) + tx(X(17), Y(27), '飽和水蒸気量', 12.5, RED, b=True) + tx(X(31) + 4, 12, '気温(℃)', 11, NAV, 'start') + tx(-28, Y(31) - 13, '水蒸気の量(g/m³)', 11, NAV, 'start')
    return fit(o + (tx(X(15), 44, note, 12.5, RED, b=True) if note else ''), [(-34, Y(31) - 20), (X(31) + 50, 50 if note else 32)], 4, z)
def cup_(w, m, z=1.0, unit='g'):
    """コップの図：湿度＝ふくまれている量÷飽和水蒸気量"""
    H = 84; h = H * w / m; o = path(f'M-34,{-H} L-30,0 L30,0 L34,{-H}', c=INK, w=2.4) + pg([(-30 - 4 * h / H, -h), (30 + 4 * h / H, -h), (30, 0), (-30, 0)], '#7FBCE0', 'none') + ln((-34, -H), (34, -H), RED, 1.8, '4 3') + tx(44, -H, f'いっぱいで {m:g}{unit}（飽和水蒸気量）', 12.5, RED, 'start', b=True) + tx(44, -h / 2, f'今 {w:g}{unit}', 13, BLU, 'start', b=True)
    return fit(o, [(-38, -H - 8), (232, 4)], 4, z)
def cloud(hl='', z=1.0):
    """雲のでき方"""
    S = [('空気が上昇する', 'のぼる'), ('まわりの気圧が低くなる', '圧'), ('空気がふくらむ（膨張）', '膨'), ('温度が下がる', '温'), ('露点になり、水蒸気が水滴に', '露'), ('雲ができる', '雲')]; o = ''
    for k, (t, m) in enumerate(S):
        y = -k * 27; on = m in hl; W = 178; o += f'<rect x="0" y="{y - 11}" width="{W}" height="22" rx="7" fill="{FY if on else "#EEF4FB"}" stroke="{RED if on else NAV}" stroke-width="{2.2 if on else 1.2}"/>' + tx(W / 2, y, t, 12.5, RED if on else INK, b=on) + (arrow((-14, y), (-14, y - 25), ORG, 3, 7) if k < 5 else '') + ci((206, y), 5 + k * 2.2, BLU, 1.4, '#DCEFFA')
    return fit(o + path('M186,-134 q-10,-14 8,-18 q6,-14 20,-6 q16,-2 12,12 q4,12 -10,12 Z', '#EEF1F5', GRY), [(-22, -160), (232, 14)], 4, z)
def shitsu(d, w, z=1.0):
    """乾湿計：乾球 d、湿球 w"""
    o = ''; Y = lambda v: -(v - 8) * 7
    for x, v, n in ((0, d, '乾球'), (64, w, '湿球')): o += f'<rect x="{x - 9}" y="{Y(24)}" width="18" height="{Y(8) - Y(24)}" rx="8" fill="#fff" stroke="{INK}"/><rect x="{x - 3}" y="{Y(v):.1f}" width="6" height="{-Y(v):.1f}" fill="{RED}"/>' + ci((x, 4), 9, INK, 1.2, RED) + ''.join(ln((x + 9, Y(k)), (x + 14, Y(k)), INK, 1) for k in range(10, 25, 2)) + tx(x, 26, n, 13, b=True) + tx(x + 16, Y(v), f'{v:g}℃', 13, RED, 'start', b=True)
    return fit(o + tx(52, 46, f'差 ＝ {d:g} − {w:g} ＝ {d - w:g}（℃）', 13.5, NAV, b=True), [(-34, Y(24) - 4), (140, 52)], 4, z)
def shihyo(d, df, v, z=1.0, rows=None, cols=None):
    """湿度表。d＝乾球、df＝差、v＝湿度"""
    R = rows or {20: '100 91 81 73 64 56', 19: '100 90 81 72 63 54', 18: '100 90 80 71 62 53', 17: '100 90 80 70 61 51'}; C = cols or [0, 1, 2, 3, 4, 5]
    h = '<table class="tb"><tr><th>乾球(℃)＼差(℃)</th>' + ''.join(f'<th{" style=background:#FFF6B3;color:#C00000" if c == df else ""}>{float(c)}</th>' for c in C) + '</tr>'
    return h + ''.join(f'<tr><th{" style=background:#FFF6B3;color:#C00000" if k == d else ""}>{k}</th>' + ''.join(f'<td{" style=background:#FFF6B3;color:#C00000;font-weight:bold" if k == d and c == df else ""}>{x}</td>' for c, x in zip(C, s.split())) + '</tr>' for k, s in R.items()) + '</table>'
def cycle(z=1.0):
    o = path('M-120,34 L-10,34 L20,20 L60,-10 L90,14 L130,20 L130,54 L-120,54 Z', '#C9B48A') + path('M-120,30 L-14,30 L-10,34 L-14,54 L-120,54 Z', '#7FBCE0', '#5FA8CC') + ''.join(path(f'M{x - 26},-56 q-8,-14 10,-16 q6,-14 22,-6 q18,-4 16,12 q6,12 -10,12 Z', '#EEF1F5', GRY) for x in (-60, 56)) + arrow((-80, 22), (-80, -44), RED, 4, 8) + ''.join(ln((x, -48), (x - 5, -20), BLU, 1.8) for x in (48, 58, 68)) + arrow((-26, -62), (20, -62), ORG, 3, 7) + arrow((44, 14), (-6, 38), BLU, 3.4, 7) + tx(-52, -12, '蒸発', 13, RED, b=True) + tx(92, -30, '雨・雪', 13, BLU, b=True) + tx(-66, 44, '海', 13, '#fff', b=True) + tx(70, 40, '陸', 13, b=True) + ci((-108, -76), 11, ORG, 2, '#FFD257')
    return fit(o + tx(0, 70, '動かしているのは「太陽のエネルギー」', 13, RED, b=True), [(-124, -90), (132, 76)], 4, z)
def wgraph(z=1.0, hl=(7, 9), W=230):
    """寒冷前線が通ったときの気温の変化"""
    T = [(0, 16), (3, 17), (6, 17.5), (7, 21), (8, 18), (9, 9), (10, 6), (12, 4), (15, 5), (18, 3), (24, 1)]; X = lambda h: h / 24 * W; Y = lambda t: -t * 4.6
    o = f'<rect x="{X(hl[0]):.1f}" y="{Y(24):.1f}" width="{X(hl[1] - hl[0]):.1f}" height="{-Y(24):.1f}" fill="{FY}"/>' + ''.join(ln((X(h), 0), (X(h), Y(24)), '#C9D3DE', .9) + tx(X(h), 12, str(h), 11.5) for h in range(0, 25, 3)) + ''.join(ln((0, Y(t)), (W, Y(t)), '#C9D3DE', .9) + tx(-5, Y(t), str(t), 11.5, a='end') for t in (0, 5, 10, 15, 20)) + pg([(X(a), Y(b)) for a, b in T], c=RED, w=2.8, close=False) + tx(X(17), Y(12), '気温が急に下がった', 13, RED, b=True, bg=True) + tx(X(12), 28, '時刻（時）', 11.5, NAV)
    return fit(o, [(-26, Y(24) - 4), (W + 10, 34)], 4, z)
def bottle(z=1.0):
    o = ''
    for x, t, s, k in ((0, '山頂（大気圧 小）', '中と外が同じ', 0), (150, '自宅（大気圧 大）', '外からおされる', 1)):
        o += path(f'M{x - 8},-50 L{x + 8},-50 L{x + 8},-40 L{x + 20},-28 L{x + (12 if k else 20)},6 L{x + 20},38 L{x - 20},38 L{x - (12 if k else 20)},6 L{x - 20},-28 L{x - 8},-40 Z', '#DCEFFA') + ''.join(arrow((x + d * (46 if k else 38), 6), (x + d * (16 if k else 23), 6), RED, 5 if k else 2.4, 9 if k else 6) for d in (-1, 1)) + tx(x, 54, t, 12.5, RED if k else INK, b=True) + tx(x, 71, s, 12)
    return fit(o, [(-58, -54), (208, 78)], 4, z)
