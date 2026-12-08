# -*- coding: utf-8 -*-
"""2025 学校選択 大問4 の類題（本番：y＝ax²　⑴直線の式 ⑵三角形を x 軸のまわりに回転 ⑶面積が等しくなる点P）"""
from common import *   # noqa
import r25g4 as G

U = '大問4'
T = '2025 数学（学校選択）類題プリント　大問4'
TT = -10 + 4 * math.sqrt(13)


def fig2(stage=0):
    a = 0.25
    pts = [(-2, 1, 'A', -14, -4), (6, 9, 'B', 8, 4)]
    lines = [(1, 3, BLU, 'ℓ')]
    segs, polys = [((0, 0), (-2, 1), '#000', 1.4)], []
    if stage >= 1:
        lines.append((-0.5, 12, ORG, ''))
        pts.append((24, 0, 'C', -4, 16))
    if stage >= 2:
        polys.append(([(0, 0), (-2, 1), (24, 0)], '#fff59d'))
        segs.append(((-2, 1), (24, 0), '#000', 1.4))
    return fig_par(a, (-4, 25), (-1, 13), pts, segs, polys, lines, 320, 220)


def fig_cone2(stage=0):
    """△OAC を x 軸のまわりに回転：大きい円すい（底面の中心 H、頂点 C）から小さい円すい（頂点 O）をひく"""
    H, O_, C, A_ = (40, 100), (80, 100), (300, 100), (40, 60)
    A2 = (40, 140)
    s = line((10, 100), (315, 100), '#999', 1, '4,3')
    s += '<ellipse cx="40" cy="100" rx="10" ry="40" fill="#fff59d" stroke="#000" stroke-width="1.4"/>'
    s += poly([A_, C, A2], '#fff59d', '#000', 1.4, 0.6) + poly([A_, O_, A2], '#bbdefb' if stage else 'none', BLU, 1.4, 0.8)
    s += text((40, 52), 'A', 13) + text((30, 116), 'H', 13) + text((84, 116), 'O', 13) + text((300, 116), 'C', 13)
    s += text((55, 82), '1', 12, RED, 'middle', 'bold') + text((170, 125), 'HC＝26', 12, ORG, 'middle', 'bold') + text((60, 125), '2', 12, BLU, 'middle', 'bold')
    return svg(320, 160, s)


def fig3(stage=0, t=TT):
    a = 0.25
    pts = [(-2, 1, 'A', -14, -4), (6, 9, 'B', 8, 4), (6, 0, 'D', 4, 16), (t, a * t * t, 'P', 8, 12)]
    segs = [((6, 9), (6, 0), '#000', 1.4), ((0, 0), (-2, 1), '#000', 1.4), ((0, 0), (t, a * t * t), '#000', 1.4), ((-2, 1), (t, a * t * t), '#000', 1.4),
            ((6, 9), (t, a * t * t), '#000', 1.4), ((6, 0), (t, a * t * t), '#000', 1.4)]
    polys = []
    pts2 = []
    if stage:
        polys = [([(0, 0), (-2, 1), (t, a * t * t)], '#fff59d'), ([(6, 9), (6, 0), (t, a * t * t)], '#c8e6c9')]
        pts2 = [(0, t / 2, 'K', -14, -2)]
    return fig_par(a, (-4, 7.5), (-1, 10.5), pts + pts2, segs, polys, [(1, 3, BLU, 'ℓ')], 300, 260)


A = [
    G.A[0],
    ('⑵', 'x 軸のまわりに回転した立体（円すい − 円すい）', [
        ('直角をはさむ2辺が3cm，4cmの直角三角形を，4cmの辺を軸として1回転させてできる立体の体積を求めなさい。', 22),
        ('3点O(0, 0)，A(−1, 2)，C(3, 0) を頂点とする△OACを，\\(x\\) 軸を軸として1回転させてできる立体の体積を求めなさい（座標の1目もりは1cm）。', 26)]),
    ('⑶', '平行な直線・△OAP の面積（y 軸で分ける）', [
        ('関数 \\(y=x^2\\) のグラフ上の2点A(−1, 1)，B(2, 4) があります。点Bを通り直線OAに平行な直線の式を求めなさい。', 22),
        ('上の2点A，Bについて，△OAB の面積を求めなさい。', 22)]),
]


def a_answers():
    Q = AQ(A)
    o = G.a_answers()[:2]
    o.append(akh('⑵', r'円すい ＝ \(\dfrac{1}{3}\times\pi\times(\text{半径})^2\times\text{高さ}\)'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], m(r'12\pi\ \text{cm}^3'), calc([(r'\dfrac{1}{3}\times\pi\times3^2\times4=12\pi', '半径 3、高さ 4')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], m(r'4\pi\ \text{cm}^3'), calc([(r'H(-1,\ 0),\ AH=2', 'A から x 軸に垂線'), (r'\dfrac{1}{3}\pi\times2^2\times HC-\dfrac{1}{3}\pi\times2^2\times HO', '大きい円すい − 小さい円すい'), (r'=\dfrac{4}{3}\pi\times(4-1)=4\pi', 'HC＝4、HO＝1')], 'sm'))))
    o.append(akh('⑶', '平行 ＝ 傾きが同じ／三角形は y 軸で2つに分ける'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], m(r'y=-x+6'), calc([(r'OA\ \text{の傾き}=\dfrac{1}{-1}=-1', ''), (r'4=-1\times2+b\quad b=6', 'B を代入')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], '3', calc([(r'AB:\ y=x+2', '傾き＝\\(\\dfrac{4-1}{2+1}\\)＝1'), (r'K(0,\ 2)', 'AB と y 軸の交点'), (r'\dfrac{1}{2}\times2\times\{2-(-1)\}=3', '底辺 OK、高さは x 座標の差')], 'sm'))))
    return o


B = [
    G.B[0],
    ('点Bを通り直線AOに平行な直線をひき，\\(x\\) 軸との交点をCとします。△OACを \\(x\\) 軸を軸として1回転させてできる立体の体積を求めなさい。ただし，座標軸の単位の長さを1cmとします。（6点）', 50, fig2(1), 62),
    ('点Bから \\(x\\) 軸に垂線をひき，\\(x\\) 軸との交点をDとします。曲線上の \\(0\\lt x\\lt6\\) の範囲に，\\(x\\) 座標が \\(t\\) である点Pをとります。△OAPの面積と△BDPの面積が等しくなるとき，点Pの \\(x\\) 座標を求めなさい。（6点）', 60, fig3(), 58),
]


def b_answers():
    o = []
    src = G.b_answers()
    cut = [i for i, h in enumerate(src) if 'class="hd"' in h]
    o += src[cut[0]:cut[1]]
    o += bk(U, '⑵', ('関数と回転体', '三角形を x 軸のまわりに1回転'), B[1][0], m(r'8\pi\ \text{cm}^3'),
            step(1, 'C の座標', calc([(r'AO\ \text{の傾き}=\dfrac{1}{-2}=-\dfrac{1}{2}', ''), (r'9=-\dfrac{1}{2}\times6+b\quad b=12', 'B(6, 9) を代入'), (r'0=-\dfrac{1}{2}x+12\quad x=24', 'C(24, 0)')]), fig2(2), 56),
            step(2, '回転させた立体 ＝ 大きい円すい − 小さい円すい', calc([(r'H(-2,\ 0),\ AH=1', 'A から x 軸へ垂線'), (r'\dfrac{1}{3}\pi\times1^2\times26-\dfrac{1}{3}\pi\times1^2\times2', 'HC＝24−(−2)＝26、HO＝2'),
                                                                   (r'=\dfrac{1}{3}\pi\times(26-2)=8\pi', '')]), fig_cone2(1), 66),
            fig=fig2(1), fw=50, kt=['平行な直線は傾きが同じ', 'A から x 軸に垂線 AH → 2つの円すいの差'])
    o.append(wrap(miss(['× 円すい AHC だけで答える → ○ O の左の部分（円すい AHO）はふくまれないのでひく'])))
    o += bk(U, '⑶', ('関数', '面積が等しくなる点P'), B[2][0], m(r'-10+4\sqrt{13}'),
            step(1, '△OAP を y 軸で2つに分ける', calc([(r'\text{直線}AP\ \text{の切片}=-\dfrac{1}{4}\times(-2)\times t=\dfrac{t}{2}', 'y＝ax² 上の2点（x＝p, q）を通る直線の切片は −apq'),
                                                   (r'\triangle OAP=\dfrac{1}{2}\times\dfrac{t}{2}\times(t+2)=\dfrac{t^2+2t}{4}', '底辺 OK、高さは x 座標の差')]), fig3(1), 54),
            step(2, '△BDP', calc([(r'\triangle BDP=\dfrac{1}{2}\times9\times(6-t)', '底辺 BD＝9、高さは横の長さ 6−t')])),
            step(3, '方程式を解く', calc([(r'\dfrac{t^2+2t}{4}=\dfrac{9(6-t)}{2}', ''), (r't^2+2t=18(6-t)', '両辺に 4 をかける'), (r't^2+20t-108=0', ''),
                                         (r't=-10\pm\sqrt{100+108}=-10\pm4\sqrt{13}', '解の公式（b が偶数）'), (r't=-10+4\sqrt{13}', '0＜t＜6（約 4.4）')])) + miss(['× 切片を t にする → ○ −a×(−2)×t＝\\(\\dfrac{t}{2}\\)', '× −10−4√13 も答える → ○ 0＜t＜6 だけ']),
            fig=fig3(), fw=50, kt=['△OAP は y 軸で2つに分ける（切片を使う）', '面積を t の式にして方程式'])
    return o


def blocks():
    return page(T, '本番 大問4（関数 y＝ax²）と同じ型', A, a_answers(), B, b_answers(), '大問4 全3問（16点）。時間のめやす 15分')
