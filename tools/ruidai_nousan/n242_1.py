# -*- coding: utf-8 -*-
"""農三 2024 第2回 数学 大問1 の類題（本番 ⑴〜⑸：計算・式の値。解答群から選ぶ）"""
from nc import *   # noqa

U = '大問1'
T = '農三 2024 第2回 数学 類題プリント　大問1'

A = [
    ('⑴', '累乗のある計算（(−2)² と −3² のちがい）',
     [(r'\((-2)^2\times(-3)-4\times(-3^2)\) を計算しなさい。', 10), (r'\((-1)^3\times(-5)+2\times(-2^3)\) を計算しなさい。', 10)]),
    ('⑵', '累乗をふくむ単項式の乗除',
     [(r'\((2ab^2)^2\div\left(\dfrac{1}{2}ab\right)^3\times\dfrac{1}{8}a^2\) を計算しなさい。', 16),
      (r'\((-x^2y)^3\div\left(\dfrac{1}{3}xy^2\right)^2\times\dfrac{y}{9x^2}\) を計算しなさい。', 16)]),
    ('⑶', '分母の有理化をしてから √ をまとめる',
     [(r'\(\dfrac{4}{\sqrt2}+\sqrt{18}-\dfrac{\sqrt6}{\sqrt3}\) を計算しなさい。', 16), (r'\(\dfrac{5\sqrt2}{\sqrt3}+\dfrac{2}{\sqrt6}-\dfrac{\sqrt3}{3\sqrt2}\) を計算しなさい。', 16)]),
    ('⑷', '式の値（展開・整理してから代入）',
     [(r'\(a=2\)，\(b=-\dfrac{1}{2}\) のとき，\(3b(b-2a)+(a+2b)^2\) の値を求めなさい。', 22),
      (r'\(a=\dfrac{1}{3}\)，\(b=-3\) のとき，\(2a(a+b)-(a+b)^2\) の値を求めなさい。', 22)]),
    ('⑸', 'かっこの前に分数がある式の計算',
     [(r'\(\dfrac{x+y}{2}-\dfrac{1}{3}\left(\dfrac{x-y}{4}+1\right)\) を計算しなさい。', 18),
      (r'\(\dfrac{2x-y+1}{3}-\dfrac{1}{2}\left(\dfrac{x+1}{3}-y\right)\) を計算しなさい。', 18)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '(−2)²＝4、−3²＝−9、(−1)³＝−1、−2³＝−8')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], m('24'), calc([(r'4\times(-3)-4\times(-9)', ''), (r'=-12+36=24', '')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], m('-11'), calc([(r'(-1)\times(-5)+2\times(-8)', ''), (r'=5-16=-11', '')], 'sm'))))
    o.append(akh('⑵', '累乗 → ÷ は逆数にして × → 1本の分数で約分'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], m('4ab'), calc([(r'4a^2b^4\times\dfrac{8}{a^3b^3}\times\dfrac{a^2}{8}', ''), (r'=\dfrac{32a^4b^4}{8a^3b^3}=4ab', '')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], m('-x^2'), calc([(r'-x^6y^3\times\dfrac{9}{x^2y^4}\times\dfrac{y}{9x^2}', '3乗 → −'), (r'=-\dfrac{9x^6y^4}{9x^4y^4}=-x^2', '')], 'sm'))))
    o.append(akh('⑶', '分母の √ を消す（分母・分子に同じ √ をかける）→ 同じ √ どうしをまとめる'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], m(r'4\sqrt2'), calc([(r'\dfrac{4\sqrt2}{2}=2\sqrt2,\ \sqrt{18}=3\sqrt2', ''), (r'\dfrac{\sqrt6}{\sqrt3}=\sqrt2', ''), (r'2\sqrt2+3\sqrt2-\sqrt2=4\sqrt2', '')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], m(r'\dfrac{11\sqrt6}{6}'), calc([(r'\dfrac{5\sqrt6}{3}+\dfrac{2\sqrt6}{6}-\dfrac{\sqrt6}{6}', '有理化'), (r'=\dfrac{10\sqrt6+2\sqrt6-\sqrt6}{6}=\dfrac{11\sqrt6}{6}', '分母を 6 に')], 'sm'))))
    o.append(akh('⑷', '展開して同類項をまとめる → 代入（分数の2乗に注意）'))
    o.append(apair(ac('⑷-1', Q['⑷-1'], m(r'\dfrac{31}{4}'), calc([(r'3b^2-6ab+a^2+4ab+4b^2', ''), (r'=a^2-2ab+7b^2', ''), (r'4+2+\dfrac{7}{4}=\dfrac{31}{4}', 'ab＝−1、b²＝1/4')], 'sm')),
                   ac('⑷-2', Q['⑷-2'], m(r'-\dfrac{80}{9}'), calc([(r'(a+b)\{2a-(a+b)\}=(a+b)(a-b)', '(a＋b) でくくる'), (r'=a^2-b^2=\dfrac{1}{9}-9=-\dfrac{80}{9}', '')], 'sm'))))
    o.append(akh('⑸', '先に分数をかっこの中にかける → 通分'))
    o.append(apair(ac('⑸-1', Q['⑸-1'], m(r'\dfrac{5x+7y-4}{12}'), calc([(r'\dfrac{x+y}{2}-\dfrac{x-y}{12}-\dfrac{1}{3}', ''), (r'=\dfrac{6x+6y-x+y-4}{12}', ''), (r'=\dfrac{5x+7y-4}{12}', '')], 'sm')),
                   ac('⑸-2', Q['⑸-2'], m(r'\dfrac{3x+y+1}{6}'), calc([(r'\dfrac{2x-y+1}{3}-\dfrac{x+1}{6}+\dfrac{y}{2}', ''), (r'=\dfrac{4x-2y+2-x-1+3y}{6}', ''), (r'=\dfrac{3x+y+1}{6}', '')], 'sm'))))
    return o


C1 = ['28', '-28', '-68', '68', '4', '-4', '12', '-12']
C2 = ['6a^3', '6ab^3', '2a^3b', '18a^3b', r'\dfrac{2}{3}a^3b', '6a^4b', '6a^3b', '-6a^3b']
C3 = [r'\dfrac{17\sqrt{15}}{30}', r'\dfrac{29\sqrt{15}}{30}', r'\dfrac{23\sqrt{15}}{30}', r'\dfrac{23\sqrt{15}}{15}', r'\dfrac{7\sqrt{15}}{30}', r'\dfrac{23\sqrt{15}}{10}', r'\dfrac{13\sqrt{15}}{30}', r'\dfrac{\sqrt{15}}{30}']
C4 = [r'-\dfrac{19}{4}', r'\dfrac{11}{4}', r'-\dfrac{11}{4}', r'\dfrac{17}{4}', r'\dfrac{19}{4}', r'\dfrac{7}{4}', r'\dfrac{25}{4}', '4']
C5 = [r'\dfrac{3x+20y-29}{20}', r'\dfrac{3x+20y-19}{20}', r'\dfrac{3x+20y-19}{10}', r'\dfrac{7x+20y-19}{20}', r'\dfrac{3x+10y-19}{20}', r'\dfrac{3x+20y-31}{20}', r'\dfrac{3x-20y-19}{20}', r'\dfrac{3x+20y-11}{20}']

B = [
    (r'\((-2)^2\times(-5)-3\times(-4^2)\) を計算せよ。' + choices(C1), 8),
    (r'\((-2a^3b)^2\div\left(\dfrac{1}{3}ab^2\right)^3\times\dfrac{1}{18}b^5\) を計算せよ。' + choices(C2), 14),
    (r'\(\dfrac{2\sqrt5}{\sqrt3}+\dfrac{3}{\sqrt{15}}-\dfrac{\sqrt3}{2\sqrt5}\) を計算せよ。' + choices(C3), 14),
    (r'\(a=\dfrac{1}{3}\)，\(b=-\dfrac{1}{2}\) のとき，\(6b(b-a)+(3a-b)^2\) の値を求めよ。' + choices(C4), 14),
    (r'\(\dfrac{x+2y-1}{4}-\dfrac{1}{2}\left(\dfrac{x-3}{5}-y+2\right)\) を計算せよ。' + choices(C5), 16),
]


def b_answers():
    o = []

    def blk(no, ttl, ans, *parts, kt=None):
        return bk(U, no, ttl, B[NO.index(no)][0], ans, *parts, kt=kt)
    o += blk('⑴', ('正負の数', '累乗のある計算'), '① ' + m('28'),
             step(1, '累乗を先に', calc([(r'(-2)^2=4', 'かっこごと2乗'), (r'-4^2=-16', '4² に − がつく')])),
             step(2, 'かけ算 → ひき算', calc([(r'4\times(-5)-3\times(-16)', ''), (r'=-20+48=28', '')])),
             miss(['× −4²＝16 として −20−48＝−68（③）→ ○ −4²＝−16']))
    o += blk('⑵', ('式の計算', '累乗をふくむ乗除'), '⑦ ' + m('6a^3b'),
             step(1, '累乗', calc([(r'(-2a^3b)^2=4a^6b^2', '2乗 → ＋'), (r'\left(\dfrac{1}{3}ab^2\right)^3=\dfrac{a^3b^6}{27}', '')])),
             step(2, '逆数にして1本の分数', calc([(r'4a^6b^2\times\dfrac{27}{a^3b^6}\times\dfrac{b^5}{18}', ''), (r'=\dfrac{108a^6b^7}{18a^3b^6}=6a^3b', '')])),
             miss(['× (1/3)³ を 1/9 とする（③ 2a³b）→ ○ 3×3×3＝27']))
    o += blk('⑶', ('平方根', '有理化してまとめる'), '③ ' + m(r'\dfrac{23\sqrt{15}}{30}'),
             step(1, '1つずつ有理化', calc([(r'\dfrac{2\sqrt5}{\sqrt3}=\dfrac{2\sqrt{15}}{3}', '分母・分子に √3'), (r'\dfrac{3}{\sqrt{15}}=\dfrac{3\sqrt{15}}{15}=\dfrac{\sqrt{15}}{5}', ''), (r'\dfrac{\sqrt3}{2\sqrt5}=\dfrac{\sqrt{15}}{10}', '分母・分子に √5')])),
             step(2, '分母を 30 にそろえる', calc([(r'\dfrac{20\sqrt{15}}{30}+\dfrac{6\sqrt{15}}{30}-\dfrac{3\sqrt{15}}{30}=\dfrac{23\sqrt{15}}{30}', '')])))
    o += blk('⑷', ('式の計算', '式の値'), '⑤ ' + m(r'\dfrac{19}{4}'),
             step(1, '展開して整理', calc([(r'6b^2-6ab+9a^2-6ab+b^2', ''), (r'=9a^2-12ab+7b^2', '')])),
             step(2, '代入', calc([(r'9\times\dfrac{1}{9}-12\times\left(-\dfrac{1}{6}\right)+7\times\dfrac{1}{4}', 'ab＝−1/6、b²＝1/4'), (r'=1+2+\dfrac{7}{4}=\dfrac{19}{4}', '')])),
             miss(['× b² を −1/4 とする → ○ 負の数の2乗は正']))
    o += blk('⑸', ('式の計算', 'かっこの前の分数'), '② ' + m(r'\dfrac{3x+20y-19}{20}'),
             step(1, '−1/2 をかっこの中にかける', calc([(r'\dfrac{x+2y-1}{4}-\dfrac{x-3}{10}+\dfrac{y}{2}-1', '−½×2＝−1')])),
             step(2, '分母を 20 に', calc([(r'=\dfrac{5(x+2y-1)-2(x-3)+10y-20}{20}', ''), (r'=\dfrac{5x+10y-5-2x+6+10y-20}{20}', ''), (r'=\dfrac{3x+20y-19}{20}', '')])),
             miss(['× −2(x−3) を −2x−6 とする（⑥）→ ○ −2×(−3)＝＋6']))
    return o


def blocks():
    return page(T, '本番 大問1 ⑴〜⑸ と同じ型', A, a_answers(), B, b_answers(), '大問1 全5問。解答群から1つ選ぶ。時間のめやす 12分')
