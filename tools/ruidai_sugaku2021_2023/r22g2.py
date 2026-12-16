# -*- coding: utf-8 -*-
"""2022 学力検査 大問2 の類題（本番：⑴ 半円の弧上に AO：AC＝1：√2 となる点Cの作図　⑵ y＝ax² と平行四辺形）"""
from common import *   # noqa
from figs23 import ns, fig_func  # noqa

U = '大問2'
T = '2022 数学（学力検査）類題プリント　大問2'


def lab(p, s, dx, dy, col='#000', size=15):
    return text((p[0] + dx, p[1] + dy), s, size, col, 'middle', 'bold')


def _two_arcs(P1, P2, r, X, c1=BLU, c2=ORG, span=16):
    return arc_around(P1, r, X, span, c1) + arc_around(P2, r, X, span, c2)


def fig_perp_on(stage):
    """直線ℓ上の点Oを通る垂線"""
    O = (160, 170)
    r = 60
    P, Q = (O[0] - r, O[1]), (O[0] + r, O[1])
    s = line((20, 170), (300, 170), '#000', 1.4) + lab((300, 170), 'ℓ', 6, -8, '#000', 14)
    rr = 95
    X = (O[0], O[1] - math.sqrt(rr * rr - r * r))
    if stage >= 1:
        s += arc_around(O, r, P, 20, GRN) + arc_around(O, r, Q, 20, GRN) + dot(P, 3, GRN) + dot(Q, 3, GRN) + lab(P, 'P', 0, 18, GRN, 13) + lab(Q, 'Q', 0, 18, GRN, 13)
    if stage >= 2:
        s += _two_arcs(P, Q, rr, X) + dot(X, 3, '#555')
    if stage >= 3:
        s += line(O, (O[0], X[1] - 25), RED, 2.2) + rightmark(O, Q, X, 10, RED)
    s += dot(O, 4) + lab(O, 'O', -10, 18)
    return ns(svg(320, 200, s))


SO, SR = (150, 190), 115
SA, SB = (SO[0] - SR, SO[1]), (SO[0] + SR, SO[1])


def fig_semi45(stage):
    """中心角180°のおうぎ形。∠BOC＝45° となる弧上の点C。stage1 垂直二等分線の弧、2 OD、3 角の二等分線、4 C"""
    O, A, B = SO, SA, SB
    s = '<path d="M%.1f %.1f A%d %d 0 0 1 %.1f %.1f" fill="none" stroke="#000" stroke-width="1.6"/>' % (*A, SR, SR, *B) + line(A, B, '#000', 1.6)
    D = (O[0], O[1] - SR)
    rr = 150
    X = (O[0], O[1] - math.sqrt(rr * rr - SR * SR))
    if stage >= 1:
        s += _two_arcs(A, B, rr, X, BLU, ORG, 12) + dot(X, 3, '#555')
    if stage >= 2:
        s += line(O, (O[0], X[1] - 6), GRN, 1.8) + rightmark(O, B, D, 10, GRN) + dot(D, 4, GRN) + lab(D, 'D', -12, -6, GRN, 14)
    if stage >= 3:
        r1 = 55
        P1, P2 = (O[0] + r1, O[1]), (O[0], O[1] - r1)
        s += arc_around(O, r1, cp(O[0], O[1], r1, 45), 55, PUR if 'PUR' in globals() else '#7b1fa2')
        r2 = 50
        Y = circ_inter(P1, r2, P2, r2)
        Y = Y[0] if math.hypot(Y[0][0] - O[0], Y[0][1] - O[1]) > math.hypot(Y[1][0] - O[0], Y[1][1] - O[1]) else Y[1]
        s += _two_arcs(P1, P2, r2, Y, BLU, ORG, 14) + dot(Y, 3, '#555')
        s += line(O, cp(O[0], O[1], SR + 12, 45), RED, 1.8)
    if stage >= 4:
        C = cp(O[0], O[1], SR, 45)
        s += dot(C, 5, RED) + lab(C, 'C', 12, -6, RED, 16)
        s += angmark(O, B, C, 30, RED, 1.6, label='45°', lsize=12, lcolor=RED, at=(O[0] + 52, O[1] - 14))
    s += dot(O, 3.5) + lab(A, 'A', -10, 14) + lab(B, 'B', 10, 14) + lab(O, 'O', 0, 18)
    return ns(svg(300, 220, s))


def fig_pg(stage):
    a = 9 / 16
    pts = [(-2, 4 * a, 'A', -14, 16), (2, 4 * a, 'B', 12, 16), (4, 9, 'C', 12, -4), (0, 9, 'D', -14, -6)]
    if stage >= 1:
        pts = [(-2, 4 * a, 'A(−2, 4a)', -10, 18), (2, 4 * a, 'B(2, 4a)', 30, 16), (4, 9, 'C(4, 9)', 18, -10), (0, 9, 'D(0, 9)', -30, -8)]
    polys = [([(-2, 4 * a), (2, 4 * a), (4, 9), (0, 9)], '#fff59d' if stage >= 2 else '#eceff1')]
    segs = [((-2, 4 * a), (2, 4 * a), '#000', 1.6), ((2, 4 * a), (4, 9), '#000', 1.6), ((4, 9), (0, 9), '#000', 1.6), ((0, 9), (-2, 4 * a), '#000', 1.6)]
    if stage >= 2:
        segs.append(((0, 9), (0, 4 * a), RED, 2.4))
    return ns(fig_par(a, (-3.2, 5.4), (-0.8, 10.6), pts=pts, segs=segs, polys=polys, w=300, h=270))


A = [
    ('⑴', '1：√2 → 直角二等辺三角形 → 90° の作図', [
        ('直線ℓ上の点Oを通り，ℓに垂直な直線を，コンパスと定規を使って作図しなさい。', 30, fig_perp_on(0), 42),
        ('直角二等辺三角形で，等しい2辺の長さが 6cm のとき，残りの辺（斜辺）の長さを求めなさい。また，3辺の比を答えなさい。', 22)]),
    ('⑵', '放物線上の点と平行四辺形', [
        (r'関数 \(y=ax^2\) のグラフが点 (4, 8) を通るとき，\(a\) の値を求めなさい。', 18),
        ('座標平面上に A(−2, 1)，B(2, 1)，D(0, 5) があります。四角形 ABCD が平行四辺形になるときの点 C の座標を求めなさい。', 22)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '1：1：√2 は直角二等辺三角形 → 直角をつくる')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], '下の図', '<p>① O を中心に円をかき ℓ との交点 P，Q（緑）。② P，Q を中心に同じ半径の弧（青・オレンジ）。③ 交点と O を結ぶ（赤）。</p>', fig_perp_on(3), 55),
                   ac('⑴-2', Q['⑴-2'], '6√2 cm，1：1：√2', calc([(r'6^2+6^2=\text{斜辺}^2', '底辺²＋高さ²＝斜辺²'), (r'\text{斜辺}^2=72', ''), (r'\text{斜辺}=\sqrt{72}=6\sqrt2', '72＝6×6×2')], 'sm'))))
    o.append(akh('⑵', '点を式に代入 → 平行四辺形は「同じだけ動く」'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], r'\(a=\dfrac{1}{2}\)', calc([(r'8=a\times4^2', 'x＝4，y＝8 を代入'), (r'16a=8', ''), (r'a=\dfrac{8}{16}=\dfrac{1}{2}', '8 で約分')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], '(4, 5)', '<p>A→B は右へ 4。平行四辺形なので D→C も右へ 4。</p>' + calc([(r'C(0+4,\ 5)=(4,\ 5)', 'DC＝AB')], 'sm'))))
    return o


B = [
    ('下の図は，OAを半径とする中心角180°のおうぎ形です。\\(\\overset{\\frown}{AB}\\) 上に点Cをとるとき，∠BOC＝45° となる点Cをコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（5点）', 60, fig_semi45(0), 62),
    (r'右の図において，曲線は関数 \(y=ax^2\)（\(a>0\)）のグラフで，曲線上に \(x\) 座標が −2，2 である 2 点 A，B をとります。また，曲線上に \(x\) 座標が 2 より大きい点 C をとり，C と \(y\) 座標が等しい \(y\) 軸上の点を D とします。点 D の \(y\) 座標が 9 のとき，四角形 ABCD が平行四辺形になりました。このとき，\(a\) の値と平行四辺形 ABCD の面積を求めなさい。ただし，座標軸の単位の長さを 1cm とします。（5点）', 60, fig_pg(0), 62),
]


def b_answers():
    o = []
    o += bk(U, '⑴', ('作図', '∠BOC＝45° の点を作図する'), B[0][0], '下の図の点C',
            step(1, '45° は 90° の半分', '<p>まず O で AB に垂直な直線をかいて <b>90°</b>（∠BOD）をつくる。その角を<b>二等分</b>すると <b class="r">45°</b>。</p>'
                 + calc([(r'90^\circ\div2=45^\circ', '')])),
            step(2, 'O を通る AB の垂線をかく（D）', '<p>A（青）と B（オレンジ）を中心に、同じ半径の弧をかいて交点をつくる。交点と O を結ぶ（緑）。弧との交点が D（∠BOD＝90°）。</p>', fig_semi45(2), 72),
            step(3, '∠BOD の二等分線をかく → 弧との交点が C', '<p>O を中心に弧（むらさき）をかき、OB，OD との交点からそれぞれ同じ半径の弧（青・オレンジ）。交点と O を結ぶ（赤）。弧 AB との交点が <b class="r">C</b>。</p>', fig_semi45(4), 78),
            fig=fig_semi45(0), fw=50, kt=['90° → 垂線、45° → 垂線＋角の二等分線', '60° → 正三角形、30° → 正三角形＋二等分線'])
    o.append(wrap(miss(['× 分度器のように目分量で 45° をとる → ○ 垂線と二等分線で作図する', '× ∠AOC＝45° の方をとる → ○ 「∠BOC」なので B 側', '× 作図の線を消す → ○ 消さない'])))
    o += bk(U, '⑵', (r'関数 \(y=ax^2\)', '平行四辺形 → AB＝DC を使う'), B[1][0], r'\(a=\dfrac{9}{16}\)，面積 27 cm²',
            step(1, 'AB の長さと C の座標', calc([(r'AB=2-(-2)=4', 'A，B は y 軸について対称'), (r'DC=AB=4', '平行四辺形の向かい合う辺は等しい'), (r'C(4,\ 9)', 'D(0, 9) から右へ 4')]), fig_pg(1), 64),
            step(2, 'a を求める', calc([(r'9=a\times4^2', 'C(4, 9) を代入'), (r'16a=9', ''), (r'a=\dfrac{9}{16}', '')])),
            step(3, '面積＝底辺×高さ', calc([(r'4a=4\times\dfrac{9}{16}=\dfrac{9}{4}', 'A，B の y 座標'), (r'\text{高さ}=9-\dfrac{9}{4}=\dfrac{36}{4}-\dfrac{9}{4}=\dfrac{27}{4}', '9 を分母 4 に（赤い線）'), (r'4\times\dfrac{27}{4}=27', '底辺 AB × 高さ')]), fig_pg(2), 64),
            kt=['A，B の x 座標の差が AB の長さ', 'DC＝AB で C の x 座標が決まる', '高さは y 座標の差'])
    o.append(wrap(miss(['× C の x 座標を 2 にする → ○ DC＝4 なので 4', '× 高さを 9 にする → ○ AB は y＝9/4 の高さにあるので 9−9/4'])))
    return o


def blocks():
    return page(T, '本番 大問2（作図・関数 y＝ax²）と同じ型', A, a_answers(), B, b_answers(), '大問2 全2問（10点）。時間のめやす 9分')
