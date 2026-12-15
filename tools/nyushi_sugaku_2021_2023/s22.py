# -*- coding: utf-8 -*-
"""2022 学校選択だけの問題"""
import math
from kit2 import *
from y23z import plane, curve
from y22d import grid

YEL = '#fff59d'
U2, U3, U5 = '大問2', '大問3', '大問5'


def s1(no='⑴'):
    h = head('式の計算', U1 + no, '分数の係数・累乗をふくむ乗除')
    h += mondai(r'\(6xy^2\div\left(-\dfrac{3}{5}xy\right)\div(-2x)^3\) を計算しなさい。（4点）') + answer(m(r'\dfrac{5y}{4x^3}'))
    h += junban([r'累乗を先に：\((-2x)^3=(-2x)\times(-2x)\times(-2x)\)', r'÷ は「逆数をかける」にかえる（\(-\dfrac{3}{5}xy\) の逆数は \(-\dfrac{5}{3xy}\)）', '符号を決めてから、1 本の分数にして約分'])
    s0 = step(1, '累乗を計算する', calc([
        (r'(-2x)^3=(-2x)\times(-2x)\times(-2x)=-8x^3', '− が 3 個 → −、2×2×2＝8'),
    ]))
    s = step(2, 'わり算をかけ算にして約分', calc([
        (r'6xy^2\div\left(-\dfrac{3xy}{5}\right)\div(-8x^3)', ''),
        (r'=6xy^2\times\left(-\dfrac{5}{3xy}\right)\times\left(-\dfrac{1}{8x^3}\right)', '逆数をかける'),
        (r'=+\dfrac{6\times5\times x\times y\times y}{3\times8\times x\times y\times x\times x\times x}', '− が 2 個 → ＋'),
        (r'=\dfrac{\overset{5}{\cancel{30}}\times\cancel{x}\times\cancel{y}\times y}{\underset{4}{\cancel{24}}\times\cancel{x}\times\cancel{y}\times x\times x\times x}', '30 と 24 を 6 で約分。x、y を 1 つずつ消す'),
        (r'=\dfrac{5y}{4x^3}', ''),
    ]))
    return problem([h, s0, s + miss([r'× \((-2x)^3=-6x^3\) → ○ 3 回かけるので \(-8x^3\)', r'× 符号を − にする → ○ 負の数で 2 回わるので ＋'])])


def s2(no='⑵'):
    h = head('平方根', U1 + no, '整数部分と小数部分')
    h += mondai(r'\(\sqrt{11}\) の整数部分を \(a\)，小数部分を \(b\) とするとき，\(a^2-b^2-6b\) の値を求めなさい。（4点）') + answer('7')
    h += kata([r'\(\sqrt{11}\) をはさむ 2 つの整数をさがす：\(\sqrt9<\sqrt{11}<\sqrt{16}\)', r'小数部分＝もとの数−整数部分 → \(b=\sqrt{11}-3\)', '代入して計算する（2 乗は 4 回かけて展開）'])
    st1 = step(1, 'a と b を求める', calc([
        (r'\sqrt9<\sqrt{11}<\sqrt{16}', '9＜11＜16'),
        (r'3<\sqrt{11}<4', 'だから √11＝3.○○…'),
        (r'a=3,\quad b=\sqrt{11}-3', '小数部分は 3 をひいた残り'),
    ]))
    st2 = step(2, 'b² と 6b を計算する', calc([
        (r'b^2=(\sqrt{11}-3)(\sqrt{11}-3)', ''),
        (r'=\sqrt{11}\times\sqrt{11}-3\sqrt{11}-3\sqrt{11}+9', '4回かける'),
        (r'=20-6\sqrt{11}', '11＋9＝20'),
        (r'6b=6\sqrt{11}-18', ''),
    ]))
    st3 = step(3, '代入する', calc([
        (r'a^2-b^2-6b=9-(20-6\sqrt{11})-(6\sqrt{11}-18)', '（ ）をつけて代入'),
        (r'=9-20+6\sqrt{11}-6\sqrt{11}+18', '−（ ）は中の符号を全部かえる'),
        (r'=7', '√11 は消える'),
    ]))
    return problem([h, st1, st2, st3 + miss([r'× \(b=0.316\cdots\) と小数で計算 → ○ \(b=\sqrt{11}-3\) のまま', r'× \(b^2=11-9=2\) → ○ 4回かけると \(-6\sqrt{11}\) が出る'])])


def s3(no='⑶'):
    h = head('2次方程式', U1 + no, '（ ）のかたまりを 1 文字におきかえる')
    h += mondai(r'2次方程式 \(2(x+3)^2-3(x+3)-3=0\) を解きなさい。（4点）') + answer(m(r'x=\dfrac{-9\pm\sqrt{33}}{4}'))
    h += kata([r'\(x+3=X\) とおく → \(2X^2-3X-3=0\)', '解の公式で X を求める', r'\(x=X-3\) にもどす（3 を分母 4 の分数にしてひく）'])
    st1 = step(1, 'おきかえて解の公式', calc([
        (r'2X^2-3X-3=0', 'x＋3＝X とおく（a＝2, b＝−3, c＝−3）'),
        (r'X=\dfrac{-(-3)\pm\sqrt{(-3)^2-4\times2\times(-3)}}{2\times2}', ''),
        (r'=\dfrac{3\pm\sqrt{9+24}}{4}=\dfrac{3\pm\sqrt{33}}{4}', ''),
    ]))
    st2 = step(2, 'x にもどす', calc([
        (r'x+3=\dfrac{3\pm\sqrt{33}}{4}', ''),
        (r'x=\dfrac{3\pm\sqrt{33}}{4}-\dfrac{12}{4}', '3＝\\(\\dfrac{12}{4}\\)'),
        (r'x=\dfrac{-9\pm\sqrt{33}}{4}', '3−12＝−9'),
    ]))
    return problem([h, st1, st2 + miss([r'× X の答えで終わる → ○ 最後に x＝X−3 にもどす', r'× \(\dfrac{3\pm\sqrt{33}}{4}-3=\dfrac{\pm\sqrt{33}}{4}\) → ○ 3 を \(\dfrac{12}{4}\) にしてひく'])])


def fig8():
    s = ''
    x0, x1, y = 20, 300, 40
    xm = x0 + (x1 - x0) * 825 / 1500
    s += line((x0, y), (xm, y), BLU, 5) + line((xm, y), (x1, y), RED, 5)
    s += L((x0, y), '家', 0, -12, 13, '#000', 'bold') + L((x1, y), '公園', 0, -12, 13, '#000', 'bold')
    s += L(((x0 + xm) / 2, y), '歩く：分速 50m で x 分', 0, 20, 12, BLU, 'bold') + L(((xm + x1) / 2, y), '走る：分速 90m で (24−x) 分', 0, 20, 12, RED, 'bold')
    s += dim((x0, y + 40), (x1, y + 40), '1500 m（24 分）', 0, '#333', 12, ext=False)
    return svg(320, 95, s)


def s8(no='⑻'):
    h = head('1次方程式', U1 + no, '速さ：道のりの合計で式をつくる')
    h += mondai('Aさんは，午後1時ちょうどに家を出発して1500m離れた公園に向かいました。はじめは毎分50mの速さで歩いていましたが，途中から毎分90mの速さで走ったところ，午後1時24分ちょうどに公園に着きました。このとき，Aさんが走り始めた時刻を求めなさい。（5点）') + answer('午後1時16分30秒')
    h += kata(['歩いた時間を x 分とすると、走った時間は (24−x) 分', '道のり＝速さ×時間 で、歩いた道のり＋走った道のり＝1500', 'x 分後に走り始めたので、時刻は 午後 1 時 x 分'])
    st1 = step(1, '図にして式をつくる', fig8() + calc([(r'50x+90(24-x)=1500', '歩いた道のり＋走った道のり')]))
    st2 = step(2, '解く', calc([
        (r'50x+2160-90x=1500', '90×24＝2160、90×(−x)＝−90x'),
        (r'-40x=1500-2160', ''),
        (r'-40x=-660', ''),
        (r'x=\dfrac{-660}{-40}=\dfrac{33}{2}=16.5', ''),
    ]) + '<p>16.5 分＝16 分＋0.5 分＝<b>16 分 30 秒</b>（0.5 分＝30 秒）→ 午後 1 時 16 分 30 秒。</p>')
    return problem([h, st1, st2 + miss(['× 16.5 分を「16 分 50 秒」とする → ○ 0.5 分は 60 秒の半分で 30 秒', '× 走った時間を x とおいたのに、答えを 午後 1 時 x 分にする → ○ 何を x にしたか確かめる'])])


def fig9(stage):
    a, b, c = 2, -2, -1.6
    d = a + c
    s, P = plane(150, 120, 34, (-3.8, 3.8), (-3.2, 3.3))
    s += curve(P, lambda x: a * x * x, -1.25, 1.25, 0.02)
    s += curve(P, lambda x: b / x, 0.62, 3.6, 0.02) + curve(P, lambda x: b / x, -3.6, -0.62, 0.02)
    s += line(P(-1.9, c * -1.9 + d), P(2.6, c * 2.6 + d), BLU, 1.8)
    Pp = P(-1, 2)
    s += line(Pp, P(-1, 0), '#888', 1, '3,3') + L(P(-1, 0), '−1', -4, 13, 12)
    s += dot(Pp, 4) + L(Pp, 'P', -12, -4, 14, '#000', 'bold')
    if stage:
        s += line(Pp, P(0, 2), '#888', 1, '3,3') + L(P(0, 2), 'a', 12, 0, 14, RED, 'bold')
        s += dot(P(0, d), 4, BLU) + L(P(0, d), 'd', 12, -4, 14, BLU, 'bold')
        s += L(P(1.5, 1.6 * 1.5 * -1 + d), 'c＜0', 22, 0, 12, BLU, 'bold')
    s += L(P(1.2, 2.9), '①', 10, 0, 13) + L(P(2.5, -0.8), '②', 0, 14, 13) + L(P(-1.9, 3.1), 'ℓ', 0, 0, 13, BLU)
    return svg(290, 240, s)


def s9(no='⑼'):
    h = head('関数', U1 + no, '交点 P の y 座標で a, b, d をつなぐ')
    h += mondai(r'右の図において，曲線①は関数 \(y=ax^2\) のグラフで，曲線②は関数 \(y=\dfrac{b}{x}\) のグラフ，直線ℓは一次関数 \(y=cx+d\) のグラフです。曲線①，②と直線ℓが，\(x\) 座標が −1 である点 P で右の図のように交わっているとき，\(a,\ b,\ c,\ d\) の大小関係を小さい順に不等号を使って表しなさい。（5点）', fig9(0), 56) + answer(m('b<c<d<a'))
    h += kata(['P(−1, ?) の y 座標を 3 つの式で表す → 全部等しい', 'グラフの形から符号を決める（①は上に開く → a＞0、ℓ は右下がり → c＜0、切片 d＞0）', 'P の y 座標の式どうしを比べて大小を決める'])
    st1 = step(1, 'P の y 座標を 3 通りで表す', calc([
        (r'y=a\times(-1)^2=a', '①に x＝−1'),
        (r'y=\dfrac{b}{-1}=-b', '②に x＝−1'),
        (r'y=c\times(-1)+d=-c+d', 'ℓ に x＝−1'),
        (r'a=-b=-c+d', '同じ点 P の y 座標'),
    ]), fig9(1), 56)
    st2 = step(2, '符号と大小を決める', calc([
        (r'a>0,\ c<0,\ d>0', 'グラフの形（ℓ は y 軸と O より上で交わる）'),
        (r'b=-a<0', ''),
        (r'd=a+c<a', 'c は負なので、a に c をたすと小さくなる'),
        (r'c=d-a>-a=b', 'd は正なので、−a に d をたすと大きくなる'),
    ]) + '<p>まとめると　\\(b<c<0<d<a\\)　→　<b class="r">\\(b<c<d<a\\)</b></p>')
    return problem([h, st1, st2 + miss(['× b と c の大小をグラフの見た目だけで決める → ○ c＝d−a、b＝−a を比べる', '× d を負にする → ○ ℓ は y 軸と O より上で交わっている'])])


# ---------- 2⑴ AC：AB＝1：√2 の作図 ----------
WA, WB = (40, 170), (260, 170)
WM = cen(WA, WB)
WR = (WB[0] - WA[0]) / 2


def fig21(stage):
    A, B, M = WA, WB, WM
    D = (M[0], M[1] - WR)
    AD = math.hypot(D[0] - A[0], D[1] - A[1])
    C = (A[0] + AD, A[1])
    s = line(A, B)
    if stage >= 1:
        rr = 150
        X = circ_inter(A, rr, B, rr)
        up = X[0] if X[0][1] < X[1][1] else X[1]
        dn = X[1] if X[0][1] < X[1][1] else X[0]
        s += arc_around(A, rr, up, 10, BLU) + arc_around(B, rr, up, 10, ORG) + arc_around(A, rr, dn, 8, BLU) + arc_around(B, rr, dn, 8, ORG)
        s += line((M[0], up[1] - 6), (M[0], dn[1] + 6), GRN, 1.6) + dot(M, 3.5, GRN) + L(M, 'M', 10, 14, 13, GRN, 'bold')
    if stage >= 2:
        s += arcpath(M, WR, 60, 120, PURPLE, 1.8) + dot(D, 4, PURPLE) + L(D, 'D', 12, -6, 14, PURPLE, 'bold')
    if stage >= 3:
        s += poly([A, D, B], '#fff59d', '#555', 1.2, 0.4) + rightmark(D, A, B, 9, '#555')
        s += arcpath(A, AD, -2, 48, RED, 2) + dot(C, 5, RED) + L(C, 'C', 4, 16, 15, RED, 'bold')
    if stage == 4:
        s += L(cen(A, D), '1', -10, -6, 14, RED, 'bold') + L(cen(D, B), '1', 10, -6, 14) + L(M, '√2', 50, 16, 14, BLU, 'bold')
    s += dot(A, 3.5) + dot(B, 3.5) + L(A, 'A', -10, 4) + L(B, 'B', 10, 4)
    return svg(300, 260, '<g transform="translate(0,30)">%s</g>' % s)


def s21(no='⑴', unit=U2):
    h = head('作図', unit + no, '直角二等辺三角形 1：1：√2 を使う')
    h += mondai('下の図の線分AB上に点Cをとるとき，AC：AB＝1：√2 となる点Cをコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（6点）') + answer('AB を斜辺とする直角二等辺三角形 ADB をつくり、AC＝AD となる点 C')
    h += kata(['直角二等辺三角形の辺の比は 1：1：√2（斜辺が √2）', 'AB を斜辺とする直角二等辺三角形 ADB をつくれば AD：AB＝1：√2', 'A を中心に半径 AD の円をかき、AB との交点が C'])
    st1 = step(1, 'AB の垂直二等分線をひく', '<p>A、B を中心に同じ半径の弧をかき、2 つの交点を結ぶ（緑）。AB との交点が中点 M。</p>', fig21(1), 60)
    st2 = step(2, 'M を中心に半径 MA の円をかき、D をとる', '<p>垂直二等分線との交点が D。MA＝MB＝MD なので ∠ADB＝90°、AD＝BD → △ADB は直角二等辺三角形。</p>', fig21(2), 60)
    st3 = step(3, 'A を中心に半径 AD の弧をかき、C をとる', '<p>AB との交点が <b class="r">C</b>。AC＝AD なので AC：AB＝AD：AB＝1：√2。</p>', fig21(4), 60)
    return problem([h, st1, st2, st3 + miss(['× AC：AB を 1：2 にする（中点 M を C にする） → ○ √2 なので直角二等辺三角形を使う', '× 作図の線を消す → ○ 消さない'])], nocol=True)


# ---------- 2⑵ 放物線とたこ形 ----------
def fig22(stage):
    a = math.sqrt(3) / 9
    s, P = plane(110, 225, 22, (-4.4, 8), (-0.5, 9.0))
    s += curve(P, lambda x: a * x * x, -4.2, 7.0, 0.05)
    A, B, C, D = P(-3, 9 * a), P(3, 9 * a), P(6, 36 * a), P(0, 36 * a)
    E = cen(A, C)
    if stage:
        s += poly([A, B, C, D], '#fff59d', 'none', 0, 0.5)
    s += line(A, C) + line(B, D) + line(D, C, '#000', 1.2)
    if stage:
        s += line(A, B, '#555', 1.2) + line(A, D, '#555', 1.2) + line(B, C, '#555', 1.2)
        s += tick(A, E, 1, RED) + tick(E, C, 1, RED) + rightmark(E, C, D, 8, RED)
        s += tick(B, A, 2, BLU) + tick(B, C, 2, BLU) + tick(D, A, 3, GRN) + tick(D, C, 3, GRN)
    s += L(A, 'A', -10, 4) + L(B, 'B', 4, 14) + L(C, 'C', 10, -4) + L(D, 'D', -10, -6) + L(E, 'E', -2, -10)
    return svg(300, 250, s)


def s22(no='⑵', unit=U2):
    h = head(r'関数 \(y=ax^2\)', unit + no, '垂直二等分線 → たこ形（BA＝BC、DA＝DC）')
    h += mondai(r'右の図において，曲線は関数 \(y=ax^2\)（\(a>0\)）のグラフで，曲線上に \(x\) 座標が −3，3 である 2 点 A，B をとります。また，曲線上に \(x\) 座標が 3 より大きい点 C をとり，C と \(y\) 座標が等しい \(y\) 軸上の点を D とします。線分 AC と線分 BD との交点を E とすると，AE＝EC で，AC⊥BD となりました。このとき，\(a\) の値を求めなさい。（6点）', fig22(0), 56) + answer(m(r'a=\dfrac{\sqrt3}{9}'))
    h += kata(['AE＝EC、AC⊥BD → 直線 BD は AC の垂直二等分線', '垂直二等分線上の点は A、C から等しい距離 → BA＝BC、DA＝DC（たこ形）', 'C の x 座標を c、高さの差を h として、三平方で式を 2 本つくる'])
    st1 = step(1, '等しい辺を見つける', '<p>BD は AC の垂直二等分線なので、その上の B、D は A と C から等しい距離。</p>' + calc([
        (r'BA=BC,\quad DA=DC', ''),
        (r'BA=3-(-3)=6,\quad DC=c', 'C(c, ac²)、D は y 軸上'),
    ]), fig22(1), 58)
    st2 = step(2, '三平方で式をつくる（h＝C と A の高さの差）', '<p>A、B の y 座標は 9a、C、D は ac²。h＝ac²−9a とする。</p>' + calc([
        (r'DA^2=3^2+h^2=c^2', 'DA＝DC（底辺 3、高さ h）'),
        (r'BC^2=(c-3)^2+h^2=6^2', 'BC＝BA（底辺 c−3、高さ h）'),
    ]))
    st3 = step(3, 'ひいて h² を消し、c を求める', calc([
        (r'9-(c-3)^2=c^2-36', '上の式から下の式をひく'),
        (r'9-(c^2-3c-3c+9)=c^2-36', '(c−3)² は 4回かけて展開'),
        (r'-c^2+6c=c^2-36', ''),
        (r'2c^2-6c-36=0', ''),
        (r'c^2-3c-18=0', '両辺を 2 でわる'),
        (r'(c+3)(c-6)=0', 'かけて −18、たして −3 → 3 と −6'),
        (r'c=6', 'c＞3 だから'),
    ]))
    st4 = step(4, 'h と a を求める', calc([
        (r'h^2=c^2-9=36-9=27', ''),
        (r'h=3\sqrt3', '27＝3×3×3（はしご算）、h＞0'),
        (r'h=a\times6^2-9a=27a', 'h＝ac²−9a に c＝6'),
        (r'27a=3\sqrt3', ''),
        (r'a=\dfrac{3\sqrt3}{27}=\dfrac{\sqrt3}{9}', '3 で約分'),
    ]) + rladder(27, note=False))
    return problem([h, st1, st2, st3, st4 + miss(['× E を AC と BD の中点の両方とする → ○ わかっているのは AE＝EC だけ', '× c＝−3 も答えにする → ○ C の x 座標は 3 より大きい'])])


# ---------- 3⑴ ∠APB＝90° ----------
def s31(no='⑴', unit=U3):
    import y22d as D
    h = head('確率', unit + no, '∠APB＝90° → AB を直径とする円の上')
    h += mondai(D.SETTEI.split('<br><b>【E')[0] + '<br><b>【Hさんがつくった問題】</b>　∠APB＝90° になる確率を求めなさい。<br>【Hさんがつくった問題】について，∠APB＝90° になる確率を求めなさい。（5点）') + answer(m(r'\dfrac{1}{6}'))
    h += koushiki('直径と円周角', '<p>直径に対する円周角は 90°。だから ∠APB＝90° になる P は、<b>AB を直径とする円の上</b>にある（A、B は除く）。</p>')
    h += kata(['AB の中点 M(3, 3) が円の中心', '半径の 2 乗＝MA²＝1²＋2²＝5', '格子点で MP²＝5 → M から「横 1・たて 2」か「横 2・たて 1」の点'])
    cand = {(4, 1): RED, (2, 5): RED, (5, 4): RED, (5, 2): RED, (1, 4): RED, (1, 2): RED}
    k = 28
    st1 = step(1, '円の中心と半径', calc([
        (r'M\left(\dfrac{2+4}{2},\ \dfrac{1+5}{2}\right)=(3,\ 3)', 'AB の中点'),
        (r'MA^2=1^2+2^2=5', '底辺² ＋ 高さ² ＝ 斜辺²'),
    ]))
    g = grid(hl=cand)
    circ = '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="1.8"/>' % (30 + 3 * k, 200 - 3 * k, k * math.sqrt(5), BLU)
    g = g.replace('</svg>', circ + '<circle cx="%.1f" cy="%.1f" r="3.5" fill="%s"/></svg>' % (30 + 3 * k, 200 - 3 * k, BLU))
    st2 = step(2, '円の上の格子点をさがす', '<p>M から「横に ±1、たてに ±2」「横に ±2、たてに ±1」進んだ 8 点が円の上。そのうち A(2, 1)、B(4, 5) は三角形にならないので除く。</p>'
               '<p>(4, 1)，(2, 5)，(5, 4)，(5, 2)，(1, 4)，(1, 2) の <b class="r">6 通り</b></p>', g, 52)
    st3 = step(3, '確率', calc([(r'\dfrac{6}{36}=\dfrac{1}{6}', '目の出方は全部で 36 通り')]))
    return problem([h, st1, st2, st3 + miss(['× A、B もふくめて 8 通りにする → ○ P が A や B と重なると角ができない', '× AB の真上・真下の点だけをさがす → ○ 円の上の点を全部'])])


def s32(no='⑵', unit=U3):
    import y22d as D
    h = head('確率', unit + no, '三角形にならない点 P（直線 AB 上）')
    h += mondai('会話文の　ア　にあてはまる直線の式を求めなさい。また，　イ　にあてはまる数を求めなさい。<br>Rさん「点Pが直線　ア　上にあるときは三角形にならないから，三角形になる場合は全部で　イ　通りになるね。」（6点）') + answer(m('y=2x-3') + '　イ 33')
    st1 = step(1, 'ア：直線 AB の式', calc([
        (r'\text{傾き}=\dfrac{5-1}{4-2}=2', ''),
        (r'1=2\times2+b,\quad b=-3', 'A(2, 1) を代入'),
        (r'y=2x-3', ''),
    ]))
    tb = ('<table class="grid" style="font-size:12pt;text-align:center"><tr><th>s</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr>'
          '<tr><th>t＝2s−3</th><td class="gr">−1 ×</td><td class="y">1 ○</td><td class="y">3 ○</td><td class="y">5 ○</td><td class="gr">7 ×</td><td class="gr">9 ×</td></tr></table>')
    st2 = step(2, 'イ：直線上の点をのぞく', tb + calc([(r'36-3=33', '(2, 1)、(3, 3)、(4, 5) の 3 個をのぞく')]),
               D.grid(hl={(2, 1): RED, (3, 3): RED, (4, 5): RED}, lines=[(lambda x: 2 * x - 3, BLU, None, 'y＝2x−3')]), 50)
    return problem([h, st1, st2 + miss(['× イ を 34（A、B だけのぞく）→ ○ (3, 3) も直線上', r'× 直線の傾きを \(\dfrac{1}{2}\) にする → ○ 分子が y の増加量'])])


# ---------- 大問5 球を切った立体 ----------
def qsphere(stage):
    """立体 V（半球の 1/4）の見取図"""
    O = (150, 80)
    R = 100
    s = ''
    B = (O[0] - R * 0.92, O[1] + 18)
    A = (O[0] + R * 0.55, O[1] - 38)
    C = (O[0], O[1] + R)
    s += '<path d="M%.1f %.1f Q %.1f %.1f %.1f %.1f" fill="none" stroke="#000" stroke-width="1.6"/>' % (*B, B[0] + 40, A[1] - 30, *A)
    s += '<path d="M%.1f %.1f Q %.1f %.1f %.1f %.1f" fill="none" stroke="#000" stroke-width="1.6"/>' % (*B, B[0] + 5, C[1], *C)
    s += '<path d="M%.1f %.1f Q %.1f %.1f %.1f %.1f" fill="none" stroke="#000" stroke-width="1.6"/>' % (*A, A[0] + 25, C[1] - 30, *C)
    s += line(O, A, '#000', 1.6) + line(O, B, '#000', 1.6) + line(O, C, '#000', 1.6)
    s += rightmark(O, A, C, 9) + rightmark(O, B, C, 9) + rightmark(O, A, B, 9)
    if stage == 1:
        D = (O[0] - R * 0.62, O[1] + R * 0.66)
        s += poly([O, B, D, C], '#bbdefb', '#1f6fb5', 1.4, 0.5) + line(A, D, RED, 1.4, '4,3') + line(A, B, RED, 1.4) + line(A, C, RED, 1.4)
        s += dot(D, 3.5) + L(D, 'D', -12, 6)
    s += dim(O, C, 'r', 12, BLU, 13, side=-1)
    s += L(O, 'O', 10, -6) + L(A, 'A', 10, -4) + L(B, 'B', -10, 0) + L(C, 'C', 0, 14)
    return svg(280, 200, s)


def s51(no='⑴', unit=U5):
    h = head('空間図形', unit + no, '球の体積：立体 V は球の何分の 1？')
    h += mondai('Tさんは，カットされた状態で販売されているスイカを見たときに，そのひとつひとつは平面で切られた多面体であることに気づきました。<br>下の図1は中心O，半径 r cm の球を，Oを通る平面で切った半球で，切り口の円の円周上に∠AOB＝90°となるように2点A，Bをとります。また，∠AOC＝∠BOC＝90°となる半球の表面上の点をCとし，半球を点A，O，Cを通る平面と点B，O，Cを通る平面の2つの平面で切ります。図2は，半球をこの2つの平面で切ったあとにできる立体のうち，点A，B，Cを含むもので，この立体をVとします。<br>立体Vの体積を求めなさい。（4点）', qsphere(0), 56) + answer(m(r'\dfrac{\pi r^3}{6}') + ' cm³')
    h += koushiki('球の体積', '<p>\\(V=\\dfrac{4}{3}\\pi r^3\\)　（身の上に心配ある参上）</p>')
    st1 = step(1, 'V は球のどれだけか', '<p>半球（球の \\(\\dfrac{1}{2}\\)）を、∠AOB＝90° で切ると、そのまた \\(\\dfrac{90}{360}=\\dfrac{1}{4}\\)。</p>' + calc([
        (r'\dfrac{1}{2}\times\dfrac{1}{4}=\dfrac{1}{8}', '球の 8 分の 1'),
        (r'\dfrac{4}{3}\pi r^3\times\dfrac{1}{8}=\dfrac{4\pi r^3}{24}=\dfrac{\pi r^3}{6}', '4 で約分'),
    ]))
    return problem([h, st1 + miss([r'× 半球の体積 \(\dfrac{2}{3}\pi r^3\) で終わる → ○ さらに 4 分の 1', r'× \(\dfrac{4}{3}\pi r^2\) → ○ 体積は r³'])])


def topview52(stage):
    O = (40, 170)
    R = 140
    B = (O[0], O[1] - R)
    C = (O[0] + R, O[1])
    D = P2(O, R, 45)
    s = '<path d="M%.1f %.1f L%.1f %.1f A%d %d 0 0 1 %.1f %.1f Z" fill="#bbdefb" fill-opacity="0.35" stroke="#000" stroke-width="1.6"/>' % (*O, *B, R, R, *C)
    s += poly([O, B, D, C], '#fff59d', '#000', 1.8, 0.8) + line(O, D, '#555', 1.4)
    H1 = (O[0], D[1])
    H2 = (D[0], O[1])
    s += line(D, H1, RED, 1.6, '4,3') + line(D, H2, RED, 1.6, '4,3') + rightmark(H1, O, D, 8, RED) + rightmark(H2, O, D, 8, RED)
    s += dim(O, B, 'r', 14, BLU, 13, side=1, away=C) + dim(O, C, 'r', 14, BLU, 13, away=B)
    s += sfrac((cen(D, H1)[0], cen(D, H1)[1] - 16), '√2', '2', 12, RED, post='r') + sfrac((cen(D, H2)[0] + 26, cen(D, H2)[1]), '√2', '2', 12, RED, post='r')
    s += angmark(O, D, C, 26, GRN, 1.4, label='45°', lsize=12, lcolor=GRN, ldist=40)
    s += L(O, 'O', -10, 10) + L(B, 'B', -10, 0) + L(C, 'C', 4, 14) + L(D, 'D', 8, -6)
    return svg(220, 200, s)


def s52(no='⑵', unit=U5):
    h = head('空間図形', unit + no, '四角錐 A−OBDC：底面は平面図で考える')
    h += mondai('図2において，おうぎ形OBCの \\(\\overset{\\frown}{BC}\\) の長さを二等分する点Dを，図3のようにとります。このとき，5つの点A，B，C，D，Oを頂点とする四角錐の体積を，途中の説明も書いて求めなさい。（7点）', qsphere(1), 56) + answer(m(r'\dfrac{\sqrt2}{6}r^3') + ' cm³')
    h += kata(['OA は平面 OBC に垂直 → 底面 OBDC、高さ OA＝r の四角錐', '底面 OBDC を真上から見た平面図にして、△OBD＋△ODC に分ける', '∠BOD＝∠DOC＝45° → D から OB、OC に垂線をひくと直角二等辺三角形（1：1：√2）'])
    st1 = step(1, '底面を平面図にして高さを求める', '<p>D から OC に垂線をひくと、斜辺 OD＝r の直角二等辺三角形。</p>' + calc([
        (r'\text{高さ}=r\times\dfrac{1}{\sqrt2}=\dfrac{\sqrt2}{2}r', '1：√2＝高さ：r'),
    ]), topview52(0), 58)
    st2 = step(2, '底面積', calc([
        (r'\triangle ODC=\dfrac{1}{2}\times r\times\dfrac{\sqrt2}{2}r=\dfrac{\sqrt2}{4}r^2', '底辺 OC＝r'),
        (r'OBDC=\dfrac{\sqrt2}{4}r^2\times2=\dfrac{\sqrt2}{2}r^2', '△OBD も同じ面積'),
    ]))
    st3 = step(3, '体積', calc([
        (r'\dfrac{1}{3}\times\dfrac{\sqrt2}{2}r^2\times r=\dfrac{\sqrt2}{6}r^3', '錐の体積＝底面積×高さ×\\(\\dfrac{1}{3}\\)'),
    ]))
    an = toan(['OA⊥OB、OA⊥OC より OA は平面 OBC に垂直なので、四角錐の底面は四角形 OBDC、高さは OA＝r', r'∠BOD＝∠DOC＝45° より、D から OC にひいた垂線の長さは \(\dfrac{\sqrt2}{2}r\)',
               r'四角形 OBDC＝△OBD＋△ODC＝\(\left(\dfrac{1}{2}\times r\times\dfrac{\sqrt2}{2}r\right)\times2=\dfrac{\sqrt2}{2}r^2\)', r'体積は \(\dfrac{1}{3}\times\dfrac{\sqrt2}{2}r^2\times r=\dfrac{\sqrt2}{6}r^3\)（cm³）'])
    return problem([h, st1, st2, st3 + an + miss(['× 底面をおうぎ形 OBC にする → ○ D は弧の上の 1 点。底面は四角形 OBDC', r'× \(\dfrac{1}{3}\) をかけ忘れる → ○ 錐の体積'])])


def side53():
    """平面 OAC で見た図：O 左上、A 右、C 下。F は ∠AOF＝30°"""
    k = 120
    O = (40, 40)
    A = (O[0] + k, O[1])
    C = (O[0], O[1] + k)
    F = P2(O, k, -30)
    H = (F[0], O[1])
    X = (O[0] + k * math.sqrt(3), O[1])
    s = '<path d="M%.1f %.1f A%d %d 0 0 1 %.1f %.1f" fill="none" stroke="#000" stroke-width="1.6"/>' % (*A, k, k, *C)
    s += line(O, A) + line(O, C) + line(O, F, '#888', 1.2)
    s += line(A, (X[0] + 10, X[1]), '#888', 1.2, '4,3') + line(F, X, ORG, 1.6, '4,3') + line(C, F, ORG, 2)
    s += line(F, H, RED, 1.8) + rightmark(H, O, F, 7, RED)
    s += angmark(O, F, A, 30, GRN, 1.3, label='30°', lsize=11, lcolor=GRN, ldist=44)
    s += dim(O, H, '', 12, BLU, 11, side=1, away=F) + sfrac((cen(O, H)[0], O[1] - 22), '√3', '2', 11, BLU, post='r') + sfrac((cen(F, H)[0] + 16, cen(F, H)[1]), 'r', '2', 12, RED)
    s += tick(C, F, 1, ORG) + tick(F, X, 1, ORG)
    s += L(O, 'O', -10, -4) + L(A, 'A', 2, -10) + L(C, 'C', -10, 6) + L(F, 'F', 6, 12) + L(H, 'H', 0, -10, 13, RED, 'bold') + L(X, 'X', 6, -10, 13, ORG, 'bold')
    s += dim(O, X, '√3 r', 34, ORG, 12, side=1, away=C)
    return svg(270, 190, '<g transform="translate(0,20)">%s</g>' % s)


def front53():
    """OA の方向から見た図：三角形 OCE（∠COE＝30°）"""
    k = 130
    O = (60, 20)
    C = (O[0], O[1] + k)
    E = P2(O, k, -60)
    s = poly([O, C, E], '#ffe0b2', '#000', 1.6, 0.6)
    Hh = (O[0], E[1])
    s += line(E, Hh, RED, 1.6, '4,3') + rightmark(Hh, O, E, 7, RED)
    s += angmark(O, C, E, 30, GRN, 1.3, label='30°', lsize=11, lcolor=GRN, ldist=42)
    s += dim(O, C, 'r', 14, BLU, 12, side=1, away=E) + sfrac((cen(E, Hh)[0], cen(E, Hh)[1] - 14), 'r', '2', 12, RED)
    s += L(O, 'O', -6, -8) + L(C, 'C', -10, 8) + L(E, 'E', 10, 4)
    return svg(170, 175, s)


def s53(no='⑶', unit=U5):
    h = head('空間図形', unit + no, '五面体＝三角錐台＋三角錐')
    h += mondai('図2において，おうぎ形OBCの \\(\\overset{\\frown}{BC}\\) 上に∠COE＝30°となる点Eをとり，点Eと線分OAを通る平面で立体Vを切ると，点Cを含む立体は図4のようになりました。図4のように，おうぎ形OACの \\(\\overset{\\frown}{AC}\\) を1：2に分ける点をF，おうぎ形OAEの \\(\\overset{\\frown}{AE}\\) を1：2に分ける点をGとするとき，6つの点A，C，E，F，G，Oを頂点とする五面体の体積を求めなさい。（6点）') + answer(m(r'\dfrac{3\sqrt3+1}{48}r^3') + ' cm³')
    h += kata(['弧 AC を 1：2 → ∠AOF＝30°（90° を 3 等分した 1 つ分）。G も ∠AOG＝30°', 'F、G から OA に垂線 → 足 H は同じ点。平面 HFG で 2 つに分ける', '下：三角錐台 OCE−HFG（大きい三角錐 X−OCE から小さい X−HFG をひく）、上：三角錐 A−HFG'])
    st1 = step(1, '平面 OAC の図で長さを出す', '<p>△OHF は 30°・60°・90° の直角三角形（1：2：√3）。CF をのばすと OA の延長と X で交わる。</p>' + calc([
        (r'HF=\dfrac{r}{2},\quad OH=\dfrac{\sqrt3}{2}r', 'OF＝r が斜辺'),
        (r'OX=\sqrt3\,r', 'HF は OC の半分 → F は CX の中点、H は OX の中点'),
        (r'AH=r-\dfrac{\sqrt3}{2}r=\dfrac{2-\sqrt3}{2}r', ''),
    ]), side53(), 66)
    st2 = step(2, '底面 △OCE の面積', calc([
        (r'\triangle OCE=\dfrac{1}{2}\times r\times\dfrac{r}{2}=\dfrac{r^2}{4}', r'E から OC への高さは \(\dfrac{r}{2}\)（30° の直角三角形）'),
        (r'\triangle HFG=\dfrac{r^2}{4}\times\left(\dfrac{1}{2}\right)^2=\dfrac{r^2}{16}', '相似比 1：2 → 面積比 1：4'),
    ]), front53(), 44)
    st3 = step(3, '下の三角錐台 OCE−HFG', calc([
        (r'X\!-\!OCE=\dfrac{1}{3}\times\dfrac{r^2}{4}\times\sqrt3\,r=\dfrac{\sqrt3}{12}r^3', '高さ OX＝√3 r'),
        (r'X\!-\!HFG=\dfrac{\sqrt3}{12}r^3\times\left(\dfrac{1}{2}\right)^3=\dfrac{\sqrt3}{96}r^3', '相似比 1：2 → 体積比 1：8'),
        (r'\dfrac{8\sqrt3}{96}r^3-\dfrac{\sqrt3}{96}r^3=\dfrac{7\sqrt3}{96}r^3', '分母を 96 にそろえてひく'),
    ]))
    st4 = step(4, '上の三角錐 A−HFG とあわせる', calc([
        (r'\dfrac{1}{3}\times\dfrac{r^2}{16}\times\dfrac{2-\sqrt3}{2}r=\dfrac{2-\sqrt3}{96}r^3', '高さ AH'),
        (r'\dfrac{7\sqrt3}{96}r^3+\dfrac{2-\sqrt3}{96}r^3=\dfrac{6\sqrt3+2}{96}r^3', ''),
        (r'=\dfrac{3\sqrt3+1}{48}r^3', '2 で約分'),
    ]))
    return problem([h, st1, st2, st3, st4 + miss([r'× 五面体を「おうぎ形の立体の \(\dfrac{1}{3}\)」と考える → ○ F、G で平らに切っているので、錐の形に分けて計算', r'× X−HFG を \(\dfrac{1}{2}\) 倍 → ○ 体積比は相似比の 3 乗（\(\dfrac{1}{8}\)）'])])
