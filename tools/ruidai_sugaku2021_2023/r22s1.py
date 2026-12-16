# -*- coding: utf-8 -*-
"""2022 学校選択 大問1 の類題（本番 ⑴〜⑽。⑷⑸⑹⑺⑽ は学力検査 ⑿〜⒃ と同じ問題なので、類題も学力検査版と同じものを使う）"""
from common import *   # noqa
from figs23 import *   # noqa
from figs23 import _plane
import r22g1 as G

U = '大問1'
T = '2022 数学（学校選択）類題プリント　大問1'
SHARE = (('⑿', '⑷'), ('⒀', '⑸'), ('⒁', '⑹'), ('⒂', '⑺'), ('⒃', '⑽'))


def gA(old, new):
    return (new,) + G.A[NO.index(old)][1:]


def fig_abcd(stage=0):
    """y＝ax²（a＝−1）、y＝b/x（b＝1）、y＝cx＋d（c＝1/2, d＝−1/2）。P(−1, −1)"""
    xr, yr, w, h = (-3.2, 3.4), (-3.4, 3.2), 260, 250
    s, P = _plane(xr, yr, w, h)
    q = [P(x / 40, -(x / 40) ** 2) for x in range(-128, 136) if -(x / 40) ** 2 >= yr[0]]
    s += pline(q, '#000', 1.8)
    for sg in (1, -1):
        q = [P(sg * x / 40, 1 / (sg * x / 40)) for x in range(12, 136)]
        s += pline(q, '#000', 1.8)
    s += line(P(-3.2, -2.1), P(3.4, 1.2), BLU if stage else '#000', 1.8)
    p = P(-1, -1)
    s += dot(p, 4) + text((p[0] - 12, p[1] + 4), 'P', 13, '#000', 'middle', 'bold')
    s += text(P(2.6, -2.5), '①', 13) + text(P(2.3, 0.75), '②', 13) + text(P(3.0, 1.45), 'ℓ', 13)
    if stage:
        s += dot(P(0, -0.5), 4, RED) + text((P(0, -0.5)[0] + 26, P(0, -0.5)[1] + 4), 'd＜0', 12, RED, 'middle', 'bold')
        s += line(P(-1, 0), p, GRN, 1.4, '4,3') + text((P(-1, 0)[0], P(-1, 0)[1] - 6), '−1', 11, GRN)
    return ns(svg(w, h, s))


A = [
    ('⑴', 'わり算は逆数をかける → 符号 → 約分', [(r'\(12x^2y\div\left(-\dfrac{3}{2}x\right)\) を計算しなさい。', 16), (r'\((-3a)^2\div\dfrac{3}{4}a\) を計算しなさい。', 16)]),
    ('⑵', '√ の整数部分・小数部分', [(r'\(\sqrt7\) の整数部分と小数部分をそれぞれ求めなさい。', 16), (r'\(\sqrt5\) の小数部分を \(b\) とするとき，\(b(b+4)\) の値を求めなさい。', 18)]),
    ('⑶', '解の公式・かたまりを X におきかえる', [(r'2次方程式 \(x^2-3x-1=0\) を解きなさい。', 18), (r'2次方程式 \((x-1)^2-4(x-1)+2=0\) を解きなさい。', 22)]),
    gA('⑿', '⑷'), gA('⒀', '⑸'), gA('⒁', '⑹'), gA('⒂', '⑺'),
    ('⑻', '速さ：歩いた時間 x，走った時間 y', [('家から1800m離れた図書館へ行くのに，はじめは毎分60mで歩き，途中から毎分100mで走ったところ，ちょうど24分で着きました。歩いた時間と走った時間をそれぞれ求めなさい。', 26),
                                       ('毎分80mの速さで4分30秒歩いたときの道のりを求めなさい。', 14)]),
    ('⑼', 'グラフの形・交点から符号と大小を決める', [(r'一次関数 \(y=ax+b\) のグラフが右下がりで，\(y\) 軸の正の部分と交わっています。\(a,\ b\) の正負を答えなさい。', 14),
                                         (r'関数 \(y=ax^2\) と \(y=\dfrac{b}{x}\) のグラフが点 (2, −2) で交わっています。\(a,\ b\) の値を求め，大小を不等号で表しなさい。', 20)]),
    gA('⒃', '⑽'),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '÷ 分数 は 逆数をかける。符号を先に決める')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], m('-8xy'), calc([(r'=12x^2y\times\left(-\dfrac{2}{3x}\right)', '逆数をかける'), (r'=-\dfrac{24x^2y}{3x}=-8xy', '')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], m('12a'), calc([(r'(-3a)^2=9a^2', '− を2回で ＋'), (r'=9a^2\times\dfrac{4}{3a}=\dfrac{36a^2}{3a}=12a', '')], 'sm'))))
    o.append(akh('⑵', 'はさむ平方数をさがす → 小数部分＝もとの数−整数部分'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], r'整数部分 2，小数部分 \(\sqrt7-2\)', calc([(r'\sqrt4<\sqrt7<\sqrt9', ''), (r'2<\sqrt7<3', '')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], '1', calc([(r'b=\sqrt5-2,\ b+4=\sqrt5+2', '2＜√5＜3'), (r'(\sqrt5-2)(\sqrt5+2)', ''), (r'=5+2\sqrt5-2\sqrt5-4=1', '4回かける')], 'sm'))))
    o.append(akh('⑶', r'\(x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}\)。かっこの中は X とおく'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], m(r'x=\dfrac{3\pm\sqrt{13}}{2}'), calc([(r'x=\dfrac{3\pm\sqrt{9+4}}{2}', 'a＝1, b＝−3, c＝−1')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], m(r'x=3\pm\sqrt2'), calc([(r'X^2-4X+2=0', 'X＝x−1'), (r'X=\dfrac{4\pm\sqrt{16-8}}{2}=\dfrac{4\pm2\sqrt2}{2}=2\pm\sqrt2', ''), (r'x=X+1=3\pm\sqrt2', '')], 'sm'))))
    ga = G.a_answers()

    def pick(no):
        i = [k for k, b in enumerate(ga) if ('%s-1' % no) in b][0]
        return ga[i - 1], ga[i]
    for old, new in SHARE[:4]:
        h_, p_ = pick(old)
        o += [h_.replace(old, new), p_.replace(old + '-', new + '-')]
    o.append(akh('⑻', '道のりの式と時間の式をつくる'))
    o.append(apair(ac('⑻-1', Q['⑻-1'], '歩いた時間 15分，走った時間 9分', calc([(r'x+y=24', '時間'), (r'60x+100y=1800', '道のり'), (r'60x+100(24-x)=1800', ''), (r'-40x=-600\quad x=15', '')], 'sm')),
                   ac('⑻-2', Q['⑻-2'], '360 m', calc([(r'4\text{分}30\text{秒}=4\dfrac{1}{2}\text{分}=\dfrac{9}{2}\text{分}', '30秒＝1/2分'), (r'80\times\dfrac{9}{2}=360', '')], 'sm'))))
    o.append(akh('⑼', 'グラフの向き → 符号。交点の座標を代入 → 大小'))
    o.append(apair(ac('⑼-1', Q['⑼-1'], 'a＜0，b＞0', '<p>右下がり → a は負。y 軸と O より上で交わる → b（切片）は正。</p>'),
                   ac('⑼-2', Q['⑼-2'], r'\(a=-\dfrac{1}{2},\ b=-4\)，\(b\lt a\)', calc([(r'-2=a\times2^2\quad a=-\dfrac{1}{2}', ''), (r'-2=\dfrac{b}{2}\quad b=-4', ''), (r'-4\lt -\dfrac{1}{2}', '')], 'sm'))))
    h_, p_ = pick('⒃')
    o += [h_.replace('⒃', '⑽'), p_.replace('⒃-', '⑽-')]
    return o


def gB(old):
    return G.B[NO.index(old)]


B = [
    (r'\(8x^2y\div\left(-\dfrac{4}{3}xy^2\right)\div(-2y)^3\) を計算しなさい。（4点）', 18),
    (r'\(\sqrt{13}\) の整数部分を \(a\)，小数部分を \(b\) とするとき，\(a^2-b^2-6b\) の値を求めなさい。（4点）', 22),
    (r'2次方程式 \(3(x-2)^2+5(x-2)+1=0\) を解きなさい。（4点）', 22),
    gB('⑿'), gB('⒀'), gB('⒁'), gB('⒂'),
    ('Aさんは，午前9時ちょうどに家を出発して2400m離れた駅に向かいました。はじめは毎分60mの速さで歩いていましたが，途中から毎分150mの速さで走ったところ，午前9時30分ちょうどに駅に着きました。このとき，Aさんが走り始めた時刻を求めなさい。（5点）', 28),
    (r'右の図において，曲線①は関数 \(y=ax^2\) のグラフで，曲線②は関数 \(y=\dfrac{b}{x}\) のグラフ，直線ℓは一次関数 \(y=cx+d\) のグラフです。曲線①，②と直線ℓが，\(x\) 座標が −1 である点 P で右の図のように交わっているとき，\(a,\ b,\ c,\ d\) の大小関係を，小さい順に不等号を使って表しなさい。（5点）', 26, fig_abcd(0), 50),
    gB('⒃'),
]


def b_answers():
    o = []

    def blk(no, ttl, ans, *parts, kt=None):
        b = B[NO.index(no)]
        return bk(U, no, ttl, b[0], ans, *parts, fig=b[2] if len(b) > 2 else '', fw=min(b[3] if len(b) > 3 else 55, 50), kt=kt)
    gb = G.b_answers()
    heads = [i for i, x in enumerate(gb) if 'class="hd"' in x]

    def shared(old, new):
        i = [k for k in heads if U + old in gb[k]][0]
        j = ([k for k in heads if k > i] + [len(gb)])[0]
        return [x.replace(U + old, U + new) for x in gb[i:j]]
    o += blk('⑴', ('式の計算', '分数の係数・累乗をふくむ乗除'), m(r'\dfrac{3x}{4y^4}'),
             step(1, '累乗を先に計算', calc([(r'(-2y)^3=(-2y)\times(-2y)\times(-2y)=-8y^3', '− が3個 → −')])),
             step(2, 'わり算をかけ算にして約分', calc([(r'=8x^2y\times\left(-\dfrac{3}{4xy^2}\right)\times\left(-\dfrac{1}{8y^3}\right)', '逆数をかける'), (r'=+\dfrac{24x^2y}{32xy^5}', '− が2個 → ＋'), (r'=\dfrac{3x}{4y^4}', '24 と 32 を 8 で約分')])),
             miss([r'× \((-2y)^3=-6y^3\) → ○ 3回かけて \(-8y^3\)', '× 符号を − にする → ○ 負の数で2回わるので ＋']))
    o += blk('⑵', ('平方根', '整数部分と小数部分'), '5',
             step(1, 'a と b', calc([(r'\sqrt9<\sqrt{13}<\sqrt{16}', ''), (r'a=3,\ b=\sqrt{13}-3', '小数部分は 3 をひいた残り')])),
             step(2, 'b² と 6b', calc([(r'b^2=(\sqrt{13}-3)(\sqrt{13}-3)=13-6\sqrt{13}+9=22-6\sqrt{13}', '4回かける'), (r'6b=6\sqrt{13}-18', '')])),
             step(3, '代入', calc([(r'9-(22-6\sqrt{13})-(6\sqrt{13}-18)', '（ ）をつけて代入'), (r'=9-22+6\sqrt{13}-6\sqrt{13}+18=5', '√13 は消える')])),
             miss([r'× \(b^2=13-9\) → ○ 4回かけると \(-6\sqrt{13}\) が出る']))
    o += blk('⑶', ('2次方程式', 'かたまりを X におきかえて解の公式'), m(r'x=\dfrac{7\pm\sqrt{13}}{6}'),
             step(1, 'x−2＝X とおいて解の公式', calc([(r'3X^2+5X+1=0', 'a＝3, b＝5, c＝1'), (r'X=\dfrac{-5\pm\sqrt{25-12}}{6}=\dfrac{-5\pm\sqrt{13}}{6}', '')])),
             step(2, 'x にもどす', calc([(r'x=\dfrac{-5\pm\sqrt{13}}{6}+\dfrac{12}{6}', '2＝12/6'), (r'=\dfrac{7\pm\sqrt{13}}{6}', '')])),
             miss(['× X の答えで終わる → ○ x＝X＋2 にもどす']))
    for old, new in SHARE[:4]:
        o += shared(old, new)
    o += blk('⑻', ('連立方程式の利用', '速さ・時間・道のり'), '午前9時23分20秒',
             step(1, '式をつくる', calc([(r'x+y=30', '歩いた x 分＋走った y 分'), (r'60x+150y=2400', '道のり')])),
             step(2, '解く', calc([(r'60x+150(30-x)=2400', 'y＝30−x を代入'), (r'-90x=-2100', ''), (r'x=\dfrac{2100}{90}=\dfrac{70}{3}=23\dfrac{1}{3}', ''), (r'\dfrac{1}{3}\text{分}=20\text{秒}', '60÷3')]) + '<p>歩いたのは 23分20秒 → 走り始めたのは <b class="r">午前9時23分20秒</b>。</p>'),
             miss(['× 23.3分を 23分30秒 にする → ○ 1/3 分＝20 秒', '× 走った時間を答える → ○ 聞かれているのは「時刻」']))
    o += blk('⑼', ('関数', 'グラフから大小を決める'), m(r'a\lt d\lt c\lt b'),
             step(1, '形から正負', table(['', 'グラフ', '符号'], [['a', '①は下に開く', '負'], ['b', '②は右上・左下', '正'], ['c', 'ℓは右上がり', '正'], ['d', 'ℓは y 軸と O より下で交わる', '負']]), fig_abcd(1), 46),
             step(2, 'P(−1, ○) を使って比べる', calc([(r'P\ \text{の}\ y=a\times(-1)^2=a', '①に代入'), (r'\dfrac{b}{-1}=a\ \to\ b=-a', '②に代入'), (r'c\times(-1)+d=a\ \to\ d=a+c', 'ℓに代入')])
                  + '<p>c＞0 なので d＝a＋c は a より大きい → <b>a＜d</b>（どちらも負）。<br>c＝d−a＝d＋b、d＜0 なので c は b より小さい → <b>c＜b</b>。</p>'),
             miss(['× 正・負だけで終わる → ○ 負どうし（a，d）、正どうし（c，b）も P の式で比べる']))
    o += shared('⒃', '⑽')
    return o


def blocks():
    return page(T, '本番 大問1 ⑴〜⑽ と同じ型（⑷〜⑺・⑽ は学力検査と共通）', A, a_answers(), B, b_answers(), '大問1 全10問。時間のめやす 20分')
