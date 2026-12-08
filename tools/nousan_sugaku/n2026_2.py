# -*- coding: utf-8 -*-
"""東京農業大学第三高校 2026年度 第2回 数学 くわしい解説"""
from nl import *

TITLE = '東京農業大学第三高校 2026年度 第2回 数学 くわしい解説'
COVER = ''
D1 = '大問1　計算（小問集合）'
D2 = '大問2　小問集合（2次方程式・確率・円・資料）'
D3 = '大問3　関数 y＝ax² と三角形の面積'
D4 = '大問4　直方体と三角すい'


# ====================== 大問1 ======================
def p11():
    h = Q('大問1(1)', '正負の数', '累乗 → わり算は分数に',
          r'\(-3^{2}\times(-3)^{3}\div(-9)^{2}\) を計算せよ。', m('3') + '（⑤）', daimon=D1,
          cho=[r'\frac13', r'-\frac13', r'\frac19', r'-\frac19', '3', '-3', '9', '-9'])
    h += junban(['累乗を計算する（−3² と (−3)² のちがいに注意）', '答えの符号を決める（− の数を数える）', '÷ のうしろを分母にして、1 本の分数で約分する'])
    s1 = step(1, '累乗を計算する', calc([
        (r'-3^2=-(3\times3)=-9', '2 乗するのは 3 だけ。− は前に残る'),
        (r'(-3)^3=(-3)\times(-3)\times(-3)=-27', '− が 3 個（奇数）→ −'),
        (r'(-9)^2=(-9)\times(-9)=81', '− が 2 個（偶数）→ ＋'),
    ]))
    s2 = step(2, '分数にして約分する', calc([
        (r'(-9)\times(-27)\div81', ''),
        (r'=+\dfrac{9\times27}{81}', '− が 2 個 → ＋。81 でわる → 分母へ'),
        (r'=\dfrac{243}{81}=3', '9×27＝243、243 を 81 でわると 3'),
    ]))
    return problem([h, s1, s2 + miss([r'× \(-3^2=9\) → ○ \(-3^2\) は 3×3 に − をつけて −9。\((-3)^2\) とはちがう'])], pack=True)


def p12():
    h = Q('大問1(2)', '平方根', '√ の計算をまとめて',
          r'\(\sqrt{48}-\dfrac{6}{\sqrt{3}}+(1-\sqrt{3})^{2}+(\sqrt{3}+1)(\sqrt{3}-1)\) を計算せよ。', m('6') + '（⑧）',
          cho=[r'2\sqrt3', r'-2\sqrt3', r'2+\sqrt3', r'2-\sqrt3', r'6+2\sqrt3', r'6-2\sqrt3', '4', '6'])
    h += junban([r'\(\sqrt{48}\) をはしご算で小さくする', r'\(\dfrac{6}{\sqrt3}\) を有理化する', '( )( ) を 4 回かけて展開する（2 つ）', '数どうし、√3 どうしをまとめる'])
    s1 = step(1, r'\(\sqrt{48}\) をはしご算で', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (
        ladder(48, [2, 2, 2, 2]), calc([(r'\sqrt{48}', ''), (r'=2\times2\sqrt3', '○が 2 つ'), (r'=4\sqrt3', '')])))
    s2 = step(2, '有理化する', calc([
        (r'\dfrac{6}{\sqrt3}=\dfrac{6\times\sqrt3}{\sqrt3\times\sqrt3}', ''),
        (r'=\dfrac{6\sqrt3}{3}=2\sqrt3', '6 と 3 を約分'),
    ]))
    s3 = step(3, '4 回かけて展開する', calc([
        (r'(1-\sqrt3)(1-\sqrt3)=1\times1+1\times(-\sqrt3)', '①②'),
        (r'\quad+(-\sqrt3)\times1+(-\sqrt3)\times(-\sqrt3)', '③④'),
        (r'=1-\sqrt3-\sqrt3+3=4-2\sqrt3', ''),
        (r'(\sqrt3+1)(\sqrt3-1)=\sqrt3\times\sqrt3+\sqrt3\times(-1)', '①②'),
        (r'\quad+1\times\sqrt3+1\times(-1)', '③④'),
        (r'=3-\sqrt3+\sqrt3-1=2', '−√3 と ＋√3 が消える'),
    ]))
    s4 = step(4, 'まとめる', calc([
        (r'4\sqrt3-2\sqrt3+(4-2\sqrt3)+2=4+2+(4-2-2)\sqrt3=6', '√3 は 0 個で消える'),
    ]))
    return problem([h, side(s1, s2), s3 + s4 + miss([r'× \(\sqrt{48}=2\sqrt{12}\) で止める → ○ ペアがなくなるまで、はしご算を続ける'])])


def p13():
    h = Q('大問1(3)', '式の計算', '累乗をふくむ乗除',
          r'\(\left(\dfrac{ab^{2}}{2}\right)^{3}\times\left(-\dfrac{3}{2ab}\right)^{2}\div\left(-\dfrac{3}{4}b\right)^{3}\) を計算せよ。', m(r'-\dfrac{2}{3}ab') + '（②）',
          cho=[r'\frac23ab', r'-\frac23ab', r'\frac38ab', r'-\frac38ab', r'\frac13ab', r'-\frac13ab', r'\frac12ab^2', r'-\frac12ab^2'])
    h += junban(['3 つの ( ) の累乗を、それぞれ計算する', '− の数を数えて、符号を先に決める', '÷ はひっくり返して ×、1 本の分数で約分する'])
    s1 = step(1, '累乗を計算する', calc([
        (r'\left(\dfrac{ab^2}{2}\right)^3=\dfrac{a^3b^6}{8}', '3 回かける。b²×b²×b²＝b⁶、2×2×2＝8'),
        (r'\left(-\dfrac{3}{2ab}\right)^2=\dfrac{9}{4a^2b^2}', '− が 2 個 → ＋'),
        (r'\left(-\dfrac34b\right)^3=-\dfrac{27b^3}{64}', '− が 3 個 → −'),
    ]))
    s2 = step(2, '符号を決めて、1 本の分数にする', calc([
        (r'\dfrac{a^3b^6}{8}\times\dfrac{9}{4a^2b^2}\div\left(-\dfrac{27b^3}{64}\right)', '− は 1 個 → 答えは −'),
        (r'=-\dfrac{a^3b^6}{8}\times\dfrac{9}{4a^2b^2}\times\dfrac{64}{27b^3}', 'ひっくり返して ×'),
        (r'=-\dfrac{a^3b^6\times9\times64}{8\times4a^2b^2\times27b^3}', ''),
    ]))
    s3 = step(3, '数と文字を別々に約分', calc([
        (r'\text{数：}\dfrac{9\times64}{8\times4\times27}=\dfrac{9\times2}{27}=\dfrac{2}{3}', '64 と 8×4＝32 → 2 と 1、9 と 27 → 1 と 3'),
        (r'\text{文字：}\dfrac{a^3b^6}{a^2b^2b^3}=\dfrac{a^3b^6}{a^2b^5}=ab', 'a は 3−2＝1 個、b は 6−5＝1 個残る'),
        (r'\text{答え：}-\dfrac23ab', ''),
    ]))
    return problem([h, s1, s2, s3 + miss([r'× \(\left(-\dfrac34b\right)^3\) の − を落とす → ○ 3 乗（奇数回）なので − が残る'])])


def p14():
    h = Q('大問1(4)', '式の計算', '分数の式を 3 つ通分',
          r'\(\dfrac{3a-4b}{2}-\dfrac{2a+4b}{3}-\dfrac{3a-2b}{4}\) を計算せよ。', m(r'\dfrac{a-34b}{12}') + '（④）',
          cho=[r'\frac{a-44b}{12}', r'\frac{-a-34b}{12}', r'\frac{a-14b}{12}', r'\frac{a-34b}{12}', r'\frac{-a+34b}{12}', r'\frac{a+34b}{12}', r'\frac{a-46b}{12}', r'\frac{a-30b}{12}'])
    h += junban(['分母 2・3・4 の最小公倍数 12 にそろえる', '分子にかけた数を、かっこの中のそれぞれにかける（分配法則）', '− のうしろのかっこは符号が全部かわる', 'a どうし、b どうしをまとめる'])
    s1 = step(1, '分母を 12 にそろえる（通分）', calc([
        (r'=\dfrac{6(3a-4b)}{12}-\dfrac{4(2a+4b)}{12}-\dfrac{3(3a-2b)}{12}', '分母 2 は ×6、3 は ×4、4 は ×3'),
        (r'=\dfrac{6(3a-4b)-4(2a+4b)-3(3a-2b)}{12}', '1 本の分数に'),
    ]))
    s2 = step(2, '分子のかっこをはずす（分配法則）', bunpai(
        [('6', 'c1'), ('(', ''), ('3a', 't1'), ('−4b', 't1'), (')', ''), ('−4', 'c2'), ('(', ''), ('2a', 't2'), ('+4b', 't2'), (')', ''), ('−3', 'c3'), ('(', ''), ('3a', 't3'), ('−2b', 't3'), (')', '')], fs=22) + calc([
        (r'=\dfrac{18a-24b-8a-16b-9a+6b}{12}', '−4×4b＝−16b、−3×(−2b)＝＋6b'),
        (r'=\dfrac{a-34b}{12}', 'a：18−8−9＝1、b：−24−16＋6＝−34'),
    ]))
    return problem([h, s1, s2 + miss([r'× \(-3(3a-2b)=-9a-6b\) → ○ \(-3\times(-2b)=+6b\)'])])


def p15():
    h = Q('大問1(5)', '式の値', '式を変形してから代入する',
          r'\(x=2+\sqrt{3}\)，\(y=2-\sqrt{3}\) のとき，\(x^{2}-2xy+y^{2}-5x-5y\) の値を求めよ。', m('-8') + '（⑧）',
          cho=[r'12+10\sqrt3', r'12+8\sqrt3', '32', '36', r'12-10\sqrt3', r'12-8\sqrt3', '-4', '-8'])
    h += junban([r'\(x^2-2xy+y^2=(x-y)^2\)、\(-5x-5y=-5(x+y)\) に変形する', r'\(x-y\) と \(x+y\) を先に計算する', '代入する'])
    s1 = step(1, '式を変形する', calc([
        (r'x^2-2xy+y^2-5x-5y=(x-y)^2-5(x+y)', ''),
    ]) + '<p class="g">確かめ：(x−y)(x−y) を 4 回かけると x²−xy−xy＋y²＝x²−2xy＋y²</p>')
    s2 = step(2, 'x−y と x＋y', calc([
        (r'x-y=(2+\sqrt3)-(2-\sqrt3)=2\sqrt3', '2 が消え、√3＋√3'),
        (r'x+y=(2+\sqrt3)+(2-\sqrt3)=4', '√3 が消える'),
    ]))
    s3 = step(3, '代入する', calc([
        (r'(2\sqrt3)^2-5\times4', ''),
        (r'=4\times3-20=12-20=-8', '(2√3)²＝2×2×√3×√3'),
    ]))
    return problem([h, s1, s2, s3 + miss([r'× \((2\sqrt3)^2=2\times3=6\) → ○ 2 も 2 乗して 4×3＝12'])])


# ====================== 大問2 ======================
def p21():
    h = Q('大問2(1)', '2次方程式', '解を代入して連立方程式',
          r'2次方程式 \(2x^{2}+ax+b=0\) が \(-3\) と \(2\) を解にもつとき，定数 \(a\)，\(b\) の値を求めよ。', m('a=2,\\ b=-12'), daimon=D2)
    h += kata(['解は「代入すると式が 0 になる数」', 'x＝−3 と x＝2 を代入して、a, b の式を 2 つ作る', '縦に並べてひき、b を消す（連立方程式）'])
    s1 = step(1, '解を代入して式を 2 つ作る', calc([
        (r'2\times(-3)^2+a\times(-3)+b=0', 'x＝−3 を代入'),
        (r'18-3a+b=0\ \to\ -3a+b=-18', '…①'),
        (r'2\times2^2+a\times2+b=0', 'x＝2 を代入'),
        (r'8+2a+b=0\ \to\ 2a+b=-8', '…②'),
    ]))
    s2 = step(2, '縦に並べてひく（b が消える）', hissan([
        dict(lab='①', t=['-3a', '+b', '=', '-18']),
        dict(lab='②', op='-)', t=['2a', '+b', '=', '-8']),
        dict(line=True, t=['-5a', '', '=', '-10']),
    ]) + '<p class="g">縦にひく：−3a−2a＝−5a、b−b＝0、−18−(−8)＝−10</p>' + calc([(r'a=\dfrac{-10}{-5}=2', '')]))
    s3 = step(3, 'a＝2 を②に代入', calc([
        (r'2\times\fcolorbox{#c00000}{#ffebee}{$2$}+b=-8', 'a のところに 2'),
        (r'4+b=-8\ \to\ b=-12', '4 を移項'),
    ]))
    return problem([h, s1, side(s2, s3) + miss([r'× \(-18-(-8)=-26\) → ○ ひく数が − のときは ＋ に直して \(-18+8=-10\)'])])


def fig_sq():
    s = poly([(20, 30), (120, 30), (120, 130), (20, 130)], '#e3f2fd', NAVY, 2)
    s += text((70, 18), 'x', 16, NAVY, 'middle', 'bold') + text((8, 80), 'x', 16, NAVY, 'middle', 'bold') + text((70, 80), '正方形', 14)
    s += text((145, 80), '→', 22, '#555', 'middle', 'bold')
    s += poly([(175, 50), (255, 50), (255, 150), (175, 150)], '#fff3e0', ORG, 2)
    s += poly([(175, 30), (255, 30), (255, 50), (175, 50)], '#ffcdd2', RED, 1.4, 0.8, '4,3')
    s += poly([(255, 30), (275, 30), (275, 150), (255, 150)], '#eeeeee', '#999', 1.2, 0.9, '4,3')
    s += text((215, 100), '長方形', 14) + text((215, 40), '+1', 12, RED, 'middle', 'bold') + text((265, 160), '−2', 12, '#666', 'middle', 'bold')
    s += text((215, 166), 'x−2', 15, ORG, 'middle', 'bold') + text((160, 100), 'x+1', 15, ORG, 'middle', 'bold')
    return svg(290, 175, s)


def p22():
    h = Q('大問2(2)', '2次方程式の利用', '正方形と長方形の面積',
          'ある正方形の縦の長さを 1cm 長くし，横の長さを 2cm 短くした長方形を作ったところ，長方形の面積がもとの正方形の面積の半分になった。このとき，もとの正方形の 1 辺の長さを求めよ。',
          m(r'1+\sqrt5') + ' cm')
    h += kata(['1 辺を x cm とおき、長方形は 縦 x＋1、横 x−2', '「長方形 ＝ 正方形の半分」の式を作り、両辺を 2 倍して分数をなくす', '( )( ) にできなければ解の公式', 'x−2 が正になる解だけ答える'])
    s1 = step(1, '図で長さを表す', '<p>もとの正方形：たて x、よこ x</p><p>長方形：たて <b class="r">x＋1</b>、よこ <b class="o">x−2</b></p><p>面積：長方形 ＝ 正方形の半分</p>', fig_sq(), 74)
    s2 = step(2, '式を作る', calc([
        (r'(x+1)(x-2)=\dfrac{1}{2}x^2', '長方形 ＝ 正方形の半分'),
        (r'x\times x+x\times(-2)+1\times x+1\times(-2)=\dfrac12x^2', '4 回かける'),
        (r'x^2-x-2=\dfrac12x^2', ''),
        (r'2x^2-2x-4=x^2', '両辺に 2 をかける'),
        (r'x^2-2x-4=0', 'x² を左へ移項'),
    ]))
    s3 = step(3, '組をさがす → ない → 解の公式', '<div class="sflex"><div>%s</div><div class="stx"><p>−2 になる組がない → 解の公式</p></div></div>' % pairs(-4, -2, [(1, -4), (-1, 4), (2, -2)]) + calc([
        (r'x=\dfrac{-(-2)\pm\sqrt{(-2)^2-4\times1\times(-4)}}{2\times1}', 'a＝1、b＝−2、c＝−4'),
        (r'=\dfrac{2\pm\sqrt{20}}{2}=\dfrac{2\pm2\sqrt5}{2}=1\pm\sqrt5', '√20＝2√5（はしご算：2 が ペア）'),
    ]))
    s3 += why('答えを選ぶ：1−√5 は負なので×。1＋√5（約 3.24）なら よこ x−2 も正 → ○')
    return problem([h, s1, s2, s3 + miss([r'× \(1\pm\sqrt5\) と 2 つ答える → ○ 長さなので正のほうだけ'])])


def fig_tree3():
    s = ''
    rh = 19
    cnt = 0
    tot = 0
    cols = [(1, 2), (3, 4), (5,)]
    H = 0
    for ci, avals in enumerate(cols):
        x0 = 4 + ci * 168
        y = 16
        for a in avals:
            ys_a = []
            for op in ('+', '×'):
                ys = [y + k * rh for k in range(3)]
                ry = (ys[0] + ys[-1]) / 2
                ys_a.append(ry)
                for c, yy in zip((6, 7, 8), ys):
                    v = a + c if op == '+' else a * c
                    ok = v % 6 == 0
                    tot += 1
                    s += line((x0 + 50, ry), (x0 + 78, yy), '#999', 1)
                    s += text((x0 + 86, yy), str(c), 15, RED if ok else '#000', 'middle', 'bold' if ok else 'normal')
                    s += text((x0 + 100, yy), '→ %d' % v, 13, RED if ok else '#666', 'start', 'bold' if ok else 'normal')
                    if ok:
                        cnt += 1
                        s += text((x0 + 152, yy), '○', 15, RED, 'middle', 'bold')
                y = ys[-1] + rh * 1.15
            ra = (ys_a[0] + ys_a[1]) / 2
            for op, ry in zip(('+', '×'), ys_a):
                s += line((x0 + 22, ra), (x0 + 36, ry), '#999', 1)
                s += text((x0 + 44, ry), op, 16, BLU, 'middle', 'bold')
            s += text((x0 + 12, ra), str(a), 18, '#000', 'middle', 'bold')
            y += rh * 0.6
        H = max(H, y)
    for ci in range(3):
        x0 = 4 + ci * 168
        s += text((x0 + 12, H + 4), 'A', 12, '#666') + text((x0 + 44, H + 4), 'B', 12, '#666') + text((x0 + 86, H + 4), 'C', 12, '#666') + text((x0 + 118, H + 4), '結果', 12, '#666')
    assert cnt == 8 and tot == 30
    return svg(510, int(H + 14), s, maxw=600)


def p23():
    h = Q('大問2(3)', '確率', 'カードで式を作る',
          '袋 A には 1 から 5 までの自然数，袋 B には加法と乗法，袋 C には 6 から 8 までの自然数が 1 つずつ書かれたカードが 1 枚ずつ入っている。3 つの袋から 1 枚ずつカードを取り出し，左から袋 A，袋 B，袋 C の順にカードを並べて式を作る。このとき，計算結果が 6 の倍数になる確率を求めよ。',
          m(r'\dfrac{4}{15}'), fig_bags([1, 2, 3, 4, 5], ['+', '×'], '袋 A', '袋 B') , 70)
    h += kata(['樹形図を A → B（＋か×）→ C の順に全部かく', 'それぞれの結果を書き、6 の倍数（6, 12, 18, 24, 30, 36, 42…）に○', '（○の数）を（全部の数）でわる分数にして約分'])
    t = fig_tree3()
    c = calc([
        (r'\text{全部}=5\times2\times3=30', 'A×B×C'),
        (r'\text{○}=8\ \text{通り}', '＋2、×6'),
        (r'\dfrac{8}{30}=\dfrac{4}{15}', '2 で約分'),
    ])
    s1 = step(1, '樹形図を全部かいて（結果も書く）、数える', '<p>例：A が 3、B が ×、C が 8 → 3×8＝24（6 の倍数 ○）</p><div class="sflex"><div style="width:122mm">%s</div><div class="stx">%s</div></div>' % (t, c))
    return problem([h, s1 + miss(['× 3×8＝24 を見落とす → ○ C が 6 でなくても、かけ算で 6 の倍数になることがある'])], nocol=True)


# ---- 内接円 ----
def _inc():
    import math as M
    C = (M.sqrt(3), 0.0)
    Bx = -1 / M.tan(M.radians(15))
    B = (Bx, 0.0)
    # A：B から 30°、C から 120° の方向
    t = (C[0] - B[0]) * M.sin(M.radians(60)) / M.sin(M.radians(90))
    A = (B[0] + t * M.cos(M.radians(30)), t * M.sin(M.radians(30)))
    O, Dp = (0.0, 1.0), (0.0, 0.0)
    E = (M.sqrt(3) + M.sqrt(3) * M.cos(M.radians(120)), M.sqrt(3) * M.sin(M.radians(120)))
    return dict(A=A, B=B, C=C, O=O, D=Dp, E=E)


I4 = _inc()
GI = G(-3.9, 2.05, -0.35, 2.05, 330, 20)


def f24(st=0):
    P = {k: GI(v) for k, v in I4.items()}
    r = GI.k
    O, C, D, E = P['O'], P['C'], P['D'], P['E']
    s = ''
    col = '#9e9e9e' if st == 0 else '#ffcdd2'
    if st in (0, 3):
        s += '<path d="M %.1f %.1f L %.1f %.1f A %.1f %.1f 0 0 0 %.1f %.1f Z" fill="%s"/>' % (C[0], C[1], D[0], D[1], r, r, E[0], E[1], col)
    if st == 2:
        s += poly([O, D, C], '#fff59d', ORG, 1.6, 0.8) + poly([O, E, C], '#bbdefb', BLU, 1.6, 0.8)
    if st == 3:
        s += '<path d="M %.1f %.1f L %.1f %.1f A %.1f %.1f 0 0 0 %.1f %.1f Z" fill="#bbdefb" stroke="%s" stroke-width="1.6" fill-opacity="0.7"/>' % (O[0], O[1], D[0], D[1], r, r, E[0], E[1], BLU)
    s += poly([P['A'], P['B'], C], 'none', '#000', 1.8) + circle(O, r)
    s += line(O, D, '#000', 1.6) + line(O, C, '#000', 1.6)
    if st >= 2:
        s += line(O, E, '#000', 1.6) + rightmark(E, C, O, 8) + lab(E, 'E', O, 14)
    s += rightmark(D, C, O, 8)
    s += dot(O) + text((O[0] - 12, O[1] - 8), 'O', 15, '#000', 'middle', 'bold')
    cen = GI((-0.6, 0.7))
    for k in 'ABC':
        s += lab(P[k], k, cen, 13)
    s += text((D[0], D[1] + 15), 'D', 15, '#000', 'middle', 'bold')
    s += text((D[0] - 9, (O[1] + D[1]) / 2), '1', 15, NAVY, 'middle', 'bold') + text(((D[0] + C[0]) / 2, D[1] + 15), '√3', 15, NAVY, 'middle', 'bold')
    if st >= 1:
        s += text(((O[0] + C[0]) / 2 + 8, (O[1] + C[1]) / 2 - 8), '2', 16, RED, 'middle', 'bold')
        s += angn(O, D, C, 20, RED, '60°', (O[0] - 52, O[1] + 30), 1)
    if st >= 2:
        s += angn(O, C, E, 26, BLU, '60°', (O[0] + 18, O[1] - 50), 2)
    return GI.svg(s)


def fig_3060():
    A, B, C = (20, 120), (130, 120), (20, 30)
    s = poly([A, B, C], '#fff', '#000', 1.8) + rightmark(A, B, C, 9)
    s += text((10, 78), '1', 15, BLU, 'middle', 'bold') + text((75, 135), '√3', 15, BLU, 'middle', 'bold') + text((88, 66), '2', 15, RED, 'middle', 'bold')
    s += angmark(C, A, B, 18, ORG, 1.6) + text((34, 56), '60°', 12, ORG, 'start', 'bold')
    s += angmark(B, A, C, 26, ORG, 1.6) + text((92, 112), '30°', 12, ORG, 'middle', 'bold')
    return svg(145, 145, s)


def p24():
    h = Q('大問2(4)', '円', '内接円と 30°・60°・90° の三角形',
          '右の図のように，△ABC に内接する円の中心を O，この円と辺 BC との接点を D とする。OD＝1，CD＝\\(\\sqrt3\\) のとき，辺 AC，辺 BC と円 O で囲まれた影のついた部分の面積を求めよ。',
          m(r'\sqrt3-\dfrac{1}{3}\pi'), f24(0), 70, daimon=None)
    h += SANHEI + koushiki('30°・60°・90° の直角三角形', '<p>正三角形を半分にした形。辺の比は <span class="r">1：2：√3</span>。</p><p>いちばん短い辺（1）の向かいが 30°、√3 の向かいが 60°。</p>', fig_3060(), 32)
    h += kata(['三平方の定理で OC を求める → 1：2：√3 の三角形とわかる', '△OCD≡△OCE（接点 E を AC 上にとる）→ ∠DOE＝120°', '影 ＝ △OCD＋△OCE − おうぎ形 ODE'])
    s1 = step(1, '① OC と ∠COD を求める', calc([
        (r'OC^2=1^2+(\sqrt3)^2=4', '三平方'),
        (r'OC=2', ''),
        (r'1:\sqrt3:2\ \to\ \angle COD=60^\circ', '√3 の向かい'),
    ]), f24(1), 54)
    pr = pair([GI(I4['O']), GI(I4['D']), GI(I4['C'])], [GI(I4['O']), GI(I4['E']), GI(I4['C'])], 'ODC', 'OEC',
              angs=[(1, RED, '#ffcdd2', None)], sym='≡', W=400, H=170)
    s2 = step(2, '② △OCD と △OCE は合同', '<p>辺 AC との接点を E とする。向きをそろえて並べる（直角を右下に）。</p>' + wide(pr, 92) + pf([
        ('△OCD と △OCE において',),
        ('∠ODC＝∠OEC＝90°', '接線は接点を通る半径に垂直', '①'),
        ('OD＝OE', '円の半径', '②'),
        ('OC＝OC', '共通な辺', '③'),
        ('①，②，③より', '直角三角形の斜辺と他の 1 辺がそれぞれ等しい'),
        ('△OCD≡△OCE',),
    ]) + calc([(r'\angle COE=\angle COD=60^\circ', '合同な図形の対応する角'), (r'\angle DOE=60^\circ+60^\circ=120^\circ', '')]), f24(2), 62)
    s3 = step(3, '影の部分の面積', calc([
        (r'\triangle OCD+\triangle OCE=\dfrac{\sqrt3\times1}{2}\times2=\sqrt3', '三角形 2 つ'),
        (r'\text{おうぎ形}=\pi\times1^2\times\dfrac{120}{360}=\dfrac13\pi', '120°'),
        (r'\sqrt3-\dfrac13\pi', '赤 ＝ 三角形 − 青'),
    ]), f24(3), 54)
    return problem([h, s1, s2, s3 + miss(['× △OCD 1 つだけから、おうぎ形をひく → ○ 影は辺 AC 側にも広がっている。△OCE も入れる'])])


def fig_hist(hl=False):
    v = [1, 5, 4, 0, 3, 5, 2]
    x0, y0, cw, ch = 40, 190, 38, 26
    s = ''
    for k in range(7):
        s += line((x0, y0 - k * ch), (x0 + 7 * cw, y0 - k * ch), '#ddd', 1)
        s += text((x0 - 12, y0 - k * ch), str(k), 13, '#444')
    for i, n in enumerate(v):
        fill = '#ffcdd2' if (hl and i >= 5) else '#b0bec5'
        if n:
            s += poly([(x0 + i * cw, y0), (x0 + (i + 1) * cw, y0), (x0 + (i + 1) * cw, y0 - n * ch), (x0 + i * cw, y0 - n * ch)], fill, '#333', 1.4)
            s += text((x0 + i * cw + cw / 2, y0 - n * ch - 11), '%d人' % n, 13, RED if (hl and i >= 5) else NAVY, 'middle', 'bold')
        s += text((x0 + i * cw + cw / 2, y0 + 14), str(i), 14, '#000')
    s += line((x0, y0), (x0 + 7 * cw, y0), '#000', 1.6) + line((x0, y0), (x0, y0 - 6.5 * ch), '#000', 1.6)
    s += text((x0 + 7 * cw + 16, y0 + 14), '(冊)', 12, '#444') + text((x0 - 10, 8), '(人)', 12, '#444')
    return svg(330, 212, s)


def p25():
    h = Q('大問2(5)', 'データの活用', 'ヒストグラムの平均値と割合',
          'あるクラスの生徒 20 人について 1 か月間に読んだ本の冊数を調査した結果をヒストグラムに表した。<br>（ア）1 か月間に読んだ本の冊数の平均値を求めよ。<br>（イ）1 か月間に読んだ本の冊数が 5 冊以上であった生徒の人数は全体の何％か求めよ。',
          '（ア）' + m('3.1') + ' 冊　（イ）' + m('35') + ' ％', fig_hist(), 58)
    h += koushiki('平均値', r'<p style="font-size:13pt">平均値 ＝ \(\dfrac{\text{データの合計}}{\text{人数}}\)　　（冊数 × 人数 を全部たして、人数でわる）</p>')
    tb = '<table class="grid" style="font-size:12pt"><tr><th>冊数</th>' + ''.join('<td>%d</td>' % i for i in range(7)) + '<th>合計</th></tr><tr><th>人数</th>' + ''.join(
        '<td>%d</td>' % n for n in [1, 5, 4, 0, 3, 5, 2]) + '<td>20</td></tr><tr><th>冊数×人数</th>' + ''.join('<td>%d</td>' % (i * n) for i, n in enumerate([1, 5, 4, 0, 3, 5, 2])) + '<td class="y">62</td></tr></table>'
    s1 = step(1, '（ア）冊数×人数 を表にして合計する', '<p>棒の高さ（人数）を読みとり、冊数とかける。</p>' + tb + calc([
        (r'0+5+8+0+12+25+12=62', '読んだ本の合計（冊）'),
        (r'\text{平均値}=\dfrac{62}{20}=3.1', '62 を 20 でわる'),
    ]))
    s2 = step(2, '（イ）5 冊以上の人数と割合', '<p>赤い棒（5 冊・6 冊）の人数をたす。</p>' + calc([
        (r'5+2=7\ \text{人}', ''),
        (r'\dfrac{7}{20}\times100=35\ (\%)', '割合 ×100 で ％'),
    ]), fig_hist(True), 60)
    return problem([h, s1, s2 + miss(['× 5 冊以上に 4 冊の人も入れる → ○「以上」はその数をふくみ、それより大きい（5 冊と 6 冊）'])])


# ====================== 大問3 ======================
def f3(st=0):
    pl = Plane(280, 250, -5.4, 5.2, -0.9, 5.6)
    f = lambda x: x * x / 4
    A, B, O = (-2, 1), (4, 4), (0, 0)
    if st == 2:
        pl.poly([pl_(pl, p) for p in (O, A, (0, 2))], ORG, 1, '#ffe0b2')
        pl.poly([pl_(pl, p) for p in (O, (0, 2), B)], BLU, 1, '#bbdefb')
    if st == 3:
        pl.poly([pl_(pl, p) for p in ((-4, 0), (4 / 3, 0), B)], BLU, 1, '#bbdefb')
        pl.poly([pl_(pl, p) for p in ((-4, 0), (4 / 3, 0), A)], ORG, 1, '#ffe0b2')
    pl.curve(f, -4.6, 4.6)
    pl.lab((4.6, 5.2), 'y＝ax²', -10, 0, 14)
    if st >= 2:
        pl.seg((-4.8, -0.4), (5.0, 4.5), RED if st == 2 else '#555', 2)
    if st >= 1 and st != 3:
        pl.poly([pl_(pl, p) for p in (O, A, B)], '#111', 2)
    if st == 1:
        pl.seg((-2, 0), A, '#888', 1.2, '4,3')
        pl.seg((0, 1), A, '#888', 1.2, '4,3')
        pl.seg((4, 0), B, '#888', 1.2, '4,3')
        pl.lab((-2, 0), '−2', 0, 14, 14)
        pl.lab((4, 0), '4', 0, 14, 14)
    if st == 2:
        pl.pt((0, 2), 'D(0, 2)', -32, -6, RED, 14)
        pl.lab((-1, 0), '2', 0, 14, 15, ORG, bold=True)
        pl.lab((2, 0), '4', 0, 14, 15, BLU, bold=True)
        pl.seg((-2, 0), A, ORG, 1.4, '4,3')
        pl.seg((4, 0), B, BLU, 1.4, '4,3')
    if st == 3:
        pl.pt((-4, 0), 'E(−4, 0)', 4, 16, RED, 14)
        pl.pt((4 / 3, 0), 'C', 0, 16, RED, 15)
        pl.seg(A, B, '#111', 2)
        pl.seg(A, (4 / 3, 0), '#111', 2)
        pl.seg(B, (4 / 3, 0), '#111', 2)
        pl.seg((4, 0), B, BLU, 1.4, '4,3')
        pl.lab((4, 2), '4', 10, 0, 15, BLU, bold=True)
        pl.lab((-2, 0.5), '1', -10, 0, 15, ORG, bold=True)
    pl.pt(A, 'A(−2, 1)', -30, -10, size=14)
    pl.pt(B, 'B(4, 4)' if st else 'B', 34 if st else 10, 0, size=14)
    return pl.svg()


def pl_(pl, p):
    return (pl.X(p[0]), pl.Y(p[1]))


Q3 = '右の図のように，放物線 \\(y=ax^{2}\\) 上に 2 点 A\\((-2,\\ 1)\\)，B\\((4,\\ b)\\) がある。'


def p31():
    h = Q('大問3(1)', '関数', '比例定数を求める', Q3 + '<br>(1) \\(a\\)，\\(b\\) の値を求めよ。', m(r'a=\dfrac14,\ b=4'), f3(0), 56, daimon=D3)
    h += kata(['A の座標を y＝ax² に代入して a を求める', 'x＝4 を代入して b を求める'])
    s1 = step(1, 'a と b を求める', calc([
        (r'1=a\times(-2)^2', 'A(−2, 1) を代入'),
        (r'1=4a\ \to\ a=\dfrac14', '両辺を 4 でわる'),
        (r'b=\dfrac14\times4^2=\dfrac{16}{4}=4', 'x＝4 を代入'),
    ]), f3(1), 62)
    return problem([h, s1 + miss(['× (−2)²＝−4 とする → ○ (−2)×(−2)＝＋4'])], pack=True)


def p32():
    h = Q('大問3(2)', '関数', '△OAB を y 軸で 2 つに分ける', '(2) △OAB の面積を求めよ。', m('6'))
    h += koushiki('放物線上の 2 点を通る直線の傾き', r'<p>\(y=ax^2\) 上の 2 点の x 座標が \(x_1,\ x_2\) のとき　傾き（変化の割合）＝ \(a\times(x_1+x_2)\)</p>')
    h += kata(['直線 AB の式を求め、y 軸との交点 D を出す', 'OD を底辺にして、△OAD と △OBD に分ける', '高さは A, B の x 座標（の長さ）'])
    s1 = step(1, '直線 AB の式', calc([
        (r'\text{傾き}=\dfrac14\times(-2+4)=\dfrac14\times2=\dfrac12', 'a×(x₁＋x₂)'),
        (r'y=\dfrac12x+b\ \text{に A}(-2,\ 1)\ \text{を代入}', ''),
        (r'1=\dfrac12\times(-2)+b\ \to\ 1=-1+b\ \to\ b=2', ''),
        (r'y=\dfrac12x+2\quad D(0,\ 2)', '切片 2 → OD＝2'),
    ]))
    s2 = step(2, '2 つの三角形に分けてたす', calc([
        (r'\triangle OAD=\dfrac{2\times2}{2}=2', '底辺 OD＝2、高さ 2（A までの横の長さ）'),
        (r'\triangle OBD=\dfrac{2\times4}{2}=4', '高さ 4（B までの横の長さ）'),
        (r'\triangle OAB=2+4=6', ''),
    ]), f3(2), 64)
    return problem([h, s1, s2 + miss(['× 高さを −2 として計算する → ○ 高さは長さなので 2'])])


def p33():
    h = Q('大問3(3)', '関数', '面積の条件から点 C を求める',
          '(3) x 軸上に点 C をとり，△ABC をつくる。△ABC の面積が △OAB の面積の \\(\\dfrac{4}{3}\\) 倍となるときの点 C の座標を求めよ。ただし，点 C の x 座標は正とする。',
          m(r'C\left(\dfrac43,\ 0\right)'))
    h += kata(['直線 AB と x 軸の交点 E を求める', 'C(t, 0) とおき、△ABC ＝ △BCE − △ACE を t の式にする', '△ABC＝6 の 4/3 倍＝8 の方程式を解く'.replace('4/3', '\\(\\dfrac43\\)')])
    s1 = step(1, 'E と CE の長さ', calc([
        (r'0=\dfrac12x+2\ \to\ x=-4', 'y＝0 を代入'),
        (r'E(-4,\ 0)', ''),
        (r'CE=t-(-4)=t+4', 'C(t, 0)'),
    ]), f3(3), 64)
    s2 = step(2, '△ABC を t で表す', calc([
        (r'\triangle BCE=\dfrac{(t+4)\times4}{2}=2t+8', '高さは B の y 座標 4'),
        (r'\triangle ACE=\dfrac{(t+4)\times1}{2}=\dfrac12t+2', '高さは A の y 座標 1'),
        (r'\triangle ABC=2t+8-\left(\dfrac12t+2\right)=\dfrac32t+6', '青 − オレンジ'),
    ]))
    s3 = step(3, '方程式を解く', calc([
        (r'\dfrac32t+6=6\times\dfrac43=8', '△OAB＝6'),
        (r'3t+12=16', '両辺に 2 をかける'),
        (r'3t=4\ \to\ t=\dfrac43', ''),
    ]))
    return problem([h, s1, s2, s3 + miss(['× △ABC＝△OAB＋… とたし算で考えて式がくずれる → ○ 大きい △BCE から小さい △ACE をひく'])])


# ====================== 大問4 ======================
V3 = dict(A=(0, 0, 6), B=(4, 0, 6), C=(4, 4, 6), D=(0, 4, 6), E=(0, 0, 0), F=(4, 0, 0), G=(4, 4, 0), H=(0, 4, 0))


def prj(p):
    x, y, z = p
    return (28 + x * 15 + y * 20, 84 + x * 10 - y * 17 + (6 - z) * 27)


def P3(n):
    if n == 'P':
        return prj((2, 2, 6))
    if n == 'Q':
        return prj((4, 4, 6 - 4 / 3))
    return prj(V3[n])


def cube(st=0):
    s = ''
    if st == 2:
        s += poly([P3('A'), P3('C'), P3('G'), P3('E')], '#fff59d', ORG, 1, 0.7)
    if st == 4:
        s += poly([P3('C'), P3('P'), P3('Q')], '#ffcdd2', RED, 1.4, 0.8)
    edges = ['AB', 'BC', 'CD', 'DA', 'EF', 'FG', 'GH', 'HE', 'AE', 'BF', 'CG', 'DH']
    hid = {'GH', 'HE', 'DH'}
    for e in edges:
        s += line(P3(e[0]), P3(e[1]), '#000', 1.6, '5,4' if e in hid else None)
    s += line(P3('A'), P3('C'), BLU if st == 1 else '#000', 2.6 if st == 1 else 1.4)
    if st >= 2:
        s += line(P3('P'), P3('E'), ORG, 2, '5,3') + line(P3('P'), P3('Q'), ORG, 2, '5,3') + dot(P3('Q')) + text((P3('Q')[0] + 12, P3('Q')[1]), 'Q', 15, '#000', 'middle', 'bold')
    if st == 4:
        s += line(P3('B'), P3('P'), RED, 2.6) + line(P3('F'), P3('C'), '#000', 1.4) + line(P3('F'), P3('Q'), '#000', 1.4) + line(P3('F'), P3('P'), '#000', 1.4, '5,3')
        s += line(P3('B'), P3('F'), BLU, 3)
    s += dot(P3('P')) + text((P3('P')[0] + 2, P3('P')[1] - 12), 'P', 15, '#000', 'middle', 'bold')
    off = dict(A=(-12, 0), B=(4, 14), C=(12, -4), D=(0, -12), E=(-12, 4), F=(2, 14), G=(13, 2), H=(-12, 0))
    for k, (dx, dy) in off.items():
        p = P3(k)
        s += text((p[0] + dx, p[1] + dy), k, 15, '#000', 'middle', 'bold')
    if st == 0:
        s += text(((P3('A')[0] + P3('B')[0]) / 2 - 4, (P3('A')[1] + P3('B')[1]) / 2 + 12), '4', 14, NAVY, 'middle', 'bold')
        s += text(((P3('A')[0] + P3('D')[0]) / 2 - 8, (P3('A')[1] + P3('D')[1]) / 2 - 6), '4', 14, NAVY, 'middle', 'bold')
        s += text((P3('A')[0] - 12, (P3('A')[1] + P3('E')[1]) / 2), '6', 14, NAVY, 'middle', 'bold')
    return svg(190, 270, s)


def top(st=1):
    """上の面 ABCD を見取図と同じ向きでぬき出す"""
    pts = {k: prj((V3[k][0], V3[k][1], 6)) for k in 'ABCD'}
    Pp = prj((2, 2, 6))
    s = poly([pts['A'], pts['B'], pts['C'], pts['D']], '#e3f2fd', '#000', 1.8)
    s += line(pts['A'], pts['C'], BLU, 2.6) + dot(Pp) + text((Pp[0], Pp[1] - 12), 'P', 14, '#000', 'middle', 'bold')
    if st == 2:
        s += line(pts['B'], Pp, RED, 2.6) + line(pts['D'], Pp, '#888', 1.2, '4,3')
        s += text(((pts['B'][0] + Pp[0]) / 2 + 12, (pts['B'][1] + Pp[1]) / 2 + 4), '2√2', 14, RED, 'middle', 'bold')
    for k, (dx, dy) in dict(A=(-12, 0), B=(2, 14), C=(12, 0), D=(0, -12)).items():
        s += text((pts[k][0] + dx, pts[k][1] + dy), k, 15, '#000', 'middle', 'bold')
    s += text(((pts['A'][0] + pts['B'][0]) / 2 - 6, (pts['A'][1] + pts['B'][1]) / 2 + 12), '4', 14, NAVY, 'middle', 'bold')
    s += text(((pts['B'][0] + pts['C'][0]) / 2 + 10, (pts['B'][1] + pts['C'][1]) / 2 + 8), '4', 14, NAVY, 'middle', 'bold')
    return '<svg class="fig" viewBox="10 -10 170 130" xmlns="http://www.w3.org/2000/svg" style="font-family:\'BIZ UDPGothic\'">%s</svg>' % s


def rect(st=0):
    """断面 AEGC を見取図と同じ向き（A 左上・C 右上・E 左下・G 右下）で"""
    k = 30
    W = 4 * math.sqrt(2) * k
    A, C, E, Gg = (30, 30), (30 + W, 30), (30, 30 + 6 * k), (30 + W, 30 + 6 * k)
    P = (30 + W / 2, 30)
    Qq = (30 + W, 30 + 4 / 3 * k)
    s = ''
    if st >= 1:
        s += poly([A, E, P], '#ffe082', ORG, 1.4, 0.8) + poly([C, P, Qq], '#bbdefb', BLU, 1.4, 0.8)
    s += poly([A, C, Gg, E], 'none', '#000', 1.8) + line(E, P, '#000', 1.6) + line(P, Qq, '#000', 1.6)
    s += rightmark(P, E, Qq, 9, RED) + rightmark(A, P, E, 9) + rightmark(C, P, Qq, 9)
    if st >= 1:
        s += angmark(P, A, E, 22, '#6a1b9a', 2) + text((P[0] - 30, P[1] + 22), '●', 11, '#6a1b9a')
        s += angmark(E, A, P, 30, RED, 2, fill='#ffcdd2') + angmark(P, C, Qq, 26, RED, 2, fill='#ffcdd2')
        s += text((E[0] + 12, E[1] - 44), '×', 15, RED, 'middle', 'bold') + text((P[0] + 34, P[1] + 12), '×', 15, RED, 'middle', 'bold')
    for p, n, dx, dy in ((A, 'A', -12, -4), (C, 'C', 12, -4), (E, 'E', -12, 4), (Gg, 'G', 12, 4), (P, 'P', 0, -13), (Qq, 'Q', 13, 0)):
        s += text((p[0] + dx, p[1] + dy), n, 15, '#000', 'middle', 'bold')
    s += text((A[0] - 13, (A[1] + E[1]) / 2), '6', 15, NAVY, 'middle', 'bold')
    s += text(((A[0] + P[0]) / 2, A[1] - 12), '2√2', 14, NAVY, 'middle', 'bold') + text(((C[0] + P[0]) / 2, A[1] - 12), '2√2', 14, NAVY, 'middle', 'bold')
    return svg(int(W + 60), int(6 * k + 50), s)


Q4 = '右の図のように，AB＝AD＝4cm，AE＝6cm の直方体があり，点 P は線分 AC の中点である。また，辺 CG 上に ∠EPQ＝90° となるように点 Q をとる。'


def p41():
    h = Q('大問4(1)', '空間図形', '上の面の対角線', Q4 + '<br>(1) 線分 CP の長さを求めよ。', m(r'CP=2\sqrt2') + ' cm', cube(0), 40, daimon=D4)
    h += SANHEI
    h += kata(['上の面 ABCD（正方形）をぬき出して、平面で考える', '三平方の定理で対角線 AC を求める', 'P は AC のまん中 → CP は AC の半分'])
    s1 = step(1, '上の面 ABCD をぬき出す（見取図と同じ向き）', '<p>立体の中の青い線 AC は、上の面（正方形）の対角線。</p>', cube(1), 40)
    s2 = step(2, '三平方の定理で AC', calc([
        (r'AC^2=4^2+4^2=32', '直角をはさむ 2 辺が 4 と 4'),
        (r'AC=\sqrt{32}=4\sqrt2', 'はしご算：32＝2×2×2×2×2'),
        (r'CP=\dfrac{4\sqrt2}{2}=2\sqrt2', 'P は AC のまん中'),
    ]), top(1), 54)
    return problem([h, s1, s2 + miss(['× AC＝4＋4＝8 とする → ○ 対角線は三平方の定理で求める'])])


def p42():
    h = Q('大問4(2)', '空間図形', '断面の長方形で相似を使う', '(2) 線分 CQ の長さを求めよ。', m(r'CQ=\dfrac43') + ' cm')
    h += kata(['A・E・G・C をふくむ断面（長方形）をぬき出す', '△AEP∽△CPQ を、向きをそろえて並べてから証明する', '対応する辺の比で CQ を求める'])
    s1 = step(1, '断面 AEGC をぬき出す', '<p>黄色の長方形が断面。見取図と同じ向き（A 左上、C 右上、E 左下、G 右下）でかく。</p><p>たて AE＝6、よこ AC＝4√2、P はまん中。</p>', cube(2), 40)
    s2 = step(2, '角の大きさをくらべる（● と ×）', '<p>∠APE を ● とすると、P の一直線（180°）は ●＋90°＋∠CPQ。</p>' + calc([
        (r'\angle CPQ=180^\circ-90^\circ-\bullet=90^\circ-\bullet', ''),
        (r'\angle AEP=180^\circ-90^\circ-\bullet=90^\circ-\bullet', '△AEP の内角の和'),
    ]) + '<p>→ どちらも × で同じ大きさ。</p>', rect(1), 60)
    pr = pair([(30, 30), (30, 210), (30 + 2 * math.sqrt(2) * 30, 30)], [(100, 30), (100 + 2 * math.sqrt(2) * 30, 30), (100, 30 + 40)], 'AEP', 'CPQ',
              angs=[(0, BLU, '#bbdefb', None), (1, RED, '#ffcdd2', None)], W=380, H=200)
    s3 = step(3, '向きをそろえて並べ、証明する', '<p>直角（青）を上、× の角（赤）を下にそろえる。→ A↔C、E↔P、P↔Q</p>' + wide(pr, 86) + pf([
        ('△AEP と △CPQ において',),
        ('∠EAP＝∠PCQ＝90°', '直方体の面は長方形', '①'),
        ('∠AEP＝∠CPQ', 'どちらも 90°−∠APE', '②'),
        ('①，②より', '2 組の角がそれぞれ等しい'),
        ('△AEP∽△CPQ',),
    ]))
    s4 = step(4, '比の式で CQ', ratio(['AE', 'CP', 'AP', 'CQ'], ['6', '2√2', '2√2', 'CQ']) + calc([
        (r'6\times CQ=2\sqrt2\times2\sqrt2', '外側どうしの積 ＝ 内側どうしの積'),
        (r'6\,CQ=8', '2×2×√2×√2＝8'),
        (r'CQ=\dfrac86=\dfrac43', ''),
    ]))
    return problem([h, s1, s2, s3, s4 + miss(['× AE：CQ＝AP：CP と組み合わせをまちがえる → ○ 並べた図で同じ位置の辺どうし'])])


def p43():
    h = Q('大問4(3)', '空間図形', '直角三角形の面積', '(3) △CPQ の面積を求めよ。', m(r'\dfrac{4\sqrt2}{3}') + ' cm²')
    h += kata(['∠PCQ＝90° → CP と CQ が底辺と高さ'])
    s1 = step(1, '底辺 × 高さ を 2 でわる', calc([
        (r'\triangle CPQ=\dfrac{2\sqrt2\times\dfrac43}{2}', 'CP＝2√2、CQ＝4/3'.replace('4/3', '\\(\\dfrac43\\)')),
        (r'=2\sqrt2\times\dfrac43\times\dfrac12=\dfrac{4\sqrt2}{3}', ''),
    ]), rect(0), 56)
    return problem([h, s1 + miss(['× PQ を底辺にする → ○ 直角をはさむ CP と CQ を使う'])], pack=True)


def p44():
    h = Q('大問4(4)', '空間図形', '三角すいの体積（高さを見つける）', '(4) 三角すい F－CPQ の体積を求めよ。', m(r'\dfrac{16}{9}') + ' cm³')
    h += koushiki('すい体の体積', r'<p style="font-size:13pt">体積 ＝ 底面積 × 高さ × \(\dfrac13\)</p>')
    h += kata(['底面を △CPQ（断面 AEGC の中）にする', 'F から断面までの距離 ＝ B から AC までの距離 ＝ BP', 'BP は上の面の対角線の半分'])
    s1 = step(1, '高さ BP を見つける', '<p>BF は断面 AEGC と平行 → F から断面までの距離は、B から AC までの距離 BP と同じ。</p><p>正方形の対角線はまん中で垂直に交わる → BP⊥AC、BP＝2√2。</p>', cube(4), 42)
    s2 = step(2, '上から見た図で BP を確かめる', '<p>対角線 BD も 4√2 なので、BP はその半分。</p>' + calc([(r'BP=\dfrac{4\sqrt2}{2}=2\sqrt2', '')]), top(2), 54)
    s3 = step(3, '体積を計算する', calc([
        (r'\dfrac{4\sqrt2}{3}\times2\sqrt2\times\dfrac13', '底面積 × 高さ × 1/3'.replace('1/3', '\\(\\dfrac13\\)')),
        (r'=\dfrac{4\times2\times2}{3\times3}=\dfrac{16}{9}', '√2×√2＝2'),
    ]))
    return problem([h, s1, s2, s3 + miss(['× 高さを BF＝6 にする → ○ 底面 △CPQ に垂直な長さは BP'])])


PROBS = [p11(), p12(), p13(), p14(), p15(), p21(), p22(), p23(), p24(), p25(), p31(), p32(), p33(), p41(), p42(), p43(), p44()]
