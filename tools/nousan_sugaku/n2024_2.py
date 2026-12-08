# -*- coding: utf-8 -*-
"""東京農業大学第三高校 2024年度 第2回 数学 くわしい解説"""
from nl import *

TITLE = '東京農業大学第三高校 2024年度 第2回 数学 くわしい解説'
COVER = ''
D1 = '大問1　計算（小問集合）'
D2 = '大問2　小問集合（約束記号・連立方程式・確率・円・資料）'
D3 = '大問3　関数 y＝ax² と平行四辺形'
D4 = '大問4　正四角すいと四面体'


# ====================== 大問1 ======================
def p11():
    h = Q('大問1(1)', '正負の数', '累乗 → かけ算 → ひき算',
          r'\((-3)^{2}\times(-2)-5\times(-2^{2})\) を計算せよ。', m('2') + '（⑥）', daimon=D1,
          cho=['-38', '38', '-92', '92', '-2', '2', '-4', '4'])
    h += junban(['累乗を計算する（(−3)² と −2² のちがいに注意）', 'かけ算をする', 'ひき算をする（− − は ＋）'])
    s = step(1, '累乗 → かけ算 → ひき算', calc([
        (r'(-3)^2\times(-2)-5\times(-2^2)', ''),
        (r'=9\times(-2)-5\times(-4)', '(−3)×(−3)＝9、−2²＝−(2×2)＝−4'),
        (r'=-18+20=2', '−5×(−4)＝＋20'),
    ]))
    return problem([h, s + miss([r'× \(-2^2=4\) → ○ 2 乗するのは 2 だけ。−4'])], pack=True)


def p12():
    h = Q('大問1(2)', '式の計算', '累乗のある単項式のわり算',
          r'\((-3a^{2}b^{3})^{2}\div\left(\dfrac{1}{2}ab^{2}\right)^{3}\times\dfrac{1}{6}ab\) を計算せよ。', m('12a^2b') + '（⑧）',
          cho=['3ab^2', '3a^2b', '6ab^2', '6a^2b', '8ab^2', '8a^2b', '12ab^2', '12a^2b'])
    h += junban(['累乗を先に計算する', '÷ のうしろはひっくり返して ×', '1 本の分数にして約分'])
    s1 = step(1, '累乗', calc([
        (r'(-3a^2b^3)^2=9a^4b^6', '(−3)²＝9、a²×a²、b³×b³'),
        (r'\left(\dfrac12ab^2\right)^3=\dfrac{a^3b^6}{8}', '2×2×2＝8'),
    ]))
    s2 = step(2, 'ひっくり返して約分', calc([
        (r'9a^4b^6\times\dfrac{8}{a^3b^6}\times\dfrac{ab}{6}', ''),
        (r'=\dfrac{9\times8\times a^4b^6\times ab}{a^3b^6\times6}', ''),
        (r'=12a^2b', '数：72÷6、a：5−3＝2 個、b：7−6＝1 個'.replace('72÷6', '72 を 6 で約分')),
    ]))
    return problem([h, side(s1, s2) + miss([r'× \(\left(\dfrac12\right)^3=\dfrac16\) → ○ \(\dfrac{1}{2\times2\times2}=\dfrac18\)'])], pack=True)


def p13():
    h = Q('大問1(3)', '平方根', '有理化して通分',
          r'\(\dfrac{3\sqrt{3}}{\sqrt{2}}+\dfrac{2}{\sqrt{6}}-\dfrac{\sqrt{2}}{2\sqrt{3}}\) を計算せよ。', m(r'\dfrac{5\sqrt6}{3}') + '（③）',
          cho=[r'\frac{5\sqrt6}{6}', r'\frac{\sqrt6}{6}', r'\frac{5\sqrt6}{3}', r'\frac{4\sqrt6}{3}', r'\frac{\sqrt6}{3}', r'\frac{5\sqrt6}{2}', r'\frac{3\sqrt6}{2}', r'\frac{\sqrt6}{2}'])
    h += junban(['3 つとも分母を有理化する（分母と分子に同じ √ をかける）', '分母を 6 にそろえる', '√6 の数をたしひき'])
    s1 = step(1, '有理化', calc([
        (r'\dfrac{3\sqrt3\times\sqrt2}{\sqrt2\times\sqrt2}=\dfrac{3\sqrt6}{2}', ''),
        (r'\dfrac{2\times\sqrt6}{\sqrt6\times\sqrt6}=\dfrac{2\sqrt6}{6}', ''),
        (r'\dfrac{\sqrt2\times\sqrt3}{2\sqrt3\times\sqrt3}=\dfrac{\sqrt6}{6}', '2√3×√3＝2×3'),
    ]))
    s2 = step(2, '6 に通分', calc([
        (r'\dfrac{9\sqrt6}{6}+\dfrac{2\sqrt6}{6}-\dfrac{\sqrt6}{6}', '3√6/2 は分母分子 ×3'.replace('3√6/2', '1 つ目')),
        (r'=\dfrac{10\sqrt6}{6}=\dfrac{5\sqrt6}{3}', '2 で約分'),
    ]))
    return problem([h, side(s1, s2) + miss([r'× 約分を忘れて \(\dfrac{10\sqrt6}{6}\) のまま → ○ 最後に 2 で約分'])])


def p14():
    h = Q('大問1(4)', '式の値', '展開して整理してから代入',
          r'\(a=\dfrac{1}{2}\)，\(b=-\dfrac{1}{3}\) のとき，\(8b(b-a)+(2a-b)^{2}\) の値を求めよ。', m('4') + '（④）',
          cho=['-1', '1', '-4', '4', r'-\frac16', r'\frac16', r'-\frac19', r'\frac19'])
    h += junban(['8b(b−a) を分配法則、(2a−b)² を 4 回かけて展開', '同じ文字の項をまとめる', '代入する'])
    s1 = step(1, '展開して整理', calc([
        (r'8b(b-a)=8b^2-8ab', ''),
        (r'(2a-b)(2a-b)=4a^2-2ab-2ab+b^2', '4 回かける'),
        (r'8b^2-8ab+4a^2-4ab+b^2=4a^2-12ab+9b^2', ''),
    ]))
    s2 = step(2, '代入', calc([
        (r'4\times\dfrac12\times\dfrac12-12\times\dfrac12\times\left(-\dfrac13\right)+9\times\left(-\dfrac13\right)\times\left(-\dfrac13\right)', ''),
        (r'=1+2+1=4', '−12×½×(−⅓) は − が 2 個で ＋'.replace('−12×½×(−⅓) は ', '2 つ目は ')),
    ]))
    return problem([h, s1, s2 + miss([r'× \(b^2=-\dfrac19\) → ○ \(\left(-\dfrac13\right)^2=+\dfrac19\)'])])


def p15():
    h = Q('大問1(5)', '式の計算', 'かっこの中の分数から',
          r'\(\dfrac{x-y+3}{5}-\dfrac{1}{3}\left(\dfrac{x-1}{2}-y+1\right)\) を計算せよ。', m(r'\dfrac{x+4y+13}{30}') + '（②）',
          cho=[r'\frac{x+4y+23}{30}', r'\frac{x+4y+13}{30}', r'\frac{11x-16y+23}{30}', r'\frac{x+4y+23}{15}', r'\frac{x+4y+13}{15}', r'\frac{11x-16y+23}{15}'])
    h += junban(['( ) の中を、分母を 1 にしてから 2 に通分', r'\(\dfrac13\) をかける → 分母が 6', '5 と 6 → 30 に通分して分配法則'])
    s1 = step(1, '( ) の中', calc([
        (r'\dfrac{x-1}{2}-\dfrac{y}{1}+\dfrac{1}{1}', '分母を 1 にする'),
        (r'=\dfrac{x-1-2y+2}{2}=\dfrac{x-2y+1}{2}', '2 に通分'),
        (r'\dfrac13\times\dfrac{x-2y+1}{2}=\dfrac{x-2y+1}{6}', ''),
    ]))
    s2 = step(2, '30 に通分', calc([
        (r'\dfrac{6(x-y+3)-5(x-2y+1)}{30}', '5 は ×6、6 は ×5'),
    ]) + bunpai([('6', 'c1'), ('(', ''), ('x', 't1'), ('−y', 't1'), ('+3', 't1'), (')', ''), ('−5', 'c2'), ('(', ''), ('x', 't2'), ('−2y', 't2'), ('+1', 't2'), (')', '')], fs=22) + calc([
        (r'=\dfrac{6x-6y+18-5x+10y-5}{30}=\dfrac{x+4y+13}{30}', 'x：6−5、y：−6＋10、数：18−5'),
    ]))
    return problem([h, s1, s2 + miss([r'× \(-5\times(-2y)=-10y\) → ○ − どうしで ＋10y'])])


# ====================== 大問2 ======================
def p21():
    h = Q('大問2(1)', '約束記号', '決まりどおりに 2 回計算',
          r'2 つの数 x，y について，\(x◎y=xy-x-y+1\) のように計算する。このとき，\((a◎a)◎3=0\) をみたす正の数 a の値を求めよ。', m('a=2'), daimon=D2)
    h += kata(['x のところに 1 つ目、y のところに 2 つ目の数を入れる', 'まず a◎a、次にその答えを x にして ◎3', '2次方程式を解いて正の数を選ぶ'])
    s1 = step(1, 'a◎a', calc([(r'a\times a-a-a+1=a^2-2a+1', 'x＝a、y＝a')]))
    s2 = step(2, '(a²−2a＋1)◎3', calc([
        (r'(a^2-2a+1)\times3-(a^2-2a+1)-3+1', 'x＝a²−2a＋1、y＝3'),
        (r'=3a^2-6a+3-a^2+2a-1-3+1', ''),
        (r'=2a^2-4a', ''),
    ]))
    s3 = step(3, '＝0 を解く', calc([
        (r'2a^2-4a=0\ \to\ 2a(a-2)=0', '共通な 2a でくくる'),
        (r'a=0,\ 2\ \to\ a=2', '正の数'),
    ]))
    return problem([h, s1, s2, s3 + miss(['× −(a²−2a＋1) の符号を一部だけ変える → ○ ( ) の中全部の符号を変える'])])


def p22():
    h = Q('大問2(2)', '連立方程式', '割合の文章題',
          'ある中学校の昨年度の生徒数は 490 人であった。今年度の生徒数は昨年度と比べて，男子は 10％ 減少，女子は 20％ 増加，全体では 20 人増加した。今年度の男子の生徒数を求めよ。', m('234') + ' 人')
    h += kata(['昨年度の男子を x 人、女子を y 人とおく', '人数の式と、増えた・減った人数の式を作る', '最後に「今年度」の男子＝ x の 90％ を求める'])
    s1 = step(1, '2 つの式', calc([
        (r'x+y=490\ \cdots①', '昨年度の人数'),
        (r'-\dfrac{10}{100}x+\dfrac{20}{100}y=20', '男子は減る（−）、女子は増える（＋）'),
        (r'-x+2y=200\ \cdots②', '両辺を 10 倍'),
    ]))
    s2 = step(2, '①×2 から②をひく', hissan([
        dict(lab='①×2', t=['2x', '+2y', '=', '980']),
        dict(lab='②', op='-)', t=['-x', '+2y', '=', '200']),
        dict(line=True, t=['3x', '', '=', '780']),
    ]) + '<p class="g">2x−(−x)＝3x、2y−2y＝0、980−200＝780</p>' + calc([(r'x=\dfrac{780}{3}=260', '昨年度の男子')]))
    s3 = step(3, '今年度の男子', calc([(r'260\times\dfrac{90}{100}=234', '10％ 減 → 90％ が残る')]))
    return problem([h, side(s1, s2), s3 + miss(['× 260 人を答える → ○ 聞かれているのは「今年度」の男子'])])


def p23():
    h = Q('大問2(3)', '確率', '2 直線の交点が自然数になる',
          '大小 2 つのさいころを同時に投げるとき，大きいさいころの出た目の数を a，小さいさいころの出た目の数を b とする。このとき，直線 \\(y=ax+b\\) と直線 \\(y=-x+6\\) の交点の座標が x 座標，y 座標ともに自然数となる確率を求めよ。', m(r'\dfrac{5}{36}'))
    h += kata(['交点の x 座標を a, b の式で表す', '1〜6 の表の中に x 座標を書く', 'x が 1〜5 の整数なら y＝6−x も自然数 → 赤○'])
    s1 = step(1, '交点の x 座標', calc([
        (r'ax+b=-x+6', 'y を消す'),
        (r'(a+1)x=6-b\ \to\ x=\dfrac{6-b}{a+1}', ''),
    ]) + '<p class="g">y＝−x＋6 なので、x が 1, 2, 3, 4, 5 なら y も 5, 4, 3, 2, 1 で自然数。</p>')

    def xv(a, b):
        n, d = 6 - b, a + 1
        return str(n // d) if n % d == 0 else '×'
    tb, c = val_table('大＼小', xv, lambda a, b: (6 - b) % (a + 1) == 0 and 1 <= (6 - b) // (a + 1) <= 5)
    assert c == 5
    s2 = step(2, '表に x 座標を書く（整数にならないマスは ×）', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (tb, calc([
        (r'\dfrac{5}{36}', '赤○は 5 マス'),
    ]) + '<p class="g">0 は自然数ではない（交点が y 軸の上）ので○をつけない。</p>'))
    return problem([h, s1, s2 + miss(['× x＝0 のマスも数える → ○ 自然数は 1, 2, 3, …'])])


# ---- 円 ----
def cp(d):
    a = math.radians(d)
    return (math.cos(a), math.sin(a))


C4 = dict(A=cp(18), B=cp(54), C=cp(126), D=cp(198), E=cp(234), F=cp(270), O=(0, 0))
_u = C4['A']
_t = C4['F'][0] * _u[0] + C4['F'][1] * _u[1]
C4['G'] = (_t * _u[0], _t * _u[1])
GC = G(-1.25, 1.3, -1.22, 1.22, 270, 16)


def f24(st=0):
    P = {k: GC(v) for k, v in C4.items()}
    r = GC.k
    s = circle(P['O'], r)
    for e in ('AD', 'BE', 'CA', 'CF', 'DF'):
        s += line(P[e[0]], P[e[1]])
    if st >= 3:
        s += line(P['O'], P['F'], BLU, 2)
    s += rightmark(P['G'], P['A'], P['F'], 8, RED if st == 1 else '#000')
    off = dict(A=(12, -4), B=(4, -12), C=(-10, -6), D=(-12, 4), E=(-6, 14), F=(10, 10))
    for k, (dx, dy) in off.items():
        s += dot(P[k], 2.6) + text((P[k][0] + dx, P[k][1] + dy), k, 14, '#000', 'middle', 'bold')
    s += dot(P['O']) + text((P['O'][0] + 12, P['O'][1] + 10), 'O', 13, '#000', 'middle', 'bold')
    if st >= 1:
        s += text((P['G'][0] - 4, P['G'][1] + 16), 'G', 13, '#000', 'middle', 'bold')
    for d in (36, 252):
        q1, q2 = GC((0.94 * math.cos(math.radians(d)), 0.94 * math.sin(math.radians(d)))), GC((1.06 * math.cos(math.radians(d)), 1.06 * math.sin(math.radians(d))))
        s += line(q1, q2, RED, 2.2)
    s += angn(P['F'], P['D'], P['C'], 34, '#000', '36°', (P['F'][0] - 52, P['F'][1] - 26))
    if st >= 2:
        s += angn(P['D'], P['G'], P['F'], 28, ORG, '54°', (P['D'][0] + 6, P['D'][1] + 46), 2)
    if st >= 3:
        s += angn(P['O'], P['A'], P['F'], 20, BLU, '108°', (P['O'][0] + 72, P['O'][1] + 36), 3)
    if st >= 4:
        s += angn(P['O'], P['B'], P['A'], 30, RED, 'x', (P['O'][0] + 60, P['O'][1] - 76), 4, fill='#ffcdd2')
        s += angn(P['O'], P['E'], P['F'], 30, RED, 'x', (P['O'][0] - 10, P['O'][1] + 86), 4, fill='#ffcdd2')
    else:
        s += angn(P['O'], P['B'], P['A'], 30, RED, 'x', (P['O'][0] + 60, P['O'][1] - 76))
    return GC.svg(s)


def p24():
    h = Q('大問2(4)', '円', '円周角と中心角・等しい弧',
          '右の図のように，点 A，B，C，D，E，F は円 O の円周上にあり，線分 AD と線分 BE は円 O の直径である。線分 AD と線分 CF は垂直に交わる。\\(\\overset{\\frown}{AB}=\\overset{\\frown}{EF}\\)，∠CFD＝36° のとき，∠x の大きさを求めよ。', m(r'36^\circ'), f24(0), 58)
    h += ENSHU
    h += kata(['AD と CF の交点を G とする → △DFG で ∠ADF', '∠ADF は弧 AF の円周角 → 中心角 ∠AOF はその 2 倍', '弧 AB＝弧 EF → ∠AOB＝∠EOF。B, O, E は一直線で 180°'])
    h += '<p class="g">図の ①〜④ は、わかった順の番号です。弧の上の赤い線は「長さが等しい弧」の印。</p>'
    s1 = step(1, '① ∠DGF＝90°（垂直）', '<p>AD と CF の交点を G とすると、∠DGF＝90°。</p>', f24(1), 58)
    s2 = step(2, '② △DFG の内角', calc([(r'\angle ADF=180^\circ-90^\circ-36^\circ=54^\circ', '三角形の内角の和')]), f24(2), 58)
    s3 = step(3, '③ 中心角 ∠AOF', calc([(r'\angle AOF=54^\circ\times2=108^\circ', '弧 AF の中心角は円周角の 2 倍')]), f24(3), 58)
    s4 = step(4, '④ ∠x を求める', calc([
        (r'\angle AOB=\angle EOF=x', '等しい弧の中心角は等しい'),
        (r'x+108^\circ+x=180^\circ', 'B, O, E は一直線（直径）'),
        (r'2x=72^\circ\ \to\ x=36^\circ', ''),
    ]), f24(4), 58)
    return problem([h, s1, s2, s3, s4 + miss(['× ∠AOF を 54° のままにする → ○ 中心角は円周角の 2 倍'])])


def p25():
    h = Q('大問2(5)', 'データの活用', '最頻値・平均値・中央値をくらべる',
          '以下の数値は，あるクラスの生徒 10 人が，1 か月間に読んだ本の冊数である。このとき，解答群から，正しいものを 1 つ選べ。<br>'
          '<span style="border:1px solid #333;padding:0 3mm">5，6，2，4，7，6，6，5，4，7　（単位：冊）</span><br>'
          '① 最頻値，平均値，中央値のうち，最も小さいのは中央値である。　② 最頻値，平均値，中央値のうち，最も大きいのは平均値である。<br>③ 最頻値は中央値より小さい。　④ 中央値は平均値より大きい。', m('④'))
    h += kata(['小さい順に並べかえる', '10 人 → 中央値は 5 番目と 6 番目の平均', '3 つの値を出してから ①〜④ を 1 つずつ確かめる'])
    v = [2, 4, 4, 5, 5, 6, 6, 6, 7, 7]
    cells = ''.join('<td style="%s">%d</td>' % ('background:#fff59d;font-weight:bold' if i in (4, 5) else ('color:#c00000;font-weight:bold' if x == 6 else ''), x) for i, x in enumerate(v))
    tb = '<table class="grid" style="font-size:14pt"><tr><th>順番</th>' + ''.join('<th>%d</th>' % (i + 1) for i in range(10)) + '</tr><tr><th>冊数</th>' + cells + '</tr></table>'
    s1 = step(1, '小さい順に並べて 3 つの値', tb + '<p class="g">黄色＝真ん中の 2 つ（5 番目と 6 番目）、赤＝いちばん多い 6（3 人）</p>' + calc([
        (r'\text{最頻値}=6', '6 冊が 3 人でいちばん多い'),
        (r'\text{平均値}=\dfrac{52}{10}=5.2', '2＋4＋4＋5＋5＋6＋6＋6＋7＋7＝52'),
        (r'\text{中央値}=\dfrac{5+6}{2}=5.5', '5 番目と 6 番目の平均'),
    ]))
    s2 = step(2, '小さい順にならべて ①〜④ を確かめる', numline([(5.2, '平均値 5.2', BLU), (5.5, '中央値 5.5', ORG), (6, '最頻値 6', RED)], 4.8, 6.2, 420) + calc([
        (r'\text{①　いちばん小さいのは平均値}\ \to\ \times', ''),
        (r'\text{②　いちばん大きいのは最頻値}\ \to\ \times', ''),
        (r'\text{③　最頻値 6 は中央値 5.5 より大きい}\ \to\ \times', ''),
        (r'\text{④　中央値 5.5 ＞ 平均値 5.2}\ \to\ \bigcirc', ''),
    ]))
    return problem([h, s1, s2 + miss(['× 並べかえずに 5 番目・6 番目（7 と 6）で中央値を出す → ○ 必ず小さい順に並べてから'])])


# ====================== 大問3 ======================
def pl_(pl, p):
    return (pl.X(p[0]), pl.Y(p[1]))


A3, B3, C3, D3_, E3, G3 = (6, 9), (3, -3), (-3, -3), (0, 9), (-2, 1), (1.5, 3)


def f3(st=0):
    pl = Plane(290, 330, -6.2, 7.6, -5.4, 11.4)
    if st >= 2:
        pl.poly([pl_(pl, p) for p in (A3, B3, C3, D3_)], NAVY, 1.4, '#e3f2fd')
    pl.curve(lambda x: x * x / 4, -4.4, 6.6)
    pl.curve(lambda x: -x * x / 3, -3.8, 3.8)
    pl.seg((-3.6, -5.4), (0.6, 11.4), '#111', 1.8)
    pl.lab((-3.3, 6.2), '①', size=15)
    pl.lab((0.9, 10.9), 'y＝4x＋9', 0, 0, 12, anchor='start')
    pl.lab((3.6, -4.9), 'y＝ax²', 0, 0, 12, anchor='start')
    pl.seg(D3_, A3, '#111', 1.6)
    pl.seg(A3, B3, '#111', 1.6)
    pl.seg(C3, B3, '#111', 1.6)
    if st == 1:
        pl.seg((-3, 0), C3, '#888', 1.2, '4,3')
        pl.seg((3, 0), B3, '#888', 1.2, '4,3')
        pl.lab((0, -3), '3', -8, -6, 14, RED, bold=True)
        pl.lab((-1.5, -3), '3', 0, 16, 14, RED, bold=True)
        pl.lab((1.5, -3), '3', 0, 16, 14, RED, bold=True)
        pl.lab((3, 9), '6', 0, -8, 14, RED, bold=True)
    if st >= 3:
        pl.seg(A3, C3, ORG, 1.4, '5,4')
        pl.seg(B3, D3_, ORG, 1.4, '5,4')
        pl.pt(G3, 'G(3/2, 3)'.replace('3/2', '1.5') if False else 'G', 12, -4, ORG, 14)
        pl.seg((-3.6, 4 / 7 * -3.6 + 15 / 7), (7.2, 4 / 7 * 7.2 + 15 / 7), RED, 2.4)
    pl.pt(D3_, 'D(0, 9)' if st else 'D', -34 if st else -12, -8, size=13)
    pl.pt(A3, 'A(6, 9)' if st else 'A', 10, -10, size=13)
    pl.pt(B3, 'B(3, −3)' if st >= 1 else 'B', 18, 14, size=13)
    pl.pt(C3, 'C(−3, −3)' if st >= 1 else 'C', -28, 14, size=13)
    pl.pt(E3, 'E(−2, 1)' if st >= 3 else 'E', -30 if st >= 3 else -12, -8, RED if st >= 3 else '#111', 13)
    return pl.svg()


def fig_pg():
    A, B, C, D = (40, 20), (150, 20), (120, 90), (10, 90)
    Gp = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
    s = poly([A, B, C, D], '#e3f2fd', NAVY, 1.6)
    s += line(A, C, ORG, 1.4, '4,3') + line(B, D, ORG, 1.4, '4,3')
    s += line((70, 8), (90, 102), RED, 2.2)
    s += dot(Gp, 3.5, ORG)
    return svg(165, 110, s)


Q3 = '右の図のように，放物線 \\(y=\\dfrac{1}{4}x^{2}\\)……①上に x 座標が正である点 A があり，放物線 \\(y=ax^{2}\\ (a<0)\\) 上に 2 点 B，C がある。点 C を通る直線 \\(y=4x+9\\) と，y 軸との交点を D，放物線①との交点のうち x 座標が負である点を E とする。2 点 A，D の y 座標は等しく，四角形 ABCD は平行四辺形であるとき，次の各問いに答えよ。'


def p31():
    h = Q('大問3(1)(2)', '関数', 'A と D の y 座標、平行四辺形の向かいの辺', Q3 + '<br>(1) 点 A の x 座標を求めよ。　(2) a の値を求めよ。',
          '(1) ' + m('6') + '　(2) ' + m(r'a=-\dfrac13'), f3(0), 52, daimon=D3)
    h += kata(['D は y＝4x＋9 の切片 → D(0, 9)、A も y＝9', '平行四辺形 → BC＝AD、BC も横にまっすぐ', 'B, C は y 軸について左右対称 → C の x 座標'])
    s1 = step(1, '(1) A の x 座標', calc([
        (r'D(0,\ 9)', '切片が 9'),
        (r'9=\dfrac14x^2\ \to\ x^2=36\ \to\ x=\pm6', ''),
        (r'x=6', 'A の x 座標は正'),
    ]))
    s2 = step(2, '(2) BC＝AD＝6 から C', calc([
        (r'AD=6-0=6\ \to\ BC=6', '平行四辺形の向かいの辺は等しい'),
        (r'C\text{ の } x=-3,\ B\text{ の } x=3', 'y 軸から左右に 3 ずつ'),
        (r'y=4\times(-3)+9=-3\ \to\ C(-3,\ -3)', 'C は直線の上'),
        (r'-3=a\times(-3)^2\ \to\ 9a=-3\ \to\ a=-\dfrac13', 'C は y＝ax² の上'),
    ]), f3(1), 52)
    return problem([h, s1, s2 + miss(['× A の x 座標を ±6 のまま答える → ○ 「x 座標が正」なので 6'])])


def p33():
    h = Q('大問3(3)', '関数', '平行四辺形の面積を 2 等分する直線', '(3) 点 E を通り，四角形 ABCD の面積を 2 等分する直線の方程式を求めよ。', m(r'y=\dfrac47x+\dfrac{15}{7}'))
    h += koushiki('平行四辺形を 2 等分する直線', '<p>平行四辺形の<span class="r">対角線の交点</span>を通る直線は、どの向きでも面積を 2 等分する。</p><p>対角線の交点 ＝ 対角線 AC の中点。</p>', fig_pg(), 40)
    h += kata(['E の座標：①と y＝4x＋9 の連立', 'G＝AC の中点', 'E と G を通る直線の式'])
    s1 = step(1, 'E の座標', calc([
        (r'\dfrac14x^2=4x+9\ \to\ x^2-16x-36=0', '両辺を 4 倍して移項'),
    ]) + '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (pairs(-36, -16, [(1, -36), (2, -18)]), calc([
        (r'(x+2)(x-18)=0', ''), (r'x=-2\ \to\ y=\dfrac14\times4=1', 'x は負'), (r'E(-2,\ 1)', '')])))
    s2 = step(2, '対角線の交点 G', calc([
        (r'x=\dfrac{6+(-3)}{2}=\dfrac32', 'A(6, 9) と C(−3, −3) の中点'),
        (r'y=\dfrac{9+(-3)}{2}=3', ''),
    ]), f3(3), 52)
    s3 = step(3, '直線 EG の式', calc([
        (r'\text{傾き}=\dfrac{3-1}{\dfrac32-(-2)}=\dfrac{2}{\dfrac72}=2\times\dfrac27=\dfrac47', 'y の増加量 ÷ x の増加量 を分数で'),
        (r'1=\dfrac47\times(-2)+b\ \to\ b=\dfrac77+\dfrac87=\dfrac{15}{7}', 'E を代入'),
        (r'y=\dfrac47x+\dfrac{15}{7}', ''),
    ]))
    return problem([h, s1, s2, s3 + miss(['× D や B を通る直線にする → ○ 2 等分する直線は必ず対角線の交点 G を通る'])])


# ====================== 大問4 ======================
H4 = 2 * math.sqrt(7)
V3 = dict(A=(0, 0, 0), B=(4, 0, 0), C=(4, 4, 0), D=(0, 4, 0), O=(2, 2, H4), E=(2, 2, 0), P=(2, 0, 0), Q=(4, 2, 0))
V3['R'] = (2, 1, H4 / 2)
V3['F'] = (2, 1, 0)


def pj(p):
    x, y, z = p
    K = 33
    return (34 + K * (x + 0.55 * y), 228 - K * z - K * 0.36 * y)


def pyr(st=0):
    P = {k: pj(v) for k, v in V3.items()}
    s = ''
    if st == 1:
        s += poly([P['P'], P['B'], P['Q']], '#fff59d', ORG, 1.6, 0.9)
    if st == 2:
        s += poly([P['O'], P['A'], P['E']], '#ffe0b2', ORG, 1.6, 0.7)
    if st == 3:
        s += poly([P['R'], P['P'], P['B']], '#ffcdd2', RED, 1.2, 0.6) + poly([P['R'], P['B'], P['Q']], '#ef9a9a', RED, 1.2, 0.6)
    if st == 4:
        s += poly([P['O'], P['P'], P['E']], '#e1f5fe', BLU, 1.6, 0.7)
    for e in ('OA', 'OB', 'OC', 'AB', 'BC'):
        s += line(P[e[0]], P[e[1]], '#000', 1.8)
    for e in ('OD', 'AD', 'DC'):
        s += line(P[e[0]], P[e[1]], '#000', 1.3, '5,4')
    s += line(P['O'], P['P'], '#000', 1.4)
    s += line(P['P'], P['Q'], RED if st == 1 else '#000', 2.4 if st == 1 else 1.2, None if st == 1 else '4,3')
    if st in (2, 4):
        s += line(P['O'], P['E'], RED, 2, '5,3')
        s += line(P['A'], P['C'], '#555', 1.2, '4,3')
        s += dot(P['E'], 3) + text((P['E'][0] + 10, P['E'][1] + 12), 'E', 13, '#000', 'middle', 'bold')
    if st == 4:
        s += line(P['P'], P['E'], BLU, 1.6) + line(P['R'], P['F'], RED, 2.2, '4,3') + dot(P['F'], 3)
        s += text((P['F'][0] - 4, P['F'][1] + 14), 'F', 13, RED, 'middle', 'bold')
    if st == 3:
        s += line(P['R'], P['B'], RED, 1.6) + line(P['R'], P['Q'], RED, 1.6, '4,3')
    for k in 'PQR':
        s += dot(P[k], 3)
    off = dict(O=(0, -10), A=(-12, 4), B=(8, 14), C=(12, 0), D=(-12, -4), P=(0, 16), Q=(12, 10), R=(12, -2))
    for k, (dx, dy) in off.items():
        s += text((P[k][0] + dx, P[k][1] + dy), k, 14, '#000', 'middle', 'bold')
    s += text(((P['O'][0] + P['A'][0]) / 2 - 12, (P['O'][1] + P['A'][1]) / 2), '6', 14, NAVY, 'middle', 'bold')
    s += text(((P['A'][0] + P['P'][0]) / 2, P['A'][1] + 14), '2', 13, NAVY, 'middle', 'bold') + text(((P['P'][0] + P['B'][0]) / 2, P['A'][1] + 14), '2', 13, NAVY, 'middle', 'bold')
    return svg(300, 245, s)


def top(st=0):
    """真上から見た図（見取図と同じ向き：A 左下・B 右下・C 右上・D 左上）"""
    k = 34
    o = (30, 175)
    T = lambda x, y: (o[0] + k * x, o[1] - k * y)
    A, B, C, D, E, P, Q = T(0, 0), T(4, 0), T(4, 4), T(0, 4), T(2, 2), T(2, 0), T(4, 2)
    s = poly([A, B, C, D], '#fff', '#000', 1.8)
    if st == 1:
        s += poly([P, B, Q], '#fff59d', ORG, 1.6) + line(P, Q, RED, 2.6) + rightmark(B, P, Q, 9)
        s += text(((P[0] + B[0]) / 2, B[1] + 16), '2', 14, NAVY, 'middle', 'bold') + text((B[0] + 12, (B[1] + Q[1]) / 2), '2', 14, NAVY, 'middle', 'bold')
        s += text(((P[0] + Q[0]) / 2 - 14, (P[1] + Q[1]) / 2 - 8), '2√2', 14, RED, 'middle', 'bold')
    if st == 2:
        s += line(A, C, ORG, 2.4) + line(B, D, '#999', 1.2, '4,3')
        s += text(((A[0] + E[0]) / 2 + 18, (A[1] + E[1]) / 2 + 6), '2√2', 14, ORG, 'middle', 'bold')
        s += text(((A[0] + B[0]) / 2, B[1] + 16), '4', 14, NAVY, 'middle', 'bold')
    for p, n, dx, dy in ((A, 'A', -10, 12), (B, 'B', 10, 12), (C, 'C', 10, -6), (D, 'D', -10, -6), (P, 'P', 0, 16), (Q, 'Q', 12, 4)):
        s += dot(p, 2.6) + text((p[0] + dx, p[1] + dy), n, 14, '#000', 'middle', 'bold')
    s += dot(E, 3) + text((E[0] + 10, E[1] - 8), 'E', 13, '#000', 'middle', 'bold')
    return svg(200, 200, s)


def tri_oae():
    O, A, E = (130, 20), (30, 200), (130, 200)
    s = poly([O, A, E], '#ffe0b2', ORG, 1.8) + rightmark(E, O, A, 10)
    s += text((O[0], O[1] - 8), 'O', 14, '#000', 'middle', 'bold') + text((A[0] - 10, A[1] + 6), 'A', 14, '#000', 'middle', 'bold') + text((E[0] + 10, E[1] + 6), 'E', 14, '#000', 'middle', 'bold')
    s += text((66, 104), '6', 15, NAVY, 'middle', 'bold') + text((80, 218), '2√2', 15, NAVY, 'middle', 'bold') + text((158, 112), '2√7', 15, RED, 'middle', 'bold')
    return svg(190, 228, s)


def tri_ope():
    O, P, E = (40, 20), (170, 200), (40, 200)
    R, F = ((O[0] + P[0]) / 2, (O[1] + P[1]) / 2), ((E[0] + P[0]) / 2, 200)
    s = poly([O, P, E], '#e1f5fe', BLU, 1.8) + rightmark(E, O, P, 10)
    s += poly([R, F, P], '#ffcdd2', RED, 1.6, 0.8) + line(R, F, RED, 2.4) + rightmark(F, R, P, 8, RED)
    s += line(O, E, '#000', 2.4)
    for p, n, dx, dy in ((O, 'O', 0, -8), (P, 'P', 10, 6), (E, 'E', -10, 6), (R, 'R', 12, -4), (F, 'F', 0, 16)):
        s += dot(p, 2.6) + text((p[0] + dx, p[1] + dy), n, 14, '#000', 'middle', 'bold')
    s += text((O[0] - 18, 110), '2√7', 14, NAVY, 'middle', 'bold') + text((F[0] - 14, 128), '√7', 14, RED, 'middle', 'bold')
    s += tick(O, R, 1, RED) + tick(R, P, 1, RED)
    return svg(200, 222, s)


Q4 = '右の図のように，1 辺の長さが 4cm の正方形 ABCD を底面とし，OA＝OB＝OC＝OD＝6cm の正四角すい O－ABCD がある。辺 AB，BC の中点をそれぞれ P，Q とする。また，線分 OP の中点を R とする。'


def p41():
    h = Q('大問4(1)', '空間図形', '底面の直角二等辺三角形', Q4 + '<br>(1) 線分 PQ の長さを求めよ。', m(r'2\sqrt2') + ' cm', pyr(0), 60, daimon=D4)
    h += kata(['P, Q は辺の中点 → BP＝BQ＝2', 'PQ は底面の上 → 真上から見た図で考える', '△PBQ は直角二等辺三角形（1：1：√2）'])
    s1 = step(1, '見取図で △PBQ を見つける', '<p>黄色の三角形は底面 ABCD の上にある。</p>', pyr(1), 60)
    s2 = step(2, '真上から見た図（同じ向き）で計算', calc([
        (r'BP=BQ=\dfrac{4}{2}=2', '中点'),
        (r'PQ^2=2^2+2^2=8', '三平方の定理（∠B＝90°）'),
        (r'PQ=\sqrt8=2\sqrt2', '1：1：√2 でも OK'),
    ]), top(1), 46)
    return problem([h, s1, s2 + miss(['× PQ＝4 の半分で 2 → ○ PQ はななめの線。三平方の定理で求める'])])


def p42():
    h = Q('大問4(2)', '空間図形', '正四角すいの高さ', '(2) 正四角すい O－ABCD の体積を求めよ。', m(r'\dfrac{32\sqrt7}{3}') + ' cm³')
    h += SANHEI
    h += koushiki('すい体の体積', r'<p style="font-size:13pt">体積 ＝ 底面積 × 高さ × \(\dfrac13\)</p>')
    h += kata(['O から底面に垂線 OE → E は対角線の交点（真ん中）', 'AE は対角線 AC の半分', '△OAE で三平方の定理 → 高さ OE'])
    s1 = step(1, '高さ OE を見取図にかく', '<p>赤い点線 OE が高さ。オレンジの △OAE は E が直角。</p>', pyr(2), 60)
    s2 = step(2, '真上から見て AE', calc([
        (r'AC=4\sqrt2', '正方形の対角線（1：1：√2）'),
        (r'AE=\dfrac{4\sqrt2}{2}=2\sqrt2', ''),
    ]), top(2), 44)
    s3 = step(3, '△OAE を取り出して OE', calc([
        (r'OE^2+(2\sqrt2)^2=6^2', '三平方の定理'),
        (r'OE^2=36-8=28', ''),
        (r'OE=\sqrt{28}=2\sqrt7', '28＝2×2×7'),
    ]), tri_oae(), 36)
    s4 = step(4, '体積', calc([(r'4\times4\times2\sqrt7\times\dfrac13=\dfrac{32\sqrt7}{3}', '')]))
    return problem([h, s1, s2, s3, s4 + miss(['× 高さを OA＝6 にする → ○ 高さは底面に垂直な OE'])])


def p43():
    h = Q('大問4(3)', '空間図形', '中点で高さが半分', '(3) 四面体 R－PBQ の体積を求めよ。', m(r'\dfrac{2\sqrt7}{3}') + ' cm³')
    h += kata(['底面 △PBQ、高さは R から底面への垂線 RF', 'R は OP の中点 → RF は OE の半分', '△PBQ＝2 × 2 ÷ 2 を分数で'])
    s1 = step(1, '四面体 R－PBQ を見取図で', '<p>赤い立体が四面体 R－PBQ。底面は △PBQ（(1) の黄色）。</p>', pyr(3), 60)
    s2 = step(2, '△OPE を取り出して高さ RF', '<p>R から底面に垂線 RF をひくと RF∥OE。R は OP の中点なので、F も PE の中点。</p>' + calc([
        (r'RF:OE=RP:OP=1:2', '△RPF∽△OPE'),
        (r'RF=\dfrac{2\sqrt7}{2}=\sqrt7', ''),
    ]), tri_ope(), 38)
    s3 = step(3, '体積', calc([
        (r'\triangle PBQ=\dfrac{2\times2}{2}=2', ''),
        (r'2\times\sqrt7\times\dfrac13=\dfrac{2\sqrt7}{3}', ''),
    ]), pyr(4), 50)
    return problem([h, s1, s2, s3 + miss(['× 高さを RP（OP の半分）にする → ○ 高さは底面に垂直な RF'])])


PROBS = [p11(), p12(), p13(), p14(), p15(), p21(), p22(), p23(), p24(), p25(), p31(), p33(), p41(), p42(), p43()]
