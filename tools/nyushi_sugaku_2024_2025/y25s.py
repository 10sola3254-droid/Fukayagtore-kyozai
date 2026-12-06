# -*- coding: utf-8 -*-
"""2025 学校選択だけの問題"""
from kit import *
from fractions import Fraction
from y25d import graph4, CHUTEN, HEIKOU


# ---------- ⑴ 分数の式の計算 ----------
def s1(no='⑴'):
    h = head('式の計算', U1 + no, '分数をふくむ式のひき算')
    h += mondai(r'\(\dfrac{2x-y}{3}-\dfrac{3x-2y}{4}\) を計算しなさい。（4点）') + answer(m(r'\dfrac{-x+2y}{12}'))
    h += junban(['分母を 12 に通分する（分子にも同じ数をかける）', '分子を 1 本にまとめる。うしろの分子はかっこごとひく', '分子を分配法則で計算して、同じ文字をまとめる'])
    st1 = step(1, '通分して 1 本の分数にする', calc([
        (r'\dfrac{2x-y}{3}-\dfrac{3x-2y}{4}', ''),
        (r'=\dfrac{4(2x-y)}{12}-\dfrac{3(3x-2y)}{12}', '分母 3 には ×4、分母 4 には ×3'),
        (r'=\dfrac{4(2x-y)-3(3x-2y)}{12}', 'かっこをつけたまま 1 本に'),
    ]))
    st2 = step(2, '分子を計算する', calc([
        (r'4(2x-y)=8x-4y', '4×2x、4×(−y)'),
        (r'-3(3x-2y)=-9x+6y', '−3×3x、−3×(−2y)＝＋6y'),
        (r'8x-4y-9x+6y=-x+2y', 'x は 8−9＝−1、y は −4＋6＝2'),
        (r'\dfrac{-x+2y}{12}', ''),
    ]))
    return problem([h, st1, st2 + miss(['× −3(3x−2y)＝−9x−6y → ○ −3×(−2y)＝＋6y', '× 分母をはらって −x＋2y と答える → ○ 方程式ではないので分母は残す'])])


# ---------- ⑵ 式の値 ----------
def s2(no='⑵'):
    h = head('式の値', U1 + no, '因数分解してから代入する')
    h += mondai(r'\(x=\sqrt6+2,\ y=\sqrt6-2\) のとき，\(3xy+6x-y-2\) の値を求めなさい。（4点）') + answer(m(r'18+5\sqrt6'))
    h += junban([r'前の 2 項を \(3x\) でくくり、うしろの 2 項を \(-1\) でくくる', r'共通の \((y+2)\) でくくる', r'\(3x-1\) と \(y+2\) を先に計算して代入'])
    st1 = step(1, '因数分解する', calc([
        (r'3xy+6x-y-2', ''),
        (r'=3x(y+2)-(y+2)', '3x でくくる、−1 でくくる'),
        (r'=(3x-1)(y+2)', '(y＋2) が共通'),
    ]))
    st2 = step(2, '3x−1 と y＋2 を計算する', calc([
        (r'3x-1=3(\sqrt6+2)-1=3\sqrt6+6-1=3\sqrt6+5', ''),
        (r'y+2=(\sqrt6-2)+2=\sqrt6', '−2 と ＋2 が消える'),
    ]))
    st3 = step(3, 'かけ算する', calc([
        (r'(3\sqrt6+5)\times\sqrt6', ''),
        (r'=3\sqrt6\times\sqrt6+5\times\sqrt6', '分配法則'),
        (r'=18+5\sqrt6', '3×6＝18'),
    ]))
    return problem([h, st1, st2, st3 + miss(['× そのまま代入して計算が長くなり、まちがえる → ○ 先に因数分解すると計算が短い', r'× \(3\sqrt6\times\sqrt6=3\sqrt{36}\) のままにする → ○ \(3\times6=18\)'])])


# ---------- ⑶ 2次方程式 ----------
def s3(no='⑶'):
    h = head('2次方程式', U1 + no, '共通な (x−3) でくくる')
    h += mondai(r'2次方程式 \(4x(x-3)=(x-3)^2\) を解きなさい。（4点）') + answer(m(r'x=3,\ x=-1'))
    h += junban([r'右辺を左に移項する', r'\((x-3)\) でくくる', r'かっこの中を計算して、\(A\times B=0\) の形から解く'])
    st1 = step(1, '移項して (x−3) でくくる', calc([
        (r'4x(x-3)-(x-3)^2=0', '右辺を左へ'),
        (r'(x-3)\{4x-(x-3)\}=0', '(x−3) を前に出す'),
        (r'(x-3)(4x-x+3)=0', 'かっこの前の − で符号が変わる'),
        (r'(x-3)(3x+3)=0', ''),
    ]))
    st2 = step(2, '解く', calc([
        (r'x-3=0\ \text{または}\ 3x+3=0', 'かけて 0 → どちらかが 0'),
        (r'x=3,\quad x=-1', ''),
    ]))
    return problem([h, st1, st2 + miss(['× 両辺を (x−3) でわる → ○ x−3 が 0 のときがあるので、わらずにくくる（x＝3 が消えてしまう）', '× 4x−(x−3)＝3x−3 → ○ −(−3)＝＋3'])])


# ---------- ⑹ 反比例 格子点 ----------
def fig_s6():
    s = ''
    k = 9
    o = (170, 170)
    s += line((10, o[1]), (330, o[1]), '#000', 1) + line((o[0], 10), (o[0], 330), '#000', 1)
    for sg in (1, -1):
        pts = []
        x = 0.9
        while x <= 18.5:
            pts.append((o[0] + sg * x * k, o[1] - sg * 18 / x * k))
            x += 0.1
        s += pline(pts, BLU, 1.8)
    for d in [1, 2, 3, 6, 9, 18]:
        for sg in (1, -1):
            p = (o[0] + sg * d * k, o[1] - sg * 18 / d * k)
            s += dot(p, 3.5, RED)
    s += L((o[0] + 6 * k, o[1] - 3 * k), '(6, 3)', 26, -8, 12, RED)
    return svg(340, 340, s)


def s6(no='⑹'):
    h = head('反比例', U1 + no, '座標が整数の点を数える')
    h += mondai('\\(y\\) は \\(x\\) に反比例し，グラフが点(6, 3)を通ります。このグラフ上の点のうち，\\(x\\) 座標，\\(y\\) 座標の値がともに整数である点は何個あるか求めなさい。（5点）') + answer('12 個')
    h += kata([r'\(a=x\times y\) で式を求める', r'\(x\times y=18\) になる整数の組を数える（マイナスどうしも忘れない）'])
    st1 = step(1, '式を求める', calc([(r'a=6\times3=18\quad\to\quad y=\dfrac{18}{x}', '')]))
    tb = '<table class="grid"><tr><th>x</th>' + ''.join('<td>%d</td>' % v for v in [1, 2, 3, 6, 9, 18]) + '</tr><tr><th>y</th>' + ''.join('<td>%d</td>' % (18 // v) for v in [1, 2, 3, 6, 9, 18]) + '</tr>' \
         + '<tr><th>x</th>' + ''.join('<td>%d</td>' % -v for v in [1, 2, 3, 6, 9, 18]) + '</tr><tr><th>y</th>' + ''.join('<td>%d</td>' % -(18 // v) for v in [1, 2, 3, 6, 9, 18]) + '</tr></table>'
    st2 = step(2, 'かけて 18 になる整数の組', '<p>x は 18 の約数（1, 2, 3, 6, 9, 18）。マイナスの約数も使える（(−)×(−)＝＋）。</p>' + tb
               + calc([(r'6+6=12\ (\text{個})', 'プラスの組 6 個 ＋ マイナスの組 6 個')]), fig_s6(), 52)
    return problem([h, st1, st2 + miss(['× 6 個（プラスだけ数えた） → ○ グラフは左下にもある。マイナスどうしの組も数える'])])


# ---------- ⑺ 正四面体を切る ----------
def tet():
    O, A, B, C = (150, 20), (30, 175), (150, 230), (270, 175)
    return O, A, B, C


def fig_s7(stage):
    O, A, B, C = tet()
    Pp, Q = lerp(O, B, 0.5), lerp(O, C, 0.5)
    H = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
    s = ''
    if stage == 1:
        s += poly([A, B, C], '#fff59d', 'none', 0, 0.8)
    if stage == 2:
        s += poly([A, Pp, Q], '#ffcdd2', RED, 1.6, 0.7)
    if stage == 3:
        s += poly([O, Pp, Q], '#bbdefb', 'none', 0, 0.8) + poly([A, Pp, Q], '#ffcdd2', RED, 1.4, 0.5)
    s += line(O, A) + line(O, B) + line(O, C) + line(A, B) + line(B, C) + line(A, C, '#000', 1.2, '5,4')
    if stage == 1:
        s += line(O, H, RED, 2.4, '6,3') + dot(H, 3.5, RED) + L(H, 'H', 12, 6, 13, RED)
    if stage >= 2:
        s += line(A, Pp, RED, 2) + line(Pp, Q, RED, 2) + line(A, Q, RED, 2, '5,3')
    s += dot(Pp, 3.5) + dot(Q, 3.5) + L(Pp, 'P', -12, 0) + L(Q, 'Q', 12, -4)
    s += L(O, 'O', 0, -10) + L(A, 'A', -12, 0) + L(B, 'B', 0, 14) + L(C, 'C', 12, 0)
    return svg(300, 250, s)


def tri_flat_quarter():
    O, B, C = (110, 15), (20, 170), (200, 170)
    Pp, Q = lerp(O, B, 0.5), lerp(O, C, 0.5)
    s = poly([O, B, C], '#fff', '#000', 1.8) + poly([O, Pp, Q], '#bbdefb', BLU, 1.8, 0.9)
    M = lerp(B, C, 0.5)
    s += line(Pp, M, '#999', 1.2, '4,3') + line(Q, M, '#999', 1.2, '4,3')
    s += L(O, 'O', 0, -8) + L(B, 'B', -10, 6) + L(C, 'C', 10, 6) + L(Pp, 'P', -12, 0) + L(Q, 'Q', 12, 0)
    return svg(220, 185, s)


def eq_tri_flat():
    A, B, C = (20, 170), (200, 170), (110, 14)
    M = lerp(A, B, 0.5)
    H = (110, 170 - 156 / 3)
    s = poly([A, B, C], '#fff59d', '#000', 1.8, 0.7) + line(C, M, RED, 1.8, '5,3') + dot(H, 3.5, RED) + rightmark(M, C, B, 8)
    s += L(H, 'H', 12, 0, 13, RED) + L(M, 'M', 0, 12, 13) + L(A, 'B', -10, 4) + L(B, 'C', 10, 4) + L(C, 'A', 0, -8)
    s += L(lerp(A, M, 0.5), '3', 0, 12, 14, BLU, 'bold') + L(lerp(C, A, 0.5), '6', -10, -4, 14, BLU, 'bold')
    return svg(220, 190, s)


def s7(no='⑺'):
    h = head('空間図形', U1 + no, '正四面体を切った立体の体積')
    h += mondai('右の図のように，1辺の長さが6cmの正四面体OABCの辺OB，OCの中点をそれぞれP，Qとします。3点P，Q，Aを通る平面で正四面体OABCを切ったとき，頂点Bを含む立体の体積を求めなさい。（5点）', fig_s7(0), 54) + answer(m(r'\dfrac{27\sqrt2}{2}\ \text{cm}^3'))
    h += SANHEI
    h += kata(['正四面体全体の体積を出す（底面 △ABC の面積と高さ OH）', '切り取られる三角すい A−OPQ は、全体の何分のいくつかを考える', 'B をふくむ立体 ＝ 全体 − 切り取られる部分'])
    st1 = step(1, '底面 △ABC の面積（平らにする）', calc([
        (r'AM=3\sqrt3', '正三角形の高さ。△ABM は 1：2：√3（BM＝3, AB＝6）'),
        (r'\triangle ABC=\dfrac{1}{2}\times6\times3\sqrt3=9\sqrt3', ''),
        (r'AH=3\sqrt3\times\dfrac{2}{3}=2\sqrt3', '正三角形の中心 H は、高さ AM を 2：1 に分ける'),
    ]) + pair(eq_tri_flat(), 44, fig_s7(1), 54))
    st2 = step(2, '高さ OH と全体の体積', calc([
        (r'OH^2+AH^2=OA^2', '△OAH は ∠H＝90°'),
        (r'OH^2=6^2-(2\sqrt3)^2=36-12=24', ''),
        (r'OH=\sqrt{24}=2\sqrt6', '24＝2×2×6'),
        (r'\text{全体}=\dfrac{1}{3}\times9\sqrt3\times2\sqrt6=6\sqrt{18}=18\sqrt2', '√3×√6＝√18＝3√2'),
    ]) + rladder(24) + rladder(18, note=False), figbox(rtri((2 * 1.732, 2 * 2.449), ('O', 'H', 'A'), '', BLU, '#bbdefb', k=24, labs=('2√3', 'OH')), 40), 40)
    st3 = step(3, '切り取られる三角すい A−OPQ は全体の ¼'.replace('¼', '4 分の 1'), calc([
        (r'\triangle OPQ=\dfrac{1}{4}\triangle OBC', 'P, Q は中点 → △OBC を 4 等分した 1 つ'),
        (r'\text{A−OPQ}=\dfrac{1}{4}\times18\sqrt2=\dfrac{9\sqrt2}{2}', '頂点 A からの高さは同じ → 体積も ¼'.replace('¼', '4 分の 1')),
    ]) + pair(tri_flat_quarter(), 40, fig_s7(3), 50))
    st4 = step(4, 'B をふくむ立体', calc([
        (r'18\sqrt2-\dfrac{9\sqrt2}{2}=\dfrac{36\sqrt2}{2}-\dfrac{9\sqrt2}{2}=\dfrac{27\sqrt2}{2}', '全体 − 切り取った部分'),
    ]), fig_s7(2), 50)
    return problem([h, st1, st2, st3, st4 + miss(['× ½ を切り取ると考える → ○ P も Q も中点なので △OPQ は △OBC の ¼'.replace('¼', '4 分の 1'), '× 切り取った方（9√2/2）を答える → ○ 聞かれているのは B をふくむ方'.replace('9√2/2', 'A−OPQ')])])


# ---------- ⑻ 確率 ----------
def judge_s8(x, y):
    v = Fraction(1, x) + Fraction(1, y)
    ok = Fraction(2, 3) <= v <= 1

    def f(X, Y):
        return sfrac((X + 12, Y), v.numerator, v.denominator, 12, '#333', weight='normal') if v.denominator > 1 else text((X + 8, Y), str(v.numerator), 12, '#333', 'start')
    return (f,), ok


def s8(no='⑻'):
    tr, ok, tot = tree_ordered([1, 2, 3, 4, 5], judge_s8, cols=3, leafw=60, rh=30)
    h = head('確率', U1 + no, '順番に 2 枚取り出す（戻さない）')
    h += mondai(r'1，2，3，4，5 の5枚のカードを箱に入れて，そこから1枚ずつ合計で2枚取り出します。1枚目のカードの数を \(x\)，2枚目のカードの数を \(y\) とするとき，\(\dfrac{1}{x}+\dfrac{1}{y}\) の値が \(\dfrac{2}{3}\) 以上 1 以下となる確率を求めなさい。ただし，取り出したカードは箱に戻さないものとします。（5点）') + answer(m(r'\dfrac{3}{10}'))
    h += kata(['樹形図は 1 枚目ごとに 4 本（全部で 20 通り）', r'枝ごとに \(\dfrac{1}{x}+\dfrac{1}{y}\) を計算して、\(\dfrac{2}{3}\) 以上 1 以下か調べる', 'x と y を入れかえても値は同じ → 計算は半分ですむ'])
    st1 = step(1, '値を計算してくらべる', calc([
        (r'1\ \text{をふくむ}:\ \dfrac{1}{1}+\dfrac{1}{y}\gt1', '1 より大きい → ×'),
        (r'\dfrac{1}{2}+\dfrac{1}{3}=\dfrac{3}{6}+\dfrac{2}{6}=\dfrac{5}{6}', '○（2/3＝4/6 以上で 1 以下）'),
        (r'\dfrac{1}{2}+\dfrac{1}{4}=\dfrac{3}{4}=\dfrac{9}{12}', '2/3＝8/12 より大きい → ○'),
        (r'\dfrac{1}{2}+\dfrac{1}{5}=\dfrac{7}{10}=\dfrac{21}{30}', '2/3＝20/30 より大きい → ○'),
        (r'\dfrac{1}{3}+\dfrac{1}{4}=\dfrac{7}{12}', '2/3＝8/12 より小さい → ×（3, 5 や 4, 5 はもっと小さい）'),
    ]))
    st2 = step(2, '樹形図を全部かく（○＝2/3 以上 1 以下）', '<div style="width:160mm;margin:0 auto">%s</div>' % tr)
    st3 = step(3, '確率', calc([
        (r'\text{○}=%d\ \text{通り},\quad\text{全部}=%d\ \text{通り}' % (ok, tot), '(2,3)(2,4)(2,5) とその逆'),
        (r'\dfrac{%d}{%d}=\dfrac{3}{10}' % (ok, tot), ''),
    ]))
    return problem([h, st1, st2, st3 + miss(['× 1 をふくむ組を ○ にする → ○ 1＋(1/y) は 1 をこえる'.replace('(1/y)', 'ほかの数'), '× 全部を 10 通りとして 3/10 にしてしまう考え方もあるが、順番があるので 20 通りで数える'.replace('3/10', '答え')])], nocol=True)


# ---------- ⑼ おうぎ形と平行線 ----------
def fig_s9(stage):
    k = 55
    O = (30, 250)

    def P(x, y):
        return (O[0] + x * k, O[1] - y * k)
    r2 = 2 * 2 ** 0.5
    A, B, C = P(4, 0), P(0, 4), P(r2, r2)
    D, E = P(0, r2), P(4 - r2, r2)
    s = ''
    arcBC = 'A%d %d 0 0 1 %.1f %.1f' % (4 * k, 4 * k, C[0], C[1])
    if stage in (0, 4):
        s += '<path d="M%.1f %.1f %s L%.1f %.1f Z" fill="#cfd8dc" stroke="none"/>' % (B[0], B[1], arcBC, E[0], E[1])
    if stage == 2:
        s += '<path d="M%.1f %.1f %s L%.1f %.1f Z" fill="#fff59d" stroke="none"/>' % (B[0], B[1], arcBC, D[0], D[1])
    if stage == 3:
        s += poly([D, B, E], '#ffcdd2', RED, 1.6, 0.8)
    s += line(O, A) + line(O, B) + arcpath(O, 4 * k, 0, 90) + line(A, B) + line(O, C)
    s += line((O[0] - 10, C[1]), (C[0] + 40, C[1]), '#000', 1.4)
    s += rightmark(O, A, B, 10)
    if stage >= 1:
        s += line(C, (C[0], O[1]), RED, 1.6, '4,3') + L(lerp(C, (C[0], O[1]), 0.5), '2√2', 20, 0, 13, RED, 'bold')
        s += dot(D, 3.5) + L(D, 'D', -12, 0) + dot(E, 3.5) + L(E, 'E', -2, 14)
        s += L(lerp(O, D, 0.5), '2√2', -18, 0, 13, RED, 'bold')
    if stage == 3:
        s += L(lerp(D, B, 0.5), '4−2√2', -28, 0, 12, RED, 'bold')
    s += angmark(O, A, C, 36, '#000', 1.2, label='45°', lsize=12, ldist=50)
    s += L(O, 'O', -10, 8) + L(A, 'A', 8, 10) + L(B, 'B', -10, -6) + L(C, 'C', 10, -8) + L(lerp(O, C, 0.6), '4', -8, -10, 13, BLU, 'bold')
    return svg(290, 275, s)


def s9(no='⑼'):
    h = head('平面図形', U1 + no, 'おうぎ形と平行線でできる部分の面積')
    h += mondai('右の図のような，OA＝OB＝4cm，∠AOB＝90° のおうぎ形OABがあります。線分ABをひき，弧AB上に∠AOC＝45° となる点Cをとります。線分OAに平行で点Cを通る直線をひくとき，かげをつけた部分の面積を求めなさい。（5点）', fig_s9(0), 52) + answer(m(r'(2\pi+8\sqrt2-16)\ \text{cm}^2'))
    h += RNI
    h += kata(['C を通る直線と OB の交点を D、AB との交点を E とする', 'かげ ＝（おうぎ形 OBC − △ODC）− △DBE', 'どれも 45° の直角二等辺三角形（1：1：√2）で長さを出す'])
    st1 = step(1, 'C の高さ（OD）を出す', calc([
        (r'OD=\dfrac{4}{\sqrt2}=2\sqrt2', '△ODC は 1：1：√2、斜辺 OC＝4'),
        (r'DC=2\sqrt2', ''),
    ]), fig_s9(1), 54)
    st2 = step(2, '黄色の部分（直線より上のおうぎ形）', calc([
        (r'\text{おうぎ形}\ OBC=\pi\times4^2\times\dfrac{45}{360}=2\pi', '∠BOC＝90°−45°＝45°'),
        (r'\triangle ODC=\dfrac{1}{2}\times2\sqrt2\times2\sqrt2=4', ''),
        (r'\text{黄色}=2\pi-4', ''),
    ]), fig_s9(2), 54)
    st3 = step(3, '赤い △DBE をひく', calc([
        (r'DB=4-2\sqrt2', 'OB−OD'),
        (r'DE=DB=4-2\sqrt2', '△DBE も直角二等辺'),
        (r'\triangle DBE=\dfrac{1}{2}(4-2\sqrt2)^2', ''),
        (r'(4-2\sqrt2)^2=16-8\sqrt2-8\sqrt2+8', '4回かける'),
        (r'=24-16\sqrt2', ''),
        (r'\triangle DBE=12-8\sqrt2', '半分'),
    ]), fig_s9(3), 54)
    st4 = step(4, 'かげの面積', calc([
        (r'(2\pi-4)-(12-8\sqrt2)', ''),
        (r'=2\pi-4-12+8\sqrt2', 'かっこの前の − で符号が変わる'),
        (r'=2\pi+8\sqrt2-16\ (\text{cm}^2)', ''),
    ]), fig_s9(4), 54)
    return problem([h, st1, st2, st3, st4 + miss([r'× \((4-2\sqrt2)^2=16+8\) → ○ 4回かけると \(-16\sqrt2\) も出る', '× △DBE の符号をそのままひく（−12−8√2） → ○ −(12−8√2)＝−12＋8√2'])])
