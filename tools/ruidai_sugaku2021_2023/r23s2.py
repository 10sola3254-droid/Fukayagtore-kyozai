# -*- coding: utf-8 -*-
"""2023 学校選択 大問2 の類題（本番：⑴ 30°回転の中心の作図　⑵ 平行四辺形の中の三角形の合同）"""
from common import *   # noqa
from figs23 import ns  # noqa
from r23g2 import perpbis, _ccw, fig_equi


def lab(p, s, dx, dy, col='#000', size=14, w='bold'):
    return text((p[0] + dx, p[1] + dy), s, size, col, 'middle', w)

U = '大問2'
T = '2023 数学（学校選択）類題プリント　大問2'


def fig45(stage, A=(260, 250), B=(140, 160), W=330, H=330):
    """3時間（45°）：AB の垂直二等分線 → 中点 M → M を中心に半径 MA の円と二等分線の交点 O（∠AOB＝90°）→ O を中心に半径 OA の円と二等分線の交点 P"""
    M = cen(A, B)
    r = math.hypot(A[0] - B[0], A[1] - B[1])
    s, (Q1, Q2) = perpbis(A, B, r * 0.75, min(stage, 2))
    d = (Q2[0] - Q1[0], Q2[1] - Q1[1])
    dl = math.hypot(*d)
    u = (d[0] / dl, d[1] / dl)
    rm = r / 2
    ro = rm * math.sqrt(2)
    best = None
    for sg in (1, -1):
        O = (M[0] + sg * u[0] * rm, M[1] + sg * u[1] * rm)
        P = (O[0] + sg * u[0] * ro, O[1] + sg * u[1] * ro)
        if _ccw(P, A, B):
            best = (O, P, sg)
    O, P, sg = best
    if stage >= 2:
        s += line(lerp(M, P, -0.6), lerp(M, P, 1.15), GRN, 2)
        s += dot(M, 3.5, GRN) + lab(M, 'M', 14, 12, GRN, 13, 'bold')
    if stage >= 3:
        s += circle(M, rm, ORG, 1.4, 'none', '5,3') + dot(O, 4, ORG) + lab(O, 'O', 14, 4, ORG, 14, 'bold') + line(O, A, ORG, 1.2, '3,3') + line(O, B, ORG, 1.2, '3,3')
    if stage >= 4:
        s += circle(O, ro, RED, 1.4, 'none', '5,3')
        s += line(P, A, RED, 2.2) + line(P, B, RED, 2.2) + dot(P, 5, RED) + lab(P, 'P', -14, -4, RED, 16, 'bold')
        s += angmark(P, A, B, 26, RED, 1.6, label='45°', lsize=12, lcolor=RED)
    s += dot(A, 4.5) + lab(A, 'A', 12, 8, '#000', 16) + dot(B, 4.5) + lab(B, 'B', -12, -6, '#000', 16)
    xs = [O[0] - ro, O[0] + ro, A[0], B[0], Q1[0], Q2[0]]
    ys = [O[1] - ro, O[1] + ro, A[1], B[1], Q1[1], Q2[1]]
    x0, y0 = min(xs) - 25, min(ys) - 25
    W, H = max(xs) - x0 + 25, max(ys) - y0 + 25
    return ns(svg(int(W), int(H), '<g transform="translate(%.1f,%.1f)">%s</g>' % (-x0, -y0, s)))


# 平行四辺形 ABCD（A 左上、B 左下、C 右下、D 右上）と対角線の交点 O、O を通る直線と AB・CD の交点 E・F
PA, PB, PC, PD = (90, 40), (40, 190), (280, 190), (330, 40)
PO = cen(PA, PC)


def fig_par(stage=0):
    E = lerp(PA, PB, 0.3)
    F = (2 * PO[0] - E[0], 2 * PO[1] - E[1])
    s = ''
    if stage >= 1:
        s += poly([PO, PA, E], '#bbdefb', 'none', 0, 0.8) + poly([PO, PC, F], '#ffe0b2', 'none', 0, 0.8)
    s += poly([PA, PB, PC, PD]) + line(PA, PC, '#555', 1.4) + line(PB, PD, '#bbb', 1.1, '4,3') + line(E, F, '#000', 1.6)
    if stage >= 1:
        s += tick(PA, PO, 1, RED) + tick(PO, PC, 1, RED)
        s += angmark(PO, PA, E, 16, GRN, 1.6) + angmark(PO, PC, F, 16, GRN, 1.6)
        s += angmark(PA, PO, E, 22, BLU, 1.6) + angmark(PC, PO, F, 22, BLU, 1.6)
    for p_, nm, dx, dy in ((PA, 'A', -8, -8), (PB, 'B', -10, 10), (PC, 'C', 10, 10), (PD, 'D', 10, -8), (PO, 'O', 2, -12), (E, 'E', -12, 2), (F, 'F', 12, 4)):
        s += lab(p_, nm, dx, dy, '#000', 15)
    return ns(svg(360, 220, s))


def two():
    """△OAE と △OCF を向きをそろえて並べる"""
    s = ''
    E = lerp(PA, PB, 0.3)
    for i, (nm1, nm2, fill) in enumerate([('A', 'E', '#bbdefb'), ('C', 'F', '#ffe0b2')]):
        ox = 20 + i * 180
        Pp = lambda p_: (ox + (p_[0] - 40) * 0.7, 20 + (p_[1] - 30) * 0.7)
        O_, A_, E_ = Pp(PO), Pp(PA), Pp(E)
        s += poly([O_, A_, E_], fill, '#000', 1.8, 0.85) + tick(A_, O_, 1, RED) + angmark(A_, O_, E_, 16, GRN, 1.6) + angmark(O_, A_, E_, 20, BLU, 1.6)
        s += lab(O_, 'O', 12, 4, '#000', 14) + lab(A_, nm1, -6, -8, '#000', 14) + lab(E_, nm2, -12, 4, '#000', 14)
    s += text((180, 80), '≡', 24, '#000', 'middle', 'bold')
    return ns(svg(370, 130, s))


A = [
    ('⑴', '角度を決めて回転の中心をさがす', [
        ('線分ABを1辺とする正三角形ABCを，コンパスと定規を使って作図しなさい。（60° がつくれる）', 30, fig_equi(0, (90, 150), (210, 150)), 46),
        ('円Oの周上に2点A，Bがあり，∠AOB＝90°です。弧ABをふくまない側の円周上に点Pをとるとき，∠APBの大きさを求めなさい。', 14)]),
    ('⑵', '平行四辺形の性質を使った合同', [
        ('平行四辺形の性質を3つ書きなさい（辺・角・対角線）。', 18),
        ('AD∥BC の四角形ABCDで，対角線ACの中点をOとします。△AOD と △COB で，等しい角を2組書きなさい（理由も）。', 22)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '60° は正三角形、中心角の半分が円周角')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], '下の図', '<p>A，B を中心に半径 AB の弧 → 交点が C。</p>', fig_equi(2, (90, 150), (210, 150)).replace("A'", 'C'), 46),
                   ac('⑴-2', Q['⑴-2'], '45°', calc([(r'\angle APB=\dfrac{1}{2}\angle AOB=45^\circ', '円周角は中心角の半分')]) + '<p>→ 90° の中心 O をつくれば、45° の円周角がつくれる。</p>')))
    o.append(akh('⑵', '平行四辺形：対辺・対角が等しい、対角線はたがいの中点'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], '下の3つ', '<p>① 2組の向かい合う辺はそれぞれ等しい<br>② 2組の向かい合う角はそれぞれ等しい<br>③ 対角線はそれぞれの中点で交わる</p>'),
                   ac('⑵-2', Q['⑵-2'], '2組', '<p>∠OAD＝∠OCB（AD∥BC の錯角）<br>∠AOD＝∠COB（対頂角）</p>')))
    return o


B = [
    ('下の図の点Aは，北の夜空にみえる，ある星の位置を表しています。3時間後に観察すると，その星は点Bの位置にありました。北の夜空の星は北極星を回転の中心として1時間に15°だけ反時計回りに回転移動するものとしたときの北極星の位置を点Pとします。このとき，点Pをコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（6点）', 70, fig45(0), 60),
    ('下の図のように，平行四辺形ABCDの対角線の交点をOとし，Oを通る直線と辺AB，CDとの交点をそれぞれE，Fとします。このとき，OE＝OF であることを証明しなさい。（7点）', 60, fig_par(0), 64),
]


def b_answers():
    o = []
    o += bk(U, '⑴', ('作図', '回転の中心（45° 回転）を作図する'), B[0][0], '下の図の点P（PA＝PB，∠APB＝45°）',
            step(1, '角度と P の条件', calc([(r'15^\circ\times3=45^\circ', ''), (r'PA=PB,\ \angle APB=45^\circ', '')])
                 + '<p>P は AB の<b>垂直二等分線</b>の上。∠APB＝45° は、<b>中心角 90°</b> の円の円周角（半分）。</p>'),
            step(2, '垂直二等分線と中点 M', '<p>A，B を中心に弧をかき、交点を結ぶ（緑）。</p>', fig45(2), 64),
            step(3, 'M を中心に半径 MA の円 → 二等分線との交点 O', '<p>AB を直径とする円なので ∠AOB＝90°。O は円の中心になる点。</p>', fig45(3), 64),
            step(4, 'O を中心に半径 OA の円 → 二等分線との交点が P', '<p>弧 AB に対する円周角 ∠APB＝90°÷2＝45°。P を中心に A→B が反時計回りになる方を選ぶ。</p>', fig45(4), 64),
            fig=fig45(0), fw=46, kt=['角度：15°×時間', '中心角は円周角の2倍', '垂直二等分線の上で、中心 O → 円 → P'])
    o.append(wrap(miss(['× O を P にしてしまう → ○ O は ∠AOB＝90°。P は O を中心とする円の上', '× 反対側の交点 → ○ 反時計回りになる方'])))
    pf = ('<div class="pf">△OAE と △OCF において<br>'
          '平行四辺形の対角線はそれぞれの中点で交わるから　OA＝OC　…<span class="no">①</span><br>'
          '対頂角は等しいから　∠AOE＝∠COF　…<span class="no">②</span><br>'
          'AB∥DC より，錯角は等しいから　∠OAE＝∠OCF　…<span class="no">③</span><br>'
          '①，②，③より<span class="rs">（1組の辺とその両端の角がそれぞれ等しい）</span><br>△OAE≡△OCF<br>'
          '合同な図形の対応する辺は等しいので　OE＝OF</div>')
    o += bk(U, '⑵', ('証明', '平行四辺形の中の三角形の合同'), B[1][0], '下の証明',
            step(1, 'OE と OF をふくむ2つの三角形をぬき出す', fig_par(1) + '<div style="width:90mm">' + two() + '</div>'
                 + '<p><span class="r">｜</span> OA＝OC（対角線の中点）　<b style="color:%s">∠</b> 対頂角　<b style="color:%s">∠</b> 錯角</p>' % (BLU, GRN)),
            step(2, '証明のテンプレに入れる', pf),
            kt=['言いたい辺をふくむ三角形をさがす', '平行 → 錯角、交わる2直線 → 対頂角', '合同条件は「1組の辺とその両端の角」'])
    o.append(wrap(miss(['× ∠OAE＝∠OCF の理由を「平行四辺形だから」→ ○「AB∥DC より錯角」', '× 合同で終わる → ○ OE＝OF まで書く'])))
    return o


def blocks():
    return page(T, '本番 大問2（作図・証明）と同じ型', A, a_answers(), B, b_answers(), '大問2 全2問（13点）。時間のめやす 12分')
