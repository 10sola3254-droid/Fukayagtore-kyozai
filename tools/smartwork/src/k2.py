"""中1スマートワーク Section 73〜80（対称な図形・おうぎ形・図形の移動）"""
from fractions import Fraction as Fr
from lib import *
from d1 import *
import vz as V
PB = KM.perpbis
RD = '[[赤い線]]'
def rot(p, O, deg):      # 見た目で反時計回りに deg 度（画面は y が下向き）
    t = math.radians(deg); dx, dy = p[0] - O[0], p[1] - O[1]
    return (O[0] + dx * math.cos(t) + dy * math.sin(t), O[1] - dx * math.sin(t) + dy * math.cos(t))
def cen(P): return (sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P))
def bb(P): return ((min(p[0] for p in P) + max(p[0] for p in P)) / 2, (min(p[1] for p in P) + max(p[1] for p in P)) / 2)
def semi(c, r, fill=FB, col=INK, w=1.6, op=.6, dash=None): return arc(c, r, 0, 180, col, w, dash, fill, op=op) + ln((c[0] - r, c[1]), (c[0] + r, c[1]), col, w, dash)
def mark(p, ok, s=20): return tx(p[0], p[1], '〇' if ok else '×', s, RED if ok else BLU, b=True)
# 形（座標は問題用紙の px）
YA = [(248, 175), (321, 284), (248, 259), (175, 284)]
LJ = [(400, 172), (428, 172), (428, 258), (485, 258), (485, 285), (400, 285)]
IE = [(640, 165), (695, 207), (695, 285), (585, 285), (585, 207)]
ZZ = [(180, 467), (262, 467), (262, 482), (205, 565), (262, 565), (262, 580), (178, 580), (178, 565), (235, 482), (180, 482)]
TO = [(590, 452), (657, 452), (657, 515), (697, 515), (697, 575), (550, 575), (550, 515), (590, 515)]
YM = [(240, 172), (318, 250), (318, 277), (240, 199), (160, 277), (160, 250)]
HE = [(362, 170), (455, 170), (500, 283), (408, 283)]
NI = [(622, 172), (675, 283), (567, 283)]
HH = [(115, 877), (133, 877), (133, 937), (220, 937), (220, 877), (240, 877), (240, 1018), (220, 1018), (220, 958), (133, 958), (133, 1018), (115, 1018)]
P1 = [(565, 875), (675, 875), (648, 933), (540, 933)]; P2 = [(518, 933), (628, 933), (603, 993), (495, 993)]
SC = ((425, 572), 82)
def shp(P, *parts, pad=18, fill=FB, z=.8, more=()): return fit(pg(P, fill, op=.6) + ''.join(parts), list(P) + list(more), pad, z)
def shs(*parts, z=.8): c, r = SC; return fit(semi(c, r) + dt(c, INK, 2.2) + ''.join(parts), [(c[0] - r, c[1] - r), (c[0] + r, c[1])], 18, z)
def vax(P, x=None, c=RED):
    x = bb(P)[0] if x is None else x; ys = [p[1] for p in P]; return ln((x, min(ys) - 13), (x, max(ys) + 13), c, 2.2, '6 3')
def row3(names, figs, z=.55): return '<div style="display:flex;gap:14px;align-items:flex-end;justify-content:center">' + ''.join(f'<div style="text-align:center"><b>{n}</b><br>{shrink(f, z / .8)}</div>' for n, f in zip(names, figs)) + '</div>'
def fold(name, f, ok, why): return (f'{name}を2つに折ってみる', why + ('\n→ [[線対称]]' if ok else '\n→ 線対称ではない'), f)
def half(P, x, col=FO):    # 軸 x の左側だけ色をつける（折って重なるようす）
    L = [p for p in P if p[0] <= x + .1]; return pg(L, col, 'none', 0, op=.8) if len(L) > 2 else ''
KS = '線対称かどうかは、[[2つに折って]]たしかめる。\nぴったり重なる折り目が1本でもあれば、線対称。'
# 方眼の上で、軸に対して点をうつす／中心に対して点をうつす
def mirror_frames(g, pts_, ax, kind='v', closed=False, names=None, base=''):
    """ax＝軸の位置。pts_＝もとの点（軸の上の点はそのまま）"""
    m = lambda p: (2 * ax - p[0], p[1]) if kind == 'v' else (p[0], 2 * ax - p[1]); on = lambda p: (p[0] if kind == 'v' else p[1]) == ax
    axl = (ln(g.P(ax, -.5), g.P(ax, g.r + .5), INK, 2) + tx(g.P(ax, -.5)[0] + 9, g.P(ax, -.5)[1] + 2, 'ℓ', 13)) if kind == 'v' else (ln(g.P(-.5, ax), g.P(g.c + .5, ax), INK, 2) + tx(g.P(-.5, ax)[0], g.P(-.5, ax)[1] - 9, 'ℓ', 13))
    src = g.poly(pts_, names[0] if names else '', close=closed, fill=FB if closed else 'none'); it = []; done = ''; k = 0
    for i, p in enumerate(pts_):
        if on(p): continue
        q = m(p); f = (ax, p[1]) if kind == 'v' else (p[0], ax); n = int(abs(p[0] - f[0]) + abs(p[1] - f[1])); k += 1
        nm_ = (names[0][i], names[1][i]) if names else ('', '')
        cap = f'点{nm_[0]}から軸ℓまで [[{n}マス]] → 反対側へ {n}マスの所が {nm_[1]}' if names else f'{"上" if k == 1 else "次"}の角：軸ℓまで [[{n}マス]] → 反対側へ {n}マス'
        it.append((cap, '', g.svg(base, axl, src, done, g.cnt(p, f, BLU), g.cnt(f, q, ORG), g.dot(q, nm_[1], RED))))
        done += g.dot(q, nm_[1], RED)
    fin = g.poly([m(p) for p in pts_], '', RED, close=closed, w=2.4, fill=FO if closed else 'none')
    it.append(('うつした点を、[[もとと同じ順]]に結ぶ', '', g.svg(base, axl, src, fin, done)))
    return it, g.svg(base, axl, src), g.svg(base, axl, src, fin, done)
def tst(P, ok, z=.8):
    x = bb(P)[0]; y = max(p[1] for p in P); return shp(P, vax(P) if ok else '', mark((x, y + 24), ok), more=[(x, y + 34)], z=z)
def sq_axes(k):
    P = [(0, 0), (90, 0), (90, 90), (0, 90)]; a = ln((45, -12), (45, 102), RED, 2.2, '6 3') + ln((-12, 45), (102, 45), RED, 2.2, '6 3'); b = ln((-9, -9), (99, 99), BLU, 2.2, '6 3') + ln((99, -9), (-9, 99), BLU, 2.2, '6 3')
    return fit(pg(P, FB, op=.6) + (a if k != 1 else '') + (b if k != 0 else ''), [(-14, -14), (104, 104)], 4)
def pen_axes(n):
    c = (0, 0); V = [pol(c, 52, 90 + 72 * i) for i in range(5)]; o = pg(V, FB, op=.6)
    for i in range(n): m = mid(V[(i + 2) % 5], V[(i + 3) % 5]); o += ln(along(m, V[i], dist(m, V[i]) + 12), along(V[i], m, dist(m, V[i]) + 12), RED, 2.2, '6 3')
    return fit(o, [(-66, -66), (66, 62)], 4)
G73 = Gd(12, 11, 15, 16); M73 = mirror_frames(G73, [(6, 2), (1, 4), (3, 6), (2, 8), (6, 8)], 6)
sec(73, '線対称な図形', 'p.159', brow(S1),
 lead('次の図について、次の問いに答えなさい。', row3('アイウ', [shp(YA), shp(LJ), shp(IE)])),
 Q('(1)', '線対称な図形はどれか。', 'ア、ウ', komas([fold('ア', tst(YA, 1), 1, 'まん中のたての線で折ると、左と右が[[ぴったり重なる]]'), fold('イ', tst(LJ, 0), 0, 'たて・横・ななめ、どこで折っても重ならない'), fold('ウ', tst(IE, 1), 1, 'まん中のたての線で折ると、ぴったり重なる')]), ask='折るとぴったり重なる形を選ぶ', kg=KS),
 Q('(2)', '(1)で答えた図形に対称軸をかき入れなさい。', '下の図の' + RD, komas([('ア：いちばん上の角から、まっすぐ下へ線をひく', '折り目の線が[[対称軸]]', shp(YA, vax(YA))), ('ウ：屋根のてっぺんから、まっすぐ下へ線をひく', '左右が同じ形になる、まん中の線', shp(IE, vax(IE)))], 2), ask='折り目の線（対称軸）をかく', kg='対称軸＝ぴったり重なるときの[[折り目]]の線。\n形のまん中を通る。'),
 brow(S2),
 Q('', '次の図で、線対称な図形はどれか。また、線対称な図形には対称軸をかき入れなさい。', 'イ、ウ（対称軸は下の図の赤い線）',
   komas([fold('ア', tst(ZZ, 0), 0, 'どこで折っても重ならない\n<<半回転させると重なる形（点対称）>>'), fold('イ', shs(ln((425, 477), (425, 585), RED, 2.2, '6 3'), mark((425, 600), 1), ''), 1, 'まん中のたての線で折ると、左右の[[4分の1の円]]が重なる'), fold('ウ', tst(TO, 1), 1, '上の四角も下の四角も、まん中のたての線で折ると重なる')]),
   f=row3('アイウ', [shp(ZZ), shs(), shp(TO)]), wide=True, ask='折るとぴったり重なる形を選び、折り目をかく', kg=KS),
 brow(BU),
 Q('(1)', '右の図は、直線ℓを対称軸とする線対称な図形の一部である。図形を完成させなさい。', '下の図の' + RD, komas(M73[0], 4), f=shrink(M73[1], .6), ask='折り目ℓの反対側に、同じ形をかく',
   kg='線対称な図形は、対称軸で折ると重なる。\nだから、角の点を1つずつ、[[軸から同じ距離]]だけ反対側にうつす。', tip='角の点を1つずつうつす：軸までのマスを数えて、反対側に同じマス。'),
 lead('(2) 次の図形は線対称な図形である。対称軸をすべてかき入れなさい。'),
 Q('(2)①', '正方形', '下の図の4本の線', komas([('向かい合う[[辺のまん中]]を結ぶ線', 'たてと横で [[2本]]', sq_axes(0)), ('向かい合う[[角]]を結ぶ線（対角線）', 'ななめに [[2本]]', sq_axes(1)), ('合わせる', '2＋2＝[[4本]]', sq_axes(2))]), f=shrink(sq_axes(3).replace('stroke="#C00000"', 'stroke="none"').replace('stroke="#1769AA"', 'stroke="none"'), .5), ask='正方形の折り目を、全部かく', kg='対称軸は1本とはかぎらない。\nたて・横・ななめ、[[折り方を全部]]ためす。', tip='正方形の対称軸は4本（たて・横・ななめ2本）。'),
 Q('(2)②', '正五角形', '下の図の5本の線', komas([('1つの角から、向かいの辺のまん中へ線をひく', '左右が重なる → 対称軸 [[1本]]', pen_axes(1)), ('角は5つある。どの角からも同じ線がひける', '全部で [[5本]]', pen_axes(5))], 2), f=shrink(pen_axes(0), .5), ask='正五角形の折り目を、全部かく', kg='対称軸は1本とはかぎらない。\n正五角形は、どの角から見ても同じ形。', tip='正○角形の対称軸の数は、角の数と同じ。'),
 miss('「すべてかき入れなさい」→ 対称軸が[[2本以上]]ないか、折り方を全部ためす。\n平行四辺形・Zの形は、折っても重ならない（線対称ではない）。'))

# 74 点対称な図形
KT = '点対称かどうかは、紙を[[さかさま（180°）]]に回してたしかめる。\n回す前とぴったり同じ形に見えれば、点対称。'
def turn(P, ok, z=.8, ghost=None):
    c = bb(P); R = [rot(p, c, 180) for p in P]; y = max(p[1] for p in P + R)
    return fit(pg(P, FB, op=.6) + (ghost or pg(R, 'none', RED, 1.8, '5 3')) + dt(c, RED, 3) + mark((c[0], y + 24), ok), P + R + [(c[0], y + 34)], 18, z)
def turn_s(z=.8):
    c, r = SC; o = semi(c, r) + arc((c[0], c[1] - r), r, 180, 360, RED, 1.8, '5 3') + ln((c[0] - r, c[1] - r), (c[0] + r, c[1] - r), RED, 1.8, '5 3') + dt((c[0], c[1] - r / 2), RED, 3) + mark((c[0], c[1] + 26), 0)
    return fit(o, [(c[0] - r, c[1] - r), (c[0] + r, c[1] + 36)], 18, z)
def trn(name, f, ok, why): return (f'{name}を180°回してみる（[[赤い点線]]が回したあと）', why + ('\n→ [[点対称]]' if ok else '\n→ 点対称ではない'), f)
def ctr(P, pairs, O, body=None, z=.8, lab=(10, -10)):
    b = body or pg(P, FB, op=.6); L = ''.join(ln(a, c, RED, 1.8) + dt(a, RED, 2.6) + dt(c, RED, 2.6) for a, c in pairs)
    return [('[[対応する点]]（回すと重なる点）どうしを、2組結ぶ', '', fit(b + L, P, 18, z)), ('2本の線が交わった所が、対称の中心 [[O]]', '', fit(b + L + dt(O, RED, 3.6) + tx(O[0] + lab[0], O[1] + lab[1], 'O', 14, RED, b=True), P, 18, z))]
G74 = Gd(12, 10, 15, 16); S74 = [(2, 2), (4, 2), (6, 5), (2, 8)]
def pr_frames():
    g = G74; O = (6, 5); it = []; done = ''; src = g.poly(S74, fill=FB) + g.dot(O, 'O', INK, (.8, .6))
    for p in S74:
        if p == O: continue
        q = (12 - p[0], 10 - p[1]); dx, dy = O[0] - p[0], O[1] - p[1]
        w = f'{"右" if dx > 0 else "左"}へ{abs(dx)}、{"下" if dy > 0 else "上"}へ{abs(dy)}'
        it.append((f'角の点から O まで「{w}」→ O から[[同じだけ]]進む', '', g.svg(src, done, g.cnt(p, (O[0], p[1]), BLU), g.cnt((O[0], p[1]), O, BLU), g.cnt(O, (q[0], O[1]), ORG), g.cnt((q[0], O[1]), q, ORG), g.dot(q, '', RED))))
        done += g.dot(q, '', RED)
    fin = g.poly([(12 - p[0], 10 - p[1]) for p in S74], '', RED, FO, 2.4)
    it.append(('うつした点を、もとと同じ順に結ぶ', '', g.svg(src, fin, done)))
    return it, g.svg(src)
R74 = pr_frames()
PP = P1 + P2; OP = (584, 934)
sec(74, '点対称な図形', 'p.161', brow(S1),
 lead('次の図について、次の問いに答えなさい。', row3('アイウ', [shp(YM), shp(HE), shp(NI)])),
 Q('(1)', '点対称な図形はどれか。', 'イ', komas([trn('ア', turn(YM, 0), 0, '山の形が、さかさまの谷の形になる'), trn('イ', turn(HE, 1), 1, '回しても、もとの形に[[ぴったり重なる]]'), trn('ウ', turn(NI, 0), 0, 'とがった角が下にくる')]), ask='半回転させるとぴったり重なる形を選ぶ', kg=KT),
 Q('(2)', '(1)で答えた図形に対称の中心Oをかき入れなさい。', '下の図の点O', komas(ctr(HE, [(HE[0], HE[2]), (HE[1], HE[3])], bb(HE)), 2), ask='回すときの中心の点をかく', kg='180°回すと、角の点は[[向かい側の角]]に重なる。\n重なる点どうしを結ぶと、どの線も中心を通る。', tip='対応する点を結ぶ線を2本ひく → 交点が対称の中心。'),
 brow(S2),
 Q('', '次の図で、点対称な図形はどれか。また、点対称な図形には対称の中心Oをかき入れなさい。', 'ア（対称の中心Oは下の図）',
   komas([trn('ア', turn(ZZ, 1), 1, '回しても、もとのZの形に重なる'), trn('イ', turn_s(), 0, 'まるい方が下になる'), trn('ウ', turn(TO, 0), 0, '小さい四角が下にくる')]), komas(ctr(ZZ, [(ZZ[0], ZZ[5]), (ZZ[1], ZZ[6])], bb(ZZ)), 2, 4),
   f=row3('アイウ', [shp(ZZ), shs(), shp(TO)]), wide=True, ask='半回転させると重なる形を選び、中心をかく', kg=KT, tip='対応する点を結ぶ線を2本ひく → 交点が対称の中心。'),
 brow(BU),
 Q('(1)', '右の図は、点Oを対称の中心とする点対称な図形の一部である。図形を完成させなさい。', '下の図の' + RD, komas(R74[0], 4), f=shrink(R74[1], .6), ask='点Oの反対側に、半回転させた形をかく',
   kg='点対称な図形では、角の点は、[[Oをはさんで反対側]]の同じ距離の所にうつる。\n「Oまで右へ4、下へ3」なら、Oからさらに「右へ4、下へ3」。', tip='角の点を1つずつうつす：Oまでの道と同じ道を、Oからもう一度進む。'),
 lead('(2) 次の図形は点対称な図形である。対称の中心Oをかき入れなさい。'),
 Q('(2)①', 'Hの字の形', '下の図の点O', komas(ctr(HH, [(HH[0], HH[7]), (HH[5], HH[11])], bb(HH)), 2), f=shp(HH, z=.4), ask='回すときの中心の点をかく', kg='180°回すと、左上の角は[[右下の角]]に、右上の角は左下の角に重なる。\n重なる点どうしを結ぶ。', tip='対応する点を結ぶ線を2本ひく → 交点が対称の中心。'),
 Q('(2)②', '平行四辺形を2つつないだ形', '下の図の点O', komas(ctr(PP, [(P1[0], P2[2]), (P1[1], P2[3])], OP, pg(P1, FB, op=.6) + pg(P2, FB, op=.6), lab=(12, -9)), 2), f=fit(pg(P1, FB, op=.6) + pg(P2, FB, op=.6), PP, 14, .4), ask='回すときの中心の点をかく', kg='180°回すと、上の平行四辺形は[[下の平行四辺形]]に重なる。\n上の左上の角 ↔ 下の右下の角、のように重なる点どうしを結ぶ。', tip='対応する点を結ぶ線を2本ひく → 交点が対称の中心。'),
 miss('線対称＝[[折る]]と重なる。点対称＝[[180°回す]]と重なる。\n二等辺三角形・半円は線対称だが、点対称ではない。'))

# ===================== 75 おうぎ形と中心角
F = lambda a, b: '{{%s|%s}}' % (a, b)
def pi(c):
    c = Fr(c); return ('' if c == 1 else str(c.numerator)) + 'π' if c.denominator == 1 else F(c.numerator, c.denominator) + 'π'
def c75(n, names='', sect=1, poly=False, ang_=False, r=54, radii=True, extra='', z=1.0):
    c = (0, 0); V = [pol(c, r, 90 + 360 / n * i) for i in range(n)]; o = ''
    if sect: o += arc(c, r, 90, 90 + 360 / n * sect, sector=True, fill=FB, col='none', op=.9)
    o += ci(c, r) + (''.join(ln(c, v, INK, 1.1) for v in V) if radii else ln(c, V[0], INK, 1.3)) + dt(c) + tx(9, 9, 'O', 12)
    o += ''.join(dt(v) + tx(*pol(c, r + 11, 90 + 360 / n * i), ch, 13, b=True) for i, (v, ch) in enumerate(zip(V, names)) if ch != ' ')
    if poly: o += pg(V, 'none', RED, 2.4)
    if ang_: o += ''.join(anga(c, 90 + 360 / n * i, 90 + 360 / n * (i + 1), 15, RED, lib.fmt(360 / n) + '°', 10, lr=27) for i in range(n if ang_ is True else ang_))
    return fit(o + extra, [(-r - 16, -r - 16), (r + 16, r + 16)], 3, z)
def div75(n, names):
    return [('円の1周は [[360°]]', '', c75(n, names, 0, extra=arc((0, 0), 20, 91, 89, RED, 1.6) + tx(0, -30, '360°', 11, RED, b=True, bg=True), radii=False)),
            (f'{n}等分 → 360°を {n}つに同じ大きさで分ける', f'{F(360, n)}＝[[{360 // n}]]\n1つ分の中心角は [[{360 // n}°]]', c75(n, names, 1, ang_=True))]
def OS(P): O, A, B_ = P['O'], P['A'], P['B']; return arc(O, dist(O, B_), 0, 118, sector=True, fill=FB, op=.5)
def ax75(P):
    st = PB(P['A'], P['B'], compact=CP(), cut=cut_to(P['O'], 14))[0]
    return [S('弧の両はしを A、B として、線で結んで考える', ('seg', P['A'], P['B'], 'aux'), ('pt', P['A'], 'A', -10, -6, False), ('pt', P['B'], 'B', 11, 4, False), ruler=False)] + st
N8 = 'ABCDEFGH'
sec(75, 'おうぎ形と中心角', 'p.163', brow(S1),
 lead('右の図で、A、B、Cは円Oの円周を3等分した点である。', c75(3, 'ABC', z=.62)),
 Q('(1)', '色のついた部分の図形を何というか。', 'おうぎ形', komas([('2本の[[半径]]と[[弧]]で囲まれた形', '半径OA、半径OB、弧AB で囲まれている\n→ [[おうぎ形]]\n<<せんす（扇）をひらいた形>>', c75(3, 'ABC', extra=ln((0, 0), pol((0, 0), 54, 90), RED, 2.6) + ln((0, 0), pol((0, 0), 54, 210), RED, 2.6) + arc((0, 0), 54, 90, 210, BLU, 3)))]), ask='色のついた形の名前を答える'),
 Q('(2)', '色のついた部分の図形の中心角は何度か。', '120°', komas(div75(3, 'ABC'), 2), ask='おうぎ形のとがった所の角（中心角）を求める', kg='円の1周は360°。\n3等分なら、360°を3つに分ける。'),
 Q('(3)', 'この図を利用して正三角形をかきなさい。', '下の図の[[赤い三角形]]', komas([('A、B、C を順に[[結ぶ]]', '円周を3等分 → AB、BC、CA の長さが同じ\n→ 3辺が等しい [[正三角形]]', c75(3, 'ABC', 0, poly=True))]), ask='円を使って正三角形をかく', kg='円周を同じ長さに分けた点を結ぶと、辺の長さがそろう。', tip='円周を n等分した点を結ぶと、正n角形。'),
 brow(S2), lead('右の図で、A、B、C、D、E、Fは円Oの円周を6等分した点である。', c75(6, 'ABCDEF', z=.62)),
 Q('(1)', '色のついた部分のおうぎ形の中心角は何度か。', '60°', komas(div75(6, 'ABCDEF'), 2), ask='おうぎ形の中心角を求める', kg='円の1周は360°。\n6等分なら、360°を6つに分ける。'),
 Q('(2)', 'この図を利用して正六角形をかきなさい。', '下の図の[[赤い六角形]]', komas([('A、B、C、D、E、F を順に[[結ぶ]]', '円周を6等分 → 6つの辺の長さが同じ\n→ [[正六角形]]', c75(6, 'ABCDEF', 0, poly=True))]), ask='円を使って正六角形をかく', kg='円周を同じ長さに分けた点を結ぶと、辺の長さがそろう。', tip='円周を n等分した点を結ぶと、正n角形。'),
 brow(BU), lead('(1) 右の図の円Oについて、', c75(8, 'A', 0, radii=False, z=.62)),
 Q('(1)①', '中心角45°のおうぎ形OABをかき入れなさい。', '下の図の色のついた部分', komas([('45°は、直角（90°）の[[半分]]', '<<分度器で、OAから45°をはかる>>', c75(8, 'A C', 0, radii=False, extra=ln((0, 0), (-54, 0), GRY, 1.2, '4 3') + rm((0, 0), (0, -54), (-54, 0), 8) + ln((0, 0), pol((0, 0), 54, 135), RED, 2) + anga((0, 0), 90, 135, 18, RED, '45°', 10, lr=31))), ('半径OBをひく → [[おうぎ形OAB]]', '', c75(8, 'AB', 1, radii=False, extra=ln((0, 0), pol((0, 0), 54, 135), INK, 1.3) + anga((0, 0), 90, 135, 15, RED, '45°', 10, lr=28)))], 2), ask='中心角が45°のおうぎ形をかく', kg='中心角＝2本の半径の間の角。\nOAから45°の向きに、もう1本の半径OBをひく。'),
 Q('(1)②', '図の中にさらに、円周上に7個の点B〜Hをとって正八角形をかき入れなさい。', '下の図の[[赤い八角形]]', komas([('360°を8等分 → 45°ずつ半径をひく', F(360, 8) + '＝45\n45°ごとに、点B〜Hをとる', c75(8, N8, 1, ang_=2)), ('A〜H を順に[[結ぶ]]', '[[正八角形]]', c75(8, N8, 0, poly=True))], 2), ask='円を使って正八角形をかく', kg='正八角形 → 円周を8等分する。\n360°を8つに分けると、1つ分は45°。①のおうぎ形を8つならべる。', tip='円周を n等分した点を結ぶと、正n角形。'),
 cq('(2)', 'おうぎ形は線対称な図形である。右の図のおうぎ形に対称軸を作図しなさい。', 'O 680,958;A 628.4,860.9;B 790,958', OS, ax75, more=[(680, 848)], ask='おうぎ形の折り目の線を、作図でかく', kg='おうぎ形を2つに折ると、弧の両はし（A と B）が重なる。\nだから、[[線分ABの垂直二等分線]]が折り目（対称軸）。', tip='おうぎ形の対称軸＝弧の両はしを結ぶ線分の垂直二等分線（中心角の二等分線でもある）。'),
 miss('中心角は、[[円の中心]]にできる角。円周の上の角ではない。\n× 360°を等分の数で分けわすれる → 〇 3等分なら ' + F(360, 3) + '＝120°。'))

# ===================== 76 おうぎ形の弧の長さ・面積
def sf(r, a, t0=0, u=None, z=1.0, col=FB, lab=True):
    u = u or min(13, 78 / r); c = (0, 0); R = r * u; p0 = pol(c, R, t0); o = arc(c, R, t0, t0 + a, sector=True, fill=col, op=.6)
    if lab: o += anga(c, t0, t0 + a, 13, RED, f'{a}°', 11, lr=27 if a < 200 else 26) + dim(p0, c, f'{r}cm', 13)
    xs = [c] + [pol(c, R, t0 + a * i / 24) for i in range(25)]
    return fit(o, xs, 26 if lab else 8, z)
def whole(r, a, t0=0): c = (0, 0); R = 40; return fit(ci(c, R, GRY, 1.2, dash='4 3') + arc(c, R, t0, t0 + a, sector=True, fill=FY, op=.9) + anga(c, t0, t0 + a, 12, RED, f'{a}°', 10, lr=24), [(-R, -R), (R, R)], 8)
KF = formula('おうぎ形（半径 r、中心角 a°）', '弧の長さ＝2πr×' + F('a', 360) + '　　面積＝πr²×' + F('a', 360) + '\n<<円周・円の面積に、「360°のうちの a°ぶん」をかける>>')
def calc76(r, a, what):
    f = Fr(a, 360); fq = F(f.numerator, f.denominator)
    if what == 'L': return f'2π×{r}×{F(a, 360)}\n＝{2 * r}π×{fq} <<{F(a, 360)} を約分すると {fq} になる>>\n＝[[{pi(2 * r * f)}（cm）]]', 2 * r * f
    return f'π×{r}²×{F(a, 360)}\n＝{r * r}π×{fq} <<{r}²＝{r}×{r}＝{r * r}>>\n＝[[{pi(r * r * f)}（cm²）]]', r * r * f
def q76(no, text, r, a, exp, t0=0, both=True, what=None, f=True):
    f_ = Fr(a, 360); n_, k_ = f_.denominator, f_.numerator; fq = F(k_, n_); L, lv = calc76(r, a, 'L'); A, av = calc76(r, a, 'S'); it = []
    if what != 'S': assert lv == Fr(exp[0]), (no, lv)
    if what != 'L': assert av == Fr(exp[-1]), (no, av)
    if EZ():      # やさしい解説：円全体 → その何こ分か、を図で
        it.append((f'このおうぎ形は、円を {n_}こに分けた {k_}こ分', f'円の1周は 360°\n360° を {n_}こに等しく分けると、1こ {360 // n_}°\n{a}° は、その {k_}こ分 → 円の [[{fq}]]\n<<式で書くと {F(a, 360)}＝{fq}>>', V.pie(a, t0)))
        if what != 'S':
            it += [('まず、円[[1周]]の長さ（円周）を出す', f'円周＝直径×π\n直径＝{r}×2＝{2 * r}（cm）\n円周＝[[{2 * r}π]]（cm）\n<<公式の「2π×{r}」と同じ>>', V.circL(r)),
                   (f'弧は、円周の {fq}', f'{2 * r}π×{fq}＝[[{pi(lv)}（cm）]]\n<<1つの式にすると　2π×{r}×{F(a, 360)}>>', V.hs(V.arcon(a, t0, 46, lab='弧'), V.tape(n_, k_, f'{2 * r}π', pi(lv), '円周 ', '弧 ', W=250, each=pi(Fr(2 * r, n_)))))]
        if what != 'L':
            it += [('まず、円[[全体]]の面積を出す', f'円の面積＝π×半径×半径\n{r}×{r}＝{r * r}\n円の面積＝[[{r * r}π]]（cm²）\n<<黄色の正方形（{r}×{r}）の π こ分>>', V.circS(r)),
                   (f'おうぎ形は、円の {fq}', f'{r * r}π×{fq}＝[[{pi(av)}（cm²）]]\n<<1つの式にすると　π×{r}²×{F(a, 360)}>>', V.hs(V.pie(a, t0, 48, each=pi(Fr(r * r, n_)), deg=False), V.tape(n_, k_, f'{r * r}π', pi(av), '円の面積 ', 'おうぎ形 ', W=250, each=pi(Fr(r * r, n_)))))]
    else:
        if what != 'S': it.append(('弧の長さ＝円周×' + F('中心角', 360), L, ''))
        if what != 'L': it.append(('面積＝円の面積×' + F('中心角', 360), A, ''))
    ans = f'弧の長さ…{pi(lv)}cm　面積…{pi(av)}cm²' if what is None else (f'{pi(lv)}cm' if what == 'L' else f'{pi(av)}cm²')
    return Q(no, text, ans, komas(it, 2), f=sf(r, a, t0, z=.62) if f else '', ask={None: 'おうぎ形の弧の長さと面積を出す', 'L': 'おうぎ形の弧（カーブした線）の長さを出す', 'S': 'おうぎ形の面積を出す'}[what])
EQ1 = [('弧の長さを出す[[ことばの式]]', '弧の長さ＝円周×' + F('中心角', 360) + '\n<<円周のうち、中心角のぶんだけが弧>>', V.arcon(120, 30, 40, sector=True, lab='弧 4πcm') .replace('</svg>', anga((0, 0), 30, 150, 12, RED, 'a°', 11, lr=22) + '</svg>')),
       ('円周を出す（半径 6cm）', '円周＝直径×π\n直径＝6×2＝12（cm）\n円周＝[[12π]]（cm）', V.circL(6)),
       ('ことばの式に、数と a を入れる', '円周 → 12π、中心角 → a、弧の長さ → 4π\n[[12π×' + F('a', 360) + '＝4π]]\n<<2π×6×' + F('a', 360) + '＝4π と書いても同じ>>', V.bal('12π×' + F('a', 360), '4π'))]
EQ2 = [('両方を π でわる（π を消す）', '12π×' + F('a', 360) + '＝4π\n12×' + F('a', 360) + '＝4\n<<てんびんの両方に同じことをしても、つり合ったまま>>', V.balstep('12π×' + F('a', 360), '4π', '両方を π でわる', '12×' + F('a', 360), '4')),
       ('左がわの ' + F(12, 360) + ' を約分する', F(12, 360) + '＝' + F(1, 30) + ' だから\n' + F('a', 30) + '＝4', V.balstep('12×' + F('a', 360), '4', F(12, 360) + ' を約分', F('a', 30), '4')),
       ('両方に 30 をかける', 'a＝4×30\na＝[[120]]', V.balstep(F('a', 30), '4', '両方に 30 をかける', 'a', '120')),
       ('図でたしかめる', '弧 4π は、円周 12π の ' + F(1, 3) + '\n→ 中心角も、360° の ' + F(1, 3) + '\n' + F(360, 3) + '＝120（°）　合っている', V.hs(V.tape(3, 1, '12π', '4π', '円周 ', '弧 ', each='4π'), V.pie(120, 30, 36)))]
sec(76, 'おうぎ形の弧の長さ・面積', 'p.165', KF, brow(S1),
 lead('半径4cm、中心角90°のおうぎ形について、次のものを求めなさい。', sf(4, 90, z=.6)),
 two(q76('(1)', '弧の長さ', 4, 90, (2, 4), what='L', f=False), q76('(2)', '面積', 4, 90, (2, 4), what='S', f=False)),
 brow(S2), lead('次のようなおうぎ形の弧の長さと面積をそれぞれ求めなさい。'),
 q76('(1)', '半径6cm、中心角60°', 6, 60, (2, 6)), q76('(2)', '半径8cm、中心角135°', 8, 135, (6, 24)), q76('(3)', '半径6cm、中心角210°', 6, 210, (7, 21), t0=-30), q76('(4)', '半径12cm、中心角150°', 12, 150, (10, 60), t0=195),
 brow(BU), lead('(1) 次のようなおうぎ形の弧の長さと面積を求めなさい。'),
 q76('(1)①', '半径5cm、中心角72°', 5, 72, (2, 5)), q76('(1)②', '半径15cm、中心角240°', 15, 240, (20, 150), t0=-30),
 lead('(2) 半径が6cm、弧の長さが4πcmのおうぎ形がある。'),
 Q('(2)①', '中心角をa°として、aについての方程式をつくりなさい。', '2π×6×' + F('a', 360) + '＝4π', komas(E(EQ1, [('弧の長さの公式に、わかっている数を入れる', '弧の長さ＝2π×半径×' + F('中心角', 360) + '\n2π×[[6]]×' + F('[[a]]', 360) + '　<<半径6、中心角a>>', ''), ('それが 4π に等しい', '[[2π×6×' + F('a', 360) + '＝4π]]', '')]), 2), ask='中心角 a を使った式（方程式）をつくる', kg='わからない中心角を a とおく。\n「弧の長さ」を2通りに表す：公式で表したもの ＝ 4π。', tip='わからない数を文字でおいて、公式にあてはめる。'),
 Q('(2)②', '中心角を求めなさい。', '120°', komas(E(EQ2, [('左辺を整理する', '2π×6×' + F('a', 360) + '＝4π\n12π×' + F('a', 360) + '＝4π\n' + F('π', 30) + 'a＝4π <<' + F(12, 360) + ' を約分すると ' + F(1, 30) + ' になる>>', ''), ('両辺を π でわる', F(1, 30) + 'a＝4', ''), ('両辺に 30 をかける', 'a＝4×30\na＝[[120]]', '')])), ask='方程式を解いて、中心角を出す', kg='①の方程式を解く。\nπ は両辺にあるので、先に消す。', tip='方程式：π を消す → 分数を消す。'),
 miss('弧の長さは [[2πr]]、面積は [[πr²]] から始める。とりちがえない。\n' + F('中心角', 360) + ' は、先に[[約分]]してからかけると計算がらく。'))

# ===================== 77 いろいろな図形の周の長さ・面積
def ring(r, R, a, t0, u=14, mode=0, z=1.0, lab=True):
    """2つのおうぎ形を重ねた形。mode 0 ふつう／1 周を色分け／2 大きいおうぎ形／3 小さいおうぎ形"""
    c = (0, 0); a0, a1 = t0, t0 + a; p0, p1, q0, q1 = pol(c, r * u, a0), pol(c, r * u, a1), pol(c, R * u, a0), pol(c, R * u, a1); big = 1 if a > 180 else 0
    d = f'M{q0[0]:.1f},{q0[1]:.1f} A{R * u},{R * u} 0 {big},0 {q1[0]:.1f},{q1[1]:.1f} L{p1[0]:.1f},{p1[1]:.1f} A{r * u},{r * u} 0 {big},1 {p0[0]:.1f},{p0[1]:.1f} Z'
    o = ''
    if mode in (0, 1, 11, 12, 13): o += f'<path d="{d}" fill="{FB}" fill-opacity=".7" stroke="{INK}" stroke-width="1.5"/>' + ln(c, p0, GRY, 1, '3 2') + ln(c, p1, GRY, 1, '3 2')
    if mode in (1, 11): o += arc(c, R * u, a0, a1, RED, 3.4)
    if mode in (1, 12): o += arc(c, r * u, a0, a1, BLU, 3.4)
    if mode in (1, 13): o += ln(p0, q0, GRN, 3.4) + ln(p1, q1, GRN, 3.4)
    if mode == 2: o += arc(c, R * u, a0, a1, sector=True, fill=FO, op=.8)
    if mode == 3: o += arc(c, R * u, a0, a1, sector=True, fill='#fff', col=GRY, w=1, dash='3 2') + arc(c, r * u, a0, a1, sector=True, fill=FO, op=.8)
    if lab and r >= 5: o += anga(c, a0, a1, 14, INK, f'{a}°', 11, lr=32) + dim(p0, c, f'{r}cm', -13, size=11) + dim(c, q1, f'{R}cm', -13, size=11)      # 寸法線は外側に
    elif lab: o += (anga(c, a0, a1, 10, INK, f'{a}°', 10, lr=22 if a < 150 else 20) if a != 180 else '') + dim(p0, c, f'{r}cm', 12, size=10) + (dim(q0, p0, f'{R - r}cm', 12, size=10) if (r, R) == (3, 6) else dim(c, q1, f'{R}cm', 12, size=10))
    xs = [c] + [pol(c, R * u, a0 + a * i / 24) for i in range(25)]
    return fit(o, xs, 28 if lab else 8, z)
def per77(r, R, a, exp):
    f = Fr(a, 360); n_, k_ = f.denominator, f.numerator; fq = F(k_, n_); l1 = 2 * r * f; l2 = 2 * R * f; s = 2 * (R - r); assert (l1 + l2, s) == (Fr(exp[0]), exp[1]), (l1 + l2, s); K = (r, R, a)
    if EZ():
        g = lambda m: ring(r, R, a, T0[K], U0[K], m, .62, False)
        return [('内側の弧（[[青]]）＝半径 %dcm の円周の %s' % (r, fq), f'円周＝直径×π＝{2 * r}π\nその {fq} → {2 * r}π×{fq}＝[[{pi(l1)}]]\n<<1つの式にすると　2π×{r}×{F(a, 360)}>>', V.hs(g(12), V.tape(n_, k_, f'{2 * r}π', pi(l1), '円周 ', '青い弧 ', W=170, each=pi(Fr(2 * r, n_)), col=FB))),
                ('外側の弧（[[赤]]）＝半径 %dcm の円周の %s' % (R, fq), f'円周＝直径×π＝{2 * R}π\nその {fq} → {2 * R}π×{fq}＝[[{pi(l2)}]]\n<<1つの式にすると　2π×{R}×{F(a, 360)}>>', V.hs(g(11), V.tape(n_, k_, f'{2 * R}π', pi(l2), '円周 ', '赤い弧 ', W=170, each=pi(Fr(2 * R, n_)), col=FO))),
                ('直線（[[緑]]）が2本', f'1本の長さ＝大きい半径 − 小さい半径\n{R}−{r}＝{R - r}（cm）\n2本分：{R - r}×2＝[[{s}]]', ring(r, R, a, T0[K], U0[K], 13, 1.0, True)),
                ('まっすぐにのばして、[[全部つなぐ]]', f'{pi(l1)}＋{pi(l2)}＋{s}\n＝[[{pi(l1 + l2)}＋{s}（cm）]]\n<<π のついた数どうしをたす。{s} はそのまま>>', V.chain([(pi(l1), BLU), (pi(l2), RED), (str(R - r), GRN), (str(R - r), GRN)], f'合わせて {pi(l1 + l2)}＋{s}'))], f'（{pi(l1 + l2)}＋{s}）cm'
    return [('内側の弧（[[青]]）', f'2π×{r}×{F(a, 360)}＝{pi(l1)}', ''), ('外側の弧（[[赤]]）', f'2π×{R}×{F(a, 360)}＝{pi(l2)}', ''), ('直線（[[緑]]）が2本', f'({R}−{r})×2＝{s}', ''),
            ('全部たす', f'{pi(l1)}＋{pi(l2)}＋{s}\n＝[[{pi(l1 + l2)}＋{s}（cm）]]\n<<π のついた数どうしをたす。{s} はそのまま>>', '')], f'（{pi(l1 + l2)}＋{s}）cm'
def area77(r, R, a, exp):
    f = Fr(a, 360); n_, k_ = f.denominator, f.numerator; fq = F(k_, n_); A, b = R * R * f, r * r * f; assert A - b == Fr(exp), A - b; K = (r, R, a)
    g = lambda m, z=1.0: ring(r, R, a, T0[K], U0[K], mode=m, lab=False, z=z)
    if EZ():
        return [('大きいおうぎ形＝半径 %dcm の円の %s' % (R, fq), f'円の面積＝π×{R}×{R}＝{pi(R * R)}\nその {fq} → {pi(R * R)}×{fq}＝[[{pi(A)}]]', V.hs(g(2, .62), V.tape(n_, k_, pi(R * R), pi(A), '円の面積 ', '大 ', W=170, each=pi(Fr(R * R, n_)), col=FO))),
                ('小さいおうぎ形＝半径 %dcm の円の %s' % (r, fq), f'円の面積＝π×{r}×{r}＝{pi(r * r)}\nその {fq} → {pi(r * r)}×{fq}＝[[{pi(b)}]]', V.hs(g(3, .62), V.tape(n_, k_, pi(r * r), pi(b), '円の面積 ', '小 ', W=170, each=pi(Fr(r * r, n_)), col=FO))),
                ('大きい方から、小さい方を[[切りとる]]', f'{pi(A)}−{pi(b)}＝[[{pi(A - b)}（cm²）]]', V.oprow((g(2, .5), pi(A)), '−', (g(3, .5), pi(b)), '＝', (g(0, .5), pi(A - b))))], f'{pi(A - b)}cm²'
    return [('大きいおうぎ形', f'π×{R}²×{F(a, 360)}＝{pi(A)}', g(2)), ('小さいおうぎ形', f'π×{r}²×{F(a, 360)}＝{pi(b)}', g(3)),
            ('大きい方から小さい方をひく', f'{pi(A)}−{pi(b)}＝[[{pi(A - b)}（cm²）]]', '')], f'{pi(A - b)}cm²'
T0 = {(1, 2, 90): 45, (2, 6, 180): 0, (3, 6, 40): 0, (2, 5, 120): 0}; U0 = {(1, 2, 90): 34, (2, 6, 180): 11, (3, 6, 40): 17, (2, 5, 120): 15}
def rg(k, mode=0, z=1.0, lab=True): return ring(*k, T0[k], U0[k], mode, z, lab)
def q77(no, text, k, expP, expA, what=None):
    P, pa = per77(*k, expP); A, aa = area77(*k, expA)
    tr = [('色のついた形のまわりを、指で1周[[なぞる]]', '弧が2本（[[赤]]と[[青]]）、直線が2本（[[緑]]）', rg(k, 1))]
    if what == 'P': return Q(no, text, pa, komas(tr), komas(P, 4, 2), ask='色のついた形の、まわりの長さを出す')
    if what == 'A': return Q(no, text, aa, komas(A), ask='色のついた形の面積を出す')
    return Q(no, text, f'周の長さ…{pa}　面積…{aa}', subh('周の長さ'), komas(tr), komas(P, 4, 2), subh('面積'), komas(A, 3, 6), f=rg(k, z=.7), ask='色のついた形の、周の長さと面積を出す')
def star(mode=0, z=1.0):
    u = 24; s = 4 * u; C = [(0, 0), (s, 0), (s, s), (0, s)]; A_ = [(270, 360), (180, 270), (90, 180), (0, 90)]; o = ''
    d = f'M{s / 2},0 A{s / 2},{s / 2} 0 0,0 {s},{s / 2} A{s / 2},{s / 2} 0 0,0 {s / 2},{s} A{s / 2},{s / 2} 0 0,0 0,{s / 2} A{s / 2},{s / 2} 0 0,0 {s / 2},0 Z'
    if mode == 2: o += pg(C, FO, op=.8)
    o += f'<path d="{d}" fill="{FB if mode != 2 else FO}" fill-opacity="{.8 if mode != 3 else 0}" stroke="{RED if mode == 1 else INK}" stroke-width="{3 if mode == 1 else 1.5}"/>'
    if mode == 3: o += ''.join(arc(c, s / 2, a0, a1, sector=True, fill=FO, op=.8) for c, (a0, a1) in zip(C, A_))
    o += pg(C) + dim(C[0], C[1], '4cm', -13, size=10) + dim(C[3], C[0], '4cm', -13, size=10)
    if mode == 1: o += ln(C[0], (s / 2, 0), BLU, 2.2) + tx(s / 4, 9, '2cm', 10, BLU, b=True)
    if mode == 4: o += arc(C[0], s / 2, 270, 360, RED, 3.6) + ln(C[0], (s / 2, 0), BLU, 2.2) + tx(s / 4, 9, '2cm', 10, BLU, b=True) + rm(C[0], (9, 0), (0, 9), 7)
    return fit(o, C, 30, z)
sec(77, 'いろいろな図形の周の長さ・面積', 'p.167', KF, brow(S1),
 lead('右の図は2つのおうぎ形を重ねてできた図形である。', rg((1, 2, 90), z=.75)),
 q77('(1)', '色のついた部分の周の長さを求めなさい。', (1, 2, 90), (Fr(3, 2), 2), Fr(3, 4), 'P'), q77('(2)', '色のついた部分の面積を求めなさい。', (1, 2, 90), (Fr(3, 2), 2), Fr(3, 4), 'A'),
 brow(S2), lead('次の図で、色のついた部分の周の長さと面積をそれぞれ求めなさい。'),
 q77('(1)', '半円から小さい半円をのぞいた形（半径6cmと2cm）', (2, 6, 180), (8, 8), 16), q77('(2)', '中心角40°、半径3cmと6cmのおうぎ形を重ねた形', (3, 6, 40), (2, 6), 3),
 brow(BU),
 q77('(1)', '右の図の色のついた部分の周の長さと面積をそれぞれ求めなさい。', (2, 5, 120), (Fr(14, 3), 6), 7),
 Q('(2)', '右の図は、正方形の中に4つの半径が等しいおうぎ形をかいた図形である。色のついた部分の周の長さと面積をそれぞれ求めなさい。', '周の長さ…4πcm　面積…（16−4π）cm²',
   subh('周の長さ'), komas([('まわりは、[[弧が4本]]。直線はない', '正方形の1辺が4cm → おうぎ形の半径は 2cm\n中心角は、正方形の角だから 90°', star(1)), ('弧1本の長さ', '2π×2×' + F(90, 360) + '＝π', ''), ('4本分', 'π×4＝[[4π（cm）]]', '')] if not EZ() else [('まわりは、[[弧が4本]]。直線はない', '正方形の1辺が4cm → おうぎ形の半径は 2cm\n中心角は、正方形の角だから 90°', star(1)), ('弧1本＝半径 2cm の円周の ' + F(1, 4), '円周＝直径×π＝4π\n90° は 360° の ' + F(1, 4) + '\n4π×' + F(1, 4) + '＝[[π]]', V.hs(star(4, .62), V.tape(4, 1, '4π', 'π', '円周 ', '弧1本 ', W=150, each='π'))), ('弧4本を集めると、[[円1つ分]]', 'π×4＝[[4π（cm）]]\n<<' + F(1, 4) + ' が4つで、ちょうど1周>>', V.oprow((star(1, .5), '弧4本'), '＝', (V.circL(2, 30), '4π')))]),
   subh('面積'), komas([('正方形', '4×4＝16', star(2)), E(('おうぎ形4つ＝[[円1つ分]]', 'おうぎ形1つは、半径 2cm の円の ' + F(1, 4) + '\n4つ集めると、ちょうど円1つ\nπ×2×2＝4π', V.oprow((star(3, .55), 'おうぎ形4つ'), '＝', (V.circS(2, 30), '円1つ 4π'))), ('おうぎ形4つ', 'π×2²×' + F(90, 360) + '×4\n＝π×4＝4π <<4つ合わせると、円1つ分>>', star(3))), ('正方形からおうぎ形4つをひく', '16−4π＝[[16−4π（cm²）]]\n<<16 と 4π は、これ以上まとめられない>>', E(V.oprow((star(2, .5), '16'), '−', (star(3, .5), '4π'), '＝', (star(0, .5), '16−4π'))))], 3, 4),
   f=star(z=.7), ask='色のついた形の、周の長さと面積を出す', kg='まわりの線は、4つのおうぎ形の弧だけでできている。\n面積は「正方形 − おうぎ形4つ」。', tip='周＝弧4本。面積＝正方形−おうぎ形4つ。'),
 miss('周の長さで、[[直線の部分]]をたしわすれる。弧だけではない。\n16−4π を 12π としない（π のない数と、π のある数はまとめられない）。'))

# ===================== 78〜80 図形の移動（方眼）
def way(v):
    dx, dy = v; a = []
    if dx: a.append(f'{"右" if dx > 0 else "左"}へ{abs(dx)}')
    if dy: a.append(f'{"下" if dy > 0 else "上"}へ{abs(dy)}')
    return '、'.join(a)
def lpath(g, p, v, c=ORG):
    m = (p[0] + v[0], p[1]); q = (p[0] + v[0], p[1] + v[1]); return (g.cnt(p, m, c) if v[0] else '') + (g.cnt(m, q, c) if v[1] else '')
def slide_frames(g, tri, names, new, v, arrow=None, D=None):
    src = g.poly(tri, names, fill=FB); it = []; done = ''
    if arrow: a0 = g.arw(arrow, (arrow[0] + v[0], arrow[1] + v[1]), INK, 1.8); it.append((f'矢印を読む：[[{way(v)}マス]]', '', g.svg(src, g.arw(arrow, (arrow[0] + v[0], arrow[1] + v[1]), RED, 2.6), lpath(g, (arrow[0], arrow[1] + 1), v, BLU))))
    else: a0 = g.dot(D, 'D', INK, (-.7, -.7)); it.append((f'A から D への動き方を読む：[[{way(v)}]]', '', g.svg(src, a0, lpath(g, tri[0], v, BLU))))
    if D: a0 = ''
    for p, n, m in zip(tri, names, new):
        q = (p[0] + v[0], p[1] + v[1]); it.append((f'点{n} を「{way(v)}」動かす → [[{m}]]', '', g.svg(src, a0, done, lpath(g, p, v), g.dot(q, m, RED)))); done += g.dot(q, m, RED)
    fin = g.poly([(p[0] + v[0], p[1] + v[1]) for p in tri], new, RED, FO, 2.4)
    it.append(('D、E、F を結ぶ', '', g.svg(src, a0, fin)))
    if not EZ(): it = [it[0], ('B、C も[[同じだけ]]動かす', '', g.svg(src, a0, ''.join(lpath(g, p, v) + g.dot((p[0] + v[0], p[1] + v[1]), m, RED) for p, m in zip(tri, new)))), it[-1]]
    return it, g.svg(src, a0)
def qs(no, text, tri, v, arrow=None, D=None, g=None):
    g = g or Gd(12, 10, 15, 16); it, prob = slide_frames(g, tri, 'ABC', 'DEF', v, arrow, D)
    return Q(no, text, '下の図の[[赤い三角形]]', komas(it), f=shrink(prob, .62), ask='三角形を、まっすぐずらした図をかく', kg='平行移動では、[[どの点も同じ動き]]をする。\nAが「' + way(v) + '」なら、BもCも「' + way(v) + '」。', tip='点を1つずつ、同じ向きに同じマスだけ動かしてから結ぶ。')
B78 = pts('P 645,678;Q 748,650;A 655,718;B 600,800;C 700,818;D 758,690;E 703,772;F 803,790'); B78['X'] = (668.5, 748); B78['Y'] = (771.5, 720)
def f78(*parts, y=False, z=1.0):
    P = B78; o = pg([P[n] for n in 'ABC'], FB, op=.7) + pg([P[n] for n in 'DEF'], FB, op=.7) + arrow(P['P'], P['Q'], INK, 1.6) + ''.join(parts)
    lab = {'P': 'w', 'Q': 'e', 'A': 'nw', 'B': 'w', 'C': 's', 'D': 'n', 'E': 'sw', 'F': 'e', 'X': 'e'}
    if y: lab['Y'] = 'e'
    return fit(o + ''.join(nm(P[n], n, d, size=13, k=11, b=True) for n, d in lab.items()) + dt(P['X']) + (dt(P['Y'], RED, 3.2) if y else ''), list(P.values()), 22, z)
L78 = lambda s, c=RED, w=2.6, dash=None: ''.join(ln(B78[e[0]], B78[e[1]], c, w, dash) for e in s.split())
sec(78, '平行移動', 'p.169', brow(S1),
 qs('', '右の図の△ABCを、矢印の方向に矢印の長さだけ平行移動させてできる△DEFをかきなさい。', [(3, 3), (1, 7), (5, 8)], (5, 0), arrow=(5, 1)),
 brow(S2), lead('次の図で、△ABCを、頂点Aを点Dに移すように平行移動させてできる△DEFをかきなさい。'),
 qs('(1)', '（左の図）', [(5, 4), (1, 8), (4, 8)], (5, -2), D=(10, 2)), qs('(2)', '（右の図）', [(9, 2), (7, 5), (11, 7)], (-6, 1), D=(3, 3)),
 brow(BU), lead('右の図で、△DEFは△ABCを矢印PQの方向に線分PQの長さだけ平行移動させたものである。', f78(z=.62)),
 Q('(1)', 'この図で、線分PQと長さの等しい線分はどれか。すべて書きなさい。', '線分AD、線分BE、線分CF', komas([('もとの点と、移った点を結ぶ', 'A→D、B→E、C→F\n<<どの点も、矢印PQと同じだけ動いている>>', f78(L78('AD BE CF', RED, 2.4, '5 3'), L78('PQ', RED, 2.8))), ('どの線分も、PQ と同じ長さ', '[[AD、BE、CF]]', E(f78(L78('AD BE CF PQ', RED, 2.8), ''.join(tick(B78[e[0]], B78[e[1]], 2, BLU, 6) for e in 'AD BE CF PQ'.split()))))], 2), ask='矢印PQと同じ長さの線分をさがす', kg='平行移動では、どの点も「同じ向きに、同じ長さ」だけ動く。\nだから、[[動く前の点と動いたあとの点を結ぶ線分]]は、どれも矢印と同じ長さ。', tip='対応する点を結ぶ線分は、どれも平行で、長さが等しい。'),
 Q('(2)', '辺ABと平行な辺はどれか。', '辺DE', komas([('辺AB が動いた先をさがす', 'A→D、B→E だから、辺AB → [[辺DE]]\n<<向きを変えずにずらすので、もとの辺と平行>>', f78(L78('AB', RED, 3), L78('DE', BLU, 3)))]), ask='辺ABと同じ向きの辺をさがす', kg='平行移動は、[[向きを変えない]]。\nだから、動く前の辺と、動いたあとの辺は平行。', tip='対応する辺は平行で、長さが等しい。'),
 Q('(3)', '図の点Xはどこに移るか。移った点をYとして、その位置をかき入れなさい。', '下の図の点Y（辺DF上）', komas([('X も、矢印PQと同じ向きに、同じ長さだけ動かす', 'X は辺AC上の点 → 移った点 Y は[[辺DF]]上\nXY は PQ と平行で、長さも同じ', f78(arrow(B78['X'], B78['Y'], RED, 2.4), L78('PQ', RED, 2.8), y=True))]), ask='点Xが動いた先の点Yをかく', kg='図の中のどの点も、矢印と同じ動きをする。\nX は辺ACの上 → 動いたあとは、辺ACが動いた先（辺DF）の上。', tip='どの点も同じ動き。辺の上の点は、動いた辺の上にくる。'),
 miss('平行移動では、形の[[向きは変わらない]]。裏返したり回したりしない。\nA だけ動かして、B・C を動かしわすれない。'))

# 79 対称移動
G79 = lambda: Gd(12, 10, 15, 16)
def qm(no, text, pts_, names, ax, kind='v', shape='三角形'):
    it, prob, ans = mirror_frames(G79(), pts_, ax, kind, True, names)
    if not EZ(): it = [it[0], (f'{"・".join(names[0][1:])} も同じようにうつす', '', ans.replace('stroke-width="2.4"', 'stroke-width="0"').replace(f'fill="{FO}"', 'fill="none"')), it[-1]]
    return Q(no, text, f'下の図の[[赤い{shape}]]', komas(it), f=shrink(prob, .62), ask='折り目ℓで裏返した図をかく', kg='対称移動＝ℓを折り目にして、パタンと裏返す。\n角の点は、[[ℓから同じ距離]]の反対側にうつる。')
B79 = pts('A 670,672;B 592,748;C 632,812;D 710,672;E 788,748;F 748,812;X 642.6,772.8;Y 737.4,772.8')
def f79(*parts, y=False, z=1.0, p=False):
    P = B79; o = pg([P[n] for n in 'ABC'], FB, op=.7) + pg([P[n] for n in 'DEF'], FB, op=.7) + ln((690, 645), (690, 835), INK, 1.8) + tx(690, 636, 'ℓ', 13) + ''.join(parts)
    lab = {'A': 'nw', 'B': 'w', 'C': 's', 'D': 'ne', 'E': 'e', 'F': 's', 'X': 'w'}
    if y: lab['Y'] = 'e'
    o += ''.join(nm(P[n], n, d, size=13, k=11, b=True) for n, d in lab.items()) + dt(P['X']) + (dt(P['Y'], RED, 3.2) if y else '')
    if p: o += dt((690, 672), RED, 3) + tx(698, 662, 'P', 12, RED, b=True)
    return fit(o, list(P.values()) + [(690, 630), (690, 835)], 20, z)
L79 = lambda s, c=RED, w=2.6, dash=None: ''.join(ln(B79[e[0]], B79[e[1]], c, w, dash) for e in s.split())
R79 = lambda y: rm((690, y), (690, y - 20), (720, y), 7, RED)
sec(79, '対称移動', 'p.171', brow(S1),
 qm('', '右の図の△ABCを、直線ℓについて対称移動させてできる△DEFをかきなさい。', [(4, 3), (1, 8), (4, 8)], ('ABC', 'DEF'), 6),
 brow(S2), lead('次の図の三角形や四角形を、直線ℓについて対称移動させてできる図形をかきなさい。ただし、頂点A、B、C、Dが移った点をそれぞれE、F、G、Hとする。'),
 qm('(1)', '（三角形ABC）', [(3, 2), (1, 8), (5, 6)], ('ABC', 'EFG'), 6), qm('(2)', '（四角形ABCD。直線ℓは横の線）', [(3, 1), (5, 4), (9, 3), (10, 1)], ('ABCD', 'EFGH'), 5, 'h', '四角形'),
 brow(BU), lead('右の図で、△DEFは△ABCを直線ℓについて対称移動させたものである。', f79(z=.62)),
 Q('(1)', 'この図で、直線ℓと垂直な線分はどれか。すべて書きなさい。', '線分AD、線分BE、線分CF', komas([('もとの点と、移った点を結ぶ', 'A→D、B→E、C→F', f79(L79('AD BE CF', RED, 2.4), R79(672), R79(748), R79(812))), ('どの線分も、折り目ℓと[[直角]]に交わる', '[[AD、BE、CF]]', E(V.cap(f79(L79('AD BE CF', RED, 2.8), R79(672), R79(748), R79(812)), '3本とも ℓ と直角（⊥）', RED)))], 2), ask='折り目ℓと直角に交わる線分をさがす', kg='折り紙を折って重なる2つの点を結ぶと、その線は折り目と[[直角]]に交わる。', tip='対応する点を結ぶ線分は、対称の軸と垂直に交わる。'),
 lead('(2) □にあてはまる記号を答えなさい。'),
 Q('(2)①', 'ADと直線ℓの交点をPとすると、AP＝□', 'DP', komas([('折ると、A と D が重なる', 'AP と DP も重なる → 長さが同じ\nAP＝[[DP]]\n<<ℓは、線分ADのまん中を通る>>', f79(L79('AD', GRY, 1.4), ln(B79['A'], (690, 672), RED, 3.2), ln((690, 672), B79['D'], BLU, 3.2), p=True))]), ask='APと同じ長さの線分を答える', kg='A と D は、折り目ℓから[[同じ距離]]にある。', tip='対称の軸は、対応する点を結ぶ線分の垂直二等分線。'),
 Q('(2)②', 'BC＝□', 'EF', komas([('辺BC が移った先をさがす', 'B→E、C→F だから、辺BC → 辺EF\n裏返しても、長さは変わらない\nBC＝[[EF]]', f79(L79('BC', RED, 3.2), L79('EF', BLU, 3.2)))]), ask='辺BCと同じ長さの辺を答える', kg='移動しても、形と大きさは変わらない。\n対応する辺の長さは等しい。', tip='対応する辺の長さは等しい。'),
 Q('(3)', '図の点Xはどこに移るか。移った点をYとして、その位置をかき入れなさい。', '下の図の点Y（辺DF上）', komas([('X からℓへ[[直角に]]線をひき、同じ長さだけのばす', 'X は辺AC上の点 → 移った点 Y は[[辺DF]]上', f79(arrow(B79['X'], (690, 772.8), BLU, 2), arrow((690, 772.8), B79['Y'], ORG, 2), R79(772.8), y=True))]), ask='点Xが移った先の点Yをかく', kg='X も、ℓから同じ距離の反対側にうつる。\nX は辺ACの上 → うつったあとは、辺DFの上。', tip='ℓに垂直に進み、ℓまでと同じ長さだけ先へ。'),
 miss('ℓまでのマスは、ℓに[[直角]]な向きに数える。ななめに数えない。\n対称移動は[[裏返し]]。平行移動（ずらす）とまちがえない。'))

# 80 回転移動
def tang(O, p): return math.degrees(math.atan2(-(p[1] - O[1]), p[0] - O[0]))
def sweep(O, p, deg, c=GRN, w=1.4, dash='4 3', head=True):
    """O を中心に、p から deg 度（＋が反時計回り）回る弧と矢印"""
    r = dist(O, p); t = tang(O, p); o = arc(O, r, min(t, t + deg), max(t, t + deg), c, w, dash)
    if head:
        q = rot(p, O, deg); q0 = rot(p, O, deg - (8 if deg > 0 else -8) * 40 / max(r, 20)); u = norm(sub(q, q0)); n = (-u[1], u[0]); b = add(q, mul(u, -8))
        o += pg([q, add(b, mul(n, 4)), add(b, mul(n, -4))], c, c, .5)
    return o
def g80():
    g = Gd(12, 10, 15, 16); O, A, B_ = (6, 5), (10, 3), (10, 7); D, E_ = (4, 1), (8, 1)
    src = g.seg(A, B_, INK, 2.2) + g.dot(A, 'A', INK, (.8, -.4)) + g.dot(B_, 'B', INK, (.8, .4)) + g.dot(O, 'O', INK, (-.8, .3)) + arc(g.P(8, .9), 26, 60, 130, INK, 1.2) + pg([g.P(6.75, -.2), g.P(7.25, -.5), g.P(7.2, .1)], INK, INK, .5)
    sw = lambda p: sweep(g.P(*O), g.P(*p), 90)
    it = [('O から A への道：[[右へ4、上へ2]]', '', g.svg(src, g.cnt(O, (10, 5), BLU), g.cnt((10, 5), A, BLU))),
          ('道を[[L字ごと90°回す]] →「上へ4、左へ2」の所が D', '<<反時計回りに90°：右→上、上→左>>', g.svg(src, g.cnt(O, (10, 5), '#9DB8D6'), g.cnt((10, 5), A, '#9DB8D6'), g.cnt(O, (6, 1), ORG), g.cnt((6, 1), D, ORG), sw(A), g.dot(D, 'D', RED, (-.7, -.6)))),
          ('B も同じ：「右へ4、下へ2」→「上へ4、右へ2」の所が E', '', g.svg(src, g.dot(D, 'D', RED, (-.7, -.6)), g.cnt(O, (10, 5), '#9DB8D6'), g.cnt((10, 5), B_, '#9DB8D6'), g.cnt(O, (6, 1), ORG), g.cnt((6, 1), E_, ORG), sw(B_), g.dot(E_, 'E', RED, (.7, -.6)))),
          ('D と E を結ぶ', '', g.svg(src, g.seg(D, E_, RED, 2.8), g.dot(D, 'D', RED, (-.7, -.6)), g.dot(E_, 'E', RED, (.7, -.6))))]
    return it, g.svg(src)
def rotq(no, text, spec, deg, lab):
    P = pts(spec); O = P['O']; T3 = [P[n] for n in 'ABC']; N3 = [rot(p, O, deg) for p in T3]; way_ = '時計回り' if deg < 0 else '反時計回り'; a = abs(deg)
    al = T3 + N3 + [O] + [rot(p, O, deg * i / 8) for p in T3 for i in range(9)]
    base = pg(T3, FB, op=.7) + dt(O) + ''.join(nm(P[n], n, d, size=13, k=11, b=True) for n, d in lab.items())
    f = lambda *x: fit(base + ''.join(x), al, 18)
    D, E_, F_ = N3; nn = lambda p, s, d=(0, -1): dt(p, RED, 3) + tx(p[0] + d[0] * 11, p[1] + d[1] * 11, s, 13, RED, b=True)
    t0 = tang(O, T3[0]); ang_ = anga(O, min(t0, t0 + deg), max(t0, t0 + deg), 16, RED, f'{a}°', 11, lr=30)
    it = [('O と A を結ぶ。O に針をさして、A を通る[[弧]]をかく', '<<回しても、O からの長さは変わらない>>', f(ln(O, T3[0], BLU, 1.8), sweep(O, T3[0], deg))),
          (f'OA から{way_}に [[{a}°]] をはかる（分度器）。弧と交わった所が D', 'OD＝OA', f(ln(O, T3[0], BLU, 1.8), ln(O, D, RED, 1.8), sweep(O, T3[0], deg), ang_, nn(D, 'D'))),
          (f'B → E、C → F も、同じように {a}°回す', '', f(nn(D, 'D'), ln(O, T3[1], BLU, 1.1), ln(O, E_, RED, 1.1), sweep(O, T3[1], deg), nn(E_, 'E'), ln(O, T3[2], BLU, 1.1), ln(O, F_, RED, 1.1), sweep(O, T3[2], deg), nn(F_, 'F', (0, 1)))),
          ('D、E、F を結ぶ', '', f(pg(N3, FO, RED, 2.4, op=.7), nn(D, 'D'), nn(E_, 'E'), nn(F_, 'F', (0, 1))))]
    return Q(no, text, '下の図の[[赤い三角形]]', komas(it, 2), f=fit(base + sweep(add(O, (0, -30)), add(O, (28, -40)), 50 if deg > 0 else -50, INK, 1.2, None), T3 + [O], 18, .6), ask='三角形を、点Oを中心に回した図をかく',
             kg=f'回転移動では、どの点も O を中心に[[同じ角度]]（{a}°）だけ回る。\nO からの長さは変わらない（コンパスでとる）。', tip='1点ずつ：O と結ぶ → 弧をかく → 角度をはかる。')
B80 = pts('O 657,833;B 812,833;A 752,745;X 738,833'); B80["A'"] = rot(B80['A'], B80['O'], 80); B80["B'"] = rot(B80['B'], B80['O'], 80); B80['Y'] = rot(B80['X'], B80['O'], 80)
def f80(*parts, y=False, z=1.0):
    P = B80; O = P['O']; o = pg([O, P['A'], P['B']], FB, op=.7) + pg([O, P["A'"], P["B'"]], FB, op=.7) + sweep(O, P['A'], 80, INK, 1, None, False) + sweep(O, P['B'], 80, INK, 1, None, False) + ''.join(parts)
    lab = {'O': 'sw', 'B': 'se', 'A': 'ne', "A'": 'w', "B'": 'n', 'X': 's'}
    if y: lab['Y'] = 'w'
    o += ''.join(nm(P[n], n.replace("'", '′'), d, size=13, k=12, b=True) for n, d in lab.items()) + dt(P['X']) + (dt(P['Y'], RED, 3.2) if y else '')
    return fit(o, list(P.values()) + [rot(P['B'], O, 80 * i / 8) for i in range(9)], 22, z)
L80 = lambda a, b, c=RED, w=3: ln(B80[a], B80[b], c, w)
I80 = g80()
sec(80, '回転移動', 'p.173', brow(S1),
 Q('', '右の図の線分ABを、点Oを中心として、矢印の方向に90°だけ回転移動させてできる線分DEをかきなさい。', '下の図の' + RD, komas(I80[0], 4), f=shrink(I80[1], .62), ask='線分ABを、点Oを中心に90°回した図をかく', kg='90°の回転は、方眼で数えられる。\nO から点までの「L字の道」を、[[L字ごと90°回す]]。右へ進む道は上へ、上へ進む道は左へ変わる。', tip='90°回転：L字の道ごと回す（反時計回りなら 右→上、上→左）。'),
 brow(S2), lead('次の図で、△ABCを回転移動させてできる△DEFをかきなさい。'),
 rotq('(1)', '点Oを中心として、時計の針の回転と同じ向きに120°だけ回転移動させる。', 'A 213,465;B 123,525;C 220,553;O 285,503', -120, {'A': 'n', 'B': 'w', 'C': 's', 'O': 's'}),
 rotq('(2)', '点Oを中心として、時計の針の回転と反対の向きに70°だけ回転移動させる。', 'A 692,470;B 612,525;C 703,558;O 550,555', 70, {'A': 'n', 'B': 'w', 'C': 'se', 'O': 's'}),
 brow(BU), lead('右の図で、△OA′B′は、△OABを点Oを中心として、80°回転移動させたものである。', f80(z=.62)),
 Q('(1)', '∠AOA′は何度か。', '80°', komas([('A が回って A′ になった', 'O と A、O と A′ を結んだ角 ∠AOA′ が、[[回した角]]\n∠AOA′＝[[80°]]', f80(L80('O', 'A'), L80('O', "A'", BLU), anga(B80['O'], tang(B80['O'], B80['A']), tang(B80['O'], B80['A']) + 80, 26, RED, '80°', 11, lr=40)))]), ask='∠AOA′ の大きさを答える', kg='回転移動では、どの点も[[同じ角度]]だけ回る。\n「80°回転」→ A も 80°回っている。', tip='対応する点と回転の中心を結んでできる角＝回転の角。'),
 Q('(2)', '線分OBと長さが等しい線分はどれか。', '線分OB′', komas([('B が回った先をさがす', 'B → B′ だから、線分OB → 線分OB′\n回しても長さは変わらない\nOB＝[[OB′]]', f80(L80('O', 'B'), L80('O', "B'", BLU)))]), ask='線分OBと同じ長さの線分を答える', kg='回転移動では、[[中心からの長さ]]は変わらない。', tip='回転の中心から対応する点までの長さは等しい。'),
 Q('(3)', '図の点Xはどこに移るか。移った点をYとして、その位置をかき入れなさい。', '下の図の点Y（線分OB′上）', komas([('O に針をさして、X を通る[[弧]]をかく。OB′ と交わった所が Y', 'X は線分OB上 → 移った点 Y は[[線分OB′]]上\nOY＝OX', f80(sweep(B80['O'], B80['X'], 80, RED, 2, None), y=True))]), ask='点Xが回った先の点Yをかく', kg='X も、O を中心に 80°回る。\nX は線分OBの上 → 回ったあとは、線分OB′の上。O からの長さは同じ。', tip='コンパスで OX の長さをとって、OB′ の上にうつす。'),
 miss('回す[[向き]]に注意：時計回りか、反時計回りか。\n回転の中心からの長さは変わらない（OA＝OD）。'))
