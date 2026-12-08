# -*- coding: utf-8 -*-
"""2024 学校選択 大問5 の類題（本番：容器を傾ける　⑴残った水の体積（学力検査4⑴と同じ）　⑵45°傾けたときの水面の高さ）"""
from common import *   # noqa
from kit import L
import r24g4 as G

U = '大問5'
T = '2024 数学（学校選択）類題プリント　大問5'

CO, SI = math.sqrt(2) / 10, 7 * math.sqrt(2) / 10   # cos φ, sin φ（AF が床と45°）


def W(u, v):
    return (u * CO - v * SI, u * SI + v * CO)


Fw, Ew, Bw, Aw = W(0, 0), W(6, 0), W(0, 8), W(6, 8)
h = Bw[1]
Pw, Qw, Rw = (Aw[0], 0), (Aw[0], h), (Bw[0], 0)
Xw = (Ew[0] * h / Ew[1], h)
K = 22


def S(p):
    return (215 + p[0] * K, 225 - p[1] * K)


def fig45(stage=0):
    F, E, B, A, P, Q, R, X = map(S, (Fw, Ew, Bw, Aw, Pw, Qw, Rw, Xw))
    s = line((10, 225), (290, 225), '#000', 1.4) + text((286, 217), '床', 12, '#555', 'end')
    if stage >= 1:
        s += poly([F, B, X], '#bbdefb', 'none', 0, 0.9) + line((B[0] - 10, B[1]), (X[0] + 30, X[1]), BLU, 1.8)
    s += poly([A, B, F, E], 'none', '#000', 1.8) + line(A, F, '#000', 1.2, '4,3')
    s += line(A, P, RED, 1.4, '4,3') + rightmark(P, A, F, 7)
    s += angmark(F, (F[0] - 40, F[1]), A, 26, '#000', 1.2, label='45°', lsize=12)
    if stage >= 2:
        s += poly([A, B, Q], '#fff59d', ORG, 1.6, 0.8) + poly([F, B, R], '#c8e6c9', GRN, 1.6, 0.6) + line(B, R, GRN, 1.6)
        s += dot(R, 3) + L(R, 'R', -4, 16, 12)
    s += dot(P, 3) + L(P, 'P', 4, 16, 12) + dot(Q, 3) + L(Q, 'Q', 10, -4, 12)
    s += L(A, 'A', 0, -8) + L(B, 'B', -12, 0) + L(F, 'F', 6, 16) + L(E, 'E', 12, 0)
    return svg(300, 245, s)


A = [
    G.A[0],
    ('⑵', '45°の直角三角形・相似な直角三角形', [
        ('斜辺が10cmの，45°の角をもつ直角三角形の，等しい2辺の長さを求めなさい。', 14),
        ('直角三角形ABQ と FBR は相似で，AB：FB＝3：4 です。FR＝12cm のとき，AQ の長さを求めなさい。', 14)]),
]


def a_answers():
    Q = AQ(A)
    o = G.a_answers()[:2]
    o.append(akh('⑵', '1：1：√2 と、相似比'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], m(r'5\sqrt2\ \text{cm}'), calc([(r'\dfrac{10}{\sqrt2}=\dfrac{10\sqrt2}{2}=5\sqrt2', '有理化')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], '9cm', calc([(r'AQ=\dfrac{3}{4}FR=\dfrac{3}{4}\times12=9', '')], 'sm'))))
    return o


B = [
    G.B[0],
    ('辺FGを床につけたまま，線分AFが床と45°になるように容器をさらに傾けて，水をこぼしました。点Aから床に垂線をひき，床との交点をP，水面と線分APとの交点をQとするとき，床から水面までの高さPQを求めなさい。（6点）', 60, fig45(0), 56),
]


def b_answers():
    src = G.b_answers()
    cut = [i for i, x in enumerate(src) if 'class="hd"' in x]
    o = [x.replace('大問4⑴', '大問5⑴') for x in src[cut[0]:cut[1]]]
    o += bk(U, '⑵', ('空間図形', '容器を 45° 傾けたときの水面の高さ'), B[1][0], m(r'\dfrac{4\sqrt2}{5}\ \text{cm}'),
            step(1, '水面は B を通る水平線', '<p>ふちの A と B では B の方が低いので、水は B からこぼれる。水面は B を通る水平線 → PQ は B の高さ。これを h とする。</p>', fig45(1), 56),
            step(2, 'AP を出す', calc([(r'AF=\sqrt{6^2+8^2}=10', '△ABF で三平方'), (r'AP=FP=\dfrac{10}{\sqrt2}=5\sqrt2', '45° の直角三角形 AFP')])),
            step(3, '△ABQ∽△FBR（相似比 3：4）', calc([(r'\angle AQB=\angle FRB=90^\circ', 'R は B から床への垂線の足'), (r'AB:FB=6:8=3:4', ''), (r'BQ=\dfrac{3}{4}BR=\dfrac{3}{4}h', '')]), fig45(2), 56),
            step(4, 'h の式をつくって解く', calc([(r'AQ=AP-PQ=5\sqrt2-h', ''), (r'FR=FP+PR=5\sqrt2+\dfrac{3}{4}h', 'PR＝QB'), (r'5\sqrt2-h=\dfrac{3}{4}\left(5\sqrt2+\dfrac{3}{4}h\right)', 'AQ＝¾FR'),
                                                   (r'80\sqrt2-16h=60\sqrt2+9h', '両辺に 16 をかける'), (r'25h=20\sqrt2\quad h=\dfrac{4\sqrt2}{5}', '')]) + miss(['× 水面を E を通る線にする → ○ 低い B からこぼれる', '× 相似比を 6：8 のまま使わない → ○ 3：4 にそろえる'])),
            fig=fig45(0), fw=50, kt=['水面は低い方のふち B を通る', 'AP は 45° の直角三角形で', '△ABQ∽△FBR で AQ を h の式に'])
    return o


def blocks():
    return page(T, '本番 大問5（空間図形・容器を傾ける）と同じ型', A, a_answers(), B, b_answers(), '大問5 全2問（12点）。時間のめやす 15分')
