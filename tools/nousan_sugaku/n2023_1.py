# -*- coding: utf-8 -*-
"""東京農業大学第三高校 2023年度 第1回 数学 くわしい解説"""
from nl import *

TITLE = '東京農業大学第三高校 2023年度 第1回 数学 くわしい解説'
COVER = ''
D1 = '大問1　計算・グラフ（小問集合）'
D2 = '大問2　小問集合（2次方程式・連立方程式・確率・円・資料）'
D3 = '大問3　関数 y＝ax² と四角形の面積'
D4 = '大問4　回転体（円すいと半球）'


# ====================== 大問1 ======================
def p11():
    h = Q('大問1(1)', '正負の数', '( ) → 累乗 → わり算 → ひき算',
          r'\((8-3)\div\dfrac{5}{3}-2^{2}\) を計算せよ。', m('-1') + '（⑦）', daimon=D1,
          cho=[r'\frac{13}{3}', r'\frac{37}{3}', '7', r'\frac{85}{3}', r'\frac{13}{5}', r'\frac{53}{5}', '-1', r'-\frac{35}{3}'])
    h += junban(['( ) の中と累乗を先に', '÷ 分数 → ひっくり返して ×', 'ひき算'])
    s = step(1, '順番どおりに', calc([
        (r'(8-3)\div\dfrac53-2^2', ''),
        (r'=5\times\dfrac35-4', '÷5/3 → ×3/5'.replace('÷5/3 → ×3/5', 'ひっくり返して ×')),
        (r'=3-4=-1', ''),
    ]))
    return problem([h, s + miss([r'× 左から順に \(\dfrac53-2^2\) を先に計算する → ○ かけ算・わり算はひき算より先'])], pack=True)


def p12():
    h = Q('大問1(2)', '平方根', '乗法公式は 4 回かける',
          r'\((3+\sqrt{5})^{2}-(2-\sqrt{5})(7+3\sqrt{5})\) を計算せよ。', m(r'15+7\sqrt5') + '（⑤）',
          cho=[r'13+\sqrt5', r'13-5\sqrt5', r'13+5\sqrt5', r'15-7\sqrt5', r'15+7\sqrt5', r'15+3\sqrt5', r'95+7\sqrt5', r'-27+5\sqrt5'])
    h += junban(['(3＋√5)² を 4 回かけて展開', '(2−√5)(7＋3√5) も 4 回かけて展開', 'うしろの式は ( ) をつけたままひく'])
    s1 = step(1, '前の式', calc([
        (r'(3+\sqrt5)(3+\sqrt5)', ''),
        (r'=9+3\sqrt5+3\sqrt5+5=14+6\sqrt5', '√5×√5＝5'),
    ]))
    s2 = step(2, 'うしろの式', calc([
        (r'(2-\sqrt5)(7+3\sqrt5)', ''),
        (r'=14+6\sqrt5-7\sqrt5-15', '−√5×3√5＝−15'),
        (r'=-1-\sqrt5', ''),
    ]))
    s3 = step(3, 'ひく', calc([
        (r'14+6\sqrt5-(-1-\sqrt5)', '( ) をつけたまま'),
        (r'=14+6\sqrt5+1+\sqrt5=15+7\sqrt5', '符号を全部変えてはずす'),
    ]))
    return problem([h, s1, s2, s3 + miss(['× −(−1−√5) を −1−√5 にする → ○ ＋1＋√5'])])


def p13():
    h = Q('大問1(3)', '式の値', '分子と分母を別々に計算',
          r'\(a=-\dfrac{1}{2}\)，\(b=\dfrac{1}{2}\) のとき，\((12a^{2}b-6ab^{2})\div(-3ab)^{2}\) の値を求めよ。', m('4') + '（⑧）',
          cho=[r'\frac13', r'\frac43', r'-\frac43', '0', '1', '2', '3', '4'])
    h += junban(['わる前の式（12a²b−6ab²）に代入', 'わる式（−3ab）² に代入', 'ひっくり返してかける'])
    s1 = step(1, 'わられる式', calc([
        (r'12a^2b=12\times\dfrac14\times\dfrac12=\dfrac32', 'a²＝(−½)²＝¼'.replace('(−½)²＝¼', '+ の 4 分の 1')),
        (r'6ab^2=6\times\left(-\dfrac12\right)\times\dfrac14=-\dfrac34', ''),
        (r'\dfrac32-\left(-\dfrac34\right)=\dfrac64+\dfrac34=\dfrac94', ''),
    ]))
    s2 = step(2, 'わる式 → わり算', calc([
        (r'-3ab=-3\times\left(-\dfrac12\right)\times\dfrac12=\dfrac34', ''),
        (r'\left(\dfrac34\right)^2=\dfrac{9}{16}', ''),
        (r'\dfrac94\times\dfrac{16}{9}=4', 'ひっくり返して ×'),
    ]))
    return problem([h, s1, s2 + miss(['× −(−¾) を −¾ にする → ○ − どうしで ＋'.replace('−(−¾) を −¾', 'ひき算の符号をまちがえる')])])


def p14():
    h = Q('大問1(4)', '式の計算', '分数の式を 3 つ通分',
          r'\(\dfrac{4a-3b}{2}-\dfrac{2a-b}{3}-\dfrac{3a-4b}{4}\) を計算せよ。', m(r'\dfrac{7a-2b}{12}') + '（④）',
          cho=[r'\frac{41a-34b}{12}', r'\frac{25a-26b}{12}', r'\frac{23a-10b}{12}', r'\frac{7a-2b}{12}', r'-\frac{25a-26b}{12}', r'-\frac{23a-10b}{12}', r'-\frac{5a-2b}{6}', r'-\frac{41a-34b}{6}'])
    h += junban(['分母 2・3・4 を 12 にそろえる', '分子のかっこを分配法則ではずす', 'a どうし、b どうしをまとめる'])
    s1 = step(1, '12 に通分', calc([(r'=\dfrac{6(4a-3b)-4(2a-b)-3(3a-4b)}{12}', '2 は ×6、3 は ×4、4 は ×3')]))
    s2 = step(2, '分配法則', bunpai([('6', 'c1'), ('(', ''), ('4a', 't1'), ('−3b', 't1'), (')', ''), ('−4', 'c2'), ('(', ''), ('2a', 't2'), ('−b', 't2'), (')', ''), ('−3', 'c3'), ('(', ''), ('3a', 't3'), ('−4b', 't3'), (')', '')], fs=22) + calc([
        (r'=\dfrac{24a-18b-8a+4b-9a+12b}{12}=\dfrac{7a-2b}{12}', 'a：24−8−9、b：−18＋4＋12'),
    ]))
    return problem([h, s1, s2 + miss([r'× \(-3(3a-4b)=-9a-12b\) → ○ \(-3\times(-4b)=+12b\)'])])


def mini(kind, title):
    pl = Plane(130, 120, -5, 5, -5, 5, pad=8, ticks=False)
    pl.poly([(pl.X(-5), pl.Y(0)), (pl.X(0), pl.Y(0)), (pl.X(0), pl.Y(-5)), (pl.X(-5), pl.Y(-5))], 'none', 0, '#ffcdd2')
    pl.seg((-5, 0), (5, 0), '#111', 1.2)
    pl.seg((0, -5), (0, 5), '#111', 1.2)
    if kind == 1:
        pl.curve(lambda x: x, -5, 5, BLU)
    elif kind == 2:
        pl.curve(lambda x: x / 2 + 1, -5, 5, BLU)
    elif kind == 3:
        pl.curve(lambda x: 2 * x - 3, -5, 5, BLU)
    elif kind == 4:
        pl.curve(lambda x: -3 * x * x / 4, -2.6, 2.6, BLU)
    elif kind == 5:
        pl.curve(lambda x: 10 / x / 2.5, 0.42, 5, BLU)
        pl.curve(lambda x: 10 / x / 2.5, -5, -0.42, BLU)
    elif kind == 6:
        pl.curve(lambda x: -6 / x / 1.5, 0.42, 5, RED)
        pl.curve(lambda x: -6 / x / 1.5, -5, -0.42, RED)
    elif kind == 7:
        pl.seg((-0.4 * 2.5, -5), (-0.4 * 2.5, 5), BLU, 2.2)
    elif kind == 8:
        pl.seg((-5, -4 / 1.3), (5, -4 / 1.3), BLU, 2.2)
    return '<div style="text-align:center;font-size:10.5pt">%s<br>%s</div>' % (title, pl.svg())


def p15():
    h = Q('大問1(5)', '関数', 'グラフが通る場所（左下の部分）',
          r'次の式が表すグラフのうち，x 座標と y 座標がともに負となる点を通らないものを 1 つ選べ。', '⑥',
          cho=['y=x', r'y=\frac12x+1', '2x-y=3', 'y=-3x^2', r'y=\frac{10}{x}', 'xy=-6', r'x=-\frac25', 'y+4=0'])
    h += kata(['x も y も負 → 座標平面の左下（赤い部分）', 'それぞれのグラフをざっとかく（式を y＝ の形に直す）', '左下を通らないものを選ぶ'])
    titles = ['① y＝x', '② y＝½x＋1'.replace('½', ' 2 分の 1 '), '③ y＝2x−3', '④ y＝−3x²', '⑤ y＝10÷x'.replace('10÷x', 'x 分の 10'), '⑥ xy＝−6', '⑦ x＝−0.4', '⑧ y＝−4']
    grid = '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:1mm">' + ''.join(mini(i + 1, t) for i, t in enumerate(titles)) + '</div>'
    s1 = step(1, '8 つのグラフをかいて赤い部分（左下）を見る', grid + calc([
        (r'xy=-6\ \to\ y=-\dfrac{6}{x}', '比例定数が負 → 右上と左下ではなく、左上と右下'),
        (r'\text{左下を通らないのは ⑥}', '①〜⑤、⑦、⑧ はどれも赤い部分を通る'),
    ]))
    return problem([h, s1 + miss(['× ⑤ y＝10/x を選ぶ → ○ x が負なら y も負（例：x＝−2 → y＝−5）。左下を通る'.replace('10/x', 'x 分の 10')])])


# ====================== 大問2 ======================
def p21():
    h = Q('大問2(1)', '2次方程式', '2 つの解が整数になる a',
          r'x についての 2 次方程式 \(x^{2}-ax+24=0\) の 2 つの解が，ともに整数となるような定数 a のうち，2 番目に大きい値を求めよ。', m('a=14'), daimon=D2)
    h += kata(['( )( ) の形 (x−〇)(x−△)＝0 を考える', '〇×△＝24、〇＋△＝a', '「かけて 24」の組を 1×〇、2×〇… と探す'])
    rows = [(1, 24), (2, 12), (3, 8), (4, 6)]
    tb = '<table class="grid" style="font-size:13pt"><tr><th>かけて 24</th><th>たして（＝a）</th></tr>' + ''.join(
        '<tr><td>%d×%d</td><td%s>%d</td></tr>' % (p, q, ' class="y"' if p + q == 14 else '', p + q) for p, q in rows) + '</table>'
    s1 = step(1, '組をさがす', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (tb, calc([
        (r'(x-2)(x-12)=x^2-14x+24', '2 番目に大きいのは 14'),
        (r'a=14', ''),
    ]) + '<p class="g">−1×(−24) などの負の組は、たすと負になるので大きくない。</p>'))
    return problem([h, s1 + miss(['× いちばん大きい 25 を答える → ○ 聞かれているのは「2 番目」'])], pack=True)


def p22():
    h = Q('大問2(2)', '連立方程式', '2 けたの自然数',
          '2 けたの自然数 N は十の位の数が一の位の数の 3 倍より 1 大きくなる。また，N の各位の数の和を 8 倍すると，もとの数と等しくなる。このとき，自然数 N を求めよ。', m('N=72'))
    h += kata(['十の位を x、一の位を y → N＝10x＋y', '2 つの文から 2 つの式', '代入法で解く'])
    s1 = step(1, '2 つの式', calc([
        (r'x=3y+1\ \cdots①', '十の位は一の位の 3 倍より 1 大きい'),
        (r'8(x+y)=10x+y\ \to\ 2x=7y\ \cdots②', '移項して整理'),
    ]))
    s2 = step(2, '①を②に代入', calc([
        (r'2(\fcolorbox{#c00000}{#ffebee}{$3y+1$})=7y', 'x のところに 3y＋1'),
        (r'6y+2=7y\ \to\ y=2', ''),
        (r'x=3\times2+1=7\ \to\ N=72', ''),
    ]))
    return problem([h, s1, s2 + miss(['× N＝x＋y とする → ○ 十の位は 10 倍：N＝10x＋y'])], pack=True)


def p23():
    h = Q('大問2(3)', '確率', '2 つの袋から 1 個ずつ',
          '袋 A には 1 から 5，袋 B には 6 から 10 までの自然数が 1 つずつ書かれた玉が入っている。2 つの袋からそれぞれ 1 つずつ玉を取り出したとき，玉に書かれている数の和が 3 の倍数となる確率を求めよ。', m(r'\dfrac{8}{25}'), fig_bags([1, 2, 3, 4, 5], [6, 7, 8, 9, 10]), 60)
    h += kata(['A 5 個 × B 5 個 → 表は 5×5＝25 マス', '表に和を書く', '3 の倍数（9, 12, 15）に赤○'])
    tb, c = grid_table([1, 2, 3, 4, 5], [6, 7, 8, 9, 10], 'A＼B', lambda a, b: a + b, lambda a, b: (a + b) % 3 == 0, fs=14)
    assert c == 8
    s1 = step(1, '和の表', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (tb, calc([(r'\dfrac{8}{25}', '赤○は 8 マス')])))
    return problem([h, s1 + miss(['× 15 を見落とす → ○ 和は 7〜15。9・12・15 の 3 つ'])], pack=True)


# ---- 円 ----
def cp(d):
    a = math.radians(d)
    return (math.cos(a), math.sin(a))


C5 = dict(A=cp(80), B=cp(180), C=cp(302), D=cp(336), E=cp(0), O=(0, 0))


def _x(p1, p2, p3, p4):
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = p1, p2, p3, p4
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / d
    return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))


C5['F'] = _x(C5['A'], C5['C'], C5['B'], C5['D'])
GC = G(-1.25, 1.3, -1.22, 1.22, 270, 16)


def f24(st=0):
    P = {k: GC(v) for k, v in C5.items()}
    s = circle(P['O'], GC.k)
    for e in ('BE', 'AC', 'BD', 'AE', 'CD'):
        s += line(P[e[0]], P[e[1]])
    if st >= 3:
        s += line(P['A'], P['B'], BLU, 2, '6,4')
    off = dict(A=(2, -12), B=(-12, 4), C=(0, 16), D=(12, 4), E=(12, 4))
    for k, (dx, dy) in off.items():
        s += dot(P[k], 2.6) + text((P[k][0] + dx, P[k][1] + dy), k, 14, '#000', 'middle', 'bold')
    s += dot(P['O']) + text((P['O'][0], P['O'][1] - 10), 'O', 13, '#000', 'middle', 'bold')
    s += text((P['F'][0] + 12, P['F'][1] + 2), 'F', 13, '#000', 'middle', 'bold')
    s += angn(P['F'], P['B'], P['A'], 22, '#000', '67°', (P['F'][0] - 50, P['F'][1] - 40))
    s += angn(P['C'], P['D'], P['A'], 26, '#000', '52°', (P['C'][0] + 54, P['C'][1] + 6))
    if st >= 1:
        s += angn(P['F'], P['C'], P['D'], 18, ORG, '67°', (P['F'][0] + 54, P['F'][1] + 24), 1)
    if st >= 2:
        s += angn(P['D'], P['C'], P['B'], 24, ORG, '61°', (P['D'][0] + 30, P['D'][1] + 46), 2)
    if st >= 3:
        s += angn(P['A'], P['B'], P['C'], 34, BLU, '61°', (P['A'][0] - 70, P['A'][1] + 30), 3)
    if st >= 4:
        s += angn(P['A'], P['B'], P['E'], 54, '#2e7d32', '90°', (P['A'][0] - 80, P['A'][1] - 4), 4)
        s += angn(P['A'], P['C'], P['E'], 46, RED, 'x', (P['A'][0] + 70, P['A'][1] + 30), 5, fill='#ffcdd2')
    else:
        s += angn(P['A'], P['C'], P['E'], 30, RED, 'x', (P['A'][0] + 60, P['A'][1] + 30))
    return GC.svg(s)


def p24():
    h = Q('大問2(4)', '円', '円周角の定理と直径',
          '右の図のように，円 O の円周上に 5 つの点 A，B，C，D，E があり，線分 BE は円 O の直径である。線分 AC と線分 BD との交点を F とする。∠AFB＝67°，∠DCF＝52° のとき，∠x の大きさを求めよ。', m(r'29^\circ'), f24(0), 58)
    h += ENSHU
    h += kata(['対頂角 → ∠CFD＝67°（①）', '△CDF の内角 → ∠FDC（②）', 'A と B を結ぶ → 弧 BC の円周角 ∠BAC＝∠BDC（③）', '直径 BE → ∠BAE＝90°（④）から ③ をひく（⑤）'])
    h += '<p class="g">図の ①〜⑤ は、わかった順の番号です。</p>'
    s1 = step(1, '① 対頂角　② △CDF の内角', calc([
        (r'\angle CFD=\angle AFB=67^\circ', '対頂角'),
        (r'\angle FDC=180^\circ-67^\circ-52^\circ=61^\circ', '三角形の内角の和'),
    ]), f24(2), 58)
    s2 = step(2, '③ A と B を結ぶ', calc([(r'\angle BAC=\angle BDC=61^\circ', '同じ弧 BC に対する円周角は等しい')]), f24(3), 58)
    s3 = step(3, '④⑤ 直径の円周角は 90°', calc([
        (r'\angle BAE=90^\circ', 'BE は直径'),
        (r'x=90^\circ-61^\circ=29^\circ', ''),
    ]), f24(4), 58)
    return problem([h, s1, s2, s3 + miss(['× 直径に対する円周角 90° を使わない → ○ 直径を見たら 90° をさがす'])])


def p25():
    h = Q('大問2(5)', 'データの活用', '度数分布表の平均値',
          '下の表は，ある中学校の生徒 30 人が 1 か月に読んだ本の冊数を，度数分布表にまとめたものである。このとき，生徒 30 人が 1 か月に読んだ本の冊数の平均値を求めよ。'
          '<table class="grid" style="font-size:11pt;margin-top:1mm"><tr><th>階級（冊）</th><th>度数（人）</th></tr>' + ''.join(
              '<tr><td>%d 以上 〜 %d 未満</td><td>%d</td></tr>' % (a, a + 4, f) for a, f in zip(range(0, 20, 4), [7, 8, 12, 2, 1])) + '<tr><th>計</th><td>30</td></tr></table>',
          m('7.6') + ' 冊')
    h += koushiki('度数分布表の平均値', r'<p>平均値 ＝ \(\dfrac{(\text{階級値}\times\text{度数})\text{ の合計}}{\text{度数の合計}}\)</p><p>階級値＝階級の真ん中の値＝\(\dfrac{\text{はし}+\text{はし}}{2}\)</p>')
    rows = list(zip(range(0, 20, 4), [7, 8, 12, 2, 1]))
    tb = '<table class="grid" style="font-size:13pt"><tr><th>階級（冊）</th><th>階級値</th><th>度数</th><th>階級値×度数</th></tr>' + ''.join(
        '<tr><td>%d〜%d</td><td class="y">%d</td><td>%d</td><td>%d</td></tr>' % (a, a + 4, a + 2, f, (a + 2) * f) for a, f in rows) + '<tr><th>計</th><td></td><td>30</td><td class="y">228</td></tr></table>'
    s1 = step(1, '階級値（黄色）を書いて、度数をかける', tb + calc([
        (r'14+48+120+28+18=228', ''),
        (r'\dfrac{228}{30}=7.6', '30 人でわる'),
    ]))
    return problem([h, s1 + miss(['× 階級のはし（0, 4, 8, …）をかける → ○ 真ん中の階級値（2, 6, 10, …）をかける'])])


# ====================== 大問3 ======================
def pl_(pl, p):
    return (pl.X(p[0]), pl.Y(p[1]))


A3, B3, C3, D3_ = (-3, 9), (1, 1), (0, 3), (-12, 0)
E3 = (D3_[0] + (A3[0] - D3_[0]) * 5 / 9, D3_[1] + (A3[1] - D3_[1]) * 5 / 9)


def f3(st=0):
    if st >= 2:
        pl = Plane(330, 230, -13.2, 3, -1.5, 11)
    else:
        pl = Plane(240, 260, -5, 3, -1.5, 11)
    if st == 2:
        pl.poly([pl_(pl, p) for p in (D3_, A3, (0, 0))], ORG, 1, '#ffe0b2')
        pl.poly([pl_(pl, p) for p in (A3, (0, 0), B3)], BLU, 1, '#bbdefb')
    if st == 3:
        pl.poly([pl_(pl, p) for p in (D3_, E3, (0, 0))], '#2e7d32', 1, '#c8e6c9')
        pl.poly([pl_(pl, p) for p in (E3, A3, (0, 0))], ORG, 1, '#ffe0b2')
    pl.curve(lambda x: x * x, -3.4, 3, '#111', 2)
    pl.lab((1.9, 9.8), 'y＝ax²', 0, 0, 12, anchor='start')
    pl.seg((0, 0), A3, '#111', 1.6)
    pl.seg((-4.5, 12), (2.5, -2), '#111', 1.6) if st < 2 else pl.seg(A3, B3, '#111', 1.6)
    if st == 1:
        pl.seg(A3, (-3, 0), '#888', 1.2, '4,3')
        pl.lab((-3, 0), '−3', 0, 14, 12)
        pl.pt(C3, 'C(0, 3)', 30, -2, BLU, 12)
    if st >= 2:
        pl.seg(D3_, A3, '#111', 1.6)
        pl.seg(D3_, (0, 0), '#111', 1.6)
        pl.pt(D3_, 'D', 0, 16, RED, 13)
        pl.pt(C3, 'C', 10, -6, BLU, 12)
        pl.seg((0, 0), (0, 3), BLU, 2.4)
    if st == 3:
        pl.seg((0, 0), E3, RED, 2.4)
        pl.pt(E3, 'E', -10, -8, RED, 13)
    pl.pt(A3, 'A(−3, 9)' if st else 'A', -10 if st else -12, -8, size=13)
    pl.pt(B3, 'B(1, 1)' if st else 'B', 26 if st else 10, 4, size=13)
    return pl.svg()


Q3 = '右の図のように，放物線 \\(y=ax^{2}\\) 上に 2 点 A，B があり，A，B の x 座標はそれぞれ −3，1 である。また，直線 OA の傾きは −3 である。'


def p31():
    h = Q('大問3(1)(2)', '関数', '直線 OA から A、そして直線 AB', Q3 + '<br>(1) a の値を求めよ。　(2) 直線 AB の方程式を求めよ。',
          '(1) ' + m('a=1') + '　(2) ' + m('y=-2x+3'), f3(0), 46, daimon=D3)
    h += kata(['直線 OA は y＝−3x → A の座標 → a', 'B の座標', '2 点を通る直線：傾き ＝ y の増加量 ÷ x の増加量（分数で）'])
    s1 = step(1, '(1) A と a', calc([
        (r'y=-3\times(-3)=9\ \to\ A(-3,\ 9)', '直線 OA：y＝−3x'),
        (r'9=a\times(-3)^2\ \to\ 9a=9\ \to\ a=1', ''),
    ]))
    s2 = step(2, '(2) 直線 AB', calc([
        (r'B:\ y=1^2=1\ \to\ B(1,\ 1)', ''),
        (r'\text{傾き}=\dfrac{1-9}{1-(-3)}=\dfrac{-8}{4}=-2', ''),
        (r'1=-2\times1+b\ \to\ b=3', 'B を代入'),
        (r'y=-2x+3', ''),
    ]), f3(1), 48)
    return problem([h, s1, s2 + miss(['× 傾きの分母を 1−3 にする → ○ x の増加量は 1−(−3)＝4'])])


def p33():
    h = Q('大問3(3)', '関数', '四角形の面積を 2 つの三角形に分ける',
          '(3) x 軸上に x 座標が負となる点 D をとる。四角形 OBAD の面積が 60 のとき，点 D の x 座標を求めよ。', m('-12'))
    h += kata(['四角形 OBAD ＝ △AOB（青）＋ △ADO（オレンジ）', '△AOB は y 軸で 2 つに分ける（底辺 OC＝3）', '△ADO は底辺 DO、高さ 9'])
    s1 = step(1, '△AOB', calc([
        (r'OC=3', '直線 AB の切片'),
        (r'\triangle AOB=\dfrac{3\times3}{2}+\dfrac{3\times1}{2}=\dfrac92+\dfrac32=6', '高さは A, B の x 座標の 3 と 1'),
    ]))
    s2 = step(2, '△ADO と D', calc([
        (r'\triangle ADO=60-6=54', ''),
        (r'\dfrac{DO\times9}{2}=54\ \to\ DO=12', '高さは A の y 座標 9'),
        (r'D(-12,\ 0)', 'x 座標は負'),
    ]), f3(2), 62)
    return problem([h, s1, s2 + miss(['× D の x 座標を 12 とする → ○ 負なので −12'])])


def p34():
    h = Q('大問3(4)', '関数', '高さが同じ三角形は底辺の比＝面積の比',
          '(4) (3) のとき，点 O を通り四角形 OBAD の面積を 2 等分する直線と線分 AD の交点を E とする。このとき，AE：ED を最も簡単な整数の比で表せ。', m('4:5'))
    h += kata(['△EDO（緑）＝ 60 の半分 ＝ 30', '△AEO（オレンジ）＝ △ADO − △EDO', '△AEO と △EDO は高さが同じ → AE：ED ＝ 面積の比'])
    s1 = step(1, '面積の比が底辺の比', calc([
        (r'\triangle EDO=\dfrac{60}{2}=30', ''),
        (r'\triangle AEO=54-30=24', ''),
    ]) + ratio(['AE', 'ED', '△AEO', '△EDO'], ['AE', 'ED', '24', '30']) + calc([(r'24:30=4:5', '6 でわる')]), f3(3), 62)
    return problem([h, s1 + miss(['× △AOB（6）も入れて 30：30 にする → ○ E は AD の上。O から AD をはさむ 2 つの三角形でくらべる'])])


# ====================== 大問4 ======================
def plane4(st=0):
    A, B, C, D = (60, 20), (60, 180), (180, 180), (60, 300)
    k = 20
    s = ''
    if st == 1:
        s += poly([A, B, C], '#fff59d', ORG, 1.4)
        s += '<path d="M %d %d A 120 120 0 0 1 %d %d L %d %d Z" fill="#c8e6c9" stroke="#2e7d32" stroke-width="1.4"/>' % (C[0], C[1], D[0], D[1], B[0], B[1])
    s += line(A, D, RED if st else '#000', 2, '6,4' if st else None) + line(B, C) + line(A, C)
    s += '<path d="M %d %d A 120 120 0 0 1 %d %d" fill="none" stroke="#000" stroke-width="2"/>' % (C[0], C[1], D[0], D[1])
    s += rightmark(B, A, C, 9)
    for p, n, dx, dy in ((A, 'A', 0, -8), (B, 'B', -12, 4), (C, 'C', 12, 4), (D, 'D', 0, 18)):
        s += text((p[0] + dx, p[1] + dy), n, 15, '#000', 'middle', 'bold')
    s += text((46, 100), '8', 15, NAVY, 'middle', 'bold') + text((120, 172), '6', 15, NAVY, 'middle', 'bold') + text((46, 244), '6', 15, NAVY, 'middle', 'bold')
    if st:
        s += text((A[0] - 26, 30), '軸', 13, RED, 'middle', 'bold')
    return svg(230, 320, s)


def solid(st=0):
    """回転した立体：上が円すい、下が半球（見取図と同じ向き：A 上、D 下）"""
    cx, by, r, hh = 140, 170, 100, 133
    s = ''
    s += '<path d="M %d %d A %d %d 0 0 0 %d %d" fill="%s" stroke="#2e7d32" stroke-width="1.8"/>' % (cx - r, by, r, r, cx + r, by, '#c8e6c9' if st else '#fff')
    s += poly([(cx, by - hh), (cx - r, by), (cx + r, by)], '#fff59d' if st else '#fff', ORG if st else '#000', 1.8)
    s += '<ellipse cx="%d" cy="%d" rx="%d" ry="22" fill="none" stroke="#000" stroke-width="1.4"/>' % (cx, by, r)
    s += '<path d="M %d %d A %d 22 0 0 1 %d %d" fill="none" stroke="#fff" stroke-width="2"/>' % (cx - r + 2, by - 1, r - 2, cx + r - 2, by - 1)
    s += '<path d="M %d %d A %d 22 0 0 1 %d %d" fill="none" stroke="#000" stroke-width="1.2" stroke-dasharray="5,4"/>' % (cx - r, by, r, cx + r, by)
    s += line((cx, by - hh), (cx, by + r), RED, 1.6, '6,4') + line((cx, by), (cx + r, by), '#000', 1.4) + rightmark((cx, by), (cx, by - hh), (cx + r, by), 8)
    for p, n, dx, dy in (((cx, by - hh), 'A', 0, -8), ((cx, by), 'B', -12, -6), ((cx + r, by), 'C', 12, 4), ((cx, by + r), 'D', 0, 18)):
        s += text((p[0] + dx, p[1] + dy), n, 15, '#000', 'middle', 'bold')
    s += text((cx + 50, by - 6), '6', 14, NAVY, 'middle', 'bold') + text((cx - 10, by - 64), '8', 14, NAVY, 'middle', 'bold')
    if st:
        s += text((cx + 70, by - 80), '円すい', 14, ORG, 'middle', 'bold') + text((cx, by + 60), '半球', 14, '#2e7d32', 'middle', 'bold')
    return svg(280, 300, s)


def fan():
    cx, cy, R = 110, 62, 85
    P = lambda a: (cx + R * math.cos(math.radians(a)), cy - R * math.sin(math.radians(a)))
    p0, p1 = P(162), P(378)
    s = '<path d="M %d %d L %.1f %.1f A %d %d 0 1 0 %.1f %.1f Z" fill="#fff59d" stroke="%s" stroke-width="1.6"/>' % (cx, cy, p0[0], p0[1], R, R, p1[0], p1[1], ORG)
    s += line((cx, cy), (cx, cy + R), NAVY, 1.2, '4,3') + text((cx + 10, cy + 46), '10', 14, NAVY, 'middle', 'bold')
    s += text((cx, cy + R + 18), '弧の長さ＝底面の円周 2π×6', 12, RED, 'middle', 'bold')
    s += dot((cx, cy), 3) + text((cx, cy - 8), 'A', 13, '#000', 'middle', 'bold')
    return svg(220, 175, s)


Q4 = '右の図のように，直角三角形 ABC とおうぎ形を組み合わせた図形がある。直線 AD を軸として，この図形を 1 回転させてできる立体㋐について，次の各問いに答えよ。'


def p41():
    h = Q('大問4(1)', '空間図形', '円すい＋半球の体積', Q4 + '<br>(1) 立体㋐の体積を求めよ。', m(r'240\pi'), plane4(0), 40, daimon=D4)
    h += koushiki('体積の公式', r'<p>円すい ＝ 底面積 × 高さ × \(\dfrac13\)</p><p>球 ＝ \(\dfrac43\pi r^3\)　→ 半球はその \(\dfrac12\)</p>')
    h += kata(['直角三角形 ABC を回す → 円すい（半径 6、高さ 8）', 'おうぎ形 BCD（中心角 90°）を回す → 半球（半径 6）', '2 つの体積をたす'])
    s1 = step(1, '平面の図で、何を回すか見る', '<p>黄色の三角形 → 円すい、緑のおうぎ形 → 半球。赤い点線 AD が回転の軸。</p>', plane4(1), 34)
    s2 = step(2, '回した立体（同じ向き：A が上）', calc([
        (r'\text{円すい}=\pi\times6^2\times8\times\dfrac13=96\pi', ''),
        (r'\text{半球}=\dfrac43\pi\times6^3\times\dfrac12=144\pi', '6³＝216'),
        (r'96\pi+144\pi=240\pi', ''),
    ]), solid(1), 46)
    return problem([h, s1, s2 + miss(['× 半球を球のまま計算する → ○ 90° のおうぎ形を回すと球の半分'])])


def p42():
    h = Q('大問4(2)', '空間図形', '同じ体積の円柱', '(2) 立体㋐と同じ体積となる高さが 10 の円柱の底面の半径を求めよ。', m(r'2\sqrt6'))
    h += kata(['円柱の体積 ＝ πr² × 10', '240π とおいて r² を求める', 'r＞0'])
    s1 = step(1, '方程式', calc([
        (r'\pi\times r^2\times10=240\pi', ''),
        (r'r^2=\dfrac{240}{10}=24', '両辺を 10π でわる'),
    ]))
    s2 = step(2, 'r を求める', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (ladder(24, [2, 2, 2, 3]), calc([(r'r=\sqrt{24}=2\sqrt6', 'r は正')])))
    return problem([h, side(s1, s2) + miss(['× r²＝24 を r＝12 にする → ○ 2 乗して 24 → √24'])], pack=True)


def p43():
    h = Q('大問4(3)', '空間図形', '円すいの側面積＋半球の曲面', '(3) 立体㋐の表面積を求めよ。', m(r'132\pi'))
    h += SANHEI
    h += kata(['表面 ＝ 円すいの側面（黄）＋ 半球の曲面（緑）。底面の円は中にかくれるので入れない', '母線 AC を三平方の定理で', '側面のおうぎ形は「弧の長さ＝底面の円周」から割合を出す'])
    s1 = step(1, '母線 AC', calc([
        (r'AC^2=8^2+6^2=64+36=100', '直角三角形 ABC'),
        (r'AC=10', ''),
    ]), plane4(1), 30)
    s2 = step(2, '円すいの側面（おうぎ形）', calc([
        (r'\text{割合}=\dfrac{2\pi\times6}{2\pi\times10}=\dfrac{6}{10}=\dfrac35', '弧の長さ ÷ 半径 10 の円周'),
        (r'\pi\times10^2\times\dfrac35=60\pi', ''),
    ]), fan(), 40)
    s3 = step(3, '半球の曲面とたし算', calc([
        (r'4\pi\times6^2\times\dfrac12=72\pi', '球の表面積 4πr² の半分'),
        (r'60\pi+72\pi=132\pi', ''),
    ]), solid(1), 40)
    return problem([h, s1, s2, s3 + miss(['× 半径 6 の円（底面）36π もたす → ○ 円すいと半球のつなぎ目なので外から見えない'])])


PROBS = [p11(), p12(), p13(), p14(), p15(), p21(), p22(), p23(), p24(), p25(), p31(), p33(), p34(), p41(), p42(), p43()]
