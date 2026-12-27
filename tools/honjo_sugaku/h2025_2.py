# -*- coding: utf-8 -*-
"""本庄東高校 2025年度 第2回 数学 くわしい解説"""
from hl import *

TITLE = '本庄東高校 2025年度 第2回 数学 くわしい解説'
COVER = ''
D1 = '大問1　小問集合（計算・方程式・データ・角度・円すい）'
D2 = '大問2　式の置きかえ f(x)'
D3 = '大問3　カードと確率'
D4 = '大問4　2 つの放物線と四角形'
D5 = '大問5　三角形と線分の比・面積'
D6 = '大問6　立方体と球・正八面体'
rad = math.radians


# ====================== 大問1 ======================
def p11():
    h = Q('大問1(1)', '式の計算', '2 つずつ組にする', r'\(x-2x+3x-4x+5x-6x+7x-8x+9x-10x\) を計算しなさい。', m('-5x'), daimon=D1)
    h += first('項が 10 個もある。順番にたすとまちがえやすい。', '前から 2 つずつ組にすると、どの組も同じ答えになる。')
    s = step(1, '2 つずつ組にして計算する', calc([
        (r'(x-2x)+(3x-4x)+(5x-6x)+(7x-8x)+(9x-10x)', '2 つずつ ( ) でくくる'),
        (r'=(-x)+(-x)+(-x)+(-x)+(-x)', 'どの組も −x'),
        (r'=-5x', '−x が 5 個'),
    ], 'sm') + P('別の方法：＋の係数 1＋3＋5＋7＋9＝25、−の係数 2＋4＋6＋8＋10＝30。25−30＝−5。', 'g'))
    return problem([h, s + miss(['× 組を 4 つと数えて −4x → ○ 項が 10 個なので組は 5 つ'])])


def p12():
    h = Q('大問1(2)', '平方根', '√ の中を小さくしてからたす', r'\(\sqrt{8}+\sqrt{18}+\sqrt{98}+\sqrt{128}\) を計算しなさい。', m(r'20\sqrt{2}'))
    h += kata([r'\(\sqrt{a^{2}\times b}=a\sqrt{b}\)（2 乗の数を √ の外に出す）'])
    s1 = step(1, 'それぞれ a√2 の形にする', tbl(['もとの数', '√ の中を分ける', '外に出す'], [
        [m(r'\sqrt{8}'), m(r'\sqrt{4\times2}'), m(r'2\sqrt{2}')], [m(r'\sqrt{18}'), m(r'\sqrt{9\times2}'), m(r'3\sqrt{2}')],
        [m(r'\sqrt{98}'), m(r'\sqrt{49\times2}'), m(r'7\sqrt{2}')], [m(r'\sqrt{128}'), m(r'\sqrt{64\times2}'), m(r'8\sqrt{2}')]]))
    s2 = step(2, '√2 の数をたす', calc([(r'2\sqrt{2}+3\sqrt{2}+7\sqrt{2}+8\sqrt{2}=(2+3+7+8)\sqrt{2}=20\sqrt{2}', '')], 'sm'))
    return problem([h, s1, s2 + miss([r'× \(\sqrt{8+18+98+128}=\sqrt{252}\) → ○ √ の中どうしはたせない'])])


def p13():
    h = Q('大問1(3)', '式の展開', '4 回かける', r'\((a+2b)(2a+b)\) を展開しなさい。', m('2a^{2}+5ab+2b^{2}'))
    s = step(1, '前の ( ) の 2 つを、後ろの 2 つにそれぞれかける', calc([
        (r'a\times2a+a\times b+2b\times2a+2b\times b', '4 回かける'),
        (r'=2a^{2}+ab+4ab+2b^{2}', ''),
        (r'=2a^{2}+5ab+2b^{2}', 'ab の項をまとめる'),
    ]))
    return problem([h, s + miss([r'× \(2a^{2}+2b^{2}\)（はしだけかける）→ ○ まん中の \(ab\) と \(4ab\) を忘れない'])], pack=True)


def p14():
    h = Q('大問1(4)', '因数分解', '(○＋△)² の公式', r'\(4x^{2}+12xy+9y^{2}\) を因数分解しなさい。', m('(2x+3y)^{2}'))
    h += kata([r'\(a^{2}+2ab+b^{2}=(a+b)^{2}\)'])
    s = step(1, '両はしが 2 乗の形になっていることに気づく', calc([
        (r'4x^{2}=(2x)^{2},\quad 9y^{2}=(3y)^{2}', '両はし'),
        (r'12xy=2\times2x\times3y', 'まん中が「2×○×△」になっている'),
        (r'4x^{2}+12xy+9y^{2}=(2x+3y)^{2}', ''),
    ]))
    return problem([h, s + miss([r'× \((4x+9y)^{2}\) → ○ 2 乗する前の数は \(2x\) と \(3y\)'])], pack=True)


def p15():
    h = Q('大問1(5)', '1次方程式', '分母の最小公倍数をかける', r'方程式 \(\dfrac{x}{4}+\dfrac{x}{6}=\dfrac{1}{5}\) を解きなさい。', m(r'x=\dfrac{12}{25}'))
    h += first('分母が 4・6・5 の 3 種類。', '3 つの最小公倍数 60 を両辺にかけて、分母をなくす。')
    s = step(1, '両辺に 60 をかける', calc([
        (r'60\times\dfrac{x}{4}+60\times\dfrac{x}{6}=60\times\dfrac{1}{5}', '全部の項に 60'),
        (r'15x+10x=12', '60 を 4・6・5 でそれぞれ約分'),
        (r'25x=12\ \to\ x=\dfrac{12}{25}', ''),
    ]))
    return problem([h, s + miss(['× 右辺に 60 をかけ忘れる → ○ 両辺の全部の項にかける'])])


def p16():
    h = Q('大問1(6)', '連立方程式', '小数・分数を整数に直してから',
          r'連立方程式 \(\begin{cases}1.15x+0.25y=1\\[1mm]\dfrac{x}{10}+\dfrac{y}{6}=-\dfrac{1}{3}\end{cases}\) を解きなさい。', m(r'x=\dfrac{3}{2},\ y=-\dfrac{29}{10}'))
    s1 = step(1, '係数を整数にする', calc([
        (r'115x+25y=100\ \to\ 23x+5y=20\ \cdots\text{①}', '上の式×100、そのあと 5 でわる'),
        (r'3x+5y=-10\ \cdots\text{②}', '下の式×30（10・6・3 の最小公倍数）'),
    ], 'sm'))
    s2 = step(2, '①−② で y を消す', calc([
        (r'(23x+5y)-(3x+5y)=20-(-10)', '5y が消える'),
        (r'20x=30\ \to\ x=\dfrac{3}{2}', ''),
    ]))
    s3 = step(3, 'x を ② に入れて y を求める', calc([
        (r'3\times\dfrac{3}{2}+5y=-10', ''),
        (r'5y=-10-\dfrac{9}{2}=-\dfrac{29}{2}', '−10 を分母 2 の分数に'),
        (r'y=-\dfrac{29}{10}', '両辺を 5 でわる'),
    ], 'sm'))
    return problem([h, s1, s2, s3 + miss(['× 20−(−10)＝10 → ○ ひく数が負なので 20＋10＝30'])])


def p17():
    h = Q('大問1(7)', 'データの活用', '小さい順にならべる', '10 点満点のテストを 10 人に行った結果が以下のようになった。<br>「5, 5, 6, 8, 4, 3, 9, 2, 8, 7」<br>このデータの中央値を求めなさい。', '5.5 点')
    h += kata(['中央値 … 小さい順にならべたときの<b>まん中</b>の値。データが偶数個のときは、まん中の 2 つの平均'])
    s = step(1, '小さい順にならべて、5 番目と 6 番目を見る',
             tbl(['順番', '1', '2', '3', '4', '<b>5</b>', '<b>6</b>', '7', '8', '9', '10'], [['点', '2', '3', '4', '5', '<b>5</b>', '<b>6</b>', '7', '8', '8', '9']], hl=()) +
             calc([(r'(5+6)\div2=5.5', '10 人なので 5 番目と 6 番目の平均')]))
    return problem([h, s + miss(['× ならべかえずにまん中の 4 と 3 を使う → ○ 必ず小さい順にならべてから'])])


def p18():
    h = Q('大問1(8)', '方程式の解', '解を代入する',
          r'1 次方程式 \(2x+1=a\) と 2 次方程式 \(x^{2}+6x+b=0\) の解はどちらも等しく 3 を解にもつとする。このとき、\(a\)、\(b\) の値をそれぞれ求めなさい。', m('a=7,\\ b=-27'))
    s = step(1, 'どちらの式にも x＝3 を代入する', calc([
        (r'2\times3+1=a\ \to\ a=7', '1 次方程式に x＝3'),
        (r'3^{2}+6\times3+b=0', '2 次方程式に x＝3'),
        (r'9+18+b=0\ \to\ b=-27', ''),
    ]))
    return problem([h, s + miss(['× b＝27 → ○ 27＋b＝0 なので b は −27'])])


def _zig(explain=False, sc=0.7):
    k = 1.9 if explain else 1.0
    W, H = 262 * k, 196 * k
    f = Fig(W, H)
    yt, yb = 22 * k, 172 * k
    S = (82 * k, yt)

    def go(p, L, deg):  # deg：水平からの下向きの角。L の符号で左右
        return (p[0] + L * k * math.cos(rad(deg)), p[1] + abs(L) * k * math.sin(rad(deg)))
    V1 = go(S, 150, 15); V2 = go(V1, -190, 5); V3 = go(V2, 160, 14)
    L4 = (yb - V3[1]) / math.sin(rad(28)) / k
    T = go(V3, -L4, 28)
    for y in (yt, yb):
        f.line(12 * k, y, W - 22, y, '#111', 2); f.arrow(W - 40, y, W - 14, y, '#111', 1.6)
    f.poly([S, V1, V2, V3, T], '#111', 2.2 if explain else 2, 'none', close=False)
    if explain:
        OR = '#c07000'
        for V in (V1, V2, V3):
            f.line(12 * k, V[1], W - 22, V[1], '#2e7d32', 1.3, '6 4')
        f.text(W - 20, V1[1] - 6, '平行', 12, '#2e7d32')
        f.add(angmark(S, V1, (W, yt), 60, BLU, 1.8, label='15°', lsize=14, lcolor=BLU, ldist=84))
        f.add(angmark(V1, S, (0, V1[1]), 70, BLU, 1.8, label='15°', lsize=14, lcolor=BLU, ldist=96))
        f.add(angmark(V1, (0, V1[1]), V2, 150, RED, 1.8, label='① 5°', lsize=14, lcolor=RED, ldist=205))
        f.add(angmark(V2, V1, (W, V2[1]), 150, RED, 1.8, label='① 5°', lsize=14, lcolor=RED, ldist=205))
        f.add(angmark(V2, (W, V2[1]), V3, 80, OR, 1.8, label='② 14°', lsize=14, lcolor=OR, ldist=118))
        f.add(angmark(V3, V2, (0, V3[1]), 80, OR, 1.8, label='② 14°', lsize=14, lcolor=OR, ldist=118))
        f.add(angmark(V3, (0, V3[1]), T, 46, BLU, 1.8, label='28°', lsize=14, lcolor=BLU, ldist=70))
        f.add(angmark(T, V3, (W, yb), 46, BLU, 1.8, label='28°', lsize=14, lcolor=BLU, ldist=70))
        f.text(V1[0] + 26, V1[1] + 5, '20°', 13, '#111'); f.text(V3[0] + 26, V3[1] + 5, '42°', 13, '#111'); f.text(V2[0] - 16, V2[1] + 5, 'x', 15, '#111', bold=True)
    else:
        f.add(angmark(S, V1, (W, yt), 30, '#111', 1.3, label='15°', lsize=12, ldist=46))
        f.add(angmark(V1, S, V2, 34, '#111', 1.3, label='20°', lsize=12, ldist=52))
        f.add(angmark(V2, V1, V3, 30, '#111', 1.3, label='x', lsize=13, ldist=46))
        f.add(angmark(V3, V2, T, 26, '#111', 1.3, label='42°', lsize=12, ldist=44))
        f.add(angmark(T, V3, (W, yb), 28, '#111', 1.3, label='28°', lsize=12, ldist=46))
    return f.svg(sc if explain else 1.0)


def p19():
    h = Q('大問1(9)', '平行線と角', '折れ曲がる点ごとに平行線をひく', r'次の図において、\(\angle x\) の大きさを求めなさい。', '19°', fig=_zig(False), figw=62)
    h += kata(['平行線の<b>錯角は等しい</b>', '折れ線の問題は、<b>折れ曲がる点を通る平行線</b>をひいて、角を 2 つに分ける'])
    s1 = step(1, '折れ曲がる 3 つの点に平行線（緑の点線）をひく', wide(_zig(True), 150) +
              P('上からも下からも、錯角で等しい角をうつしていく。'))
    s2 = step(2, '分けた角を計算する', tbl(['場所', '考え方', '角'], [
        ['20° の角', '上側は錯角で 15°。残りが ①', m('20-15=5^{\\circ}')],
        ['42° の角', '下側は錯角で 28°。残りが ②', m('42-28=14^{\\circ}')],
        ['<b>x の角</b>', '上側は ① と錯角、下側は ② と錯角', '<b>' + m('5+14=19^{\\circ}') + '</b>']], hl=(2,), fs=10.5))
    return problem([h, s1, s2 + miss(['× 角を全部たす → ○ 平行線で分けて考える。確かめ：15＋19＋28＝62＝20＋42'])], nocol=True)


def _cone(net=False):
    if not net:
        f = Fig(200, 190)
        ap, c = (100, 14), (100, 156)
        rx, ry = 68, 15
        f.path('M%d,%d A%d,%d 0 0 0 %d,%d' % (c[0] - rx, c[1], rx, ry, c[0] + rx, c[1]), '#111', 2)
        f.path('M%d,%d A%d,%d 0 0 1 %d,%d' % (c[0] - rx, c[1], rx, ry, c[0] + rx, c[1]), '#777', 1.3, 'none', '4 3')
        f.line(ap[0], ap[1], c[0] - rx, c[1], '#111', 2); f.line(ap[0], ap[1], c[0] + rx, c[1], '#111', 2)
        f.dot(*c, r=3); f.text(c[0] - 10, c[1] + 4, 'O', 13)
        f.add(sunpo(ap, (c[0] + rx, c[1]), '3', 14, BLU, 13))
        f.line(c[0], c[1], c[0] + rx, c[1], RED, 1.8); f.text(c[0] + rx / 2, c[1] - 6, '1', 13, RED)
        return f.svg()
    f = Fig(304, 204)
    cx, cy, R = 118, 150, 120
    a1, a2 = 30, 150
    p1 = (cx + R * math.cos(rad(a1)), cy - R * math.sin(rad(a1))); p2 = (cx + R * math.cos(rad(a2)), cy - R * math.sin(rad(a2)))
    f.path('M%.1f,%.1f L%.1f,%.1f A%d,%d 0 0 0 %.1f,%.1f Z' % (cx, cy, p1[0], p1[1], R, R, p2[0], p2[1]), '#111', 2, '#fff6b3')
    f.path('M%.1f,%.1f A%d,%d 0 0 0 %.1f,%.1f' % (p1[0], p1[1], R, R, p2[0], p2[1]), RED, 3)
    r = R / 3
    f.circle(256, 140, r, '#111', 2, '#d6ecff'); f.path('M%.1f,%.1f A%.1f,%.1f 0 1 0 %.1f,%.1f A%.1f,%.1f 0 1 0 %.1f,%.1f' % (256 - r, 140, r, r, 256 + r, 140, r, r, 256 - r, 140), RED, 3)
    f.dot(256, 140, 2.5); f.line(256, 140, 256 + r, 140, '#111', 1.4); f.text(256 + r / 2, 132, '1', 12)
    f.add(sunpo((cx, cy), p1, '3', -12, BLU, 13))
    f.add(angmark((cx, cy), p1, p2, 24, '#333', 1.3, label='120°', lsize=11, ldist=40))
    f.text(cx, 22, '弧の長さ＝底面の円周 2π', 12, RED, bold=True)
    f.text(cx, cy + 22, '側面（おうぎ形）', 12); f.text(256, 140 + r + 14, '底面', 12)
    return f.svg()


def p110():
    h = Q('大問1(10)', '円すいの表面積', '底面積 ＋ 側面積', '次の図のように、底面の円の中心が O である円すいがある。この円すいの表面積を求めなさい。', m('4\\pi'), fig=_cone(False), figw=40)
    h += kata(['表面積＝<b>底面積＋側面積</b>', '側面を開くと<b>おうぎ形</b>（半径＝母線の長さ、弧の長さ＝底面の円周）',
               r'おうぎ形の面積＝\(\dfrac{1}{2}\times\text{弧の長さ}\times\text{半径}\)'])
    s1 = step(1, '展開図をかいて、底面積を求める', calc([(r'\pi\times1^{2}=\pi', '底面の円（半径 1）')]) + P('底面の円周は ' + m(r'2\pi\times1=2\pi') + '。これが側面のおうぎ形の弧の長さになる。'), _cone(True), 62)
    s2 = step(2, '側面積を求めてたす', calc([
        (r'\dfrac{1}{2}\times2\pi\times3=3\pi', '½×弧の長さ×半径（母線 3）'),
        (r'\pi+3\pi=4\pi', '底面積＋側面積'),
    ]) + P(r'別の方法：中心角は \(360\times\dfrac{1}{3}=120^{\circ}\)。\(\pi\times3^{2}\times\dfrac{120}{360}=3\pi\)。', 'g'))
    return problem([h, s1, s2 + miss(['× 側面積 3π だけ答える → ○ 表面積は底面もふくむ', '× 3 を高さとして使う → ○ 3 は母線（ななめの長さ）'])])


# ====================== 大問2 ======================
Q2 = (r'\(f(x)=x^{2}+x\) について、この式の \(x\) を 2 に置き換えると、\(f(2)=2^{2}+2=6\)、\(x\) を ☆ に置き換えると、\(f(☆)=☆^{2}+☆\) となる。')
FBOX = kata([r'\(f(□)=□^{2}+□\)　…　( ) の中のものを、<b>そのまま 2 か所の □ に入れる</b>'])


def p21():
    h = Q('大問2(1)', '式の値', '( ) の中の数を入れる', Q2 + r'<br>(1) \(f(5)\) の値を求めなさい。', '30', daimon=D2)
    h += FBOX
    s = step(1, 'x を 5 に置き換える', calc([(r'f(5)=5^{2}+5=25+5=30', '')]))
    return problem([h, s + miss([r'× \(5^{2}=10\) → ○ 5×5＝25'])])


def p22():
    h = Q('大問2(2)', '式の展開', 'f(x) をまるごと □ に入れる', Q2 + r'<br>(2) \(f(f(x))\) を計算しなさい。', m('x^{4}+2x^{3}+2x^{2}+x'))
    h += first(r'\(f(f(x))\) は、外側の \(f\) の ( ) の中に \(f(x)=x^{2}+x\) が入っている形。', r'□ に \(x^{2}+x\) をまるごと入れる。')
    s1 = step(1, '□ に x²＋x を入れる', calc([(r'f(f(x))=(x^{2}+x)^{2}+(x^{2}+x)', r'\(f(□)=□^{2}+□\)')]))
    s2 = step(2, '展開してまとめる', calc([
        (r'(x^{2}+x)^{2}=x^{4}+2x^{3}+x^{2}', r'\((a+b)^2=a^2+2ab+b^2\)。\(2\times x^2\times x=2x^3\)'),
        (r'x^{4}+2x^{3}+x^{2}+x^{2}+x', '後ろの \\(x^2+x\\) をたす'),
        (r'=x^{4}+2x^{3}+2x^{2}+x', 'x² の項をまとめる'),
    ], 'sm'))
    return problem([h, s1, s2 + miss([r'× \((x^{2}+x)^{2}=x^{4}+x^{2}\) → ○ まん中の \(2x^{3}\) を忘れない'])])


def p23():
    h = Q('大問2(3)', '2次方程式', 'f(x) を 1 つの文字 t とおく', Q2 + r'<br>(3) \(f(f(x))-4f(x)+2=0\) を満たす \(x\) をすべて求めなさい。', m(r'x=-2,\ 1,\ \dfrac{-1\pm\sqrt{5}}{2}'))
    h += first(r'(2) の 4 次式のままでは解けない。', r'\(f(x)=t\) とおくと \(f(f(x))=f(t)=t^{2}+t\)。t の 2 次方程式になる。')
    s1 = step(1, 't の方程式を解く', calc([
        (r'(t^{2}+t)-4t+2=0', ''),
        (r't^{2}-3t+2=0\ \to\ (t-1)(t-2)=0', ''),
        (r't=1,\ 2', ''),
    ]))
    s2 = step(2, 't を x²＋x にもどして x を求める', tbl(['t の値', 'x の方程式', '解'], [
        [m('t=1'), m('x^{2}+x-1=0'), '解の公式：' + m(r'x=\dfrac{-1\pm\sqrt{1+4}}{2}=\dfrac{-1\pm\sqrt{5}}{2}')],
        [m('t=2'), m(r'x^{2}+x-2=0\ \to\ (x+2)(x-1)=0'), m('x=-2,\\ 1')]], fs=10.5) +
        P(r'解の公式：\(ax^{2}+bx+c=0\) の解は \(x=\dfrac{-b\pm\sqrt{b^{2}-4ac}}{2a}\)。ここでは \(a=1,\ b=1,\ c=-1\)。', 'g'))
    return problem([h, s1, s2 + miss(['× t＝1, 2 を答える → ○ 求めるのは x。t を x²＋x にもどす', '× 解が 2 つだけ → ○ 2 つの方程式から 2 つずつ、合わせて 4 つ'])])


# ====================== 大問3 ======================
Q3 = '1, 2, 3, 4, 5 の 5 枚のカードから 2 枚を引くとき、次の問いに答えなさい。'
PAIRS = [(a, b) for a in range(1, 6) for b in range(a + 1, 6)]


def pairtable(cond=None, show='pair'):
    rows = []
    for a in range(1, 5):
        r = ['<b>%d</b>' % a]
        for b in range(2, 6):
            if b <= a: r.append(''); continue
            v = '%d と %d' % (a, b) if show == 'pair' else '%d' % (a + b)
            ok = cond and cond(a, b)
            r.append('<span style="background:#fff6b3;color:#c00000;font-weight:bold;padding:0 1.5mm">%s</span>' % v if ok else v)
        rows.append(r)
    return tbl(['小さい方＼大きい方', '2', '3', '4', '5'], rows, fs=11)


def p31():
    h = Q('大問3(1)', '場合の数', '小さい順に書き出す', Q3 + '<br>(1) 引いた 2 枚のカードの組み合わせは、全部で何通りあるか求めなさい。', '10 通り', daimon=D3)
    h += first('「1 と 2」と「2 と 1」は同じ組み合わせ。', '小さい数を先に書くと決めて、もれなく書き出す。')
    s = step(1, '表に書き出して数える', pairtable() + calc([(r'4+3+2+1=10\ (\text{通り})', '1 段目から 4・3・2・1 個')]))
    return problem([h, s + miss(['× 5×4＝20 通り → ○ それは順番を区別した数。組み合わせは半分の 10'])])


def p32():
    even = lambda a, b: a % 2 == 0 or b % 2 == 0
    h = Q('大問3(2)', '確率', '「ふくまれない」方を数えてひく', Q3 + '<br>(2) 引いた 2 枚のカードの中に、偶数のカードが含まれている確率を求めなさい。', m(r'\dfrac{7}{10}'))
    h += kata(['（ふくまれる場合の数）＝（全部）−（1 枚もふくまれない場合の数）'])
    s1 = step(1, '偶数（2・4）がふくまれる組に色をつける', pairtable(even) + P('色のついた組は <b>7 通り</b>。'))
    s2 = step(2, '確率を求める', calc([(r'\dfrac{7}{10}', '全部で 10 通り')]) +
              P('別の数え方：偶数がない＝2 枚とも奇数（1・3・5 から 2 枚）＝「1 と 3」「1 と 5」「3 と 5」の 3 通り。10−3＝7。', 'g'))
    return problem([h, s1, s2 + miss(['× 「2 と 4」（両方偶数）を 2 回数える・数えない → ○ 1 通りとして数える'])])


def p33():
    ok = lambda a, b: (a + b) % 2 == 0 or (a + b) % 3 == 0
    assert sum(ok(a, b) for a, b in PAIRS) == 6
    h = Q('大問3(3)', '確率', '和の表をつくる', Q3 + '<br>(3) 引いた 2 枚のカードの和が、偶数または 3 の倍数になる確率を求めなさい。', m(r'\dfrac{3}{5}'))
    s1 = step(1, '10 通りの和を表にする', pairtable(ok, 'sum') + P('色のマス＝和が偶数（4・6・8）か 3 の倍数（3・6・9）。'))
    s2 = step(2, '数えて確率にする', tbl(['', '和', '通り'], [['偶数', '4, 6, 6, 8', '4'], ['3 の倍数', '3, 6, 6, 9', '4'], ['両方（6）', '6, 6', '2（重なり）']]) + calc([
        (r'4+4-2=6\ (\text{通り})', '重なりを 1 回ひく'),
        (r'\dfrac{6}{10}=\dfrac{3}{5}', '約分'),
    ]))
    return problem([h, s1, s2 + miss([r'× 4＋4＝8 通りで \(\dfrac{4}{5}\) → ○ 和が 6 の 2 通りは両方に入っている。2 回数えない'])])


# ====================== 大問4 ======================
Q4 = (r'右の図のように、2 つの放物線 \(y=x^{2}\) と \(y=-x^{2}\) 上に 4 点 A、B、C、D を取り、四角形を作る。ただし、点 A は \(x\) 座標、\(y\) 座標ともに正の数であり、'
      r'点 A と \(x\) 軸対称な点を B、\(y\) 軸対称な点を C、原点対称な点を D とする。')


def _g4(t=1.5, lab=None, sq=False):
    xr, yr = (2.3, 2.7) if sq else (3.1, 5.2)
    cm = math.sqrt(yr) - 0.03
    pl = Plane(205, 235, -xr, xr, -yr, yr, pad=12, ticks=False)
    pl.curve(lambda x: x * x, -cm, cm); pl.curve(lambda x: -x * x, -cm, cm)
    A, B, C, D = (t, t * t), (t, -t * t), (-t, t * t), (-t, -t * t)
    if lab:
        pl.add(poly([(pl.X(p[0]), pl.Y(p[1])) for p in (A, B, D, C)], '#fff6b3', 'none', 0, 0.6))
    pl.add(poly([(pl.X(p[0]), pl.Y(p[1])) for p in (A, B, D, C)], 'none', '#111', 1.8))
    for p, n, dx, dy in ((A, 'A', 11, -4), (B, 'B', 11, 6), (C, 'C', -11, -4), (D, 'D', -11, 6)):
        pl.pt(p, n, dx=dx, dy=dy, size=13)
    pl.lab((0, 0), 'O', dx=-9, dy=12, size=12)
    if lab:
        pl.add(sunpo((pl.X(-t), pl.Y(t * t)), (pl.X(t), pl.Y(t * t)), lab[0], 13, BLU, 12))
        pl.add(sunpo((pl.X(t), pl.Y(t * t)), (pl.X(t), pl.Y(-t * t)), lab[1], 26, RED, 12))
    return pl.svg()


def p41():
    h = Q('大問4(1)', '関数 y＝ax²', '対称な点の座標', Q4 + r'<br>(1) 点 A の \(x\) 座標が 2 のとき、四角形 ABDC の 4 辺の長さの和を求めなさい。', '24', fig=_g4(1.5), figw=42, daimon=D4)
    h += kata(['x 軸について対称 → <b>y 座標の符号</b>が変わる', 'y 軸について対称 → <b>x 座標の符号</b>が変わる', '原点について対称 → <b>両方の符号</b>が変わる'])
    s1 = step(1, '4 点の座標を求める', calc([(r'y=2^{2}=4', r'A は \(y=x^2\) の上')]) +
              tbl(['点', 'A', 'B（x 軸対称）', 'C（y 軸対称）', 'D（原点対称）'], [['座標', '(2, 4)', '(2, −4)', '(−2, 4)', '(−2, −4)']], fs=10.5), _g4(2, ('4', '8')), 42)
    s2 = step(2, '長方形のまわりの長さ', P('四角形 ABDC は、横 2−(−2)＝<b>4</b>、たて 4−(−4)＝<b>8</b> の長方形。') + calc([(r'(4+8)\times2=24', '（横＋たて）×2')]))
    return problem([h, s1, s2 + miss(['× 横 2、たて 4 として 12 → ○ 辺は A から C、A から B まで。2 倍の長さ'])])


def p42():
    h = Q('大問4(2)', '関数と図形', '横の長さ＝たての長さ', Q4 + '<br>(2) 四角形 ABDC が正方形となるとき、点 A の座標を答えなさい。', m('(1,\\ 1)'))
    h += first(r'A の \(x\) 座標がわからない。', r'A の \(x\) 座標を \(t\) とおいて、横とたての長さを \(t\) で表す。')
    s1 = step(1, 'A(t, t²) として辺の長さを表す', tbl(['', '式', '長さ'], [['横 AC', m('t-(-t)'), m('2t')], ['たて AB', m('t^{2}-(-t^{2})'), m('2t^{2}')]]), _g4(1, ('2t', '2t²'), True), 42)
    s2 = step(2, '横＝たて の方程式を解く', calc([
        (r'2t^{2}=2t', '正方形は 4 辺が等しい'),
        (r't^{2}-t=0\ \to\ t(t-1)=0', '2 でわって左へ'),
        (r't=0,\ 1', 't は正の数なので t＝1'),
    ]) + P('A の座標は <span class="r">(1, 1)</span>。'))
    return problem([h, s1, s2 + miss([r'× 両辺を \(t\) でわって終わりにする → ○ この問題は \(t>0\) なのでわってもよいが、\(t=0\) が合わない理由を確かめる'])])


def p43():
    h = Q('大問4(3)', '2次方程式の利用', '差が 2 → 大きい場合と小さい場合',
          Q4 + r'<br>(3) (2) で求めた正方形と四角形 ABDC における 4 辺の長さの和を比較したとき、その差が 2 となった。このとき、点 A の \(x\) 座標をすべて求めなさい。',
          m(r'\dfrac{-1+\sqrt{7}}{2},\ \dfrac{-1+\sqrt{11}}{2}'))
    s1 = step(1, '2 つの「4 辺の長さの和」を表す', tbl(['', '4 辺の長さの和'], [
        ['(2) の正方形（1 辺 2）', m('2\\times4=8')], ['四角形 ABDC（A の x 座標 t）', m('(2t+2t^{2})\\times2=4t^{2}+4t')]]) +
        P('差が 2 → 四角形 ABDC の和は <b>8＋2＝10</b> か <b>8−2＝6</b>。'))
    s2 = step(2, 'それぞれの方程式を解の公式で解く', tbl(['和', '方程式', '解（t は正の数）'], [
        ['10', m(r'4t^{2}+4t=10\ \to\ 2t^{2}+2t-5=0'), m(r't=\dfrac{-2\pm\sqrt{4+40}}{4}=\dfrac{-2\pm2\sqrt{11}}{4}') + ' → <b>' + m(r'\dfrac{-1+\sqrt{11}}{2}') + '</b>'],
        ['6', m(r'4t^{2}+4t=6\ \to\ 2t^{2}+2t-3=0'), m(r't=\dfrac{-2\pm\sqrt{4+24}}{4}=\dfrac{-2\pm2\sqrt{7}}{4}') + ' → <b>' + m(r'\dfrac{-1+\sqrt{7}}{2}') + '</b>']], fs=10) +
        P(r'\(\sqrt{44}=2\sqrt{11}\)、\(\sqrt{28}=2\sqrt{7}\)。分子と分母を 2 で約分する。− の方は負の数になるので合わない。', 'g'))
    return problem([h, s1, s2 + miss(['× 和が 10 の場合だけ考える → ○ 「差が 2」は大きい場合も小さい場合もある', r'× \(\dfrac{-1-\sqrt{7}}{2}\) も答える → ○ A の x 座標は正の数'])], nocol=True)


# ====================== 大問5 ======================
Q5 = '右の図のように、三角形 ABC がある。辺 AB の中点を D、辺 AC 上に点 E、辺 BE と辺 CD の交点を F、直線 AF と辺 BC の交点を G としたとき、AF：FG は 3：1 であった。'


def _t5(mode=0):
    g = G(-0.8, 6.8, -0.9, 7.6, 205, pad=6)
    A, B, C = (4, 7), (0, 0), (6, 0)
    D, Gp, F = (2, 3.5), (4, 0), (4, 1.75)
    E = (4 + 4 / 3, 7 - 14 / 3); H = (2 - 2 / 3, 3.5 - 3.5 / 3)
    s = ''
    if mode == 1:
        s += poly([g(A), g(H), g(Gp)], '#fff6b3', 'none', 0)
    if mode == 2:
        s += poly([g(B), g(C), g(D)], '#d6ecff', 'none', 0)
    if mode == 3:
        s += poly([g(A), g(B), g(Gp)], '#fff6b3', 'none', 0) + poly([g(B), g(F), g(Gp)], '#ffb3b3', 'none', 0)
    s += poly([g(A), g(B), g(C)], 'none', '#000', 1.8)
    s += line(g(A), g(Gp), '#000', 1.4) + line(g(C), g(D), '#000', 1.4) + line(g(B), g(E), '#000', 1.4)
    if mode in (1, 2):
        s += line(g(Gp), g(H), RED, 2.2, '5 3') + text((g(H)[0] - 10, g(H)[1] - 2), 'H', 13, RED) + dot(g(H), 3, RED)
    if mode == 1:
        s += line(g(D), g(F), RED, 2.2)
        s += sunpo(g(F), g(A), '③', 14, BLU, 12) + sunpo(g(Gp), g(F), '①', 14, BLU, 12)
    if mode == 2:
        s += sunpo(g(D), g(A), '3', 27, BLU, 12) + sunpo(g(H), g(D), '1', 27, RED, 12) + sunpo(g(B), g(H), '2', 27, RED, 12)
    if mode == 3:
        s += sunpo(g(B), g(Gp), '②', -14, BLU, 12) + sunpo(g(Gp), g(C), '①', -14, BLU, 12)
        s += sunpo(g(F), g(A), '③', 14, BLU, 12) + sunpo(g(Gp), g(F), '①', 14, BLU, 12)
    for p, n, dx, dy in ((A, 'A', 0, -9), (B, 'B', -9, 8), (C, 'C', 9, 8), (D, 'D', -10, -4), (E, 'E', 10, -3), (F, 'F', -9, -9), (Gp, 'G', 0, 13)):
        s += text((g(p)[0] + dx, g(p)[1] + dy), n, 13)
    return g.svg(s)


HEI = kata(['三角形の 1 辺に<b>平行な線</b>をひくと、ほかの 2 辺を<b>同じ比</b>に分ける（平行線と線分の比）'])


def p51():
    h = Q('大問5(1)', '平行線と線分の比', '△AHG の中の平行線', Q5 + '<br>(1) 点 G を通り辺 CD に平行な直線と辺 AB の交点を H としたとき、AD：DH を最も簡単な整数の比で答えなさい。', '3：1', fig=_t5(0), figw=44, daimon=D5)
    h += HEI
    s = step(1, '△AHG で DF∥HG を使う',
             P('F は CD の上の点。GH∥CD なので、<b>DF∥HG</b>。') + P('△AHG（黄色）で、DF は辺 HG に平行。') + calc([(r'\text{AD}:\text{DH}=\text{AF}:\text{FG}=3:1', '2 辺を同じ比に分ける')]), _t5(1), 48)
    return problem([h, s + miss(['× AD：AH＝3：1 → ○ AF：FG に対応するのは AD：DH'])])


def p52():
    h = Q('大問5(2)', '平行線と線分の比', '△BCD の中の平行線', Q5 + '<br>(2) BG：GC を最も簡単な整数の比で答えなさい。', '2：1')
    h += HEI
    s1 = step(1, 'AB の上の長さを数でそろえる',
              P('(1) より AD＝3、DH＝1 とおく。') + P('D は AB の中点なので DB＝AD＝3。→ BH＝3−1＝<span class="r">2</span>。'), _t5(2), 48)
    s2 = step(2, '△BCD で HG∥DC を使う', P('△BCD（青）で、HG は辺 DC に平行。') + calc([(r'\text{BG}:\text{GC}=\text{BH}:\text{HD}=2:1', '')]))
    return problem([h, s1, s2 + miss(['× BH を 3 のままにする → ○ BH は DB（3）から DH（1）をひいた 2'])])


def p53():
    h = Q('大問5(3)', '面積の比', '高さが同じ三角形は、底辺の比＝面積の比', Q5 + '<br>(3) △ABC の面積を 10 とする。このとき、△BFG の面積を求めなさい。', m(r'\dfrac{5}{3}'))
    h += kata(['<b>高さが同じ三角形の面積の比＝底辺の比</b>'])
    s1 = step(1, '△ABG を求める（底辺 BC の上で考える）',
              P('△ABG と △ABC は、頂点 A が同じで高さが等しい。BG は BC の ' + m(r'\dfrac{2}{3}') + '。') + calc([(r'\triangle\text{ABG}=10\times\dfrac{2}{3}=\dfrac{20}{3}', '')], 'sm'), _t5(3), 48)
    s2 = step(2, '△BFG を求める（底辺 AG の上で考える）',
              P('△BFG と △ABG は、頂点 B が同じで高さが等しい。FG は AG の ' + m(r'\dfrac{1}{4}') + '（AF：FG＝3：1）。') + calc([(r'\triangle\text{BFG}=\dfrac{20}{3}\times\dfrac{1}{4}=\dfrac{5}{3}', '4 で約分')], 'sm'))
    return problem([h, s1, s2 + miss([r'× FG を AG の \(\dfrac13\) とする → ○ AG 全体は 3＋1＝4。FG はその 4 分の 1'])])


# ====================== 大問6 ======================
Q6 = '一辺の長さが 1 である立方体 ABCD−EFGH がある。この立方体の内部で各面と 1 点で接している球があり、その接点を頂点とする立体 P が球の内部にある。'


def _cube6(mode=0):
    f = Fig(235, 215)
    a, dx, dy = 118, 52, -42
    x0, y0 = 26, 202
    E, F, B, A = (x0, y0), (x0 + a, y0), (x0 + a, y0 - a), (x0, y0 - a)
    H, Gp, C, D = [(p[0] + dx, p[1] + dy) for p in (E, F, B, A)]
    cen = lambda *ps: (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps))
    T, U = cen(A, B, C, D), cen(E, F, Gp, H)
    Fr, Bk, Lf, Rt = cen(A, B, F, E), cen(D, C, Gp, H), cen(A, D, H, E), cen(B, C, Gp, F)
    O = cen(A, Gp)
    if mode == 0:
        f.circle(O[0], O[1], a / 2 + 9, '#111', 1.6, 'none')
    if mode == 2:
        f.poly([Fr, Rt, Bk, Lf], 'none', 0, '#fff6b3')
    f.poly([E, F, B, A], '#111', 2); f.poly([F, Gp, C, B], '#111', 2); f.poly([A, B, C, D], '#111', 2)
    for p, q in ((E, H), (H, Gp), (H, D)):
        f.line(*p, *q, '#777', 1.2, '4 3')
    if mode >= 1:
        for p in (Fr, Rt, Bk, Lf):
            f.line(*T, *p, RED, 1.8); f.line(*U, *p, RED, 1.8)
        f.poly([Fr, Rt, Bk, Lf], BLU if mode == 2 else RED, 2 if mode == 2 else 1.8)
        for p in (T, U, Fr, Bk, Lf, Rt):
            f.dot(*p, r=3, c=RED)
        if mode == 2:
            f.line(*T, *U, '#2e7d32', 1.6, '4 3'); f.dot(*O, r=2.5, c='#2e7d32')
    for p, n, ddx, ddy in ((A, 'A', -10, -2), (B, 'B', 10, 10), (C, 'C', 10, -4), (D, 'D', -4, -10), (E, 'E', -10, 6), (F, 'F', 4, 12), (Gp, 'G', 10, 2), (H, 'H', 9, 11)):
        f.text(p[0] + ddx, p[1] + ddy, n, 13)
    return f.svg()


def _sec6():
    f = Fig(170, 175)
    x0, y0, a = 30, 22, 120
    f.poly([(x0, y0), (x0 + a, y0), (x0 + a, y0 + a), (x0, y0 + a)], '#111', 2)
    c = (x0 + a / 2, y0 + a / 2)
    f.circle(c[0], c[1], a / 2, RED, 2, '#fff6b3')
    f.dot(*c, r=3); f.line(c[0], c[1], x0 + a, c[1], BLU, 2.2)
    f.text(c[0] + a / 4, c[1] - 7, '半径', 12, BLU)
    f.add(sunpo((x0 + a, y0 + a), (x0, y0 + a), '1', 14, '#333', 13))
    return f.svg()


def _top6():
    f = Fig(180, 180)
    x0, y0, a = 30, 24, 120
    f.poly([(x0, y0), (x0 + a, y0), (x0 + a, y0 + a), (x0, y0 + a)], '#111', 1.6)
    pts = [(x0 + a / 2, y0), (x0 + a, y0 + a / 2), (x0 + a / 2, y0 + a), (x0, y0 + a / 2)]
    f.poly(pts, BLU, 2.2, '#fff6b3')
    f.line(*pts[0], *pts[2], RED, 1.8, '5 3'); f.line(*pts[3], *pts[1], RED, 1.8, '5 3')
    for p in pts: f.dot(*p, r=3, c=RED)
    f.text(x0 + a / 2 + 12, y0 + a / 2 - 26, '1', 13, RED); f.text(x0 + a / 2 - 26, y0 + a / 2 - 7, '1', 13, RED)
    f.add(sunpo((x0 + a, y0 + a), (x0, y0 + a), '1', 14, '#333', 13))
    f.text(x0 + a / 2, 14, '真上から見た図', 12)
    return f.svg()


def p61():
    h = Q('大問6(1)', '球', '直径＝立方体の 1 辺', Q6 + '<br>(1) 球の半径を求めなさい。', m(r'\dfrac{1}{2}'), fig=_cube6(0), figw=44, daimon=D6)
    s = step(1, 'まん中で切った図で考える',
             P('球は向かい合う 2 つの面の両方にふれている。→ 球の<b>直径</b>＝面と面の間の長さ＝立方体の 1 辺＝1。') + calc([(r'\text{半径}=\dfrac{1}{2}', '直径 1 の半分')]), _sec6(), 38)
    return problem([h, s + miss(['× 半径 1 → ○ 1 は直径。半径はその半分'])])


def p62():
    h = Q('大問6(2)', '球の体積', '公式に入れる', Q6 + '<br>(2) 球の体積を求めなさい。', m(r'\dfrac{1}{6}\pi'))
    h += kata([r'半径 \(r\) の球の体積＝\(\dfrac{4}{3}\pi r^{3}\)'])
    s = step(1, 'r＝½ を入れる', calc([
        (r'\dfrac{4}{3}\pi\times\left(\dfrac{1}{2}\right)^{3}=\dfrac{4}{3}\pi\times\dfrac{1}{8}', '½ を 3 回かけると ⅛'),
        (r'=\dfrac{4}{24}\pi=\dfrac{1}{6}\pi', '4 で約分'),
    ]))
    return problem([h, s + miss([r'× \(\left(\dfrac12\right)^{3}=\dfrac{3}{2}\) や \(\dfrac16\) → ○ \(\dfrac12\times\dfrac12\times\dfrac12=\dfrac18\)', r'× 表面積の公式 \(4\pi r^{2}\) を使う → ○ 体積は \(\dfrac43\pi r^{3}\)'])])


def p63():
    h = Q('大問6(3)', '角すいの体積', '上下 2 つの四角すいに分ける', Q6 + '<br>(3) 立体 P の体積を求めなさい。', m(r'\dfrac{1}{6}'))
    h += first('球が面にふれる点＝それぞれの面のまん中（6 つ）。', '6 つの点を結ぶと、四角すいを上下に 2 つ合わせた形（正八面体）になる。')
    s1 = step(1, '立体 P の形をつかむ',
              P('まん中の高さにある 4 点（前・右・後ろ・左の面のまん中）で正方形（青）ができる。') + P('その上に上の面のまん中、下に下の面のまん中 → 四角すいが 2 つ。高さはどちらも ' + m(r'\dfrac{1}{2}') + '。'), _cube6(2), 46)
    s2 = step(2, 'まん中の正方形の面積', P('対角線の長さがどちらも 1 の正方形（ひし形の面積の公式を使う）。') + calc([(r'\dfrac{1}{2}\times1\times1=\dfrac{1}{2}', '½×対角線×対角線')]), _top6(), 36)
    s3 = step(3, '四角すい 2 つ分の体積', calc([
        (r'\dfrac{1}{3}\times\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{12}', '1 つ分：⅓×底面積×高さ'),
        (r'\dfrac{1}{12}\times2=\dfrac{1}{6}', '上下 2 つ'),
    ]))
    return problem([h, s1, s2, s3 + miss(['× 底面の正方形の面積を 1 とする → ○ 立方体の面より小さい。対角線が 1 なので面積は ½'])], nocol=True)


PROBS = [p11(), p12(), p13(), p14(), p15(), p16(), p17(), p18(), p19(), p110(),
         p21(), p22(), p23(), p31(), p32(), p33(), p41(), p42(), p43(), p51(), p52(), p53(), p61(), p62(), p63()]
