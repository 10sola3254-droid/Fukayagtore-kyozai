# -*- coding: utf-8 -*-
"""2024 学校選択だけの問題"""
from kit import *
from y24d import fig_t, fig_sq, SQ, side, two_tri


def s1(no='⑴'):
    h = head('式の計算', U1 + no, '累乗と分数の係数をふくむ乗除')
    h += mondai(r'\((-6xy^3)\div\dfrac{3}{2}x^2y\times(-5x)^2\) を計算しなさい。（4点）') + answer(m('-100xy^2'))
    h += junban([r'累乗 \((-5x)^2\) を先に計算する', r'÷\(\dfrac{3}{2}x^2y\) は ×\(\dfrac{2}{3x^2y}\)（逆数をかける）', '符号を決めて、数どうし・文字どうしを約分'])
    st1 = step(1, '累乗を計算する', calc([(r'(-5x)^2=(-5x)\times(-5x)=25x^2', '−×−＝＋')]))
    st2 = step(2, '逆数をかけて 1 本の分数にする', '<p>− は (−6xy³) の 1 個 → 答えは <span class="r">−</span></p>' + calc([
        (r'(-6xy^3)\div\dfrac{3x^2y}{2}\times25x^2', '3/2 x²y は 3x²y/2 と同じ'.replace('3/2 x²y は 3x²y/2 と同じ', 'x²y にも 2 分の 3 がかかっている')),
        (r'=-\dfrac{6xy^3\times2\times25x^2}{3x^2y}', '÷ は逆数 \\(\\dfrac{2}{3x^2y}\\) をかける'.replace('\\(\\dfrac{2}{3x^2y}\\)', '（分母と分子を入れかえた数）')),
        (r'=-\dfrac{\overset{2}{\cancel{6}}\times2\times25\times x\times\cancel{x^2}\times y^{\cancel{3}\,2}}{\cancel{3}\times\cancel{x^2}\times\cancel{y}}', '6÷3＝2、x² と y を消す'),
        (r'=-2\times2\times25\times x\times y^2=-100xy^2', ''),
    ]))
    return problem([h, st1, st2 + miss([r'× \((-5x)^2=-25x^2\) → ○ かっこごと 2 回かけて ＋25x²', r'× ÷\(\dfrac{3}{2}\) で \(\dfrac{3}{2}\) をかける → ○ わり算は逆数 \(\dfrac{2}{3}\) をかける'])])


def s2(no='⑵'):
    h = head('式の値', U1 + no, '因数分解してから代入する')
    h += mondai(r'\(x=\sqrt2+1,\ y=\sqrt2-1\) のとき，\(xy-x-y+1\) の値を求めなさい。（4点）') + answer(m(r'2-2\sqrt2'))
    h += junban([r'\(x(y-1)-(y-1)\) とくくって \((x-1)(y-1)\) にする', r'\(x-1\) と \(y-1\) を先に計算して代入'])
    st1 = step(1, '因数分解する', calc([
        (r'xy-x-y+1=x(y-1)-(y-1)', 'x でくくる、−1 でくくる'),
        (r'=(x-1)(y-1)', '(y−1) が共通'),
    ]))
    st2 = step(2, '代入する', calc([
        (r'x-1=\sqrt2,\quad y-1=\sqrt2-2', ''),
        (r'\sqrt2\times(\sqrt2-2)=2-2\sqrt2', '分配法則。√2×√2＝2'),
    ]))
    return problem([h, st1, st2 + miss([r'× \(y-1=\sqrt2\) → ○ \(\sqrt2-1-1=\sqrt2-2\)'])])


def s3(no='⑶'):
    h = head('2次方程式', U1 + no, '同じかたまりを A に置きかえる')
    h += mondai(r'2次方程式 \(5(x-1)^2+3(x-1)-1=0\) を解きなさい。（4点）') + answer(m(r'x=\dfrac{7\pm\sqrt{29}}{10}'))
    h += junban([r'\(x-1=A\) と置きかえる', r'\(5A^2+3A-1=0\) を解の公式で解く', r'\(x=A+1\) にもどす（1 は分母を 10 にして通分）'])
    st1 = step(1, '置きかえて解の公式', calc([
        (r'x-1=A\ \text{とすると}\ 5A^2+3A-1=0', ''),
        (r'A=\dfrac{-3\pm\sqrt{3^2-4\times5\times(-1)}}{2\times5}', 'a＝5, b＝3, c＝−1'),
        (r'=\dfrac{-3\pm\sqrt{9+20}}{10}=\dfrac{-3\pm\sqrt{29}}{10}', ''),
    ]))
    st2 = step(2, 'x にもどす', calc([
        (r'x=A+1=\dfrac{-3\pm\sqrt{29}}{10}+\dfrac{1}{1}', '1 は分母を 1 にする'),
        (r'=\dfrac{-3\pm\sqrt{29}}{10}+\dfrac{10}{10}', '分母を 10 に通分'),
        (r'=\dfrac{7\pm\sqrt{29}}{10}', '−3＋10＝7'),
    ]))
    return problem([h, st1, st2 + miss([r'× A の答えのまま書く → ○ 最後に x にもどす', r'× \(\dfrac{-3\pm\sqrt{29}}{10}+1=\dfrac{-2\pm\sqrt{29}}{10}\) → ○ 1 は 10/10'.replace('10/10', '分母 10 で 10')])])


def fig_s6(stage):
    A, D = (90, 30), (290, 30)
    B, C = (30, 180), (230, 180)
    E, F = lerp(A, D, 0.5), lerp(C, D, 0.5)
    G = inter(A, C, B, E)
    s = ''
    if stage == 1:
        s += poly([A, G, E], '#ffe082', ORG, 1.4, 0.7) + poly([C, G, B], '#bbdefb', BLU, 1.4, 0.6)
    if stage >= 2:
        s += poly([A, B, G], '#ffcdd2', RED, 1.4, 0.8) + poly([D, E, F], '#ffe082', ORG, 1.4, 0.8)
    s += poly([A, B, C, D]) + line(A, C) + line(B, E) + line(E, F)
    s += tick(A, E, 1) + tick(E, D, 1) + tick(C, F, 2) + tick(F, D, 2)
    if stage == 1:
        s += L(lerp(A, E, 0.5), '1', 0, -10, 13, ORG, 'bold') + L(lerp(B, C, 0.5), '2', 0, 14, 13, BLU, 'bold')
    if stage >= 2:
        s += L(((A[0] + B[0] + G[0]) / 3, (A[1] + B[1] + G[1]) / 3), '4', 0, 0, 16, RED, 'bold') + L(((D[0] + E[0] + F[0]) / 3, (D[1] + E[1] + F[1]) / 3), '3', 0, 0, 15, ORG, 'bold')
    s += L(A, 'A', -6, -10) + L(D, 'D', 8, -8) + L(B, 'B', -10, 8) + L(C, 'C', 8, 10) + L(E, 'E', 0, -10) + L(F, 'F', 12, 0) + L(G, 'G', -4, 14)
    return svg(320, 200, s)


def s6(no='⑹'):
    h = head('平面図形', U1 + no, '平行四辺形の中の面積の比')
    h += mondai('右の図のような平行四辺形ABCDがあり，辺AD，CDの中点をそれぞれE，Fとします。線分ACと線分BEとの交点をGとするとき，△ABG の面積は △DEF の面積の何倍になるか求めなさい。（5点）', fig_s6(0), 58) + answer(m(r'\dfrac{4}{3}') + ' 倍')
    h += kata(['平行四辺形の面積を 24 とおく（3 でも 8 でもわれる数）', '△AGE∽△CGB（AE∥BC）→ AG：GC＝AE：CB＝1：2', '△ABG は △ABC の 3 分の 1、△DEF は全体の 8 分の 1'])
    st1 = step(1, 'AG：GC を求める', calc([
        (r'\triangle AGE\backsim\triangle CGB', 'AE∥BC で、錯角・対頂角が等しい'),
        (r'AG:GC=AE:CB=1:2', 'AE は AD（＝BC）の半分'),
    ]), fig_s6(1), 60)
    st2 = step(2, '面積を出してくらべる', calc([
        (r'\triangle ABC=24\div2=12', '対角線で半分'),
        (r'\triangle ABG=12\times\dfrac{1}{3}=4', 'AG は AC の 3 分の 1（高さ共通）'),
        (r'\triangle DEF=24\times\dfrac{1}{8}=3', '△ACD（12）の 4 分の 1（中点を 2 つ結ぶ）'),
        (r'4\div3=\dfrac{4}{3}\ (\text{倍})', ''),
    ]), fig_s6(2), 60)
    return problem([h, st1, st2 + miss(['× △ABG を △ABC の半分にする → ○ AG：GC＝1：2 なので 3 分の 1'])])


def fig_s7(stage):
    k = 22
    x0, y0 = 150, 200

    def P(x, y):
        return (x0 + x * k, y0 - y * k)
    s = line(P(-6, 0), P(6, 0), '#000', 1.2) + line(P(0, -1), P(0, 8.5), '#000', 1.2)
    s += L(P(6, 0), 'x', 0, -10, 13) + L(P(0, 8.5), 'y', 10, 0, 13) + L(P(0, 0), 'O', -9, 10, 13)
    pts = []
    xx = -5.2
    while xx <= 5.2:
        pts.append(P(xx, xx * xx / 4))
        xx += 0.1
    s += pline(pts, '#000', 1.8)
    s += line(P(-5, -0.5), P(6, 5), BLU, 1.8)
    A, B = P(-2, 1), P(4, 4)
    s += dot(A, 4) + dot(B, 4) + L(A, 'A', -10, -8) + L(B, 'B', 4, -12)
    if stage >= 1:
        s += L(A, '(−2, 4a)', -40, 14, 11, RED) + L(B, '(4, 16a)', 40, 8, 11, RED)
    if stage >= 2:
        s += dot(P(0, 2), 4.5, RED) + L(P(0, 2), '2', -10, -8, 13, RED, 'bold')
    return svg(300, 230, s)


def s7(no='⑺'):
    h = head(r'関数 \(y=ax^2\)', U1 + no, '傾きから a と直線の式を求める')
    h += mondai(r'右の図のように，関数 \(y=ax^2\) のグラフと，傾きが \(\dfrac{1}{2}\) である一次関数のグラフが，2点A，Bで交わっています。点Aの \(x\) 座標が −2，点Bの \(x\) 座標が 4 であるとき，この一次関数の式を求めなさい。（5点）', fig_s7(0), 52) + answer(m(r'y=\dfrac{1}{2}x+2'))
    h += koushiki(*HENKA)
    h += kata(['放物線上の 2 点を通る直線の傾き ＝ その区間の変化の割合 ＝ a×(x₁＋x₂)', 'a を求めて A の座標を出し、切片を出す'])
    st1 = step(1, 'a を求める', calc([
        (r'a\times(-2+4)=\dfrac{1}{2}', '傾き＝変化の割合'),
        (r'2a=\dfrac{1}{2},\quad a=\dfrac{1}{4}', '両辺を 2 でわる'),
    ]) + why('A(−2, 4a)、B(4, 16a) から傾き＝(16a−4a)÷6＝2a としても同じ。'), fig_s7(1), 54)
    st2 = step(2, '切片を求める', calc([
        (r'A:\ y=\dfrac{1}{4}\times(-2)^2=1', 'A(−2, 1)'),
        (r'1=\dfrac{1}{2}\times(-2)+b,\quad b=2', ''),
        (r'y=\dfrac{1}{2}x+2', ''),
    ]), fig_s7(2), 54)
    return problem([h, st1, st2 + miss([r'× 変化の割合を \(a\times(4-(-2))\) とする → ○ x はたす'])])


# ---------- ⑻ 回転体 ----------
def fig_s8(stage):
    k = 46
    s2 = 2 ** 0.5
    x0, y0 = 40, 220

    def P(x, y):
        return (x0 + x * k, y0 - y * k)
    C, B, A = P(0, 0), P(-2 * s2, 0), P(-s2, s2)
    T, N, M = P(0, 2 * s2), P(0, s2), P(-s2, 0)
    # 軸 ℓ は C を通るたて線。図は左側（B 側）に三角形
    x0 = 0
    s = ''
    off = 2 * s2 * k + 20

    def S(p):
        return (p[0] + off, p[1])
    C, B, A, T, N, M = [S(p) for p in (C, B, A, T, N, M)]
    if stage == 0:
        s += poly([A, B, C], '#fff', '#000', 1.8) + rightmark(A, B, C, 9) + rightmark(C, B, (C[0], C[1] - 10), 9)
    if stage == 1:
        s += poly([A, B, C], '#fff59d', '#000', 1.8, 0.7) + line(A, M, RED, 1.6, '4,3') + rightmark(M, A, C, 7)
        s += L(lerp(B, C, 0.5), '2√2', 0, 14, 13, BLU, 'bold') + L(lerp(A, M, 0.5), '√2', -14, 0, 13, RED, 'bold') + L(lerp(M, C, 0.5), '√2', 0, 14, 13, RED, 'bold')
    if stage == 2:
        s += poly([T, B, C], '#bbdefb', BLU, 1.6, 0.5) + poly([T, A, N], '#ffcdd2', RED, 1.6, 0.7) + line(B, T, BLU, 1.6, '5,3')
        s += L(T, 'T', 12, 0, 13, BLU, 'bold') + L(lerp(T, C, 0.5), '2√2', 18, 0, 13, BLU, 'bold')
    if stage == 3:
        s += poly([A, B, C, N], '#c8e6c9', GRN, 1.6, 0.6) + poly([C, A, N], '#ffe082', ORG, 1.6, 0.8)
        s += L(N, 'N', 12, 0, 13, ORG, 'bold')
    if stage >= 1:
        s += L(A, 'A', -4, -12) + L(B, 'B', -12, 4) + L(C, 'C', 10, 10)
    else:
        s += L(A, 'A', 0, -12) + L(B, 'B', -12, 4) + L(C, 'C', 10, 10)
    s += line((C[0], 30), (C[0], 260), '#000', 1.4) + L((C[0], 24), 'ℓ', 8, 0, 14)
    return svg(int(off + 70), 270, s)


def s8(no='⑻'):
    h = head('空間図形', U1 + no, '三角形を回転させた立体（円すいの組み合わせ）')
    h += mondai('右の図のような，AB＝AC＝2cm，∠BAC＝90° の△ABCがあり，頂点Cを通り，辺BCに垂直な直線ℓをひきます。このとき，△ABCを，直線ℓを軸として1回転させてできる立体の体積を求めなさい。（5点）', fig_s8(0), 44) + answer(m(r'4\sqrt2\pi\ \text{cm}^3'))
    h += RNI
    h += kata(['長さを 1：1：√2 で出す（BC、A の高さ AM、CM）', 'BA をのばして ℓ と交わる点 T、A から ℓ への垂線の足 N をとる', '立体 ＝（大きい円すい TBC − 小さい円すい TAN）− 円すい CAN'])
    st1 = step(1, '長さを求める', calc([
        (r'BC=2\sqrt2', '△ABC は直角二等辺。2×√2'),
        (r'AM=CM=\sqrt2', 'A から BC への垂線 AM。△AMC も直角二等辺（斜辺 2）'),
    ]), fig_s8(1), 52)
    st2 = step(2, '大きい円すいから上の小さい円すいをひく（台の形）', calc([
        (r'CT=CB=2\sqrt2', '△TBC も直角二等辺'),
        (r'\text{大（TBC）}=\dfrac{1}{3}\pi(2\sqrt2)^2\times2\sqrt2=\dfrac{16\sqrt2}{3}\pi', '半径 2√2、高さ 2√2'),
        (r'\text{小（TAN）}=\dfrac{1}{3}\pi(\sqrt2)^2\times\sqrt2=\dfrac{2\sqrt2}{3}\pi', '半径 AN＝√2、高さ TN＝√2'),
        (r'\text{台}=\dfrac{16\sqrt2}{3}\pi-\dfrac{2\sqrt2}{3}\pi=\dfrac{14\sqrt2}{3}\pi', '緑と黄の部分を回したもの'),
    ]), fig_s8(2), 52)
    st3 = step(3, 'まん中の円すい CAN をくりぬく', calc([
        (r'\text{CAN}=\dfrac{1}{3}\pi(\sqrt2)^2\times\sqrt2=\dfrac{2\sqrt2}{3}\pi', '黄色を回すと円すい（頂点 C）'),
        (r'\dfrac{14\sqrt2}{3}\pi-\dfrac{2\sqrt2}{3}\pi=\dfrac{12\sqrt2}{3}\pi=4\sqrt2\pi', '△ABC（緑）を回した立体'),
    ]), fig_s8(3), 52)
    return problem([h, st1, st2, st3 + miss(['× △ABC を回すと 1 つの円すいになると考える → ○ まん中に円すいの形の空洞ができる', '× (2√2)²＝4√2 → ○ 2×2×2＝8'])])


# ---------- 2⑴ 台形 2：3 ----------
def s21(no='⑴', unit='大問2'):
    h = head('作図', unit + no, '台形の頂点 P（PC は AB の 1.5 倍）')
    h += mondai('下の図のように，∠ABC＝90° となる3点A，B，Cがあります。線分ACが対角線となり，AB∥PC，AB：PC＝2：3 であるような台形ABCPの頂点Pをコンパスと定規を使って作図しなさい。（6点）', fig_t(0, 1.5), 50) + answer('C を通る BC の垂線上で，CP＝AB＋AB の半分 となる点 P')
    h += kata(['AB∥PC → P は C を通り BC に垂直な直線の上', 'AB：PC＝2：3 → PC＝AB＋（AB の半分）', 'AB をそのままうつして Q、その先に AB の半分（MB）をつぎたして P'])
    st1 = step(1, 'C を通り BC に垂直な直線と、AB の中点 M', '<p>学力検査と同じように、C を通る BC の垂線と、AB の垂直二等分線（中点 M）をかく。</p>', fig_t(2, 1.5), 60)
    st2 = step(2, 'C を中心に半径 AB → Q', '<p>コンパスで AB の長さをとり、C を中心に弧をかいて、垂線との交点（上側）を Q とする（CQ＝AB）。</p>', fig_t(3, 1.5), 60)
    st3 = step(3, 'Q を中心に半径 MB → P（答え）', '<p>コンパスで MB（AB の半分）をとり、Q を中心に弧をかく。Q より上の交点が P。</p>' + calc([(r'CP=AB+\dfrac{1}{2}AB=\dfrac{3}{2}AB', 'AB：PC＝2：3')]), fig_t(4, 1.5), 60)
    st4 = step(4, '確かめ：台形 ABCP', '<p>AB∥PC、PC は AB の 1.5 倍、AC が対角線。</p>', fig_t(5, 1.5), 60)
    return problem([h, st1, st2, st3, st4 + miss(['× PC を AB の 3 分の 2 にする → ○ AB：PC＝2：3 なので PC の方が長い'])], nocol=True)


# ---------- 2⑵ ∠CIH＝90° ----------
def s22(no='⑵', unit='大問2'):
    P = SQ
    A, B, C, D, G = P['A'], P['B'], P['C'], P['D'], P['G']
    H = inter(G, B, A, C)
    I = inter(G, B, C, D)

    def fig(stage):
        ex = dot(H, 3.5) + dot(I, 3.5) + L(H, 'H', -10, -10, 13) + L(I, 'I', 10, -8, 13)
        if stage == 1:
            ex += angmark(C, A, D, 20, ORG, 1.8, fill='#ffcc80') + angmark(G, A, B, 26, ORG, 1.8, fill='#ffcc80')
        if stage == 2:
            ex += poly([A, G, H], '#bbdefb', BLU, 1.4, 0.7) + poly([I, C, H], '#ffe082', ORG, 1.4, 0.8)
            ex += angmark(C, A, D, 20, ORG, 1.8, fill='#ffcc80') + angmark(G, A, B, 26, ORG, 1.8, fill='#ffcc80')
            ex += angmark(H, G, A, 14, PURPLE, 1.6) + angmark(H, I, C, 14, PURPLE, 1.6)
            ex += rightmark(A, G, C, 8, RED) + rightmark(I, C, H, 8, RED)
        return fig_sq(0, ex)
    h = head('証明', unit + no, '角が 90° になることの証明')
    h += mondai('直角三角形ABCの辺ABを1辺とする正方形ADEBと，辺ACを1辺とする正方形ACFGがあります。線分GBと，辺AC，線分CDとの交点をそれぞれH，Iとするとき，∠CIH＝90° であることを証明しなさい。（7点）', fig(0), 48) + answer('下の「証明」')
    h += kata(['まず △ACD≡△AGB（学力検査 2⑵ と同じ）→ ∠ACD＝∠AGB', '△AGH と △ICH で、2 組の角が等しい（上の角と対頂角）', '三角形の内角の和は 180° → 残りの角も等しい → ∠CIH＝∠GAH＝90°'])
    st1 = step(1, '△ACD≡△AGB から ∠ACD＝∠AGB', '<p>AC＝AG、AD＝AB、∠CAD＝∠GAB（90°＋∠BAC）→ 2組の辺とその間の角 → 合同。</p><p>対応する角なので <span class="o">∠ACD＝∠AGB</span>（オレンジ）。</p>', fig(1), 52)
    import cmath
    z = lambda p: complex(*p)
    zh, zc, zi, zg = z(H), z(C), z(I), z(G)
    d = (zg - zh) / abs(zg - zh) * abs(zc - zh)
    def mp(a, conjf):
        w = (a - zh).conjugate() if conjf else (a - zh)
        b = (zc - zh).conjugate() if conjf else (zc - zh)
        return zh + w / b * d
    cr = lambda o, p, q: (p - o).real * (q - o).imag - (p - o).imag * (q - o).real
    conjf = (cr(zh, zg, z(A)) > 0) == (cr(zh, mp(zc, True), mp(zi, True)) > 0)
    T2 = [mp(zi, conjf), mp(zc, conjf), mp(zh, conjf)]
    T2 = [(w.real, w.imag) for w in T2]
    sc = 1.0
    pair2 = two_tri([A, G, H], T2, 'AGH', 'ICH', '∽', marks=False)
    st2 = step(2, '△AGH と △ICH をくらべる', pair2 + '<p>向きをそろえると、G と C、H と H が同じ位置。</p>' + calc([
        (r'\angle AGH=\angle ICH', 'ステップ1（オレンジ）'),
        (r'\angle AHG=\angle IHC', '対頂角（紫）'),
        (r'\angle CIH=180^\circ-\angle ICH-\angle IHC', '△ICH の内角'),
        (r'=180^\circ-\angle AGH-\angle AHG=\angle GAH=90^\circ', '△AGH の内角。∠GAH は正方形の角'),
    ]), fig(2), 52)
    pf = ('<div class="pf">△ACD と △AGB において<br>'
          'AC＝AG<span class="rs">（正方形ACFG の辺）</span>…<span class="no">①</span>　AD＝AB<span class="rs">（正方形ADEB の辺）</span>…<span class="no">②</span><br>'
          '∠CAD＝90°＋∠BAC，∠GAB＝90°＋∠BAC より　∠CAD＝∠GAB　…<span class="no">③</span><br>'
          '①，②，③より<span class="rs">（2組の辺とその間の角がそれぞれ等しい）</span>　△ACD≡△AGB<br>'
          'よって<span class="rs">（合同な図形の対応する角は等しい）</span>　∠ACD＝∠AGB　…<span class="no">④</span><br>'
          '△AGH と △ICH において，④より　∠AGH＝∠ICH　…<span class="no">⑤</span><br>'
          '<span class="rs">（対頂角は等しい）</span>　∠AHG＝∠IHC　…<span class="no">⑥</span><br>'
          '三角形の内角の和は 180° だから，⑤，⑥より　∠CIH＝∠GAH<br>'
          '∠GAH＝90°<span class="rs">（正方形の角）</span>　だから　∠CIH＝90°</div>')
    st3 = step(3, '証明のテンプレに入れる', pf)
    return problem([h, st1, st2, st3 + miss(['× 「図から 90° に見える」と書く → ○ 合同 → 角が等しい → 内角の和、の順に理由を書く', '× 合同の証明を省く → ○ ∠ACD＝∠AGB の理由として必要'])])


# ---------- 大問4 硬貨と正方形 ----------
SQ4 = {'A': (40, 30), 'B': (40, 150), 'C': (160, 150), 'D': (160, 30)}


def sq4(path=None, lab=''):
    s = poly([SQ4[k] for k in 'ABCD'], 'none', '#000', 1.6)
    for k, p in SQ4.items():
        s += dot(p, 4) + L(p, k, -12 if k in 'AB' else 12, -6 if k in 'AD' else 10, 14)
    if path:
        for i, (a, b) in enumerate(zip(path, path[1:])):
            pa, pb = SQ4[a], SQ4[b]
            s += line(pa, pb, RED, 2.6)
    if lab:
        s += L((100, 92), lab, 0, 0, 12, RED, 'bold')
    return svg(200, 180, s)


def k41(no='⑴', unit='大問4'):
    h = head('確率', unit + no, '硬貨を 2 回投げて A にもどる')
    h += mondai('正方形ABCDの頂点Aに点Pがあります。硬貨を投げ，表が出たら頂点2つ分，裏が出たら頂点1つ分，点Pを反時計回り（A→B→C→D→A）に進めます。点Pが再び頂点Aに止まったとき，操作は終了します。硬貨を2回投げたときに，操作が終了する確率を求めなさい。（5点）', sq4(), 34) + answer(m(r'\dfrac{1}{4}'))
    h += kata(['表＝2 つ進む、裏＝1 つ進む。1 周は 4 つ分', '2 回投げる出方は 2×2＝4 通り。樹形図で止まる頂点を書く', '2 回目にちょうど A（4 つ分）に止まるのは 表・表 だけ'])
    def tree():
        s = L((20, 80), 'A', 0, 4, 14, '#000', 'bold')
        ys = [(40, [20, 60]), (120, [100, 140])]
        out = [('表', 'C', [('表', 'A', True), ('裏', 'D', False)]), ('裏', 'B', [('表', 'D', False), ('裏', 'C', False)])]
        for (y1, y2s), (c1, v1, ch) in zip(ys, out):
            s += line((32, 80), (90, y1), '#555', 1.4) + L((112, y1), c1 + '→' + v1, 0, 5, 14, BLU if c1 == '表' else ORG, 'bold')
            for y2, (c2, v2, ok) in zip(y2s, ch):
                s += line((140, y1), (200, y2), '#555', 1.4) + L((235, y2), c2 + '→' + v2, 0, 5, 14, BLU if c2 == '表' else ORG, 'bold')
                if ok:
                    s += L((290, y2), '○ 終了', 0, 5, 14, RED, 'bold')
        return svg(330, 165, s)
    tb = ('<div style="width:80mm">' + tree() + '</div><table class="grid"><tr><th>1回目</th><th>2回目</th><th>進んだ数</th><th>止まる頂点</th></tr>'
          '<tr><td class="y">表(2)</td><td class="y">表(2)</td><td class="y">4</td><td class="y"><b class="r">A ○</b></td></tr>'
          '<tr><td>表(2)</td><td>裏(1)</td><td>3</td><td>D</td></tr><tr><td>裏(1)</td><td>表(2)</td><td>3</td><td>D</td></tr><tr><td>裏(1)</td><td>裏(1)</td><td>2</td><td>C</td></tr></table>')
    st1 = step(1, '樹形図で 4 通りを全部書く', tb + calc([(r'\dfrac{1}{4}', '4 通りのうち 1 通り')]))
    return problem([h, st1 + miss(['× 表・裏の順番を区別しない（3 通りにする） → ○ 表裏 と 裏表 は別'])], pack=True)


def k42a(no='⑵①', unit='大問4'):
    h = head('場合の数', unit + no, 'ちょうど 1 周で終わる進み方')
    h += mondai('点Pが正方形ABCDをちょうど1周したところで，操作が終了する場合の数は何通りあるか求めなさい。（6点）', sq4(), 34) + answer('5 通り')
    h += kata(['1 周＝4 つ分。1（裏）と 2（表）をたして 4 にする並べ方を全部数える', '途中で A に止まることはない（4 より前に 4 にはならない）'])
    rows = [('裏 裏 裏 裏', '1＋1＋1＋1'), ('表 裏 裏', '2＋1＋1'), ('裏 表 裏', '1＋2＋1'), ('裏 裏 表', '1＋1＋2'), ('表 表', '2＋2')]
    tb = '<table class="grid"><tr><th></th><th>出方</th><th>進む数</th></tr>' + ''.join('<tr><td>%d</td><td>%s</td><td>%s＝4</td></tr>' % (i + 1, a, b) for i, (a, b) in enumerate(rows)) + '</table>'
    st1 = step(1, '1 と 2 で 4 をつくる', '<p>2（表）を何回使うかで分ける：0 回 → 1 通り、1 回 → 3 通り（2 の場所が 3 つ）、2 回 → 1 通り。</p>' + tb + calc([(r'1+3+1=5\ (\text{通り})', '')]))
    return problem([h, st1 + miss(['× 2＋1＋1 を 1 通りと数える → ○ 表の出る順番がちがえば別の出方（3 通り）'])], pack=True)


def k42b(no='⑵②', unit='大問4'):
    h = head('場合の数', unit + no, 'ちょうど 2 周で終わる進み方')
    h += mondai('点Pが正方形ABCDをちょうど2周したところで，操作が終了する場合の数は何通りあるか求めなさい。（6点）', sq4(), 34) + answer('9 通り')
    h += kata(['2 周＝8 つ分。ただし 1 周目（4）で A に止まったら終わってしまう → A を「とびこす」必要がある', 'A をとびこせるのは D（3 つ目）から表（2）で B へ行くときだけ', '（A→D の進み方）×（B→A の進み方）'])
    step1 = step(1, 'A をとびこす方法は 1 つだけ', '<p>A に止まらずに 2 周目へ行くには、<b>D から表（2 つ）</b>で A を通りこして B へ。</p>' + sq4(['D', 'A', 'B'], '').replace('<svg', '<svg style="width:36mm"', 1))
    tb1 = '<table class="grid"><tr><th>A→D（3 つ分）</th></tr><tr><td>1＋1＋1</td></tr><tr><td>1＋2</td></tr><tr><td>2＋1</td></tr></table>'
    tb2 = '<table class="grid"><tr><th>B→A（3 つ分）</th></tr><tr><td>1＋1＋1</td></tr><tr><td>1＋2</td></tr><tr><td>2＋1</td></tr></table>'
    step2 = step(2, '前半と後半の進み方を数える', '<div style="display:flex;gap:10mm;align-items:center">%s<div style="font-size:20pt">×</div>%s</div>' % (tb1, tb2)
                 + calc([(r'3\times3=9\ (\text{通り})', '前半 3 通りのそれぞれに、後半 3 通り')]) + why('どちらも「1 と 2 で 3 をつくる」並べ方。D→B の表は 1 通りに決まっている。'))
    return problem([h, step1, step2 + miss(['× 1 と 2 で 8 をつくる並べ方を全部数える（34 通り） → ○ 1 周目で A に止まるもの（25 通り）は、そこで終了するのでのぞく'])])


# ---------- 5⑵ 45° に傾ける ----------
def s52(no='⑵', unit='大問5'):
    h = head('空間図形', unit + no, '容器を 45° 傾けたときの水面の高さ')
    h += mondai('辺FGを床につけたまま，線分AFが床と45°になるように容器をさらに傾けて，水をこぼしました。点Aから床に垂線をひき，床との交点をP，水面と線分APとの交点をQとするとき，床から水面までの高さPQを求めなさい。（6点）', side(0, '45'), 52) + answer(m(r'\dfrac{6\sqrt{10}}{5}\ \text{cm}'))
    h += RNI + SANHEI
    h += kata(['水面は B を通る水平線 → PQ ＝ B の高さ h', 'AP の長さを 45° の直角三角形（1：1：√2）で出す', 'B から床に垂線 BR。△ABQ∽△FBR（相似比 1：2）を使って AP を「AQ＋QP」で式にする'])
    st1 = step(1, 'AF と AP を求める', calc([
        (r'AF=\sqrt{6^2+12^2}=\sqrt{180}=6\sqrt5', '三平方の定理'),
        (r'AP=FP=\dfrac{6\sqrt5}{\sqrt2}=\dfrac{6\sqrt{10}}{2}=3\sqrt{10}', '△AFP は 1：1：√2'),
    ]), side(1, '45'), 58)
    st2 = step(2, '△ABQ∽△FBR', calc([
        (r'\angle AQB=\angle FRB=90^\circ', 'BQ は水平、BR はたて'),
        (r'\angle ABQ=\angle FBR', 'どちらも 90°−∠QBF'),
        (r'AB:FB=6:12=1:2', '相似比 1：2'),
        (r'BQ=\dfrac{1}{2}BR=\dfrac{1}{2}h,\quad AQ=\dfrac{1}{2}FR', ''),
    ]), side(2, '45'), 58)
    st3 = step(3, 'AP＝AQ＋QP で式をつくる', calc([
        (r'FR=FP+PR=3\sqrt{10}+\dfrac{1}{2}h', 'PR＝QB'),
        (r'AQ=AP-QP=3\sqrt{10}-h', ''),
        (r'3\sqrt{10}-h=\dfrac{1}{2}\left(3\sqrt{10}+\dfrac{1}{2}h\right)', 'AQ＝½FR'.replace('½', '2 分の 1 ×')),
        (r'12\sqrt{10}-4h=6\sqrt{10}+h', '両辺に 4 をかける'),
        (r'5h=6\sqrt{10},\quad h=\dfrac{6\sqrt{10}}{5}', ''),
    ]))
    return problem([h, st1, st2, st3 + miss(['× PQ を AP の半分などと見当で決める → ○ 相似で式をつくる', '× 水面を E を通る線にする → ○ B の方が低いので B からこぼれる'])])
