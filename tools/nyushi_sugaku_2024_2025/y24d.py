# -*- coding: utf-8 -*-
"""2024 大問2（作図・証明）、大問3（関数）、大問4（容器を傾ける）。学校選択と共通"""
from kit import *

# ---------- 2⑴ 台形の頂点 P の作図 ----------
TA, TB, TC = (70, 50), (70, 230), (230, 230)


def perp_at_C(s, C, d=30, r2=48, col=BLU):
    X1, X2 = (C[0] - d, C[1]), (C[0] + d, C[1])
    s += line((TB[0] - 10, C[1]), (C[0] + 70, C[1]), GRN, 1.4)
    s += arc_around(C, d, X1, 25, col) + arc_around(C, d, X2, 25, col)
    q1, q2 = circ_inter(X1, r2, X2, r2)
    for q in (q1, q2):
        s += arc_around(X1, r2, q, 12, col) + arc_around(X2, r2, q, 12, col)
    s += line((C[0], 10), (C[0], C[1] + 50), col, 1.6)
    return s


def fig_t(stage, ratio=0.5):
    A, B, C = TA, TB, TC
    if ratio != 0.5:
        A = (70, 110)
    AB = B[1] - A[1]
    M = lerp(A, B, 0.5)
    s = line(A, B) + line(B, C) + rightmark(B, A, C, 10) + dot(A, 3.5) + dot(C, 3.5)
    if stage >= 1:
        s = perp_at_C(s, C)
    if stage >= 2:
        rr = 120 if ratio == 0.5 else 90
        p1, p2 = circ_inter(A, rr, B, rr)
        for p in (p1, p2):
            s += arc_around(A, rr, p, 10, ORG) + arc_around(B, rr, p, 10, ORG)
        s += line(lerp(p1, p2, -0.05), lerp(p1, p2, 1.05), ORG, 1.2) + dot(M, 4, ORG) + L(M, 'M', -12, 0, 13, ORG)
    P = (C[0], C[1] - AB * ratio)
    if stage >= 3:
        if ratio == 0.5:
            s += arcpath(C, AB / 2, 75, 105, RED, 2) + dot(P, 4.5, RED) + L(P, 'P', 14, 0, 15, RED, 'bold')
        else:
            Q = (C[0], C[1] - AB)
            s += arcpath(C, AB, 80, 100, PURPLE, 2) + dot(Q, 4, PURPLE) + L(Q, 'Q', 14, 0, 13, PURPLE, 'bold')
            if stage >= 4:
                s += arcpath(Q, AB / 2, 70, 110, RED, 2) + dot(P, 4.5, RED) + L(P, 'P', 14, 0, 15, RED, 'bold')
    last = 3 if ratio == 0.5 else 4
    if stage >= last + 1:
        s += poly([A, B, C, P], '#ffe082', RED, 2, 0.35) + line(A, C, '#000', 1.2, '4,3')
    s += L(A, 'A', -12, 0) + L(B, 'B', -10, 10) + L(C, 'C', 4, 16)
    H = 300 if ratio != 0.5 else 260
    top = min(10, C[1] - AB * ratio - 20)
    return svg(330, 260, s)


def g21(no='⑴', unit='大問2'):
    h = head('作図', unit + no, '台形の頂点 P（PC は AB の半分）')
    h += mondai('下の図のように，∠ABC＝90° となる3点A，B，Cがあります。このとき，線分ACが対角線となり，AB∥PC，AB：PC＝2：1 であるような台形ABCPの頂点Pをコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（6点）', fig_t(0), 50) + answer('C を通る BC の垂線上で，CP＝½AB となる点 P'.replace('½AB', 'AB の半分'))
    h += kata(['AB∥PC → P は「C を通り BC に垂直な直線」の上（AB も BC に垂直）', 'PC は AB の半分 → AB の垂直二等分線で中点 M をとり、長さ BM（＝AM）をうつす', 'AC が対角線になるように、P は C の上側にとる'])
    st1 = step(1, 'C を通り BC に垂直な直線をひく', '<p>BC を C の先までのばし、C を中心に円 → 2 つの交点から同じ半径の弧 → 交点と C を結ぶ。</p>', fig_t(1), 64)
    st2 = step(2, 'AB の垂直二等分線で中点 M', '<p>A と B を中心に同じ半径の弧をかき、交点を結ぶ。AB との交点が M（AM＝MB＝AB の半分）。</p>', fig_t(2), 64)
    st3 = step(3, 'C を中心に半径 MB の円 → P（答え）', '<p>コンパスで MB の長さをとり、C を中心に弧をかく。ステップ1 の直線との交点（上側）が P。</p>', fig_t(3), 64)
    st4 = step(4, '確かめ：台形 ABCP', '<p>AB∥PC、PC＝AB の半分、AC が対角線になっている。</p>', fig_t(4), 64)
    return problem([h, st1, st2, st3, st4 + miss(['× P を C の下側にとる → ○ それだと AC が対角線にならない', '× PC を AB と同じ長さにする（平行四辺形になる）'])], nocol=True)


# ---------- 2⑵ 合同の証明（正方形 2 つ） ----------
_A, _B = (110, 175), (290, 175)
_cc = (200, 175)
_C = P2(_cc, 90, 60)
_n = ((_C[1] - _A[1]), -(_C[0] - _A[0]))   # AC を 90° 回した向き（B と反対側）
_G = (_A[0] + _n[0], _A[1] + _n[1])
_F = (_C[0] + _n[0], _C[1] + _n[1])
_D, _E = (_A[0], _A[1] + 180), (_B[0], _B[1] + 180)
SQ = dict(A=_A, B=_B, C=_C, D=_D, E=_E, F=_F, G=_G)


def fig_sq(stage, extra=''):
    P = SQ
    A, B, C, D, E, F, G = [P[k] for k in 'ABCDEFG']
    s = ''
    if stage == 1:
        s += poly([A, C, D], '#fff59d', ORG, 1.6, 0.7) + poly([A, G, B], '#bbdefb', BLU, 1.6, 0.6)
    s += poly([A, D, E, B]) + poly([A, C, F, G]) + poly([A, B, C])
    s += line(C, D) + line(G, B)
    s += rightmark(C, A, B, 9)
    s += L(A, 'A', -12, 4) + L(B, 'B', 12, 0) + L(C, 'C', 6, -10) + L(D, 'D', -10, 8) + L(E, 'E', 10, 8) + L(F, 'F', 0, -10) + L(G, 'G', -12, 0)
    s += extra
    xs = [p[0] for p in P.values()]
    ys = [p[1] for p in P.values()]
    ox, oy = min(xs) - 25, min(ys) - 22
    W, Hh = max(xs) - ox + 25, max(ys) - oy + 22
    return svg(int(W), int(Hh), '<g transform="translate(%.1f,%.1f)">%s</g>' % (-ox, -oy, s))


def two_tri(t1, t2, n1, n2, sym='≡', marks=True):
    """t1, t2 は同じ向きの 3 点。名前 n1, n2"""
    def one(T, nm, fill):
        xs = [p[0] for p in T]
        ys = [p[1] for p in T]
        ox, oy = min(xs) - 25, min(ys) - 25
        Q = [(p[0] - ox, p[1] - oy) for p in T]
        s = poly(Q, fill, '#000', 1.8, 0.8)
        if marks:
            s += tick(Q[0], Q[1], 1, RED) + tick(Q[0], Q[2], 2, BLU) + angmark(Q[0], Q[1], Q[2], 22, GRN, 1.8, fill='#a5d6a7')
        cxm = sum(q[0] for q in Q) / 3
        cym = sum(q[1] for q in Q) / 3
        for q, c in zip(Q, nm):
            dx, dy = q[0] - cxm, q[1] - cym
            dd = math.hypot(dx, dy) or 1
            s += L(q, c, dx / dd * 13, dy / dd * 13, 15, '#000', 'bold')
        return svg(int(max(xs) - min(xs) + 50), int(max(ys) - min(ys) + 50), s)
    return ('<div class="tri2"><div style="width:44mm">%s</div><div style="font-size:24pt;align-self:center">%s</div><div style="width:44mm">%s</div></div>'
            % (one(t1, n1, '#fff59d'), sym, one(t2, n2, '#bbdefb')))


def rot(p, c, deg):
    a = math.radians(deg)
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))


def g22(no='⑵', unit='大問2'):
    P = SQ
    h = head('証明', unit + no, '三角形の合同の証明（正方形 2 つ）')
    h += mondai('右の図のように，直角三角形ABCの辺ABを1辺とする正方形ADEBと，辺ACを1辺とする正方形ACFGがあります。このとき，△ACD≡△AGB であることを証明しなさい。（6点）', fig_sq(0), 48) + answer('下の「証明」')
    h += kata(['2 つの三角形をぬき出し、向きをそろえて並べる', '正方形の辺 → 2 組の辺が等しい', '間の角は「90°＋∠BAC」で等しい（2組の辺とその間の角）'])
    st1 = step(1, '2 つの三角形を見つける', '<p>△ACD（黄）と △AGB（青）。</p>', fig_sq(1), 50)
    A, C, D, G, B = P['A'], P['C'], P['D'], P['G'], P['B']
    # △AGB を A のまわりに回して △ACD と同じ向きにする（G→C, B→D）
    ang_ = math.degrees(math.atan2(C[1] - A[1], C[0] - A[0]) - math.atan2(G[1] - A[1], G[0] - A[0]))
    T2 = [A, rot(G, A, ang_), rot(B, A, ang_)]
    st2 = step(2, '向きをそろえて並べ、印をつける', two_tri([A, C, D], T2, 'ACD', 'AGB')
               + '<p><span class="r">｜</span> AC＝AG（正方形 ACFG の辺）　<span class="b">｜｜</span> AD＝AB（正方形 ADEB の辺）</p>'
               + '<p><span class="g">●</span> ∠CAD＝90°＋∠BAC、∠GAB＝90°＋∠BAC → 等しい</p>')
    pf = ('<div class="pf">△ACD と △AGB において<br>'
          '四角形ACFG は正方形だから　AC＝AG　…<span class="no">①</span><br>'
          '四角形ADEB は正方形だから　AD＝AB　…<span class="no">②</span><br>'
          '∠CAD＝∠CAB＋∠BAD＝∠CAB＋90°　…<span class="no">③</span><br>'
          '∠GAB＝∠GAC＋∠CAB＝90°＋∠CAB　…<span class="no">④</span><br>'
          '③，④より　∠CAD＝∠GAB　…<span class="no">⑤</span><br>'
          '①，②，⑤より<span class="rs">（2組の辺とその間の角がそれぞれ等しい）</span><br>'
          '△ACD≡△AGB</div>')
    st3 = step(3, '証明のテンプレに入れる', pf)
    return problem([h, st1, st2, st3 + miss(['× ∠CAD＝∠GAB を「どちらも 90°」とする → ○ どちらも 90° に ∠BAC をたした角', '× 対応する頂点の順をまちがえる（△ACD≡△ABG など） → ○ A↔A、C↔G、D↔B'])])


# ---------- 大問3 関数（動点 P、PQ：RQ） ----------
KAIWA3 = (r'\(x\) 軸上を点 P が原点 O から点 A(5, 0) まで動きます。点 P の \(x\) 座標を \(t\)（\(0\leqq t\leqq5\)）として，P を通り \(y\) 軸に平行な直線を ℓ としたとき，ℓ と直線 \(y=x\) との交点を Q，ℓ と放物線 \(y=\dfrac{1}{3}x^2\) との交点を R とします。')


def gr3(stage, t=2.25):
    k = 30
    x0, y0 = 40, 290

    def P(x, y):
        return (x0 + x * k, y0 - y * k)
    s = line(P(-0.8, 0), P(6, 0), '#000', 1.2) + line(P(0, -0.5), P(0, 9), '#000', 1.2)
    s += L(P(6, 0), 'x', 0, -10, 13) + L(P(0, 9), 'y', 10, 0, 13) + L(P(0, 0), 'O', -9, 10, 13)
    s += line(P(-0.5, -0.5), P(6, 6), BLU, 1.8) + L(P(6, 6), 'y＝x', -8, -10, 12, BLU)
    pts = []
    xx = -1.0
    while xx <= 5.2:
        pts.append(P(xx, xx * xx / 3))
        xx += 0.05
    s += pline(pts, '#000', 1.8)
    s += line(P(3, 0), P(3, 3), '#999', 1, '3,3') + line(P(0, 3), P(3, 3), '#999', 1, '3,3') + L(P(3, 0), '3', 0, 12, 12) + L(P(0, 3), '3', -10, 0, 12)
    s += dot(P(5, 0), 3.5) + L(P(5, 0), 'A', 0, 12, 12)
    Pt, Qt, Rt = P(t, 0), P(t, t), P(t, t * t / 3)
    s += line(P(t, -0.4), P(t, max(t, t * t / 3) + 0.8), '#000', 1.4) + L(P(t, max(t, t * t / 3) + 0.8), 'ℓ', 8, 0, 13)
    if stage >= 1:
        if t < 3:
            s += line(Pt, Rt, ORG, 4) + line(Rt, Qt, RED, 4)
        else:
            s += line(Pt, Qt, BLU, 4) + line(Qt, Rt, RED, 4)
        s += L(Qt, '(t, t)', -30 if t < 3 else 34, 0, 12, BLU, 'bold')
    s += dot(Pt, 4) + dot(Qt, 4, BLU) + dot(Rt, 4) + L(Pt, 'P', 10, 12, 13) + L(Qt, 'Q', -12, -8 if t < 3 else 8, 13, BLU) + L(Rt, 'R', 12, 4, 13)
    return svg(240, 320, s)


def d31(no='⑴', unit='大問3'):
    h = head('関数', unit + no, '点の座標を t で表す')
    h += mondai(KAIWA3 + '点 Q の \\(y\\) 座標は <b>ア</b>，点 R の \\(y\\) 座標は <b>イ</b> です。ア，イ にあてはまる式を，\\(t\\) を使って表しなさい。（4点）', gr3(0), 44) + answer(r'ア　\(t\)　　イ　\(\dfrac{1}{3}t^2\)')
    h += kata(['Q、R の x 座標は P と同じ t', 'それぞれのグラフの式の x に t を代入する'])
    st1 = step(1, '式に t を代入する', calc([
        (r'Q:\ y=x\ \to\ y=t', 'ア'),
        (r'R:\ y=\dfrac{1}{3}x^2\ \to\ y=\dfrac{1}{3}t^2', 'イ'),
    ]), gr3(1), 46)
    return problem([h, st1 + miss([r'× \(\dfrac{1}{3}t\) → ○ x² なので t²'])], pack=True)


def d32(no='⑵', unit='大問3'):
    h = head('関数', unit + no, '比が成り立たない理由を説明する')
    h += mondai('0＜t＜3 のとき PQ：RQ＝4：1 にあてはまるのは PQ：PR＝4：3 です。「3＜t≦5 の場合は，PQ：PR＝4：3 だと，PQ：RQ＝4：1 の条件にあてはまらない」理由を，点Qと点Rの \\(y\\) 座標にふれながら説明しなさい。（5点）', gr3(1, 4.2), 40) + answer('（例）点Rの y 座標が，点Qの y 座標より大きくなるから。')
    h += kata(['0＜t＜3 と 3＜t≦5 で、Q と R のどちらが上かをくらべる', '上下が変わると、RQ の長さの表し方が変わる'])
    tb = ('<table class="grid"><tr><th>t</th><th>Q の y（\\(t\\)）</th><th>R の y（\\(\\dfrac{1}{3}t^2\\)）</th><th>上にあるのは</th></tr>' +
          '<tr><td>2</td><td>2</td><td>1.33…</td><td>Q（R が下）</td></tr><tr><td>3</td><td>3</td><td>3</td><td>同じ点</td></tr>'
          '<tr><td class="y">4</td><td class="y">4</td><td class="y">5.33…</td><td class="y"><b class="r">R（Q が下）</b></td></tr></table>')
    st1 = step(1, 'Q と R の上下をくらべる', tb + '<p>0＜t＜3 では R が Q の下 → PR＝PQ−RQ。だから PQ：RQ＝4：1 なら PQ：PR＝4：3。</p>'
               '<p>3＜t≦5 では <b>R が Q の上</b> → PR＝PQ＋RQ。PQ：RQ＝4：1 なら PQ：PR＝4：5 になる。</p>', gr3(1, 4.2), 44)
    t = toan([r'3＜t≦5 のとき，点Rの y 座標 \(\dfrac{1}{3}t^2\) が，点Qの y 座標 \(t\) より大きくなる（R が Q より上にある）から。'], '5')
    return problem([h, st1 + miss(['× 「t が 3 より大きいから」だけ → ○ Q と R の y 座標の大小にふれる']), t])


def d33(no='⑶', unit='大問3'):
    h = head('関数', unit + no, '線分の比から t を求める（場合分け）')
    h += mondai(KAIWA3 + 'PQ：RQ＝4：1 になるときの点 P の \\(x\\) 座標をすべて求めなさい。（4点）', gr3(1), 40) + answer(r'\(x=\dfrac{9}{4},\ \dfrac{15}{4}\)')
    h += kata(['0＜t＜3 のとき PQ：PR＝4：3', '3＜t≦5 のとき PQ：PR＝4：5', r'PQ＝\(t\)、PR＝\(\dfrac{1}{3}t^2\) を入れて、比の式（外側の積＝内側の積）で解く'])
    st1 = step(1, '0＜t＜3 のとき', calc([
        (r't:\dfrac{1}{3}t^2=4:3', 'PQ：PR＝4：3'),
        (r'3t=\dfrac{4}{3}t^2', '外側の積＝内側の積'),
        (r'9t=4t^2', '両辺に 3 をかける'),
        (r't(4t-9)=0\ \to\ t=\dfrac{9}{4}', 't＝0 はのぞく。9/4＝2.25 は 0＜t＜3 に入る'.replace('9/4', '答え')),
    ]), gr3(1, 2.25), 44)
    st2 = step(2, '3＜t≦5 のとき', calc([
        (r't:\dfrac{1}{3}t^2=4:5', 'PQ：PR＝4：5'),
        (r'5t=\dfrac{4}{3}t^2', ''),
        (r'15t=4t^2', '両辺に 3 をかける'),
        (r't(4t-15)=0\ \to\ t=\dfrac{15}{4}', '15/4＝3.75 は 3＜t≦5 に入る'.replace('15/4', '答え')),
    ]), gr3(1, 3.75), 44)
    return problem([h, st1, st2 + miss(['× 0＜t＜3 の場合だけ答える → ○ 「すべて」なので 2 つ', '× t＝0 も答える → ○ t＝0 は RQ＝0 なので除く'])])


# ---------- 大問4 容器を傾ける ----------
def box3d():
    o, a, hh, dx, dy = (40, 250), 70, 140, 45, -32
    E, F = o, (o[0] + a, o[1])
    A, B = (E[0], E[1] - hh), (F[0], F[1] - hh)
    H, G = (E[0] + dx, E[1] + dy), (F[0] + dx, F[1] + dy)
    D, C = (A[0] + dx, A[1] + dy), (B[0] + dx, B[1] + dy)
    s = poly([A, B, F, E], '#e3f2fd', '#000', 1.6, 0.6) + poly([B, C, G, F], '#e3f2fd', '#000', 1.6, 0.4)
    s += line(A, D) + line(D, C) + line(E, H, '#000', 1.2, '4,3') + line(H, G, '#000', 1.2, '4,3') + line(D, H, '#000', 1.2, '4,3')
    for n, p, d in [('A', A, (-10, 0)), ('B', B, (8, 10)), ('C', C, (10, -4)), ('D', D, (-8, -8)), ('E', E, (-10, 6)), ('F', F, (8, 10)), ('G', G, (10, 0)), ('H', H, (-10, -6))]:
        s += L(p, n, d[0], d[1], 13)
    s += L(lerp(E, F, 0.5), '6', 0, 14, 13, BLU, 'bold') + L(lerp(B, F, 0.5), '12', 14, 0, 13, BLU, 'bold')
    return svg(200, 280, s)


def side(stage, tilt='v'):
    """側面 ABFE の断面。tilt='v'：AF が床に垂直。'45'：AF が床と 45°"""
    k = 17
    # 長方形の座標（E 原点）：E(0,0) F(6,0) B(6,12) A(0,12)
    pts = {'E': (0, 0), 'F': (6, 0), 'B': (6, 12), 'A': (0, 12)}
    FA = (-6, 12)
    ang_fa = math.atan2(FA[1], FA[0])
    target = math.pi / 2 if tilt == 'v' else math.pi / 4
    rr = target - ang_fa

    def T(p):
        x, y = p[0] - 6, p[1]
        X = x * math.cos(rr) - y * math.sin(rr)
        Y = x * math.sin(rr) + y * math.cos(rr)
        return X, Y
    W = {n: T(p) for n, p in pts.items()}
    hB = W['B'][1]
    x0 = 130 if tilt == 'v' else 50
    y0 = 270

    def S(p):
        return (x0 + p[0] * k, y0 - p[1] * k)
    A, B, E, F = S(W['A']), S(W['B']), S(W['E']), S(W['F'])
    s = ''
    # 水（B の高さより下）
    J = None
    if tilt == 'v':
        Jm = (0, 9)
        J = S(T(Jm))
    else:
        # 水面と EF の交点
        tt = hB / W['E'][1]
        J = S((W['F'][0] + (W['E'][0] - W['F'][0]) * tt, hB))
    if stage >= 1:
        if tilt == 'v':
            s += poly([F, B, J, E], '#90caf9', 'none', 0, 0.6)
        else:
            s += poly([F, B, J], '#90caf9', 'none', 0, 0.6)
    s += poly([A, B, F, E], 'none', '#000', 1.8)
    s += line((x0 - 120 if tilt == 'v' else 10, y0), (x0 + 130 if tilt == 'v' else 290, y0), '#555', 1.4) + L((x0 + 140 if tilt == 'v' else 300, y0), '床', 0, 0, 12, '#555')
    if stage >= 1:
        s += line((J[0] - 20, B[1]), (B[0] + 20, B[1]), BLU, 2)
    if tilt == 'v':
        I = (x0, B[1])
        if stage >= 2:
            s += poly([A, B, J], '#ffcdd2', RED, 1.6, 0.8) + dot(J, 4, RED) + L(J, 'J', -12, 0, 13, RED, 'bold')
            s += L(lerp(A, J, 0.5), '3', -12, -4, 13, RED, 'bold') + L(lerp(A, B, 0.5), '6', 6, -10, 13, BLU, 'bold')
            s += rightmark(A, B, E, 8) + rightmark(E, A, F, 8)
            s += L(lerp(E, F, 0.5), '6', -6, 12, 13, BLU, 'bold') + L(lerp(A, E, 0.5), '12', -14, 0, 13, BLU, 'bold')
        if stage >= 3:
            s += line(A, F, PURPLE, 2, '6,3') + dot(I, 4, PURPLE) + L(I, 'I', 10, 10, 13, PURPLE, 'bold') + rightmark(I, A, B, 7, PURPLE)
        else:
            s += line(A, F, '#000', 1.2, '4,3')
        if stage >= 3:
            s += L(lerp(I, F, 0.5), 'FI', 14, 0, 13, PURPLE, 'bold')
        s += rightmark(F, A, (F[0] + 10, F[1]), 8)
    else:
        Pp = (A[0], y0)
        Q = (A[0], B[1])
        R = (B[0], y0)
        s += line(A, Pp, '#000', 1.4) + rightmark(Pp, A, R, 8) + dot(Pp, 3.5) + L(Pp, 'P', 0, 12, 13)
        s += line(A, F, '#000', 1.2, '4,3') + angmark(F, A, (F[0] + 30, F[1]), 34, '#000', 1.2, label='45°', lsize=12, ldist=48)
        if stage >= 1:
            s += dot(Q, 4, BLU) + L(Q, 'Q', -12, -8, 13, BLU, 'bold')
        if stage >= 2:
            s += line(B, R, GRN, 1.6, '4,3') + dot(R, 3.5, GRN) + L(R, 'R', 6, 12, 13, GRN) + rightmark(R, B, Pp, 7, GRN)
            s += poly([A, B, Q], '#ffcdd2', RED, 1.4, 0.6) + poly([F, B, R], '#c8e6c9', GRN, 1.4, 0.6)
            s += L(lerp(B, R, 0.5), 'h', 10, 0, 14, GRN, 'bold') + L(lerp(Q, Pp, 0.5), 'h', -10, 0, 14, BLU, 'bold')
    for n, p, d in [('A', A, (-6, -10)), ('B', B, (12, 0)), ('E', E, (-12, 0)), ('F', F, (0, 14))]:
        s += L(p, n, d[0], d[1], 13)
    return svg(300, 290, s)


def d41(no='⑴', unit='大問4'):
    h = head('空間図形', unit + no, '容器を傾けたときに残る水の体積')
    h += mondai('1辺6cmの正方形を底面とし，高さが12cmの透明でふたのない直方体の容器ABCD−EFGHを水で満たし，水平な床の上に置きました。辺FGを床につけたまま，線分AFが床と垂直になるように容器を傾けて，水をこぼしました。容器に残っている水の体積を求めなさい。（6点）',
                '<div style="display:flex;gap:2mm">%s%s</div>' % (figbox(box3d(), 26), figbox(side(0), 38)), 66) + answer(m(r'378\ \text{cm}^3'))
    h += kata(['正面（長方形 ABFE）で考える。水は口 AB の低い方の B までしか残らない → 水面は B を通る水平線', '水面と AE の交点 J。△JAB と △FEA は相似（直角と、もう 1 つの角が等しい）→ AJ', '水の部分の面積 × 奥行き 6'])
    st1 = step(1, '水面は B を通る水平な線', '<p>容器の口は AB。A の方が高いので、水は B からこぼれる。残った水の水面は B を通る水平線（AF に垂直）。AE との交点を J とする。</p>', side(1), 58)
    st2 = step(2, 'AJ を相似で求める', calc([
        (r'\angle JAB=\angle FEA=90^\circ', '長方形の角'),
        (r'\angle ABJ=\angle EAF', 'どちらも 90°−∠BAF（BJ⊥AF だから）'),
        (r'\triangle JAB\backsim\triangle FEA', '2 組の角がそれぞれ等しい'),
        (r'AJ:AB=FE:EA\ \to\ AJ:6=6:12', ''),
        (r'12AJ=36,\quad AJ=3', ''),
    ]), side(2), 58)
    st3 = step(3, '水の体積', calc([
        (r'\text{長方形}\ ABFE=6\times12=72', ''),
        (r'\triangle ABJ=\dfrac{1}{2}\times6\times3=9', 'こぼれた部分（赤）'),
        (r'(72-9)\times6=63\times6=378\ (\text{cm}^3)', '奥行き FG＝6'),
    ]))
    return problem([h, st1, st2, st3 + miss(['× 水面を A を通る線にする → ○ 低い方の B から水がこぼれる', '× 奥行き 6 をかけ忘れる（63 と答える）'])])


def d42(no='⑵', unit='大問4'):
    h = head('空間図形', unit + no, '床から水面までの高さ')
    h += mondai('⑴ のとき，水面と線分AFとの交点をIとします。床から水面までの高さFIを求めなさい。（4点）', side(3), 40) + answer(m(r'\dfrac{24\sqrt5}{5}\ \text{cm}'))
    h += SANHEI
    h += kata(['AF を三平方の定理で出す', '△ABJ の面積（9）を「底辺 BJ × 高さ AI ÷ 2」でも表して AI を出す', 'FI＝AF−AI'])
    st1 = step(1, 'AF と BJ を求める', calc([
        (r'AF^2=6^2+12^2=180,\quad AF=6\sqrt5', '△AEF で三平方。180＝6×6×5'),
        (r'BJ^2=6^2+3^2=45,\quad BJ=3\sqrt5', '△ABJ で三平方。45＝3×3×5'),
    ]), side(3), 54)
    st2 = step(2, '面積から AI を出す', calc([
        (r'\dfrac{1}{2}\times3\sqrt5\times AI=9', '△ABJ を底辺 BJ・高さ AI で見る（AI⊥BJ）'),
        (r'AI=\dfrac{18}{3\sqrt5}=\dfrac{6}{\sqrt5}=\dfrac{6\sqrt5}{5}', '有理化'),
    ]))
    st3 = step(3, 'FI を求める', calc([
        (r'FI=6\sqrt5-\dfrac{6\sqrt5}{5}', 'AF−AI'),
        (r'=\dfrac{30\sqrt5}{5}-\dfrac{6\sqrt5}{5}=\dfrac{24\sqrt5}{5}', '6√5 は分母 5 にそろえる'),
    ]))
    return problem([h, st1, st2, st3 + miss(['× FI＝9（AE 上の長さ）とする → ○ FI は AF 上の長さ', '× 分母に √5 を残す → ○ 有理化する'])])
