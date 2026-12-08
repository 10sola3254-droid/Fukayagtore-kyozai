# -*- coding: utf-8 -*-
"""2025 学校選択 大問2 の類題（本番：⑴ 円に接する二等辺三角形の作図　⑵ 対角線がそれぞれの中点で交わることの証明）"""
from common import *   # noqa
import kit
from kit import L, PURPLE

U = '大問2'
T = '2025 数学（学校選択）類題プリント　大問2'

O = (205, 140)
R = 52
P = (40, 140)
M = lerp(P, O, 0.5)
RM = math.hypot(O[0] - M[0], O[1] - M[1])
T1, T2 = circ_inter(M, RM, O, R)
if T1[1] > T2[1]:
    T1, T2 = T2, T1


def tan_y():
    q1 = kit.inter(P, T1, (O[0], 0), (O[0], 300))
    q2 = kit.inter(P, T2, (O[0], 0), (O[0], 300))
    return q1, q2


def fig_c(stage=0, W=340, H=280):
    s = circle(O, R) + dot(O, 3.5) + L(O, 'O', 10, -6) + dot(P, 4) + L(P, 'P', -12, 4)
    if stage >= 1:
        s += line(P, (O[0] + 70, O[1]), GRN, 1.4)
        d = 100
        X1, X2 = circ_inter(P, d, O, d)
        s += arc_around(P, d, X1, 12, BLU) + arc_around(P, d, X2, 12, BLU) + arc_around(O, d, X1, 12, BLU) + arc_around(O, d, X2, 12, BLU)
        s += line(X1, X2, BLU, 1, '4,3') + dot(M, 3.5, BLU) + L(M, 'M', -4, 16, 13, BLU)
    if stage >= 2:
        s += circle(M, RM, ORG, 1.3, 'none', '5,4') + dot(T1, 4, ORG) + dot(T2, 4, ORG)
    Q, Rr = tan_y()
    if stage >= 3:
        s += line(P, lerp(P, Q, 1.15), RED, 2) + line(P, lerp(P, Rr, 1.15), RED, 2)
    if stage >= 4:
        X1, X2 = (O[0] - 30, O[1]), (O[0] + 30, O[1])
        s += arc_around(O, 30, X1, 20, PURPLE) + arc_around(O, 30, X2, 20, PURPLE)
        for Z in circ_inter(X1, 46, X2, 46):
            s += arc_around(X1, 46, Z, 12, PURPLE) + arc_around(X2, 46, Z, 12, PURPLE)
        s += line((O[0], Q[1] - 18), (O[0], Rr[1] + 18), RED, 2) + rightmark(O, (O[0] + 40, O[1]), (O[0], O[1] - 40), 8, RED)
        s += dot(Q, 4.5, RED) + L(Q, 'Q', 12, -4, 15, RED, 'bold') + dot(Rr, 4.5, RED) + L(Rr, 'R', 12, 10, 15, RED, 'bold')
    return svg(W, H, s)


def fig_a1(stage=0):
    s = dot(P, 4) + L(P, 'P', -10, 4) + dot(O, 4) + L(O, 'O', 10, 4)
    if stage:
        s = fig_c(1).split('>', 1)[1].rsplit('</svg>', 1)[0]
    return svg(340, 280, s)


# ⑵ の図
BA, BB, BC = (150, 20), (20, 200), (280, 200)
BD = lerp(BA, BC, 1 / 3)
BE = lerp(BB, BC, 0.5)
BF = lerp(BB, BD, 0.5)


def fig_b2(stage=0):
    A_, B_, C_, D_, E_, F_ = BA, BB, BC, BD, BE, BF
    s = ''
    if stage == 1:
        s += poly([B_, C_, D_], '#fff59d', 'none', 0, 0.8)
    if stage == 2:
        s += poly([A_, D_, E_, F_], '#bbdefb', 'none', 0, 0.8)
    s += poly([A_, B_, C_]) + line(B_, D_) + line(D_, E_) + line(E_, F_) + line(F_, A_) + line(A_, E_, '#000', 1.2) + line(D_, F_, '#000', 1.2)
    if stage >= 1:
        s += tick(B_, E_, 1, RED) + tick(E_, C_, 1, RED) + tick(B_, F_, 2, BLU) + tick(F_, D_, 2, BLU)
        s += line(F_, E_, RED, 2.8) + line(D_, C_, ORG, 2.8)
    if stage >= 2:
        s += line(A_, D_, RED, 2.8)
    s += L(A_, 'A', 0, -10) + L(B_, 'B', -10, 8) + L(C_, 'C', 10, 8) + L(D_, 'D', 12, -2) + L(E_, 'E', 0, 16) + L(F_, 'F', -12, 0)
    return svg(300, 220, s)


def fig_pg():
    A_, B_, C_, D_ = (60, 20), (20, 130), (200, 130), (240, 20)
    Oo = kit.inter(A_, C_, B_, D_)
    s = poly([A_, B_, C_, D_]) + line(A_, C_) + line(B_, D_) + dot(Oo, 3)
    s += L(A_, 'A', -8, -6) + L(B_, 'B', -10, 8) + L(C_, 'C', 10, 8) + L(D_, 'D', 10, -6) + L(Oo, 'O', 0, -10)
    return svg(260, 150, s)


A = [
    ('⑴', '垂直二等分線・円外の点からの接線', [
        ('2点P，Oを結ぶ線分POの中点Mを作図しなさい。', 6, fig_a1(), 48),
        ('円Oの外部の点Pから円Oにひいた接線の接点を作図しなさい（POを直径とする円を使う）。', 6, fig_c(0), 52)]),
    ('⑵', '平行四辺形の対角線・中点連結定理', [
        ('平行四辺形ABCDの対角線の交点をOとします。AC＝10cm，BD＝14cmのとき，AO，BOの長さを求めなさい。', 14, fig_pg(), 46),
        ('△BCDで，辺BC，BDの中点をそれぞれE，Fとします。CD＝8cmのとき，EFの長さを求めなさい。また，EFとCDはどんな関係ですか。', 14)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '中点 ＝ 垂直二等分線、接線 ＝ 直径の円（直径に対する円周角は 90°）')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], '下の図の M', '<p>P と O を中心に同じ半径（PO の半分より大きく）の弧 → 2つの交点を結ぶ → PO との交点が M</p>', fig_c(1), 54),
                   ac('⑴-2', Q['⑴-2'], '下の図のオレンジの点（2つ）', '<p>① PO の中点 M をとる<br>② M を中心に半径 MO の円<br>③ 円 O との交点が接点（∠PTO＝90°）</p>', fig_c(2), 54)))
    o.append(akh('⑵', '平行四辺形の対角線はそれぞれの中点で交わる・中点連結定理'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], 'AO＝5cm，BO＝7cm', calc([(r'AO=\dfrac{10}{2}=5,\quad BO=\dfrac{14}{2}=7', '対角線はそれぞれの中点で交わる')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], 'EF＝4cm，EF∥CD', calc([(r'EF=\dfrac{1}{2}CD=4', '中点連結定理')], 'sm'))))
    return o


B = [
    ('下の図のように，円Oの外部に点Pがあります。次の【条件】をみたす△PQRの頂点Q，Rをコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（6点）<br>'
     '［1］辺PQ，PRは，どちらも円Oに接している。［2］辺QRは，円Oの中心Oを通り，直線POに垂直である。［3］点Qは直線POより上側にある。', 4, fig_c(0), 100),
    ('下の図のように，△ABCの辺AC上に点Dを，AD：DC＝1：2 となるようにとります。辺BC，線分BDの中点をそれぞれE，Fとするとき，四角形ADEFの対角線AEとDFがそれぞれの中点で交わることを証明しなさい。（7点）', 76, fig_b2(), 62),
]


def b_answers():
    o = []
    o += bk(U, '⑴', ('作図', '円に接する二等辺三角形'), B[0][0], '下の図の Q，R（ステップ4）', fig=fig_c(0), fw=50,
            kt=['P からの接線は「PO を直径とする円」と円 O の交点（接点）を通る', 'QR は O を通る PO の垂線', '接線と垂線の交点が Q，R'])
    o.append(wrap(step(1, 'PO の垂直二等分線で中点 M', '<p>P と O を結び、垂直二等分線をかいて中点 M をとる。</p>', fig_c(1), 66)))
    o.append(wrap(step(2, 'M を中心に半径 MO の円 → 接点', '<p>この円と円 O の交点が接点。直径 PO に対する円周角なので、半径と接線が垂直になる。</p>', fig_c(2), 66)))
    o.append(wrap(step(3, 'P と接点を通る直線（接線）を2本ひく', '', fig_c(3), 66)))
    o.append(wrap(step(4, 'O を通る PO の垂線をひき、接線との交点が Q，R', '<p>O を中心に円をかいて直線 PO との2つの交点をとり、そこから同じ半径の弧 → O を通る垂線。上の交点が Q、下が R。</p>', fig_c(4), 66),
                  miss(['× 接点の位置を見当でとる → ○ PO を直径とする円で正確に作図', '× Q，R を入れかえる → ○ 条件［3］ Q は上側'])))
    o += bk(U, '⑵', ('証明', '対角線がそれぞれの中点で交わる'), B[1][0], '下の「証明」', fig=fig_b2(), fw=56,
            kt=['△BCD に中点連結定理 → FE∥DC，FE＝½DC', 'AD：DC＝1：2 → AD＝½DC＝FE', '四角形ADEF は平行四辺形 → 対角線はそれぞれの中点で交わる'])
    o.append(wrap(step(1, '△BCD で中点連結定理', calc([(r'FE\parallel DC,\quad FE=\dfrac{1}{2}DC', 'F, E は BD, BC の中点')]), fig_b2(1), 58)))
    o.append(wrap(step(2, 'FE と AD をくらべる', calc([(r'AD:DC=1:2\ \text{より}\ AD=\dfrac{1}{2}DC', ''), (r'FE=AD,\quad FE\parallel AD', 'AD は直線 DC 上')]), fig_b2(2), 58)))
    pf = ('<div class="pf">△BCD において，点F，E はそれぞれ線分BD，辺BC の中点だから<span class="rs">（中点連結定理より）</span><br>'
          'FE∥DC，FE＝½DC　…<span class="no">①</span><br>'
          'AD：DC＝1：2 だから　AD＝½DC　…<span class="no">②</span><br>'
          '①，②より　FE＝AD　…<span class="no">③</span><br>'
          'また，点D は辺AC 上にあるから，①より　FE∥AD　…<span class="no">④</span><br>'
          '③，④より，<span class="rs">1組の向かい合う辺が平行で，その長さが等しい</span>から，四角形ADEF は平行四辺形である。<br>'
          '<span class="rs">平行四辺形の対角線は，それぞれの中点で交わる</span>から，四角形ADEF の対角線AE とDF は，それぞれの中点で交わる。</div>')
    o.append(wrap(step(3, '証明を書く', pf), miss(['× 平行四辺形と言ったところで終わる → ○ 最後に「対角線はそれぞれの中点で交わる」まで書く'])))
    return o


def blocks():
    return page(T, '本番 大問2 ⑴作図・⑵証明 と同じ型', A, a_answers(), B, b_answers(), '大問2 全2問（13点）。時間のめやす 15分')
