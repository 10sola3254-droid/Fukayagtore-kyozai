# -*- coding: utf-8 -*-
"""2023 学校選択 大問5 の類題（本番：直方体と動く点P・Q　⑴ 展開図で最短　⑵ 切り口で分けた立体の体積　⑶ 球に接する三角形）
B：底面1辺6cm、高さ8cmの直方体、AI＝5cm、球の半径3cm"""
from common import *   # noqa
from figs23 import ns  # noqa
import y23d as D

U = '大問5'
T = '2023 数学（学校選択）類題プリント　大問5'
K = 20
R2 = math.sqrt(2)


def lab(p, s, dx, dy, col='#000', size=14, w='normal'):
    return text((p[0] + dx, p[1] + dy), s, size, col, 'middle', w)


def BX():
    P = D.box_pts((40, 220), 6 * K, 8 * K, 66, -46)
    P['I'] = lerp(P['A'], P['E'], 5 / 8)
    return P


def fig_b(stage=0, t=None):
    P = BX()
    s = ''
    if stage == 'cut':
        Pp, Q = lerp(P['B'], P['F'], t / 8), lerp(P['D'], P['H'], t / 8)
        s += poly([P['I'], Pp, P['C'], Q], '#ffcdd2', RED, 2, 0.75)
    s += D.boxdraw(P)
    s += dot(P['I'], 4) + lab(P['I'], 'I', -12, 4)
    if t is not None:
        Pp, Q = lerp(P['B'], P['F'], t / 8), lerp(P['D'], P['H'], t / 8)
        s += dot(Pp, 4.5, RED) + lab(Pp, 'P', 12, 2, RED, 14, 'bold') + dot(Q, 4.5, RED) + lab(Q, 'Q', 12, 6, RED, 14, 'bold')
        if stage == 'path':
            s += line(P['I'], Pp, RED, 2.6) + line(Pp, P['G'], RED, 2.6)
    if stage == 0:
        s += dim(P['A'], P['I'], '5cm', 14, BLU, 13, toward=(-1, 0)) + dim(P['A'], P['B'], '6cm', 14, '#333', 13, toward=(0, -1))
        s += dim(P['F'], P['G'], '6cm', 12, '#333', 13, toward=(1, 1)) + dim(P['B'], P['F'], '8cm', 30, '#333', 13, toward=(1, 0))
    if stage == 'cut':
        s += dim(P['A'], P['I'], '5', 14, BLU, 13, toward=(-1, 0)) + dim(P['B'], lerp(P['B'], P['F'], t / 8), '5/2', 14, BLU, 12, toward=(1, 0))
    return ns(svg(260, 250, s))


def net(stage):
    k = 15
    x0, y0 = 30, 30
    Pt = lambda x, y: (x0 + x * k, y0 + y * k)
    A, B, C = Pt(0, 0), Pt(6, 0), Pt(12, 0)
    E, F, G = Pt(0, 8), Pt(6, 8), Pt(12, 8)
    I = Pt(0, 5)
    s = poly([A, B, F, E], '#e3f2fd', '#000', 1.6) + poly([B, C, G, F], '#e8f5e9', '#000', 1.6)
    for p_, nm, dx, dy in ((A, 'A', -10, -6), (B, 'B', 0, -10), (C, 'C', 10, -6), (E, 'E', -10, 10), (F, 'F', 0, 16), (G, 'G', 10, 10)):
        s += lab(p_, nm, dx, dy)
    s += dot(I, 4) + lab(I, 'I', -12, 4)
    s += dim(A, B, '6', 14, '#333', 13, toward=(0, -1)) + dim(B, C, '6', 14, '#333', 13, toward=(0, -1))
    s += dim(A, I, '5', 24, BLU, 13, toward=(-1, 0)) + dim(I, E, '3', 24, BLU, 13, toward=(-1, 0))
    Pp = Pt(6, 6.5)
    s += line(I, G, RED, 2.6) + dot(Pp, 5, RED) + lab(Pp, 'P', 13, -6, RED, 15, 'bold')
    if stage >= 2:
        Kk, Q = Pt(12, 5), Pt(6, 5)
        s += line(I, Kk, ORG, 1.6, '5,3') + lab(Q, 'Q', -11, -7, ORG, 13, 'bold') + lab(Kk, 'K', 12, 4, ORG, 13, 'bold')
        s += line(Kk, G, ORG, 3) + line(Q, Pp, ORG, 3)
        s += lab(cen(Kk, G), '3', 12, 4, ORG, 14, 'bold') + lab(cen(Q, Pp), '1.5', 14, 4, ORG, 13, 'bold')
    return ns(svg(250, 180, s))


def tops():
    k = 22
    x0, y0 = 30, 30
    s = ''
    for i, (nm, hs, col) in enumerate([('立体', ('5', '5/2', '0', '5/2'), '#bbdefb'), ('180°回した同じ立体', ('0', '5/2', '5', '5/2'), '#ffe0b2')]):
        ox = i * 175
        A, B, C, Dd = (x0 + ox, y0), (x0 + ox + 6 * k, y0), (x0 + ox + 6 * k, y0 + 6 * k), (x0 + ox, y0 + 6 * k)
        s += poly([A, B, C, Dd], col, '#000', 1.6, 0.6)
        for p_, nm2, hv, dx, dy in ((A, 'A', hs[0], -10, -8), (B, 'B', hs[1], 10, -8), (C, 'C', hs[2], 10, 12), (Dd, 'D', hs[3], -10, 12)):
            s += lab(p_, nm2, dx, dy, '#000', 13) + lab(p_, hv, -dx * 2.4, -dy * 1.8, RED, 15, 'bold')
        s += lab(cen(A, C), nm, 0, 0, '#333', 11, 'bold')
    s += text((172, 95), '＋', 24, '#000', 'middle', 'bold')
    return ns(svg(360, 200, s))


def sec(stage):
    k = 22
    x0, y0 = 30, 20
    W = 6 * R2
    Pt = lambda x, y: (x0 + x * k, y0 + y * k)
    A, C, E, G = Pt(0, 0), Pt(W, 0), Pt(0, 8), Pt(W, 8)
    O, I = Pt(W / 2, 5), Pt(0, 5)
    s = poly([A, C, G, E], '#fff', '#000', 1.6) + circle(O, 3 * k, '#555', 1.6, '#f5f5f5')
    s += dot(O, 3.5) + lab(O, 'O', 10, 10, '#000', 13) + dot(I, 4) + lab(I, 'I', -12, 4)
    s += lab(A, 'A', -10, -4) + lab(C, 'C', 10, -4) + lab(E, 'E', -10, 10) + lab(G, 'G', 10, 10)
    s += line(Pt(W / 2, 0), Pt(W / 2, 8), '#bbb', 1, '3,3')
    s += dim(E, G, '6√2', 14, '#333', 12, toward=(0, 1)) + dim(A, I, '5', 16, BLU, 12, toward=(-1, 0)) + dim(I, E, '3', 16, BLU, 12, toward=(-1, 0))
    if stage >= 1:
        Tt = Pt(1.5 * R2, 5 - 1.5 * R2)
        M = Pt(W / 2, 5 - W / 2)
        s += line(I, Pt(W / 2 + 0.6, 5 - W / 2 - 0.6), RED, 2.4) + dot(M, 4.5, RED) + lab(M, 'M', 14, 0, RED, 13, 'bold')
        s += poly([I, Tt, O], '#fff59d', ORG, 1.8, 0.7) + rightmark(Tt, I, O, 8, ORG) + dot(Tt, 3.5, ORG)
        s += line(I, O, ORG, 1.8) + lab(cen(I, O), '3√2', 0, 16, ORG, 12, 'bold') + lab(cen(Tt, O), '3', 8, -2, ORG, 13, 'bold')
        s += angmark(I, O, Tt, 22, RED, 1.6, label='45°', lsize=12, lcolor=RED, ldist=34)
    return ns(svg(270, 230, s))


A = [
    ('⑴', '展開図で最短の長さ', [
        ('直方体ABCD－EFGHで，AB＝BC＝4cm，AE＝6cm です。頂点Aから辺BF上の点Pを通って頂点Gまで糸をかけるとき，糸の長さがもっとも短くなるときのBPの長さを求めなさい。', 26),
        ('直方体ABCD－EFGHで，AB＝3cm，BC＝5cm，AE＝4cm です。頂点Aから辺BF上を通って頂点Gまで糸をかけるとき，糸の長さの最小値を求めなさい。', 26)]),
    ('⑵', '同じ立体を2つ合わせて直方体にする', [
        ('底面が1辺4cmの正方形の直方体を平面で切ると，頂点A，B，C，Dの上から切り口までの長さが 6，3，0，3（cm）になりました。Aをふくむ立体の体積を求めなさい。', 22),
        ('底面が1辺5cmの正方形の直方体を平面で切ると，頂点A，B，C，Dの上から切り口までの長さが 4，2，0，2（cm）になりました。Aをふくむ立体の体積を求めなさい。', 22)]),
    ('⑶', '円の接線と直角三角形', [
        ('半径3cmの円Oの外の点Iから接線をひき，接点をTとします。IO＝5cm のとき，ITの長さを求めなさい。', 18),
        ('半径2cmの円Oの外の点Iから接線をひき，接点をTとします。IO＝2√2cm のとき，∠OIT の大きさを求めなさい。', 18)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '面を広げてまっすぐ結ぶ')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], '3cm', calc([(r'\text{横}\ 8,\ \text{たて}\ 6', ''), (r'BP=6\times\dfrac{4}{8}=3', 'BF は横のまん中')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], m(r'4\sqrt5\ \text{cm}'), calc([(r'\text{横}\ 8,\ \text{たて}\ 4', ''), (r'\sqrt{8^2+4^2}=\sqrt{80}=4\sqrt5', '')], 'sm'))))
    o.append(akh('⑵', '向かい合うすみの高さの和が同じ → 2つで直方体'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], m(r'48\ \text{cm}^3'), calc([(r'6+0=3+3=6', '2つ合わせると高さ6'), (r'4\times4\times6\div2=48', '')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], m(r'50\ \text{cm}^3'), calc([(r'4+0=2+2=4', ''), (r'5\times5\times4\div2=50', '')], 'sm'))))
    o.append(akh('⑶', '接線 ⊥ 半径 → 直角三角形'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], '4cm', calc([(r'IT^2+3^2=5^2', '底辺² ＋ 高さ² ＝ 斜辺²'), (r'IT^2=16\quad IT=4', '')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], '45°', calc([(r'IT^2+2^2=8\quad IT=2', ''), (r'IT=OT', '直角二等辺三角形 → 45°')], 'sm'))))
    return o


B = [
    ('右の図のような，1辺の長さが6cmの正方形を底面とし，高さが8cmの直方体ABCD－EFGHがあり，辺AE上にAI＝5cmとなる点Iをとります。点Pが頂点Bを出発して毎秒1cmの速さで辺BF上を頂点Fまで動くとき，IP＋PGの長さが最も短くなるのは，点Pが頂点Bを出発してから何秒後か求めなさい。（5点）', 26, fig_b(0), 48),
    ('点Pは頂点Bを出発して毎秒1cmの速さで辺BF上を頂点Fまで，点Qは頂点Dを出発して毎秒1cmの速さで辺DH上を頂点Hまで動きます。点P，Qが頂点B，Dを同時に出発してから \\(\\dfrac{5}{2}\\) 秒後の3点I，P，Qを通る平面で，直方体を切ります。このときにできる2つの立体のうち，頂点Aを含む立体の体積を，途中の説明も書いて求めなさい。（7点）', 50, fig_b('cut', 2.5), 46),
    ('底面EFGHに接するように半径3cmの球を直方体の内部に置きます。点P，Qが頂点B，Dを同時に出発してから \\(x\\) 秒後の△IPQは，球とちょうど1点で接しました。このときの \\(x\\) の値を求めなさい。（6点）', 50),
]


def b_answers():
    o = []
    o += bk(U, '⑴', ('空間図形', '展開図で最短の長さ'), B[0][0], m(r'\dfrac{13}{2}') + ' 秒後（6.5秒後）',
            step(1, '2つの面を広げて I と G をまっすぐ結ぶ', '<p>BF との交点が P。</p>', net(1), 60),
            step(2, '相似で BP', calc([(r'IK=12,\ KG=8-5=3', ''), (r'QP=3\times\dfrac{1}{2}=\dfrac{3}{2}', 'IQ は IK の半分'), (r'BP=5+\dfrac{3}{2}=\dfrac{13}{2}', 'BQ＝AI＝5')]), net(2), 60),
            fig=fig_b(0), fw=46, kt=['2つの面を広げる', 'まっすぐ結ぶ', '相似で BP'])
    o += bk(U, '⑵', ('空間図形', '切り口の下と上：立体の体積'), B[1][0], m(r'90\ \text{cm}^3'),
            step(1, '切り口が C を通ることを確かめる', '<p>上から切り口までの長さ：A は 5、B と D は 5/2。A→B で 5/2 上がり、B→C でさらに 5/2 上がる → C で 0。切り口は <b class="r">I，P，C，Q</b> を通る。</p>'
                 '<p class="g">（I と C のまん中の高さ (5＋0)÷2＝5/2 が、P と Q の高さ 5/2 と同じ）</p>', fig_b('cut', 2.5), 50),
            step(2, '同じ立体を2つ組み合わせる', '<p>A を含む立体の4すみの長さは A：5、B：5/2、C：0、D：5/2。180° 回した同じ立体を重ねると、どのすみも 5 → 底面 6×6、高さ 5 の直方体。</p><div style="width:85mm">' + tops() + '</div>'),
            step(3, '体積', calc([(r'6\times6\times5=180', '2つ分'), (r'180\times\dfrac{1}{2}=90', 'A を含む立体はその半分')])),
            toan(['5/2秒後，BP＝DQ＝5/2cm，AI＝5cm である。', '切り口の平面は頂点Cを通るので，頂点Aを含む立体の4すみの上から切り口までの長さは A：5，B：5/2，C：0，D：5/2(cm)。',
                  'この立体を2つ組み合わせると，底面が1辺6cmの正方形で高さ5cmの直方体になるから，', '求める体積は　6×6×5×1/2＝90　　答え 90cm³'], '7'),
            kt=['切り口が C を通るか確かめる', '同じ立体を2つ合わせて直方体', 'その半分'])
    o += bk(U, '⑶', ('空間図形', '球に接する三角形（断面で考える）'), B[2][0], m(r'x=5-3\sqrt2'),
            step(1, '対角線の面 AEGC で切った断面', calc([(r'AC=6\sqrt2', '1辺6の正方形の対角線'), (r'\text{中心 O の深さ}=8-3=5', '底面に接する半径3')]) + '<p>I も深さ5 → I と O は同じ高さ。IO＝AC の半分＝3√2。</p>', sec(0), 54),
            step(2, '接線と直角三角形', calc([(r'IT^2+3^2=(3\sqrt2)^2=18', '接線 ⊥ 半径'), (r'IT=3=OT', '直角二等辺三角形 → ∠OIT＝45°')]) + '<p>IM は 45° で上がる → 横に 3√2 進むと上へ 3√2。</p>', sec(1), 54),
            step(3, 'x を求める', calc([(r'\text{M の深さ}=5-3\sqrt2', ''), (r'x=5-3\sqrt2', 'M の深さ＝BP＝DQ')]) + '<p class="g">5＋3√2 は 8 をこえるので ×。</p>'),
            kt=['左右対称 → 対角線の面で切る', '接線 ⊥ 半径で直角三角形', '45° なら上がる長さ＝横の長さ'])
    o.append(wrap(miss(['× 立体のまま考える → ○ 対角線の面で切った断面で考える', '× I から接点までを 3√2 とする → ○ 3√2 は I から中心 O まで'])))
    return o


def blocks():
    return page(T, '本番 大問5（直方体と動く点）と同じ型', A, a_answers(), B, b_answers(), '大問5 全3問（18点）。時間のめやす 18分')
