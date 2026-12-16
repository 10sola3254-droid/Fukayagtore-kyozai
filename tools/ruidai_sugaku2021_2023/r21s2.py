# -*- coding: utf-8 -*-
"""2021 学校選択 大問2 の類題（本番：⑴ 2直線から等距離＆2点から等距離の点Pの作図　⑵ y＝ax² の △AOC を x 軸のまわりに回転）"""
from common import *   # noqa
from figs23 import *  # noqa
from kit import L, inter  # noqa
import math

U = '大問2'
T = '2021 数学（学校選択）類題プリント　大問2'
PUR = '#7b1fa2'


def lab(p, s, dx, dy, col='#000', size=15):
    return text((p[0] + dx, p[1] + dy), s, size, col, 'middle', 'bold')


O_ = (40, 205)
TH = math.radians(40)
U_ = (math.cos(TH), -math.sin(TH))
At = lambda t: (O_[0] + U_[0] * t, O_[1] + U_[1] * t)
AA, BB = At(95), At(205)
MM = At(150)
BIS = (math.cos(TH / 2), -math.sin(TH / 2))
PP = (O_[0] + BIS[0] * 150 / math.cos(TH / 2), O_[1] + BIS[1] * 150 / math.cos(TH / 2))


def fig_c(stage=0, W=340, H=225):
    """stage1 角の二等分線の弧，2 角の二等分線，3 AB の垂直二等分線，4 P"""
    s = line((10, O_[1]), (W - 10, O_[1]), '#000', 1.4) + lab((W - 10, O_[1]), 'ℓ', 4, -8, '#000', 14)
    s += line(At(-25), At(265), '#000', 1.4) + lab(At(265), 'm', 10, 4, '#000', 14)
    if stage >= 1:
        r = 55
        D1, D2 = (O_[0] + r, O_[1]), At(r)
        s += arc_around(O_, r, D1, 14, PUR) + arc_around(O_, r, D2, 14, PUR) + dot(D1, 3, PUR) + dot(D2, 3, PUR)
        X = circ_inter(D1, 50, D2, 50)
        X = X[0] if math.dist(X[0], O_) > math.dist(X[1], O_) else X[1]
        s += arc_around(D1, 50, X, 16, BLU) + arc_around(D2, 50, X, 16, ORG) + dot(X, 3, '#555')
    if stage >= 2:
        E = (O_[0] + BIS[0] * 290, O_[1] + BIS[1] * 290)
        s += line(O_, E, GRN, 1.8)
    if stage >= 3:
        rr = 80
        Y = circ_inter(AA, rr, BB, rr)
        for y in Y:
            s += arc_around(AA, rr, y, 14, BLU) + arc_around(BB, rr, y, 14, ORG)
        s += line(lerp(Y[0], Y[1], -0.1), lerp(Y[0], Y[1], 1.1), RED, 1.8)
    if stage >= 4:
        s += dot(PP, 5, RED) + lab(PP, 'P', 14, 6, RED, 16)
    s += dot(AA, 4) + dot(BB, 4) + lab(AA, 'A', -10, -8) + lab(BB, 'B', -10, -8)
    return ns(svg(W, H, s))


def fig_v(stage=0):
    pts = [(-2, 4, 'A', -12, -4), (1, 1, 'B', 12, -2), (2, 0, 'C', 6, 16)]
    if stage:
        pts = [(-2, 4, 'A(−2, 4)', -10, -10), (1, 1, 'B', 12, -2), (2, 0, 'C(2, 0)', 10, 16)]
    polys = [([(-2, 4), (0, 0), (2, 0)], '#fff59d')] if stage else []
    segs = [((-2, 4), (-2, 0), RED, 2)] if stage else []
    return ns(fig_par(1, (-3.2, 3.2), (-1, 6), pts=pts, segs=segs, polys=polys, lines=[(-1, 2, '#000', 'ℓ')], w=280, h=260))


def cones(stage):
    """回転体：大きい円錐（A→C）−小さい円錐（A→O）の横から見た図"""
    k = 30
    ox, oy = 110, 140
    P = lambda x, y: (ox + x * k, oy - y * k)
    s = line(P(-3.3, 0), P(3.3, 0), '#888', 1.2) + text(P(3.4, -0.3), 'x', 12)
    s += '<ellipse cx="%.1f" cy="%.1f" rx="%d" ry="%d" fill="none" stroke="#000" stroke-width="1.4"/>' % (*P(-2, 0), 14, 4 * k)
    big = [P(-2, 4), P(2, 0), P(-2, -4)]
    sm = [P(-2, 4), P(0, 0), P(-2, -4)]
    s += poly(big, '#bbdefb' if stage else 'none', '#000', 1.6, 0.7)
    s += poly(sm, '#fff' if stage else 'none', RED if stage else '#000', 1.6, 1, '5,3' if stage else None)
    s += dot(P(0, 0), 3) + text(P(0.1, -0.45), 'O', 12) + text(P(2.2, -0.45), 'C', 12)
    s += dim(P(-2, 0), P(-2, 4), '4', 12, BLU, 12, side=-1) + dim(P(-2, -4), P(2, -4), '4', 12, BLU, 12, side=1) + dim(P(-2, -3.2), P(0, -3.2), '2', 8, RED, 12, side=-1)
    return ns(svg(250, 290, s))


A = [
    ('⑴', '2直線から等しい距離 → 角の二等分線', [
        ('直線 ℓ と直線 m がつくる角（右の図で A，B がある側）の二等分線を，コンパスと定規を使って作図しなさい。', 34, fig_c(0), 62),
        ('「直線 ℓ と直線 m から等しい距離にある点」と「2点 A，B から等しい距離にある点」は，それぞれどんな線の上にありますか。', 14)]),
    ('⑵', '回転体の体積（円錐の組み合わせ）', [
        ('底面の半径が 3cm，高さが 4cm の円錐の体積を求めなさい。', 14),
        ('底面の半径 3cm，高さ 6cm の円錐から，同じ底面で高さ 2cm の円錐をくりぬいた立体の体積を求めなさい。', 18)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '2直線から等しい → 角の二等分線，2点から等しい → 垂直二等分線')]
    o.append(apair(ac('⑴-1', '角の二等分線', '下の図の緑の直線', '<p>O を中心に弧（紫）→ 2つの交点から同じ半径で弧（青・オレンジ）→ O と交点を結ぶ。</p>', fig_c(2), 55),
                   ac('⑴-2', '等しい距離', 'ℓ と m のつくる角の二等分線，線分 AB の垂直二等分線', '')))
    o.append(akh('⑵', r'円錐の体積＝\(\dfrac{1}{3}\)×底面積×高さ。くりぬき → ひき算'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], m(r'12\pi') + ' cm³', calc([(r'\dfrac{1}{3}\times\pi\times3^2\times4=12\pi', '')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], m(r'12\pi') + ' cm³', calc([(r'\dfrac{1}{3}\times9\pi\times6-\dfrac{1}{3}\times9\pi\times2', ''), (r'=18\pi-6\pi=12\pi', '')], 'sm'))))
    return o


B = [
    ('下の図のように，直線 ℓ と直線 ℓ 上にない2点 A，B があり，この2点を通る直線を m とします。直線 ℓ と直線 m からの距離が等しくなる点のうち，2点 A，B から等しい距離にある点を P とするとき，点 P をコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（5点）', 6, fig_c(0), 90),
    (r'右の図で，曲線は関数 \(y=x^2\) のグラフです。曲線上に \(x\) 座標が −2，1 である 2 点 A，B をとり，この 2 点を通る直線 ℓ をひきます。直線 ℓ と \(x\) 軸との交点を C とするとき，△AOC を \(x\) 軸を軸として 1 回転させてできる立体の体積を求めなさい。ただし，円周率は π とし，座標軸の単位の長さを 1cm とします。（6点）', 50, fig_v(0), 52),
]


def b_answers():
    o = []
    o += bk(U, '⑴', ('作図', '角の二等分線と垂直二等分線の交点'), B[0][0], '下の図の点P',
            step(1, 'ℓ と m のつくる角の二等分線', '<p>ℓ と m の交点を中心に弧（紫）→ 2つの交点から同じ半径で弧（青・オレンジ）→ 結ぶ（緑）。</p>' + bigfig(fig_c(2), 92)),
            step(2, 'AB の垂直二等分線 → 交点が P', '<p>A，B を中心に同じ半径の弧 → 2つの交点を結ぶ（赤）。緑と赤の交点が <b class="r">P</b>。</p>' + bigfig(fig_c(4), 92)),
            kt=['ℓ と m から等しい距離 → ℓ と m のつくる角の二等分線', 'A，B から等しい距離 → AB の垂直二等分線', '2本の線の交点が P'])
    o.append(wrap(miss(['× 角の二等分線を ℓ と AB の間でかく → ○ ℓ と m（A，B を通る直線）の交点の角', '× 作図の線を消す → ○ 消さない'])))
    o += bk(U, '⑵', ('空間図形', '回転体の体積＝大きい円錐−小さい円錐'), B[1][0], m(r'\dfrac{32}{3}\pi') + ' cm³',
            step(1, 'A，B → 直線ℓ → C', calc([(r'A(-2,\ 4),\ B(1,\ 1)', 'y＝x² に代入'), (r'\text{傾き}=\dfrac{1-4}{1-(-2)}=-1', ''), (r'1=-1+b\quad b=2\quad y=-x+2', ''), (r'0=-x+2\quad C(2,\ 0)', '')]), fig_v(1), 42),
            step(2, '回転させた立体 → 体積', '<p>AC を回すと大きい円錐（青），AO を回すと小さい円錐（赤の点線）。<b>大きい円錐 − 小さい円錐</b>。半径はどちらも 4。</p>'
                 + calc([(r'\text{大}=\dfrac{1}{3}\times\pi\times4^2\times4=\dfrac{64}{3}\pi', '高さ 2＋2＝4'),
                         (r'\text{小}=\dfrac{1}{3}\times\pi\times4^2\times2=\dfrac{32}{3}\pi', '高さ 2'),
                         (r'\dfrac{64}{3}\pi-\dfrac{32}{3}\pi=\dfrac{32}{3}\pi', '')]), cones(1), 40) + miss(['× 大きい円錐だけ計算 → ○ O の側がくりぬかれている', '× 1/3 をかけわすれ → ○ 円錐は 1/3×底面積×高さ']),
            kt=['直線の式 → x 軸との交点 C', '△AOC を回す → 大きい円錐 − 小さい円錐', '半径＝A の y 座標，高さ＝x 座標の差'])
    return o


def blocks():
    return page(T, '本番 大問2（作図・関数と回転体）と同じ型', A, a_answers(), B, b_answers(), '大問2 全2問（11点）。時間のめやす 10分')
