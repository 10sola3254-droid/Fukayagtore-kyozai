# -*- coding: utf-8 -*-
"""2026 学力検査 大問2 の類題（本番：⑴ 面積を2等分する直線の作図　⑵ 三角形の合同の証明）"""
from figs import *   # noqa

U = '大問2'
T = '2026 数学（学力検査）類題プリント　大問2'


def nm(p, s, dx=0, dy=0, col='#000'):
    return text((p[0] + dx, p[1] + dy), s, 15, col)


# ---------- 作図の図 ----------
def fig_bisect(P, Q, others, names, stage, vertex=None, r=None, W=330, H=250):
    """P,Q の垂直二等分線で中点 M。vertex を通る直線 vertex−M を最後にひく。
    names: {点: (名前, dx, dy)}。stage 0=問題 1=Pから弧 2=Qから弧 3=垂直二等分線とM 4=答えの直線"""
    pts = [P, Q] + others
    s = ''
    if len(others) == 1:
        s += poly(pts, 'none', '#000', 1.8)
    else:
        s += line(P, Q, '#000', 1.8)
    d = math.hypot(Q[0] - P[0], Q[1] - P[1])
    r = r or d * 0.68
    X, Y = circ_inter(P, r, Q, r)
    M = lerp(P, Q, 0.5)
    if stage >= 1:
        s += arc_around(P, r, X, 20, BLU) + arc_around(P, r, Y, 20, BLU) + dot(P, 4, BLU)
    if stage >= 2:
        s += arc_around(Q, r, X, 20, ORG) + arc_around(Q, r, Y, 20, ORG) + dot(Q, 4, ORG)
        s += dot(X, 3.5, RED) + dot(Y, 3.5, RED)
    if stage >= 3:
        s += line(lerp(X, Y, -0.08), lerp(X, Y, 1.08), GRN, 1.6) + dot(M, 4.5, RED) + text((M[0] + 14, M[1] + 16), 'M', 15, RED, 'middle', 'bold')
    if stage >= 4 and vertex:
        tri = [P, Q, vertex]
        s += poly([P, M, vertex], '#ffe082', 'none', 0, 0.55) + poly([Q, M, vertex], '#bbdefb', 'none', 0, 0.55)
        s += line(lerp(vertex, M, -0.08), lerp(vertex, M, 1.25), RED, 2.6)
        s += tick(P, M, 1) + tick(M, Q, 1) + poly(tri, 'none', '#000', 1.8)
    for p, (n, dx, dy) in names.items():
        s += nm(p, n, dx, dy)
    return svg(W, H, s)


# A-1：線分AB　A-2：△ABC（A を通る）　B：△ABC（B を通る）
SA, SB = (60, 150), (270, 110)
A2 = dict(A=(120, 40), B=(40, 210), C=(300, 210))
B1 = dict(A=(70, 40), B=(30, 220), C=(300, 160))


def f_a1(st):
    return fig_bisect(SA, SB, [], {SA: ('A', -14, 4), SB: ('B', 14, 4)}, st, W=330, H=260)


def f_a2(st):
    a, b, c = A2['A'], A2['B'], A2['C']
    return fig_bisect(b, c, [a], {a: ('A', 0, -12), b: ('B', -12, 6), c: ('C', 12, 6)}, st, vertex=a, W=340, H=300)


def f_b(st):
    a, b, c = B1['A'], B1['B'], B1['C']
    return fig_bisect(a, c, [b], {a: ('A', 0, -12), b: ('B', -12, 6), c: ('C', 12, 6)}, st, vertex=b, W=340, H=250)


# ---------- 証明の図 ----------
def fig_iso(kind, stage=0):
    """kind='mid'：BC の中点 M。'side'：AB, AC 上に D, E。'ext'：BC の延長上に D, E"""
    A, B, C = (170, 30), (90, 190), (250, 190)
    s = ''
    if kind == 'mid':
        M = (170, 190)
        if stage:
            s += poly([A, B, M], '#ffe082', 'none', 0, 0.6) + poly([A, C, M], '#bbdefb', 'none', 0, 0.6)
        s += poly([A, B, C]) + line(A, M) + tick(A, B, 1, RED) + tick(A, C, 1, RED) + tick(B, M, 2, BLU) + tick(M, C, 2, BLU)
        s += nm(M, 'M', 0, 18)
    elif kind == 'side':
        D, E = lerp(A, B, 0.45), lerp(A, C, 0.45)
        if stage:
            s += poly([A, B, E], '#ffe082', 'none', 0, 0.45) + poly([A, C, D], '#bbdefb', 'none', 0, 0.45)
        s += poly([A, B, C]) + line(B, E) + line(C, D) + tick(A, D, 1, BLU) + tick(A, E, 1, BLU)
        s += nm(D, 'D', -14, 0) + nm(E, 'E', 14, 0)
    else:
        D, E = (20, 190), (320, 190)
        if stage:
            s += poly([A, D, B], '#ffe082', 'none', 0, 0.6) + poly([A, C, E], '#bbdefb', 'none', 0, 0.6)
        s += poly([A, B, C]) + line(D, E) + line(A, D) + line(A, E) + tick(A, B, 1, RED) + tick(A, C, 1, RED) + tick(D, B, 2, BLU) + tick(C, E, 2, BLU)
        if stage:
            s += angmark(B, A, D, 20, ORG, 1.6, fill='#ffcc80') + angmark(C, E, A, 20, ORG, 1.6, fill='#ffcc80')
        s += nm(D, 'D', 0, 18) + nm(E, 'E', 0, 18)
    s += nm(A, 'A', 0, -10) + nm(B, 'B', -4 if kind == 'ext' else -12, 18 if kind == 'ext' else 6) + nm(C, 'C', 4 if kind == 'ext' else 12, 18 if kind == 'ext' else 6)
    return svg(340, 215, s)


def pair(t1, t2):
    """2つの三角形を向きをそろえて並べた図。t = (頂点3つの名前, 辺の印, 角の印)"""
    def tri(ox, names, marks, col):
        P = [(ox + 60, 20), (ox + 10, 140), (ox + 110, 140)]
        s = poly(P, col, '#000', 1.8, 0.7)
        for (i, j, n, c) in marks.get('t', []):
            s += tick(P[i], P[j], n, c)
        for (i, c) in marks.get('a', []):
            s += angmark(P[i], P[(i + 1) % 3], P[(i + 2) % 3], 18, c, 1.6, fill='#ffcc80')
        s += nm(P[0], names[0], 0, -8) + nm(P[1], names[1], -10, 12) + nm(P[2], names[2], 10, 12)
        return s
    s = tri(10, t1[0], t1[1], '#ffe082') + tri(170, t2[0], t2[1], '#bbdefb')
    s += text((150, 100), '≡', 24)
    return svg(300, 165, s)


A = [
    ('⑴', '作図：垂直二等分線で中点をつくる', [
        ('線分ABの垂直二等分線を，コンパスと定規を使って作図しなさい。作図に使った線は消さないでおきなさい。', 0, f_a1(0), 70),
        ('頂点Aを通り，△ABCの面積を2等分する直線を，コンパスと定規を使って作図しなさい。作図に使った線は消さないでおきなさい。', 0, f_a2(0), 70)]),
    ('⑵', '証明：三角形の合同', [
        ('AB＝AC の二等辺三角形ABCで，辺BCの中点をMとします。このとき，△ABM≡△ACM であることを証明しなさい。', 62, fig_iso('mid'), 42),
        ('AB＝AC の二等辺三角形ABCの辺AB，AC上に，AD＝AE となる点D，Eをとります。このとき，△ABE≡△ACD であることを証明しなさい。', 62, fig_iso('side'), 42)]),
]


def proof(lines):
    return '<div class="pf">%s</div>' % ''.join('<p>%s</p>' % l for l in lines)


def a_answers():
    AQ = {'%s-%d' % (no, i + 1): c[0] for no, _, cells in A for i, c in enumerate(cells)}
    o = [akh('⑴', '作図：垂直二等分線で中点をつくる')]
    o.append(ac('⑴-1', AQ['⑴-1'], '下の図の緑の直線',
                '<p>① A を中心に、AB の半分より大きい半径で弧をかく。</p><p>② B を中心に、<b>同じ半径</b>で弧をかく。</p><p>③ 2つの交点を結ぶ。</p>', f_a1(3), 62))
    o.append(ac('⑴-2', AQ['⑴-2'], '下の図の赤い直線 AM',
                '<p>A の向かいの辺 BC の<b>中点 M</b> を通れば、底辺が同じ・高さが同じ三角形 2 つに分かれる。</p><p>① BC の垂直二等分線で中点 M をつくる。</p><p>② A と M を結ぶ。</p>', f_a2(4), 66))
    o.append(akh('⑵', '証明：三角形の合同'))
    o.append(ac('⑵-1', AQ['⑵-1'], '3組の辺がそれぞれ等しい',
                proof(['△ABM と △ACM で', '仮定から　AB＝AC　<span class="rs">…①</span>', 'M は BC の中点だから　BM＝CM　<span class="rs">…②</span>',
                       '共通な辺だから　AM＝AM　<span class="rs">…③</span>', '①，②，③より、<span class="no">3組の辺がそれぞれ等しい</span>ので', '△ABM≡△ACM']),
                pair(('ABM', {'t': [(0, 1, 1, RED), (1, 2, 2, BLU)]}), ('ACM', {'t': [(0, 1, 1, RED), (1, 2, 2, BLU)]})), 62))
    o.append(ac('⑵-2', AQ['⑵-2'], '2組の辺とその間の角がそれぞれ等しい',
                proof(['△ABE と △ACD で', '仮定から　AB＝AC　<span class="rs">…①</span>', '仮定から　AE＝AD　<span class="rs">…②</span>',
                       '共通な角だから　∠BAE＝∠CAD　<span class="rs">…③</span>', '①，②，③より、<span class="no">2組の辺とその間の角がそれぞれ等しい</span>ので', '△ABE≡△ACD']),
                pair(('ABE', {'t': [(0, 1, 1, RED), (0, 2, 2, BLU)], 'a': [(0, ORG)]}), ('ACD', {'t': [(0, 1, 1, RED), (0, 2, 2, BLU)], 'a': [(0, ORG)]})), 62))
    return o


B = [
    ('下の図において，頂点Bを通り，△ABCの面積を2等分する直線をコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（5点）', 0, f_b(0), 95),
    ('下の図のような，AB＝AC である二等辺三角形ABCがあり，辺BCをBの方へのばした直線上に点Dを，Cの方へのばした直線上に点Eを，BD＝CE となるようにとります。このとき，△ABD≡△ACE であることを証明しなさい。（6点）', 80, fig_iso('ext'), 80),
]


def b_answers():
    o = []
    q, _, fig, fw = B[0]
    o.append(wrap(head('作図', U + '⑴', '面積を2等分する直線'), mondai(q, fig, 70), answer('辺ACの中点Mをとり、BとMを結ぶ直線'),
                  kata(['B を通って面積を 2 等分 → 向かいの辺 AC の中点を通ればよい', '中点は「垂直二等分線」で作る'])))
    o.append(wrap(step(1, 'A を中心に弧をかく', '<p>コンパスを AC の半分より大きく開き、A を中心に AC の上と下に弧をかく。</p>', f_b(1), 74)))
    o.append(wrap(step(2, 'C を中心に、同じ半径で弧をかく', '<p>コンパスの開きは<b>そのまま</b>。2つの弧の交点ができる。</p>', f_b(2), 74)))
    o.append(wrap(step(3, '交点を結ぶ → 中点 M', '<p>交点どうしを結んだ線（垂直二等分線）と AC の交わる点が中点 M。</p>', f_b(3), 74)))
    o.append(wrap(step(4, 'B と M を結ぶ', '<p>△ABM と △CBM は、底辺 AM＝CM、高さが同じ → 面積が等しい。</p>', f_b(4), 74),
                  miss(['× A から BC にひいた直線 → ○ 「B を通る」なので、B の向かいの辺 AC の中点', '× 作図の線を消した → ○ 弧と垂直二等分線は残す'])))
    q, _, fig, fw = B[1]
    o.append(wrap(head('証明', U + '⑵', '三角形の合同の証明'), mondai(q, fig, 70), answer('下の「証明」'), NITON,
                  kata(['2つの三角形をぬき出し、向きをそろえて並べる', '等しい辺・角に同じ印（仮定 → 図からわかること）', '証明のテンプレに入れる。理由は（ ）の中に書く'])))
    o.append(wrap(step(1, '△ABD と △ACE を並べて印をつける',
                       '<p>AB＝AC（仮定）、BD＝CE（仮定）。</p><p>あと 1 つ：<b>間の角</b> ∠ABD と ∠ACE。</p>'
                       '<p>∠ABD＝180°−∠ABC、∠ACE＝180°−∠ACB。二等辺三角形の底角 ∠ABC＝∠ACB だから、∠ABD＝∠ACE。</p>',
                       fig_iso('ext', 1), 74)))
    o.append(wrap(step(2, '証明を書く', proof(['△ABD と △ACE で', '仮定から　AB＝AC　<span class="rs">…①</span>', '仮定から　BD＝CE　<span class="rs">…②</span>',
                                                  '二等辺三角形の底角は等しいから　∠ABC＝∠ACB　<span class="rs">…③</span>',
                                                  '∠ABD＝180°−∠ABC，∠ACE＝180°−∠ACB と③より　∠ABD＝∠ACE　<span class="rs">…④</span>',
                                                  '①，②，④より、<span class="no">2組の辺とその間の角がそれぞれ等しい</span>ので', '△ABD≡△ACE'])),
                  miss(['× ∠B＝∠C だけ書いて ∠ABD＝∠ACE を書かない → ○ 使うのは三角形の中の角 ∠ABD と ∠ACE', '× 合同条件を書かない → ○ 最後まで書くと部分点になる'])))
    return o


def blocks():
    o = [wrap(title(T, '本番 大問2 ⑴作図・⑵証明 と同じ型')), sec('a', 'A　型の確認', '1つの型につき2問。図に直接かきこもう')]
    for no, name, cells in A:
        o.append(kgroup(no, name, cells))
    o += [BRK, wrap(sec('ans', 'A の答えと解説', '○△×に印をつけよう'))]
    o += a_answers()
    o += [BRK, wrap(sec('b', 'B　本番と同じ形の類題', '大問2 全2問（11点）。時間のめやす 10分'))]
    o.append(bq('⑴', B[0][0], 0) + '<div style="width:110mm;margin:2mm auto">%s</div>' % B[0][2])
    o.append(bq('⑵', B[1][0], 80, B[1][2], 80))
    o += [BRK, wrap(sec('ans', 'B の答えと解説'))]
    o += b_answers()
    return o
