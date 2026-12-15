# -*- coding: utf-8 -*-
"""2023 学校選択（学力検査と共通の問題は y23k / y23z / y23d を使う）"""
import math
from kit2 import *
import y23z as Z
import y23d as D

YEL = '#fff59d'


# ---------- ⑴ 単項式の乗除 ----------
def s1(no='⑴'):
    h = head('式の計算', U1 + no, '累乗をふくむ乗除')
    h += mondai(r'\(10xy^2\times\left(-\dfrac{2}{3}xy\right)^2\div(-5y^2)\) を計算しなさい。（4点）') + answer(m(r'-\dfrac{8}{9}x^3y^2'))
    h += junban(['かっこの 2 乗を先に計算する（− も 2 回かける）', '÷ のうしろは分母へ。1 本の分数にする', '符号 → 数 → 文字 の順に約分'])
    s = step(1, '2 乗 → 1 本の分数 → 約分', calc([
        (r'\left(-\dfrac{2}{3}xy\right)^2=\dfrac{4}{9}x^2y^2', '(−)×(−)＝＋、2×2＝4、3×3＝9'),
        (r'10xy^2\times\dfrac{4x^2y^2}{9}\div(-5y^2)', ''),
        (r'=-\dfrac{10xy^2\times4x^2y^2}{9\times5y^2}', '− が 1 つ → 答えは −。÷(−5y²) は分母へ'),
        (r'=-\dfrac{\overset{2}{\cancel{10}}\times4\times x^3\times y^4}{9\times\cancel{5}\times y^2}', '10÷5＝2'),
        (r'=-\dfrac{8x^3y^2}{9}', 'y⁴÷y²＝y²'),
    ]))
    return problem([h, s + miss([r'× 2 乗を \(-\dfrac{4}{9}\) にする → ○ − の 2 乗は ＋', r'× \(\dfrac{4}{3}\)（2 乗を分子だけ） → ○ 分母の 3 も 2 乗して 9'])], pack=True)


# ---------- ⑵ 式の値 ----------
def s2(no='⑵'):
    h = head('式の値', U1 + no, '因数分解してから代入する')
    h += mondai(r'\(x=3+\sqrt7,\ y=3-\sqrt7\) のとき，\(x^3y-xy^3\) の値を求めなさい。（4点）') + answer(m(r'24\sqrt7'))
    h += kata(['そのまま代入すると大変 → 先に因数分解する', r'\(xy(x+y)(x-y)\) の形にする', r'\(x+y,\ x-y,\ xy\) をそれぞれ計算してかける'])
    st1 = step(1, '因数分解する', calc([
        (r'x^3y-xy^3=xy(x^2-y^2)', '共通な xy でくくる'),
        (r'=xy(x+y)(x-y)', r'\(x^2-y^2=(x+y)(x-y)\)'),
    ]))
    st2 = step(2, '部品を計算して代入', calc([
        (r'x+y=(3+\sqrt7)+(3-\sqrt7)=6', '√7 が消える'),
        (r'x-y=(3+\sqrt7)-(3-\sqrt7)=2\sqrt7', ''),
        (r'xy=(3+\sqrt7)(3-\sqrt7)=9-7=2', '4回かける：9−3√7＋3√7−7'),
        (r'xy(x+y)(x-y)=2\times6\times2\sqrt7=24\sqrt7', ''),
    ]))
    return problem([h, st1, st2 + miss([r'× \(x-y=0\) → ○ \(\sqrt7-(-\sqrt7)=2\sqrt7\)', r'× \(xy=9+7\) → ○ \(\sqrt7\times(-\sqrt7)=-7\)'])])


# ---------- ⑶ 置きかえ ----------
def s3(no='⑶'):
    h = head('2次方程式', U1 + no, 'かたまりを A に置きかえる')
    h += mondai(r'2次方程式 \((5x-2)^2-2(5x-2)-3=0\) を解きなさい。（4点）') + answer(m(r'x=1,\ x=\dfrac{1}{5}'))
    h += kata(['5x−2 を A に置きかえる', 'A²−2A−3＝0 を因数分解（かけて −3、たして −2）', 'A を 5x−2 にもどして x を求める'])
    st1 = step(1, '置きかえて因数分解', calc([
        (r'A^2-2A-3=0', '5x−2＝A'),
        (r'(A-3)(A+1)=0', 'かけて −3、たして −2 → −3 と 1'),
        (r'A=3,\ A=-1', ''),
    ]) + pairs_table(3, [(1, 3, '1−3＝−2')], '−3 と ＋1 の和', (1, 3)))
    st2 = step(2, 'A をもどす', calc([
        (r'5x-2=3\ \to\ 5x=5\ \to\ x=1', ''),
        (r'5x-2=-1\ \to\ 5x=1\ \to\ x=\dfrac{1}{5}', ''),
    ]))
    return problem([h, st1, st2 + miss(['× A＝3, −1 を答えにする → ○ 最後に x にもどす', '× 5x＝1 で x＝5 → ○ 両辺を 5 でわって 1/5'])])


# ---------- ⑺ 三角錐台 ----------
def frustum(hl=False):
    # 下の大きい三角形 b1 b2 b3、上の小さい三角形 a1 a2 a3
    b1, b2, b3 = (40, 170), (230, 170), (150, 220)
    a1, a2, a3 = (95, 60), (170, 60), (130, 82)
    s = ''
    for p, q in [(b1, b3), (b3, b2), (a1, a2), (a1, a3), (a3, a2), (a1, b1), (a2, b2), (a3, b3)]:
        s += line(p, q, '#000', 1.6)
    s += line(b1, b2, '#000', 1.2, '5,4')
    if hl:
        s += line(a1, b1, RED, 4)
        s += line(a2, a3, BLU, 4) + line(b2, b3, BLU, 4)
        s += L(cen(a2, a3), 'ねじれ①', 30, -6, 12, BLU, 'bold') + L(cen(b2, b3), 'ねじれ②', 36, 8, 12, BLU, 'bold')
    s += L(a1, 'A', -12, -2, 15, RED, 'bold') + L(b1, 'B', -12, 6, 15, RED, 'bold')
    return svg(280, 240, s)


def net7():
    k = 1
    U1_, U2_, U3_ = (90, 100), (190, 100), (140, 186.6)
    h = 40

    def out(p, q, shrink):
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        dx, dy = q[0] - p[0], q[1] - p[1]
        L_ = math.hypot(dx, dy)
        nx, ny = dy / L_, -dx / L_
        cx, cy = (U1_[0] + U2_[0] + U3_[0]) / 3, (U1_[1] + U2_[1] + U3_[1]) / 3
        if (mx - cx) * nx + (my - cy) * ny < 0:
            nx, ny = -nx, -ny
        P_ = (p[0] + nx * h + dx / L_ * shrink, p[1] + ny * h + dy / L_ * shrink)
        Q_ = (q[0] + nx * h - dx / L_ * shrink, q[1] + ny * h - dy / L_ * shrink)
        return P_, Q_
    s = poly([U1_, U2_, U3_], '#e3f2fd', '#888', 1.2, 0.8, '5,4')
    T1, T2 = out(U1_, U2_, 23)
    s += poly([U1_, T1, T2, U2_], '#fff', '#000', 1.6)
    top = (T1[0] + (T2[0] - T1[0]) / 2, T1[1] - (T2[0] - T1[0]) * 0.866)
    s += poly([T1, top, T2], '#fff8e1', '#000', 1.6)
    L1, L2 = out(U1_, U3_, 23)
    s += poly([U1_, L1, L2, U3_], '#fff', '#000', 1.6)
    R1, R2 = out(U2_, U3_, 23)
    s += poly([U2_, R1, R2, U3_], '#fff', '#000', 1.6)
    s += line(U1_, L1, RED, 3.4) + L(U1_, 'A', -4, -10, 14, RED, 'bold') + L(L1, 'B', -12, 0, 14, RED, 'bold')
    return svg(280, 260, s)


def s7(no='⑺'):
    h = head('空間図形', U1 + no, '展開図から頂点・辺・ねじれの位置')
    h += mondai('右の図はある立体の展開図で，これを組み立ててつくった立体は，3つの合同な台形と2つの相似な正三角形が面になります。この立体をVとするとき，立体Vの頂点と辺の数をそれぞれ求めなさい。また，立体Vの辺のうち，辺ABとねじれの位置になる辺の数を求めなさい。（4点）', net7(), 48) + answer('頂点 6，辺 9，ねじれの位置 2')
    h += koushiki('ねじれの位置', '<p>空間で、<b>平行でもなく、交わりもしない</b> 2 本の直線（辺）の関係。</p><p class="g">同じ平面の上にない 2 本の辺。</p>')
    h += kata(['組み立てると、三角錐の上を切りとった形（三角錐台）', '頂点・辺を、上の三角形・下の三角形・横の辺に分けて数える', 'AB（横の辺）と交わる辺・平行な辺を消していく'])
    st1 = step(1, '組み立てた立体をかいて数える', calc([
        (r'\text{頂点}=3+3=6', '上の三角形 3 こ＋下の三角形 3 こ'),
        (r'\text{辺}=3+3+3=9', '上の 3 本＋下の 3 本＋横の 3 本'),
    ]), frustum(), 56)
    st2 = step(2, 'AB とねじれの位置の辺をさがす', '<p>AB（赤）は横の辺。A・B を通る辺は AB と<b>交わる</b>ので ×。横の辺どうしは、のばすと 1 点で交わるので ×（平行でもない）。</p>'
               '<p>残るのは、A も B も通らない<b style="color:%s">上の辺 1 本と下の辺 1 本</b> → <b class="r">2 本</b>。</p>' % BLU, frustum(True), 56)
    return problem([h, st1, st2 + miss(['× 横の辺もねじれに入れる → ○ 横の 3 本はのばすと三角錐の頂点で交わる', '× 辺を 12 本と数える → ○ 上 3＋下 3＋横 3＝9'])])


# ---------- ⑻ 3 桁の数 ----------
def s8(no='⑻'):
    h = head('連立方程式の利用', U1 + no, '3 桁の数を文字で表す')
    h += mondai('ある3桁の自然数Xがあり，各位の数の和は15です。また，Xの百の位の数と一の位の数を入れかえてつくった数をYとすると，XからYを引いた値は396でした。十の位の数が7のとき，Xを求めなさい。（5点）') + answer('672')
    h += kata(['百の位を a、一の位を c とする（十の位は 7）', '各位の和 → a＋7＋c＝15', 'X−Y＝396 を式にして、連立方程式で解く'])
    tb = ('<table class="grid" style="font-size:12pt;text-align:center"><tr><th></th><th>百の位</th><th>十の位</th><th>一の位</th><th>式</th></tr>'
          '<tr><td>X</td><td class="y"><b style="color:%s">a</b></td><td>7</td><td><b style="color:%s">c</b></td><td>100a＋70＋c</td></tr>'
          '<tr><td>Y</td><td><b style="color:%s">c</b></td><td>7</td><td class="y"><b style="color:%s">a</b></td><td>100c＋70＋a</td></tr></table>') % (RED, BLU, BLU, RED)
    st1 = step(1, 'X、Y を文字で表す', tb)
    st2 = step(2, '2 つの式をつくる', calc([
        (r'a+7+c=15\ \to\ a+c=8', '…①　各位の和'),
        (r'(100a+70+c)-(100c+70+a)=396', 'X−Y'),
        (r'99a-99c=396', '100a−a＝99a、c−100c＝−99c'),
        (r'a-c=4', '…②　両辺を 99 でわる'),
    ]))
    st3 = step(3, '連立方程式を解く', hissan([
        dict(lab='①', t=['a', '+c', '=', '8']),
        dict(lab='②', op='+)', t=['a', '-c', '=', '4']),
        dict(line=True, t=['2a', '', '=', '12']),
    ]) + calc([(r'a=6', ''), (r'6+c=8\ \to\ c=2', '①に代入'), (r'X=672', '百の位 6、十の位 7、一の位 2')]))
    return problem([h, st1, st2, st3 + miss(['× X＝100a＋7＋c → ○ 十の位の 7 は 70', '× 答えを a＝6, c＝2 で終える → ○ X を 3 桁の数で答える'])])


# ---------- ⑼ 変域 ----------
def fig9(a):
    s, P = Z.plane(130, 200, 22, (-5.4, 5), (-0.8, 19.6), 9.5)
    s += Z.curve(P, lambda x: 2 * x * x, -3.1, 3.1, 0.05, '#000', 1.6)
    s += line(P(-5, 18), P(4.6, 18), '#bbb', 1, '3,3') + L(P(0, 18), '18', 14, -4, 12, RED, 'bold')
    s += line(P(a, 0), P(a + 4, 0), RED, 5)
    for x in (a, a + 4):
        s += line(P(x, 0), P(x, 2 * x * x), '#888', 1, '3,3') + dot(P(x, 2 * x * x), 4, RED)
        s += L(P(x, 0), '%d' % x, 0, 14, 12, RED, 'bold')
    s += L(P(a + 2, 0), '幅 4', 0, 28, 12, RED, 'bold')
    return svg(250, 240, s)


def s9(no='⑼'):
    h = head(r'関数 \(y=ax^2\)', U1 + no, 'x の変域の幅が 4')
    h += mondai(r'関数 \(y=2x^2\) について，\(x\) の変域が \(a\leqq x\leqq a+4\) のとき，\(y\) の変域は \(0\leqq y\leqq18\) となりました。このとき，\(a\) の値をすべて求めなさい。（5点）') + answer(m('a=-3,\ -1'))
    h += kata(['y＝18 になる x は ±3', 'y の最小値 0 → 変域に x＝0 が入る', '幅 4 の変域で、はしが −3 か 3 になる場合を考える'])
    st1 = step(1, 'y＝18 になる x', calc([(r'18=2x^2,\ x^2=9,\ x=\pm3', '')]) + '<p>変域は幅 4 で、0 をふくみ、はしのどちらかが −3 か 3（そこで y＝18）。もう一方のはしの y は 18 以下。</p>')
    st2 = step(2, '左はしが −3 のとき', calc([(r'a=-3\ \to\ -3\leqq x\leqq1', 'x＝1 で y＝2（18 以下）○')]), fig9(-3), 50)
    st3 = step(3, '右はしが 3 のとき', calc([(r'a+4=3\ \to\ a=-1', '−1≦x≦3。x＝−1 で y＝2 ○')]), fig9(-1), 50)
    return problem([h, st1, st2, st3 + miss(['× 片方だけ答える → ○「すべて」なので 2 つ', '× a＝3（左はしを 3）→ ○ 3≦x≦7 では 0 が入らず、y は 18 をこえる'])])


# ---------- ⑽ 箱ひげ図 1 つ ----------
def box10(hl=False):
    W0, k = 40, 4.2
    X = lambda v: W0 + v * k
    s = ''
    if hl:
        s += '<rect x="%.1f" y="6" width="%.1f" height="62" fill="#e3f2fd"/>' % (X(40), 10 * k)
        s += '<rect x="%.1f" y="6" width="%.1f" height="62" fill="#fff3e0"/>' % (X(50), 10 * k)
    for v in range(0, 71, 10):
        s += line((X(v), 8), (X(v), 64), '#ddd', 0.8, '3,3') + text((X(v), 78), str(v), 10, '#666')
    mn, q1, md, q3, mx = 13, 24, 39, 54, 67
    y = 36
    s += line((X(mn), y), (X(q1), y)) + line((X(q3), y), (X(mx), y))
    s += line((X(mn), y - 8), (X(mn), y + 8)) + line((X(mx), y - 8), (X(mx), y + 8))
    s += '<rect x="%.1f" y="%d" width="%.1f" height="22" fill="#fff" stroke="#000" stroke-width="1.6"/>' % (X(q1), y - 11, X(q3) - X(q1))
    s += line((X(md), y - 11), (X(md), y + 11))
    if hl:
        s += dot((X(q3), y - 15), 5, RED) + text((X(q3) + 10, y - 22), '第3四分位数 50台', 11, RED, 'start', 'bold')
    s += text((X(70) + 6, 78), '（分）', 9, '#666', 'start')
    return svg(X(70) + 40, 90, s)


def s10(no='⑽'):
    h = head('データの活用', U1 + no, 'ヒストグラムと箱ひげ図が合わない理由')
    h += mondai('次の図は，18人の生徒の通学時間をヒストグラムに表したものです。下の箱ひげ図は，このヒストグラムに対応するものではないと判断できます。その理由を，ヒストグラムの階級にふれながら説明しなさい。（6点）', Z.hist16(0) + box10(), 66)
    h += answer('（例）ヒストグラムから読みとることができる第3四分位数は40分以上50分未満の階級に含まれているが，箱ひげ図の第3四分位数は50分以上60分未満の階級に含まれているから。')
    h += koushiki('四分位数の求め方（データが 18 個＝偶数のとき）',
                  '<p>① 小さい順に並べ、9 番目と 10 番目の平均が<b class="r">中央値</b>。前半 9 個・後半 9 個に分ける。</p>'
                  '<p>② 前半の真ん中（<b>5 番目</b>）が<b style="color:%s">第1四分位数</b>、後半の真ん中（<b>14 番目</b>）が<b style="color:%s">第3四分位数</b>。</p>' % (GRN, BLU))
    h += kata(['1 人＝1 マスにして番号をつけ、四分位数がどの階級にあるか見る', '箱ひげ図の 5 つの値と、階級をくらべる', 'ちがうところ（第3四分位数）を、階級を使って書く'])
    st1 = step(1, 'ヒストグラムの四分位数の階級', '<p>第1四分位数（5番目）＝20〜30、中央値（9・10番目）＝30〜40 と 40〜50 の間、<b style="color:%s">第3四分位数（14番目）＝40〜50</b>。</p>' % BLU, Z.hist16(1), 92)
    st2 = step(2, '箱ひげ図とくらべる', '<p>箱ひげ図の第1四分位数・中央値は合っているが、<b class="r">箱の右はし（第3四分位数）は 50〜60</b> にある → 合わない。</p>', box10(True), 92)
    t = toan(['ヒストグラムから読みとることができる第3四分位数は40分以上50分未満の階級に含まれているが，箱ひげ図の第3四分位数は50分以上60分未満の階級に含まれているから。'], '6')
    return problem([h, st1, st2 + miss(['× 「最大値がちがう」 → ○ 最大値は 60〜70 の階級で、どちらも合っている', '× 階級を書かない → ○「40分以上50分未満」「50分以上60分未満」と書く']), t], nocol=True)


# ---------- 大問2⑴ 30° ----------
def _T(p):
    return ((p[0] - 110) * 1.3, (p[1] - 200) * 1.3 + 30)


SA, SB, SO, SP = _T((290, 316)), _T((256, 244)), _T((210.65, 309.45)), _T((138.65, 343.44))
SR = math.hypot(SA[0] - SB[0], SA[1] - SB[1])


def fig_s21(stage):
    A, B, O, P = SA, SB, SO, SP
    Q2 = (A[0] + B[0] - O[0], A[1] + B[1] - O[1])
    s = ''
    if stage >= 1:
        for c, col in ((A, BLU), (B, ORG)):
            s += arc_around(c, SR, O, 20, col) + arc_around(c, SR, Q2, 20, col)
        s += dot(O, 4, GRN) + L(O, 'O', 4, -12, 14, GRN, 'bold') + dot(Q2, 3)
    if stage >= 2:
        far = (O[0] + (O[0] - Q2[0]) * 1.3, O[1] + (O[1] - Q2[1]) * 1.3)
        s += line(Q2, far, GRN, 1.6)
    if stage >= 3:
        s += circle(O, SR, ORG, 1.4, 'none', '6,4')
        s += line(O, A, '#888', 1.2, '4,3') + line(O, B, '#888', 1.2, '4,3')
        s += angmark(O, A, B, 18, GRN, 1.4, label='60°', lsize=12, lcolor=GRN, at=(O[0] + 30, O[1] - 30))
    if stage >= 4:
        s += line(P, A, RED, 2.2) + line(P, B, RED, 2.2) + dot(P, 5, RED) + L(P, 'P', -12, 4, 16, RED, 'bold')
        s += angmark(P, A, B, 34, RED, 1.6, label='30°', lsize=13, lcolor=RED, at=(P[0] + 40, P[1] + 40))
    s += dot(A, 4.5) + L(A, 'A', 12, 6, 16) + dot(B, 4.5) + L(B, 'B', 0, -12, 16)
    return svg(300, 290, s)


def s21(no='⑴', unit='大問2'):
    h = head('作図', unit + no, '回転の中心（30° 回転）を作図する')
    h += mondai('下の図の点Aは，北の夜空にみえる，ある星の位置を表しています。2時間後に観察すると，その星は点Bの位置にありました。北の夜空の星は北極星を回転の中心として1時間に15°だけ反時計回りに回転移動するものとしたときの北極星の位置を点Pとします。このとき，点Pをコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（6点）', fig_s21(0), 52) + answer('PA＝PB，∠APB＝30° となる点 P')
    h += ENSHU
    h += kata(['15°×2＝30° 回転 → PA＝PB、∠APB＝30°', '中心角 60° の円をつくれば、その円周上の円周角は 30°（円周角の定理）', '正三角形の頂点 O を中心に半径 OA の円 → AB の垂直二等分線との交点（遠い方）が P'])
    st1 = step(1, '正三角形 OAB の O をつくる', '<p>A、B を中心に半径 AB の弧 → 交点 O（反時計回りになる側）ともう 1 つの交点。∠AOB＝60°。</p>', fig_s21(1), 58)
    st2 = step(2, '2 つの交点を結ぶ（AB の垂直二等分線）', '<p>PA＝PB なので P はこの直線の上にある。</p>', fig_s21(2), 58)
    st3 = step(3, 'O を中心に半径 OA の円をかく', '<p>弧 AB に対する中心角は 60° → この円の上の点から見ると ∠APB＝60°÷2＝<b class="r">30°</b>（円周角の定理）。</p>', fig_s21(3), 58)
    st4 = step(4, '円と直線の交点（AB から遠い方）が P', '<p>垂直二等分線と円の交点のうち、AB と反対側の点が P。PA＝PB、∠APB＝30° になっている。</p>', fig_s21(4), 58)
    return problem([h, st1, st2, st3, st4 + miss(['× 正三角形の頂点 O を P にする → ○ それは 60° 回転（4 時間）の点。2 時間は 30°', '× 円と直線の近い方の交点 → ○ 弧 AB の反対側（遠い方）'])], nocol=True)


# ---------- 大問2⑵ 平行四辺形の中の合同 ----------
def _G(p):
    return ((p[0] - 160) * 1.7, (p[1] - 505) * 1.7)


GA, GB, GC, GD = _G((226, 527)), _G((183, 630)), _G((347, 630)), _G((390, 527))
_k = 35 / math.hypot(43, 103)
GE = lerp(GA, GB, _k)
GG = lerp(GC, GD, _k)
GF = lerp(GB, GC, 35 / 164)
GH = lerp(GD, GA, 35 / 164)
GI = inter(GE, GG, GB, GH)
GJ = inter(GE, GG, GD, GF)


def fig_s22(stage):
    A, B, C, D, E, F, G, H, I, J = GA, GB, GC, GD, GE, GF, GG, GH, GI, GJ
    s = ''
    if stage == 1:
        s += poly([B, E, I], '#ffe082', 'none', 0, 0.9) + poly([D, G, J], '#bbdefb', 'none', 0, 0.9)
    if stage == 2:
        s += poly([B, F, D, H], '#e8f5e9', 'none', 0, 0.9)
    s += poly([A, B, C, D]) + line(E, G) + line(B, H) + line(D, F)
    if stage >= 1:
        for p, q in ((A, E), (B, F), (C, G), (D, H)):
            s += tick(p, q, 1, RED)
    if stage == 2:
        s += line(B, H, GRN, 2.6) + line(D, F, GRN, 2.6)
    for p, n, dx, dy in ((A, 'A', -6, -10), (B, 'B', -10, 8), (C, 'C', 8, 10), (D, 'D', 8, -8), (E, 'E', -12, 0), (F, 'F', 0, 14),
                         (G, 'G', 12, 2), (H, 'H', 0, -10), (I, 'I', -2, -12), (J, 'J', 4, 14)):
        s += L(p, n, dx, dy)
    return svg(400, 200, s)


def s22(no='⑵', unit='大問2'):
    h = head('証明', unit + no, '平行四辺形の中の三角形の合同')
    h += mondai('下の図のように，平行四辺形ABCDの辺AB，BC，CD，DA上に4点E，F，G，Hをそれぞれとり，線分EGとBH，DFとの交点をそれぞれI，Jとします。AE＝BF＝CG＝DH のとき，△BEI≡△DGJ であることを証明しなさい。（7点）', fig_s22(0), 70) + answer('下の「証明」')
    h += HEIKOU
    h += kata(['△BEI と △DGJ をぬき出し、向きをそろえて並べる', 'BE＝DG（AB−AE＝CD−CG）、∠BEI＝∠DGJ（錯角）', '四角形 BFDH が平行四辺形 → BH∥FD → ∠EBI＝∠GDJ。1 辺とその両端の角'])
    st1 = step(1, '2 つの三角形を見つけ、等しいものに印', '<p>△BEI（黄）と △DGJ（青）。AE＝BF＝CG＝DH（赤の印）。</p>', fig_s22(1), 76)
    st2 = step(2, '四角形 BFDH は平行四辺形（緑）', '<p>BF∥HD（平行四辺形の向かい合う辺）で BF＝DH（仮定）→ <b>1 組の向かい合う辺が平行で等しい</b> → 平行四辺形。だから ∠FBH＝∠HDF。</p>'
               '<p>∠ABC＝∠CDA から ∠FBH＝∠HDF をひくと → <b class="r">∠EBI＝∠GDJ</b>。</p>', fig_s22(2), 76)
    pf = ('<div class="pf">△BEI と △DGJ において<br>'
          '平行四辺形の向かい合う辺は等しいので AB＝CD，仮定より AE＝CG<br>'
          'BE＝AB−AE，DG＝CD−CG だから　BE＝DG　…<span class="no">①</span><br>'
          'AB∥DC より，錯角は等しいから　∠BEI＝∠DGJ　…<span class="no">②</span><br>'
          '四角形BFDHで，BF∥HD，BF＝DH<span class="rs">（1組の向かい合う辺が平行でその長さが等しい）</span>から，四角形BFDHは平行四辺形<br>'
          'よって　∠FBH＝∠HDF<span class="rs">（平行四辺形の向かい合う角）</span><br>'
          '∠ABC＝∠CDA<span class="rs">（平行四辺形の向かい合う角）</span>だから<br>'
          '∠EBI＝∠ABC−∠FBH＝∠CDA−∠HDF＝∠GDJ　…<span class="no">③</span><br>'
          '①，②，③より<span class="rs">（1組の辺とその両端の角がそれぞれ等しい）</span><br>'
          '△BEI≡△DGJ</div>')
    st3 = step(3, '証明のテンプレに入れる', pf)
    return problem([h, st1, st2, st3 + miss(['× ∠EBI＝∠GDJ を「平行四辺形だから」だけで書く → ○ 四角形BFDH が平行四辺形であることを先に言う', '× 錯角の理由（AB∥DC）を書かない'])])


# ---------- 大問3⑵（30位・和） ----------
def d32s(no='⑵', unit='大問3'):
    h = head('数の性質', unit + no, '循環小数の小数第30位と和')
    h += mondai(r'\(\dfrac{1}{7}\) の値を小数で表したときの小数第30位の数を求めなさい。また，小数第1位から小数第30位までの各位の数の和を求めなさい。（5点）') + answer('小数第30位 7，和 135')
    h += kata(['142857 の 6 こが 1 まとまり', '30÷6 で、何まとまりと何こ余るか', '1 まとまりの和 × まとまりの数'])
    st1 = step(1, '小数第30位', calc([
        (r'\dfrac{1}{7}=0.\underbrace{142857}_{1}\underbrace{142857}_{2}\cdots', '6 こで 1 まとまり'),
        (r'30\div6=5\ \text{あまり}\ 0', 'ちょうど 5 まとまり'),
    ]) + '<p>あまり 0 → 30 番目は 5 まとまり目の<b>最後</b>の数字 → <b class="r">7</b>。</p>')
    st2 = step(2, '小数第30位までの和', calc([
        (r'1+4+2+8+5+7=27', '1 まとまりの和'),
        (r'27\times5=135', '5 まとまり分'),
    ]))
    return problem([h, st1, st2 + miss(['× あまり 0 を「0 番目」として 1 を答える → ○ あまり 0 はまとまりの最後（7）', '× 和を 1 まとまり分（27）で終える → ○ 5 まとまり分'])])


# ---------- 大問4 関数とグラフ ----------
def g41fig():
    s, P = Z.plane(110, 110, 22, (-4.6, 4.6), (-4.4, 4.4))
    s += Z.curve(P, lambda x: 1.1 * x * x, -1.9, 1.9, 0.05, GRN, 2)
    s += line(P(-4, 4.4), P(4.4, -4.4), BLU, 2)
    s += dot(P(0, 0), 5, RED)
    return svg(220, 220, s)


def s41(no='⑴', unit='大問4'):
    h = head('関数', unit + no, 'グラフから a, b, c の大小')
    h += mondai(r'座標平面上に関数 \(y=ax^2\) のグラフと，一次関数 \(y=bx+c\) のグラフを表示します。グラフが右の図1のようになるとき，\(a\)，\(b\)，\(c\) の大小関係を，不等号を使って表しなさい。（5点）', g41fig(), 44) + answer(m(r'b \lt c \lt a'))
    h += koushiki('グラフと符号', '<p><b style="color:%s">a</b>：放物線が上に開く → 正</p><p><b style="color:%s">b</b>（傾き）：右下がり → 負</p><p><b style="color:%s">c</b>（切片）：直線が原点 O を通る → 0</p>' % (GRN, BLU, RED))
    st1 = step(1, 'a, b, c の符号を読みとる', calc([
        (r'a>0', '上に開く'),
        (r'b<0', '右下がり'),
        (r'c=0', 'y 軸と O で交わる'),
        (r'b \lt c \lt a', '負 ＜ 0 ＜ 正'),
    ]), g41fig(), 44)
    return problem([h, st1 + miss(['× c を「正」と読む → ○ 直線は原点 O を通るので c＝0', '× c＜b とする → ○ b は負（右下がり），c＝0 なので b＜c'])], pack=True)


def trap(c, show_c2=False):
    a, b = 0.6, 0.6
    s, P = Z.plane(150, 150, 30, (-3.4, 4.4), (-4.6, 4.6))
    s += Z.curve(P, lambda x: a * x * x, -2.75, 2.75, 0.05, '#000', 1.5) + Z.curve(P, lambda x: -a * x * x, -2.75, 2.75, 0.05, '#000', 1.5)

    def pts(cc):
        r = math.sqrt(b * b + 4 * a * cc)
        x1, x2 = (b - r) / (2 * a), (b + r) / (2 * a)
        return x1, x2
    out = ''
    for cc, col, fill in ([(c, BLU, '#bbdefb')] + ([(c + 0.9, RED, '#ffcdd2')] if show_c2 else [])):
        x1, x2 = pts(cc)
        Pp, Qq = P(x1, a * x1 * x1), P(x2, a * x2 * x2)
        Ss, Rr = P(x1, -a * x1 * x1), P(x2, -a * x2 * x2)
        out = poly([Pp, Qq, Rr, Ss], fill, col, 2, 0.55) + out
        out += line(P(-3.3, b * -3.3 + cc), P(4.3, b * 4.3 + cc), col, 1.4) + line(P(-3.3, -(b * -3.3 + cc)), P(4.3, -(b * 4.3 + cc)), col, 1.4)
        if not show_c2:
            out += L(Pp, 'P', -10, -6) + L(Qq, 'Q', 0, -12) + L(Ss, 'S', -10, 8) + L(Rr, 'R', 0, 14)
    return svg(300, 300, s + out)


def s42a(no='⑵①', unit='大問4'):
    h = head('関数', unit + no, 'c を大きくすると台形はどうなる？')
    h += mondai(r'\(a\)，\(b\)，\(c\) がすべて正のとき，\(y=ax^2\) と \(y=bx+c\) のグラフの交点を P，Q とし，\(y=-ax^2\) と \(y=-bx-c\) のグラフの交点を S，R とすると，四角形PQRS は台形になります。\(a\)，\(b\) の値を変えないまま，\(c\) の値を大きくすると，台形PQRS の面積はどのように変化するか，ア 大きくなる　イ 一定である　ウ 小さくなる　の中から一つ選び，その記号を書きなさい。また，その理由を説明しなさい。（6点）', trap(1.2), 58)
    h += answer('ア（理由の例）c の値を大きくすると，台形PQRS の上底 PS と下底 QR がどちらも長くなり，高さ（P と Q の x 座標の差）も大きくなるから。')
    h += kata(['S、R は P、Q を x 軸で折り返した点 → PS、QR は y 軸に平行（台形の上底・下底）', 'c を大きくする → 直線が上にずれる → P は左上へ、Q は右上へ動く', '上底・下底・高さが全部大きくなる → 面積も大きくなる'])
    st1 = step(1, 'c を大きくしたときの図をかく', '<p>青：はじめ、赤：c を大きくしたとき。直線 y＝bx＋c が上へずれ、放物線との交点 P、Q は外側へ動く。</p>', trap(1.2, True), 66)
    st2 = step(2, '面積の式で確かめる', calc([
        (r'PS=2\times(\text{P の } y \text{ 座標}),\ QR=2\times(\text{Q の } y \text{ 座標})', '折り返しなので 2 倍'),
        (r'\text{面積}=\dfrac{(PS+QR)\times(\text{Q と P の } x \text{ の差})}{2}', '台形の面積'),
    ]) + '<p>P、Q が上へ、外へ動くので、PS・QR・高さがどれも大きくなる → <b class="r">ア 大きくなる</b>。</p>')
    t = toan(['記号：ア', '理由：c の値を大きくすると，直線 y＝bx＋c が上に平行移動し，P，Q が放物線上を外側（上）へ動くので，上底 PS，下底 QR，高さがどれも大きくなるから。'], '6')
    return problem([h, st1, st2, t], nocol=True)


def s42fig(stage):
    a = 0.6
    s, P = Z.plane(105, 165, 26, (-3.6, 3.6), (-5.4, 5.4), 26)
    s += Z.curve(P, lambda x: a * x * x, -2.95, 2.95, 0.05, '#000', 1.4) + Z.curve(P, lambda x: -a * x * x, -2.95, 2.95, 0.05, '#000', 1.4)
    Pp, Qq, Ss, Rr = P(-1, 0.6), P(2, 2.4), P(-1, -0.6), P(2, -2.4)
    if stage == 1:
        s += poly([Pp, Qq, Rr, Ss], '#bbdefb', BLU, 2, 0.5) + line(Ss, Qq, ORG, 2.4)
        s += pline([Ss, (Qq[0], Ss[1]), Qq], ORG, 1.4, '4,3') + L(((Ss[0] + Qq[0]) / 2, Ss[1]), '右へ 3', 0, 13, 12, ORG, 'bold') + L((Qq[0], (Ss[1] + Qq[1]) / 2), '上へ 5a', 26, 0, 12, ORG, 'bold')
    if stage == 2:
        A0 = P(-2, 0)
        s += poly([A0, Qq, Rr], '#ffe0b2', 'none', 0, 0.6) + poly([A0, Pp, Ss], '#ffcdd2', 'none', 0, 0.8)
        s += line(A0, Qq, RED, 2) + line(A0, Rr, RED, 2) + line(Qq, Rr, RED, 2) + line(Pp, Ss, RED, 2)
        s += dot(A0, 4, RED) + L(A0, '(−2, 0)', -6, 14, 11, RED, 'bold')
        s += dim(P(2, 0), Qq, '', 12, BLU, 12, toward=(1, 0)) + sfrac((Qq[0] + 30, (Qq[1] + P(2, 0)[1]) / 2), 12, 5, 13, BLU)
        s += dim(P(-1, 0), Pp, '', 10, BLU, 11, toward=(-1, 0)) + sfrac((Pp[0] - 26, (Pp[1] + P(-1, 0)[1]) / 2 - 10), 3, 5, 12, BLU)
    s += dot(Pp, 4) + dot(Qq, 4) + dot(Ss, 4) + dot(Rr, 4)
    s += L(Pp, 'P', -10, -8) + L(Qq, 'Q', -4, -12) + L(Ss, 'S', -10, 10) + L(Rr, 'R', -4, 14)
    return svg(215, 330, s)


def s42b(no='⑵②', unit='大問4'):
    h = head('関数', unit + no, 'a, b, c と回転体の体積')
    h += mondai(r'（⑵①と同じ図で）点 P，Q の \(x\) 座標がそれぞれ \(-1\)，2 で，直線 QS の傾きが 1 のとき，\(a\)，\(b\)，\(c\) の値を求めなさい。また，そのときの台形PQRS を \(x\) 軸を軸として 1 回転させてできる立体の体積を求めなさい。ただし，座標軸の単位の長さを 1cm とします。（6点）') + answer(m(r'a=\dfrac{3}{5},\ b=\dfrac{3}{5},\ c=\dfrac{6}{5}') + '，体積 ' + m(r'\dfrac{189}{25}\pi\ \text{cm}^3'))
    h += kata(['P(−1, a)、Q(2, 4a)、S(−1, −a) を a で表す', 'QS の傾き＝1 から a、PQ の傾き・切片から b、c', '回転体は「円すいから小さい円すいをひいた形」。直線が x 軸と交わる点が頂点'])
    st1 = step(1, 'QS の傾きから a', calc([
        (r'P(-1,\ a),\ Q(2,\ 4a),\ S(-1,\ -a)', 'y＝ax² に x を代入。S は P の折り返し'),
        (r'\dfrac{4a-(-a)}{2-(-1)}=\dfrac{5a}{3}=1', 'QS の傾き'),
        (r'a=\dfrac{3}{5}', ''),
    ]), s42fig(1), 50)
    st2 = step(2, '直線 PQ から b、c', calc([
        (r'b=\dfrac{4a-a}{2-(-1)}=\dfrac{3a}{3}=a=\dfrac{3}{5}', 'PQ の傾き'),
        (r'\dfrac{3}{5}=\dfrac{3}{5}\times(-1)+c', 'P(−1, 3/5) を代入'),
        (r'c=\dfrac{3}{5}+\dfrac{3}{5}=\dfrac{6}{5}', ''),
    ]))
    st3 = step(3, '回転体の体積', '<p>直線 \\(y=\\dfrac{3}{5}x+\\dfrac{6}{5}\\) は x 軸と \\(x=-2\\) で交わる。回転体は、頂点 (−2, 0) の<b>大きい円すい</b>（半径 12/5、高さ 4）から<b>小さい円すい</b>（半径 3/5、高さ 1）をひいた形。</p>' + calc([
        (r'\dfrac{1}{3}\pi\left(\dfrac{12}{5}\right)^2\times4=\dfrac{1}{3}\pi\times\dfrac{144}{25}\times4=\dfrac{192}{25}\pi', '大きい円すい（Q までの高さ 2−(−2)＝4）'),
        (r'\dfrac{1}{3}\pi\left(\dfrac{3}{5}\right)^2\times1=\dfrac{1}{3}\pi\times\dfrac{9}{25}=\dfrac{3}{25}\pi', '小さい円すい（P までの高さ −1−(−2)＝1）'),
        (r'\dfrac{192}{25}\pi-\dfrac{3}{25}\pi=\dfrac{189}{25}\pi\ (\text{cm}^3)', ''),
    ]), s42fig(2), 50)
    return problem([h, st1, st2, st3 + miss(['× 台形をそのまま「上底＋下底」で考える → ○ 回転すると円すい台になる', r'× 大きい円すいの高さを 3 にする → ○ 頂点 (−2, 0) から Q までの 4'])])


# ---------- 大問5 ----------
def fig52(stage):
    P = D.box_pts()
    P['I'] = lerp(P['A'], P['E'], 4 / 6)
    Pp = lerp(P['B'], P['F'], 2 / 6)
    Q = lerp(P['D'], P['H'], 2 / 6)
    s = ''
    if stage >= 1:
        s += poly([P['I'], Pp, P['C'], Q], '#ffcdd2', RED, 2, 0.75)
    s += D.boxdraw(P)
    s += dot(P['I'], 4) + L(P['I'], 'I', -12, 0) + dot(Pp, 4, RED) + L(Pp, 'P', 12, 2, 14, RED, 'bold') + dot(Q, 4, RED) + L(Q, 'Q', 12, 4, 14, RED, 'bold')
    if stage >= 1:
        s += dim(P['A'], P['I'], '4', 14, BLU, 13, toward=(-1, 0)) + dim(P['B'], Pp, '2', 14, BLU, 13, toward=(1, 0))
    return svg(290, 330, s)


def tops():
    k = 32
    x0, y0 = 30, 30
    Pt = lambda x, y: (x0 + x * k, y0 + y * k)
    s = ''
    for i, (nm, hs, col) in enumerate([('立体', (4, 2, 0, 2), '#bbdefb'), ('180°回した同じ立体', (0, 2, 4, 2), '#ffe0b2')]):
        ox = i * 175
        A, B, C, Dd = (x0 + ox, y0), (x0 + ox + 4 * k, y0), (x0 + ox + 4 * k, y0 + 4 * k), (x0 + ox, y0 + 4 * k)
        s += poly([A, B, C, Dd], col, '#000', 1.6, 0.6)
        for p, nm2, hv, dx, dy in ((A, 'A', hs[0], -10, -8), (B, 'B', hs[1], 10, -8), (C, 'C', hs[2], 10, 12), (Dd, 'D', hs[3], -10, 12)):
            s += L(p, nm2, dx, dy, 13) + L(p, str(hv), -dx * 2.2, -dy * 1.8, 16, RED, 'bold')
        s += L(cen(A, C), nm, 0, 0, 11, '#333', 'bold')
    s += text((170, 95), '＋', 24, '#000', 'middle', 'bold')
    return svg(360, 190, s)


def s52(no='⑵', unit='大問5'):
    h = head('空間図形', unit + no, '切り口の下と上：立体の体積')
    h += mondai('点Pは頂点Bを出発して毎秒1cmの速さで辺BF上を頂点Fまで，点Qは頂点Dを出発して毎秒1cmの速さで辺DH上を頂点Hまで動きます。点P，Qが頂点B，Dを同時に出発してから2秒後の3点I，P，Qを通る平面で，直方体を切ります。このときにできる2つの立体のうち，頂点Aを含む立体の体積を，途中の説明も書いて求めなさい。（7点）', fig52(0), 52) + answer(m(r'32\ \text{cm}^3'))
    h += kata(['2 秒後：BP＝DQ＝2、AI＝4', '切り口は C も通る（四角形 IPCQ）', '同じ立体を 180° 回して重ねると、高さ 4 の直方体になる → その半分'])
    st1 = step(1, '切り口が C を通ることを確かめる', '<p>A の深さ 4、B と D の深さ 2。A から B へ（横へ 4）で 2 上がり、B から C へ（奥へ 4）で さらに 2 上がる → C で深さ 0。だから切り口は <b class="r">I、P、C、Q</b> を通る。</p>'
               '<p class="g">（I と C の真ん中の高さ＝(4＋0)÷2＝2 が、P と Q の真ん中の高さ 2 と同じ）</p>', fig52(1), 56)
    st2 = step(2, '同じ立体を 2 つ組み合わせる', '<p>A を含む立体の、4 すみの高さ（上の面から切り口まで）は A:4、B:2、C:0、D:2。180° 回した同じ立体を重ねると、どのすみも 4＋0＝2＋2＝4 → 底面 4×4、高さ 4 の直方体。</p>' + tops())
    st3 = step(3, '体積を求める', calc([
        (r'4\times4\times4=64', '2 つ分の直方体'),
        (r'64\div2=32\ (\text{cm}^3)', 'A を含む立体はその半分'),
    ]))
    t = toan(['2秒後，BP＝DQ＝2cm，AI＝4cm である。', '切り口の平面は頂点Cを通るので，頂点Aを含む立体の4すみの高さは A：4，B：2，C：0，D：2(cm) となる。',
              'この立体を2つ組み合わせると，底面が1辺4cmの正方形で高さ4cmの直方体になるから，', '求める体積は　4×4×4÷2＝32　　答え 32cm³'], '7')
    return problem([h, st1, st2, st3, t])


def sec53(stage):
    k = 30
    x0, y0 = 30, 20
    W = 4 * math.sqrt(2)
    Pt = lambda x, y: (x0 + x * k, y0 + y * k)
    A, C, E, G = Pt(0, 0), Pt(W, 0), Pt(0, 6), Pt(W, 6)
    O = Pt(W / 2, 4)
    I = Pt(0, 4)
    s = poly([A, C, G, E], '#fff', '#000', 1.6) + circle(O, 2 * k, '#555', 1.6, '#f5f5f5')
    s += dot(O, 3.5) + L(O, 'O', 10, 8, 13) + dot(I, 4) + L(I, 'I', -12, 0, 14)
    s += L(A, 'A', -10, -4) + L(C, 'C', 10, -4) + L(E, 'E', -10, 8) + L(G, 'G', 10, 8)
    s += line(Pt(W / 2, 0), Pt(W / 2, 6), '#bbb', 1, '3,3')
    s += dim(E, G, '4√2', 14, '#333', 12, toward=(0, 1)) + dim(A, I, '4', 16, BLU, 12, toward=(-1, 0)) + dim(I, E, '2', 16, BLU, 12, toward=(-1, 0))
    if stage >= 1:
        T = Pt(math.sqrt(2), 4 - math.sqrt(2))
        M = Pt(W / 2, 4 - W / 2)
        s += line(I, Pt(W / 2 + 0.8, 4 - W / 2 - 0.8), RED, 2.4) + dot(M, 4.5, RED) + L(M, 'M', 14, 0, 13, RED, 'bold')
        s += poly([I, T, O], '#fff59d', ORG, 1.8, 0.7) + rightmark(T, I, O, 8, ORG) + dot(T, 3.5, ORG)
        s += line(I, O, ORG, 1.8) + L(cen(I, O), '2√2', 0, 14, 12, ORG, 'bold') + L(cen(T, O), '2', 8, -2, 13, ORG, 'bold')
        s += angmark(I, O, T, 22, RED, 1.6, label='45°', lsize=12, lcolor=RED, ldist=34)
    return svg(250, 230, s)


def s53(no='⑶', unit='大問5'):
    h = head('空間図形', unit + no, '球に接する三角形（断面で考える）')
    h += mondai('底面EFGHに接するように半径2cmの球を直方体の内部に置きます。点P，Qが頂点B，Dを同時に出発してから \\(x\\) 秒後の△IPQは，球とちょうど1点で接しました。このときの \\(x\\) の値を求めなさい。（6点）') + answer(m(r'x=4-2\sqrt2'))
    h += kata(['図は左右対称 → 対角線をふくむ面 AEGC で切った断面で考える', 'PQ の真ん中 M（深さ x）は断面のまん中の線の上。I と M を結ぶ線が円に接する', '直角三角形 IOT（IO＝2√2、OT＝2）→ 直角二等辺 → 45°'])
    st1 = step(1, '断面 AEGC をかく', calc([
        (r'AC=4\sqrt2', '正方形の対角線（4²＋4²＝32）'),
        (r'\text{球の中心 O：まん中、深さ}\ 6-2=4', '底面に接する半径 2 の球'),
    ]) + '<p>I も深さ 4 → I と O は同じ高さで、IO＝AC の半分＝2√2。</p>', sec53(0), 56)
    st2 = step(2, '接線 IM と直角三角形', calc([
        (r'IT^2+OT^2=IO^2', 'T は接点。接線 ⊥ 半径'),
        (r'IT^2+2^2=(2\sqrt2)^2=8', ''),
        (r'IT=2=OT', '直角二等辺三角形 → ∠OIT＝45°'),
    ]) + '<p>IM は 45° で上がる → 横に 2√2 進むと、上へ 2√2。</p>', sec53(1), 56)
    st3 = step(3, 'x を求める', calc([
        (r'\text{M の深さ}=4-2\sqrt2', 'I の深さ 4 から 2√2 上がる'),
        (r'x=4-2\sqrt2', 'M の深さ＝BP＝DQ＝x（毎秒 1cm）'),
    ]) + '<p class="g">4＋2√2 は 6 をこえて辺の外になるので ×。</p>')
    return problem([h, st1, st2, st3 + miss(['× 立体のまま考える → ○ 対称な面（対角線の面）で切った平らな図にする', '× 接点まで I から 2√2 とする → ○ 2√2 は I から中心 O まで'])])
