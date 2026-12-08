# -*- coding: utf-8 -*-
"""東京農業大学第三高校 2024年度 第1回 数学 くわしい解説"""
from nl import *

TITLE = '東京農業大学第三高校 2024年度 第1回 数学 くわしい解説'
COVER = ''
D1 = '大問1　計算（小問集合）'
D2 = '大問2　小問集合（連立方程式・2次方程式・角度・確率・資料）'
D3 = '大問3　2 つの放物線と三角形の面積'
D4 = '大問4　円の 12 等分と回転体'


# ====================== 大問1 ======================
def p11():
    h = Q('大問1(1)', '正負の数', '{ } の中 → わり算',
          r'\(\{-4^{2}+(-2)^{2}\}\div(-3)\) を計算せよ。', m('4') + '（⑤）', daimon=D1,
          cho=['-12', r'-\frac{20}{3}', '-6', '-4', '4', '6', r'\frac{20}{3}', '12'])
    h += junban(['累乗を計算する（−4² と (−2)² のちがいに注意）', '{ } の中を計算する', 'わり算は分数にして計算する'])
    s = step(1, '累乗 → { } の中 → わり算', calc([
        (r'\{-4^2+(-2)^2\}\div(-3)', ''),
        (r'=\{-16+4\}\div(-3)', '−4²＝−(4×4)、(−2)×(−2)＝4'),
        (r'=\dfrac{-12}{-3}=4', '− どうしで ＋'),
    ]))
    return problem([h, s + miss([r'× \(-4^2=16\) → ○ 2 乗するのは 4 だけ。−16'])], pack=True)


def p12():
    h = Q('大問1(2)', '式の計算', 'わり算が 2 つある単項式',
          r'\(\left(-\dfrac{2}{3}a^{2}b\right)\div(-2a)\div\dfrac{1}{9}ab\) を計算せよ。', m('3') + '（④）',
          cho=['-3a', '3a', '-3', '3', r'-\frac{1}{3a}', r'\frac{1}{3a}', r'-\frac13', r'\frac13'])
    h += junban(['− の数を数えて符号を決める（2 個 → ＋）', '÷ のうしろはひっくり返して ×（\\(\\dfrac19ab=\\dfrac{ab}{9}\\)）', '1 本の分数にして約分'])
    s1 = step(1, 'ひっくり返して 1 本の分数に', calc([
        (r'\dfrac{2a^2b}{3}\times\dfrac{1}{2a}\times\dfrac{9}{ab}', '− が 2 個 → ＋。÷(−2a) → ×(1/2a)'.replace('(1/2a)', '分母に 2a')),
        (r'=\dfrac{2a^2b\times9}{3\times2a\times ab}', ''),
    ]))
    s2 = step(2, '約分', calc([
        (r'\text{数：}\dfrac{2\times9}{3\times2}=3', ''),
        (r'\text{文字：}\dfrac{a\times a\times b}{a\times a\times b}=1', '全部消える'),
        (r'\text{答え：}3', ''),
    ]))
    return problem([h, side(s1, s2) + miss([r'× \(\div\dfrac19ab\) を \(\times\dfrac{9}{1}ab\) とする → ○ ab も分母へ：\(\times\dfrac{9}{ab}\)'])], pack=True)


def p13():
    h = Q('大問1(3)', '平方根', '√ をまとめてかける',
          r'\(\sqrt{6}(5\sqrt{2}-\sqrt{18})\times\dfrac{24}{\sqrt{3}}\) を計算せよ。', m('96') + '（②）',
          cho=['48', '96', '-48', '-96', r'48\sqrt3', r'96\sqrt3', r'-48\sqrt3', r'-96\sqrt3'])
    h += junban([r'\(\sqrt{18}\) をはしご算で \(3\sqrt2\) にして、( ) の中を先に計算', r'\(\dfrac{24}{\sqrt3}\) を有理化する', 'かけ算する'])
    s1 = step(1, '( ) の中を計算', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (
        ladder(18, [3, 3]), calc([(r'\sqrt{18}=3\sqrt2', ''), (r'5\sqrt2-3\sqrt2=2\sqrt2', '')])))
    s2 = step(2, '有理化してかける', calc([
        (r'\dfrac{24}{\sqrt3}=\dfrac{24\sqrt3}{3}=8\sqrt3', ''),
        (r'\sqrt6\times2\sqrt2\times8\sqrt3', ''),
        (r'=16\sqrt{6\times2\times3}', ''),
        (r'=16\sqrt{36}=16\times6=96', ''),
    ]))
    return problem([h, side(s1, s2) + miss([r'× \(\sqrt{36}\) のまま残す → ○ \(\sqrt{36}=6\)'])], pack=True)


def p14():
    h = Q('大問1(4)', '式の値', '展開して整理してから代入',
          r'\(a=\dfrac{1}{6}\) のとき，\((3a-4)^{2}-9a(a-2)\) の値を求めよ。', m('15') + '（⑤）',
          cho=['17', '13', '-10', '19', '15', '23', '-22', '9'])
    h += junban(['(3a−4)² を 4 回かけて展開', '−9a(a−2) を分配法則ではずす', 'まとめると a² が消える → 代入'])
    s1 = step(1, '展開して整理', calc([
        (r'(3a-4)(3a-4)=9a^2-12a-12a+16=9a^2-24a+16', '4 回かける'),
        (r'-9a(a-2)=-9a^2+18a', '−9a を両方にかける'),
        (r'9a^2-24a+16-9a^2+18a=-6a+16', 'a² が消える'),
    ]))
    s2 = step(2, '代入', calc([(r'-6\times\dfrac16+16=-1+16=15', '')]))
    return problem([h, s1, s2 + miss([r'× \(-9a\times(-2)=-18a\) → ○ − どうしで ＋18a'])])


def p15():
    h = Q('大問1(5)', '式の計算', '分数の式を 3 つ通分',
          r'\(\dfrac{2x-y}{3}-\dfrac{3x-y}{4}+\dfrac{x+y}{6}\) を計算せよ。', m(r'\dfrac{x+y}{12}') + '（①）',
          cho=[r'\frac{x+y}{12}', r'\frac{19x-5y}{12}', r'\frac{x-5y}{12}', r'-\frac{x+y}{12}', r'-\frac{x+y}{4}', r'-\frac{x-y}{4}', r'\frac{5x-3y}{4}', r'-\frac{5x-3y}{4}'])
    h += junban(['分母 3・4・6 を 12 にそろえる', '分子のかっこを分配法則ではずす', 'x どうし、y どうしをまとめる'])
    s1 = step(1, '12 に通分', calc([(r'=\dfrac{4(2x-y)-3(3x-y)+2(x+y)}{12}', '分母 3 は ×4、4 は ×3、6 は ×2')]))
    s2 = step(2, '分配法則', bunpai([('4', 'c1'), ('(', ''), ('2x', 't1'), ('−y', 't1'), (')', ''), ('−3', 'c2'), ('(', ''), ('3x', 't2'), ('−y', 't2'), (')', ''), ('+2', 'c3'), ('(', ''), ('x', 't3'), ('+y', 't3'), (')', '')], fs=22) + calc([
        (r'=\dfrac{8x-4y-9x+3y+2x+2y}{12}=\dfrac{x+y}{12}', 'x：8−9＋2＝1、y：−4＋3＋2＝1'),
    ]))
    return problem([h, s1, s2 + miss([r'× \(-3(3x-y)=-9x-3y\) → ○ \(-3\times(-y)=+3y\)'])])


# ====================== 大問2 ======================
def p21():
    h = Q('大問2(1)', '連立方程式', '解を代入して a, b を求める',
          r'連立方程式 \(\begin{cases}ax+by=5\\bx+2y=4\end{cases}\) の解が \(x=2\)，\(y=-1\) であるとき，\(a^{2}-b^{2}\) の値を求めよ。', m('7'), daimon=D2)
    h += kata(['x＝2、y＝−1 を 2 つの式に代入する', '下の式から b、上の式から a', 'a²−b² を計算する'])
    s1 = step(1, '代入して b → a', calc([
        (r'b\times2+2\times(-1)=4\ \to\ 2b=6\ \to\ b=3', '下の式'),
        (r'a\times2+\fcolorbox{#c00000}{#ffebee}{$3$}\times(-1)=5\ \to\ 2a=8\ \to\ a=4', '上の式に b＝3'),
        (r'a^2-b^2=16-9=7', ''),
    ]))
    return problem([h, s1 + miss(['× x と y を入れかえて代入する → ○ x＝2、y＝−1 の場所をよく見る'])], pack=True)


def p22():
    h = Q('大問2(2)', '2次方程式の利用', '比の式から 2次方程式',
          'ある自然数 N がある。N を 2 乗して 4 ひいた数と，N を 2 倍して 1 たした数の比が 3：1 となる。このとき，自然数 N を求めよ。', m('N=7'))
    h += kata(['言葉の比の下に、式の比を書く', '外側どうしの積 ＝ 内側どうしの積', '( )( ) にして自然数を選ぶ'])
    s1 = step(1, '比の式を作る', ratio(['2乗して4ひく', '2倍して1たす', '3', '1'], ['N²−4', '2N＋1', '3', '1']) + calc([
        (r'(N^2-4)\times1=(2N+1)\times3', ''),
        (r'N^2-4=6N+3\ \to\ N^2-6N-7=0', '移項'),
    ]))
    s2 = step(2, '組をさがす', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (
        pairs(-7, -6, [(1, -7)]), calc([(r'(N+1)(N-7)=0', ''), (r'N=-1,\ 7\to N=7', '自然数')])))
    return problem([h, s1, s2 + miss(['× 3(N²−4)＝2N＋1 と逆にする → ○ 外側どうし・内側どうしをかける'])])


# ---- ひし形 ----
def _rh():
    c, s_ = math.cos(math.radians(38)), math.sin(math.radians(38))
    B = (0, 0); A = (c, s_); C = (c, -s_); D = (2 * c, 0)
    be = 2 * math.cos(math.radians(76))
    E = (be * c, be * s_)
    return dict(A=A, B=B, C=C, D=D, E=E)


RH = _rh()
GH = G(-0.15, 1.72, -0.75, 0.75, 290, 26)


def f23(st=0):
    P = {k: GH(v) for k, v in RH.items()}
    s = ''
    if st == 3:
        s += poly([P['C'], P['D'], P['E']], '#e3f2fd', BLU, 1, 0.7)
    s += poly([P['A'], P['B'], P['C'], P['D']], 'none', '#000', 1.8) + line(P['E'], P['C']) + line(P['E'], P['D'])
    cen = GH((0.79, 0))
    for k in 'ABCD':
        s += lab(P[k], k, cen, 13)
    s += text((P['E'][0] - 12, P['E'][1] - 6), 'E', 14, '#000', 'middle', 'bold')
    s += tick(P['B'], P['C'], 1, RED) + tick(P['E'], P['C'], 1, RED)
    if st >= 3:
        s += tick(P['C'], P['D'], 1, RED)
    s += angn(P['B'], P['E'], P['C'], 26, '#000', '76°', (P['B'][0] + 10, P['B'][1] + 56))
    if st >= 1:
        s += angn(P['E'], P['B'], P['C'], 22, ORG, '76°', (P['E'][0] - 40, P['E'][1] + 52), 1)
    if st >= 2:
        s += angn(P['C'], P['E'], P['D'], 26, ORG, '76°', (P['C'][0] + 58, P['C'][1] - 4), 2) + parallel_mark(P['B'], P['A'], 0.75, BLU) + parallel_mark(P['C'], P['D'], 0.5, BLU)
    if st >= 3:
        s += angn(P['D'], P['C'], P['E'], 30, BLU, '52°', (P['D'][0] - 8, P['D'][1] + 58), 3)
    if st >= 4:
        s += angn(P['D'], P['A'], P['C'], 46, RED, '76°', (P['D'][0] + 6, P['D'][1] - 70), 4)
        s += angn(P['D'], P['A'], P['E'], 62, RED, '24°', (P['D'][0] - 76, P['D'][1] - 74), 5, fill='#ffcdd2')
    return GH.svg(s)


def p23():
    h = Q('大問2(3)', '平行線と角', 'ひし形と二等辺三角形',
          '右の図の四角形 ABCD はひし形である。CB＝CE，∠EBC＝76° のとき，∠ADE の大きさを求めよ。', m(r'24^\circ'), f23(0), 62)
    h += NITON
    h += kata(['CB＝CE → △BCE は二等辺三角形 → ∠BEC＝76°（①）', 'AB∥DC → 錯角で ∠DCE＝76°（②）', 'CE＝CB＝CD → △CDE も二等辺三角形 → ∠CDE（③）', 'ひし形の向かい合う角 ∠ADC＝76°（④）から ③ をひく（⑤）'])
    h += '<p class="g">図の ①〜⑤ は、わかった順の番号です。</p>'
    s1 = step(1, '① △BCE の底角', calc([(r'\angle BEC=\angle EBC=76^\circ', 'CB＝CE の二等辺三角形')]), f23(1), 62)
    s2 = step(2, '② 平行線の錯角', calc([(r'\angle DCE=\angle BEC=76^\circ', 'AB∥DC（ひし形）')]), f23(2), 62)
    s3 = step(3, '③ △CDE の底角', calc([
        (r'CD=CB=CE', 'ひし形の辺は全部等しい'),
        (r'\angle CDE=\dfrac{180^\circ-76^\circ}{2}=\dfrac{104^\circ}{2}=52^\circ', ''),
    ]), f23(3), 62)
    s4 = step(4, '④⑤ ∠ADE を求める', calc([
        (r'\angle ADC=\angle ABC=76^\circ', 'ひし形の向かい合う角'),
        (r'\angle ADE=76^\circ-52^\circ=24^\circ', ''),
    ]), f23(4), 62)
    return problem([h, s1, s2, s3, s4 + miss(['× △CDE を二等辺三角形と気づかない → ○ CE＝CB、CB＝CD なので CE＝CD'])])


def p24():
    h = Q('大問2(4)', '確率', 'まちがっている確率をさがす',
          '次の①から④の確率に関する記述について，その確率が間違っているものを 1 つ選び，その正しい確率を求めよ。<br>'
          '① 3 枚の硬貨を同時に投げるとき，すべて表になる確率は \\(\\dfrac18\\) である。<br>'
          '② 2 個のさいころを同時に投げるとき，目の和が 10 以上になる確率は \\(\\dfrac16\\) である。<br>'
          '③ 袋の中に，白玉 3 個と赤玉 2 個が入っている。この袋の中から同時に 2 個玉を取り出すとき，2 個とも白玉である確率は \\(\\dfrac14\\) である。<br>'
          '④ 当たりくじ 2 本を含む 5 本のくじがある。このくじを 1 本ずつ連続で 2 本引く。引いたくじはもとに戻さないとき，2 本とも当たりくじを引く確率は \\(\\dfrac{1}{10}\\) である。',
          '間違っているもの ③、正しい確率 ' + m(r'\dfrac{3}{10}'))
    h += kata(['1 つずつ、樹形図や表を全部かいて確かめる', '玉やくじは区別して名前をつける（白1・白2・白3、赤1・赤2）', '「同時に取り出す」は順番を考えない（白1白2 と 白2白1 は同じ）'])
    t1, c1, n1 = ctree([['表', '裏']] * 3, lambda p: p == ['表'] * 3, heads=['1枚目', '2枚目', '3枚目'], dx=56)
    assert (c1, n1) == (1, 8)
    s1 = step(1, '① 硬貨 3 枚 → 正しい', '<div class="sflex"><div style="width:72mm">%s</div><div class="stx">%s</div></div>' % (t1, calc([(r'\dfrac{1}{8}', '8 通りのうち 表表表 の 1 通り ○')])))
    tb, c2 = val_table('1個目＼2個目', lambda a, b: a + b, lambda a, b: a + b >= 10)
    assert c2 == 6
    s2 = step(2, '② さいころ 2 個 → 正しい', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (tb, calc([(r'\dfrac{6}{36}=\dfrac16', '和が 10, 11, 12 のマスに赤○')])))
    balls = ['白1', '白2', '白3', '赤1', '赤2']
    t3, c3, n3 = ctree([balls[:4], lambda p: balls[balls.index(p[0]) + 1:]], lambda p: p[0][0] == '白' and p[1][0] == '白', rh=19, dx=64, heads=['1個目', '2個目'])
    assert (c3, n3) == (3, 10)
    s3 = step(3, '③ 白玉 3・赤玉 2 から同時に 2 個 → <span class="r">まちがい</span>', '<p>同時に取り出す → 組み合わせ（白1白2 と 白2白1 は同じなので、前にある玉より右の玉だけ）</p><div class="sflex"><div style="width:62mm">%s</div><div class="stx">%s</div></div>' % (t3, calc([
        (r'\text{全部}=10\ \text{通り}', ''), (r'\text{白白}=3\ \text{通り}', ''), (r'\dfrac{3}{10}\ \ (\ne\dfrac14)', '4 分の 1 ではない → まちがい')])))
    kuji = ['当1', '当2', 'は1', 'は2', 'は3']
    t4, c4, n4 = ctree([kuji, lambda p: [k for k in kuji if k != p[0]]], lambda p: p[0][0] == '当' and p[1][0] == '当', rh=15, dx=60, fs=13, heads=['1本目', '2本目'])
    assert (c4, n4) == (2, 20)
    s4 = step(4, '④ くじ（もとに戻さない）→ 正しい', '<div class="sflex"><div style="width:58mm">%s</div><div class="stx">%s</div></div>' % (t4, calc([
        (r'\text{全部}=5\times4=20\ \text{通り}', '2 本目は残り 4 本'), (r'\dfrac{2}{20}=\dfrac{1}{10}', '当当 は 2 通り')])))
    return problem([h, s1, s2, s3, s4 + miss(['「同時に取り出す」は順番なし、「1 本ずつ連続で」は順番あり。樹形図のかき方を変える'])], nocol=True)


def fig_hist(hl=False):
    v = [3, 5, 5, 1, 2, 6, 2, 1]
    x0, y0, cw, ch = 36, 182, 33, 24
    s = ''
    for k in range(7):
        s += line((x0, y0 - k * ch), (x0 + 8 * cw, y0 - k * ch), '#ddd', 1)
        s += text((x0 - 12, y0 - k * ch), str(k), 12, '#444')
    for i, n in enumerate(v):
        s += poly([(x0 + i * cw, y0), (x0 + (i + 1) * cw, y0), (x0 + (i + 1) * cw, y0 - n * ch), (x0 + i * cw, y0 - n * ch)], '#b0bec5', '#333', 1.3)
        if hl:
            s += text((x0 + i * cw + cw / 2, y0 - n * ch - 10), '%d人' % n, 12, NAVY, 'middle', 'bold')
        s += text((x0 + i * cw + cw / 2, y0 + 13), str(i), 13, '#000')
    s += line((x0, y0), (x0 + 8 * cw, y0), '#000', 1.6) + line((x0, y0), (x0, y0 - 6.6 * ch), '#000', 1.6)
    s += text((x0 + 8 * cw + 16, y0 + 13), '(日)', 11, '#444') + text((x0 - 8, 8), '(人)', 11, '#444')
    return svg(330, 200, s)


def p25():
    h = Q('大問2(5)', 'データの活用', 'ヒストグラムの平均値',
          '右のヒストグラムは，高校生 25 人について，ある 1 週間における路線バスの利用日数を調査した結果である。この 1 週間の利用日数の平均値を求めよ。', m('3') + ' 日', fig_hist(), 56)
    h += koushiki('平均値', r'<p style="font-size:13pt">平均値 ＝ \(\dfrac{\text{データの合計}}{\text{人数}}\)　（日数 × 人数 を全部たして、人数でわる）</p>')
    v = [3, 5, 5, 1, 2, 6, 2, 1]
    tb = '<table class="grid" style="font-size:12pt"><tr><th>日数</th>' + ''.join('<td>%d</td>' % i for i in range(8)) + '<th>合計</th></tr><tr><th>人数</th>' + ''.join(
        '<td>%d</td>' % n for n in v) + '<td>25</td></tr><tr><th>日数×人数</th>' + ''.join('<td>%d</td>' % (i * n) for i, n in enumerate(v)) + '<td class="y">75</td></tr></table>'
    s1 = step(1, '棒の高さを読んで、日数×人数 を表に', '<div style="width:62%%">%s</div>' % fig_hist(True) + tb + calc([
        (r'0+5+10+3+8+30+12+7=75', '利用日数の合計'),
        (r'\dfrac{75}{25}=3', '25 人でわる'),
    ]))
    return problem([h, s1 + miss(['× 日数 0〜7 の平均（3.5）を答える → ○ 人数をかけてから合計する'])])


# ====================== 大問3 ======================
def pl_(pl, p):
    return (pl.X(p[0]), pl.Y(p[1]))


def f3(st=0):
    pl = Plane(270, 290, -5.4, 4.2, -7.4, 5.6)
    A, B, C, O = (2, 1), (2, -2), (-4, 4), (0, 0)
    if st == 2:
        pl.poly([pl_(pl, p) for p in (C, A, B)], ORG, 1, '#ffe0b2')
        pl.poly([pl_(pl, p) for p in (O, A, B)], BLU, 1, '#bbdefb')
    if st == 3:
        pl.poly([pl_(pl, p) for p in (O, B, (0, -6))], RED, 1, '#ffcdd2')
    pl.curve(lambda x: x * x / 4, -5, 4.6)
    pl.curve(lambda x: -x * x / 2, -3.6, 3.6)
    pl.lab((3.6, 4.6), '①', size=15)
    pl.lab((3.0, -6.6), '②', size=15)
    pl.seg((-5.2, 5.2), (4.2, -4.2), '#111', 1.8)
    if st >= 2:
        pl.seg(A, B, '#111', 1.6)
        pl.seg(C, A, '#111', 1.6)
        pl.seg(O, A, '#111', 1.6)
    if st == 3:
        pl.seg(O, (0, -6), RED, 3)
        pl.pt((0, -6), 'P(0, −6)', 36, 0, RED, 14)
        pl.lab((1, -6), '高さ 2', 0, 14, 13, BLU, bold=True)
    pl.seg((-4, 0), C, '#888', 1.2, '4,3')
    pl.seg((2, 1), (2, -2), '#888', 1.2, '4,3') if st < 2 else None
    pl.pt(C, 'C(−4, 4)' if st else 'C', 6 if st else -12, -14, size=14)
    pl.pt(A, 'A(2, 1)' if st >= 2 else 'A', 30 if st >= 2 else 12, -8, size=14)
    pl.pt(B, 'B(2, −2)' if st >= 1 else 'B', 34 if st >= 1 else 12, 4, RED if st == 1 else '#111', 14)
    pl.lab((-4, 0), '−4', 0, 13, 13)
    pl.lab((2, 0), '2', 8, 12, 13)
    return pl.svg()


Q3 = '右の図のように，放物線 \\(y=\\dfrac{1}{4}x^{2}\\)……①，\\(y=ax^{2}\\ (a<0)\\)……②がある。①，②上の x 座標が 2 である点をそれぞれ A，B とする。点 B と原点を結んだ直線と，①との原点以外の交点を C とする。点 C の x 座標が −4 であるとき，次の各問いに答えよ。'


def p31():
    h = Q('大問3(1)(2)', '関数', '直線 OC から B を求める', Q3 + '<br>(1) 点 B の y 座標を求めよ。　(2) \\(a\\) の値を求めよ。',
          '(1) ' + m('-2') + '　(2) ' + m(r'a=-\dfrac12'), f3(0), 56, daimon=D3)
    h += kata(['C は①の上 → C の座標', 'B は直線 OC の上 → 直線 OC の式に x＝2', 'B は②の上 → a を求める'])
    s1 = step(1, 'C と直線 OC', calc([
        (r'y=\dfrac14\times(-4)^2=4\ \to\ C(-4,\ 4)', ''),
        (r'\text{傾き}=\dfrac{4}{-4}=-1\ \to\ y=-x', '原点を通る直線'),
        (r'B:\ y=-2\ \to\ B(2,\ -2)', '(1) の答え'),
    ]), f3(1), 58)
    s2 = step(2, '② に B を代入', calc([(r'-2=a\times2^2\ \to\ 4a=-2\ \to\ a=-\dfrac12', '(2) の答え')]))
    return problem([h, s1, s2 + miss(['× B を①の上の点とする → ○ B は②と直線 OC の上'])])


def p33():
    h = Q('大問3(3)', '関数', '面積が等しくなる点 P', '(3) y 軸上に y 座標が負である点 P をとる。△AOC と △BOP の面積が等しくなるとき，点 P の y 座標を求めよ。', m('-6'))
    h += kata(['A(2, 1)、B(2, −2) → AB はたての線で長さ 3', '△AOC ＝ △ACB − △AOB（AB を底辺に）', '△BOP は OP を底辺、高さ 2'])
    s1 = step(1, '△AOC の面積', calc([
        (r'AB=1-(-2)=3', ''),
        (r'\triangle ACB=\dfrac{3\times6}{2}=9', '高さ 2−(−4)＝6（オレンジ＋青）'),
        (r'\triangle AOB=\dfrac{3\times2}{2}=3', '高さ 2（青）'),
        (r'\triangle AOC=9-3=6', 'オレンジだけ'),
    ]), f3(2), 60)
    s2 = step(2, '△BOP＝6 になる P', calc([
        (r'\dfrac{OP\times2}{2}=6\ \to\ OP=6', '底辺 OP、高さは B の x 座標 2'),
        (r'P(0,\ -6)', 'y 座標は負'),
    ]), f3(3), 60)
    return problem([h, s1, s2 + miss(['× 答えを 6 とする → ○ P は y 座標が負の点なので −6'])])


# ====================== 大問4 ======================
R4 = 6
G4 = G(-7.5, 7.6, -7.2, 7.4, 280, 12)
NAMES = 'JKLABCDEFGHI'


def cpt(i):
    a = math.radians(30 * i)
    return (R4 * math.cos(a), R4 * math.sin(a))


PT = {n: cpt(i) for i, n in enumerate(NAMES)}
PT['O'] = (0, 0)
PT['P'] = (6, 12 / math.sqrt(3))
PT['M'] = (3, 0)


def f4(st=0, shade=True):
    P = {k: G4(v) for k, v in PT.items()}
    r = R4 * G4.k
    s = ''
    if shade:
        s += '<path d="M %.1f %.1f L %.1f %.1f A %.1f %.1f 0 0 1 %.1f %.1f Z" fill="%s"/>' % (P['P'][0], P['P'][1], P['L'][0], P['L'][1], r, r, P['J'][0], P['J'][1], '#9e9e9e' if st == 0 else '#ffcdd2')
    if st == 4:
        s += poly([P['O'], P['D'], P['L']], '#bbdefb', BLU, 1.4, 0.8)
        s += '<path d="M %.1f %.1f L %.1f %.1f A %.1f %.1f 0 0 0 %.1f %.1f Z" fill="#fff59d" stroke="%s" stroke-width="1.4" fill-opacity="0.9"/>' % (P['O'][0], P['O'][1], P['J'][0], P['J'][1], r, r, P['L'][0], P['L'][1], ORG)
    s += circle(P['O'], r)
    s += line(P['D'], P['J']) + line(P['D'], P['P']) + line(P['P'], P['J'])
    for n in NAMES:
        s += dot(P[n], 2.8) + lab(P[n], n, P['O'], 13, 13)
    s += text((P['P'][0] + 10, P['P'][1] - 6), 'P', 14, '#000', 'middle', 'bold')
    if st >= 1:
        s += dot(P['O']) + text((P['O'][0], P['O'][1] + 13), 'O', 13, '#000', 'middle', 'bold')
    if st == 1:
        s += line(P['O'], P['L'], BLU, 2) + line(P['O'], P['J'], BLU, 2)
        s += angn(P['O'], P['J'], P['L'], 22, BLU, '60°', (P['O'][0] + 54, P['O'][1] - 70), 1)
        s += angn(P['D'], P['J'], P['L'], 46, RED, '30°', (P['D'][0] + 40, P['D'][1] + 40), 2)
    if st == 2:
        s += rightmark(P['J'], P['D'], P['P'], 9, RED)
        s += text(((P['D'][0] + P['J'][0]) / 2, P['D'][1] + 14), '12', 14, NAVY, 'middle', 'bold')
        s += text(((P['D'][0] + P['P'][0]) / 2 - 10, (P['D'][1] + P['P'][1]) / 2 - 12), '8√3', 14, RED, 'middle', 'bold')
    if st == 3:
        s += line(P['J'], P['L'], RED, 2.6) + rightmark(P['L'], P['J'], P['P'], 8, RED)
        s += text(((P['J'][0] + P['L'][0]) / 2 + 12, (P['J'][1] + P['L'][1]) / 2 + 4), '6', 14, RED, 'middle', 'bold')
    if st == 4:
        s += line(P['L'], P['M'], '#555', 1.4, '4,3') + rightmark(P['M'], P['L'], P['J'], 7)
        s += text((P['M'][0] + 8, P['M'][1] + 13), 'M', 13, '#000', 'middle', 'bold')
    return G4.svg(s)


def f30():
    s = poly([(20, 120), (130, 120), (20, 30)], '#fff', '#000', 1.8) + rightmark((20, 120), (130, 120), (20, 30), 9)
    s += text((10, 78), '1', 15, BLU, 'middle', 'bold') + text((75, 135), '√3', 15, BLU, 'middle', 'bold') + text((88, 66), '2', 15, RED, 'middle', 'bold')
    s += angmark((20, 30), (20, 120), (130, 120), 18, ORG, 1.6) + text((34, 56), '60°', 12, ORG, 'start', 'bold')
    s += angmark((130, 120), (20, 120), (20, 30), 26, ORG, 1.6) + text((92, 112), '30°', 12, ORG, 'middle', 'bold')
    return svg(145, 145, s)


K3060 = koushiki('30°・60°・90° の直角三角形', '<p>正三角形を半分にした形。辺の比は <span class="r">1：2：√3</span>。</p><p>30° の向かいが 1、60° の向かいが √3、斜辺が 2。</p>', f30(), 32)
Q4 = '右の図の点 A から L は，半径 6 の円の円周を 12 等分する点で，点 P は点 J における円の接線と直線 DL の交点である。'


def p41():
    h = Q('大問4(1)', '円', '12 等分した円の円周角', Q4 + '<br>(1) ∠PDJ の大きさを求めよ。', m(r'30^\circ'), f4(0), 56, daimon=D4)
    h += ENSHU
    h += kata(['円周を 12 等分 → となりどうしの中心角は 360°÷12＝30°'.replace('360°÷12＝30°', '\\(\\dfrac{360^\\circ}{12}=30^\\circ\\)'), '弧 JL は 2 つ分 → 中心角 60°', '∠PDJ は弧 JL の円周角 → 半分'])
    s1 = step(1, '中心角 → 円周角', calc([
        (r'\angle JOL=\dfrac{360^\circ}{12}\times2=60^\circ', '① J→K→L の 2 つ分'),
        (r'\angle PDJ=\dfrac{60^\circ}{2}=30^\circ', '② 円周角は中心角の半分'),
    ]), f4(1, False), 62)
    return problem([h, s1 + miss(['× 弧 JL を 1 つ分（30°）として 15° → ○ J から L までは K をはさんで 2 つ分'])])


def p42():
    h = Q('大問4(2)', '三平方の定理', '30°・60°・90° の三角形', '(2) 線分 PD の長さを求めよ。', m(r'8\sqrt3'))
    h += K3060
    h += kata(['接線 PJ は半径に垂直 → ∠PJD＝90°', '∠PDJ＝30° → △PDJ は 1：2：√3', 'DJ＝12（直径）が √3 にあたる'])
    s1 = step(1, 'DJ：PD＝√3：2', calc([
        (r'DJ=6\times2=12', '直径'),
        (r'12:PD=\sqrt3:2', ''),
        (r'\sqrt3\times PD=24\ \to\ PD=\dfrac{24}{\sqrt3}=\dfrac{24\sqrt3}{3}=8\sqrt3', '有理化'),
    ]), f4(2, False), 62)
    return problem([h, s1 + miss(['× DJ を斜辺（2）にする → ○ 斜辺は直角の向かいの PD'])])


def cone(full=True):
    """△PDJ を PD を軸に回した立体。見取図と同じ向き（D 左、P 右上）"""
    Dp = (30, 180)
    L = 220
    ang = 30
    PD = 8 * math.sqrt(3)
    k = L / PD
    DL = 9 * k
    rr = 6 * k
    s = '<g transform="rotate(-%d %.1f %.1f)">' % (ang, Dp[0], Dp[1])
    Lx = Dp[0] + DL
    Px = Dp[0] + L
    s += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#e3f2fd" stroke="%s" stroke-width="1.6" stroke-dasharray="5,4"/>' % (Lx, Dp[1], rr * 0.28, rr, BLU)
    s += poly([Dp, (Lx, Dp[1] - rr), (Px, Dp[1]), (Lx, Dp[1] + rr)], '#bbdefb', BLU, 1.6, 0.45)
    s += poly([Dp, (Lx, Dp[1] + rr), (Px, Dp[1])], '#ffe082', ORG, 2, 0.8)
    s += line(Dp, (Px, Dp[1]), RED, 2, '6,4') + line((Lx, Dp[1]), (Lx, Dp[1] + rr), RED, 2.4)
    s += '</g>'

    def R(x, y):
        a = math.radians(-ang)
        dx, dy = x - Dp[0], y - Dp[1]
        return (Dp[0] + dx * math.cos(a) - dy * math.sin(a), Dp[1] + dx * math.sin(a) + dy * math.cos(a))
    for (x, y), n, dx, dy in (((Dp[0], Dp[1]), 'D', -12, 4), ((Px, Dp[1]), 'P', 10, -6), ((Lx, Dp[1]), 'L', -6, -14), ((Lx, Dp[1] + rr), 'J', 10, 10)):
        q = R(x, y)
        s += text((q[0] + dx, q[1] + dy), n, 15, '#000', 'middle', 'bold')
    q = R(Lx + 10, Dp[1] + rr / 2)
    s += text((q[0] + 8, q[1]), '6', 15, RED, 'middle', 'bold')
    q = R((Dp[0] + Px) / 2, Dp[1] - 8)
    s += text((q[0], q[1] - 8), '軸 PD', 13, RED, 'middle', 'bold')
    return svg(290, 230, s)


def p43():
    h = Q('大問4(3)', '空間図形', '回転体（2 つの円すい）', '(3) △PDJ を直線 PD を軸として 1 回転させてできる立体の体積を求めよ。', m(r'96\sqrt3\pi'))
    h += koushiki('すい体の体積', r'<p style="font-size:13pt">体積 ＝ 底面積 × 高さ × \(\dfrac13\)</p>')
    h += kata(['J から PD に垂直な線をひく → その足が L（DJ は直径なので ∠DLJ＝90°）', '回すと、底面の半径 JL の円すいが 2 つ（D 側と P 側）くっつく', '2 つの高さの合計は DL＋LP＝PD'])
    s1 = step(1, '回転の半径 JL を見つける（平面の図）', calc([
        (r'\angle DLJ=90^\circ', '直径 DJ に対する円周角'),
        (r'JL=\dfrac{12}{2}=6', '△DJL も 30°・60°・90°。30° の向かいは斜辺の半分'),
    ]), f4(3, False), 60)
    s2 = step(2, '回した立体（見取図と同じ向き）', '<p>オレンジの三角形を、赤い点線 PD を軸に回すと、底面（半径 JL＝6 の円）を共有する 2 つの円すいになる。</p>', cone(), 72)
    s3 = step(3, '体積', calc([
        (r'\dfrac13\times\pi\times6^2\times DL+\dfrac13\times\pi\times6^2\times LP', '2 つの円すい'),
        (r'=\dfrac13\times\pi\times36\times(DL+LP)', '共通な部分でくくる'),
        (r'=\dfrac13\times36\pi\times8\sqrt3=96\sqrt3\pi', 'DL＋LP＝PD＝8√3'),
    ]))
    return problem([h, s1, s2, s3 + miss(['× 半径を PJ にする → ○ 軸 PD から J までのきょり（JL）が半径'])])


def p44():
    h = Q('大問4(4)', '面積', '三角形 − 三角形 − おうぎ形', '(4) 線分 PL，PJ と弧 JL で囲まれた影のついた部分の面積を求めよ。', m(r'15\sqrt3-6\pi'))
    h += kata(['影 ＝ △PDJ − △ODL（青）− おうぎ形 OJL（黄）', 'PJ は PD の半分、LM は 1：2：√3 で求める', 'おうぎ形は中心角 60°'])
    s1 = step(1, '図で引き算の形を見る', '<p>△PDJ から、<span style="background:#bbdefb">△ODL</span> と <span style="background:#fff59d">おうぎ形 OJL</span> をとると、赤い部分が残る。</p>', f4(4), 62)
    s2 = step(2, '3 つの面積', calc([
        (r'PJ=\dfrac{8\sqrt3}{2}=4\sqrt3\ \to\ \triangle PDJ=\dfrac{12\times4\sqrt3}{2}=24\sqrt3', 'PJ は斜辺 PD の半分'),
        (r'LM=\dfrac{\sqrt3}{2}\times6=3\sqrt3\ \to\ \triangle ODL=\dfrac{6\times3\sqrt3}{2}=9\sqrt3', '△OLM（∠LOM＝60°）'),
        (r'\text{おうぎ形 OJL}=\pi\times6^2\times\dfrac{60}{360}=6\pi', ''),
    ]))
    s3 = step(3, 'ひく', calc([(r'24\sqrt3-9\sqrt3-6\pi=15\sqrt3-6\pi', '')]))
    return problem([h, s1, s2, s3 + miss(['× △ODL をひき忘れる → ○ 影は円の外側だけ。中の △ODL もとりのぞく'])])


PROBS = [p11(), p12(), p13(), p14(), p15(), p21(), p22(), p23(), p24(), p25(), p31(), p33(), p41(), p42(), p43(), p44()]
