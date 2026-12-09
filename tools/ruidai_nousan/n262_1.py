# -*- coding: utf-8 -*-
"""農三 2026 第2回 数学 大問1 の類題（本番 ⑴〜⑸：計算・式の値。解答群から選ぶ）"""
from nc import *   # noqa

U = '大問1'
T = '農三 2026 第2回 数学 類題プリント　大問1'

A = [
    ('⑴', '累乗のある乗除（符号を先に決める）',
     [(r'\(-2^2\times(-2)^3\div(-4)^2\) を計算しなさい。', 18), (r'\((-3)^2\times(-2)^3\div(-6)^2\) を計算しなさい。', 18)]),
    ('⑵', '√ の計算と乗法公式', [(r'\(\sqrt{27}-\dfrac{6}{\sqrt3}+(2-\sqrt3)^2+(\sqrt3+1)(\sqrt3-1)\) を計算しなさい。', 28),
                            (r'\(\sqrt{50}-\dfrac{4}{\sqrt2}+(\sqrt2+1)^2\) を計算しなさい。', 28)]),
    ('⑶', '累乗をふくむ単項式の乗除',
     [(r'\(\left(\dfrac{a^2b}{3}\right)^2\times\left(-\dfrac{3}{ab}\right)^2\div\left(-\dfrac{a}{2}\right)\) を計算しなさい。', 28),
      (r'\(\left(\dfrac{2x}{y}\right)^3\times\left(-\dfrac{y^2}{4}\right)^2\div\left(-\dfrac{x}{2}\right)^3\) を計算しなさい。', 28)]),
    ('⑷', '3つの分数の式の加減（通分）',
     [(r'\(\dfrac{a+b}{2}-\dfrac{a-b}{3}+\dfrac{a-2b}{6}\) を計算しなさい。', 26),
      (r'\(\dfrac{2a-b}{3}-\dfrac{a+2b}{4}-\dfrac{a-3b}{6}\) を計算しなさい。', 26)]),
    ('⑸', '(x−y)² と x＋y を使って式の値', [(r'\(x=3+\sqrt2\)，\(y=3-\sqrt2\) のとき，\(x^2-2xy+y^2\) の値を求めなさい。', 22),
                                       (r'\(x=1+\sqrt5\)，\(y=1-\sqrt5\) のとき，<br>\(x^2-2xy+y^2+3x+3y\) の値を求めなさい。', 22)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '− の数で符号を決める → 累乗 → 1本の分数')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], m('2'), calc([(r'-4\times(-8)\div16', '−2² は −4、(−2)³ は −8'), (r'=\dfrac{4\times8}{16}=2', '− が2個 → ＋')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], m('-2'), calc([(r'9\times(-8)\div36', ''), (r'=-\dfrac{9\times8}{36}=-2', '− が1個 → −')], 'sm'))))
    o.append(akh('⑵', '√ は「√○ の何こ分」にそろえる。(a+b)(a−b)＝a²−b²'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], m(r'9-3\sqrt3'), calc([(r'\sqrt{27}=3\sqrt3,\ \dfrac{6}{\sqrt3}=2\sqrt3', ''), (r'(2-\sqrt3)^2=7-4\sqrt3', ''), (r'(\sqrt3+1)(\sqrt3-1)=3-1=2', ''),
                                                              (r'3\sqrt3-2\sqrt3+7-4\sqrt3+2=9-3\sqrt3', '')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], m(r'3+5\sqrt2'), calc([(r'\sqrt{50}=5\sqrt2,\ \dfrac{4}{\sqrt2}=2\sqrt2', ''), (r'(\sqrt2+1)^2=3+2\sqrt2', ''), (r'5\sqrt2-2\sqrt2+3+2\sqrt2=3+5\sqrt2', '')], 'sm'))))
    o.append(akh('⑶', '① 符号 → ② 累乗 → ③ ÷ は逆数にして × → ④ 約分'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], m('-2a'), calc([(r'\dfrac{a^4b^2}{9}\times\dfrac{9}{a^2b^2}\times\left(-\dfrac{2}{a}\right)', ''), (r'=-\dfrac{9\times2\times a^4b^2}{9\times a^3b^2}=-2a', '− が1個')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], m('-4y'), calc([(r'\dfrac{8x^3}{y^3}\times\dfrac{y^4}{16}\times\left(-\dfrac{8}{x^3}\right)', r'\(\left(-\dfrac{x}{2}\right)^3=-\dfrac{x^3}{8}\) の逆数'), (r'=-\dfrac{8\times8\times x^3y^4}{16\times x^3y^3}=-4y', '')], 'sm'))))
    o.append(akh('⑷', '分母の最小公倍数で通分。ひく式は分子にかっこ'))
    o.append(apair(ac('⑷-1', Q['⑷-1'], m(r'\dfrac{2a+3b}{6}'), calc([(r'\dfrac{3(a+b)-2(a-b)+(a-2b)}{6}', '分母を 6 に'), (r'=\dfrac{3a+3b-2a+2b+a-2b}{6}', ''), (r'=\dfrac{2a+3b}{6}', '')], 'sm')),
                   ac('⑷-2', Q['⑷-2'], m(r'\dfrac{3a-4b}{12}'), calc([(r'\dfrac{4(2a-b)-3(a+2b)-2(a-3b)}{12}', '分母を 12 に'), (r'=\dfrac{8a-4b-3a-6b-2a+6b}{12}', ''), (r'=\dfrac{3a-4b}{12}', '')], 'sm'))))
    o.append(akh('⑸', 'x²−2xy＋y²＝(x−y)²、3x＋3y＝3(x＋y)'))
    o.append(apair(ac('⑸-1', Q['⑸-1'], m('8'), calc([(r'x-y=2\sqrt2', ''), (r'(x-y)^2=(2\sqrt2)^2=8', '')], 'sm')),
                   ac('⑸-2', Q['⑸-2'], m('26'), calc([(r'x-y=2\sqrt5,\ x+y=2', ''), (r'(x-y)^2+3(x+y)', ''), (r'=20+6=26', '')], 'sm'))))
    return o


C1 = ['-12', '3', '-3', '48', '12', '-48', '108', '-108']
C2 = [r'2\sqrt3', r'-2\sqrt3', r'6+2\sqrt3', r'6-2\sqrt3', r'8-2\sqrt3', r'8+2\sqrt3', '4', '6']
C3 = [r'\dfrac{9a}{8b}', r'-\dfrac{9a}{8b}', r'\dfrac{8a}{9b}', r'-\dfrac{8a}{9b}', r'\dfrac{9a^2}{8b}', r'-\dfrac{9a^2}{8b}', r'\dfrac{a}{8b}', r'-\dfrac{a}{8b}']
C4 = [r'\dfrac{a-16b}{12}', r'\dfrac{-a-16b}{12}', r'\dfrac{-a+16b}{12}', r'\dfrac{a+16b}{12}', r'\dfrac{-a-20b}{12}', r'\dfrac{-a-12b}{12}', r'\dfrac{-13a-16b}{12}', r'\dfrac{-a-8b}{12}']
C5 = ['4', '20', '44', r'20-8\sqrt5', r'20+8\sqrt5', '-24', '-4', '16']

B = [
    (r'\(-2^4\times(-3)^3\div(-6)^2\) を計算せよ。' + choices(C1), 16),
    (r'\(\sqrt{75}-\dfrac{9}{\sqrt3}+(2-\sqrt3)^2+(\sqrt3+2)(\sqrt3-2)\) を計算せよ。' + choices(C2), 22),
    (r'\(\left(\dfrac{a^2b}{3}\right)^3\times\left(-\dfrac{3}{ab^2}\right)^2\div\left(-\dfrac{2a}{3}\right)^3\) を計算せよ。' + choices(C3), 26),
    (r'\(\dfrac{2a-3b}{3}-\dfrac{a+2b}{4}-\dfrac{3a-b}{6}\) を計算せよ。' + choices(C4), 26),
    (r'\(x=3+\sqrt5\)，\(y=3-\sqrt5\) のとき，\(x^2-2xy+y^2-4x-4y\) の値を求めよ。' + choices(C5), 20),
]


def b_answers():
    o = []

    def blk(no, ttl, ans, *parts, kt=None):
        return bk(U, no, ttl, B[NO.index(no)][0], ans, *parts, kt=kt)
    o += blk('⑴', ('正負の数', '累乗のある乗除'), '⑤ ' + m('12'),
             step(1, '累乗を計算', calc([(r'-2^4=-16', '2⁴ に − がつく'), (r'(-3)^3=-27,\ (-6)^2=36', '')])),
             step(2, '符号を決めて1本の分数', calc([(r'(-16)\times(-27)\div36', '− が2個 → ＋'), (r'=\dfrac{16\times27}{36}=\dfrac{432}{36}=12', '')])),
             miss(['× −2⁴＝16 として −12（①）→ ○ −2⁴＝−(2×2×2×2)＝−16']))
    o += blk('⑵', ('平方根', '√ の計算と乗法公式'), '④ ' + m(r'6-2\sqrt3'),
             step(1, '1つずつ簡単に', calc([(r'\sqrt{75}=5\sqrt3', '75＝5²×3'), (r'\dfrac{9}{\sqrt3}=\dfrac{9\sqrt3}{3}=3\sqrt3', ''), (r'(2-\sqrt3)^2=4-4\sqrt3+3=7-4\sqrt3', ''), (r'(\sqrt3+2)(\sqrt3-2)=3-4=-1', '(a+b)(a−b)＝a²−b²')])),
             step(2, 'まとめる', calc([(r'5\sqrt3-3\sqrt3+7-4\sqrt3-1=6-2\sqrt3', '')])),
             miss(['× (√3＋2)(√3−2)＝＋1 → ○ 3−4＝−1']))
    o += blk('⑶', ('式の計算', '累乗をふくむ乗除'), '② ' + m(r'-\dfrac{9a}{8b}'),
             step(1, '符号を決める', r'<p>\(\left(-\dfrac{3}{ab^2}\right)^2\) は ＋、\(\left(-\dfrac{2a}{3}\right)^3\) は −。− が1個なので答えは −。</p>'),
             step(2, '累乗を計算', calc([(r'\left(\dfrac{a^2b}{3}\right)^3=\dfrac{a^6b^3}{27}', ''), (r'\left(-\dfrac{3}{ab^2}\right)^2=\dfrac{9}{a^2b^4}', ''), (r'\left(-\dfrac{2a}{3}\right)^3=-\dfrac{8a^3}{27}', '')])),
             step(3, '÷ は逆数にして × → 約分', calc([(r'-\dfrac{a^6b^3}{27}\times\dfrac{9}{a^2b^4}\times\dfrac{27}{8a^3}', ''), (r'=-\dfrac{9\times a^6b^3}{8\times a^5b^4}=-\dfrac{9a}{8b}', '27 は約分で消える')])))
    o += blk('⑷', ('式の計算', '3つの分数の加減'), '② ' + m(r'\dfrac{-a-16b}{12}'),
             step(1, '分母を 12 にそろえる', calc([(r'\dfrac{4(2a-3b)-3(a+2b)-2(3a-b)}{12}', '3・4・6 の最小公倍数は 12')])),
             step(2, 'かっこをはずしてまとめる', calc([(r'=\dfrac{8a-12b-3a-6b-6a+2b}{12}', '−2×(−b)＝＋2b'), (r'=\dfrac{-a-16b}{12}', '8−3−6＝−1、−12−6＋2＝−16')])),
             miss(['× −2(3a−b) を −6a−2b とする（⑤ になる）→ ○ −2×(−b)＝＋2b']))
    o += blk('⑸', ('式の値', '(x−y)² と x＋y'), '⑦ ' + m('-4'),
             step(1, '式の形を変える', calc([(r'x^2-2xy+y^2-4x-4y=(x-y)^2-4(x+y)', '')])),
             step(2, 'x−y と x＋y を計算して代入', calc([(r'x-y=2\sqrt5,\ x+y=6', ''), (r'(2\sqrt5)^2-4\times6=20-24=-4', '')])),
             kt=['x, y をそのまま代入すると計算が長い', 'x−y、x＋y の形にすると √ が消えてかんたん'])
    return o


def blocks():
    return page(T, '本番 大問1 ⑴〜⑸ と同じ型', A, a_answers(), B, b_answers(), '大問1 全5問。解答群から1つ選ぶ。時間のめやす 12分')
