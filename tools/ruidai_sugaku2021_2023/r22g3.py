# -*- coding: utf-8 -*-
"""2022 学力検査 大問3 の類題（本番：さいころ2回で点P(s, t)。⑴ 直線ABの式　⑵ 三角形にならない点の数　⑶ △ABPの面積が〇以上の確率）"""
from common import *   # noqa
from figs23 import ns  # noqa

U = '大問3'
T = '2022 数学（学力検査）類題プリント　大問3'
AA, BB = (1, 4), (4, 1)


def L_(p, s, dx, dy, col='#000', size=13):
    return text((p[0] + dx, p[1] + dy), s, size, col, 'middle', 'bold')


def cgrid(A=AA, B=BB, lines=(), hl=None, tri=None, n=6, k=28, w=240, h=225, names=('A', 'B')):
    """1〜n の方眼。lines: [(f, 色, 点線, ラベル)]、hl: {(x,y):色}、tri: (P, Q) で三角形と PQ"""
    x0, y0 = 30, h - 25

    def P(x, y):
        return (x0 + x * k, y0 - y * k)
    s = ''
    if tri:
        Pp, Q = tri
        s += poly([P(*A), P(*B), P(*Pp)], '#fff59d', '#000', 1.6, 0.8)
    for i in range(1, n + 1):
        s += line(P(i, 0.6), P(i, n + .4), '#ddd', 1) + line(P(0.6, i), P(n + .4, i), '#ddd', 1)
        s += text(P(i, -0.45), str(i), 11, '#555') + text(P(-0.4, i), str(i), 11, '#555')
    s += line(P(0, 0), P(n + .8, 0), '#000', 1.2) + line(P(0, 0), P(0, n + .8), '#000', 1.2) + L_(P(0, 0), 'O', -8, 12, '#000', 12)
    for (f, col, dash, lab) in lines:
        xs = [x / 20 for x in range(0, int((n + .9) * 20))]
        pts = [P(x, f(x)) for x in xs if -0.3 <= f(x) <= n + .8]
        if pts:
            s += pline(pts, col, 2, dash)
            if lab:
                s += L_(pts[-1], lab, 10, -6, col, 11)
    for (x, y), col in (hl or {}).items():
        s += dot(P(x, y), 5, col)
    if tri:
        Pp, Q = tri
        s += line(P(*Pp), P(*Q), RED, 2.6) + dot(P(*Q), 3.5) + L_(P(*Q), 'Q', -11, 4) + dot(P(*Pp), 4.5, RED) + L_(P(*Pp), 'P', 0, -10, RED)
        s += dim(P(A[0], -0.1 + .4), P(B[0], .3), 'x の差 %g' % abs(B[0] - A[0]), 0, BLU, 11, ext=False)
    s += dot(P(*A), 4.5) + L_(P(*A), names[0], -10, -8) + dot(P(*B), 4.5) + L_(P(*B), names[1], 10, -8)
    return ns(svg(w, h, s))


SETTEI = ('<b>設定</b>　座標平面上に2点A(1, 4)，B(4, 1)があります。1から6までの目が出る1つのさいころを2回投げ，1回目に出た目の数を \\(s\\)，2回目に出た目の数を \\(t\\) とするとき，座標が \\((s, t)\\) である点を P とします。ただし，さいころはどの目が出ることも同様に確からしいものとし，座標軸の単位の長さを 1cm とします。')


def tbl_sum(ok, cap):
    t = '<table class="grid" style="font-size:11pt;text-align:center"><tr><th>s ＼ t</th>' + ''.join('<th>%d</th>' % y for y in range(1, 7)) + '</tr>'
    for s in range(1, 7):
        t += '<tr><th>%d</th>' % s
        for y in range(1, 7):
            v = cap(s, y)
            t += ('<td class="y"><b class="r">%s</b></td>' if ok(s, y) else '<td class="gr">%s</td>') % v
        t += '</tr>'
    return t + '</table>'


A = [
    ('⑴', '2点を通る直線の式', [
        ('2点 (1, 3)，(3, 7) を通る直線の式を求めなさい。', 20),
        ('2点 (−2, 5)，(2, −3) を通る直線の式を求めなさい。', 20)]),
    ('⑵', 'さいころ2回 → 36 マスの表で数える', [
        ('さいころを2回投げ，1回目の目を s，2回目の目を t とします。点 (s, t) が直線 y＝x＋2 の上にある場合は何通りありますか。', 20),
        ('さいころを2回投げるとき，出た目の数の和が 10 以上になる確率を求めなさい。', 20)]),
    ('⑶', '座標平面の三角形の面積（たての線で2つに分ける）', [
        ('3点 A(1, 1)，B(5, 3)，P(3, 5) を頂点とする △ABP の面積を求めなさい。（座標の1目もり＝1cm）', 24),
        ('3点 A(0, 2)，B(4, 6)，P(2, 0) を頂点とする △ABP の面積を求めなさい。（座標の1目もり＝1cm）', 24)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '傾き＝y の増加量 ÷ x の増加量 → 1点を代入して切片')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], r'\(y=2x+1\)', calc([(r'\text{傾き}=\dfrac{7-3}{3-1}=\dfrac{4}{2}=2', ''), (r'3=2\times1+b,\ b=1', '(1, 3) を代入')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], r'\(y=-2x+1\)', calc([(r'\text{傾き}=\dfrac{-3-5}{2-(-2)}=\dfrac{-8}{4}=-2', ''), (r'5=-2\times(-2)+b,\ b=1', '(−2, 5) を代入')], 'sm'))))
    o.append(akh('⑵', '全部で 6×6＝36 通り。表に○をつけて数える'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], '4通り', '<p>t＝s＋2 になる目：(1, 3)，(2, 4)，(3, 5)，(4, 6)。s＝5 だと t＝7 で目がない。</p>'),
                   ac('⑵-2', Q['⑵-2'], r'\(\dfrac{1}{6}\)', tbl_sum(lambda s, t: s + t >= 10, lambda s, t: s + t) + calc([(r'\dfrac{6}{36}=\dfrac{1}{6}', '○は6マス')], 'sm'))))
    o.append(akh('⑶', 'P からたての線 → 直線 AB との交点 Q。面積＝PQ×（A と B の x の差）÷2'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], '6 cm²', calc([(r'AB:\ y=\dfrac{1}{2}x+\dfrac{1}{2}', '傾き 2/4'), (r'Q(3,\ 2),\ PQ=5-2=3', 'x＝3 を代入'), (r'\dfrac{1}{2}\times3\times(5-1)=6', '')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], '8 cm²', calc([(r'AB:\ y=x+2', ''), (r'Q(2,\ 4),\ PQ=4-0=4', 'P は Q の真下'), (r'\dfrac{1}{2}\times4\times(4-0)=8', '')], 'sm'))))
    return o


B = [
    (SETTEI + '<br>⑴　点 P が直線 AB 上にあるとき，直線 AB の式を求めなさい。（4点）', 20),
    ('次の会話文の　ア　，　イ　にあてはまる数を求めなさい。<br>Kさん「点Pが直線AB上にあるときは，3点A，B，Pを結んでできる図形が三角形にならないね。」<br>Rさん「三角形にならない点Pは　ア　個あるから，三角形になる場合は全部で　イ　通りになるね。」（4点）', 22),
    ('3点A，B，Pを結んでできる図形が三角形になる場合のうち，△ABPの面積が 6cm² 以上になる確率を，途中の説明も書いて求めなさい。（6点）', 60, cgrid(), 55),
]


def b_answers():
    o = []
    o += bk(U, '⑴', ('1次関数', '2 点を通る直線の式'), B[0][0], r'\(y=-x+5\)',
            step(1, '傾きと切片', calc([(r'\text{傾き}=\dfrac{1-4}{4-1}=\dfrac{-3}{3}=-1', 'A(1, 4) → B(4, 1)'), (r'4=-1\times1+b', 'A を代入'), (r'b=5', '')]), cgrid(lines=[(lambda x: -x + 5, '#555', None, 'y＝−x＋5')]), 52),
            kt=['傾き＝（y の差）÷（x の差）', '1点を代入して b を出す'])
    o.append(wrap(miss(['× 傾きを 1 にする → ○ 右下がりなので −1'])))
    on = {(s, 5 - s): RED for s in range(1, 5)}
    o += bk(U, '⑵', ('1次関数・確率', '三角形にならない点の数'), B[1][0], 'ア 4，イ 32',
            step(1, '直線 AB 上の点をさがす', '<p>t＝−s＋5 で、s，t が 1〜6 の整数になるもの：(1, 4)＝A，(2, 3)，(3, 2)，(4, 1)＝B の <b class="r">4 個</b>。</p>', cgrid(lines=[(lambda x: -x + 5, '#555', None, '')], hl=on), 52),
            step(2, '三角形になる場合', calc([(r'36-4=32', '全部の 36 通りからひく')])),
            kt=['直線上に P があると「つぶれた三角形」', '全部（36）−線上の点の数'])
    o.append(wrap(miss(['× A と B を数えない → ○ P＝A，P＝B のときも三角形にならない', '× 線分 AB の間だけ数える → ○ 直線 AB 上のすべて（この問題では同じ 4 個）'])))
    ok = lambda s, t: s + t >= 9
    an = toan(['P(s, t) を通り y 軸に平行な直線と直線 AB の交点を Q とすると、Q(s, −s＋5)',
               r'\(\triangle ABP=\dfrac{1}{2}\times PQ\times(4-1)=\dfrac{3}{2}PQ\) なので、\(\dfrac{3}{2}PQ\geqq6\) より PQ≧4 となる点を数える',
               'P が y＝−x＋9 の上側（線上もふくむ）：s＋t≧9 の 10 通り',
               'P が y＝−x＋1 の下側：s＋t≦1 となる目はないので 0 通り',
               r'あわせて 10 通り。目の出方は全部で 36 通りなので、確率は \(\dfrac{10}{36}=\dfrac{5}{18}\)'], '6')
    o += bk(U, '⑶', ('確率', '△ABP の面積が 6cm² 以上になる確率'), B[2][0], r'\(\dfrac{5}{18}\)',
            step(1, '面積を PQ で表す', '<p>Q は P と同じ x 座標で直線 AB の上の点。PQ を共通の底辺にすると、2つの三角形の高さの合計は A と B の x の差 4−1＝3。</p>'
                 + calc([(r'\triangle ABP=\dfrac{1}{2}\times PQ\times3=\dfrac{3}{2}PQ', ''), (r'\dfrac{3}{2}PQ\geqq6\ \Rightarrow\ PQ\geqq4', '両辺に 2/3 をかける')]), cgrid(lines=[(lambda x: -x + 5, '#555', None, '')], tri=((3, 6), (3, 2))), 58),
            step(2, 'PQ＝4 になる線をかいて数える', '<p>直線 AB を<b>上に 4</b>ずらした y＝−x＋9 と、<b>下に 4</b>ずらした y＝−x＋1（赤い点線）。その外側（線上もふくむ）に P があればよい。</p>'
                 + tbl_sum(ok, lambda s, t: s + t) + '<p>表の数は s＋t。○は s＋t が 9 以上の <b class="r">10 マス</b>。下側（s＋t≦1）はない。</p>',
                 cgrid(lines=[(lambda x: -x + 5, '#555', None, ''), (lambda x: -x + 9, RED, '5,3', ''), (lambda x: -x + 1, RED, '5,3', '')], hl={(s, t): RED for s in range(1, 7) for t in range(1, 7) if ok(s, t)}), 58),
            step(3, '確率', calc([(r'\dfrac{10}{36}=\dfrac{5}{18}', 'さいころ2回の目の出方は全部で 36 通り。2 で約分')]) + an),
            kt=['P から y 軸に平行な線 → 直線 AB との交点 Q', '面積＝PQ ×（A と B の x の差）÷ 2', '条件を満たす点を表で数える'])
    o.append(wrap(miss(['× 分母を 32（三角形になる数）にする → ○ さいころの目の出方は全部で 36 通り', '× ちょうど 6 の点を入れない → ○ 「6cm² 以上」は 6 もふくむ', '× PQ≧6 で数える → ○ 面積は PQ×3÷2。PQ≧4'])))
    return o


def blocks():
    return page(T, '本番 大問3（1次関数と確率）と同じ型', A, a_answers(), B, b_answers(), '大問3 全3問（14点）。時間のめやす 12分')
