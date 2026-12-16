# -*- coding: utf-8 -*-
"""2023 学力検査 大問2 の類題（本番：⑴ 回転の中心（北極星）の作図　⑵ 2桁の数と入れかえた数の和の説明）"""
from common import *   # noqa
from figs23 import ns  # noqa

U = '大問2'
T = '2023 数学（学力検査）類題プリント　大問2'


def _ccw(P, A, B):
    """P を中心に A→B が（画面で）反時計回りなら True"""
    ax, ay = A[0] - P[0], A[1] - P[1]
    bx, by = B[0] - P[0], B[1] - P[1]
    return ax * by - ay * bx < 0


def lab(p, s, dx, dy, col='#000', size=16):
    return text((p[0] + dx, p[1] + dy), s, size, col, 'middle', 'bold')


def perpbis(A, B, r, stage, cols=(BLU, ORG, GRN)):
    """AB の垂直二等分線。stage1 弧、stage2 線"""
    Q1, Q2 = circ_inter(A, r, B, r)
    s = ''
    if stage >= 1:
        for Q in (Q1, Q2):
            s += arc_around(A, r, Q, 18, cols[0]) + arc_around(B, r, Q, 18, cols[1])
    if stage >= 2:
        s += line(lerp(Q1, Q2, -0.15), lerp(Q1, Q2, 1.15), cols[2], 2)
    return s, (Q1, Q2)


def fig_rot90(stage, A=(225, 185), B=(95, 85), W=310, H=265):
    """6時間（90°）回転：AB の垂直二等分線と、AB の中点 M を中心に半径 MA の円 → P"""
    M = cen(A, B)
    r = math.hypot(A[0] - B[0], A[1] - B[1])
    s, (Q1, Q2) = perpbis(A, B, r * 0.7, stage)
    rm = r / 2
    d = (Q2[0] - Q1[0], Q2[1] - Q1[1])
    dl = math.hypot(*d)
    c1 = (M[0] + d[0] / dl * rm, M[1] + d[1] / dl * rm)
    c2 = (M[0] - d[0] / dl * rm, M[1] - d[1] / dl * rm)
    P, X = (c1, c2) if _ccw(c1, A, B) else (c2, c1)
    if stage >= 2:
        s += dot(M, 3.5, GRN) + lab(M, 'M', 14, -2, GRN, 13)
    if stage >= 3:
        s += circle(M, rm, RED, 1.6, 'none', '5,3') + dot(X, 3, '#999') + lab(X, '×', 12, -6, '#999', 13)
    if stage >= 4:
        s += line(P, A, RED, 2.2) + line(P, B, RED, 2.2) + dot(P, 5, RED) + lab(P, 'P', -14, 4, RED)
        s += angmark(P, A, B, 20, RED, 1.6, label='90°', lsize=13, lcolor=RED)
    s += dot(A, 4.5) + lab(A, 'A', 12, 6) + dot(B, 4.5) + lab(B, 'B', -2, -12)
    return ns(svg(W, H, s))


def fig_equi(stage, O=(110, 160), A=(230, 160)):
    """O を中心に A を反時計回り 60° 回転した点 A'：O と A を中心に半径 OA の弧"""
    r = math.hypot(A[0] - O[0], A[1] - O[1])
    Q1, Q2 = circ_inter(O, r, A, r)
    P = Q1 if _ccw(O, A, Q1) else Q2
    s = line(O, A, '#000', 1.4)
    if stage >= 1:
        s += arc_around(O, r, P, 30, BLU) + arc_around(A, r, P, 30, ORG)
    if stage >= 2:
        s += line(O, P, RED, 2) + dot(P, 5, RED) + lab(P, "A'", 0, -12, RED) + angmark(O, A, P, 22, RED, 1.4, label='60°', lsize=12, lcolor=RED)
    s += dot(O) + lab(O, 'O', -12, 6) + dot(A) + lab(A, 'A', 12, 6)
    return ns(svg(320, 190, s))


def fig_pb(stage, A=(70, 120), B=(250, 120)):
    s = line(A, B, '#000', 1.4)
    t, _ = perpbis(A, B, 120, stage)
    s += t
    if stage >= 2:
        s += dot(cen(A, B), 4, RED) + lab(cen(A, B), 'M', 14, 16, RED, 13)
    s += dot(A) + lab(A, 'A', -12, 4) + dot(B) + lab(B, 'B', 12, 4)
    return ns(svg(320, 240, s))


A = [
    ('⑴', '回転移動の作図（中心からの距離は同じ）', [
        ('点Oを回転の中心として，点Aを反時計回りに60°だけ回転移動させた点A\'を，コンパスと定規を使って作図しなさい。', 34, fig_equi(0), 50),
        ('線分ABの垂直二等分線をコンパスと定規を使って作図し，ABの中点Mを示しなさい。（回転の中心は，AとBから等しい距離にあるので，必ずこの線の上にある）', 34, fig_pb(0), 50)]),
    ('⑵', '文字式で説明する（〇の倍数）', [
        ('連続する3つの整数の和は3の倍数になります。そのわけを，文字式を使って説明しなさい。', 34),
        ('2桁の自然数Xと，Xの十の位の数と一の位の数を入れかえてできる数Yについて，XからYを引いた差は9の倍数になります。そのわけを，文字式を使って説明しなさい。', 34)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '回転の中心からの距離は変わらない')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], "OA'＝OA，∠AOA'＝60°", '<p>O，A を中心に半径 OA の弧 → 交点で、反時計回りになる方が A\'。△OAA\' は正三角形。</p>', fig_equi(2), 50),
                   ac('⑴-2', Q['⑴-2'], '下の図', '<p>A，B を中心に同じ半径の弧を上下にかき、2つの交点を結ぶ。AB との交点が M。</p>', fig_pb(2), 50)))
    o.append(akh('⑵', '文字で表す → 計算 → 〇×（整数）'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], '下の説明', calc([(r'n+(n+1)+(n+2)', 'まん中を n+1、いちばん小さい数を n'), (r'=3n+3=3(n+1)', '3 でくくる')], 'sm') + '<p>n＋1 は整数だから、3(n＋1) は3の倍数。</p>'),
                   ac('⑵-2', Q['⑵-2'], '下の説明', calc([(r'X=10a+b,\ Y=10b+a', '十の位 a、一の位 b'), (r'X-Y=9a-9b=9(a-b)', '')], 'sm') + '<p>a−b は整数だから、9(a−b) は9の倍数。</p>')))
    return o


B = [
    ('下の図の点Aは，北の夜空にみえる，ある星の位置を表しています。6時間後に観察すると，その星は点Bの位置にありました。北の夜空の星は北極星を回転の中心として1時間に15°だけ反時計回りに回転移動するものとしたときの北極星の位置を点Pとします。このとき，点Pをコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（5点）', 60, fig_rot90(0), 64),
    ('3桁の自然数Xと，Xの百の位の数と一の位の数を入れかえてできる数Yについて，XからYを引いた差は99の倍数になります。その理由を，文字式を使って説明しなさい。（6点）', 60),
]


def b_answers():
    o = []
    o += bk(U, '⑴', ('作図', '回転の中心（北極星）を作図する'), B[0][0], '下の図の点P（PA＝PB，∠APB＝90°）',
            step(1, '何度回転したか、P はどんな点か', calc([(r'15^\circ\times6=90^\circ', '1時間に15°、6時間分'), (r'PA=PB,\ \angle APB=90^\circ', '中心からの距離は変わらない')])
                 + '<p>P は <b>AB の垂直二等分線</b>の上。さらに ∠APB＝90° → P は <b>AB を直径とする円</b>の上（直径に対する円周角は 90°）。</p>'),
            step(2, 'AB の垂直二等分線をかき、中点 M をとる', '<p>A，B を中心に同じ半径の弧を2組かき、交点を結ぶ（緑）。AB との交点が中点 M。</p>', fig_rot90(2), 70),
            step(3, 'M を中心に半径 MA の円 → 反時計回りになる交点が P', '<p>交点は2つ。P を中心に A から B へ、時計の針と<b>反対向き</b>に回る方を選ぶ（もう1つ × は時計回り）。</p>', fig_rot90(4), 70),
            fig=fig_rot90(0), fw=50, kt=['回転の角度：15°×時間', 'PA＝PB → 垂直二等分線の上', '90° なら AB を直径とする円、60° なら正三角形'])
    o.append(wrap(miss(['× 垂直二等分線だけで終わる → ○ P は線の上の1点。円との交点まで決める', '× 交点を2つとも P にする → ○ 反時計回りになる方だけ', '× 作図の線を消す → ○ 消さない'])))
    tb = ('<table class="grid" style="font-size:12pt;text-align:center"><tr><th></th><th>百の位</th><th>十の位</th><th>一の位</th><th>式</th><th>例（X＝742）</th></tr>'
          '<tr><td>X</td><td><b style="color:%s">a</b></td><td>b</td><td><b style="color:%s">c</b></td><td>100a＋10b＋c</td><td>742</td></tr>'
          '<tr><td>Y</td><td><b style="color:%s">c</b></td><td>b</td><td><b style="color:%s">a</b></td><td>100c＋10b＋a</td><td>247</td></tr></table>') % (RED, BLU, BLU, RED)
    o += bk(U, '⑵', ('文字式の説明', '3桁の数と入れかえた数の差'), B[1][0], '下の答案',
            step(1, 'X と Y を文字で表す', tb + '<p class="g">百の位は100倍、十の位は10倍してたす。</p>'),
            step(2, 'ひいて 99 でくくる', calc([(r'X-Y=(100a+10b+c)-(100c+10b+a)', ''), (r'=100a-a+10b-10b+c-100c', '同じ文字を集める'), (r'=99a-99c', 'b は消える'), (r'=99(a-c)', '99 でくくる')])
                 + '<p>例：742−247＝495＝99×5（a−c＝7−2＝5）</p>'),
            toan(['百の位の数を a，十の位の数を b，一の位の数を c とすると，', 'X＝100a＋10b＋c，Y＝100c＋10b＋a と表される。', 'X－Y＝(100a＋10b＋c)－(100c＋10b＋a)＝99a－99c＝99(a－c)',
                  'a－c は整数だから，99(a－c) は 99 の倍数である。', 'したがって，X から Y を引いた差は 99 の倍数になる。'], '6'),
            kt=['各位の数を文字で表す（abc と書かない）', 'ひき算はかっこをつけて、− を全部にかける', '「a−c は整数だから」でしめくくる'])
    o.append(wrap(miss(['× Y＝cba と書く → ○ 100c＋10b＋a', '× −(100c＋10b＋a) の − を最初の項だけにかける → ○ 全部の項にかける'])))
    return o


def blocks():
    return page(T, '本番 大問2（作図・文字式の説明）と同じ型', A, a_answers(), B, b_answers(), '大問2 全2問（11点）。時間のめやす 10分')
