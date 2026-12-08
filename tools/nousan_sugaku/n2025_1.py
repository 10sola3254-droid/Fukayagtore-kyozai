# -*- coding: utf-8 -*-
"""東京農業大学第三高校 2025年度 第1回 数学 くわしい解説"""
from nl import *

TITLE = '東京農業大学第三高校 2025年度 第1回 数学 くわしい解説'
COVER = ''
D1 = '大問1　計算（小問集合）'
D2 = '大問2　小問集合（平方根・連立方程式・確率・円・資料）'
D3 = '大問3　関数 y＝ax² と直線'
D4 = '大問4　半円と相似'


# ====================== 大問1 ======================
def p11():
    h = Q('大問1(1)', '正負の数', '累乗 → かけ算 → たし算',
          r'\((-2)^{2}\times(-6)-3\times(-5^{2})\) を計算せよ。', m('51') + '（④）', daimon=D1,
          cho=['-99', '99', '-51', '51', '-24', '24', '-1', '1'])
    h += junban([r'累乗を計算する（\((-2)^2\) と \(-5^2\) のちがいに注意）', 'かけ算をする', 'たし算・ひき算をする'])
    s = step(1, '累乗 → かけ算 → ひき算', calc([
        (r'(-2)^{2}\times(-6)-3\times(-5^{2})', ''),
        (r'=4\times(-6)-3\times(-25)', '(−2)×(−2)＝4、−5²＝−(5×5)＝−25'),
        (r'=-24+75', '−3×(−25)＝＋75'),
        (r'=51', ''),
    ]))
    return problem([h, s + miss([r'× \(-5^2=25\) → ○ 2 乗するのは 5 だけ。\(-5^2=-25\)'])], pack=True)


def p12():
    h = Q('大問1(2)', '平方根', '4 回かけて展開する',
          r'\((2-\sqrt{3})^{2}+(1+\sqrt{3})(3-\sqrt{3})\) を計算せよ。', m(r'7-2\sqrt3') + '（⑤）',
          cho=[r'4+6\sqrt3', r'4+2\sqrt3', r'4-2\sqrt3', r'4-6\sqrt3', r'7-2\sqrt3', r'7-6\sqrt3', r'7+6\sqrt3', r'7+2\sqrt3'])
    h += junban(['前の ( )² を 4 回かけて展開する', 'うしろの ( )( ) も 4 回かけて展開する', '数どうし、√3 どうしをまとめる'])
    s1 = step(1, r'\((2-\sqrt3)^2\) を 4 回かける', calc([
        (r'(2-\sqrt3)(2-\sqrt3)=2\times2+2\times(-\sqrt3)', '①②'),
        (r'\quad+(-\sqrt3)\times2+(-\sqrt3)\times(-\sqrt3)', '③④'),
        (r'=4-2\sqrt3-2\sqrt3+3=7-4\sqrt3', ''),
    ]))
    s2 = step(2, r'\((1+\sqrt3)(3-\sqrt3)\) を 4 回かける', calc([
        (r'=1\times3+1\times(-\sqrt3)+\sqrt3\times3+\sqrt3\times(-\sqrt3)', '①②③④'),
        (r'=3-\sqrt3+3\sqrt3-3=2\sqrt3', '3 と −3 が消える'),
    ]))
    s3 = step(3, 'まとめる', calc([(r'7-4\sqrt3+2\sqrt3=7-2\sqrt3', '−4＋2＝−2')]))
    return problem([h, s1, s2, s3 + miss([r'× \((2-\sqrt3)^2=4+3=7\) → ○ まん中の \(-2\sqrt3\) 2 つを忘れない'])])


def p13():
    h = Q('大問1(3)', '式の計算', '累乗をふくむ乗除',
          r'\(\dfrac{3y}{4x}\div\left(-\dfrac{xy}{2}\right)^{3}\times\dfrac{x^{3}}{6}\) を計算せよ。', m(r'-\dfrac{1}{xy^2}') + '（②）',
          cho=[r'\frac{1}{xy^2}', r'-\frac{1}{xy^2}', r'\frac{1}{y^2}', r'-\frac{1}{y^2}', r'\frac1y', r'-\frac1y', r'\frac{x^5y^5}{16}', r'-\frac{x^5y^5}{16}'])
    h += junban(['( )³ を計算する（− が 3 個 → −）', '÷ はうしろの分数をひっくり返して ×', '1 本の分数にして、数と文字を別々に約分'])
    s1 = step(1, '( )³ を計算する', calc([(r'\left(-\dfrac{xy}{2}\right)^3=-\dfrac{x^3y^3}{8}', '3 回かける。2×2×2＝8')]))
    s2 = step(2, '1 本の分数にする', calc([
        (r'\dfrac{3y}{4x}\times\left(-\dfrac{8}{x^3y^3}\right)\times\dfrac{x^3}{6}', 'ひっくり返して ×'),
        (r'=-\dfrac{3y\times8\times x^3}{4x\times x^3y^3\times6}', '− は 1 個 → 答えは −'),
    ]))
    s3 = step(3, '数と文字を約分', calc([
        (r'\text{数：}\dfrac{3\times8}{4\times6}=\dfrac{24}{24}=1', ''),
        (r'\text{文字：}\dfrac{y\times x^3}{x\times x^3\times y^3}=\dfrac{1}{x\times y^2}', 'x³ どうし、y 1 つが消える'),
        (r'\text{答え：}-\dfrac{1}{xy^2}', ''),
    ]))
    return problem([h, s1, side(s2, s3) + miss([r'× \(\left(-\dfrac{xy}{2}\right)^3=\dfrac{x^3y^3}{8}\) → ○ − を 3 回かけるので − が残る'])])


def p14():
    h = Q('大問1(4)', '式の計算', '分数の式を 3 つ通分',
          r'\(\dfrac{2x+y}{3}-\dfrac{3x+2y}{4}+\dfrac{x-4y}{6}\) を計算せよ。', m(r'\dfrac{x-10y}{12}') + '（⑦）',
          cho=['x+10y', 'x-10y', '-x+10y', r'\frac{x+10y}{6}', r'\frac{x-10y}{6}', r'\frac{x+10y}{12}', r'\frac{x-10y}{12}', r'-\frac{x+10y}{12}'])
    h += junban(['分母 3・4・6 の最小公倍数 12 にそろえる', '分子のかっこを分配法則ではずす（− のうしろは符号がかわる）', 'x どうし、y どうしをまとめる'])
    s1 = step(1, '分母を 12 にそろえる（通分）', calc([
        (r'=\dfrac{4(2x+y)}{12}-\dfrac{3(3x+2y)}{12}+\dfrac{2(x-4y)}{12}', '分母 3 は ×4、4 は ×3、6 は ×2'),
        (r'=\dfrac{4(2x+y)-3(3x+2y)+2(x-4y)}{12}', '1 本の分数に'),
    ]))
    s2 = step(2, '分子のかっこをはずす（分配法則）', bunpai(
        [('4', 'c1'), ('(', ''), ('2x', 't1'), ('+y', 't1'), (')', ''), ('−3', 'c2'), ('(', ''), ('3x', 't2'), ('+2y', 't2'), (')', ''), ('+2', 'c3'), ('(', ''), ('x', 't3'), ('−4y', 't3'), (')', '')], fs=22) + calc([
        (r'=\dfrac{8x+4y-9x-6y+2x-8y}{12}', ''),
        (r'=\dfrac{x-10y}{12}', 'x：8−9＋2＝1、y：4−6−8＝−10'),
    ]))
    return problem([h, s1, s2 + miss([r'× \(-3(3x+2y)=-9x+6y\) → ○ \(-3\times2y=-6y\)'])])


def p15():
    h = Q('大問1(5)', '2次方程式', '展開して整理してから解く',
          r'2次方程式 \(3(x^{2}-12)=(x-2)(x+8)\) を解け。', m(r'x=-2,\ 5') + '（③）',
          cho=[r'x=1,\ 2', r'x=-2,\ -1', r'x=-2,\ 5', r'x=-5,\ 2', r'x=-4\pm\sqrt{37}', r'x=4\pm\sqrt{37}', r'x=8\pm2\sqrt{37}', r'x=-8\pm2\sqrt{37}'])
    h += junban(['左は分配法則、右は 4 回かけて展開する', '全部左に移項して ＝0 の形にし、2 でわる', 'かけて −10、たして −3 の組を 1×〇、2×〇 とさがす'])
    s1 = step(1, '両辺を展開する', calc([
        (r'3(x^2-12)=3x^2-36', '3 を x² と −12 にかける'),
        (r'(x-2)(x+8)=x\times x+x\times8-2\times x-2\times8', '4 回かける'),
        (r'=x^2+6x-16', ''),
    ]))
    s2 = step(2, '＝0 の形にする', calc([
        (r'3x^2-36=x^2+6x-16', ''),
        (r'2x^2-6x-20=0', '右を左へ移項'),
        (r'x^2-3x-10=0', '両辺を 2 でわる'),
    ]))
    s3 = step(3, '組をさがして ( )( ) に', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (
        pairs(-10, -3, [(1, -10), (2, -5)]), calc([(r'(x+2)(x-5)=0', ''), (r'x=-2,\ 5', '')])))
    return problem([h, s1, side(s2, s3) + miss(['× 2 でわらずに解の公式で計算がふくらむ → ○ 共通な数でわってから考える'])])


# ====================== 大問2 ======================
def p21():
    h = Q('大問2(1)', '平方根', '√ の中を 2 乗の形にする（かける）',
          r'\(\sqrt{850n}\) が自然数となる最小の自然数 \(n\) の値を求めよ。', m('n=34'), daimon=D2)
    h += kata(['850 をはしご算で素因数分解する', 'ペアになっていない数を見つける', 'その数を n としてかけると、全部ペアになる'])
    s1 = step(1, '850 をはしご算で分ける', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (
        ladder(850, [5, 5, 2]), calc([(r'850=\underbrace{5\times5}_{ペア}\times2\times17', '')]) + '<p>ペアがないのは <span class="r">2 と 17</span></p>') + LADDER_NOTE)
    s2 = step(2, '2 と 17 をかけてペアにする', calc([
        (r'n=2\times17=34', ''),
        (r'\sqrt{850\times34}=\sqrt{5^2\times2^2\times17^2}=5\times2\times17=170', '確かめ：自然数'),
    ]))
    return problem([h, s1, s2 + miss(['× n＝2 や 17 だけ → ○ ペアのない数は全部かける（わる問題ではないので注意）'])])


def p22():
    h = Q('大問2(2)', '連立方程式の利用', 'シュートの本数と得点',
          '選手 A がバスケットボールの試合で，得点が 2 点のシュートと 3 点のシュートを合わせて 9 本入れたとき，選手 A の決めた合計得点は 20 点だった。選手 A が 2 点のシュートと 3 点のシュートを入れた本数をそれぞれ求めよ。',
          '2 点のシュート ' + m('7') + ' 本、3 点のシュート ' + m('2') + ' 本')
    h += kata(['2 点を x 本、3 点を y 本とおく', '「本数の式」と「得点の式」を作る', '本数の式を 2 倍して縦にひき、x を消す'])
    s1 = step(1, '式を 2 つ作る', calc([(r'x+y=9', '本数 …①'), (r'2x+3y=20', '得点 …②')]))
    s2 = step(2, '①を 2 倍する', hissan([
        dict(lab='①', t=['x', '+y', '=', '9']),
        dict(mul=True, t=[r'\times2', r'\times2', '', r'\times2']),
        dict(lab='①×2', t=['2x', '+2y', '=', '18']),
    ]))
    s3 = step(3, '縦に並べてひく（x が消える）', hissan([
        dict(lab='②', t=['2x', '+3y', '=', '20']),
        dict(lab='①×2', op='-)', t=['2x', '+2y', '=', '18']),
        dict(line=True, t=['', 'y', '=', '2']),
    ]) + '<p class="g">2x−2x＝0、3y−2y＝y、20−18＝2</p>')
    s4 = step(4, 'y＝2 を①に代入', calc([
        (r'x+\fcolorbox{#c00000}{#ffebee}{$2$}=9', 'y のところに 2'),
        (r'x=7', ''),
    ]) + why('確かめ：2×7＋3×2＝14＋6＝20 点'))
    return problem([h, s1, side(s2, s3), s4 + miss(['× ①を 2 倍するとき右辺の 9 にかけ忘れる → ○ 全部の項に 2 をかける'])])


def p23():
    h = Q('大問2(3)', '確率', 'カードで 2 けたの数',
          '1，2，3，4，5 の 5 枚のカードがある。この 5 枚のカードから 1 枚取り出して，書かれた数を確認してもとに戻す作業を 2 回繰り返す。1 回目の数を十の位，2 回目の数を一の位として作る 2 桁の整数が，30 より大きい偶数となる確率を求めよ。',
          m(r'\dfrac{6}{25}'))
    h += kata(['もとに戻す → 2 回目も 5 枚から（同じ数も出る）', '5×5 の表に「できる 2 けたの数」を書く', '30 より大きい偶数に赤○'])
    tb, cnt = grid_table([1, 2, 3, 4, 5], [1, 2, 3, 4, 5], '十の位＼一の位', lambda a, b: '%d%d' % (a, b), lambda a, b: a * 10 + b > 30 and b % 2 == 0)
    assert cnt == 6
    s1 = step(1, '表に 2 けたの数を書き、条件に合う数に赤○', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (tb, calc([
        (r'\text{赤○}=6\ \text{通り}', '32, 34, 42, 44, 52, 54'),
        (r'\text{全部}=5\times5=25\ \text{通り}', ''),
        (r'\dfrac{6}{25}', ''),
    ])) + '<p class="g">偶数 → 一の位が 2 か 4。30 より大きい → 十の位が 3, 4, 5（30 ちょうどは作れない）</p>')
    return problem([h, s1 + miss(['× もとに戻さないと考えて 33, 44 などをのぞく → ○ もとに戻すので同じ数も出る'])], pack=True)


# ---- 2 つの円 ----
GR2 = G(-3, 21, -3, 27, 230, 18)


def f24(st=0):
    A, B, C, D = (0, 0), (18, 0), (18, 25), (0, 25)
    O, O2, K = (8, 8), (13, 20), (13, 8)
    g = GR2
    s = ''
    if st >= 2:
        s += poly([g(O), g(K), g(O2)], '#ffe0b2', ORG, 2, 0.9)
    s += poly([g(A), g(B), g(C), g(D)], 'none', '#000', 1.8)
    s += circle(g(O), 8 * g.k) + circle(g(O2), 5 * g.k)
    s += dot(g(O)) + dot(g(O2))
    for p, n, dx, dy in ((A, 'A', -10, 10), (B, 'B', 10, 10), (C, 'C', 10, -8), (D, 'D', -10, -8)):
        q = g(p)
        s += text((q[0] + dx, q[1] + dy), n, 15, '#000', 'middle', 'bold')
    s += text((g(O)[0] - 12, g(O)[1] + 2), 'O', 14, '#000', 'middle', 'bold') + text((g(O2)[0] - 14, g(O2)[1] + 2), "O'", 14, '#000', 'middle', 'bold')
    if st >= 1:
        F, Gp, H, I = (0, 8), (8, 0), (18, 20), (13, 25)
        s += line(g(O), g(F), BLU, 2) + line(g(O), g(Gp), BLU, 2) + line(g(O2), g(H), RED, 2) + line(g(O2), g(I), RED, 2)
        s += text((g((4, 8))[0], g((4, 8))[1] - 8), '8', 14, BLU, 'middle', 'bold') + text((g((8, 4))[0] + 9, g((8, 4))[1]), '8', 14, BLU, 'middle', 'bold')
        s += text((g((15.5, 20))[0], g((15.5, 20))[1] - 8), '5', 14, RED, 'middle', 'bold') + text((g((13, 22.5))[0] - 8, g((13, 22.5))[1]), '5', 14, RED, 'middle', 'bold')
        s += text((g((9, -1.6))[0], g((9, -1.6))[1]), '18', 14, NAVY, 'middle', 'bold')
        for p, n, dx, dy in ((F, 'F', -10, 0), (Gp, 'G', 0, 13), (H, 'H', 10, 0), (I, 'I', 0, -10)):
            q = g(p)
            s += text((q[0] + dx, q[1] + dy), n, 13, '#000', 'middle', 'bold')
    if st >= 2:
        s += line(g(O), g(O2), RED, 2.6) + line(g(O), g(K), ORG, 2.2) + line(g(K), g(O2), ORG, 2.2) + rightmark(g(K), g(O), g(O2), 8)
        s += text((g((10.5, 14))[0] - 12, g((10.5, 14))[1]), '13', 14, RED, 'middle', 'bold')
        s += text((g((10.5, 8))[0], g((10.5, 8))[1] + 12), '5', 14, ORG, 'middle', 'bold')
        s += text((g((13, 14))[0] + 10, g((13, 14))[1]), '12', 14, ORG, 'middle', 'bold') + text((g(K)[0] + 9, g(K)[1] + 9), 'K', 13, '#000', 'middle', 'bold')
    if st >= 3:
        s += line(g((-1.5, 0)), g((-1.5, 25)), '#666', 1, '3,3')
        for y0, y1, t, c in ((0, 8, '8', BLU), (8, 20, '12', ORG), (20, 25, '5', RED)):
            s += line(g((-0.8, y0)), g((-0.8, y1)), c, 4) + text((g((-2.3, (y0 + y1) / 2))[0], g((-2.3, (y0 + y1) / 2))[1]), t, 14, c, 'middle', 'bold')
    return g.svg(s)


def p24():
    h = Q('大問2(4)', '円', '2 つの円と長方形',
          '右の図のように，長方形 ABCD の内部にある 2 つの円 O，O′ は点 E で接している。さらに，長方形 ABCD は円 O と 2 点 F，G，円 O′ と 2 点 H，I でそれぞれ接している。円 O，O′ の半径をそれぞれ 8，5 とし，AB＝18 とするとき，辺 AD の長さを求めよ。',
          m('25'), f24(0), 44)
    h += SANHEI
    h += kata(['中心と接点を結ぶと、半径は辺に垂直（OF＝OG＝8、O′H＝O′I＝5）', '2 円が接する → 中心どうしの距離 OO′＝8＋5＝13', 'OO′ を斜辺とする直角三角形 OKO′ を作り、三平方の定理で縦の長さを出す'])
    s1 = step(1, '中心から辺までの長さを書きこむ', '<p>O から左の辺・下の辺までは 8、O′ から右の辺・上の辺までは 5。</p>', f24(1), 48)
    s2 = step(2, '直角三角形 OKO′ を作る', calc([
        (r'OO^{\prime}=8+5=13', '2 円が E で接する'),
        (r'OK=18-8-5=5', '横の長さ 18 から 8 と 5 をひく'),
        (r"O^{\prime}K^2=13^2-5^2=169-25=144", '三平方の定理'),
        (r"O^{\prime}K=12", '12×12＝144'),
    ]), f24(2), 48)
    s3 = step(3, '縦の長さをたす', calc([(r'AD=8+12+5=25', '下から 8、まん中 12、上 5')]), f24(3), 48)
    return problem([h, s1, s2, s3 + miss(['× AD＝8×2＋5×2＝26 とする → ○ 2 つの円は縦にまっすぐ並んでいない。斜めの 13 を使う'])])


def p25():
    tq = '<table class="grid" style="font-size:10.5pt"><tr><th>階級(分)</th><th>度数(人)</th></tr>' + ''.join(
        '<tr><td>%s</td><td>%d</td></tr>' % r for r in [('0以上〜10未満', 3), ('10〜20', 5), ('20〜30', 12), ('30〜40', 7), ('40〜50', 2), ('50〜60', 1), ('合計', 30)]) + '</table>'
    h = Q('大問2(5)', 'データの活用', '度数分布表の平均値',
          '右の表は，あるクラスの生徒 30 人の通学時間を調査した結果を度数分布表にまとめたものである。このとき，通学時間の平均値を求めよ。', m('26') + ' 分', tq, 44)
    h += koshiki_mean()
    s1 = step(1, '階級値は階級のまん中', numline([(20, '20', '#000'), (25, '25', RED), (30, '30', '#000')], 17, 33, 280, marks=[(20, 30, BLU, '20以上 30未満')]) + calc([(r'\dfrac{20+30}{2}=25', '')]))
    rows = [('0〜10', 5, 3), ('10〜20', 15, 5), ('20〜30', 25, 12), ('30〜40', 35, 7), ('40〜50', 45, 2), ('50〜60', 55, 1)]
    tb = '<table class="grid" style="font-size:12pt"><tr><th>階級(分)</th><th>階級値</th><th>度数</th><th>階級値×度数</th></tr>' + ''.join(
        '<tr><td>%s</td><td>%d</td><td>%d</td><td>%d</td></tr>' % (a, b, c, b * c) for a, b, c in rows) + '<tr><th>合計</th><td></td><td>30</td><td class="y">780</td></tr></table>'
    s2 = step(2, '表に列をたして合計し、人数でわる', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (tb, calc([
        (r'15+75+300+245+90+55=780', ''),
        (r'\dfrac{780}{30}=26', '780 を 30 でわる'),
    ])))
    return problem([h, s1, s2 + miss(['× 階級のはしの数（0, 10, 20…）でかける → ○ まん中の値（5, 15, 25…）でかける'])])


def koshiki_mean():
    return koushiki('度数分布表の平均値', r'<p style="font-size:13pt">平均値 ＝ \(\dfrac{(\text{階級値}\times\text{度数})\ \text{の合計}}{\text{度数の合計}}\)</p><p>階級値 ＝ 階級のまん中の値</p>')


# ====================== 大問3 ======================
def pl_(pl, p):
    return (pl.X(p[0]), pl.Y(p[1]))


def f3(st=0):
    pl = Plane(270, 290, -4.2, 7.4, -1.2, 11)
    f = lambda x: x * x / 4
    A, B, O, P, C, Dd = (-2, 1), (6, 9), (0, 0), (2, 5), (2, 1), (-3, 0)
    if st == 3:
        pl.poly([pl_(pl, p) for p in (O, A, P)], ORG, 1, '#ffe0b2')
        pl.poly([pl_(pl, p) for p in (O, P, B)], BLU, 1, '#bbdefb')
    if st == 4:
        pl.poly([pl_(pl, p) for p in (Dd, C, P)], ORG, 1, '#ffe0b2')
        pl.poly([pl_(pl, p) for p in (B, C, P)], BLU, 1, '#bbdefb')
    pl.curve(f, -4.2, 6.6)
    pl.seg((-4, -1), (7.2, 10.2), '#111', 2)
    pl.lab((6.6, 10.6), '①', size=15)
    pl.lab((7.2, 9.6), '②', size=15)
    pl.lab((0, 3), '3', -10, -6, 14)
    if st >= 3:
        pl.seg(O, A, '#111', 1.6)
        pl.seg(O, B, '#111', 1.6)
        pl.seg(O, P, RED, 2.6)
        pl.pt(P, 'P(2, 5)', -32, -6, RED, 14)
    if st == 4:
        pl.seg((2, 10.5), (2, -0.5), '#888', 1.2, '4,3')
        pl.seg(Dd, C, '#111', 1.6)
        pl.seg(B, C, '#111', 1.6)
        pl.seg(C, P, RED, 3)
        pl.pt(C, 'C(2, 1)', 30, 10, RED, 14)
        pl.pt(Dd, 'D(−3, 0)', -8, 14, RED, 14)
    if st >= 1:
        pl.seg((6, 0), B, '#888', 1.2, '4,3')
        pl.lab((6, 0), '6', 0, 13, 14)
    pl.pt(B, 'B(6, 9)' if st >= 1 else 'B', -32 if st >= 1 else -12, 0, size=14)
    if st >= 2:
        pl.pt(A, 'A(−2, 1)', -30, -12, size=14)
    return pl.svg()


Q3 = '右の図のように，放物線 \\(y=ax^{2}\\)…①と直線 \\(y=x+3\\)…②が異なる 2 点 A，B で交わっている。点 B の x 座標を 6 とするとき，次の各問いに答えよ。'


def p31():
    h = Q('大問3(1)', '関数', 'B の座標から a を求める', Q3 + '<br>(1) \\(a\\) の値を求めよ。', m(r'a=\dfrac14'), f3(0), 52, daimon=D3)
    h += kata(['B は直線②の上 → x＝6 を②に代入して y を出す', 'B を①に代入して a を求める'])
    s1 = step(1, 'B の座標 → a', calc([
        (r'y=6+3=9\ \to\ B(6,\ 9)', '②に x＝6'),
        (r'9=a\times6^2\ \to\ 36a=9', '①に代入'),
        (r'a=\dfrac{9}{36}=\dfrac14', '9 で約分'),
    ]), f3(1), 58)
    return problem([h, s1 + miss(['× B の y 座標を 6 とする → ○ 6 は x 座標。y は②から求める'])], pack=True)


def p32():
    h = Q('大問3(2)', '関数', '放物線と直線の交点', '(2) 点 A の座標を求めよ。', m(r'A(-2,\ 1)'))
    h += kata(['①と②を「＝」でつなぐ', '両辺に 4 をかけて分数をなくし、( )( ) にする', 'B でない方の x が A'])
    s1 = step(1, '式をつないで解く', calc([
        (r'\dfrac14x^2=x+3', ''),
        (r'x^2=4x+12\ \to\ x^2-4x-12=0', '両辺に 4 をかけて移項'),
    ]) + '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (
        pairs(-12, -4, [(1, -12), (2, -6)]), calc([(r'(x+2)(x-6)=0', ''), (r'x=-2,\ 6', 'x＝6 は B')])))
    s2 = step(2, 'A の y 座標', calc([(r'y=-2+3=1', '②に x＝−2 を代入'), (r'A(-2,\ 1)', '')]), f3(2), 58)
    s1 = s1 + s2
    return problem([h, s1 + miss(['× ①に代入して y を出すとき (−2)² の符号をまちがえる → ○ 直線②に入れると楽'])], pack=True)


def p33():
    h = Q('大問3(3)', '関数', '面積を 2 等分する直線（中点）', '(3) 点 O を通り，△OAB の面積を二等分する直線の方程式を求めよ。', m(r'y=\dfrac52x'))
    h += kata(['O を通って △OAB を 2 等分する直線は、向かいの辺 AB の中点を通る', '中点 ＝ x 座標どうし・y 座標どうしをたして 2 でわる', '原点を通る直線 y＝ax'])
    s1 = step(1, 'なぜ中点？', '<p>△OAP と △OBP は、底辺 AP と BP が同じ長さで、高さ（O から AB まで）も同じ → 面積が等しい。</p>', f3(3), 58)
    s2 = step(2, '中点 P と直線 OP', calc([
        (r'x=\dfrac{-2+6}{2}=2,\ \ y=\dfrac{1+9}{2}=5', 'A(−2, 1)、B(6, 9) の中点'),
        (r'P(2,\ 5)', ''),
        (r'y=ax\ \text{に代入：}5=2a\ \to\ a=\dfrac52', ''),
        (r'y=\dfrac52x', ''),
    ]))
    return problem([h, s1, s2 + miss(['× AB の傾き 1 を使う → ○ 求めるのは O と P を通る直線'])])


def p34():
    h = Q('大問3(4)', '関数', 'y 軸に平行な線で三角形を分ける',
          '(4) 線分 AB の中点を通り y 軸に平行な直線と①の交点を C，②と x 軸の交点を D とするとき，△BCD の面積を求めよ。', m('18'))
    h += kata(['C は x＝2 の上で①上、D は②で y＝0', '△BCD を、たての線 CP で △DCP と △BCP に分ける', '底辺 CP、高さは x 座標の差'])
    s1 = step(1, 'C と D の座標', calc([
        (r'C:\ y=\dfrac14\times2^2=1\ \to\ C(2,\ 1)', ''),
        (r'D:\ 0=x+3\ \to\ x=-3\ \to\ D(-3,\ 0)', ''),
        (r'CP=5-1=4', 'P(2, 5) と C(2, 1) のたての長さ'),
    ]), f3(4), 60)
    s2 = step(2, '2 つの三角形をたす', calc([
        (r'\triangle DCP=\dfrac{4\times5}{2}=10', '高さ 2−(−3)＝5'),
        (r'\triangle BCP=\dfrac{4\times4}{2}=8', '高さ 6−2＝4'),
        (r'\triangle BCD=10+8=18', ''),
    ]))
    return problem([h, s1, s2 + miss(['× 高さを D の x 座標 −3 にする → ○ 高さは x 座標の差（長さ）'])])


# ====================== 大問4 ======================
def _semi():
    import math as M
    A, B, O = (-3.0, 0.0), (3.0, 0.0), (0.0, 0.0)
    C = (-3 + 8 / 3, 4 * M.sqrt(5) / 3)
    Mm = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
    t = 7 / 6
    D = (B[0] + t * (Mm[0] - B[0]), B[1] + t * (Mm[1] - B[1]))
    return dict(A=A, B=B, O=O, C=C, M=Mm, D=D)


S4 = _semi()
GS = G(-3.6, 3.6, -0.6, 3.4, 300, 20)


def f4(st=0):
    P = {k: GS(v) for k, v in S4.items()}
    r = 3 * GS.k
    s = ''
    if st == 2:
        s += poly([P['A'], P['B'], P['M']], '#ffe082', ORG, 1, 0.7) + poly([P['D'], P['C'], P['M']], '#bbdefb', BLU, 1, 0.8)
    if st == 3:
        s += poly([P['A'], P['B'], P['M']], '#ffe082', 'none', 0, 0.75) + poly([P['C'], P['B'], P['M']], '#c8e6c9', 'none', 0, 0.75)
        s += poly([P['A'], P['M'], P['D']], '#ffcdd2', 'none', 0, 0.8) + poly([P['C'], P['M'], P['D']], '#bbdefb', 'none', 0, 0.8)
    if st == 1:
        s += poly([P['A'], P['B'], P['C']], '#e3f2fd', BLU, 1, 0.8)
    s += '<path d="M %.1f %.1f A %.1f %.1f 0 0 1 %.1f %.1f" fill="none" stroke="#000" stroke-width="1.6"/>' % (P['A'][0], P['A'][1], r, r, P['B'][0], P['B'][1])
    s += line(P['A'], P['B']) + line(P['A'], P['C']) + line(P['C'], P['B']) + line(P['A'], P['D']) + line(P['D'], P['B'])
    if st >= 2:
        s += line(P['D'], P['C'], '#000', 1.6)
    s += tick(P['A'], P['M'], 2, RED) + tick(P['M'], P['C'], 2, RED)
    s += dot(P['O']) + text((P['O'][0], P['O'][1] + 14), 'O', 14, '#000', 'middle', 'bold')
    cen = GS((0, 1.2))
    for k in 'ABCD':
        s += lab(P[k], k, cen, 13)
    s += text((P['M'][0] + 4, P['M'][1] + 16), 'M', 14, '#000', 'middle', 'bold')
    if st >= 1:
        s += rightmark(P['C'], P['A'], P['B'], 9, RED)
        s += text((GS((0, -0.35))[0], GS((0, -0.35))[1]), '6', 14, NAVY, 'middle', 'bold')
    if st == 1:
        s += text((lerp(P['A'], P['C'], 0.5)[0] - 14, lerp(P['A'], P['C'], 0.5)[1] - 8), '4', 14, NAVY, 'middle', 'bold')
        s += text((lerp(P['C'], P['B'], 0.5)[0] + 18, lerp(P['C'], P['B'], 0.5)[1] - 6), '2√5', 14, RED, 'middle', 'bold')
    if st == 2:
        s += rightmark(P['D'], P['A'], P['B'], 8, RED)
        s += angmark(P['B'], P['A'], P['D'], 34, ORG, 2) + angmark(P['C'], P['A'], P['D'], 26, ORG, 2)
        s += angmark(P['A'], P['C'], P['B'], 30, '#6a1b9a', 2) + angmark(P['D'], P['C'], P['B'], 22, '#6a1b9a', 2)
    return GS.svg(s)


Q4 = '右の図のように，AB を直径とする半円 O の周上に 2 点 C，D があり，直線 BD は線分 AC の中点 M を通る。AB＝6，AC＝4 とするとき，次の各問いに答えよ。'


def p41():
    h = Q('大問4(1)', '三平方の定理', '直径に対する円周角は 90°', Q4 + '<br>(1) 線分 BC の長さを求めよ。', m(r'2\sqrt5'), f4(0), 56, daimon=D4)
    h += ENSHU + SANHEI
    s1 = step(1, '∠ACB＝90° → 三平方の定理', calc([
        (r'\angle ACB=\dfrac{180^\circ}{2}=90^\circ', '直径 AB の中心角 180° の半分'),
        (r'BC^2=6^2-4^2=36-16=20', '斜辺は AB＝6'),
        (r'BC=\sqrt{20}=2\sqrt5', 'はしご算：20＝2×2×5'),
    ]), f4(1), 60)
    return problem([h, s1 + miss(['× BC²＝6²＋4² とする → ○ 直角の向かいの AB が斜辺（いちばん長い）'])])


def p42():
    h = Q('大問4(2)', '相似', '円周角で相似を見つける', '(2) 線分 BM と線分 MD の長さの比を最も簡単な整数の比で表せ。', m('BM:MD=6:1'))
    h += kata(['三平方の定理で BM を求める（△BCM は直角三角形）', '同じ弧に対する円周角で △ABM∽△DCM', '比の式で MD を出し、BM：MD を整数の比にする'])
    s1 = step(1, 'BM を求める', calc([
        (r'MC=\dfrac42=2', 'M は AC のまん中'),
        (r'BM^2=(2\sqrt5)^2+2^2=20+4=24', '△BCM で三平方'),
        (r'BM=\sqrt{24}=2\sqrt6', ''),
    ]))
    s2 = step(2, '同じ弧の円周角（オレンジ・むらさき）', '<p>弧 AD に対する円周角 → ∠ABD＝∠ACD（オレンジ）</p><p>弧 BC に対する円周角 → ∠BAC＝∠BDC（むらさき）</p>', f4(2), 62)
    T1 = [GS(S4['A']), GS(S4['B']), GS(S4['M'])]
    T2 = [GS(S4['D']), GS(S4['C']), GS(S4['M'])]
    pr = pair(T1, T2, 'ABM', 'DCM', angs=[(0, '#6a1b9a', '#e1bee7', None), (1, ORG, '#ffe0b2', None)], sides=[(1, 2, '2√6', '2', NAVY), (0, 2, '2', 'MD', NAVY)], W=440, H=170)
    s3 = step(3, '向きをそろえて並べ、証明する', '<p>A↔D、B↔C、M↔M</p>' + wide(pr, 100) + pf([
        ('△ABM と △DCM において',),
        ('∠BAM＝∠CDM', '弧 BC に対する円周角', '①'),
        ('∠ABM＝∠DCM', '弧 AD に対する円周角', '②'),
        ('①，②より', '2 組の角がそれぞれ等しい'),
        ('△ABM∽△DCM',),
    ]))
    s4 = step(4, '比の式で MD → BM：MD', ratio(['BM', 'CM', 'AM', 'DM'], ['2√6', '2', '2', 'MD']) + calc([
        (r'2\sqrt6\times MD=2\times2', ''),
        (r'MD=\dfrac{4}{2\sqrt6}=\dfrac{2}{\sqrt6}=\dfrac{2\sqrt6}{6}=\dfrac{\sqrt6}{3}', '有理化'),
        (r'BM:MD=2\sqrt6:\dfrac{\sqrt6}{3}=6\sqrt6:\sqrt6=6:1', '3 倍して √6 でわる'),
    ]))
    return problem([h, s1, s2, s3, s4 + miss(['× BM：MD＝AM：CM＝1：1 とする → ○ 対応する辺は相似な三角形を並べて決める'])])


def p43():
    h = Q('大問4(3)', '面積', '高さが同じ三角形の面積の比', '(3) 四角形 ABCD の面積を求めよ。', m(r'\dfrac{14\sqrt5}{3}'))
    h += kata(['△ABM と △CBM は、底辺 AM＝CM・高さ同じ → 面積が等しい', 'BD：BM＝7：6 → △ABD、△CBD は それぞれ 6 分の 7 倍', '四角形 ＝ △ABD＋△CBD'])
    s1 = step(1, '△CBM と △ABM', calc([
        (r'\triangle CBM=\dfrac{2\sqrt5\times2}{2}=2\sqrt5', '∠C＝90°、BC と CM が底辺と高さ'),
        (r'\triangle ABM=\triangle CBM=2\sqrt5', 'AM＝CM、高さ共通（黄と緑は同じ面積）'),
    ]), f4(3), 62)
    s2 = step(2, 'D まで広げる（BM：BD＝6：7）', calc([
        (r'BD=6+1=7\ \text{（比）}', 'BM：MD＝6：1'),
        (r'\triangle ABD=2\sqrt5\times\dfrac76=\dfrac{7\sqrt5}{3}', '黄＋赤。底辺が BM の 6 分の 7 倍'),
        (r'\triangle CBD=2\sqrt5\times\dfrac76=\dfrac{7\sqrt5}{3}', '緑＋青'),
        (r'\text{四角形}=\dfrac{7\sqrt5}{3}+\dfrac{7\sqrt5}{3}=\dfrac{14\sqrt5}{3}', ''),
    ]))
    return problem([h, s1, s2 + miss(['× △ABC＋△ACD で AD の長さを求めようとして計算がふくらむ → ○ 高さが同じ三角形は「底辺の比 ＝ 面積の比」'])])


PROBS = [p11(), p12(), p13(), p14(), p15(), p21(), p22(), p23(), p24(), p25(), p31(), p32(), p33(), p34(), p41(), p42(), p43()]
