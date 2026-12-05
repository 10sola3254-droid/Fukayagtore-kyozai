# -*- coding: utf-8 -*-
"""大問2（学力検査）・大問2（学校選択）作図と証明"""
import math
from lib import *


def circ_inter(c1, r1, c2, r2):
    d = math.hypot(c2[0] - c1[0], c2[1] - c1[1])
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(max(r1 * r1 - a * a, 0))
    xm = c1[0] + a * (c2[0] - c1[0]) / d
    ym = c1[1] + a * (c2[1] - c1[1]) / d
    return ((xm + h * (c2[1] - c1[1]) / d, ym - h * (c2[0] - c1[0]) / d),
            (xm - h * (c2[1] - c1[1]) / d, ym + h * (c2[0] - c1[0]) / d))


def ang(c, p):
    return math.degrees(math.atan2(-(p[1] - c[1]), p[0] - c[0]))


def arc_around(c, r, p, span=34, color=BLU, w=1.8):
    a = ang(c, p)
    return arcpath(c, r, a - span, a + span, color, w)


# ---------- 学力 2⑴ 作図 ----------
TA, TB, TC = (190, 40), (30, 200), (290, 200)


def fig_g21(stage):
    A, B, C = TA, TB, TC
    s = poly([A, B, C], 'none', '#000', 1.8)
    r = 125
    P, Q = circ_inter(A, r, B, r)
    M = lerp(A, B, 0.5)
    if stage >= 1:
        s += arc_around(A, r, P, 22, BLU) + arc_around(A, r, Q, 22, BLU) + dot(A, 4, BLU)
    if stage >= 2:
        s += arc_around(B, r, P, 22, ORG) + arc_around(B, r, Q, 22, ORG) + dot(B, 4, ORG)
        s += dot(P, 3.5, RED) + dot(Q, 3.5, RED) + text((P[0] - 12, P[1] - 6), 'P', 14, RED) + text((Q[0] + 12, Q[1] + 4), 'Q', 14, RED)
    if stage >= 3:
        s += line(lerp(P, Q, -0.1), lerp(P, Q, 1.1), GRN, 1.6) + dot(M, 4, RED) + text((M[0] - 16, M[1] + 4), 'M', 15, RED, 'middle', 'bold')
    if stage >= 4:
        s += poly([A, M, C], '#ffe082', 'none', 0, 0.6) + poly([B, M, C], '#bbdefb', 'none', 0, 0.6)
        s += line(lerp(C, M, -0.05), lerp(C, M, 1.25), RED, 2.6)
        s += tick(A, M, 1, '#000') + tick(M, B, 1, '#000')
        s += poly([A, B, C], 'none', '#000', 1.8)
    s += text((A[0], A[1] - 14), 'A') + text((B[0] - 12, B[1] + 6), 'B') + text((C[0] + 12, C[1] + 6), 'C')
    return svg(330, 240, s)


def g21(no='⑴', unit='大問2'):
    h = head('作図', unit + no, '面積を 2 等分する直線')
    h += mondai('下の図において，頂点Cを通り，△ABCの面積を2等分する直線をコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（5点）', fig_g21(0), 60) + answer('辺ABの中点Mをとり，CとMを結ぶ直線')
    h += kata(['C を通って面積を 2 等分 → 反対側の辺 AB の中点を通ればよい', '中点は「垂直二等分線」で作る'])
    h += first('AB の中点を M とすると、△AMC と △BMC は底辺（AM＝MB）と高さが同じ → 面積が等しい。', 'だから、AB の垂直二等分線をかいて中点 M を見つける。')
    st1 = step(1, 'A を中心に円をかく', '<p>コンパスを AB の半分より大きく開き、A を中心に AB の上と下に弧をかく。</p>', fig_g21(1), 70)
    st2 = step(2, 'B を中心に、同じ半径で円をかく', '<p>コンパスの開きを<b>変えずに</b>、B を中心に弧をかく。2 つの弧の交点を P、Q とする。</p>', fig_g21(2), 70)
    st3 = step(3, 'P と Q を結ぶ → AB の中点 M', '<p>定規で P と Q を結ぶ。これが AB の垂直二等分線。AB との交点が中点 M。</p>', fig_g21(3), 70)
    st4 = step(4, 'C と M を結ぶ（答え）', '<p>C と M を通る直線をひく。</p>' + why('AM＝MB で高さが共通なので、黄色と青の三角形の面積は等しい。'), fig_g21(4), 70)
    return problem([h, st1, st2, st3, st4 + miss(['× ∠C の二等分線をかく → ○ 面積を 2 等分するのは「向かいの辺の中点」を通る直線', '× 作図の線（弧）を消してしまう → ○ 消さない'])])


# ---------- 二等辺三角形の図 ----------
IA, IB, IC = (150, 30), (30, 190), (270, 190)
ID, IE = (80, 190), (220, 190)


def fig_iso(stage, F=False):
    A, B, C, D, E = IA, IB, IC, ID, IE
    s = ''
    if stage == 1:
        s += poly([A, B, D], '#ffe082', ORG, 1.6, 0.8) + poly([A, C, E], '#bbdefb', BLU, 1.6, 0.8)
    s += poly([A, B, C]) + line(A, D) + line(A, E)
    s += text((A[0], A[1] - 14), 'A') + text((B[0] - 12, B[1] + 6), 'B') + text((C[0] + 12, C[1] + 6), 'C') + text((D[0], D[1] + 15), 'D') + text((E[0], E[1] + 15), 'E')
    return svg(300, 215, s)


def tri_marked(P, names, cols, marks, fill):
    """P: 3点（上, 左下, 右下）, names, marks: dict"""
    a, b, c = P
    s = poly([a, b, c], fill, '#000', 1.8, 0.8)
    s += text((a[0], a[1] - 13), names[0], 15, '#000', 'middle', 'bold') + text((b[0] - 12, b[1] + 6), names[1], 15, '#000', 'middle', 'bold') + text((c[0] + 12, c[1] + 6), names[2], 15, '#000', 'middle', 'bold')
    for k, v in marks.items():
        if k == 'ab':
            s += tick(a, b, v, RED)
        if k == 'bc':
            s += tick(b, c, v, BLU)
        if k == 'ac':
            s += tick(a, c, v, GRN)
        if k == 'B':
            s += angmark(b, a, c, 20, ORG, 2, fill='#ffcc80')
        if k == 'A':
            s += angmark(a, b, c, 22, GRN, 2, fill='#a5d6a7')
        if k == 'C':
            s += angmark(c, a, b, 20, BLU, 2, fill='#90caf9')
    return s


def g22(no='⑵', unit='大問2'):
    h = head('証明', unit + no, '三角形の合同の証明')
    h += mondai('下の図のような，AB＝AC である二等辺三角形ABCがあり，辺BC上に，BD＝CE となる2点D，Eをとります。このとき，△ABD≡△ACE であることを証明しなさい。（6点）', fig_iso(0), 58) + answer('下の「証明」')
    h += kata(['証明する 2 つの三角形をぬき出し、向きをそろえて並べる', '等しい辺・角に同じ印をつける（仮定 → 図からわかること）', '証明のテンプレに入れる。理由は（ ）の中に書く'])
    st1 = step(1, '2 つの三角形を見つける', '<p>△ABD（黄）と △ACE（青）。</p>', fig_iso(1), 62)
    # 向きをそろえる：△ABD は A上 B左下 D右下。△ACE も A上 C左下 E右下 に裏返す
    L = svg(190, 200, tri_marked([((p[0] - 30) * 0.95 + 22, (p[1] - 30) * 0.95 + 28) for p in (IA, IB, ID)], ['A', 'B', 'D'], None, {'ab': 1, 'bc': 2, 'B': 1}, '#ffe082'))
    R = svg(190, 200, tri_marked([((p[0] - 30) * 0.95 + 22, (p[1] - 30) * 0.95 + 28) for p in (IA, IB, ID)], ['A', 'C', 'E'], None, {'ab': 1, 'bc': 2, 'B': 1}, '#bbdefb'))
    st2 = step(2, '向きをそろえて並べ、印をつける', '<div class="tri2"><div style="width:48mm">%s</div><div style="font-size:24pt;align-self:center">≡</div><div style="width:48mm">%s</div></div>' % (L, R)
               + '<p><span class="r">｜</span> AB＝AC（仮定）　<span class="b">｜｜</span> BD＝CE（仮定）　<span class="o">●</span> ∠ABD＝∠ACE（二等辺三角形の底角）</p>'
               + '<p class="why">△ACE を裏返すと、A↔A、B↔C、D↔E が同じ位置にくる。</p>')
    pf = ('<div class="pf">△ABD と △ACE において<br>'
          'AB＝AC　<span class="rs">（仮定）</span>　…<span class="no">①</span><br>'
          'BD＝CE　<span class="rs">（仮定）</span>　…<span class="no">②</span><br>'
          '∠ABD＝∠ACE　<span class="rs">（二等辺三角形の底角は等しい）</span>　…<span class="no">③</span><br>'
          '①，②，③より<span class="rs">（2組の辺とその間の角がそれぞれ等しい）</span><br>'
          '△ABD≡△ACE</div>')
    st3 = step(3, '証明のテンプレに入れる', pf)
    return problem([h, st1, st2, st3 + miss(['× ∠ABD＝∠ACE の理由を書かない → ○（二等辺三角形の底角は等しい）まで書く', '× 合同条件を「3組の辺」にする → ○ 使ったのは 2 辺とその間の角'])])


# ---------- 学校選択 2⑴ 平行四辺形 ----------
PA, PB, PC, PD = (110, 40), (40, 190), (220, 190), (290, 40)


def fig_s21(stage):
    A, B, C, D = PA, PB, PC, PD
    s = ''
    O = lerp(A, C, 0.5)
    if stage >= 1:
        s += line(A, C, GRN, 1.4) + line(B, D, GRN, 1.4) + dot(O, 4, RED) + text((O[0] + 4, O[1] - 14), 'O', 15, RED, 'middle', 'bold')
    r = 85
    X1 = (O[0] - math.sqrt(r * r - (B[1] - O[1]) ** 2), B[1])
    X2 = (O[0] + math.sqrt(r * r - (B[1] - O[1]) ** 2), B[1])
    if stage >= 2:
        s += arcpath(O, r, 215, 325, BLU, 1.5) + dot(X1, 3.5, BLU) + dot(X2, 3.5, BLU) + text((X1[0] - 4, X1[1] + 14), 'X', 14, BLU) + text((X2[0] + 4, X2[1] + 14), 'Y', 14, BLU)
    r2 = 60
    if stage >= 3:
        P, Q = circ_inter(X1, r2, X2, r2)
        lo = P if P[1] > Q[1] else Q
        s += arc_around(X1, r2, lo, 18, ORG) + arc_around(X2, r2, lo, 18, ORG) + dot(lo, 3.5, ORG)
    if stage >= 4:
        top = (O[0], A[1] - 12)
        bot = (O[0], B[1] + 45)
        s += line(top, bot, RED, 2.6)
        s += rightmark((O[0], B[1]), (O[0], A[1]), C, 9, RED)
    s += poly([A, B, C, D], 'none', '#000', 1.8)
    s += text((A[0] - 4, A[1] - 13), 'A') + text((B[0] - 12, B[1] + 6), 'B') + text((C[0] + 12, C[1] + 6), 'C') + text((D[0] + 6, D[1] - 13), 'D')
    return svg(330, 250, s)


def s21(no='⑴', unit='大問2'):
    h = head('作図', unit + no, '平行四辺形の面積を 2 等分する垂線')
    h += mondai('下の図の平行四辺形ABCDの面積を2等分する直線のうち，辺BCに垂直な直線をコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（6点）', fig_s21(0), 62) + answer('対角線の交点Oを通り，BCに垂直な直線')
    h += kata(['平行四辺形の対角線の交点 O を通る直線は、面積を 2 等分する', 'O から BC への垂線を作図する（O を中心に円 → 2 点から同じ半径の円）'])
    h += first('「面積を 2 等分」と「BC に垂直」の 2 つの条件がある。', '面積の条件から通る点 O を決め、そこから垂線をひく。')
    st1 = step(1, '対角線をひいて交点 O をとる', '<p>定規で AC と BD をひく。交点が O。</p>' + why('平行四辺形は O を中心に点対称。O を通る直線はどれも面積を 2 等分する。'), fig_s21(1), 70)
    st2 = step(2, 'O を中心に円をかき、BC との交点 X、Y をとる', '<p>BC と 2 点で交わる大きさで円をかく。</p>', fig_s21(2), 70)
    st3 = step(3, 'X、Y を中心に同じ半径の円をかく', '<p>同じ開きで X と Y から弧をかき、BC の下で交わる点をとる。</p>', fig_s21(3), 70)
    st4 = step(4, 'O とその交点を結ぶ（答え）', '<p>O と、ステップ3 の交点を通る直線をひく。これが BC に垂直で面積を 2 等分する直線。</p>', fig_s21(4), 70)
    return problem([h, st1, st2, st3, st4 + miss(['× BC の垂直二等分線をかく → ○ それでは O を通らない（面積が 2 等分にならない）'])])


# ---------- 学校選択 2⑵ 相似の証明 ----------
def iso_F():
    A, B, C, D, E = IA, IB, IC, ID, IE
    # F は AC 上で ∠ADF＝∠ABC
    angB = math.atan2(-(A[1] - B[1]), A[0] - B[0])  # ∠ABC
    # 方向 DA の角度
    da = math.atan2(-(A[1] - D[1]), A[0] - D[0])
    df = da - angB  # D から時計回りに ∠B 回した方向
    best = None
    for k in range(1, 2000):
        t = k / 2000
        P = lerp(A, C, t)
        a = math.atan2(-(P[1] - D[1]), P[0] - D[0])
        if best is None or abs(a - df) < best[0]:
            best = (abs(a - df), P)
    return best[1]


def fig_iso2(stage):
    A, B, C, D, E = IA, IB, IC, ID, IE
    F = iso_F()
    s = ''
    if stage == 1:
        s += poly([A, B, E], '#ffe082', ORG, 1.6, 0.7) + poly([A, D, F], '#bbdefb', BLU, 1.6, 0.7)
    s += poly([A, B, C]) + line(A, D) + line(A, E) + line(D, F)
    if stage == 0:
        s += angmark(B, A, C, 20, '#000', 1.3) + angmark(D, A, F, 20, '#000', 1.3)
    s += text((A[0], A[1] - 14), 'A') + text((B[0] - 12, B[1] + 6), 'B') + text((C[0] + 12, C[1] + 6), 'C') + text((D[0], D[1] + 15), 'D') + text((E[0], E[1] + 15), 'E') + text((F[0] + 12, F[1] - 4), 'F')
    return svg(300, 215, s)


def s22(no='⑵', unit='大問2'):
    h = head('証明', unit + no, '三角形の相似の証明')
    h += mondai('下の図のような，AB＝AC である二等辺三角形ABCがあり，辺BC上に，BD＝CE となる2点D，Eをとります。辺AC上に，∠ABC＝∠ADF となる点Fをとるとき，△ABE と △ADF は相似であることを証明しなさい。（7点）', fig_iso2(0), 58) + answer('下の「証明」')
    h += kata(['2 つの三角形をぬき出し、向きをそろえて並べる', '角 1 組は仮定。もう 1 組は、△ABD≡△ACE から作る', '理由は（ ）の中に書き、最後の「∽」まで書ききる'])
    h += first('仮定の ∠ABE＝∠ADF だけでは 1 組。もう 1 組の角が必要。', 'BD＝CE を使って △ABD≡△ACE を示し、∠BAD＝∠CAE を作る。')
    st1 = step(1, '2 つの三角形を見つける', '<p>△ABE（黄）と △ADF（青）。</p><p>B ↔ D（●の角）、A ↔ A、E ↔ F が対応。</p>', fig_iso2(1), 62)
    # 向きをそろえた図：どちらも A を上、B/D を左下、E/F を右下
    def tri(names, sc, fill):
        A, B, E = IA, IB, IE
        k = sc
        P = [((p[0] - 30) * k + 28, (p[1] - 30) * k + 22) for p in (A, B, E)]
        s = poly(P, fill, '#000', 1.8, 0.8)
        s += angmark(P[1], P[0], P[2], 18, ORG, 1.8, fill='#ffcc80') + angmark(P[0], P[1], P[2], 22, GRN, 1.8, fill='#a5d6a7')
        s += text((P[0][0], P[0][1] - 12), names[0], 15, '#000', 'middle', 'bold') + text((P[1][0] - 12, P[1][1] + 6), names[1], 15, '#000', 'middle', 'bold') + text((P[2][0] + 12, P[2][1] + 6), names[2], 15, '#000', 'middle', 'bold')
        return svg(int(190 * k + 60), int(160 * k + 45), s)
    AD = math.hypot(IA[0] - ID[0], IA[1] - ID[1])
    AB = math.hypot(IA[0] - IB[0], IA[1] - IB[1])
    st2 = step(2, '向きをそろえて並べ、等しい角に印をつける', '<div class="tri2"><div style="width:62mm">%s</div><div style="font-size:24pt;align-self:center">∽</div><div style="width:%dmm">%s</div></div>' % (
        tri('ABE', 1.0, '#ffe082'), int(62 * AD / AB), tri('ADF', AD / AB, '#bbdefb'))
        + '<p><span class="o">●</span> ∠ABE＝∠ADF（仮定）　<span class="g">●</span> ∠BAE＝∠DAF（ステップ3 で示す）</p>')
    st3 = step(3, 'もう 1 組の角：∠BAE＝∠DAF を作る', '<p>△ABD と △ACE は、AB＝AC，BD＝CE，∠ABD＝∠ACE だから合同 → <b>∠BAD＝∠CAE</b></p>'
               '<p>∠BAE＝∠BAD＋∠DAE、∠DAF＝∠CAE＋∠DAE　→ どちらも「同じ角＋∠DAE」だから等しい。</p>')
    pf = ('<div class="pf">△ABE と △ADF において<br>'
          '∠ABE＝∠ADF　<span class="rs">（仮定）</span>　…<span class="no">①</span><br>'
          '△ABD と △ACE において，AB＝AC　<span class="rs">（仮定）</span>，BD＝CE　<span class="rs">（仮定）</span>，<br>'
          '∠ABD＝∠ACE　<span class="rs">（二等辺三角形の底角は等しい）</span><br>'
          'よって　△ABD≡△ACE　<span class="rs">（2組の辺とその間の角がそれぞれ等しい）</span><br>'
          'したがって　∠BAD＝∠CAE　<span class="rs">（合同な図形の対応する角は等しい）</span>　…<span class="no">②</span><br>'
          '∠BAE＝∠BAD＋∠DAE　…<span class="no">③</span>　　∠DAF＝∠CAE＋∠DAE　…<span class="no">④</span><br>'
          '②，③，④より　∠BAE＝∠DAF　…<span class="no">⑤</span><br>'
          '①，⑤より<span class="rs">（2組の角がそれぞれ等しい）</span><br>'
          '△ABE∽△ADF</div>')
    st4 = step(4, '証明のテンプレに入れる', pf)
    return problem([h, st1, st2, st3, st4 + miss(['× ∠BAE＝∠DAF を「図から明らか」とする → ○ 合同を使って理由を書く', '× 途中でやめる → ○ 最後の △ABE∽△ADF まで書くと部分点がもらえる'])])
