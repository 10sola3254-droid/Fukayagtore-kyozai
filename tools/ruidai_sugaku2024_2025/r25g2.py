# -*- coding: utf-8 -*-
"""2025 学力検査 大問2 の類題（本番：⑴ 円の接線の作図　⑵ 平行四辺形であることの証明（中点連結定理））"""
from common import *   # noqa
import kit
from kit import L, P2

U = '大問2'
T = '2025 数学（学力検査）類題プリント　大問2'


def perp_at(A, Odir, d=34, r2=52, stage=4, col=(GRN, BLU, ORG, RED), ext=(0.15, 1.9), O=None):
    """点 A を通り、直線 O−A に垂直な直線の作図。stage 1=直線OA 2=Aを中心の円 3=2点からの弧 4=垂線"""
    s = ''
    R = math.hypot(A[0] - Odir[0], A[1] - Odir[1])
    X = lerp(A, Odir, d / R)
    Y = lerp(A, Odir, -d / R)
    if stage >= 1:
        s += line(lerp(Odir, A, -ext[0]), lerp(Odir, A, ext[1]), col[0], 1.4)
    if stage >= 2:
        s += arc_around(A, d, X, 25, col[1]) + arc_around(A, d, Y, 25, col[1]) + dot(X, 3, col[1]) + dot(Y, 3, col[1])
    Q1, Q2 = circ_inter(X, r2, Y, r2)
    if stage >= 3:
        for Q in (Q1, Q2):
            s += arc_around(X, r2, Q, 14, col[2]) + arc_around(Y, r2, Q, 14, col[2]) + dot(Q, 3, col[2])
    if stage >= 4:
        s += line(lerp(Q1, Q2, -0.9), lerp(Q1, Q2, 1.9), col[3], 2.4)
    return s, (Q1, Q2)


# ---------- A ----------
def fig_a1(stage=0):
    P = (150, 120)
    s = line((20, 120), (290, 120)) + dot(P, 4) + L(P, 'P', 0, 18) + L((285, 120), 'ℓ', 0, -8)
    if stage:
        X, Y = (110, 120), (190, 120)
        s += arc_around(P, 40, X, 25, BLU) + arc_around(P, 40, Y, 25, BLU) + dot(X, 3, BLU) + dot(Y, 3, BLU)
        Q1, Q2 = circ_inter(X, 62, Y, 62)
        s += arc_around(X, 62, Q1, 14, ORG) + arc_around(Y, 62, Q1, 14, ORG) + dot(Q1, 3, ORG)
        s += line((150, 10), (150, 120), RED, 2.4) + rightmark(P, (150, 60), (200, 120), 8, RED)
    return svg(310, 140, s)


OB = (120, 120)
RB = 72


def fig_a2(stage=0):
    B = P2(OB, RB, 150)
    s = circle(OB, RB) + dot(OB, 3) + L(OB, 'O', 10, -6) + dot(B, 4) + L(B, 'B', -8, -10)
    if stage:
        t, _ = perp_at(B, OB, 30, 46, 4)
        s += t + rightmark(B, OB, P2(B, 30, 60), 8, RED)
    return svg(300, 250, s)


# ---------- B：2本の接線の交点 ----------
O2 = (150, 150)
R2_ = 70
A2 = P2(O2, R2_, 100)
B2 = P2(O2, R2_, 10)


def tan_meet():
    # A, B での接線の交点
    da = (-(A2[1] - O2[1]), A2[0] - O2[0])
    db = (-(B2[1] - O2[1]), B2[0] - O2[0])
    return kit.inter(A2, (A2[0] + da[0], A2[1] + da[1]), B2, (B2[0] + db[0], B2[1] + db[1]))


def fig_b1(stage=0):
    s = circle(O2, R2_) + dot(O2, 3) + L(O2, 'O', -10, 14) + dot(A2, 4) + L(A2, 'A', -12, -6) + dot(B2, 4) + L(B2, 'B', 4, 18)
    if stage >= 1:
        t, _ = perp_at(A2, O2, 28, 44, 4, ext=(0.1, 1.75))
        s += t
    if stage >= 2:
        t, _ = perp_at(B2, O2, 28, 44, 4, ext=(0.1, 1.75))
        s += t
        s += rightmark(A2, O2, tan_meet(), 8, RED) + rightmark(B2, O2, tan_meet(), 8, RED)
        P = tan_meet()
        s += dot(P, 5, RED) + L(P, 'P', 12, -6, 16, RED, 'bold')
    return svg(330, 300, s)


# ---------- ⑵ 図 ----------
QA, QB, QC = (110, 25), (25, 185), (255, 185)
QD = lerp(QB, QC, 1 / 3)
QE = lerp(QA, QC, 0.5)
QF = lerp(QA, QD, 0.5)


def fig_b2(stage=0):
    A, B, C, D, E, F = QA, QB, QC, QD, QE, QF
    s = ''
    if stage == 1:
        s += poly([A, D, C], '#fff59d', 'none', 0, 0.8)
    if stage == 2:
        s += poly([B, D, E, F], '#bbdefb', 'none', 0, 0.8)
    s += poly([A, B, C]) + line(A, D) + line(F, E) + line(D, E) + line(B, F)
    if stage >= 1:
        s += tick(A, E, 1, RED) + tick(E, C, 1, RED) + tick(A, F, 2, BLU) + tick(F, D, 2, BLU)
        s += line(F, E, RED, 2.8) + line(D, C, ORG, 2.8)
    if stage >= 2:
        s += line(B, D, RED, 2.8)
        s += L(lerp(B, D, 0.5), '1', 0, 16, 15, RED, 'bold') + L(lerp(D, C, 0.5), '2', 0, 16, 15, ORG, 'bold') + L(lerp(F, E, 0.5), '1', 0, -10, 15, RED, 'bold')
    s += L(A, 'A', 0, -12) + L(B, 'B', -10, 8) + L(C, 'C', 10, 8) + L(D, 'D', 0, 16) + L(E, 'E', 12, -2) + L(F, 'F', -12, -2)
    return svg(280, 215, s)


def fig_mid(stage=0):
    A, B, C = (90, 20), (20, 150), (230, 150)
    M, N = lerp(A, B, 0.5), lerp(A, C, 0.5)
    s = poly([A, B, C]) + line(M, N, RED if stage else '#000', 2.4 if stage else 1.6)
    s += tick(A, M, 1) + tick(M, B, 1) + tick(A, N, 2) + tick(N, C, 2)
    s += L(A, 'A', 0, -8) + L(B, 'B', -10, 8) + L(C, 'C', 10, 8) + L(M, 'M', -12, 0) + L(N, 'N', 12, 0) + L(lerp(B, C, 0.5), '10cm', 0, 18, 13, BLU)
    return svg(250, 175, s)


A = [
    ('⑴', '垂線の作図（接線は半径に垂直）', [
        ('直線ℓ上の点Pを通る，ℓの垂線を作図しなさい。', 6, fig_a1(), 60),
        ('円Oの周上の点Bを通る，円Oの接線を作図しなさい。', 6, fig_a2(), 52)]),
    ('⑵', '中点連結定理・平行四辺形になる条件', [
        ('△ABCで，辺AB，ACの中点をそれぞれM，Nとします。BC＝10cmのとき，MNの長さを求めなさい。また，MNとBCはどんな関係ですか。', 16, fig_mid(), 46),
        ('四角形ABCDで，AD∥BC，AD＝BC であることがわかりました。四角形ABCDが平行四辺形であるといえる理由（平行四辺形になる条件）を書きなさい。', 16)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '垂線の作図 → 接線は「半径の延長線への垂線」')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], 'P で ℓ に垂直な直線（赤）', '<p>① P を中心に円 → ℓ との交点2つ<br>② その2点から同じ半径の弧 → 交点<br>③ 交点と P を結ぶ</p>', fig_a1(1), 60),
                   ac('⑴-2', Q['⑴-2'], 'OB に B で垂直な直線（赤）', '<p>① O と B を結んで延長<br>② B を通る OB の垂線をかく</p>', fig_a2(1), 50)))
    o.append(akh('⑵', '中点連結定理・平行四辺形になる条件'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], 'MN＝5cm，MN∥BC', calc([(r'MN=\dfrac{1}{2}BC=\dfrac{10}{2}=5', '中点連結定理')]) + '<p>中点どうしを結ぶ線分は、残りの辺に<b>平行</b>で<b>長さは半分</b>。</p>', fig_mid(1), 44),
                   ac('⑵-2', Q['⑵-2'], '1組の向かい合う辺が平行で，その長さが等しいから', '<p>平行四辺形になる条件（5つ）</p><p>・2組の向かい合う辺がそれぞれ平行<br>・2組の向かい合う辺がそれぞれ等しい<br>・2組の向かい合う角がそれぞれ等しい<br>・対角線がそれぞれの中点で交わる<br>・<b class="r">1組の向かい合う辺が平行でその長さが等しい</b></p>')))
    return o


B = [
    ('下の図のように，円Oの周上に2点A，Bがあります。点Aを通る円Oの接線と，点Bを通る円Oの接線との交点Pを，コンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（5点）', 4, fig_b1(), 90),
    ('下の図のように，△ABC の辺BC上に点Dを，BD：DC＝1：2 となるようにとります。辺AC，線分ADの中点をそれぞれE，Fとするとき，四角形BDEF は平行四辺形であることを証明しなさい。（6点）', 70, fig_b2(), 60),
]


def b_answers():
    o = []
    o += bk(U, '⑴', ('作図', '2本の接線の交点'), B[0][0], '下の図の点 P', fig=fig_b1(), fw=50,
            kt=['円の接線は、接点を通る半径に垂直', 'A を通る OA の垂線、B を通る OB の垂線をそれぞれ作図する', '2本の垂線の交点が P'])
    o.append(wrap(step(1, 'O と A を結んで延長し、A を通る垂線をかく', '<p>A を中心に円をかき、直線 OA との2つの交点から同じ半径の弧をかいて、交点と A を結ぶ。</p>', fig_b1(1), 66)))
    o.append(wrap(step(2, 'B でも同じように垂線をかく', '<p>O と B を結んで延長し、同じ手順で B を通る垂線をかく。</p>', fig_b1(2), 66),
                  step(3, '2本の接線の交点が P', '<p>2本の直線が交わった点に P と書く。</p>'),
                  miss(['× A と B を結んだ線の垂直二等分線をかく → ○ 接線は「半径に垂直」', '× 作図の線を消す → ○ 消さない'])))
    o += bk(U, '⑵', ('証明', '平行四辺形であることの証明'), B[1][0], '下の「証明」', fig=fig_b2(), fw=56,
            kt=['△ADC に中点連結定理 → FE∥DC，FE＝½DC', 'BD：DC＝1：2 → BD＝½DC＝FE', '「1組の向かい合う辺が平行で、その長さが等しい」で平行四辺形'])
    o.append(wrap(step(1, '△ADC で中点連結定理', calc([(r'FE\parallel DC,\quad FE=\dfrac{1}{2}DC', 'F, E は AD, AC の中点')]), fig_b2(1), 58)))
    o.append(wrap(step(2, 'FE と BD をくらべる', calc([(r'BD:DC=1:2\ \text{より}\ BD=\dfrac{1}{2}DC', 'DC を 2 とすると BD は 1'), (r'FE=BD', 'どちらも ½DC'), (r'FE\parallel BD', 'BD は直線 DC 上にある')]), fig_b2(2), 58)))
    pf = ('<div class="pf">△ADC において，点F，E はそれぞれ線分AD，辺AC の中点だから<span class="rs">（中点連結定理より）</span><br>'
          'FE∥DC，FE＝½DC　…<span class="no">①</span><br>'
          'BD：DC＝1：2 だから　BD＝½DC　…<span class="no">②</span><br>'
          '①，②より　FE＝BD　…<span class="no">③</span><br>'
          'また，点D は辺BC 上にあるから，①より　FE∥BD　…<span class="no">④</span><br>'
          '③，④より，<span class="rs">1組の向かい合う辺が平行で，その長さが等しい</span>から<br>'
          '四角形BDEF は平行四辺形である。</div>')
    o.append(wrap(step(3, '証明を書く', pf), miss(['× FE∥BD だけで終わる → ○ 長さが等しいことも必要', '× △ABD で中点連結定理を使う → ○ 中点 E, F がある三角形は △ADC'])))
    return o


def blocks():
    return page(T, '本番 大問2 ⑴作図・⑵証明 と同じ型', A, a_answers(), B, b_answers(), '大問2 全2問（11点）。時間のめやす 12分')
