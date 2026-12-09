# -*- coding: utf-8 -*-
"""2025 学校選択 大問2・4・5 の学校選択だけの問題"""
from kit import *
from y25d import graph4

# ---------- 2⑴ 円に外接する二等辺三角形の作図 ----------
PO = (40, 150)
OO, RO = (200, 150), 60


def fig_s21(stage):
    P, O = PO, OO
    r = RO
    T = (O[0] + r, O[1])
    M = lerp(P, O, 0.5)
    S1, S2 = circ_inter(O, r, M, (O[0] - P[0]) / 2)
    up, dn = (S1, S2) if S1[1] < S2[1] else (S2, S1)
    R_ = inter(P, up, (T[0], 0), (T[0], 300))
    Q_ = inter(P, dn, (T[0], 0), (T[0], 300))
    s = circle(O, r) + dot(O, 3.5) + L(O, 'O', 0, -10) + dot(P, 4) + L(P, 'P', -10, -6)
    if stage >= 1:
        s += line((P[0] - 10, P[1]), (T[0] + 50, T[1]), GRN, 1.4) + dot(T, 4, RED) + L(T, 'T', 10, -10, 13, RED)
    if stage >= 2:
        d = 22
        X1, X2 = (T[0] - d, T[1]), (T[0] + d, T[1])
        s += arc_around(T, d, X1, 25, BLU) + arc_around(T, d, X2, 25, BLU)
        q1, q2 = circ_inter(X1, 34, X2, 34)
        for q in (q1, q2):
            s += arc_around(X1, 34, q, 14, BLU) + arc_around(X2, 34, q, 14, BLU)
        s += line((T[0], 20), (T[0], 285), RED if stage >= 2 else '#000', 2)
    if stage >= 3:
        rr = 105
        a1, a2 = circ_inter(P, rr, O, rr)
        for a in (a1, a2):
            s += arc_around(P, rr, a, 10, ORG) + arc_around(O, rr, a, 10, ORG)
        s += line(lerp(a1, a2, -0.05), lerp(a1, a2, 1.05), ORG, 1.2) + dot(M, 4, ORG) + L(M, 'M', -10, 14, 13, ORG)
    if stage >= 4:
        s += circle(M, (O[0] - P[0]) / 2, ORG, 1.2, 'none', '5,4') + dot(up, 4, PURPLE) + dot(dn, 4, PURPLE)
    if stage >= 5:
        s += line(P, R_, RED, 2.4) + line(P, Q_, RED, 2.4) + poly([P, Q_, R_], '#ffcdd2', 'none', 0, 0.3)
        s += dot(Q_, 4.5, RED) + dot(R_, 4.5, RED) + L(Q_, 'Q', 14, 4, 15, RED, 'bold') + L(R_, 'R', 14, -4, 15, RED, 'bold')
    return svg(320, 300, s)


def s21(no='⑴', unit='大問2'):
    h = head('作図', unit + no, '円に外側から接する二等辺三角形')
    h += mondai('下の図のように，円Oの外部に点Pがあります。次の【条件】をみたす△PQRの頂点Q，Rをコンパスと定規を使って作図しなさい。（6点）<br>'
                '［1］△PQRの3つの辺すべてが円Oに接している。［2］PQ＝PR である。［3］△PQRの3つの頂点P，Q，Rは，この順に反時計回りに三角形の周上に並んでいる。', fig_s21(0), 52) + answer('下の図の Q，R（ステップ5）')
    h += koushiki('円の接線', '<p>① 接線は、接点を通る半径に<b>垂直</b>。</p><p>② 円の外の点 P から引いた接線の接点は、PO を直径とする円と、もとの円の交点。（直径に対する円周角は 90°）</p>')
    h += kata(['PQ＝PR → 三角形は直線 PO について線対称。QR は PO に垂直で、円の P と反対側（T）で接する', 'T を通り PO に垂直な直線をひく（これが QR の直線）', 'P からの 2 本の接線をひき、その直線との交点が Q、R', '反時計回り P→Q→R なので、下が Q、上が R'])
    st1 = step(1, '直線 PO をひき、反対側の交点 T をとる', '<p>P と O を通る直線をひく。円と交わる 2 点のうち、P から遠い方が T。</p>', fig_s21(1), 66)
    st2 = step(2, 'T を通り PO に垂直な直線をひく', '<p>T を中心に円をかいて直線との交点 2 つをとり、その 2 点から同じ半径の弧をかいて交点を結ぶ。</p>', fig_s21(2), 66)
    st3 = step(3, 'PO の垂直二等分線で中点 M', '<p>P と O を中心に同じ半径の弧をかき、交点を結ぶ。PO との交点が M。</p>', fig_s21(3), 66)
    st4 = step(4, 'M を中心に半径 MO の円 → 接点', '<p>この円と円 O の 2 つの交点が、P からの接線の接点（紫）。</p>' + why('PO は直径なので、接点での角は 90°（半径に垂直 → 接線）。'), fig_s21(4), 66)
    st5 = step(5, 'P と接点を結んでのばす → Q、R（答え）', '<p>2 本の接線と、ステップ2 の直線との交点が Q、R。P→Q→R が反時計回りになるように、下を Q、上を R とする。</p>', fig_s21(5), 66)
    return problem([h, st1, st2, st3, st4, st5 + miss(['× Q と R を逆にする → ○ 反時計回りに P, Q, R', '× 接線を見当でひく → ○ 接点はステップ4 の作図で決める'])], nocol=True)


# ---------- 2⑵ 対角線が中点で交わる証明 ----------
SA, SB, SC = (230, 20), (20, 185), (275, 185)
SD = lerp(SA, SB, 1 / 3)
SE = lerp(SB, SC, 0.5)
SF = lerp(SC, SD, 0.5)


def fig_s22(stage):
    A, B, C, D, E, F = SA, SB, SC, SD, SE, SF
    s = ''
    if stage == 1:
        s += poly([B, C, D], '#fff59d', 'none', 0, 0.8)
    if stage == 2:
        s += poly([D, E, F, A], '#bbdefb', 'none', 0, 0.8)
    s += poly([A, B, C]) + line(C, D) + line(D, E) + line(E, F) + line(A, E) + line(D, F)
    if stage >= 1:
        s += tick(B, E, 1, RED) + tick(E, C, 1, RED) + tick(C, F, 2, BLU) + tick(F, D, 2, BLU)
        s += line(E, F, RED, 2.8) + line(D, B, ORG, 2.8)
    if stage >= 2:
        s += line(A, D, RED, 2.8) + dim(A, D, '1', 13, RED, 14, toward=(-10, -8)) + dim(D, B, '2', 13, ORG, 14, toward=(-10, -8)) + dim(E, F, '1', 13, RED, 14, toward=(10, 4))
    s += L(A, 'A', 0, -12) + L(B, 'B', -10, 8) + L(C, 'C', 10, 8) + L(D, 'D', -12, -4) + L(E, 'E', 0, 15) + L(F, 'F', 12, 0)
    return svg(300, 210, s)


def s22(no='⑵', unit='大問2'):
    h = head('証明', unit + no, '対角線がそれぞれの中点で交わる')
    h += mondai('下の図のように，△ABCの辺AB上に点Dを，AD：DB＝1：2 となるようにとります。辺BC，線分CDの中点をそれぞれE，Fとするとき，四角形DEFAの対角線DFとAEがそれぞれの中点で交わることを証明しなさい。（7点）', fig_s22(0), 56) + answer('下の「証明」')
    h += CHUTEN + HEIKOU
    h += kata(['「対角線がそれぞれの中点で交わる」＝ 平行四辺形の性質 → まず DEFA が平行四辺形であることを示す', '△BCD に中点連結定理 → EF∥BD，EF＝½BD＝AD', '平行四辺形の対角線はそれぞれの中点で交わる、で結ぶ'])
    st1 = step(1, '△BCD で中点連結定理', calc([(r'EF\parallel BD,\quad EF=\dfrac{1}{2}BD', 'E, F は BC, CD の中点')]), fig_s22(1), 58)
    st2 = step(2, 'EF と AD をくらべる', calc([
        (r'AD:DB=1:2\ \text{より}\ AD=\dfrac{1}{2}BD', ''),
        (r'EF=AD,\quad EF\parallel AD', 'AD は直線 BD 上'),
    ]) + '<p>→ 1 組の向かい合う辺が平行で長さが等しい → DEFA は平行四辺形</p>', fig_s22(2), 58)
    pf = ('<div class="pf">△BCD において，点E，F はそれぞれ辺BC，線分CD の中点だから<span class="rs">（中点連結定理より）</span><br>'
          'EF∥BD，EF＝½BD　…<span class="no">①</span><br>'
          'AD：DB＝1：2 だから　AD＝½BD　…<span class="no">②</span><br>'
          '①，②より　EF＝AD　…<span class="no">③</span><br>'
          'また，点D は辺AB 上にあるから，①より　EF∥AD　…<span class="no">④</span><br>'
          '③，④より，<span class="rs">1組の向かい合う辺が平行で，その長さが等しい</span>から，四角形DEFA は平行四辺形である。<br>'
          '<span class="rs">平行四辺形の対角線はそれぞれの中点で交わる</span>から，<br>'
          '対角線DF と AE はそれぞれの中点で交わる。</div>')
    st3 = step(3, '証明のテンプレに入れる', pf)
    return problem([h, st1, st2, st3 + miss(['× 平行四辺形と言ったところで終わる → ○ 最後に「対角線はそれぞれの中点で交わる」まで書く', '× AD＝½BD の理由（AD：DB＝1：2）を書かない'])])


# ---------- 4⑵ 回転体 ----------
def fig_s42(stage):
    k = 19 if stage else 17
    O = (70 if stage else 85, 150)

    def P(x, y):
        return (O[0] + x * k, O[1] - y * k)
    s = line(P(-4, 0), P(13.5, 0), '#000', 1.2) + line(P(0, -4), P(0, 7.5), '#000', 1.2)
    s += L(P(13.5, 0), 'x', 0, -10, 13) + L(P(0, 7.5), 'y', 10, 0, 13) + L(O, 'O', -8, 12, 13)
    A, C, H = P(-2, 3), P(12, 0), P(-2, 0)
    if stage == 0:
        pts = []
        xx = -2.9
        while xx <= 2.9:
            pts.append(P(xx, 0.75 * xx * xx))
            xx += 0.1
        s += pline(pts, '#000', 1.6)
        s += line(P(-3.5, 0.75), P(1.3, 7.95), BLU, 1.6) + line(P(4, 12), C, '#000', 1.4) + line(A, O, '#000', 1.4)
        s += poly([O, A, C], '#ffe082', ORG, 1.6, 0.7)
    if stage >= 1:
        s += poly([O, A, C], '#ffe082', ORG, 1.8, 0.8) + line(A, H, RED, 1.6, '4,3') + dim(A, H, '3', 13, RED, 13, toward=(-10, 0))
        s += dim(H, O, '2', 13, BLU, 13, toward=(0, 12)) + dim(O, C, '12', 13, BLU, 13, toward=(0, 12))
    if stage == 2:
        # 回転体（円すい 2 つ）
        rx = 14
        s += '<ellipse cx="%.1f" cy="%.1f" rx="%d" ry="%.1f" fill="#bbdefb" fill-opacity="0.5" stroke="%s" stroke-width="1.6"/>' % (H[0], H[1], rx, 3 * k, BLU)
        s += line(A, C, BLU, 1.8) + line(P(-2, -3), C, BLU, 1.8) + line(A, O, PURPLE, 1.8, '5,3') + line(P(-2, -3), O, PURPLE, 1.8, '5,3')
    s += dot(A, 4) + dot(C, 4) + L(A, 'A', -12, -4) + L(C, 'C', 4, 14) + (L(H, 'H', -10, 12, 12) if stage else '')
    return svg(330, 250 if stage < 2 else 270, s)


def s42(no='⑵', unit='大問4'):
    h = head('関数と回転体', unit + no, '三角形を x 軸のまわりに 1 回転')
    h += mondai(r'曲線は \(y=\dfrac{3}{4}x^2\)，A(−2, 3)，B(4, 12) です。点 B を通り直線 AO に平行な直線をひき，\(x\) 軸との交点を C とします。△OAC を \(x\) 軸を軸として1回転させてできる立体の体積を求めなさい。ただし，座標軸の単位の長さを1cmとします。（6点）', fig_s42(0), 58) + answer(m(r'36\pi\ \text{cm}^3'))
    h += kata(['平行な直線は傾きが同じ → AO の傾きを使って C の座標を出す', 'A から x 軸に垂線 AH。回転体は「大きい円すい（AHC）− 小さい円すい（AHO）」', r'円すい＝\(\dfrac{1}{3}\)×底面積×高さ'])
    st1 = step(1, 'C の座標', calc([
        (r'AO\ \text{の傾き}=\dfrac{0-3}{0-(-2)}=-\dfrac{3}{2}', ''),
        (r'y=-\dfrac{3}{2}x+b,\quad12=-\dfrac{3}{2}\times4+b,\quad b=18', 'B(4, 12) を通る'),
        (r'0=-\dfrac{3}{2}x+18\ \to\ x=12', 'C(12, 0)'),
    ]), fig_s42(1), 60)
    st2 = step(2, '回転体の形を見る', '<p>A から x 軸に垂線 AH（H(−2, 0)）をひく。△AHC を回すと<b>大きい円すい</b>（青）、△AHO を回すと<b>小さい円すい</b>（紫の点線）。</p>'
               '<p>△OAC を回した立体 ＝ 大きい円すい − 小さい円すい（どちらも底面の半径 AH＝3）。</p>', fig_s42(2), 60)
    st3 = step(3, '体積', calc([
        (r'\text{大}=\dfrac{1}{3}\times\pi\times3^2\times14=42\pi', '高さ HC＝12−(−2)＝14'),
        (r'\text{小}=\dfrac{1}{3}\times\pi\times3^2\times2=6\pi', '高さ HO＝2'),
        (r'42\pi-6\pi=36\pi\ (\text{cm}^3)', ''),
    ]))
    return problem([h, st1, st2, st3 + miss(['× 回転の半径を AO の長さにする → ○ 半径は x 軸からのきょり AH＝3', '× 3 分の 1 をかけ忘れる'])], nocol=True)


# ---------- 4⑶ 面積が等しい ----------
def fig_s43(stage, t=2.55):
    s, P = graph4(stage, show=('l',))
    A, B, D = P(-2, 3), P(4, 12), P(4, 0)
    Pp = P(t, 0.75 * t * t)
    Kp = P(0, 1.5 * t)
    if stage in (0, 1):
        s += poly([P(0, 0), A, Pp], '#ffe082', ORG, 1.6, 0.6) + poly([B, D, Pp], '#c8e6c9', GRN, 1.6, 0.6)
    if stage == 1:
        s += line(A, Pp, RED, 1.8) + dot(Kp, 4, RED) + L(Kp, 'K', 12, -6, 13, RED)
    if stage == 2:
        s += poly([B, D, Pp], '#c8e6c9', GRN, 1.8, 0.8) + line(Pp, (D[0], Pp[1]), RED, 2, '4,3') + L(((Pp[0] + D[0]) / 2, Pp[1]), '4−t', 0, -10, 12, RED, 'bold')
    s += line(B, D, '#000', 1.4) + dot(D, 4) + L(D, 'D', 8, 12) + dot(Pp, 4) + L(Pp, 'P', 10, 8)
    return svg(300, 300, s)


def s43(no='⑶', unit='大問4'):
    h = head(r'関数 \(y=ax^2\)', unit + no, '2 つの三角形の面積が等しくなる点')
    h += mondai(r'点 B から \(x\) 軸に垂線をひき，\(x\) 軸との交点を D とします。曲線上の \(0\lt x\lt4\) の範囲に，\(x\) 座標が \(t\) である点 P をとります。△OAP の面積と △BDP の面積が等しくなるとき，点 P の \(x\) 座標を求めなさい。（6点）', fig_s43(0), 52) + answer(m(r'-5+\sqrt{57}'))
    h += kata(['△OAP は y 軸で 2 つに分ける：直線 AP と y 軸の交点 K を使う', '△BDP は 底辺 BD・高さ（4−t）', '＝ でつないで 2 次方程式。0＜t＜4 を確かめる'])
    st1 = step(1, '直線 AP の切片 OK を t で表す', calc([
        (r'A(-2,\ 3),\quad P\left(t,\ \dfrac{3}{4}t^2\right)', ''),
        (r'\text{傾き}=\dfrac{\frac{3}{4}t^2-3}{t+2}=\dfrac{3}{4}\times\dfrac{(t+2)(t-2)}{t+2}=\dfrac{3}{4}(t-2)', '分子を因数分解して約分'),
        (r'3=\dfrac{3}{4}(t-2)\times(-2)+b\ \to\ b=\dfrac{3}{2}t', 'A を代入して切片'),
    ]))
    st2 = step(2, '△OAP の面積', calc([
        (r'\triangle OAP=\triangle OAK+\triangle OPK', 'y 軸で 2 つに分ける'),
        (r'=\dfrac{1}{2}\times\dfrac{3}{2}t\times2+\dfrac{1}{2}\times\dfrac{3}{2}t\times t', '底辺 OK、高さは A まで 2、P まで t'),
        (r'=\dfrac{3}{2}t+\dfrac{3}{4}t^2', ''),
    ]), fig_s43(1), 52)
    st3 = step(3, '△BDP の面積', calc([(r'\triangle BDP=\dfrac{1}{2}\times12\times(4-t)=24-6t', '底辺 BD＝12、高さ 4−t')]), fig_s43(2), 52)
    st4 = step(4, '＝ でつないで解く', calc([
        (r'\dfrac{3}{4}t^2+\dfrac{3}{2}t=24-6t', ''),
        (r'3t^2+6t=96-24t', '両辺に 4 をかける'),
        (r'3t^2+30t-96=0', ''),
        (r't^2+10t-32=0', '両辺を 3 でわる'),
        (r't=\dfrac{-10\pm\sqrt{100+128}}{2}=\dfrac{-10\pm\sqrt{228}}{2}', '解の公式'),
        (r'=\dfrac{-10\pm2\sqrt{57}}{2}=-5\pm\sqrt{57}', '228＝2×2×57'),
    ]) + rladder(228) + '<p>√57 は 7 と 8 の間（7.5…）→ −5＋√57＝2.5… は 0＜t＜4 に入る。−5−√57 はマイナスでだめ。</p>')
    return problem([h, st1, st2, st3, st4 + miss(['× △OAP を ½×OA×… と直接出そうとする → ○ y 軸で 2 つに分ける', '× 両辺に 4 をかけるとき 6t にかけ忘れる'])])


# ---------- 5⑴ 円柱の切り口 ----------
def cyl(stage, sw=1):
    cx, top, bot, rx, ry = 150, 50, 220, 110, 34
    s = ''
    s += '<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="none" stroke="#000" stroke-width="1.6"/>' % (cx, top, rx, ry)
    s += arcpath((cx, bot), rx, 180, 360).replace('A%.1f %.1f' % (rx, rx), 'A%.1f %.1f' % (rx, ry))
    s += line((cx - rx, top), (cx - rx, bot)) + line((cx + rx, top), (cx + rx, bot))
    import math as mm
    # 点（上の楕円）：A, D, F
    def E(deg, y):
        return (cx + rx * mm.cos(mm.radians(deg)), y - ry * mm.sin(mm.radians(deg)))
    A, D = E(207, top), E(-40, top)
    # F: AF ⊥ AD で円周上 → DF は直径
    F = E(140, top) if False else E(-40 + 180, top)
    B, C, Ee = (A[0], A[1] + bot - top), (D[0], D[1] + bot - top), (F[0], F[1] + bot - top)
    if stage == 1:
        s += poly([A, B, C, D], '#fff59d', ORG, 1.6, 0.6)
    if stage >= 2:
        s += poly([A, B, Ee, F], '#bbdefb', BLU, 1.8, 0.6)
    s += line(A, D, ORG, 2) + line(A, B, '#000', 1.6) + line(D, C, '#000', 1.2, '5,3') + line(B, C, '#000', 1.2, '5,3')
    s += line(A, F, BLU, 2) + line(F, Ee, BLU, 1.4, '5,3') + line(B, Ee, BLU, 1.4, '5,3')
    if stage >= 3:
        s += line(D, F, RED, 2, '6,3') + dot((cx, top), 3, RED)
    s += L(A, 'A', -12, 0) + L(B, 'B', -12, 0) + L(C, 'C', 10, 6) + L(D, 'D', 10, 6) + L(F, 'F', 2, -12) + L(Ee, 'E', 10, 0)
    return svg(300, 270, s)


def top_circle():
    import math as mm
    c, r = (110, 110), 90
    A, D, F = P2(c, r, 207), P2(c, r, -40), P2(c, r, 140)
    s = circle(c, r) + poly([A, D, F], '#e3f2fd', '#000', 1.8, 0.5) + line(D, F, RED, 2.2) + dot(c, 3, RED) + rightmark(A, D, F, 10)
    s += L(A, 'A', -12, 4) + L(D, 'D', 10, 8) + L(F, 'F', -6, -12) + dim(A, D, '15', 13, ORG, 14, toward=(6, 14)) + dim(D, F, '18', 14, RED, 14, away=A)
    return svg(220, 220, s)


def s51(no='⑴', unit='大問5'):
    h = head('空間図形', unit + no, '円柱の切り口の面積')
    h += mondai('底面の半径が9cm，高さが15cmの円柱があります。底面に垂直な平面で円柱を切ったとき，切り口は正方形ABCDになりました。辺ABを通り正方形ABCDに垂直な平面で切ったときの切り口を四角形ABEFとするとき，四角形ABEFの面積を求めなさい。（6点）', cyl(0), 54) + answer(m(r'45\sqrt{11}\ \text{cm}^2'))
    h += SANHEI
    h += kata(['切り口はどちらも長方形。たての長さは円柱の高さ 15', '上の面（円）を平らな図にして、AD と AF の関係を見る', '∠DAF＝90° → DF は直径（18）。三平方の定理で AF'])
    st1 = step(1, '正方形 ABCD → AD＝15', '<p>正方形なので AD＝AB＝15（円柱の高さ）。</p>', cyl(1), 58)
    st2 = step(2, 'ABEF も長方形。横の長さ AF を求める', '<p>ABEF は正方形 ABCD に垂直 → 上の面で <b>AF ⊥ AD</b>。</p>', cyl(2), 58)
    st3 = step(3, '上の面を平らにして AF を求める', calc([
        (r'\angle DAF=90^\circ\ \to\ DF\ \text{は直径}=18', '90° の円周角は直径に対する（中心角 180°）'),
        (r'AF^2+15^2=18^2', '三平方の定理'),
        (r'AF^2=324-225=99', ''),
        (r'AF=\sqrt{99}=3\sqrt{11}', '99＝3×3×11'),
    ]) + rladder(99) + pair(top_circle(), 42, cyl(3), 50))
    st4 = step(4, '面積', calc([(r'15\times3\sqrt{11}=45\sqrt{11}\ (\text{cm}^2)', 'たて AB × 横 AF')]))
    return problem([h, st1, st2, st3, st4 + miss(['× DF を半径 9 にする → ○ 90° の円周角 → 直径 18', '× AF＝18−15＝3 → ○ 三平方の定理を使う'])])


# ---------- 5⑵ 2 つの球 ----------
def sec_spheres(stage, r=3.25):
    k = 15
    x0, y0 = 30, 255

    def P(x, y):
        return (x0 + x * k, y0 - y * k)
    s = poly([P(0, 0), P(18, 0), P(18, 15), P(0, 15)], '#fafafa', '#000', 1.8)
    Oc, Pc = P(r, r), P(18 - 2 * r, 15 - 2 * r)
    s += circle(Oc, r * k, BLU, 2, '#e3f2fd') + circle(Pc, 2 * r * k, RED, 2, '#ffebee')
    s += dot(Oc, 3.5, BLU) + dot(Pc, 3.5, RED) + L(Oc, 'O', -10, -6, 13, BLU, 'bold') + L(Pc, 'P', 10, -6, 13, RED, 'bold')
    s += dim(P(0, 0), P(18, 0), '18（直径）', 16, '#333', 13, toward=(0, 1)) + dim(P(18, 0), P(18, 15), '15', 16, '#333', 13, toward=(1, 0))
    if stage >= 1:
        Cn = (Pc[0], Oc[1])
        s += line(Oc, Pc, PURPLE, 2.2) + line(Oc, Cn, ORG, 2, '5,3') + line(Cn, Pc, GRN, 2, '5,3') + rightmark(Cn, Oc, Pc, 8)
        s += dim(Oc, Cn, '18−3r', 13, ORG, 13, toward=(0, 14)) + dim(Cn, Pc, '15−3r', 13, GRN, 13, toward=(26, 0)) + dim(Oc, Pc, '3r', 13, PURPLE, 14, toward=(-12, -8))
        s += line(Oc, (Oc[0], y0), BLU, 1.2, '2,2') + L((Oc[0], (Oc[1] + y0) / 2), 'r', 8, 0, 12, BLU, 'bold')
        s += line(Pc, (Pc[0], P(0, 15)[1]), RED, 1.2, '2,2') + L((Pc[0], (Pc[1] + P(0, 15)[1]) / 2), '2r', 12, 0, 12, RED, 'bold')
    return svg(345, 300, s)


def s52(no='⑵', unit='大問5'):
    h = head('空間図形', unit + no, '円柱に入る 2 つの球')
    h += mondai('半径の比が1：2である2つの球O，Pが，次の【条件】をみたして，底面の半径9cm，高さ15cmの円柱の容器の中に入っているとき，Oの半径の最大値を求めなさい。（6点）<br>［1］OとPは，互いに接している。［2］OとPは，容器のそれぞれ異なる底面に接している。［3］OとPは，容器の側面に接している。') + answer(m(r'(11-2\sqrt{15})\ \text{cm}'))
    h += SANHEI
    h += kata([r'O の半径を \(r\)、P の半径を \(2r\) とする', '2 つの中心を通る、円柱の真ん中で切った断面（長方形 18×15）で考える', 'O は左下のすみ、P は右上のすみ（はなれている方が球を大きくできる）', '中心どうしのきょり＝r＋2r＝3r で、三平方の定理'])
    st1 = step(1, '断面の図にする', '<p>球は断面では円になる。O は下の面と左の側面に接するので、中心は左下のすみから（r, r）。P は上の面と右の側面に接するので、右上のすみから（2r, 2r）。</p>', sec_spheres(0), 70)
    st2 = step(2, '中心を結んで直角三角形をつくる', calc([
        (r'\text{横}=18-r-2r=18-3r', ''),
        (r'\text{たて}=15-r-2r=15-3r', ''),
        (r'\text{斜辺}=r+2r=3r', '2 つの球が接している'),
    ]), sec_spheres(1), 70)
    st3 = step(3, '三平方の定理で式をつくる', calc([
        (r'(18-3r)^2+(15-3r)^2=(3r)^2', ''),
        (r'(18-3r)^2=324-108r+9r^2', '4回かける：18×18, 18×(−3r)×2, (−3r)²'),
        (r'(15-3r)^2=225-90r+9r^2', ''),
        (r'324-108r+9r^2+225-90r+9r^2=9r^2', ''),
        (r'9r^2-198r+549=0', '9r² を左へ。324＋225＝549'),
        (r'r^2-22r+61=0', '両辺を 9 でわる'),
    ]))
    st4 = step(4, '解いて、合う方を選ぶ', calc([
        (r'r=\dfrac{22\pm\sqrt{484-244}}{2}=\dfrac{22\pm\sqrt{240}}{2}', '解の公式'),
        (r'=\dfrac{22\pm4\sqrt{15}}{2}=11\pm2\sqrt{15}', '240＝4×4×15'),
    ]) + rladder(240) + '<p>√15 は 3.8… → 11＋2√15 は 18 以上で容器に入らない。11−2√15＝3.2… が答え。</p>')
    return problem([h, st1, st2, st3, st4 + miss(['× 横を 18 のまま使う → ○ 中心は側面から r、2r はなれている', '× 2 つの答えを両方書く → ○ 容器に入る方だけ'])])
