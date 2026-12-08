# -*- coding: utf-8 -*-
"""2024 学力検査 大問4 の類題（本番：直方体の容器を傾ける　⑴残った水の体積　⑵床から水面までの高さ）"""
from common import *   # noqa
from kit import L

U = '大問4'
T = '2024 数学（学力検査）類題プリント　大問4'
K = 21


def S(p):
    return (150 + p[0] * K, 240 - p[1] * K)


Fp, Ap, Bp, Ep = (0, 0), (0, 10), (4.8, 6.4), (-4.8, 3.6)
Jp = (-2.7, 6.4)
Ip = (0, 6.4)


def fig_side(stage=0):
    F, A, B, E, J, I = map(S, (Fp, Ap, Bp, Ep, Jp, Ip))
    s = line((10, 240), (300, 240), '#000', 1.4) + text((296, 232), '床', 12, '#555', 'end')
    if stage >= 1:
        s += poly([F, B, J, E], '#bbdefb', 'none', 0, 0.85)
    if stage == 2:
        s += poly([A, J, B], '#fff59d', ORG, 1.6, 0.9)
    s += poly([A, B, F, E], 'none', '#000', 1.8) + line(A, F, '#000', 1.2, '4,3')
    if stage >= 1:
        s += line((J[0] - 20, J[1]), (B[0] + 20, B[1]), BLU, 1.8) + dot(J, 3.5) + L(J, 'J', -12, -4, 13)
    if stage == 3:
        s += line(B, I, RED, 2) + dot(I, 3.5, RED) + L(I, 'I', -12, 4, 13, RED) + rightmark(I, B, F, 8, RED) + line(I, F, RED, 3)
        s += L(((I[0] + F[0]) / 2, (I[1] + F[1]) / 2), 'FI', 16, 0, 13, RED, 'bold')
    s += L(A, 'A', 0, -8) + L(B, 'B', 10, 0) + L(F, 'F', 0, 16) + L(E, 'E', -10, 0)
    s += rightmark(F, B, E, 8)
    return svg(310, 260, s)


def fig_box(stage=0):
    o, a, hh, dx, dy = (40, 250), 80, 107, 45, -32
    E, F = o, (o[0] + a, o[1])
    A, B = (E[0], E[1] - hh), (F[0], F[1] - hh)
    H, G = (E[0] + dx, E[1] + dy), (F[0] + dx, F[1] + dy)
    D, C = (A[0] + dx, A[1] + dy), (B[0] + dx, B[1] + dy)
    s = poly([A, B, F, E], '#e3f2fd', '#000', 1.6, 0.6) + poly([B, C, G, F], '#e3f2fd', '#000', 1.6, 0.4)
    s += line(A, D) + line(D, C) + line(E, H, '#000', 1.2, '4,3') + line(H, G, '#000', 1.2, '4,3') + line(D, H, '#000', 1.2, '4,3')
    for n, p, d in [('A', A, (-10, 0)), ('B', B, (8, 10)), ('C', C, (10, -4)), ('D', D, (-8, -8)), ('E', E, (-10, 6)), ('F', F, (8, 10)), ('G', G, (10, 0)), ('H', H, (-10, -6))]:
        s += L(p, n, d[0], d[1], 13)
    s += L(lerp(E, F, 0.5), '6', 0, 14, 13, BLU, 'bold') + L(lerp(B, F, 0.5), '8', 14, 0, 13, BLU, 'bold') + L(lerp(F, G, 0.5), '6', 12, 8, 13, BLU, 'bold')
    return svg(200, 270, s)


def fig_tri(stage=0):
    """直角三角形 ABF（∠B＝90°、AB＝6、BF＝8）と垂線 BI"""
    F, A, B = S(Fp), S(Ap), S(Bp)
    I = S(Ip)
    s = poly([A, B, F]) + rightmark(B, A, F, 8)
    if stage:
        s += line(B, I, RED, 2) + rightmark(I, B, F, 8, RED) + dot(I, 3, RED) + L(I, 'I', -12, 4, 13, RED)
    s += L(A, 'A', 0, -8) + L(B, 'B', 10, 0) + L(F, 'F', 0, 16)
    s += L(lerp(A, B, 0.5), '6', 10, -4, 13, BLU, 'bold') + L(lerp(B, F, 0.5), '8', 10, 6, 13, BLU, 'bold')
    return svg(310, 260, s)


A = [
    ('⑴', '体積（直方体・三角柱）', [
        ('底面が1辺6cmの正方形で，高さが8cmの直方体の容器に，水がいっぱいに入っています。水の体積を求めなさい。', 14),
        ('底面が，直角をはさむ2辺が6cmと \\(\\dfrac{9}{2}\\) cmの直角三角形で，高さが6cmの三角柱の体積を求めなさい。', 16)]),
    ('⑵', '直角三角形の相似（斜辺への垂線）', [
        ('∠B＝90°，AB＝6cm，BF＝8cm の直角三角形ABFで，AF の長さを求めなさい。', 14, fig_tri(), 36),
        ('上の三角形で，B から AF に垂線 BI をひきます。FI の長さを求めなさい。', 24)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '直方体 ＝ 底面積×高さ、三角柱 ＝ 三角形×高さ')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], m(r'288\ \text{cm}^3'), calc([(r'6\times6\times8=288', '')])),
                   ac('⑴-2', Q['⑴-2'], m(r'81\ \text{cm}^3'), calc([(r'\dfrac{1}{2}\times6\times\dfrac{9}{2}\times6=81', '')]))))
    o.append(akh('⑵', '△FIB∽△FBA（2つの角が等しい）'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], '10cm', calc([(r'\sqrt{6^2+8^2}=10', '三平方の定理（3：4：5 の2倍）')])),
                   ac('⑵-2', Q['⑵-2'], m(r'\dfrac{32}{5}\ \text{cm}'), calc([(r'FI:FB=FB:FA', '△FIB∽△FBA'), (r'FI:8=8:10', ''), (r'FI=\dfrac{64}{10}=\dfrac{32}{5}', '')], 'sm'), fig_tri(1), 36)))
    return o


B = [
    ('1辺6cmの正方形を底面とし，高さが8cmの透明でふたのない直方体の容器ABCD−EFGHを水で満たし，水平な床の上に置きました。辺FGを床につけたまま，線分AFが床と垂直になるように容器を傾けて，水をこぼしました。容器に残っている水の体積を求めなさい。（6点）', 50, fig_box(), 40),
    ('⑴ のとき，水面と線分AFとの交点をIとします。床から水面までの高さFIを求めなさい。（4点）', 34, fig_side(0), 52),
]


def b_answers():
    o = []
    o += bk(U, '⑴', ('空間図形', '容器を傾けたときに残る水の体積'), B[0][0], m(r'207\ \text{cm}^3'),
            step(1, '正面（面ABFE）から見る', '<p>AF が床に垂直なので A は F の真上。水面は水平で、いちばん低いふちの点 B を通る。水面と AE の交点を J とする。</p>', fig_side(1), 56),
            step(2, 'こぼれた部分 △AJB', calc([(r'\triangle JAB\backsim\triangle ABF', '∠A＝∠B＝90°、∠ABJ＝∠BFA'), (r'AJ:AB=AB:BF', ''), (r'AJ=\dfrac{6\times6}{8}=\dfrac{9}{2}', ''),
                                              (r'\triangle AJB=\dfrac{1}{2}\times6\times\dfrac{9}{2}=\dfrac{27}{2}', '')]), fig_side(2), 56),
            step(3, '残った水 ＝（面ABFE − △AJB）× 奥行き 6', calc([(r'6\times8-\dfrac{27}{2}=\dfrac{69}{2}', ''), (r'\dfrac{69}{2}\times6=207', '')])),
            fig=fig_box(), fw=36, kt=['正面から見た図（長方形 ABFE）で考える', '水面は B を通る水平な線', 'こぼれたのは三角柱 → 残りは 全体 − 三角柱'])
    o.append(wrap(miss(['× 水面が AE の中点を通るとする → ○ 水面は B を通る水平線で、AJ は相似で求める'])))
    o += bk(U, '⑵', ('空間図形', '床から水面までの高さ'), B[1][0], m(r'\dfrac{32}{5}\ \text{cm}'),
            step(1, 'I は B から AF への垂線の足', '<p>AF は床に垂直、水面は床に平行 → 水面と AF は垂直。だから BI⊥AF。</p>', fig_side(3), 56),
            step(2, '△FIB∽△FBA', calc([(r'AF=\sqrt{6^2+8^2}=10', ''), (r'FI:FB=FB:FA', ''), (r'FI=\dfrac{8\times8}{10}=\dfrac{32}{5}', '')])) + miss(['× FI＝8（辺 BF の長さ） → ○ 斜めに立っているので、高さは BF より短い']),
            fig=fig_side(0), fw=46, kt=['水面 ⊥ AF → I は垂線の足', '直角三角形の斜辺への垂線 → 相似'])
    return o


def blocks():
    return page(T, '本番 大問4（空間図形・容器を傾ける）と同じ型', A, a_answers(), B, b_answers(), '大問4 全2問（10点）。時間のめやす 12分')
