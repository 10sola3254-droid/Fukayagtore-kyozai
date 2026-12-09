# -*- coding: utf-8 -*-
"""農三 2025 第2回 数学 大問1 の類題（本番 ⑴〜⑸：計算・連立方程式。解答群から選ぶ）"""
from nc import *   # noqa

U = '大問1'
T = '農三 2025 第2回 数学 類題プリント　大問1'

A = [
    ('⑴', '累乗のある計算（2乗・3乗を先に）',
     [(r'\(5^2-3^2+6\times(-2)^2\) を計算しなさい。', 14), (r'\(7^2-2^3-3\times(-3)^2\) を計算しなさい。', 14)]),
    ('⑵', '√ の乗法公式（かっこの前の − に注意）',
     [(r'\((\sqrt5+\sqrt2)^2-(\sqrt5-\sqrt2)(\sqrt5+\sqrt2)\) を計算しなさい。', 18), (r'\((\sqrt2+1)^2-(\sqrt2-3)(\sqrt2+1)\) を計算しなさい。', 18)]),
    ('⑶', '累乗をふくむ単項式の乗除（分数の累乗）',
     [(r'\((2xy)^3\div\left(\dfrac{4x^2y}{3}\right)^2\times\left(\dfrac{x}{y}\right)^2\) を計算しなさい。', 20),
      (r'\((ab^2)^2\div\left(\dfrac{3a}{b}\right)^3\times\left(\dfrac{3}{b}\right)^4\) を計算しなさい。', 20)]),
    ('⑷', '分数の式と整式の加減（整式も通分）',
     [(r'\(\dfrac{3a-2b}{2}-\dfrac{a+b}{3}+b\) を計算しなさい。', 18), (r'\(\dfrac{2a+b}{3}-\dfrac{a-3b}{4}-2b\) を計算しなさい。', 18)]),
    ('⑸', 'かっこ・小数のある連立方程式（整理してから加減法）',
     [(r'連立方程式 \(\begin{cases}2(x+1)=3(y-1)\\0.3x+0.2y=1.2\end{cases}\) を解きなさい。', 24),
      (r'連立方程式 \(\begin{cases}x-0.5y=2\\2(x+y)=x-1\end{cases}\) を解きなさい。', 24)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '累乗 → かけ算 → たし算・ひき算。(−2)²＝4（− が2個で＋）')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], m('40'), calc([(r'25-9+6\times4', ''), (r'=16+24=40', '')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], m('14'), calc([(r'49-8-3\times9', '2³＝8、(−3)²＝9'), (r'=41-27=14', '')], 'sm'))))
    o.append(akh('⑵', '(a＋b)²＝a²＋2ab＋b²、(a−b)(a＋b)＝a²−b²。ひく式はかっこごと'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], m(r'4+2\sqrt{10}'), calc([(r'(\sqrt5+\sqrt2)^2=7+2\sqrt{10}', ''), (r'(\sqrt5-\sqrt2)(\sqrt5+\sqrt2)=5-2=3', ''), (r'7+2\sqrt{10}-3=4+2\sqrt{10}', '')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], m(r'4+4\sqrt2'), calc([(r'(\sqrt2+1)^2=3+2\sqrt2', ''), (r'(\sqrt2-3)(\sqrt2+1)', ''), (r'=2+\sqrt2-3\sqrt2-3=-1-2\sqrt2', ''), (r'3+2\sqrt2-(-1-2\sqrt2)=4+4\sqrt2', '')], 'sm'))))
    o.append(akh('⑶', '累乗を先に → ÷ は逆数にして × → 1本の分数で約分'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], m(r'\dfrac{9x}{2y}'), calc([(r'8x^3y^3\times\dfrac{9}{16x^4y^2}\times\dfrac{x^2}{y^2}', ''), (r'=\dfrac{72x^5y^3}{16x^4y^4}=\dfrac{9x}{2y}', '')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], m(r'\dfrac{3b^3}{a}'), calc([(r'a^2b^4\times\dfrac{b^3}{27a^3}\times\dfrac{81}{b^4}', ''), (r'=\dfrac{81a^2b^7}{27a^3b^4}=\dfrac{3b^3}{a}', '')], 'sm'))))
    o.append(akh('⑷', '分母の最小公倍数で通分。整式 b も 6b／6 のように分数にする'))
    o.append(apair(ac('⑷-1', Q['⑷-1'], m(r'\dfrac{7a-2b}{6}'), calc([(r'\dfrac{3(3a-2b)-2(a+b)+6b}{6}', ''), (r'=\dfrac{9a-6b-2a-2b+6b}{6}', ''), (r'=\dfrac{7a-2b}{6}', '')], 'sm')),
                   ac('⑷-2', Q['⑷-2'], m(r'\dfrac{5a-11b}{12}'), calc([(r'\dfrac{4(2a+b)-3(a-3b)-24b}{12}', ''), (r'=\dfrac{8a+4b-3a+9b-24b}{12}', ''), (r'=\dfrac{5a-11b}{12}', '')], 'sm'))))
    o.append(akh('⑸', 'かっこをはずして移項、小数は10倍して整数に → 加減法'))
    o.append(apair(ac('⑸-1', Q['⑸-1'], m(r'x=2,\ y=3'), calc([(r'2x-3y=-5', '上の式を整理'), (r'3x+2y=12', '下を10倍'), (r'13x=26\quad x=2', '上×2＋下×3'), (r'y=3', '')], 'sm')),
                   ac('⑸-2', Q['⑸-2'], m(r'x=\dfrac{7}{5},\ y=-\dfrac{6}{5}'), calc([(r'2x-y=4', '上を2倍'), (r'x+2y=-1', '下を整理'), (r'5x=7\quad x=\dfrac{7}{5}', '上×2＋下'), (r'y=2\times\dfrac{7}{5}-4=-\dfrac{6}{5}', '')], 'sm'))))
    return o


C1 = ['-24', '24', '48', '56', '72', '96', '120', '-72']
C2 = [r'7+\sqrt{15}', r'9+\sqrt{15}', r'7+3\sqrt{15}', r'9+3\sqrt{15}', r'-1+\sqrt{15}', r'9-3\sqrt{15}', r'8+2\sqrt{15}', r'7-\sqrt{15}']
C3 = [r'\dfrac{8b^5y}{3a^3}', r'\dfrac{8b^4y}{3a^4}', r'\dfrac{8b^5y}{3a^4}', r'\dfrac{8b^5}{3a^4y}', r'\dfrac{2b^5y}{3a^4}', r'\dfrac{8by}{3a^4}', r'\dfrac{8b^5y}{9a^4}', r'\dfrac{3b^5y}{8a^4}']
C4 = [r'\dfrac{11a-17b}{12}', r'\dfrac{11a+7b}{12}', r'\dfrac{11a-b}{12}', r'\dfrac{11a+23b}{12}', r'\dfrac{19a+7b}{12}', r'\dfrac{11a-7b}{12}', r'\dfrac{11a+7b}{6}', r'\dfrac{3a+7b}{12}']
C5 = [r'x=-1,\ y=1', r'x=2,\ y=-3', r'x=\dfrac{1}{2},\ y=0', r'x=4,\ y=1', r'x=1,\ y=1', r'x=1,\ y=-1', r'x=-2,\ y=-3', r'x=\dfrac{1}{4},\ y=\dfrac{1}{2}']

B = [
    (r'\(7^2-5^2+3\times(-4)^2\) を計算せよ。' + choices(C1), 12),
    (r'\((\sqrt5+\sqrt3)^2-(\sqrt5-2\sqrt3)(\sqrt5+\sqrt3)\) を計算せよ。' + choices(C2), 18),
    (r'\((3ay)^3\div\left(\dfrac{9a^2y}{b}\right)^2\times\left(\dfrac{2b}{a}\right)^3\) を計算せよ。' + choices(C3), 20),
    (r'\(\dfrac{5a-3b}{4}-\dfrac{a+2b}{3}+2b\) を計算せよ。' + choices(C4), 20),
    (r'連立方程式 \(\begin{cases}2(x-1)=3(y+1)\\x+0.5y=0.5\end{cases}\) を解け。' + choices(C5), 20),
]


def b_answers():
    o = []

    def blk(no, ttl, ans, *parts, kt=None):
        return bk(U, no, ttl, B[NO.index(no)][0], ans, *parts, kt=kt)
    o += blk('⑴', ('正負の数', '累乗のある計算'), '⑤ ' + m('72'),
             step(1, '累乗を先に', calc([(r'7^2=49,\ 5^2=25', ''), (r'(-4)^2=16', '− が2個 → ＋')])),
             step(2, 'かけ算 → たし算・ひき算', calc([(r'49-25+3\times16', ''), (r'=24+48=72', '')])),
             miss(['× (−4)²＝−16 として 24−48＝−24（①）→ ○ かっこごと2乗するので ＋16']))
    o += blk('⑵', ('平方根', '乗法公式'), '④ ' + m(r'9+3\sqrt{15}'),
             step(1, '前のかたまり', calc([(r'(\sqrt5+\sqrt3)^2=5+2\sqrt{15}+3=8+2\sqrt{15}', '')])),
             step(2, '後ろのかたまり（分配法則）', calc([(r'(\sqrt5-2\sqrt3)(\sqrt5+\sqrt3)', ''), (r'=5+\sqrt{15}-2\sqrt{15}-6=-1-\sqrt{15}', '2√3×√3＝6')])),
             step(3, 'かっこごとひく', calc([(r'8+2\sqrt{15}-(-1-\sqrt{15})', ''), (r'=8+2\sqrt{15}+1+\sqrt{15}=9+3\sqrt{15}', '− をくばると符号が逆')])),
             miss(['× かっこをつけずにひいて 7＋√15（①）→ ○ ひく式はかっこごと']))
    o += blk('⑶', ('式の計算', '累乗をふくむ乗除'), '③ ' + m(r'\dfrac{8b^5y}{3a^4}'),
             step(1, '累乗を計算', calc([(r'(3ay)^3=27a^3y^3', ''), (r'\left(\dfrac{9a^2y}{b}\right)^2=\dfrac{81a^4y^2}{b^2}', ''), (r'\left(\dfrac{2b}{a}\right)^3=\dfrac{8b^3}{a^3}', '')])),
             step(2, '逆数にして1本の分数', calc([(r'27a^3y^3\times\dfrac{b^2}{81a^4y^2}\times\dfrac{8b^3}{a^3}', '÷ → 逆数'), (r'=\dfrac{216a^3b^5y^3}{81a^7y^2}', ''), (r'=\dfrac{8b^5y}{3a^4}', '216 と 81 を 27 で約分')])),
             miss(['× 分数の2乗で分母の b を2乗し忘れる → ○ 分子も分母も2乗']))
    o += blk('⑷', ('式の計算', '分数の式と整式'), '② ' + m(r'\dfrac{11a+7b}{12}'),
             step(1, '分母を 12 にそろえる', calc([(r'\dfrac{3(5a-3b)-4(a+2b)+24b}{12}', '2b＝24b／12')])),
             step(2, 'かっこをはずしてまとめる', calc([(r'=\dfrac{15a-9b-4a-8b+24b}{12}', ''), (r'=\dfrac{11a+7b}{12}', '')])),
             miss(['× −4(a＋2b) を −4a＋8b とする（④）→ ○ −4 を両方にかけて −4a−8b']))
    o += blk('⑸', ('連立方程式', 'かっこ・小数をふくむ'), '⑥ ' + m(r'x=1,\ y=-1'),
             step(1, '2つの式を整理', calc([(r'2x-2=3y+3\quad\to\quad2x-3y=5', '上'), (r'2x+y=1', '下を2倍')])),
             step(2, '加減法', calc([(r'-4y=4\quad y=-1', '上 − 下'), (r'2x-1=1\quad x=1', 'y を下に代入')]) + '<p>確かめ：2×(1−1)＝0、3×(−1＋1)＝0 ✓</p>'))
    return o


def blocks():
    return page(T, '本番 大問1 ⑴〜⑸ と同じ型', A, a_answers(), B, b_answers(), '大問1 全5問。解答群から1つ選ぶ。時間のめやす 12分')
