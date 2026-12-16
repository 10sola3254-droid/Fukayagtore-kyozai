# -*- coding: utf-8 -*-
"""2022 学校選択 大問2 の類題（本番：⑴ AC：AB＝1：√2 となる点Cの作図　⑵ y＝ax² と たこ形（AE＝EC，AC⊥BD）で a を求める）"""
from common import *   # noqa
from figs23 import ns  # noqa

U = '大問2'
T = '2022 数学（学校選択）類題プリント　大問2'


def L_(p, s, dx, dy, col='#000', size=14):
    return text((p[0] + dx, p[1] + dy), s, size, col, 'middle', 'bold')


WA, WB = (40, 190), (260, 190)
WM = cen(WA, WB)
WR = 110
WD = (WM[0] + WR * 0.5, WM[1] - WR * math.sqrt(3) / 2)
WC = (WA[0] + WR * math.sqrt(3), WA[1])


def fig_s30(stage):
    A, B, M, D, C = WA, WB, WM, WD, WC
    s = line(A, B, '#000', 1.6)
    if stage >= 1:
        rr = 150
        X = circ_inter(A, rr, B, rr)
        up, dn = sorted(X, key=lambda p: p[1])
        s += arc_around(A, rr, up, 10, BLU) + arc_around(B, rr, up, 10, ORG)
        s += line((M[0], up[1] - 6), (M[0], M[1] + 12), GRN, 1.6) + dot(M, 3.5, GRN) + L_(M, 'M', -10, 16, GRN, 13)
    if stage >= 2:
        s += arcpath(M, WR, 0, 180, '#7b1fa2', 1.6)
    if stage >= 3:
        s += arc_around(B, WR, D, 16, ORG) + dot(D, 4.5, '#7b1fa2') + L_(D, 'D', 8, -10, '#7b1fa2')
        s += poly([A, D, B], '#fff59d', '#555', 1.2, 0.45) + rightmark(D, A, B, 9, '#555') + line(M, D, '#999', 1, '4,3')
    if stage >= 4:
        s += arcpath(A, WR * math.sqrt(3), -3, 38, RED, 2) + dot(C, 5, RED) + L_(C, 'C', 0, 18, RED, 15)
    if stage == 5:
        s += L_(cen(D, B), '1', 12, -2, ORG, 14) + L_(cen(A, D), '√3', -14, -8, RED, 14) + L_((M[0], M[1] + 30), 'AB＝2', 0, 0, BLU, 13)
    s += dot(A, 3.5) + dot(B, 3.5) + L_(A, 'A', -10, 4) + L_(B, 'B', 10, 4)
    return ns(svg(300, 225, s))


KA = math.sqrt(3) / 6


def fig_kite(stage):
    a = KA
    A, B, C, D = (-2, 4 * a), (2, 4 * a), (4, 16 * a), (0, 16 * a)
    E = cen(A, C)
    pts = [(*A, 'A', -12, 4), (*B, 'B', 4, 16), (*C, 'C', 12, -2), (*D, 'D', -12, -6), (*E, 'E', -2, -10)]
    segs = [(A, C, '#000', 1.6), (B, D, '#000', 1.6), (D, C, '#000', 1.3)]
    polys = []
    if stage >= 1:
        polys = [([A, B, C, D], '#fff59d')]
        segs += [(A, B, BLU, 2.2), (B, C, BLU, 2.2), (D, A, GRN, 2.2), (D, C, GRN, 2.2)]
    if stage >= 2:
        segs += [(A, (0, 4 * a), RED, 2), ((0, 4 * a), D, RED, 2)]
    return ns(fig_par(a, (-3, 5), (-0.4, 5.2), pts=pts, segs=segs, polys=polys, w=300, h=270))


A = [
    ('⑴', '直径の上の円周角は 90°。1：2：√3 の直角三角形', [
        ('線分ABを直径とする円の円周上に，A，Bと異なる点Pをとります。∠APB の大きさを答えなさい。また，その理由を書きなさい。', 22),
        ('∠ADB＝90°，斜辺 AB＝8cm，BD＝4cm の直角三角形 ADB で，AD の長さを求めなさい。また，AD：AB を最も簡単な整数と √ の比で表しなさい。', 24)]),
    ('⑵', '等しい距離 → 三平方の式を2本 → ひいて消す', [
        ('座標平面上の2点 A(−2, 1)，C(4, 3) の間の距離を求めなさい。（座標の1目もり＝1cm）', 20),
        (r'\(x>0,\ y>0\) で，\(x^2+y^2=25\)，\((x-2)^2+y^2=17\) が成り立つとき，\(x,\ y\) の値を求めなさい。', 24)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '直径 AB を見こむ角は 90°。斜辺が短い辺の2倍 → 1：2：√3')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], '90°', '<p>中心 M とすると MA＝MP＝MB（半径）。△MAP と △MBP は二等辺三角形なので、∠APB は △APB の角の和 180° のちょうど半分 → 90°。</p>'),
                   ac('⑴-2', Q['⑴-2'], r'\(4\sqrt3\) cm，√3：2', calc([(r'AD^2+4^2=8^2', '底辺²＋高さ²＝斜辺²'), (r'AD^2=48,\ AD=4\sqrt3', '48＝4×4×3'), (r'4\sqrt3:8=\sqrt3:2', '4 でわる')], 'sm'))))
    o.append(akh('⑵', '2点間の距離＝√（x の差²＋y の差²）'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], r'\(2\sqrt{10}\) cm', calc([(r'6^2+2^2=40', 'x の差 6、y の差 2'), (r'\sqrt{40}=2\sqrt{10}', '40＝2×2×10')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], m('x=3,\\ y=4'), calc([(r'x^2-(x-2)^2=25-17', '上から下をひくと y² が消える'), (r'x^2-(x^2-4x+4)=8', '4回かけて展開'), (r'4x-4=8\quad x=3', ''), (r'y^2=25-9=16\quad y=4', '')], 'sm'))))
    return o


B = [
    ('下の図の線分AB上に点Cをとるとき，AC：AB＝√3：2 となる点Cをコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（6点）', 60, fig_s30(0), 62),
    (r'右の図において，曲線は関数 \(y=ax^2\)（\(a>0\)）のグラフで，曲線上に \(x\) 座標が −2，2 である 2 点 A，B をとります。また，曲線上に \(x\) 座標が 2 より大きい点 C をとり，C と \(y\) 座標が等しい \(y\) 軸上の点を D とします。線分 AC と線分 BD との交点を E とすると，AE＝EC で，AC⊥BD となりました。このとき，\(a\) の値を求めなさい。（6点）', 70, fig_kite(0), 56),
]


def b_answers():
    o = []
    o += bk(U, '⑴', ('作図', '1：2：√3 の直角三角形を使う'), B[0][0], '下の図の点C',
            step(1, 'どんな三角形をつくればよいか', '<p>AB を斜辺、短い辺がその半分の直角三角形 ADB をつくると、辺の比は BD：AB：AD＝1：2：√3。だから AD：AB＝√3：2。</p>'
                 + '<p>→ A を中心に半径 AD の弧をかけば、AB 上に AC＝AD となる C がとれる。</p>', fig_s30(5), 62),
            step(2, 'AB の垂直二等分線で中点 M、M を中心に AB を直径とする円', '<p>A（青）と B（オレンジ）を中心に弧 → 交点を結ぶ（緑）。M を中心に半径 MA の円（むらさき）。この円周上の点 D は ∠ADB＝90°。</p>', fig_s30(2), 62),
            step(3, 'B を中心に半径 BM の弧 → 円との交点が D', '<p>BD＝BM＝AB の半分。△MBD は正三角形なので ∠ABD＝60°、∠ADB＝90°。</p>', fig_s30(3), 62),
            step(4, 'A を中心に半径 AD の弧 → AB との交点が C', '<p>AC＝AD なので AC：AB＝AD：AB＝<b class="r">√3：2</b>。</p>', fig_s30(4), 62),
            fig=fig_s30(0), fw=50, kt=['1：1：√2 → 直角二等辺三角形、1：2：√3 → 30°・60°・90°', '直径の円 → 90°（円周角）', '長さを写すのは A を中心とする弧'])
    o.append(wrap(miss(['× AC を AB の半分にする → ○ 半分は BD（短い辺）。AC は長い方の辺 AD を写す', '× 作図の線を消す → ○ 消さない'])))
    o += bk(U, '⑵', (r'関数 \(y=ax^2\)', '垂直二等分線 → たこ形（BA＝BC，DA＝DC）'), B[1][0], r'\(a=\dfrac{\sqrt3}{6}\)',
            step(1, '等しい辺を見つける', '<p>AE＝EC、AC⊥BD → 直線 BD は AC の<b>垂直二等分線</b>。その上の B，D は A と C から等しい距離。</p>'
                 + calc([(r'BA=BC,\quad DA=DC', '青どうし・緑どうし'), (r'BA=2-(-2)=4,\quad DC=c', 'C(c, ac²)')]), fig_kite(1), 60),
            step(2, '三平方で式を2本（h＝C と A の高さの差）', '<p>A，B の y 座標は 4a、C，D は ac²。h＝ac²−4a とする。</p>'
                 + calc([(r'DA^2=2^2+h^2=c^2', 'DA＝DC（底辺 2、高さ h：赤）'), (r'BC^2=(c-2)^2+h^2=4^2', 'BC＝BA（底辺 c−2、高さ h）')]), fig_kite(2), 60),
            step(3, 'ひいて h² を消し、c を求める', calc([(r'4-(c-2)^2=c^2-16', '上の式から下の式をひく'), (r'4-(c^2-2c-2c+4)=c^2-16', '(c−2)² は 4回かけて展開'), (r'-c^2+4c=c^2-16', ''),
                                                    (r'2c^2-4c-16=0', ''), (r'c^2-2c-8=0', '2 でわる'), (r'(c+2)(c-4)=0', 'かけて −8、たして −2'), (r'c=4', 'c＞2 だから')])),
            step(4, 'h と a を求める', calc([(r'h^2=c^2-4=16-4=12', ''), (r'h=2\sqrt3', '12＝2×2×3、h＞0'), (r'h=a\times4^2-4a=12a', ''), (r'12a=2\sqrt3', ''), (r'a=\dfrac{2\sqrt3}{12}=\dfrac{\sqrt3}{6}', '2 で約分')])),
            kt=['AE＝EC，AC⊥BD → BD は AC の垂直二等分線', '垂直二等分線上の点は両はしから等しい距離', '三平方の式を2本つくり、ひいて h² を消す'])
    o.append(wrap(miss(['× AC＝BD など、ちがう辺を等しいとする → ○ 等しいのは BA＝BC、DA＝DC', '× c＝−2 も答える → ○ C の x 座標は 2 より大きい'])))
    return o


def blocks():
    return page(T, '本番 大問2（作図・関数 y＝ax²）と同じ型', A, a_answers(), B, b_answers(), '大問2 全2問（12点）。時間のめやす 12分')
