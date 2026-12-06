# -*- coding: utf-8 -*-
"""2026 学校選択 大問2 の類題（本番：⑴平行四辺形の面積を2等分する垂線の作図 ⑵三角形の相似の証明）"""
from figs import *   # noqa
from d2 import nm, proof, fig_bisect

U = '大問2'
T = '2026 数学（学校選択）類題プリント　大問2'

# A-1：点Pから直線ℓへの垂線
LP, LQ, PP = (20, 200), (320, 200), (140, 60)


def f_a1(st):
    return fig_perp([LP, LQ], {LQ: ('ℓ', 6, -8)}, PP, (LP, LQ), st, W=340, H=290)


# A-2：長方形ABCDの面積を2等分し、辺ABに平行な直線（BC の垂直二等分線）
RA, RB, RC, RD = (40, 50), (40, 200), (300, 200), (300, 50)


def f_a2(st):
    s = fig_bisect(RB, RC, [], {RB: ('B', -12, 14), RC: ('C', 12, 14)}, st, W=340, H=300, r=150)
    return s.replace('</svg>', poly([RA, RB, RC, RD], 'none', '#000', 1.8) + nm(RA, 'A', -12, 0) + nm(RD, 'D', 12, 0) +
                     (line(((RB[0] + RC[0]) / 2, RA[1] - 15), ((RB[0] + RC[0]) / 2, RB[1] + 15), RED, 2.6) if st >= 4 else '') + '</svg>')


# B：平行四辺形ABCDの面積を2等分し、辺ABに垂直な直線（O から AB への垂線）
PA_, PB_, PC_, PD_ = (110, 40), (30, 220), (270, 220), (350, 40)
PO = lerp(PA_, PC_, 0.5)


def f_b(st):
    return fig_perp([PA_, PB_, PC_, PD_], {PA_: ('A', -4, -10), PB_: ('B', -12, 8), PC_: ('C', 10, 12), PD_: ('D', 10, -8)}, PO, (PB_, PA_), st,
                    show_diag=True, W=380, H=260)


# ---------- 相似の図 ----------
def fig_ade(stage=0):
    A, B, C = (60, 30), (20, 210), (300, 210)
    D = lerp(A, B, 0.55)
    # E は AC 上で ∠ADE＝∠ACB
    best = None
    for k in range(1, 1000):
        E = lerp(A, C, k / 1000)
        a1 = math.degrees(math.atan2(*(lambda v, w: (v[0] * w[1] - v[1] * w[0], v[0] * w[0] + v[1] * w[1]))((A[0] - D[0], A[1] - D[1]), (E[0] - D[0], E[1] - D[1]))))
        a2 = math.degrees(math.atan2(*(lambda v, w: (v[0] * w[1] - v[1] * w[0], v[0] * w[0] + v[1] * w[1]))((A[0] - C[0], A[1] - C[1]), (B[0] - C[0], B[1] - C[1]))))
        if best is None or abs(abs(a1) - abs(a2)) < best[0]:
            best = (abs(abs(a1) - abs(a2)), E)
    E = best[1]
    s = ''
    if stage:
        s += poly([A, D, E], '#ffe082', ORG, 1.6, 0.7)
    s += poly([A, B, C]) + line(D, E)
    s += angmark(D, A, E, 18, ORG, 1.6, fill='#ffcc80') + angmark(C, A, B, 22, ORG, 1.6, fill='#ffcc80')
    s += nm(A, 'A', 0, -10) + nm(B, 'B', -12, 6) + nm(C, 'C', 12, 6) + nm(D, 'D', -12, 0) + nm(E, 'E', 8, -8)
    return svg(330, 230, s)


def fig_trap(stage=0):
    A, B, C, D = (60, 40), (260, 40), (310, 210), (20, 210)
    O_ = (0, 0)
    # 対角線 AC と BD の交点
    def inter(p1, p2, p3, p4):
        x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
        dd = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / dd
        return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))
    O_ = inter(A, C, B, D)
    s = ''
    if stage:
        s += poly([O_, A, B], '#ffe082', ORG, 1.4, 0.7) + poly([O_, C, D], '#bbdefb', BLU, 1.4, 0.7)
    s += poly([A, B, C, D]) + line(A, C) + line(B, D)
    if stage:
        s += angmark(A, B, O_, 20, RED, 1.6, fill='#ef9a9a') + angmark(C, D, O_, 20, RED, 1.6, fill='#ef9a9a')
    s += nm(A, 'A', -8, -8) + nm(B, 'B', 8, -8) + nm(C, 'C', 10, 8) + nm(D, 'D', -10, 8) + nm(O_, 'O', 0, 18)
    return svg(330, 230, s)


IA, IB, IC = (170, 30), (30, 200), (310, 200)
ID, IE = lerp(IB, IC, 0.3), lerp(IB, IC, 0.7)


def iso_F2():
    """F は AB 上で ∠AEF＝∠ACB"""
    def ang(v, p, q):
        a = math.atan2(p[1] - v[1], p[0] - v[0]) - math.atan2(q[1] - v[1], q[0] - v[0])
        a = abs(math.degrees(a)) % 360
        return min(a, 360 - a)
    target = ang(IC, IA, IB)
    best = None
    for k in range(1, 2000):
        F = lerp(IA, IB, k / 2000)
        d = abs(ang(IE, IA, F) - target)
        if best is None or d < best[0]:
            best = (d, F)
    return best[1]


def fig_iso2(stage=0):
    A, B, C, D, E = IA, IB, IC, ID, IE
    F = iso_F2()
    s = ''
    if stage == 1:
        s += poly([A, C, D], '#bbdefb', BLU, 1.6, 0.6) + poly([A, E, F], '#ffe082', ORG, 1.6, 0.7)
    s += poly([A, B, C]) + line(A, D) + line(A, E) + line(E, F) + tick(B, D, 1, BLU) + tick(E, C, 1, BLU)
    if stage == 1:
        s += angmark(C, A, B, 22, RED, 1.6, fill='#ef9a9a') + angmark(E, A, F, 22, RED, 1.6, fill='#ef9a9a')
    s += nm(A, 'A', 0, -10) + nm(B, 'B', -12, 6) + nm(C, 'C', 12, 6) + nm(D, 'D', 0, 16) + nm(E, 'E', 0, 16) + nm(F, 'F', -12, -2)
    return svg(340, 225, s)


def pair2(t1, t2, fills=('#ffe082', '#bbdefb')):
    """相似な2つの三角形を、向きをそろえて並べる。t=(名前3つ, 大きさ)"""
    def tri(ox, names, sc, col):
        P = [(ox + 25 * sc, 20 + (1 - sc) * 110), (ox, 130), (ox + 100 * sc, 130)]
        s = poly(P, col, '#000', 1.8, 0.7)
        s += angmark(P[0], P[1], P[2], 16, RED, 1.4, fill='#ef9a9a') + angmark(P[2], P[0], P[1], 16, BLU, 1.4, fill='#90caf9')
        s += nm(P[0], names[0], 0, -8) + nm(P[1], names[1], -10, 12) + nm(P[2], names[2], 10, 12)
        return s
    s = tri(15, t1[0], t1[1], fills[0]) + tri(165, t2[0], t2[1], fills[1]) + text((150, 90), '∽', 24)
    return svg(300, 155, s)


A = [
    ('⑴', '作図：点から直線への垂線・面積を2等分する直線', [
        ('点Pから直線ℓへの垂線を，コンパスと定規を使って作図しなさい。作図に使った線は消さないでおきなさい。', 0, f_a1(0), 68),
        ('長方形ABCDの面積を2等分する直線のうち，辺ABに平行な直線を，コンパスと定規を使って作図しなさい。', 0, f_a2(0), 68)]),
    ('⑵', '証明：三角形の相似（2組の角）', [
        ('△ABCの辺AB上に点D，辺AC上に点Eを，∠ADE＝∠ACB となるようにとります。このとき，△ADE∽△ACB であることを証明しなさい。', 62, fig_ade(), 44),
        ('AB∥DC である台形ABCDで，対角線AC，BDの交点をOとします。△OAB∽△OCD であることを証明しなさい。', 62, fig_trap(), 44)]),
]


def a_answers():
    AQ = {'%s-%d' % (no, i + 1): c[0] for no, _, cs in A for i, c in enumerate(cs)}
    o = [akh('⑴', '作図：垂線・面積を2等分する直線')]
    o.append(ac('⑴-1', AQ['⑴-1'], '下の図の赤い直線',
                '<p>① P を中心に円をかき、ℓ との交点を 2 つつくる。</p><p>② その 2 点を中心に、同じ半径の弧をかく（ℓ の下側で交わる）。</p><p>③ P と交点を結ぶ。</p>', f_a1(4), 70))
    o.append(ac('⑴-2', AQ['⑴-2'], '辺BCの垂直二等分線（赤い直線）',
                '<p>AB に平行で面積を 2 等分 → BC のまん中を通る、BC に垂直な直線。</p><p>BC の垂直二等分線を作図すればよい。</p>', f_a2(4), 70))
    o.append(akh('⑵', '証明：三角形の相似'))
    o.append(ac('⑵-1', AQ['⑵-1'], '2組の角がそれぞれ等しい',
                proof(['△ADE と △ACB で', '仮定から　∠ADE＝∠ACB　<span class="rs">…①</span>', '共通な角だから　∠DAE＝∠CAB　<span class="rs">…②</span>',
                       '①，②より、<span class="no">2組の角がそれぞれ等しい</span>ので', '△ADE∽△ACB']), pair2(('ADE', 0.6), ('ACB', 1.0)), 60))
    o.append(ac('⑵-2', AQ['⑵-2'], '2組の角がそれぞれ等しい',
                proof(['△OAB と △OCD で', 'AB∥DC より、錯角は等しいから　∠OAB＝∠OCD　<span class="rs">…①</span>', '同じように　∠OBA＝∠ODC　<span class="rs">…②</span>',
                       '①，②より、<span class="no">2組の角がそれぞれ等しい</span>ので', '△OAB∽△OCD']), fig_trap(1), 60))
    return o


B = [
    ('下の図の平行四辺形ABCDの面積を2等分する直線のうち，辺ABに垂直な直線をコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（6点）', 0, f_b(0), 95),
    ('下の図のような，AB＝AC である二等辺三角形ABCがあり，辺BC上に，BD＝CE となる2点D，Eをとります（DはBに近い方）。辺AB上に，∠ACB＝∠AEF となる点Fをとるとき，△ACD と △AEF は相似であることを証明しなさい。（7点）', 80, fig_iso2(), 78),
]


def b_answers():
    o = []
    o.append(wrap(head('作図', U + '⑴', '平行四辺形の面積を2等分する垂線'), mondai(B[0][0], B[0][2], 70), answer('対角線の交点Oを通り、ABに垂直な直線'),
                  kata(['平行四辺形の対角線の交点 O を通る直線は、どれも面積を 2 等分する', 'O から AB への垂線を作図する'])))
    o.append(wrap(step(1, '対角線をひいて交点 O', '<p>定規で AC と BD をひく。交点が O。</p>', f_b(1), 76)))
    o.append(wrap(step(2, 'O を中心に円をかき、直線 AB との交点を2つつくる', '<p>AB を長くのばしておくとかきやすい。</p>', f_b(2), 76)))
    o.append(wrap(step(3, '2つの交点から、同じ半径で弧', '<p>弧が交わった点をつくる。</p>', f_b(3), 76)))
    o.append(wrap(step(4, 'O とその点を結ぶ', '<p>これが AB に垂直で、面積を 2 等分する直線。</p>', f_b(4), 76),
                  miss(['× AB の垂直二等分線をかく → ○ 通るのは対角線の交点 O', '× 作図の線を消した → ○ 弧は残す'])))
    o.append(wrap(head('証明', U + '⑵', '三角形の相似の証明'), mondai(B[1][0], B[1][2], 70), answer('下の「証明」'), NITON,
                  kata(['2つの三角形をぬき出し、向きをそろえて並べる', '角 1 組は仮定（∠ACD＝∠AEF）', 'もう 1 組は、△ABD≡△ACE から ∠BAD＝∠CAE を作って、角を「たす」'])))
    o.append(wrap(step(1, 'まず △ABD≡△ACE を言う', '<p>AB＝AC、BD＝CE、∠ABD＝∠ACE（二等辺三角形の底角）→ 2組の辺とその間の角。</p><p>だから <b>∠BAD＝∠CAE</b>。</p>')))
    o.append(wrap(step(2, '∠CAD と ∠EAF が等しいことを、角をたして示す',
                       calc([(r'\angle CAD=\angle CAE+\angle EAD', ''), (r'\angle EAF=\angle BAD+\angle DAE', 'F は AB 上なので ∠EAF＝∠EAB'), (r'\angle BAD=\angle CAE\ \text{より}\ \angle CAD=\angle EAF', '')]), fig_iso2(1), 66)))
    o.append(wrap(step(3, '証明を書く', proof(['△ACD と △AEF で', '仮定から　∠ACD＝∠AEF　<span class="rs">…①</span>',
                                                  '△ABD と △ACE で、AB＝AC，BD＝CE，二等辺三角形の底角だから ∠ABD＝∠ACE。2組の辺とその間の角がそれぞれ等しいので △ABD≡△ACE。よって ∠BAD＝∠CAE　<span class="rs">…②</span>',
                                                  '∠CAD＝∠CAE＋∠EAD，∠EAF＝∠BAD＋∠DAE と②より　∠CAD＝∠EAF　<span class="rs">…③</span>',
                                                  '①，③より、<span class="no">2組の角がそれぞれ等しい</span>ので', '△ACD∽△AEF'])),
                  miss(['× ∠A を「共通な角」とする → ○ ∠CAD と ∠EAF は共通ではない。角をたして等しいことを示す'])))
    return o


def blocks():
    o = [wrap(title(T, '本番 大問2 ⑴作図・⑵相似の証明 と同じ型')), sec('a', 'A　型の確認', '1つの型につき2問。図に直接かきこもう')]
    for no, name, cs in A:
        o.append(kgroup(no, name, cs))
    o += [BRK, wrap(sec('ans', 'A の答えと解説', '○△×に印をつけよう'))]
    o += a_answers()
    o += [BRK, wrap(sec('b', 'B　本番と同じ形の類題', '大問2 全2問（13点）。時間のめやす 12分'))]
    o.append(bq('⑴', B[0][0], 0) + '<div style="width:115mm;margin:2mm auto">%s</div>' % B[0][2])
    o.append(bq('⑵', B[1][0], 85, B[1][2], 78))
    o += [BRK, wrap(sec('ans', 'B の答えと解説'))]
    o += b_answers()
    return o
