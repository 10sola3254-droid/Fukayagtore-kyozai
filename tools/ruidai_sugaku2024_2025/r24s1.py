# -*- coding: utf-8 -*-
"""2024 学校選択 大問1 の類題（本番 ⑴〜⑽。⑷⑸⑼⑽ は学力検査 ⑿⒂⑽⒃ と同じ型）"""
from common import *   # noqa
from kit import L
import r24g1 as G

U = '大問1'
T = '2024 数学（学校選択）類題プリント　大問1'
MAP = {'⑿': '⑷', '⒂': '⑸', '⑽': '⑼', '⒃': '⑽'}


def gA(no):
    return [x for x in G.A if x[0] == no][0]


def gB(no):
    return G.B[NO.index(no)]


def pick_a(no):
    src = G.a_answers()
    for i, h in enumerate(src):
        if h.startswith('<div class="akh">' + no):
            return [x.replace(no + '-', MAP[no] + '-').replace('<div class="akh">' + no, '<div class="akh">' + MAP[no]) for x in src[i:i + 2]]
    return []


def pick_b(no):
    out, on = [], False
    for h in G.b_answers():
        if 'class="hd"' in h:
            on = ('大問1' + no) in h
        if on:
            out.append(h.replace('大問1' + no, '大問1' + MAP[no]))
    return out


def fig_pg2(stage=0):
    A_, B_, C_, D_ = (60, 20), (20, 170), (230, 170), (270, 20)
    E_ = lerp(A_, D_, 1 / 3)
    F_ = lerp(C_, D_, 0.5)
    import kit
    G_ = kit.inter(A_, C_, B_, E_)
    s = ''
    if stage == 1:
        s += poly([A_, G_, E_], '#ffcdd2', 'none', 0, 0.8) + poly([C_, G_, B_], '#bbdefb', 'none', 0, 0.8)
    if stage == 2:
        s += poly([A_, B_, G_], '#fff59d', 'none', 0, 0.8) + poly([D_, E_, F_], '#c8e6c9', 'none', 0, 0.8)
    s += poly([A_, B_, C_, D_]) + line(A_, C_) + line(B_, E_) + line(E_, F_)
    s += tick(C_, F_, 2) + tick(F_, D_, 2)
    s += L(A_, 'A', -8, -6) + L(B_, 'B', -10, 8) + L(C_, 'C', 10, 8) + L(D_, 'D', 10, -6) + L(E_, 'E', 0, -10) + L(F_, 'F', 12, 0) + L(G_, 'G', -4, 16)
    return svg(290, 190, s)


def fig_rot(stage=0):
    """直角二等辺三角形 ABC（∠A＝90°）、C を通り BC に垂直な直線ℓ"""
    C_, B_ = (230, 210), (50, 210)
    A_ = (140, 120)
    s = line((230, 20), (230, 240), '#000', 1.6) + text((240, 30), 'ℓ', 14)
    if stage:
        T_ = (230, 30)
        s += poly([C_, B_, T_], '#fff59d', ORG, 1.4, 0.6) + poly([C_, A_, T_], '#bbdefb', BLU, 1.4, 0.7)
        s += text((228, 26), 'T', 12, '#000', 'end')
    s += poly([A_, B_, C_]) + rightmark(A_, B_, C_, 9) + rightmark(C_, B_, (230, 100), 9)
    s += L(A_, 'A', 0, -10) + L(B_, 'B', -12, 4) + L(C_, 'C', 12, 12)
    return svg(270, 250, s)


A = [
    ('⑴', '分数の係数・累乗をふくむ乗除', [(r'\(4x^2y\div\dfrac{2}{3}xy\) を計算しなさい。', 22), (r'\((-3x)^2\times2y\div6x\) を計算しなさい。', 22)]),
    ('⑵', '因数分解してから代入する', [(r'\(x=\sqrt3+2\) のとき，\(x^2-4x+4\) の値を求めなさい。', 20), (r'\(x=\sqrt5+1,\ y=\sqrt5-1\) のとき，\(xy\) の値を求めなさい。', 18)]),
    ('⑶', '同じかたまりを A に置きかえる', [(r'2次方程式 \((x+2)^2=9\) を解きなさい。', 22), (r'2次方程式 \((x-3)^2-5(x-3)+6=0\) を解きなさい。', 24)]),
    ('⑷',) + gA('⑿')[1:],
    ('⑸',) + gA('⒂')[1:],
    ('⑹', '平行線と線分の比・面積の比', [('平行四辺形ABCDで，辺AD上に AE：AD＝1：2 となる点Eをとり，ACとBEの交点をGとします。AG：GC を求めなさい。', 16),
                                ('△ABCで，辺AC上に AG：GC＝1：3 となる点Gがあります。△ABG の面積は △ABC の何倍ですか。', 14)]),
    ('⑺', '放物線上の点の座標から a', [('関数 \\(y=ax^2\\) のグラフが点(2, 8)を通るとき，\\(a\\) の値を求めなさい。', 14),
                                  ('関数 \\(y=ax^2\\) のグラフ上の2点 A(−1, \\(a\\))，B(3, 9\\(a\\)) を通る直線の傾きが 4 のとき，\\(a\\) の値を求めなさい。', 22)]),
    ('⑻', '円すいの体積・直角二等辺三角形', [('底面の半径3cm，高さ3cmの円すいの体積を求めなさい。', 14),
                                   ('等しい2辺が4cmの直角二等辺三角形の，斜辺の長さと，直角の頂点から斜辺までの距離を求めなさい。', 18)]),
    ('⑼',) + gA('⑽')[1:],
    ('⑽',) + gA('⒃')[1:],
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '分数でわる → 逆数をかける')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], m('6x'), calc([(r'4x^2y\times\dfrac{3}{2xy}', '\\(\\dfrac{2}{3}\\) xy の逆数'), (r'=\dfrac{12x^2y}{2xy}=6x', '')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], m('3xy'), calc([(r'\dfrac{9x^2\times2y}{6x}', '(−3x)²＝9x²、÷6x は分母へ'), (r'=\dfrac{18x^2y}{6x}=3xy', '')], 'sm'))))
    o.append(akh('⑵', '因数分解 → 代入'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], '3', calc([(r'(x-2)^2=(\sqrt3)^2=3', '')])),
                   ac('⑵-2', Q['⑵-2'], '4', calc([(r'(\sqrt5+1)(\sqrt5-1)=5-1=4', '和と差の積')]))))
    o.append(akh('⑶', 'かたまりを A とおく'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], m(r'x=1,\ x=-5'), calc([(r'x+2=\pm3', '平方根'), (r'x=-2\pm3', '')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], m(r'x=5,\ x=6'), calc([(r'A^2-5A+6=0', 'A＝x−3'), (r'(A-2)(A-3)=0', ''), (r'x-3=2,\ 3', '')], 'sm'))))
    o += pick_a('⑿') + pick_a('⒂')
    o.append(akh('⑹', '平行線でできる相似な三角形（砂時計の形）'))
    o.append(apair(ac('⑹-1', Q['⑹-1'], '1：2', calc([(r'\triangle AGE\backsim\triangle CGB', 'AE∥BC'), (r'AG:GC=AE:CB=1:2', 'CB＝AD')], 'sm')),
                   ac('⑹-2', Q['⑹-2'], m(r'\dfrac{1}{4}') + ' 倍', calc([(r'\dfrac{AG}{AC}=\dfrac{1}{4}', '高さが同じ → 底辺の比')], 'sm'))))
    o.append(akh('⑺', '点の座標を式に代入'))
    o.append(apair(ac('⑺-1', Q['⑺-1'], m('a=2'), calc([(r'8=a\times2^2\quad a=2', '')])),
                   ac('⑺-2', Q['⑺-2'], m('a=2'), calc([(r'\dfrac{9a-a}{3-(-1)}=2a', '傾き'), (r'2a=4\quad a=2', '')], 'sm'))))
    o.append(akh('⑻', r'円すい ＝ \(\dfrac{1}{3}\times\pi r^2\times h\)、直角二等辺は 1：1：√2'))
    o.append(apair(ac('⑻-1', Q['⑻-1'], m(r'9\pi\ \text{cm}^3'), calc([(r'\dfrac{1}{3}\times\pi\times3^2\times3=9\pi', '')])),
                   ac('⑻-2', Q['⑻-2'], '斜辺 \\(4\\sqrt2\\) cm，距離 \\(2\\sqrt2\\) cm', calc([(r'4\times\sqrt2=4\sqrt2', ''), (r'\dfrac{4\sqrt2}{2}=2\sqrt2', '斜辺の半分（頂点から斜辺の中点）')], 'sm'))))
    o += pick_a('⑽') + pick_a('⒃')
    return o


B = [
    (r'\((-8x^2y)\div\dfrac{4}{3}xy^2\times(-3y)^2\) を計算しなさい。（4点）', 18),
    (r'\(x=\sqrt3+2,\ y=\sqrt3-2\) のとき，\(xy+2x-2y-4\) の値を求めなさい。（4点）', 18),
    (r'2次方程式 \(2(x+1)^2-3(x+1)-1=0\) を解きなさい。（4点）', 20),
    gB('⑿'),
    gB('⒂'),
    ('右の図のような平行四辺形ABCDがあり，辺AD上に AE：ED＝1：2 となる点E，辺CDの中点Fをとります。線分ACと線分BEとの交点をGとするとき，△ABG の面積は △DEF の面積の何倍になるか求めなさい。（5点）', 22, fig_pg2(), 50),
    ('関数 \\(y=ax^2\\) のグラフと，傾きが1である一次関数のグラフが，2点A，Bで交わっています。点Aの \\(x\\) 座標が −3，点Bの \\(x\\) 座標が 6 であるとき，\\(a\\) の値と，この一次関数の式を求めなさい。（5点）', 26),
    ('右の図のような，AB＝AC＝4cm，∠BAC＝90° の△ABCがあり，頂点Cを通り，辺BCに垂直な直線ℓをひきます。このとき，△ABCを，直線ℓを軸として1回転させてできる立体の体積を求めなさい。（5点）', 26, fig_rot(), 44),
    gB('⑽'),
    gB('⒃'),
]


def b_answers():
    o = []
    def blk(no, ttl, ans, *parts, kt=None):
        b = B[NO.index(no)]
        return bk(U, no, ttl, b[0], ans, *parts, fig=b[2] if len(b) > 2 else '', fw=min(b[3] if len(b) > 3 else 50, 50), kt=kt)
    o += blk('⑴', ('式の計算', '累乗と分数の係数をふくむ乗除'), m('-54xy'),
             step(1, '累乗を先に → わる分数は逆数をかける', calc([(r'(-3y)^2=9y^2', ''), (r'-8x^2y\times\dfrac{3}{4xy^2}\times9y^2', '\\(\\dfrac{4}{3}\\) xy² の逆数'), (r'=-\dfrac{8\times3\times9\times x^2y\times y^2}{4xy^2}', ''), (r'=-54xy', '216 と 4 を約分して 54。x と y も約分')])),
             miss(['× \\(\\dfrac{4}{3}\\) xy² の逆数を \\(\\dfrac{3}{4}\\) xy² とする → ○ 文字も分母へ：\\(\\dfrac{3}{4xy^2}\\)']))
    o += blk('⑵', ('式の値', '因数分解してから代入する'), '3',
             step(1, 'くくって因数分解', calc([(r'xy+2x-2y-4=x(y+2)-2(y+2)', ''), (r'=(x-2)(y+2)', '')])),
             step(2, '代入', calc([(r'x-2=\sqrt3,\quad y+2=\sqrt3', ''), (r'\sqrt3\times\sqrt3=3', '')])))
    o += blk('⑶', ('2次方程式', '同じかたまりを A に置きかえる'), m(r'x=\dfrac{-1\pm\sqrt{17}}{4}'),
             step(1, 'A＝x＋1 とおく', calc([(r'2A^2-3A-1=0', ''), (r'A=\dfrac{3\pm\sqrt{9+8}}{4}=\dfrac{3\pm\sqrt{17}}{4}', '解の公式')])),
             step(2, 'x にもどす', calc([(r'x=A-1=\dfrac{3\pm\sqrt{17}}{4}-\dfrac{4}{4}=\dfrac{-1\pm\sqrt{17}}{4}', '')])))
    o += pick_b('⑿') + pick_b('⒂')
    o += blk('⑹', ('平面図形', '平行四辺形の中の面積の比'), m(r'\dfrac{3}{4}') + ' 倍',
             step(1, 'AG：GC', calc([(r'AE:CB=1:3', 'AE は AD の ⅓、CB＝AD'), (r'AG:GC=1:3', '△AGE∽△CGB')]), fig_pg2(1), 50),
             step(2, '平行四辺形の面積を S として2つの三角形', calc([(r'\triangle ABG=\dfrac{1}{4}\triangle ABC=\dfrac{1}{4}\times\dfrac{1}{2}S=\dfrac{1}{8}S', 'AG は AC の ¼'),
                                                         (r'\triangle DEF=\dfrac{2}{3}\times\dfrac{1}{2}\times\dfrac{1}{2}S=\dfrac{1}{6}S', 'DE は DA の ⅔、DF は DC の ½、△DAC＝½S'),
                                                         (r'\dfrac{\frac{1}{8}S}{\frac{1}{6}S}=\dfrac{1}{8}\times6=\dfrac{3}{4}', '△ABG が △DEF の何倍か')]), fig_pg2(2), 50))
    o += blk('⑺', ('関数', 'グラフの交点から a と直線の式'), m(r'a=\dfrac{1}{3}') + '，' + m('y=x+6'),
             step(1, 'A，B の座標を a で表し、傾きの式', calc([(r'A(-3,\ 9a),\quad B(6,\ 36a)', ''), (r'\dfrac{36a-9a}{6-(-3)}=\dfrac{27a}{9}=3a', '傾き'), (r'3a=1\quad a=\dfrac{1}{3}', '傾きは 1')])),
             step(2, '直線の式', calc([(r'B(6,\ 12)', '36×⅓'), (r'12=6+b\quad b=6', ''), (r'y=x+6', '')])))
    o += blk('⑻', ('空間図形', '三角形を回転させた立体（円すいの組み合わせ）'), m(r'32\sqrt2\pi\ \text{cm}^3'),
             step(1, '長さ', calc([(r'BC=4\sqrt2', '直角二等辺'), (r'A\ \text{から}\ BC\ \text{までの距離}=2\sqrt2', '斜辺の半分'), (r'A\ \text{から}\ ℓ\ \text{までの距離}=2\sqrt2', 'BC の中点の真上')])),
             step(2, '大きい円すい − 2つの円すい', '<p>BA を延長して ℓ との交点を T とする（CT＝BC＝4√2）。△TBC を回すと大きい円すい、△TAC を回すと半径 2√2・高さ 2√2 の円すい 2つ分。</p>'
                  + calc([(r'\dfrac{1}{3}\pi(4\sqrt2)^2\times4\sqrt2=\dfrac{128\sqrt2}{3}\pi', '大きい円すい'), (r'2\times\dfrac{1}{3}\pi(2\sqrt2)^2\times2\sqrt2=\dfrac{32\sqrt2}{3}\pi', '小さい円すい2つ'),
                          (r'\dfrac{128\sqrt2-32\sqrt2}{3}\pi=32\sqrt2\pi', '')]), fig_rot(1), 46),
             kt=['BA を延長して ℓ との交点 T をとる', '△TBC の回転（大）から △TAC の回転（小2つ）をひく'])
    o += pick_b('⑽') + pick_b('⒃')
    return o


def blocks():
    return page(T, '本番 大問1 ⑴〜⑽ と同じ型', A, a_answers(), B, b_answers(), '大問1 全10問（44点）。時間のめやす 25分')
