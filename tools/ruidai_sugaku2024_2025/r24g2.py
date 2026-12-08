# -*- coding: utf-8 -*-
"""2024 学力検査 大問2 の類題（本番：⑴ 台形の頂点Pの作図　⑵ 三角形の合同の証明（正方形2つ））"""
from common import *   # noqa
import kit
from kit import L, P2, PURPLE

U = '大問2'
T = '2024 数学（学力検査）類題プリント　大問2'


# ---------- ⑴ 台形 ABCP（AB：PC＝1：2 など） ----------
def perp_at_C(C, x0, d=30, r2=48, col=BLU):
    X1, X2 = (C[0] - d, C[1]), (C[0] + d, C[1])
    s = line((x0 - 10, C[1]), (C[0] + 70, C[1]), GRN, 1.4)
    s += arc_around(C, d, X1, 25, col) + arc_around(C, d, X2, 25, col)
    for q in circ_inter(X1, r2, X2, r2):
        s += arc_around(X1, r2, q, 12, col) + arc_around(X2, r2, q, 12, col)
    s += line((C[0], 8), (C[0], C[1] + 50), col, 1.6)
    return s


def fig_trap(stage=0, k=2.0, AB=62, quarter=False):
    """∠ABC＝90°。PC＝k×AB。quarter=True のときは PC＝AB＋AB/4（AB：PC＝4：5）"""
    B = (60, 250)
    A = (60, 250 - AB)
    C = (200, 250)
    s = line(A, B) + line(B, C) + rightmark(B, A, C, 10) + dot(A, 3.5) + dot(C, 3.5)
    if stage >= 1:
        s += perp_at_C(C, B[0])
    Q = (C[0], C[1] - AB)
    if stage >= 2:
        s += arcpath(C, AB, 80, 100, PURPLE, 2) + dot(Q, 4, PURPLE) + L(Q, 'Q', 14, 0, 13, PURPLE, 'bold')
    if quarter:
        M = lerp(A, B, 0.5)
        N = lerp(M, B, 0.5)
        if stage >= 3:
            s += dot(M, 3.5, ORG) + L(M, 'M', -14, 0, 12, ORG) + dot(N, 3.5, ORG) + L(N, 'N', -14, 0, 12, ORG)
        P = (C[0], C[1] - AB * 1.25)
        if stage >= 4:
            s += arcpath(Q, AB / 4, 70, 110, RED, 2) + dot(P, 4.5, RED) + L(P, 'P', 14, 0, 15, RED, 'bold')
        last = 4
    else:
        P = (C[0], C[1] - AB * k)
        if stage >= 3:
            s += arcpath(Q, AB, 80, 100, RED, 2) + dot(P, 4.5, RED) + L(P, 'P', 14, 0, 15, RED, 'bold')
        last = 3
    if stage >= last + 1:
        s += poly([A, B, C, P], '#ffe082', RED, 2, 0.35) + line(A, C, '#000', 1.2, '4,3')
    s += L(A, 'A', -12, 0) + L(B, 'B', -10, 10) + L(C, 'C', 4, 16)
    return svg(300, 300, s)


# ---------- ⑵ 正三角形2つ ----------
EA, EB, EC = (130, 120), (60, 250), (250, 250)


def eq_out(p, q, sign=1):
    """線分 pq を1辺とする正三角形の残りの頂点（sign で向き）"""
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = q[0] - p[0], q[1] - p[1]
    h = math.sqrt(3) / 2
    return (mx - sign * dy * h, my + sign * dx * h)


def side(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def outside(p, q, other):
    for sg in (1, -1):
        X = eq_out(p, q, sg)
        if side(p, q, X) * side(p, q, other) < 0:
            return X


EA, EB, EC = (150, 140), (90, 260), (260, 260)
ED = outside(EA, EB, EC)
EE = outside(EA, EC, EB)
EF = kit.inter(ED, EC, EB, EE)


def fig_eq(stage=0, show_f=False):
    A, B, C, D, E = EA, EB, EC, ED, EE
    s = ''
    if stage == 1:
        s += poly([A, D, C], '#bbdefb', BLU, 1.6, 0.6) + poly([A, B, E], '#ffe082', ORG, 1.6, 0.6)
    s += poly([A, B, C]) + poly([A, B, D]) + poly([A, C, E]) + line(D, C, '#000', 1.3) + line(B, E, '#000', 1.3)
    if stage >= 1:
        s += tick(A, D, 1, RED) + tick(A, B, 1, RED) + tick(A, C, 2, BLU) + tick(A, E, 2, BLU)
    if show_f:
        s += dot(EF, 3.5) + L(EF, 'F', 0, -10, 13)
    s += L(A, 'A', 0, -10) + L(B, 'B', -6, 14) + L(C, 'C', 8, 14) + L(D, 'D', -12, 0) + L(E, 'E', 12, 0)
    return svg(330, 280, s)


A = [
    ('⑴', '垂線の作図・長さをうつす', [
        ('直線ℓ上の点Cを通る，ℓの垂線を作図しなさい。', 6),
        ('線分ABと直線ℓ上の点Cがあります。ℓ上に，CP＝2AB となる点Pを作図しなさい（Cの右側）。', 6)]),
    ('⑵', '合同条件と「同じ角をたす」', [
        ('三角形の合同条件を3つ書きなさい。', 22),
        ('正三角形ABDと正三角形ACEで，∠BAC＝40°のとき，∠DAC と ∠BAE の大きさを求めなさい（D，Eは△ABCの外側）。', 16, fig_eq(), 50)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '垂線：C を中心に円 → 2点から同じ半径の弧／長さ：コンパスでうつす')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], 'C を通る ℓ の垂線', '<p>① C を中心に円をかき，ℓ との交点を2つとる<br>② その2点から同じ半径の弧をかき，交点をとる<br>③ 交点と C を結ぶ</p>'),
                   ac('⑴-2', Q['⑴-2'], 'CQ＝AB，QP＝AB となる P', '<p>① コンパスで AB の長さをとる<br>② C を中心に弧 → ℓ との交点 Q<br>③ Q を中心に同じ半径の弧 → P</p>')))
    o.append(akh('⑵', '合同条件・共通な角をたす'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], '下の3つ', '<p>・3組の辺がそれぞれ等しい<br>・2組の辺とその間の角がそれぞれ等しい<br>・1組の辺とその両端の角がそれぞれ等しい</p>'),
                   ac('⑵-2', Q['⑵-2'], '∠DAC＝100°，∠BAE＝100°', calc([(r'\angle DAC=60^\circ+40^\circ=100^\circ', '∠DAB＋∠BAC'), (r'\angle BAE=40^\circ+60^\circ=100^\circ', '∠BAC＋∠CAE')], 'sm'))))
    return o


B = [
    ('下の図のように，∠ABC＝90° となる3点A，B，Cがあります。このとき，線分ACが対角線となり，AB∥PC，AB：PC＝1：2 であるような台形ABCPの頂点Pをコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（6点）', 4, fig_trap(0), 62),
    ('右の図のように，△ABCの辺ABを1辺とする正三角形ABDと，辺ACを1辺とする正三角形ACEを，△ABCの外側につくります。このとき，△ADC≡△ABE であることを証明しなさい。（6点）', 70, fig_eq(), 56),
]


def b_answers():
    o = []
    o += bk(U, '⑴', ('作図', '台形の頂点 P（PC は AB の2倍）'), B[0][0], 'C を通る BC の垂線上で，CP＝2AB となる点 P', fig=fig_trap(0), fw=46,
            kt=['AB∥PC → P は「C を通り BC に垂直な直線」の上', 'PC＝2AB → AB の長さを2回うつす', 'AC が対角線になるように P は C の上側'])
    o.append(wrap(step(1, 'C を通り BC に垂直な直線をひく', '<p>BC を C の先までのばし、C を中心に円 → 2つの交点から同じ半径の弧 → 交点と C を結ぶ。</p>', fig_trap(1), 60)))
    o.append(wrap(step(2, 'C を中心に半径 AB → Q', '<p>コンパスで AB の長さをとり、C を中心に弧。垂線との交点（上側）を Q。</p>', fig_trap(2), 60)))
    o.append(wrap(step(3, 'Q を中心に半径 AB → P（答え）', '<p>同じ半径のまま Q を中心に弧をかき、Q より上の交点が P（CP＝2AB）。</p>', fig_trap(4), 60),
                  miss(['× PC を AB の半分にする → ○ AB：PC＝1：2 なので PC の方が長い', '× P を C の下側にとる → ○ AC が対角線にならない'])))
    o += bk(U, '⑵', ('証明', '三角形の合同の証明（正三角形2つ）'), B[1][0], '下の「証明」', fig=fig_eq(), fw=50,
            kt=['正三角形の辺 → AD＝AB，AC＝AE', '∠DAC と ∠BAE は、どちらも「60°＋∠BAC」', '2組の辺とその間の角'])
    o.append(wrap(step(1, '等しい辺と角をさがす', calc([(r'AD=AB', '正三角形ABD の辺'), (r'AC=AE', '正三角形ACE の辺'), (r'\angle DAC=60^\circ+\angle BAC', ''), (r'\angle BAE=\angle BAC+60^\circ', '')]), fig_eq(1), 60)))
    pf = ('<div class="pf">△ADC と △ABE において<br>'
          '△ABD は正三角形だから　AD＝AB　…<span class="no">①</span><br>'
          '△ACE は正三角形だから　AC＝AE　…<span class="no">②</span><br>'
          '∠DAC＝∠DAB＋∠BAC＝60°＋∠BAC　…<span class="no">③</span><br>'
          '∠BAE＝∠BAC＋∠CAE＝∠BAC＋60°　…<span class="no">④</span><br>'
          '③，④より　∠DAC＝∠BAE　…<span class="no">⑤</span><br>'
          '①，②，⑤より，<span class="rs">2組の辺とその間の角がそれぞれ等しい</span>から<br>'
          '△ADC≡△ABE</div>')
    o.append(wrap(step(2, '証明を書く', pf), miss(['× 「AD＝AB」の理由を書かない → ○ 正三角形の辺', '× ∠DAC＝∠BAE を「見た目」で書く → ○ 60°＋∠BAC で示す'])))
    return o


def blocks():
    return page(T, '本番 大問2 ⑴作図・⑵証明 と同じ型', A, a_answers(), B, b_answers(), '大問2 全2問（12点）。時間のめやす 12分')
