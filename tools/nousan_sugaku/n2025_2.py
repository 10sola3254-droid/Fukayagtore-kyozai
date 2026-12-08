# -*- coding: utf-8 -*-
"""東京農業大学第三高校 2025年度 第2回 数学 くわしい解説"""
from nl import *

TITLE = '東京農業大学第三高校 2025年度 第2回 数学 くわしい解説'
COVER = ''
D1 = '大問1　計算（小問集合）'
D2 = '大問2　小問集合（式の値・2次方程式・確率・円・資料）'
D3 = '大問3　関数 y＝ax² と面積'
D4 = '大問4　三角柱と最短の長さ'


# ====================== 大問1 ======================
def p11():
    h = Q('大問1(1)', '正負の数', '累乗 → かけ算 → たし算・ひき算',
          r'\(6^{2}-4^{2}+8\times(-2)^{2}\) を計算せよ。', m('52') + '（⑤）', daimon=D1,
          cho=['-42', '-12', '4', '32', '52', '84', '102', '112'])
    h += junban(['2 乗を計算する', 'かけ算をする', '左から順にたし算・ひき算'])
    s = step(1, '2 乗 → かけ算 → たし算・ひき算', calc([
        (r'6^2-4^2+8\times(-2)^2', ''),
        (r'=36-16+8\times4', '6×6、4×4、(−2)×(−2)＝4'),
        (r'=36-16+32=52', ''),
    ]))
    return problem([h, s + miss([r'× \(8\times(-2)^2=(8\times(-2))^2=256\) → ○ 2 乗は (−2) だけ'])], pack=True)


def p12():
    h = Q('大問1(2)', '平方根', '4 回かけて展開する',
          r'\((\sqrt{3}+\sqrt{2})^{2}-(\sqrt{3}-2\sqrt{2})(\sqrt{3}+\sqrt{2})\) を計算せよ。', m(r'6+3\sqrt6') + '（⑦）',
          cho=[r'-5+\sqrt6', r'-3+\sqrt6', r'-1+\sqrt6', r'4+\sqrt6', r'6+2\sqrt6', r'2+3\sqrt6', r'6+3\sqrt6', r'6+4\sqrt6'])
    h += junban(['( )² を 4 回かけて展開する', '( )( ) を 4 回かけて展開し、( ) をつけたままにする', '− のうしろの ( ) をはずして（符号が全部かわる）まとめる'])
    s1 = step(1, r'\((\sqrt3+\sqrt2)^2\)', calc([
        (r'=\sqrt3\times\sqrt3+\sqrt3\times\sqrt2+\sqrt2\times\sqrt3+\sqrt2\times\sqrt2', '①②③④'),
        (r'=3+\sqrt6+\sqrt6+2=5+2\sqrt6', ''),
    ]))
    s2 = step(2, r'\((\sqrt3-2\sqrt2)(\sqrt3+\sqrt2)\)', calc([
        (r'=\sqrt3\times\sqrt3+\sqrt3\times\sqrt2-2\sqrt2\times\sqrt3-2\sqrt2\times\sqrt2', '①②③④'),
        (r'=3+\sqrt6-2\sqrt6-4=-1-\sqrt6', '2√2×√2＝2×2＝4'),
    ]))
    s3 = step(3, 'ひく', calc([
        (r'(5+2\sqrt6)-(-1-\sqrt6)', ''),
        (r'=5+2\sqrt6+1+\sqrt6=6+3\sqrt6', '− のうしろは符号がかわる'),
    ]))
    return problem([h, s1, s2, s3 + miss([r'× \(-(-1-\sqrt6)=+1-\sqrt6\) → ○ ( ) の中の全部の符号をかえる'])])


def p13():
    h = Q('大問1(3)', '式の計算', '累乗をふくむ乗除',
          r'\((2bx)^{3}\div\left(\dfrac{12xy^{2}}{a^{2}b}\right)^{2}\times\left(\dfrac{3y}{ab}\right)^{4}\) を計算せよ。', m(r'\dfrac92bx') + '（①）',
          cho=[r'\frac92bx', r'\frac92abx', r'\frac{9by}{2x}', r'\frac{9ab}{2x}', r'\frac94bx', r'\frac94abx', r'\frac{9by}{4x}', r'\frac{9ab}{4x}'])
    h += junban(['3 つの ( ) の累乗を計算する', '÷ はひっくり返して ×', '数と文字を別々に約分する'])
    s1 = step(1, '累乗を計算する', calc([
        (r'(2bx)^3=8b^3x^3', '2×2×2＝8'),
        (r'\left(\dfrac{12xy^2}{a^2b}\right)^2=\dfrac{144x^2y^4}{a^4b^2}', '12×12＝144'),
        (r'\left(\dfrac{3y}{ab}\right)^4=\dfrac{81y^4}{a^4b^4}', '3×3×3×3＝81'),
    ]))
    s2 = step(2, '1 本の分数にして約分', calc([
        (r'8b^3x^3\times\dfrac{a^4b^2}{144x^2y^4}\times\dfrac{81y^4}{a^4b^4}', 'ひっくり返して ×'),
        (r'\text{数：}\dfrac{8\times81}{144}=\dfrac{648}{144}=\dfrac92', '72 で約分'),
        (r'\text{文字：}\dfrac{b^3x^3a^4b^2y^4}{x^2y^4a^4b^4}=bx', 'a⁴、y⁴ は消える。b は 5−4＝1、x は 3−2＝1'),
        (r'\text{答え：}\dfrac92bx', ''),
    ]))
    return problem([h, s1, s2 + miss([r'× \(\left(\dfrac{3y}{ab}\right)^4\) の分母を \(ab^4\) とする → ○ a も 4 乗して \(a^4b^4\)'])])


def p14():
    h = Q('大問1(4)', '式の計算', '分数の式と整数の項',
          r'\(\dfrac{4a-5b}{3}-\dfrac{a+3b}{2}+3b\) を計算せよ。', m(r'\dfrac{5a-b}{6}') + '（⑥）',
          cho=[r'\frac{5a+17b}{6}', r'\frac{5a+19b}{6}', r'\frac{5a+b}{6}', r'\frac{5a-16b}{6}', r'\frac{5a-19b}{6}', r'\frac{5a-b}{6}', r'\frac{11a+17b}{6}', r'\frac{3a-5b}{6}'])
    h += junban([r'\(3b\) は分母を 1 にして \(\dfrac{3b}{1}\)', '分母 3・2・1 を 6 にそろえる', '分子のかっこを分配法則ではずしてまとめる'])
    s1 = step(1, '分母を 1 にして、6 に通分', calc([
        (r'\dfrac{4a-5b}{3}-\dfrac{a+3b}{2}+\dfrac{3b}{1}', '3b は分母を 1 にする'),
        (r'=\dfrac{2(4a-5b)}{6}-\dfrac{3(a+3b)}{6}+\dfrac{18b}{6}', '×2、×3、×6'),
        (r'=\dfrac{2(4a-5b)-3(a+3b)+18b}{6}', ''),
    ]))
    s2 = step(2, '分子のかっこをはずす（分配法則）', bunpai(
        [('2', 'c1'), ('(', ''), ('4a', 't1'), ('−5b', 't1'), (')', ''), ('−3', 'c2'), ('(', ''), ('a', 't2'), ('+3b', 't2'), (')', ''), ('+18b', '')]) + calc([
        (r'=\dfrac{8a-10b-3a-9b+18b}{6}', ''),
        (r'=\dfrac{5a-b}{6}', 'a：8−3＝5、b：−10−9＋18＝−1'),
    ]))
    return problem([h, s1, s2 + miss([r'× 3b を通分せずに分子に 3b と書く → ○ 分母を 1 にして 6 倍し 18b'])])


def p15():
    h = Q('大問1(5)', '連立方程式', 'かっこ・小数をふくむ連立方程式',
          r'連立方程式 \(\begin{cases}3(x-1)=2(y-1)\\x+0.4y=0.2\end{cases}\) を解け。', m(r'x=\dfrac14,\ y=-\dfrac18') + '（④）',
          cho=[r'x=0,y=\frac12', r'x=\frac38,y=\frac1{16}', r'x=\frac47,y=\frac5{14}', r'x=\frac14,y=-\frac18', r'x=\frac12,y=\frac14', r'x=\frac18,y=\frac3{16}', r'x=\frac38,y=-\frac7{16}', r'x=1,y=-2'])
    h += junban(['上の式はかっこをはずして ax＋by＝c の形に', '下の式は 10 倍して小数をなくす', 'y の係数を −4 と ＋4 にそろえて縦にたす'])
    s1 = step(1, '式を整理する', calc([
        (r'3x-3=2y-2\ \to\ 3x-2y=1', '…①'),
        (r'(x+0.4y)\times10=0.2\times10\ \to\ 10x+4y=2', '…②'),
    ]))
    s2 = step(2, '①×2 と②を縦にたす', hissan([
        dict(lab='①×2', t=['6x', '-4y', '=', '2']),
        dict(lab='②', op='+)', t=['10x', '+4y', '=', '2']),
        dict(line=True, t=['16x', '', '=', '4']),
    ]) + calc([(r'x=\dfrac{4}{16}=\dfrac14', '')]))
    s3 = step(3, 'x を②に代入', calc([
        (r'10\times\fcolorbox{#c00000}{#ffebee}{$\dfrac14$}+4y=2', ''),
        (r'\dfrac{5}{2}+4y=2\ \to\ 4y=\dfrac21-\dfrac52', '分母を 1 にする'),
        (r'4y=\dfrac42-\dfrac52=-\dfrac12', '通分'),
        (r'y=-\dfrac12\times\dfrac14=-\dfrac18', '4 でわる＝4 分の 1 をかける'),
    ]))
    return problem([h, s1, side(s2, s3) + miss(['× 0.2 を 10 倍し忘れる → ○ 両辺の全部の項に 10 をかける'])])


# ====================== 大問2 ======================
def p21():
    h = Q('大問2(1)', '式の値', 'くくって ( )( ) にする',
          r'\(x+y=1+\sqrt{3}\)，\(z-x=1-\sqrt{3}\) のとき，\(x^{2}+xy-xz-yz\) の値を求めよ。', m('2'), daimon=D2)
    h += kata(['前の 2 つを x、うしろの 2 つを −z でくくる', '(x＋y) が共通 → (x＋y)(x−z)', 'x−z＝−(z−x) を使って代入'])
    s1 = step(1, '式を変形する', calc([
        (r'x^2+xy-xz-yz=x(x+y)-z(x+y)', ''),
        (r'=(x+y)(x-z)', '(x＋y) を 1 つのかたまりとみる'),
        (r'=-(x+y)(z-x)', 'x−z は z−x の符号をかえたもの'),
    ]))
    s2 = step(2, '代入して 4 回かける', calc([
        (r'-(1+\sqrt3)(1-\sqrt3)', ''),
        (r'=-(1\times1+1\times(-\sqrt3)+\sqrt3\times1+\sqrt3\times(-\sqrt3))', '①②③④'),
        (r'=-(1-\sqrt3+\sqrt3-3)=-(-2)=2', ''),
    ]))
    return problem([h, s1, s2 + miss([r'× \((x+y)(z-x)\) のまま代入して −2 → ○ x−z と z−x は符号が逆'])])


def p22():
    h = Q('大問2(2)', '2次方程式', '解から式を決める',
          r'2次方程式 \(x^{2}+ax+b=0\) の 2 つの解から，それぞれ 1 を引いた数が 2次方程式 \(x^{2}-2x-3=0\) の解である。定数 \(a\)，\(b\) の値を求めよ。', m('a=-4,\\ b=0'))
    h += kata(['x²−2x−3＝0 を解く', '「1 を引いた数」が解 → もとの解はそれぞれ 1 を<b>たした</b>数', 'もとの解を x²＋ax＋b＝0 に代入'])
    s1 = step(1, 'x²−2x−3＝0 を解く', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (
        pairs(-3, -2, [(1, -3)]), calc([(r'(x+1)(x-3)=0', ''), (r'x=-1,\ 3', '')])))
    s2 = step(2, 'もとの解は 1 をたした数', calc([(r'-1+1=0,\ \ 3+1=4', 'もとの解は 0 と 4')]))
    s3 = step(3, '代入して a, b', calc([
        (r'x=0:\ 0+0+b=0\ \to\ b=0', ''),
        (r'x=4:\ 16+4a+0=0\ \to\ 4a=-16\ \to\ a=-4', ''),
    ]) + why('確かめ：x²−4x＝0 → x(x−4)＝0 → x＝0, 4'))
    return problem([h, s1, side(s2, s3) + miss(['× 1 をひいて −2, 2 にする → ○ 1 をひいた結果が −1, 3。もとは 1 をたして 0, 4'])])


def p23():
    h = Q('大問2(3)', '確率', 'さいころ 2 個・目の和が素数',
          '2 個のさいころを同時に投げるとき，出た目の和が素数になる確率を求めよ。', m(r'\dfrac{5}{12}'))
    h += kata(['素数 ＝ 1 とその数でしかわれない数（2, 3, 5, 7, 11）。1 は素数ではない', '6×6 の表に目の和を書く', '素数のマスに赤○をつけて数える'])
    pr = {2, 3, 5, 7, 11}
    tb, cnt = val_table('1個目＼2個目', lambda a, b: a + b, lambda a, b: a + b in pr)
    assert cnt == 15
    s1 = step(1, '表に目の和を書き、素数に赤○', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (tb, calc([
        (r'\text{赤○}=15\ \text{通り}', ''),
        (r'\text{全部}=36\ \text{通り}', ''),
        (r'\dfrac{15}{36}=\dfrac{5}{12}', '3 で約分'),
    ])) + '<p class="g">和は 2〜12。その中の素数は 2, 3, 5, 7, 11（9 は 3×3 なので素数ではない）</p>')
    return problem([h, s1 + miss(['× 9 も素数として数える → ○ 9＝3×3。素数は 2, 3, 5, 7, 11'])], pack=True)


# ---- 円（大問2(4)） ----
CC, CR = (125, 120), 95


def cp(d):
    return (CC[0] + CR * math.cos(math.radians(d)), CC[1] - CR * math.sin(math.radians(d)))


PA, PB, PC, PD = cp(110), cp(240), cp(290), cp(80)


def _inter(p1, p2, p3, p4):
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / d
    return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))


PE = _inter(PA, PC, PB, PD)


def fig_c4(st=0):
    A, B, C, D, E = PA, PB, PC, PD, PE
    s = circle(CC, CR)
    if st >= 1:
        s += arcpath(CC, CR + 6, 240, 290, BLU, 4) + arcpath(CC, CR + 6, 290, 440, ORG, 4)
        s += text(cp(265)[0], '', 1) if False else ''
        q = (CC[0] + (CR + 20) * math.cos(math.radians(265)), CC[1] - (CR + 20) * math.sin(math.radians(265)))
        s += text(q, '①', 15, BLU, 'middle', 'bold')
        q = (CC[0] + (CR + 20) * math.cos(math.radians(10)), CC[1] - (CR + 20) * math.sin(math.radians(10)))
        s += text(q, '③', 15, ORG, 'middle', 'bold')
    s += line(A, C) + line(B, D) + line(D, C)
    if st >= 1:
        s += line(A, B, '#000', 1.6) + line(B, C, '#000', 1.6)
    s += dot(CC) + text((CC[0] - 13, CC[1] + 4), 'O', 14, '#000', 'middle', 'bold')
    s += text((E[0] + 13, E[1] - 2), 'E', 14, '#000', 'middle', 'bold')
    for p, n in ((A, 'A'), (B, 'B'), (C, 'C'), (D, 'D')):
        s += lab(p, n, CC, 14)
    s += angn(E, A, B, 18, '#000', '140°', (E[0] - 60, E[1] - 18))
    s += angn(D, B, C, 34, RED, 'x', (D[0] + 40, D[1] + 40))
    if st >= 1:
        s += angn(A, B, C, 40, RED, 'x', (A[0] - 34, A[1] + 50), 1)
        s += angn(B, C, D, 30, ORG, '3x', (B[0] + 64, B[1] + 12), 2)
    if st >= 2:
        s += angn(B, A, D, 22, BLU, '40°−x', (B[0] - 30, B[1] - 74), 3)
    if st >= 3:
        s += rightmark(B, A, C, 11, RED) + numbadge((B[0] + 20, B[1] - 26), 4, RED, 9) + text((B[0] + 44, B[1] - 26), '90°', 13, RED, 'middle', 'bold')
    return svg(260, 250, s)


def p24():
    h = Q('大問2(4)', '円', '弧の比と円周角',
          '右の図のように，円 O の周上に 4 点 A，B，C，D がこの順に並び，\\(\\overset{\\frown}{BC}:\\overset{\\frown}{CD}=1:3\\) である。また，AC は円 O の直径で，AC と線分 BD の交点を E とする。∠AEB＝140° のとき，∠x の大きさを求めよ。',
          m(r'x=25^\circ'), fig_c4(0), 54)
    h += ENSHU + koushiki('弧の長さと円周角', '<p>円周角の大きさは、弧の長さに<span class="r">比例</span>する。弧が 3 倍なら、円周角も 3 倍。</p>')
    h += kata(['弧 BC → ∠BAC＝∠BDC＝x（①）', '弧 CD は弧 BC の 3 倍 → ∠CBD＝3x（②）', '△ABE で ∠ABE＝180°−140°−x（③）', '直径 AC → ∠ABC＝90°（④）を式にする'])
    h += '<p class="g">図の ①②③④ は、わかった順の番号です。</p>'
    s1 = step(1, '①② 円周角を x で表す', calc([
        (r'\angle BAC=\angle BDC=x', '① 同じ弧 BC'),
        (r'\angle CBD=3x', '② 弧 CD は弧 BC の 3 倍'),
    ]), fig_c4(1), 60)
    s2 = step(2, '③ △ABE の内角', calc([(r'\angle ABE=180^\circ-140^\circ-x=40^\circ-x', '三角形の内角の和')]), fig_c4(2), 60)
    s3 = step(3, '④ 直径 → ∠ABC＝90° で方程式', calc([
        (r'\angle ABE+\angle CBD=90^\circ', '∠ABC は直径 AC に対する円周角'),
        (r'(40^\circ-x)+3x=90^\circ', ''),
        (r'2x=50^\circ\ \to\ x=25^\circ', ''),
    ]), fig_c4(3), 60)
    return problem([h, s1, s2, s3 + miss(['× ∠CBD も x とする → ○ 弧 CD は弧 BC の 3 倍なので、円周角も 3 倍'])])


def p25():
    tq = '<table class="grid" style="font-size:10.5pt"><tr><th>階級(冊)</th><th>度数(人)</th></tr>' + ''.join(
        '<tr><td>%s</td><td>%s</td></tr>' % r for r in [('0以上〜2未満', '1'), ('2〜4', 'x'), ('4〜6', '7'), ('6〜8', 'y'), ('8〜10', '1'), ('計', '20')]) + '</table>'
    h = Q('大問2(5)', 'データの活用', '度数分布表と連立方程式',
          '右の表は，あるクラスの生徒 20 人が 1 か月間に読んだ本の冊数を調査し，その結果を度数分布表にまとめたものである。読んだ本の平均値が 5.5 冊のとき，x，y にあてはまる数を求めよ。', m('x=3,\\ y=8'), tq, 40)
    h += koushiki('度数分布表の平均値', r'<p style="font-size:13pt">平均値 ＝ \(\dfrac{(\text{階級値}\times\text{度数})\ \text{の合計}}{\text{度数の合計}}\)</p><p>階級値 ＝ 階級のまん中の値（例：2〜4 なら 3）</p>')
    rows = [('0〜2', 1, '1', '1'), ('2〜4', 3, 'x', '3x'), ('4〜6', 5, '7', '35'), ('6〜8', 7, 'y', '7y'), ('8〜10', 9, '1', '9')]
    tb = '<table class="grid" style="font-size:12pt"><tr><th>階級</th><th>階級値</th><th>度数</th><th>階級値×度数</th></tr>' + ''.join(
        '<tr><td>%s</td><td>%d</td><td>%s</td><td>%s</td></tr>' % r for r in rows) + '<tr><th>合計</th><td></td><td class="y">20</td><td class="y">3x＋7y＋45</td></tr></table>'
    s1 = step(1, '表に列をたして、式を 2 つ作る', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (tb, calc([
        (r'1+x+7+y+1=20\to x+y=11', '人数 …①'),
        (r'\dfrac{3x+7y+45}{20}=5.5', '平均'),
        (r'3x+7y+45=110\to3x+7y=65', '…②'),
    ])))
    s2 = step(2, '①×3 を②からひく', hissan([
        dict(lab='②', t=['3x', '+7y', '=', '65']),
        dict(lab='①×3', op='-)', t=['3x', '+3y', '=', '33']),
        dict(line=True, t=['', '4y', '=', '32']),
    ]) + calc([(r'y=\dfrac{32}{4}=8', ''), (r'x+\fcolorbox{#c00000}{#ffebee}{$8$}=11\to x=3', '①に代入')]))
    return problem([h, s1, s2 + miss(['× 20×5.5 を 11 にする → ○ 20×5.5＝110'])])


# ====================== 大問3 ======================
def pl_(pl, p):
    return (pl.X(p[0]), pl.Y(p[1]))


def f3(st=0):
    pl = Plane(300, 270, -7.4, 6.2, -1.2, 10.4)
    f = lambda x: x * x / 4
    A, B, C, O, Dd, P = (-6, 9), (4, 4), (-2, 1), (0, 0), (0, 6), (-2, 7)
    if st == 3:
        pl.poly([pl_(pl, p) for p in (O, A, B)], BLU, 1, '#bbdefb')
        pl.poly([pl_(pl, p) for p in (C, A, B)], ORG, 1, '#ffe0b2')
    if st == 4:
        pl.poly([pl_(pl, p) for p in (O, Dd, A)], ORG, 1, '#ffe0b2')
        pl.poly([pl_(pl, p) for p in (O, Dd, B)], BLU, 1, '#bbdefb')
        pl.poly([pl_(pl, p) for p in (O, Dd, C)], '#2e7d32', 1, '#c8e6c9')
    if st == 5:
        pl.poly([pl_(pl, p) for p in (O, P, Dd)], RED, 1, '#ffcdd2')
        pl.poly([pl_(pl, p) for p in (O, Dd, B)], BLU, 1, '#bbdefb')
    pl.curve(f, -6.6, 5.2)
    pl.lab((4.2, 9.6), 'y＝ax²', 0, 0, 14)
    if st >= 2:
        pl.seg((-7.2, 9.6), (5.2, 3.4), '#111', 2)
    if st == 3:
        pl.seg((-6.4, 3.2), (4, -2), '#888', 1.4, '5,4')
        pl.seg(O, A, '#111', 1.4)
        pl.seg(O, B, '#111', 1.4)
        pl.seg(C, A, '#111', 1.4)
        pl.seg(C, B, '#111', 1.4)
    if st >= 4:
        pl.poly([pl_(pl, p) for p in (O, B, A, C)], '#111', 1.8)
        pl.seg(O, Dd, '#111', 1.6)
        pl.pt(Dd, 'D(0, 6)', 26, -6, '#111', 13)
    if st == 4:
        pl.seg(C, Dd, '#2e7d32', 1.4, '4,3')
    if st == 5:
        pl.seg(O, (-2.6, 9.1), RED, 2.6)
        pl.pt(P, 'P(−2, 7)', -30, -8, RED, 14)
    if st <= 1:
        pl.seg((-6, 0), A, '#888', 1.2, '4,3')
        pl.seg((0, 9), A, '#888', 1.2, '4,3')
        pl.seg((4, 0), B, '#888', 1.2, '4,3')
        pl.lab((-6, 0), '−6', 0, 13, 13)
        pl.lab((4, 0), '4', 0, 13, 13)
        pl.lab((0, 9), '9', 10, 0, 13)
    pl.pt(A, 'A(−6, 9)', 2, -14, size=14)
    pl.pt(B, 'B(4, 4)' if st >= 1 else 'B', 30 if st >= 1 else 12, 8, size=14)
    if st >= 3:
        pl.pt(C, 'C(−2, 1)', -32, 6, RED if st == 3 else '#111', 13)
    elif st == 0:
        pl.pt((-3, 2.25), 'C', -12, -6, size=14)
    return pl.svg()


Q3 = '右の図のように，放物線 \\(y=ax^{2}\\ (a>0)\\) 上に 3 点 A\\((-6,\\ 9)\\)，B，C がある。点 B の x 座標は 4，点 C の x 座標は −6 より大きく 4 未満である。'


def p31():
    h = Q('大問3(1)(2)', '関数', '比例定数と直線 AB の式', Q3 + '<br>(1) \\(a\\) の値を求めよ。　(2) 直線 AB の方程式を求めよ。',
          '(1) ' + m(r'a=\dfrac14') + '　(2) ' + m(r'y=-\dfrac12x+6'), f3(0), 56, daimon=D3)
    h += koushiki('放物線上の 2 点を通る直線の傾き', r'<p>\(y=ax^2\) 上の 2 点の x 座標が \(x_1,\ x_2\) のとき　傾き（変化の割合）＝ \(a\times(x_1+x_2)\)</p>')
    s1 = step(1, '(1) A を代入して a', calc([
        (r'9=a\times(-6)^2\ \to\ 36a=9', ''),
        (r'a=\dfrac{9}{36}=\dfrac14', ''),
        (r'B:\ y=\dfrac14\times4^2=4\ \to\ B(4,\ 4)', ''),
    ]), f3(1), 58)
    s2 = step(2, '(2) 直線 AB の式', calc([
        (r'\text{傾き}=\dfrac14\times(-6+4)=\dfrac14\times(-2)=-\dfrac12', 'a×(x₁＋x₂)'),
        (r'4=-\dfrac12\times4+b\ \to\ 4=-2+b\ \to\ b=6', 'B(4, 4) を代入'),
        (r'y=-\dfrac12x+6', ''),
    ]))
    return problem([h, s1, s2 + miss(['× 傾きを ＋ にする → ○ A（左上）から B（右下）へ下がる直線なので −'])])


def p33():
    h = Q('大問3(3)', '関数', '面積が等しい → 平行線', '(3) △OAB の面積と △ABC の面積の比が 1：1 となるとき，点 C の座標を求めよ。', m(r'C(-2,\ 1)'))
    h += kata(['底辺 AB が共通 → 面積が等しいのは高さが等しいとき', '高さが等しい → C は O を通り AB に平行な直線の上', r'\(y=-\dfrac12x\) と放物線の交点を求める'])
    s1 = step(1, 'O を通り AB に平行な直線', '<p>AB を底辺とすると、O と C から AB までの高さが同じなら面積も同じ。</p>' + calc([
        (r'y=-\dfrac12x', '傾きは AB と同じ、O を通る'),
    ]), f3(3), 62)
    s2 = step(2, '放物線との交点', calc([
        (r'\dfrac14x^2=-\dfrac12x', ''),
        (r'x^2=-2x\ \to\ x^2+2x=0', '両辺に 4 をかけて移項'),
        (r'x(x+2)=0\ \to\ x=0,\ -2', '共通な x でくくる'),
        (r'x=-2:\ y=\dfrac14\times(-2)^2=1', 'x＝0 は O'),
    ]))
    return problem([h, s1, s2 + miss(['× x²＝−2x の両辺を x でわって x＝0 を消し忘れる → ○ くくって 2 つの解を出し、O をのぞく'])])


def p34():
    h = Q('大問3(4)', '関数', '四角形の面積を 2 等分する直線', '(4) (3) のとき，点 O を通り四角形 OBAC の面積を二等分する直線の方程式を求めよ。', m(r'y=-\dfrac72x'))
    h += kata(['直線 AB と y 軸の交点 D(0, 6)。OD を底辺にして面積を出す', '四角形 ＝ △OAB＋△OAC（△OAC＝△ODC：AB∥CO）', '半分は 18。△OBD＝12 なので、直線は AD の間の P を通る'])
    s1 = step(1, '四角形 OBAC の面積', calc([
        (r'\triangle OAD=\dfrac{6\times6}{2}=18', '底辺 OD＝6'),
        (r'\triangle OBD=\dfrac{6\times4}{2}=12', '高さ 4'),
        (r'\triangle OAC=\triangle ODC=\dfrac{6\times2}{2}=6', 'AB∥CO（緑）'),
        (r'18+12+6=36\ \to\ \text{半分は}\ 18', ''),
    ]), f3(4), 60)
    s2 = step(2, '点 P を求める', calc([
        (r'\triangle OPD=18-12=6', '青 12 に赤をたして 18'),
        (r'\dfrac{6\times\text{高さ}}{2}=6\to\text{高さ}=2', ''),
        (r'P\ \text{の}\ x=-2,\ \ y=-\dfrac12\times(-2)+6=7', 'AB 上'),
        (r'y=-\dfrac72x', 'O と P を通る'),
    ]), f3(5), 60)
    return problem([h, s1, s2 + miss(['× A を通る直線にする → ○ 面積の半分（18）になる点 P を AB 上にさがす'])])


# ====================== 大問4 ======================
P4 = dict(A=(30, 30), B=(100, 78), C=(268, 25))
for k, dn in (('A', 'D'), ('B', 'E'), ('C', 'F')):
    P4[dn] = (P4[k][0], P4[k][1] + 132)
P4['G'] = (P4['B'][0], P4['E'][1] - 44)


def prism(st=0):
    P = P4
    s = ''
    if st == 1:
        s += poly([P['A'], P['B'], P['C']], '#fff59d', ORG, 1.4, 0.9)
    if st == 2:
        s += poly([P['A'], P['B'], P['E'], P['D']], '#bbdefb', BLU, 1, 0.6) + poly([P['B'], P['C'], P['F'], P['E']], '#c8e6c9', '#2e7d32', 1, 0.6)
    if st == 3:
        s += poly([P['D'], P['E'], P['F']], '#fff59d', ORG, 1.4, 0.9)
    for e in ('AB', 'BC', 'CA', 'DE', 'EF', 'AD', 'BE', 'CF'):
        s += line(P[e[0]], P[e[1]])
    s += line(P['D'], P['F'], '#000', 1.4, '5,4')
    s += rightmark(P['B'], P['A'], P['C'], 9)
    if st in (0, 2):
        s += line(P['C'], P['G'], RED, 2.2) + line(P['G'], P['D'], RED, 2.2)
    if st == 3:
        s += line(P['G'], P['E'], RED, 3.2) + line(P['G'], P['D'], '#555', 1.2) + line(P['G'], P['F'], '#555', 1.2)
        s += text((P['G'][0] + 12, (P['G'][1] + P['E'][1]) / 2), '2', 15, RED, 'middle', 'bold')
    s += dot(P['G'])
    off = dict(A=(-10, -6), B=(4, -12), C=(10, -6), D=(-12, 4), E=(0, 14), F=(12, 4), G=(-12, 4))
    for k, (dx, dy) in off.items():
        s += text((P[k][0] + dx, P[k][1] + dy), k, 15, '#000', 'middle', 'bold')
    s += text(((P['A'][0] + P['B'][0]) / 2 - 6, (P['A'][1] + P['B'][1]) / 2 + 12), '4', 14, NAVY, 'middle', 'bold')
    s += text(((P['B'][0] + P['C'][0]) / 2 + 4, (P['B'][1] + P['C'][1]) / 2 + 14), '8', 14, NAVY, 'middle', 'bold')
    s += text((P['A'][0] - 12, (P['A'][1] + P['D'][1]) / 2), '6', 14, NAVY, 'middle', 'bold')
    return svg(290, 225, s)


def net(st=0):
    k = 22
    A, B, C = (20, 25), (20 + 4 * k, 25), (20 + 12 * k, 25)
    D, E, F = (A[0], 25 + 6 * k), (B[0], 25 + 6 * k), (C[0], 25 + 6 * k)
    Gp = (B[0], E[1] - 2 * k)
    s = poly([A, B, E, D], '#bbdefb', BLU, 1.4, 0.6) + poly([B, C, F, E], '#c8e6c9', '#2e7d32', 1.4, 0.6)
    if st >= 1:
        s += line(D, C, RED, 2.6)
    if st >= 2:
        s += poly([D, Gp, E], '#ffe082', ORG, 1.6, 0.9) + poly([D, C, F], 'none', ORG, 1.6)
        s += text((Gp[0] + 12, (Gp[1] + E[1]) / 2), 'GE', 13, RED, 'start', 'bold')
    s += dot(Gp)
    for p, n, dx, dy in ((A, 'A', -10, -8), (B, 'B', 0, -12), (C, 'C', 10, -8), (D, 'D', -10, 10), (E, 'E', 0, 14), (F, 'F', 10, 10), (Gp, 'G', -12, -6)):
        s += text((p[0] + dx, p[1] + dy), n, 15, '#000', 'middle', 'bold')
    s += text(((A[0] + B[0]) / 2, 14), '4', 14, NAVY, 'middle', 'bold') + text(((B[0] + C[0]) / 2, 14), '8', 14, NAVY, 'middle', 'bold') + text((10, (A[1] + D[1]) / 2), '6', 14, NAVY, 'middle', 'bold')
    if st >= 1:
        s += text(((D[0] + C[0]) / 2 + 20, (D[1] + C[1]) / 2 + 2), '6√5', 15, RED, 'middle', 'bold')
    return svg(310, 190, s)


Q4 = '右の図のように，AB＝4，BC＝8，AD＝6，∠ABC＝90° の三角柱 ABC－DEF がある。辺 BE 上に点 G をとる。'


def p41():
    h = Q('大問4(1)', '空間図形', '三角柱の体積', Q4 + '<br>(1) 三角柱 ABC－DEF の体積を求めよ。', m('96'), prism(0), 62, daimon=D4)
    h += koushiki('柱体の体積', '<p style="font-size:13pt">体積 ＝ 底面積 × 高さ</p>')
    s1 = step(1, '底面 △ABC × 高さ AD', calc([
        (r'\triangle ABC=\dfrac{4\times8}{2}=16', '∠B＝90° → AB と BC が底辺と高さ'),
        (r'16\times6=96', '高さ AD＝6'),
    ]), prism(1), 62)
    return problem([h, s1 + miss(['× 三角すいと同じく × 1/3 をする → ○ 柱体は 底面積 × 高さ だけ'.replace('1/3', '\\(\\dfrac13\\)')])], pack=True)


def p42():
    h = Q('大問4(2)', '空間図形', '展開図で最短の長さ', '(2) CG＋GD の長さが最小になるとき，その値を求めよ。', m(r'6\sqrt5'))
    h += SANHEI
    h += kata(['G が通る 2 つの側面（青 ABED・緑 BCFE）を、平面に開く', '開いた図で、C と D をまっすぐ結ぶと最短', '三平方の定理で CD を求める'])
    s1 = step(1, '側面を 2 枚開く（見取図と同じ並び：A−B−C が上）', '<p>立体の青と緑の面を、横に並べて開く。</p>', prism(2), 56)
    s2 = step(2, 'C と D をまっすぐ結ぶ', calc([
        (r'AC=4+8=12', '開いた図の横の長さ'),
        (r'CD^2=12^2+6^2=144+36=180', '三平方の定理（直角は A）'),
        (r'CD=\sqrt{180}=6\sqrt5', 'はしご算：180＝2×2×3×3×5'),
    ]), net(1), 66)
    return problem([h, s1, s2 + miss(['× 見取図の中で C と D を直接結ぶ → ○ G は辺 BE の上。面にそって進むので開いて考える'])])


def p43():
    h = Q('大問4(3)', '空間図形', '最短のときの G と三角すいの体積', '(3) (2) のとき，三角すい G－DEF の体積を求めよ。', m(r'\dfrac{32}{3}'))
    h += koushiki('すい体の体積', r'<p style="font-size:13pt">体積 ＝ 底面積 × 高さ × \(\dfrac13\)</p>')
    h += kata(['開いた図で GE∥CF → △DGE∽△DCF（オレンジ）', 'GE：CF＝DE：DF で GE を求める', '底面 △DEF、高さ GE で体積'])
    s1 = step(1, '開いた図で GE を求める', ratio(['GE', 'CF', 'DE', 'DF'], ['GE', '6', '4', '12']) + calc([
        (r'GE\times12=6\times4', ''),
        (r'GE=\dfrac{24}{12}=2', ''),
    ]), net(2), 66)
    s2 = step(2, '体積を計算する', calc([
        (r'\triangle DEF=\triangle ABC=16', ''),
        (r'16\times2\times\dfrac13=\dfrac{32}{3}', '高さ GE＝2'),
    ]), prism(3), 56)
    return problem([h, s1, s2 + miss(['× GE＝BG（＝4）とする → ○ 高さは底面 DEF から G までの GE'])])


PROBS = [p11(), p12(), p13(), p14(), p15(), p21(), p22(), p23(), p24(), p25(), p31(), p33(), p34(), p41(), p42(), p43()]
