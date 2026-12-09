# -*- coding: utf-8 -*-
"""農三 2026 第1回 数学 大問1 の類題（本番 ⑴〜⑸：計算・式の値。解答群から選ぶ）"""
from nc import *   # noqa

U = '大問1'
T = '農三 2026 第1回 数学 類題プリント　大問1'

A = [
    ('⑴', '累乗のある計算（(−3)² と −3² のちがい）',
     [(r'\(6^2-3\times(-2)^2-4^2\) を計算しなさい。', 16), (r'\(-3^2+2\times(-4)^2-5^2\) を計算しなさい。', 16)]),
    ('⑵', '(a−√b)² の展開と √ の計算', [(r'\((2-\sqrt3)^2+\sqrt{27}-\dfrac{6}{\sqrt3}\) を計算しなさい。', 26),
                                    (r'\((1+\sqrt2)^2-\sqrt8+\dfrac{4}{\sqrt2}\) を計算しなさい。', 26)]),
    ('⑶', '累乗をふくむ単項式の乗除（1本の分数にする）',
     [(r'\(\dfrac{2a}{3b}\div\left(\dfrac{2}{3}ab\right)^2\times\dfrac{1}{4}a^3\) を計算しなさい。', 28),
      (r'\(\dfrac{6x^2}{5y}\div\left(\dfrac{3}{5}xy\right)^2\times\dfrac{3}{10}y^4\) を計算しなさい。', 28)]),
    ('⑷', '分数の式のひき算（かっこの中を先に）',
     [(r'\(\dfrac{2a-b}{3}-\dfrac{a-2b}{2}\) を計算しなさい。', 26),
      (r'\(\dfrac{a+3b}{4}-\left(a-\dfrac{a-b}{2}\right)\) を計算しなさい。', 30)]),
    ('⑸', '因数分解してから代入する', [(r'\(a=\dfrac{1}{6}\)，\(b=7\) のとき，\(2ab^2-8a\) の値を求めなさい。', 22),
                                (r'\(a=\dfrac{1}{12}\)，\(b=11\) のとき，\(3ab^2-3a\) の値を求めなさい。', 22)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '累乗を先に。(−2)² は ＋4、−3² は −9')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], m('8'), calc([(r'=36-3\times4-16', '累乗が先'), (r'=36-12-16', 'かけ算'), (r'=8', '')])),
                   ac('⑴-2', Q['⑴-2'], m('-2'), calc([(r'=-9+2\times16-25', '−3² は 3² に − がつく'), (r'=-9+32-25=-2', '')]))))
    o.append(akh('⑵', '(a−b)²＝a²−2ab＋b²、√ を簡単に、分母を有理化'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], m(r'7-3\sqrt3'), calc([(r'(2-\sqrt3)^2=4-4\sqrt3+3=7-4\sqrt3', ''), (r'\sqrt{27}=3\sqrt3', '27＝3²×3'),
                                                              (r'\dfrac{6}{\sqrt3}=\dfrac{6\sqrt3}{3}=2\sqrt3', '分母・分子に √3'), (r'7-4\sqrt3+3\sqrt3-2\sqrt3=7-3\sqrt3', '')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], m(r'3+2\sqrt2'), calc([(r'(1+\sqrt2)^2=1+2\sqrt2+2=3+2\sqrt2', ''), (r'\sqrt8=2\sqrt2', ''),
                                                              (r'\dfrac{4}{\sqrt2}=\dfrac{4\sqrt2}{2}=2\sqrt2', ''), (r'3+2\sqrt2-2\sqrt2+2\sqrt2=3+2\sqrt2', '')], 'sm'))))
    o.append(akh('⑶', '① 累乗を計算 → ② ÷ はひっくり返して × → ③ 1本の分数にして約分'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], m(r'\dfrac{3a^2}{8b^3}'), calc([(r'\left(\dfrac{2}{3}ab\right)^2=\dfrac{4a^2b^2}{9}', ''),
                                                                         (r'\dfrac{2a}{3b}\times\dfrac{9}{4a^2b^2}\times\dfrac{a^3}{4}', 'わる数は逆数にしてかける'),
                                                                         (r'=\dfrac{2\times9\times a^4}{3\times4\times4\times a^2b^3}=\dfrac{18a^4}{48a^2b^3}', ''), (r'=\dfrac{3a^2}{8b^3}', '18 と 48 は 6 で約分')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], m('y'), calc([(r'\left(\dfrac{3}{5}xy\right)^2=\dfrac{9x^2y^2}{25}', ''),
                                                      (r'\dfrac{6x^2}{5y}\times\dfrac{25}{9x^2y^2}\times\dfrac{3y^4}{10}', ''),
                                                      (r'=\dfrac{6\times25\times3\times x^2y^4}{5\times9\times10\times x^2y^3}=\dfrac{450x^2y^4}{450x^2y^3}', ''), (r'=y', '')], 'sm'))))
    o.append(akh('⑷', '通分して1本の分数に。ひく式の分子はかっこをつける'))
    o.append(apair(ac('⑷-1', Q['⑷-1'], m(r'\dfrac{a+4b}{6}'), calc([(r'=\dfrac{2(2a-b)-3(a-2b)}{6}', '分母を 6 にそろえる'), (r'=\dfrac{4a-2b-3a+6b}{6}', '−3 を両方にかける'), (r'=\dfrac{a+4b}{6}', '')], 'sm')),
                   ac('⑷-2', Q['⑷-2'], m(r'\dfrac{-a+b}{4}'), calc([(r'a-\dfrac{a-b}{2}=\dfrac{2a-(a-b)}{2}=\dfrac{a+b}{2}', 'かっこの中を先に'),
                                                                      (r'\dfrac{a+3b}{4}-\dfrac{2(a+b)}{4}', '分母を 4 に'), (r'=\dfrac{a+3b-2a-2b}{4}=\dfrac{-a+b}{4}', '')], 'sm'))))
    o.append(akh('⑸', '共通因数でくくる → 2乗の差 → 代入'))
    o.append(apair(ac('⑸-1', Q['⑸-1'], m('15'), calc([(r'2ab^2-8a=2a(b^2-4)', '2a でくくる'), (r'=2a(b+2)(b-2)', ''), (r'=2\times\dfrac{1}{6}\times9\times5', 'b＝7 を代入'), (r'=\dfrac{90}{6}=15', '')], 'sm')),
                   ac('⑸-2', Q['⑸-2'], m('30'), calc([(r'3ab^2-3a=3a(b+1)(b-1)', ''), (r'=3\times\dfrac{1}{12}\times12\times10', ''), (r'=30', '')], 'sm'))))
    return o


C1 = ['-8', '4', '12', '20', '28', '52', '62', '112']
C2 = [r'11+\sqrt2', r'11+3\sqrt2', r'11+5\sqrt2', r'11+7\sqrt2', r'11-\sqrt2', r'11-3\sqrt2', r'11-5\sqrt2', r'11-7\sqrt2']
C3 = [r'\dfrac{5}{3}y', r'\dfrac{5}{3x^4y^3}', r'\dfrac{5}{3}x^5y', r'\dfrac{5x^2}{3y^3}', r'\dfrac{27}{20}y', r'\dfrac{27}{20x^4y^3}', r'\dfrac{27}{20}x^5y^3', r'\dfrac{27x^2}{20y^3}']
C4 = [r'\dfrac{5a-15b}{6}', r'\dfrac{5a+15b}{6}', r'\dfrac{5a-3b}{6}', r'\dfrac{a-3b}{6}', r'\dfrac{5a-b}{6}', r'\dfrac{a+3b}{6}', r'\dfrac{5a-9b}{6}', r'\dfrac{5a+3b}{6}']
C5 = ['4', '16', '32', '64', '128', '8', '36', '288']

B = [
    (r'\(9^2-5\times(-2)^2-7^2\) を計算せよ。' + choices(C1), 16),
    (r'\((3-\sqrt2)^2+\sqrt{50}-\dfrac{8}{\sqrt2}\) を計算せよ。' + choices(C2), 22),
    (r'\(\dfrac{9x}{10y}\div\left(\dfrac{3}{5}xy\right)^2\times\dfrac{2}{3}x^3\) を計算せよ。' + choices(C3), 26),
    (r'\(\dfrac{5a-3b}{2}-\left(2a-\dfrac{a-3b}{3}\right)\) を計算せよ。' + choices(C4), 26),
    (r'\(a=\dfrac{1}{8}\)，\(b=12\) のとき，\(2ab^2-32a\) の値を求めよ。' + choices(C5), 20),
]


def b_answers():
    o = []

    def blk(no, ttl, ans, *parts, kt=None):
        b = B[NO.index(no)]
        return bk(U, no, ttl, b[0], ans, *parts, kt=kt)
    o += blk('⑴', ('正負の数', '累乗のある計算'), '③ ' + m('12'),
             step(1, '累乗 → かけ算 → たし算・ひき算の順', calc([(r'9^2=81,\ (-2)^2=4,\ 7^2=49', '(−2)² は − が2個で ＋'), (r'81-5\times4-49', ''), (r'=81-20-49=12', '')])),
             miss(['× (−2)²＝−4 として 81＋20−49＝52（⑥）→ ○ (−2)²＝(−2)×(−2)＝＋4']))
    o += blk('⑵', ('平方根', '展開・√ の簡単化・有理化'), '⑦ ' + m(r'11-5\sqrt2'),
             step(1, '(3−√2)² を展開', calc([(r'3^2-2\times3\times\sqrt2+(\sqrt2)^2', '(a−b)²＝a²−2ab＋b²'), (r'=9-6\sqrt2+2=11-6\sqrt2', '')])),
             step(2, r'\(\sqrt{50}\) と \(\dfrac{8}{\sqrt2}\) を \(\sqrt2\) の何こ分にする', calc([(r'\sqrt{50}=\sqrt{5^2\times2}=5\sqrt2', ''), (r'\dfrac{8}{\sqrt2}=\dfrac{8\sqrt2}{2}=4\sqrt2', '分母・分子に √2')])),
             step(3, 'まとめる', calc([(r'11-6\sqrt2+5\sqrt2-4\sqrt2=11-5\sqrt2', '−6＋5−4＝−5')])))
    o += blk('⑶', ('式の計算', '累乗をふくむ乗除'), '④ ' + m(r'\dfrac{5x^2}{3y^3}'),
             step(1, 'かっこの2乗を先に', calc([(r'\left(\dfrac{3}{5}xy\right)^2=\dfrac{9x^2y^2}{25}', '係数も文字も2乗')])),
             step(2, '÷ は逆数にして × → 1本の分数', calc([(r'\dfrac{9x}{10y}\times\dfrac{25}{9x^2y^2}\times\dfrac{2x^3}{3}', ''),
                                                      (r'=\dfrac{9\times25\times2\times x^4}{10\times9\times3\times x^2y^3}=\dfrac{450x^4}{270x^2y^3}', '分子の x は 1＋3＝4 こ'), (r'=\dfrac{5x^2}{3y^3}', '450 と 270 は 90 で約分')])),
             miss([r'× \(\left(\dfrac{3}{5}xy\right)^2\) の 2乗を忘れて計算 → ○ 係数・x・y すべて2乗する']))
    o += blk('⑷', ('式の計算', '分数の式のひき算'), '① ' + m(r'\dfrac{5a-15b}{6}'),
             step(1, 'かっこの中を1本の分数に', calc([(r'2a-\dfrac{a-3b}{3}=\dfrac{6a-(a-3b)}{3}=\dfrac{5a+3b}{3}', '−(−3b)＝＋3b')])),
             step(2, '分母を 6 にそろえてひく', calc([(r'\dfrac{3(5a-3b)-2(5a+3b)}{6}', ''), (r'=\dfrac{15a-9b-10a-6b}{6}', '−2 を両方にかける'), (r'=\dfrac{5a-15b}{6}', '')])),
             miss(['× −2(5a＋3b) を −10a＋6b とする（③ になる）→ ○ −2×(＋3b)＝−6b']))
    o += blk('⑸', ('式の値', '因数分解してから代入'), '③ ' + m('32'),
             step(1, '2a でくくって、2乗の差', calc([(r'2ab^2-32a=2a(b^2-16)', ''), (r'=2a(b+4)(b-4)', 'b²−4²')])),
             step(2, '代入', calc([(r'2\times\dfrac{1}{8}\times16\times8', 'b＋4＝16、b−4＝8'), (r'=\dfrac{256}{8}=32', '')])),
             kt=[r'そのまま代入すると \(2\times\dfrac{1}{8}\times144-32\times\dfrac{1}{8}\) のように計算が大きくなる', 'くくってから代入すると、かんたんな数のかけ算になる'])
    return o


def blocks():
    return page(T, '本番 大問1 ⑴〜⑸ と同じ型', A, a_answers(), B, b_answers(), '大問1 全5問。解答群から1つ選ぶ。時間のめやす 12分')
