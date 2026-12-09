# -*- coding: utf-8 -*-
"""農三 2025 第1回 数学 大問1 の類題（本番 ⑴〜⑸：計算・2次方程式。解答群から選ぶ）"""
from nc import *   # noqa

U = '大問1'
T = '農三 2025 第1回 数学 類題プリント　大問1'

A = [
    ('⑴', '累乗のある計算（−3² と (−3)²）',
     [(r'\((-3)^2\times(-2)-4\times(-2^2)\) を計算しなさい。', 16), (r'\((-2)^3\times3-5\times(-3^2)\) を計算しなさい。', 16)]),
    ('⑵', '乗法公式と √ の計算', [(r'\((3-\sqrt2)^2+(1+\sqrt2)(2-\sqrt2)\) を計算しなさい。', 24), (r'\((1+\sqrt5)^2+(2-\sqrt5)(1+\sqrt5)\) を計算しなさい。', 24)]),
    ('⑶', '累乗をふくむ単項式の乗除',
     [(r'\(\dfrac{2x}{3y}\div\left(-\dfrac{xy}{3}\right)^2\times\dfrac{y^3}{4}\) を計算しなさい。', 26),
      (r'\(\dfrac{5a}{2b}\div\left(-\dfrac{ab}{2}\right)^3\times\dfrac{a^2b^2}{10}\) を計算しなさい。', 26)]),
    ('⑷', '3つの分数の式の加減', [(r'\(\dfrac{x+y}{2}-\dfrac{2x-y}{3}+\dfrac{x-3y}{4}\) を計算しなさい。', 26),
                              (r'\(\dfrac{2x-y}{4}-\dfrac{x+3y}{6}+\dfrac{x-y}{3}\) を計算しなさい。', 26)]),
    ('⑸', '2次方程式（展開して ax²＋bx＋c＝0 に整理）',
     [(r'2次方程式 \(2(x^2-5)=(x-1)(x+3)\) を解きなさい。', 26), (r'2次方程式 \((x+2)(x-2)=3(x-2)\) を解きなさい。', 26)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '(−3)²＝9、−3²＝−9。累乗 → かけ算 → たし算・ひき算')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], m('-2'), calc([(r'9\times(-2)-4\times(-4)', '−2²＝−4'), (r'=-18+16=-2', '')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], m('21'), calc([(r'(-8)\times3-5\times(-9)', '−3²＝−9'), (r'=-24+45=21', '')], 'sm'))))
    o.append(akh('⑵', '(a−b)²＝a²−2ab＋b²、かっこどうしは分配法則'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], m(r'11-5\sqrt2'), calc([(r'(3-\sqrt2)^2=9-6\sqrt2+2=11-6\sqrt2', ''), (r'(1+\sqrt2)(2-\sqrt2)', ''), (r'=2-\sqrt2+2\sqrt2-2=\sqrt2', ''), (r'11-6\sqrt2+\sqrt2=11-5\sqrt2', '')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], m(r'3+3\sqrt5'), calc([(r'(1+\sqrt5)^2=6+2\sqrt5', ''), (r'(2-\sqrt5)(1+\sqrt5)', ''), (r'=2+2\sqrt5-\sqrt5-5=-3+\sqrt5', ''), (r'6+2\sqrt5-3+\sqrt5=3+3\sqrt5', '')], 'sm'))))
    o.append(akh('⑶', '符号 → 累乗 → ÷ は逆数にして × → 約分'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], m(r'\dfrac{3}{2x}'), calc([(r'\dfrac{2x}{3y}\times\dfrac{9}{x^2y^2}\times\dfrac{y^3}{4}', '2乗なので ＋'), (r'=\dfrac{18xy^3}{12x^2y^3}=\dfrac{3}{2x}', '')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], m(r'-\dfrac{2}{b^2}'), calc([(r'\left(-\dfrac{ab}{2}\right)^3=-\dfrac{a^3b^3}{8}', '3乗なので −'), (r'\dfrac{5a}{2b}\times\left(-\dfrac{8}{a^3b^3}\right)\times\dfrac{a^2b^2}{10}', ''), (r'=-\dfrac{40a^3b^2}{20a^3b^4}=-\dfrac{2}{b^2}', '')], 'sm'))))
    o.append(akh('⑷', '分母の最小公倍数で通分。ひく式は分子にかっこ'))
    o.append(apair(ac('⑷-1', Q['⑷-1'], m(r'\dfrac{x+y}{12}'), calc([(r'\dfrac{6(x+y)-4(2x-y)+3(x-3y)}{12}', ''), (r'=\dfrac{6x+6y-8x+4y+3x-9y}{12}', ''), (r'=\dfrac{x+y}{12}', '')], 'sm')),
                   ac('⑷-2', Q['⑷-2'], m(r'\dfrac{8x-13y}{12}'), calc([(r'\dfrac{3(2x-y)-2(x+3y)+4(x-y)}{12}', ''), (r'=\dfrac{6x-3y-2x-6y+4x-4y}{12}', ''), (r'=\dfrac{8x-13y}{12}', '')], 'sm'))))
    o.append(akh('⑸', '展開 → 右辺を左へ移項 → 因数分解か解の公式'))
    o.append(apair(ac('⑸-1', Q['⑸-1'], m(r'x=1\pm2\sqrt2'), calc([(r'2x^2-10=x^2+2x-3', ''), (r'x^2-2x-7=0', ''), (r'x=\dfrac{2\pm\sqrt{4+28}}{2}=\dfrac{2\pm4\sqrt2}{2}', '解の公式'), (r'=1\pm2\sqrt2', '')], 'sm')),
                   ac('⑸-2', Q['⑸-2'], m(r'x=1,\ 2'), calc([(r'x^2-4=3x-6', ''), (r'x^2-3x+2=0', ''), (r'(x-1)(x-2)=0', '')], 'sm'))))
    return o


C1 = ['4', '-68', '68', '-40', '40', '-4', '-20', '20']
C2 = [r'17+4\sqrt2', r'17+8\sqrt2', r'11-4\sqrt2', r'11+4\sqrt2', r'17-4\sqrt2', r'17-8\sqrt2', r'13-4\sqrt2', r'13+4\sqrt2']
C3 = [r'\dfrac{18}{xy^2}', r'-\dfrac{18}{xy^2}', r'\dfrac{18}{y^2}', r'-\dfrac{18}{y^2}', r'\dfrac{2}{xy^2}', r'-\dfrac{2}{xy^2}', r'\dfrac{2x^5y^5}{81}', r'-\dfrac{2x^5y^5}{81}']
C4 = ['7x-15y', '7x+15y', '-7x+15y', r'\dfrac{7x-15y}{6}', r'\dfrac{7x+15y}{6}', r'\dfrac{7x+15y}{12}', r'\dfrac{7x-15y}{12}', r'-\dfrac{7x+15y}{12}']
C5 = [r'x=1,\ 3', r'x=-1,\ 3', r'x=-3,\ 1', r'x=-3,\ -1', r'x=1\pm\sqrt7', r'x=-1\pm\sqrt7', r'x=2\pm\sqrt7', r'x=-2\pm\sqrt7']

B = [
    (r'\((-3)^2\times(-4)-2\times(-4^2)\) を計算せよ。' + choices(C1), 16),
    (r'\((3-\sqrt2)^2+(2+\sqrt2)(4-\sqrt2)\) を計算せよ。' + choices(C2), 22),
    (r'\(\dfrac{4y}{3x}\div\left(-\dfrac{xy}{3}\right)^3\times\dfrac{x^3}{2}\) を計算せよ。' + choices(C3), 26),
    (r'\(\dfrac{3x+y}{4}-\dfrac{x+2y}{3}+\dfrac{x-5y}{6}\) を計算せよ。' + choices(C4), 26),
    (r'2次方程式 \(2(x^2-9)=(x-3)(x+5)\) を解け。' + choices(C5), 22),
]


def b_answers():
    o = []

    def blk(no, ttl, ans, *parts, kt=None):
        return bk(U, no, ttl, B[NO.index(no)][0], ans, *parts, kt=kt)
    o += blk('⑴', ('正負の数', '累乗のある計算'), '⑥ ' + m('-4'),
             step(1, '累乗を先に', calc([(r'(-3)^2=9', '− が2個 → ＋'), (r'-4^2=-16', '4² に − がつく')])),
             step(2, 'かけ算 → ひき算', calc([(r'9\times(-4)-2\times(-16)', ''), (r'=-36+32=-4', '')])),
             miss(['× −4²＝16 として −36−32＝−68（②）→ ○ −4²＝−(4×4)＝−16']))
    o += blk('⑵', ('平方根', '乗法公式と分配法則'), '⑤ ' + m(r'17-4\sqrt2'),
             step(1, '1つずつ展開', calc([(r'(3-\sqrt2)^2=9-6\sqrt2+2=11-6\sqrt2', ''), (r'(2+\sqrt2)(4-\sqrt2)=8-2\sqrt2+4\sqrt2-2=6+2\sqrt2', '√2×√2＝2')])),
             step(2, 'まとめる', calc([(r'11-6\sqrt2+6+2\sqrt2=17-4\sqrt2', '')])))
    o += blk('⑶', ('式の計算', '累乗をふくむ乗除'), '② ' + m(r'-\dfrac{18}{xy^2}'),
             step(1, '符号と累乗', calc([(r'\left(-\dfrac{xy}{3}\right)^3=-\dfrac{x^3y^3}{27}', '3乗 → −')])),
             step(2, '逆数にして1本の分数', calc([(r'\dfrac{4y}{3x}\times\left(-\dfrac{27}{x^3y^3}\right)\times\dfrac{x^3}{2}', ''), (r'=-\dfrac{4\times27\times x^3y}{3\times2\times x^4y^3}=-\dfrac{108x^3y}{6x^4y^3}', ''), (r'=-\dfrac{18}{xy^2}', '')])),
             miss(['× 3乗の − を落とす（①）→ ○ 負の数の3乗は負']))
    o += blk('⑷', ('式の計算', '3つの分数の加減'), '⑦ ' + m(r'\dfrac{7x-15y}{12}'),
             step(1, '分母を 12 にそろえる', calc([(r'\dfrac{3(3x+y)-4(x+2y)+2(x-5y)}{12}', '4・3・6 の最小公倍数 12')])),
             step(2, 'まとめる', calc([(r'=\dfrac{9x+3y-4x-8y+2x-10y}{12}=\dfrac{7x-15y}{12}', '')])),
             miss(['× 分母をはらって 7x−15y（①）→ ○ 方程式ではないので分母は残す']))
    o += blk('⑸', ('2次方程式', '展開して整理'), '② ' + m(r'x=-1,\ 3'),
             step(1, '展開して移項', calc([(r'2x^2-18=x^2+2x-15', ''), (r'x^2-2x-3=0', '右辺を左へ')])),
             step(2, '因数分解', calc([(r'(x-3)(x+1)=0', 'かけて −3、たして −2'), (r'x=3,\ -1', '')])))
    return o


def blocks():
    return page(T, '本番 大問1 ⑴〜⑸ と同じ型', A, a_answers(), B, b_answers(), '大問1 全5問。解答群から1つ選ぶ。時間のめやす 12分')
