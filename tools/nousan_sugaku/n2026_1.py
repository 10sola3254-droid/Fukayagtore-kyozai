# -*- coding: utf-8 -*-
"""東京農業大学第三高校 2026年度 第1回 数学 くわしい解説"""
from nl import *

TITLE = '東京農業大学第三高校 2026年度 第1回 数学 くわしい解説'
COVER = ''
D1 = '大問1　計算（小問集合）'
D2 = '大問2　小問集合（数の性質・2次方程式・確率・円・資料）'
D3 = '大問3　関数 y＝ax² と正方形'
D4 = '大問4　直角三角形と半円'


# ====================== 大問1 ======================
def p11():
    h = Q('大問1(1)', '正負の数', '累乗 → かけ算 → ひき算',
          r'\(8^{2}-4\times(-3)^{2}-5^{2}\) を計算せよ。', m('3') + '（①）', daimon=D1,
          cho=['3', '5', '26', '27', '44', '53', '75', '125'])
    h += junban(['2 乗（累乗）を先に計算する', 'かけ算をする', '左から順にひき算をする'])
    s = step(1, '2 乗 → かけ算 → ひき算', calc([
        (r'8^{2}-4\times(-3)^{2}-5^{2}', ''),
        (r'=64-4\times9-25', '8×8＝64、(−3)×(−3)＝9、5×5＝25'),
        (r'=64-36-25', '4×9＝36'),
        (r'=3', '64−36＝28、28−25＝3'),
    ]))
    return problem([h, s + miss([r'× \((-3)^2=-9\) → ○ \((-3)\times(-3)=+9\)（− どうしのかけ算は ＋）'])], pack=True)


def p12():
    h = Q('大問1(2)', '平方根', '展開・√ の簡単化・有理化',
          r'\((1-\sqrt{5})^{2}+\sqrt{45}-\dfrac{10}{\sqrt{5}}\) を計算せよ。', m(r'6-\sqrt5') + '（⑤）',
          cho=[r'6+\sqrt5', r'6+3\sqrt5', r'6+4\sqrt5', r'6+7\sqrt5', r'6-\sqrt5', r'6-3\sqrt5', r'6-4\sqrt5', r'6-7\sqrt5'])
    h += junban([r'\((1-\sqrt5)^2\) を 4 回かけて展開する', r'\(\sqrt{45}\) をはしご算で \(3\sqrt5\) にする',
                 r'\(\dfrac{10}{\sqrt5}\) は分母と分子に \(\sqrt5\) をかける（有理化）', r'数どうし、\(\sqrt5\) どうしをまとめる'])
    s1 = step(1, r'\((1-\sqrt5)^2\) を 4 回かける', calc([
        (r'(1-\sqrt5)(1-\sqrt5)=1\times1+1\times(-\sqrt5)', '①②'),
        (r'\quad+(-\sqrt5)\times1+(-\sqrt5)\times(-\sqrt5)', '③④（4 回かける）'),
        (r'=1-\sqrt5-\sqrt5+5', r'\(\sqrt5\times\sqrt5=5\)、− どうしで ＋'),
        (r'=6-2\sqrt5', '1＋5＝6、−1√5−1√5＝−2√5'),
    ]))
    s2 = step(2, r'\(\sqrt{45}\) をはしご算で小さくする', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (
        ladder(45, [3, 3]), calc([(r'45=3\times3\times5', ''), (r'\sqrt{45}=3\sqrt5', '')])) + LADDER_NOTE)
    s3 = step(3, r'\(\dfrac{10}{\sqrt5}\) の分母の √ をなくす', calc([
        (r'\dfrac{10}{\sqrt5}=\dfrac{10\times\sqrt5}{\sqrt5\times\sqrt5}', '分母と分子に √5 をかける'),
        (r'=\dfrac{10\sqrt5}{5}', '√5×√5＝5'),
        (r'=2\sqrt5', '10 と 5 を約分'),
    ]))
    s4 = step(4, 'まとめる', calc([
        (r'6-2\sqrt5+3\sqrt5-2\sqrt5=6+(-2+3-2)\sqrt5', '√5 を文字のように考える'),
        (r'=6-\sqrt5', '−2＋3−2＝−1'),
    ]))
    return problem([h, s1, side(s2, s3), s4 + miss([r'× \((1-\sqrt5)^2=1+5=6\)（まん中の 2 つを忘れる） → ○ 4 回かけて \(-2\sqrt5\) も出す'])])


def p13():
    h = Q('大問1(3)', '式の計算', '分数の単項式の乗除',
          r'\(\dfrac{4x}{15y}\div\left(\dfrac{3}{2}xy\right)^{2}\times\dfrac{3}{8}x^{3}\) を計算せよ。', m(r'\dfrac{2x^2}{45y^3}') + '（④）',
          cho=[r'\frac{2}{45}y', r'\frac{2}{45x^4y^3}', r'\frac{2}{45}x^5y', r'\frac{2x^2}{45y^3}', r'\frac{9}{40}y', r'\frac{9}{40x^4y^3}', r'\frac{9}{40}x^5y^3', r'\frac{9x^2}{40y^3}'])
    h += junban(['( )² を先に計算する', '÷ は、うしろの分数をひっくり返して × にする', '1 本の分数にして、数と文字を別々に約分する'])
    s1 = step(1, '( )² を計算する', calc([
        (r'\left(\dfrac{3}{2}xy\right)^2=\dfrac{3}{2}xy\times\dfrac{3}{2}xy', '2 回かける'),
        (r'=\dfrac{9}{4}x^2y^2', '3×3＝9、2×2＝4'),
    ]))
    s2 = step(2, '÷ を × にして 1 本の分数にする', calc([
        (r'\dfrac{4x}{15y}\div\dfrac{9x^2y^2}{4}\times\dfrac{3x^3}{8}', r'\(\dfrac{3}{8}x^3=\dfrac{3x^3}{8}\)'),
        (r'=\dfrac{4x}{15y}\times\dfrac{4}{9x^2y^2}\times\dfrac{3x^3}{8}', '÷ のうしろをひっくり返す'),
        (r'=\dfrac{4x\times4\times3x^3}{15y\times9x^2y^2\times8}', '分子どうし、分母どうしをかける'),
    ]))
    s3 = step(3, '数と文字を分けて約分する', calc([
        (r'\text{数：}\dfrac{4\times4\times3}{15\times9\times8}=\dfrac{16\times3}{15\times9\times8}', '4×4＝16'),
        (r'=\dfrac{2\times3}{15\times9}=\dfrac{2\times1}{15\times3}=\dfrac{2}{45}', '16 と 8 → 2 と 1、3 と 9 → 1 と 3'),
        (r'\text{文字：}\dfrac{x\times x^3}{y\times x^2\times y^2}=\dfrac{\cancel{x}\times\cancel{x}\times x\times x}{\cancel{x}\times\cancel{x}\times y\times y\times y}', 'x を 2 つずつ消す'),
        (r'=\dfrac{x^2}{y^3}', ''),
        (r'\text{答え：}\dfrac{2}{45}\times\dfrac{x^2}{y^3}=\dfrac{2x^2}{45y^3}', ''),
    ]))
    return problem([h, s1, s2, s3 + miss([r'× \(\left(\dfrac32xy\right)^2=\dfrac92x^2y^2\)（分母を 2 乗し忘れ） → ○ 分母の 2 も 2×2＝4'])])


def p14():
    h = Q('大問1(4)', '式の計算', '分数の式のたし算・ひき算',
          r'\(\dfrac{3a-2b}{2}-\left(a-\dfrac{2b-a}{3}\right)\) を計算せよ。', m(r'\dfrac{a-2b}{6}') + '（⑧）',
          cho=[r'\frac{a+b}{3}', r'\frac{a-b}{3}', r'\frac{a}{3}', r'-\frac{a}{3}', r'\frac{2a+b}{6}', r'\frac{2a-b}{6}', r'\frac{a+2b}{6}', r'\frac{a-2b}{6}'])
    h += junban(['かっこをはずす（前が − なので、中の符号が全部かわる）', r'\(a\) は分母を 1 にして \(\dfrac{a}{1}\) と書く',
                 '分母 2・1・3 を 6 にそろえる（通分）', '分子のかっこを分配法則ではずして、同じ文字をまとめる'])
    s1 = step(1, 'かっこをはずして、a の分母を 1 にする', calc([
        (r'\dfrac{3a-2b}{2}-\left(a-\dfrac{2b-a}{3}\right)', ''),
        (r'=\dfrac{3a-2b}{2}-a+\dfrac{2b-a}{3}', '−( ) → a は −a、−分数 は ＋分数'),
        (r'=\dfrac{3a-2b}{2}-\dfrac{a}{1}+\dfrac{2b-a}{3}', 'a は分母を 1 にする'),
    ]))
    s2 = step(2, '分母を 6 にそろえる（通分）', calc([
        (r'=\dfrac{3(3a-2b)}{6}-\dfrac{6a}{6}+\dfrac{2(2b-a)}{6}', '分母 2 は ×3、分母 1 は ×6、分母 3 は ×2（分子にも同じ数）'),
        (r'=\dfrac{3(3a-2b)-6a+2(2b-a)}{6}', '1 本の分数にする'),
    ]))
    s3 = step(3, '分子のかっこをはずす（分配法則）', '<p>分子だけ取り出して、かっこの前の数を中のそれぞれにかける。</p>' + bunpai(
        [('3', 'c1'), ('(', ''), ('3a', 't1'), ('−2b', 't1'), (')', ''), ('−6a', ''), ('+2', 'c2'), ('(', ''), ('2b', 't2'), ('−a', 't2'), (')', '')]) + calc([
        (r'=\dfrac{9a-6b-6a+4b-2a}{6}', '3×3a＝9a、3×(−2b)＝−6b、2×2b＝4b、2×(−a)＝−2a'),
        (r'=\dfrac{a-2b}{6}', 'a：9−6−2＝1、b：−6＋4＝−2'),
    ]))
    return problem([h, s1, s2, s3 + miss([r'× \(-\left(a-\dfrac{2b-a}{3}\right)=-a-\dfrac{2b-a}{3}\) → ○ うしろの − も ＋ にかわる'])])


def p15():
    h = Q('大問1(5)', '式の値', '因数分解してから代入する',
          r'\(a=\dfrac{1}{8}\)，\(b=13\) のとき，\(2ab^{2}-18a\) の値を求めよ。', m('40') + '（③）',
          cho=['1', '22', '40', '160', '20', '25', '64', '320'])
    h += junban([r'共通な \(2a\) でくくる', r'\(b\) を代入して、かっこの中を先に計算する', r'\(a=\dfrac18\) を代入して約分する'])
    s1 = step(1, '2a でくくる', calc([
        (r'2ab^2-18a=2a\times b^2-2a\times9', '18a＝2a×9'),
        (r'=2a(b^2-9)', ''),
    ]))
    s2 = step(2, '代入して計算する', calc([
        (r'2\times\dfrac{1}{8}\times(13^2-9)', 'a は縦の分数のまま入れる'),
        (r'=\dfrac{2}{8}\times(169-9)', '13×13＝169'),
        (r'=\dfrac{1}{4}\times160', '2 と 8 を約分'),
        (r'=\dfrac{160}{4}=40', ''),
    ]))
    return problem([h, s1, s2 + miss(['× そのまま代入して、分数のひき算でまちがえる → ○ くくってから代入すると計算が楽'])], pack=True)


# ====================== 大問2 ======================
def p21():
    h = Q('大問2(1)', '平方根', '√ の中を 2 乗の形にする',
          r'\(\sqrt{\dfrac{540}{n}}\) が自然数となる最小の自然数 \(n\) の値を求めよ。', m('n=15'), daimon=D2)
    h += kata(['540 をはしご算で素因数分解する', '同じ数 2 つ（ペア）は √ の外に出られる', 'ペアにならない数を n でわって消す'])
    s1 = step(1, '540 をはしご算で分ける', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (
        ladder(540, [2, 2, 3, 3, 3]),
        calc([(r'540=\underbrace{2\times2}_{ペア}\times\underbrace{3\times3}_{ペア}\times3\times5', '')]) +
        '<p>ペアになっていないのは <span class="r">3 と 5</span></p>') + LADDER_NOTE)
    s2 = step(2, 'ペアでない 3×5 を n でわって消す', calc([
        (r'n=3\times5=15', ''),
        (r'\sqrt{\dfrac{540}{15}}=\sqrt{36}=6', '確かめ：36＝6×6 → 自然数になった'),
    ]))
    return problem([h, s1, s2 + miss(['× n＝5 や 3 だけ消す → ○ ペアにならない数は全部（3 と 5）消す'])])


def p22():
    h = Q('大問2(2)', '2次方程式の利用', '連続する 2 つの自然数',
          'ある連続する 2 つの自然数の 2 乗の和は，その 2 つの自然数の積より 57 だけ大きい。このとき，小さいほうの自然数を求めよ。', m('7'))
    h += kata(['小さいほうを x、大きいほうを x＋1 とおく', '「2 乗の和 ＝ 積 ＋ 57」の式を作る', '( )( ) にして解き、自然数だけを答える'])
    s1 = step(1, '式を作る', calc([
        (r'x^2+(x+1)^2=x(x+1)+57', '2 乗の和 ＝ 積 ＋ 57'),
    ]))
    s2 = step(2, 'かっこをはずす', calc([
        (r'(x+1)^2=(x+1)(x+1)', ''),
        (r'=x\times x+x\times1+1\times x+1\times1', '4 回かける'),
        (r'=x^2+2x+1', ''),
        (r'x(x+1)=x^2+x', 'x を中の 2 つにかける'),
        (r'x^2+x^2+2x+1=x^2+x+57', ''),
        (r'x^2+x-56=0', '右の項を左へ移項してまとめる'),
    ]))
    s3 = step(3, 'かけて −56、たして 1 の組をさがす', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (
        pairs(-56, 1, [(-1, 56), (-2, 28), (-4, 14), (-7, 8)]),
        calc([(r'(x-7)(x+8)=0', ''), (r'x=7,\ -8', ''), (r'x\ \text{は自然数}\to x=7', '−8 は自然数ではない')])))
    s3 += why('確かめ：7²＋8²＝49＋64＝113、7×8＝56、113−56＝57 → 問題と同じ。')
    return problem([h, s1, s2, s3 + miss(['× 答えを −8 と 7 の 2 つ書く → ○ 自然数（1, 2, 3, …）だけ'])])


def fig_sugo():
    cs = 34
    s = ''
    for i in range(9):
        x = 10 + i * cs
        fill = '#ffe082' if i == 8 else ('#bbdefb' if i == 0 else '#fff')
        s += poly([(x, 60), (x + cs, 60), (x + cs, 60 + cs), (x, 60 + cs)], fill, '#444', 1.4)
        s += text((x + cs / 2, 60 + cs / 2), 'A' if i == 0 else ('ゴール' if i == 8 else str(i)), 12 if i == 8 else 14, '#000', 'middle', 'bold')
    def arc(a, b, col, lab, up=True):
        x1, x2 = 10 + a * cs + cs / 2, 10 + b * cs + cs / 2
        y = 58
        hgt = 34
        d = 'M %.1f %d Q %.1f %d %.1f %d' % (x1, y, (x1 + x2) / 2, y - hgt * 2, x2, y)
        t = '<path d="%s" fill="none" stroke="%s" stroke-width="2.4"/>' % (d, col)
        t += '<polygon points="%.1f,%d %.1f,%d %.1f,%d" fill="%s"/>' % (x2, y, x2 - 9, y - 10, x2 + 3, y - 12, col)
        t += text(((x1 + x2) / 2, y - hgt - 8), lab, 14, col, 'middle', 'bold')
        return t
    s += arc(0, 3, BLU, '1回目 3') + arc(3, 8, RED, '2回目 5')
    s += text((160, 112), '残り 8 マス → 2 回の目の和が 8 ならゴール', 14, NAVY, 'middle', 'bold')
    return svg(330, 122, s)


def p23():
    h = Q('大問2(3)', '確率', 'さいころ 2 回・目の和',
          'A さんは，すごろくでゴールまで残り 8 マスの地点にいる。さいころを 2 回投げたとき，ゴールに到着する確率を求めよ。ただし，ゴールに到着できるのは残りのマス目とさいころの出た目が同じときのみとする。', m(r'\dfrac{5}{36}'))
    h += kata(['1 回目だけでは 8 に届かない（最大 6）→ 2 回の目の和が 8 ならゴール', '6×6 の表のマスに「目の和」を書く', '8 のマスに赤○をつけて数える'])
    s1 = step(1, 'すごろくの図で考える', '<p>例：1 回目 3、2 回目 5 → 3＋5＝8 マス進んでゴール。</p>' + wide(fig_sugo(), 96))
    tb, cnt = val_table('1回目＼2回目', lambda a, b: a + b, lambda a, b: a + b == 8)
    assert cnt == 5
    s2 = step(2, '表に目の和を書き、8 に赤○', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (tb, calc([
        (r'\text{赤○}=5\ \text{通り}', '(2,6)(3,5)(4,4)(5,3)(6,2)'),
        (r'\text{全部}=6\times6=36\ \text{通り}', ''),
        (r'\text{確率}=\dfrac{5}{36}', ''),
    ])))
    return problem([h, s1, s2 + miss(['× (4,4) を 1 通りと数えず、(3,5) と (5,3) を同じとみる → ○ 1 回目と 2 回目は区別する'])], nocol=True)


# ---- 円（大問2(4)） ----
CC, CR = (135, 128), 95


def cp(d):
    return (CC[0] + CR * math.cos(math.radians(d)), CC[1] - CR * math.sin(math.radians(d)))


CD, CE, CCp, CA, CB = cp(126), cp(172), cp(8), cp(234), cp(306)


def fig_en(st=0):
    D, E, C, A, B = CD, CE, CCp, CA, CB
    s = circle(CC, CR)
    if st == 2:
        s += line(E, C, ORG, 3.5) + line(A, B, ORG, 3.5) + parallel_mark(E, C, 0.3, ORG) + parallel_mark(A, B, 0.55, ORG)
    if st == 1:
        s += line(D, B, BLU, 3.5)
    for p, q in ((D, B), (E, C), (A, B), (A, C), (A, D), (D, E)):
        s += line(p, q, '#000', 1.6)
    s += dot(CC) + text((CC[0] - 12, CC[1] + 12), 'O', 15, '#000', 'middle', 'bold')
    for p, n in ((D, 'D'), (E, 'E'), (C, 'C'), (A, 'A'), (B, 'B')):
        s += lab(p, n, CC, 14)
    s += angn(C, E, A, 26, '#000', '31°', (C[0] + 4, C[1] - 52)) if st in (0, 1) else ''
    if st >= 1:
        s += angn(A, B, D, 18, BLU, '90°', (A[0] - 40, A[1] + 30), 1)
    if st >= 2:
        s += angn(C, E, A, 26, ORG, '31°', (C[0] + 4, C[1] - 52), fill='#ffe0b2')
        s += angn(A, B, C, 40, ORG, '31°', (A[0] + 92, A[1] + 34), 2, fill='#ffe0b2')
    if st >= 3:
        s += angn(A, C, D, 30, RED, '59°', (A[0] - 46, A[1] - 52), 3, fill='#ffcdd2')
    if st >= 4:
        s += angn(E, D, C, 28, RED, '59°', (E[0] + 18, E[1] - 74), 4, fill='#ffcdd2')
    if st == 0:
        s += angmark(E, D, C, 24, RED, 2) + text((E[0] + 36, E[1] - 16), '?', 16, RED, 'middle', 'bold')
    return svg(275, 255, s)


def p24():
    h = Q('大問2(4)', '円', '直径・平行線・円周角',
          '右の図のように，5 点 A，B，C，D，E が円 O の円周上にあり，線分 BD は円 O の直径である。EC∥AB，∠ECA＝31° のとき，∠DEC の大きさを求めよ。',
          m(r'59^\circ'), fig_en(0), 54)
    h += ENSHU
    h += kata(['直径 BD に対する円周角 ∠BAD は 90°', 'EC∥AB → 錯角で ∠BAC＝31°', '∠CAD＝90°−31°', '同じ弧 CD に対する円周角 → ∠DEC＝∠CAD'])
    h += '<p class="g">図の ①②③④ は、わかった順の番号です。</p>'
    s1 = step(1, '① 直径に対する円周角は 90°', '<p>BD は直径 → 弧 BD の中心角は 180°。</p>' + calc([
        (r'\angle BAD=\dfrac{180^\circ}{2}=90^\circ', '円周角は中心角の半分')]), fig_en(1), 62)
    s2 = step(2, '② 平行線の錯角', '<p>EC∥AB なので、錯角（Z の形）は等しい。</p>' + calc([
        (r'\angle BAC=\angle ECA=31^\circ', 'Z の形の内側の角')]), fig_en(2), 62)
    s3 = step(3, '③ ∠CAD を求める', calc([
        (r'\angle CAD=\angle BAD-\angle BAC', '90° の中から 31° をひく'),
        (r'=90^\circ-31^\circ=59^\circ', ''),
    ]), fig_en(3), 62)
    s4 = step(4, '④ 同じ弧 CD に対する円周角', calc([
        (r'\angle DEC=\angle DAC=59^\circ', '弧 CD に対する円周角は等しい'),
    ]), fig_en(4), 62)
    return problem([h, s1, s2, s3, s4 + miss(['× ∠DEC＝31° とする → ○ 31° は弧 EA に対する角。弧 CD に対する角をさがす'])])


def p25():
    h = Q('大問2(5)', 'データの活用', '度数分布表の平均値',
          '右の表は，あるクラスの 100 点満点の試験の結果を度数分布表に整理したものである。このクラスの平均点が 61 点のとき，［ア］にあてはまる数を求めよ。',
          m('2'), '<table class="grid" style="font-size:10.5pt"><tr><th>階級(点)</th><th>度数(人)</th></tr><tr><td>0以上〜20未満</td><td>2</td></tr><tr><td>20〜40</td><td>3</td></tr><tr><td>40〜60</td><td>［ア］</td></tr><tr><td>60〜80</td><td>8</td></tr><tr><td>80〜100</td><td>5</td></tr></table>', 46)
    h += koushiki('度数分布表の平均値', r'<p style="font-size:13pt">平均値 ＝ \(\dfrac{(\text{階級値}\times\text{度数})\ \text{の合計}}{\text{度数の合計}}\)</p><p>階級値 ＝ 階級のまん中の値（例：40〜60 なら 50）</p>')
    h += kata(['［ア］を a 人とおく', '表に「階級値」と「階級値×度数」の列をたす', '「合計 ÷ 人数 ＝ 61」を分数の式にして解く'])
    s1 = step(1, '階級値は階級のまん中', numline([(40, '40', '#000'), (50, '50', RED), (60, '60', '#000')], 36, 64, 300,
                                         marks=[(40, 60, BLU, '40以上 60未満')]) + calc([(r'\dfrac{40+60}{2}=50', '両はしをたして 2 でわる')]))
    rows = [('0〜20', 10, '2', '20'), ('20〜40', 30, '3', '90'), ('40〜60', 50, '<span class="r">a</span>', '<span class="r">50a</span>'), ('60〜80', 70, '8', '560'), ('80〜100', 90, '5', '450')]
    tb = '<table class="grid" style="font-size:12pt"><tr><th>階級(点)</th><th>階級値</th><th>度数</th><th>階級値×度数</th></tr>' + ''.join(
        '<tr><td>%s</td><td>%d</td><td>%s</td><td>%s</td></tr>' % r for r in rows) + '<tr><th>合計</th><td></td><td class="y">a＋18</td><td class="y">50a＋1120</td></tr></table>'
    s2 = step(2, '表に列をたして、合計を出す', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (tb, calc([
        (r'2+3+a+8+5=a+18', '人数の合計'),
        (r'20+90+560+450=1120', '数どうしの合計'),
    ])))
    s3 = step(3, '平均の式を作って解く', calc([
        (r'\dfrac{50a+1120}{a+18}=61', '合計 を 人数 でわると平均'),
        (r'50a+1120=61(a+18)', '両辺に a＋18 をかける'),
        (r'50a+1120=61a+1098', '61×a、61×18＝1098'),
        (r'50a-61a=1098-1120', '移項'),
        (r'-11a=-22', ''),
        (r'a=\dfrac{-22}{-11}=2', ''),
    ]) + why('確かめ：人数 20 人、合計 50×2＋1120＝1220 点、1220 を 20 でわると 61 点。'))
    return problem([h, s1, s2, s3 + miss(['× 階級値でなく階級のはしの数（40 など）をかける → ○ まん中の値（50）をかける'])])


# ====================== 大問3 ======================
def plane3():
    return Plane(260, 300, -7.3, 5.2, -1.2, 13.6)


def f3(st=0):
    pl = plane3()
    f = lambda x: x * x / 3
    O, A, B, C, D, E = (0, 0), (3, 3), (0, 6), (-3, 3), (-6, 12), (0, 3)
    if st == 3:
        pl.poly([pl_(pl, p) for p in (A, D, C)], '#d9822b', 1, '#ffe0b2')
        pl.poly([pl_(pl, p) for p in (A, O, C)], BLU, 1, '#bbdefb')
    if st == 4:
        pl.poly([pl_(pl, p) for p in (O, A, (1, 4.5))], ORG, 0, '#ffe0b2')
        pl.poly([pl_(pl, p) for p in (O, C, (-3, 7.5))], BLU, 0, '#bbdefb')
        pl.poly([pl_(pl, p) for p in ((-3, 7.5), C, B, (1, 4.5))], ORG, 0, '#ffe0b2')
    pl.curve(f, -6.4, 6.2)
    pl.lab((4.4, 12.4), '①', size=16)
    if st >= 2:
        pl.seg((-7, 13), (4.6, 1.4), RED if st == 2 else '#888', 2.4 if st == 2 else 1.4)
    pl.poly([pl_(pl, p) for p in (O, A, B, C)], '#111', 2)
    if st == 1:
        pl.seg(C, A, BLU, 2, '6,4')
        pl.seg(O, B, BLU, 3)
        pl.pt(E, 'E(0, 3)', 32, 14, BLU, 14)
        pl.lab((1.5, 3), '3', 0, -11, 15, RED, bold=True)
        pl.lab((0, 1.5), '3', -10, 0, 15, RED, bold=True)
        pl.lab((0, 4.5), '3', -10, 0, 15, RED, bold=True)
    if st == 3:
        pl.seg(C, A, '#111', 2)
        pl.seg(D, (-6, 3), RED, 2.6, '6,4')
        pl.seg((-6, 3), C, '#888', 1.4, '3,3')
        pl.seg(O, E, BLU, 2.6)
        pl.lab((-6, 7.5), '9', -12, 0, 16, RED, bold=True)
        pl.lab((0, 1.5), '3', 10, 0, 16, BLU, bold=True)
        pl.lab((0, 3), '6', 0, -10, 15, '#111', bold=True)
    if st == 4:
        pl.seg(D, (1.4, 0.9), RED, 2.6)
        pl.pt(E, 'E', 12, 10, RED, 15)
    pl.pt(B, 'B(0, 6)' if st >= 1 else 'B', 30 if st >= 1 else 12, -8)
    pl.pt(A, 'A(3, 3)' if st >= 1 else 'A', 32 if st >= 1 else 12, 6)
    pl.pt(C, 'C', -12, 6)
    if st >= 2:
        pl.pt(D, 'D(−6, 12)', 42, 2, RED if st == 2 else '#111', 15)
    return pl.svg()


def pl_(pl, p):
    return (pl.X(p[0]), pl.Y(p[1]))


Q3 = '右の図のように，y 軸上に点 B をとり，線分 OB を対角線とする正方形 OABC を考える。このとき，点 A と点 C は，放物線 \\(y=\\dfrac{1}{3}x^{2}\\)…①上にあり，点 A の x 座標は正である。また，辺 AB の延長と放物線①との交点を D とする。点 B の y 座標が 6 のとき，次の各問いに答えよ。'


def p31():
    h = Q('大問3(1)', '関数', '正方形の対角線から A を求める', Q3 + '<br>(1) 直線 AB の方程式を求めよ。', m('y=-x+6'), f3(0), 52, daimon=D3)
    h += kata(['正方形の対角線は、長さが等しく、まん中で垂直に交わる', 'B(0, 6) → まん中 E(0, 3)、A は E から右へ 3', '傾き ＝ y の増加量 を x の増加量 でわる'])
    s1 = step(1, '点 A の座標を求める', '<p>対角線 OB＝6 のまん中が E(0, 3)。</p><p>AE＝OE＝3（対角線の半分どうし）なので、A は E から右へ 3。</p>' + calc([
        (r'A(3,\ 3)', ''), (r'y=\dfrac13\times3^2=\dfrac{9}{3}=3', '確かめ：A は放物線①の上')]), f3(1), 60)
    s2 = step(2, '直線 AB の式', calc([
        (r'\text{傾き}=\dfrac{6-3}{0-3}=\dfrac{3}{-3}=-1', 'A(3, 3) → B(0, 6)'),
        (r'\text{切片}=6', 'B は y 軸上の点'),
        (r'y=-x+6', ''),
    ]))
    return problem([h, s1, s2 + miss(['× 傾きを ＋1 とする → ○ 右へ進むと下がる直線なので傾きは −'])])


def p32():
    h = Q('大問3(2)', '関数', '放物線と直線の交点', '(2) 点 D の座標を求めよ。', m('D(-6,\\ 12)'))
    h += kata(['放物線①と直線 AB の式を「＝」でつなぐ', '両辺に 3 をかけて分数をなくし、( )( ) にする', 'A でない方の x が D'])
    s1 = step(1, '2 つの式をつなぐ', calc([
        (r'\dfrac13x^2=-x+6', ''),
        (r'x^2=-3x+18', '両辺に 3 をかける'),
        (r'x^2+3x-18=0', '移項'),
    ]))
    s2 = step(2, 'かけて −18、たして 3 の組をさがす', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (
        pairs(-18, 3, [(-1, 18), (-2, 9), (-3, 6)]),
        calc([(r'(x-3)(x+6)=0', ''), (r'x=3,\ -6', ''), (r'x=3\ \text{は A}\to D\ \text{は}\ x=-6', '')])))
    s3 = step(3, 'y 座標を求める', calc([(r'y=-(-6)+6=12', '直線 AB の式に入れる'), (r'D(-6,\ 12)', '')]), f3(2), 56)
    return problem([h, s1, s2, s3 + miss(['× x＝3 を答える → ○ x＝3 は点 A。もう 1 つの交点が D'])])


def p33():
    h = Q('大問3(3)', '関数', '四角形を 2 つの三角形に分ける', '(3) 四角形 OADC の面積を求めよ。', m('36'))
    h += kata(['対角線 AC で、△ADC と △AOC に分ける', 'AC は x 軸に平行 → 底辺 AC＝6', '高さは y 座標の差で求める'])
    s1 = step(1, 'AC で 2 つの三角形に分ける', calc([
        (r'AC=3-(-3)=6', 'A(3, 3)、C(−3, 3)：x 座標の差'),
        (r'\triangle ADC\ \text{の高さ}=12-3=9', 'D と AC の y 座標の差'),
        (r'\triangle AOC\ \text{の高さ}=3-0=3', 'AC と O の y 座標の差'),
    ]), f3(3), 60)
    s2 = step(2, '面積をたす', calc([
        (r'\triangle ADC=\dfrac{6\times9}{2}=27', '底辺×高さ を 2 でわる'),
        (r'\triangle AOC=\dfrac{6\times3}{2}=9', ''),
        (r'27+9=36', ''),
    ]))
    return problem([h, s1, s2 + miss(['× 高さを D の y 座標 12 にする → ○ AC（y＝3）からの高さなので 12−3'])])


def p34():
    h = Q('大問3(4)', '関数', '面積を 2 等分する直線', '(4) 点 D を通り，正方形 OABC の面積を 2 等分する直線の方程式を求めよ。', m(r'y=-\dfrac{3}{2}x+3'))
    h += kata(['正方形（平行四辺形）の面積を 2 等分する直線は、対角線の交点（中心）を通る', '中心 E(0, 3) と D(−6, 12) を通る直線を求める'])
    s1 = step(1, '中心 E を通れば 2 等分', '<p>正方形の中心 E を通る直線で切ると、切られた 2 つの部分は E を中心に 180° 回すとぴったり重なる → 面積が等しい。</p>'
              '<p>同じ色どうし（オレンジ・青）が同じ面積。</p>', f3(4), 60)
    s2 = step(2, '直線 DE の式', calc([
        (r'\text{傾き}=\dfrac{3-12}{0-(-6)}=\dfrac{-9}{6}=-\dfrac{3}{2}', 'D(−6, 12) → E(0, 3)'),
        (r'\text{切片}=3', 'E は y 軸上の点'),
        (r'y=-\dfrac{3}{2}x+3', ''),
    ]))
    return problem([h, s1, s2 + miss(['× B や O を通る直線にする → ○ 面積を 2 等分するのは中心 E を通る直線'])])


# ====================== 大問4 ======================
G4 = G(-0.3, 5.3, -0.45, 2.75, 280, 22)
P4 = dict(B=(0, 0), C=(5, 0), A=(3.2, 2.4), O=(20 / 7, 0), D=(16 / 7 * 0.8, 16 / 7 * 0.6), E=(3.2 + 12 / 7 * 0.6, 2.4 - 12 / 7 * 0.8))
R4 = 12 / 7


def f4(st=0):
    P = {k: G4(v) for k, v in P4.items()}
    r = R4 * G4.k
    O = P['O']
    cen = G4((2.5, 0.9))
    s = ''
    # 影の部分
    shade = '<path d="M %.1f %.1f L %.1f %.1f A %.1f %.1f 0 0 1 %.1f %.1f Z" fill="%s" stroke="none"/>' % (
        P['A'][0], P['A'][1], P['D'][0], P['D'][1], r, r, P['E'][0], P['E'][1], '#9e9e9e' if st in (0, 1, 2) else '#ffcdd2')
    if st == 3:
        s += poly([P['A'], P['D'], O, P['E']], '#fff59d', ORG, 2.5, 0.9)
        s += '<path d="M %.1f %.1f L %.1f %.1f A %.1f %.1f 0 0 1 %.1f %.1f Z" fill="#bbdefb" stroke="%s" stroke-width="2"/>' % (O[0], O[1], P['D'][0], P['D'][1], r, r, P['E'][0], P['E'][1], BLU)
    elif st == 4:
        s += shade
    else:
        s += shade
    if st == 2:
        s += poly([P['A'], P['B'], P['C']], '#fff3e0', 'none', 0, 0.6) + poly([P['D'], P['B'], O], '#bbdefb', BLU, 2, 0.8)
    s += poly([P['A'], P['B'], P['C']], 'none', '#000', 1.8)
    s += '<path d="M %.1f %.1f A %.1f %.1f 0 0 1 %.1f %.1f" fill="none" stroke="#000" stroke-width="1.6"/>' % (O[0] - r, O[1], r, r, O[0] + r, O[1])
    s += rightmark(P['A'], P['B'], P['C'], 10)
    if st >= 1:
        s += line(O, P['D'], BLU, 2) + line(O, P['E'], BLU, 2)
        s += rightmark(P['D'], P['B'], O, 8, BLU) + rightmark(P['E'], P['C'], O, 8, BLU)
        s += lab(P['D'], 'D', O, 13) + lab(P['E'], 'E', O, 13)
    else:
        s += lab(P['D'], 'D', O, 13)
    s += dot(O) + text((O[0], O[1] + 15), 'O', 15, '#000', 'middle', 'bold')
    for k in 'ABC':
        s += lab(P[k], k, cen, 13)
    if st == 0 or st == 1:
        s += text(lerp(P['A'], P['B'], 0.5), '', 1)
        s += text((lerp(P['A'], P['B'], 0.5)[0] - 14, lerp(P['A'], P['B'], 0.5)[1] - 12), '4', 15, NAVY, 'middle', 'bold')
        s += text((lerp(P['B'], P['C'], 0.5)[0], P['B'][1] + 28), '5', 15, NAVY, 'middle', 'bold')
    if st == 1:
        s += text((lerp(P['A'], P['C'], 0.5)[0] + 16, lerp(P['A'], P['C'], 0.5)[1] - 8), '3', 15, RED, 'middle', 'bold')
    if st == 2:
        s += text((lerp(O, P['D'], 0.5)[0] + 10, lerp(O, P['D'], 0.5)[1] + 4), 'r', 16, RED, 'middle', 'bold')
        s += text((lerp(P['A'], P['D'], 0.5)[0] - 10, lerp(P['A'], P['D'], 0.5)[1] - 10), 'r', 16, RED, 'middle', 'bold')
        s += text((lerp(P['B'], P['D'], 0.5)[0] - 18, lerp(P['B'], P['D'], 0.5)[1] - 10), '4−r', 15, RED, 'middle', 'bold')
        s += text((lerp(O, P['E'], 0.5)[0] - 6, lerp(O, P['E'], 0.5)[1] + 12), 'r', 16, RED, 'middle', 'bold')
    return G4.svg(s)


Q4 = '右の図のように，∠A＝90° の直角三角形 ABC があり，斜辺 BC 上に中心をもつ半円 O は他の 2 辺とそれぞれ接している。半円 O と辺 AB との接点を D，AB＝4，BC＝5 のとき，次の各問いに答えよ。'


def p41():
    h = Q('大問4(1)', '三平方の定理', '直角三角形の残りの辺', Q4 + '<br>(1) 辺 AC の長さを求めよ。', m('AC=3'), f4(0), 62, daimon=D4)
    h += SANHEI
    h += kata(['∠A＝90° → 斜辺は BC（直角の向かい側）', 'AB²＋AC²＝BC² に入れる'])
    s1 = step(1, '三平方の定理に入れる', calc([
        (r'AB^2+AC^2=BC^2', 'a＝AB、b＝AC、c＝BC（斜辺）'),
        (r'4^2+AC^2=5^2', ''),
        (r'16+AC^2=25', ''),
        (r'AC^2=25-16=9', '16 を移項'),
        (r'AC=3', '3×3＝9。長さなので ＋ だけ'),
    ]), f4(1), 62)
    return problem([h, s1 + miss(['× 4²＋5²＝41 → AC＝√41 とする → ○ いちばん長い辺（斜辺）は BC＝5'])], pack=True)


def p42():
    h = Q('大問4(2)', '相似', '接線と半径・相似な三角形', '(2) 線分 OD の長さを求めよ。', m(r'OD=\dfrac{12}{7}'))
    h += koshiki_tan()
    h += kata(['OD⊥AB、OE⊥AC → 四角形 ADOE は正方形 → AD＝OD＝r', '△ABC∽△DBO を、向きをそろえて並べてから証明する', '対応する辺の比で r を求める'])
    s1 = step(1, '正方形 ADOE を見つける', '<p>接線と半径は垂直 → ∠ADO＝∠AEO＝90°。∠A＝90° なので、4 つの角が全部 90°。</p>'
              '<p>OD＝OE（どちらも半径）→ 四角形 ADOE は<b>正方形</b>。</p>' + calc([
                  (r'OD=r\ \text{とおく}\to AD=r', ''), (r'DB=4-r', 'AB＝4 から AD をひく')]), f4(2), 62)
    pr = pair([G4(P4['A']), G4(P4['B']), G4(P4['C'])], [G4(P4['D']), G4(P4['B']), G4(P4['O'])], 'ABC', 'DBO',
              angs=[(0, RED, '#ffcdd2', None), (1, BLU, '#bbdefb', None)], sides=[(0, 1, '4', '4−r', NAVY), (0, 2, '3', 'r', NAVY)], W=440)
    s2 = step(2, '向きをそろえて並べる', '<p>直角（赤）を上、B の角（青・共通）を左下にそろえる。→ A↔D、B↔B、C↔O</p>' + wide(pr, 92))
    s3 = step(3, '証明のテンプレに入れる', pf([
        ('△ABC と △DBO において',),
        ('∠BAC＝∠BDO＝90°', '仮定 と 接線は接点を通る半径に垂直', '①'),
        ('∠ABC＝∠DBO', '共通な角', '②'),
        ('①，②より', '2 組の角がそれぞれ等しい'),
        ('△ABC∽△DBO',),
    ]))
    s4 = step(4, '比の式で r を求める', '<p>言葉の比の下に、数の比を書く。</p>' + ratio(['AB', 'DB', 'AC', 'DO'], ['4', '4−r', '3', 'r']) + calc([
        (r'4\times r=(4-r)\times3', '外側どうしの積 ＝ 内側どうしの積'),
        (r'4r=12-3r', '3 を (4−r) の中の両方にかける'),
        (r'7r=12', '−3r を移項'),
        (r'r=\dfrac{12}{7}', ''),
    ]))
    return problem([h, s1, s2, side(s3, s4) + miss(['× 4：r＝3：(4−r) と対応をまちがえる → ○ 並べた図で、同じ位置の辺どうしを比べる'])])


def koshiki_tan():
    O, T = (60, 95), (60, 25)
    s = circle(O, 70, '#000', 1.6).replace('r="70.0"', 'r="70"')
    s = '<path d="M -10 95 A 70 70 0 0 1 130 95" fill="none" stroke="#000" stroke-width="1.6"/>'
    s += line((-5, 25), (125, 25), '#000', 1.8) + line(O, T, BLU, 2.2) + rightmark(T, (125, 25), O, 9, RED) + dot(O) + dot(T)
    s += text((60, 108), 'O（中心）', 12) + text((95, 12), '接線', 12, '#000') + text((72, 60), '半径', 12, BLU, 'start', 'bold')
    return koushiki('接線と半径', '<p>円の<b>接線</b>は、接点を通る<b>半径</b>と<span class="r">垂直</span>に交わる（90°）。</p>', svg(130, 115, s), 30)


def p43():
    h = Q('大問4(3)', 'おうぎ形', '正方形 − おうぎ形', '(3) 辺 AB，辺 AC と半円 O で囲まれた影のついた部分の面積を求めよ。',
          m(r'\dfrac{144}{49}\left(1-\dfrac{1}{4}\pi\right)'))
    h += kata(['影の部分 ＝ 正方形 ADOE − おうぎ形 ODE（中心角 90°）', r'半径 \(r=\dfrac{12}{7}\) を使う', '答えの形 □（1−□π）に合わせて、共通な数でくくる'])
    s1 = step(1, '図で引き算の形を見る', '<p><span style="background:#fff59d">正方形 ADOE（黄）</span> から <span style="background:#bbdefb">おうぎ形 ODE（青）</span> をひくと、影の部分が残る。</p>', f4(3), 62)
    s2 = step(2, '正方形とおうぎ形の面積', calc([
        (r'\text{正方形}=\dfrac{12}{7}\times\dfrac{12}{7}=\dfrac{144}{49}', '1 辺 × 1 辺'),
        (r'\text{おうぎ形}=\pi\times\left(\dfrac{12}{7}\right)^2\times\dfrac{90}{360}', '中心角 90° は円の 4 分の 1'),
        (r'=\dfrac{144}{49}\pi\times\dfrac{1}{4}', ''),
    ]))
    s3 = step(3, r'ひいて、\(\dfrac{144}{49}\) でくくる', calc([
        (r'\dfrac{144}{49}-\dfrac{144}{49}\times\dfrac14\pi', ''),
        (r'=\dfrac{144}{49}\left(1-\dfrac{1}{4}\pi\right)', '共通な \\(\\dfrac{144}{49}\\) を前に出す'),
    ]))
    return problem([h, s1, s2, s3 + miss(['× おうぎ形を半円（中心角 180°）にする → ○ ∠DOE＝90° の部分だけ'])])


PROBS = [p11(), p12(), p13(), p14(), p15(), p21(), p22(), p23(), p24(), p25(), p31(), p32(), p33(), p34(), p41(), p42(), p43()]
