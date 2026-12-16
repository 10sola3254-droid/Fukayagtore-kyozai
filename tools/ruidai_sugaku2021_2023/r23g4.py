# -*- coding: utf-8 -*-
"""2023 学力検査 大問4 の類題（本番：直方体と動く点P　⑴ 展開図で最短　⑵ 二等辺三角形の証明　⑶ 切り口で分けた立体の表面積）
B：底面1辺6cm、高さ10cmの直方体、AI＝4cm"""
from common import *   # noqa
from figs23 import ns  # noqa
import y23d as D

U = '大問4'
T = '2023 数学（学力検査）類題プリント　大問4'
K = 17   # 1cm の長さ（px）


def lab(p, s, dx, dy, col='#000', size=14, w='normal'):
    return text((p[0] + dx, p[1] + dy), s, size, col, 'middle', w)


def BX():
    P = D.box_pts((40, 250), 6 * K, 10 * K, 58, -40)
    P['I'] = lerp(P['A'], P['E'], 0.4)
    return P


def fig_b(stage=0, t=None):
    P = BX()
    s = ''
    Pp = lerp(P['B'], P['F'], t / 10) if t is not None else None
    if stage == 'cut':
        s += poly([P['I'], Pp, P['C'], P['D']], '#ffcdd2', RED, 2, 0.75)
    if stage == 'tri':
        s += poly([P['E'], Pp, P['G']], '#bbdefb', BLU, 2.2, 0.6)
    s += D.boxdraw(P)
    s += dot(P['I'], 4) + lab(P['I'], 'I', -12, 4)
    if Pp:
        s += dot(Pp, 4.5, RED) + lab(Pp, 'P', 12, 2, RED, 14, 'bold')
        if stage == 'path':
            s += line(P['I'], Pp, RED, 2.6) + line(Pp, P['G'], RED, 2.6)
    if stage == 0:
        s += dim(P['A'], P['I'], '4cm', 14, BLU, 13, toward=(-1, 0)) + dim(P['A'], P['B'], '6cm', 14, '#333', 13, toward=(0, -1))
        s += dim(P['F'], P['G'], '6cm', 12, '#333', 13, toward=(1, 1)) + dim(P['B'], P['F'], '10cm', 30, '#333', 13, toward=(1, 0))
    return ns(svg(250, 290, s))


def net(stage):
    k = 15
    x0, y0 = 30, 30
    Pt = lambda x, y: (x0 + x * k, y0 + y * k)
    A, B, C = Pt(0, 0), Pt(6, 0), Pt(12, 0)
    E, F, G = Pt(0, 10), Pt(6, 10), Pt(12, 10)
    I = Pt(0, 4)
    s = poly([A, B, F, E], '#e3f2fd', '#000', 1.6) + poly([B, C, G, F], '#e8f5e9', '#000', 1.6)
    for p_, nm, dx, dy in ((A, 'A', -10, -6), (B, 'B', 0, -10), (C, 'C', 10, -6), (E, 'E', -10, 10), (F, 'F', 0, 16), (G, 'G', 10, 10)):
        s += lab(p_, nm, dx, dy)
    s += dot(I, 4) + lab(I, 'I', -12, 4)
    s += dim(A, B, '6', 14, '#333', 13, toward=(0, -1)) + dim(B, C, '6', 14, '#333', 13, toward=(0, -1))
    s += dim(A, I, '4', 24, BLU, 13, toward=(-1, 0)) + dim(I, E, '6', 24, BLU, 13, toward=(-1, 0))
    if stage >= 1:
        Pp = Pt(6, 7)
        s += line(I, G, RED, 2.6) + dot(Pp, 5, RED) + lab(Pp, 'P', 13, -6, RED, 15, 'bold')
    if stage >= 2:
        Kk, Q = Pt(12, 4), Pt(6, 4)
        s += line(I, Kk, ORG, 1.6, '5,3') + dot(Q, 3.5, ORG) + lab(Q, 'Q', -11, -7, ORG, 13, 'bold') + lab(Kk, 'K', 12, 4, ORG, 13, 'bold')
        s += line(Kk, G, ORG, 3) + line(Q, Pt(6, 7), ORG, 3)
        s += lab(cen(Kk, G), '6', 12, 4, ORG, 14, 'bold') + lab(cen(Q, Pt(6, 7)), '3', 10, 4, ORG, 14, 'bold')
    return ns(svg(250, 210, s))


def two():
    k = 20
    s = ''
    for i, (nm, fill) in enumerate([('E', '#bbdefb'), ('G', '#ffe0b2')]):
        x0 = 30 + i * 170
        F_, X, Pp = (x0, 120), (x0 + 6 * k, 120), (x0, 120 - 4.5 * k)
        s += poly([F_, X, Pp], fill, '#000', 1.8, 0.8) + rightmark(F_, X, Pp, 10)
        s += lab(F_, 'F', -10, 12, '#000', 15) + lab(X, nm, 10, 12, '#000', 15) + lab(Pp, 'P', -10, -4, '#000', 15)
        s += tick(F_, X, 1, RED) + tick(F_, Pp, 2, GRN)
        s += lab(cen(F_, X), '6cm', 0, 18, RED, 13, 'bold')
    s += text((185, 90), '≡', 26, '#000', 'middle', 'bold')
    return ns(svg(360, 145, s))


def side(stage):
    k = 16
    x0, y0 = 40, 22
    Pt = lambda x, y: (x0 + x * k, y0 + y * k)
    A_, D_, E_, H_ = Pt(0, 0), Pt(6, 0), Pt(0, 10), Pt(6, 10)
    I = Pt(0, 4)
    s = poly([A_, I, D_], '#bbdefb', 'none', 0, 0.8) + poly([I, E_, H_, D_], '#ffe0b2', 'none', 0, 0.8)
    s += poly([A_, D_, H_, E_], 'none', '#000', 1.6) + line(I, D_, RED, 2.6)
    for p_, nm, dx, dy in ((A_, 'A', -10, -4), (D_, 'D', 10, -4), (E_, 'E', -10, 10), (H_, 'H', 10, 10), (I, 'I', -10, 4)):
        s += lab(p_, nm, dx, dy)
    s += dim(A_, I, '4', 22, BLU, 13, toward=(-1, 0)) + dim(I, E_, '6', 22, BLU, 13, toward=(-1, 0))
    s += dim(A_, D_, '6', 14, '#333', 13, toward=(0, -1)) + dim(D_, H_, '10', 18, '#333', 13, toward=(1, 0))
    if stage >= 1:
        s += lab(cen(A_, I, D_), '72', -6, 6, BLU, 13, 'bold') + lab(cen(I, E_, H_, D_), '台形', 0, 10, ORG, 13, 'bold')
    if stage >= 2:
        s += dim(I, D_, '2√13', 12, RED, 13, toward=(1, 1))
    return ns(svg(200, 220, s))


A = [
    ('⑴', '展開図で最短の長さ', [
        ('直方体ABCD－EFGH で，AB＝3cm，BC＝5cm，AE＝4cm です。頂点Aから辺BF上の点Pを通って頂点Gまで糸をかけます。糸の長さがもっとも短くなるときの長さを求めなさい。', 30),
        ('1辺6cmの立方体ABCD－EFGHで，頂点Aから辺BF上の点Pを通って頂点Gまで糸をかけます。糸の長さがもっとも短くなるときのBPの長さを求めなさい。', 30)]),
    ('⑵', '合同から二等辺三角形を言う', [
        ('正方形ABCDの対角線BD上に点Pをとります。△ABP≡△CBP を証明し，PA＝PC であることを示しなさい。', 40),
        ('AB＝AC の二等辺三角形ABCで，辺BCの中点をMとします。△ABM≡△ACM を証明しなさい。', 40)]),
    ('⑶', '切り口の長さ・立体の体積と表面積', [
        ('1辺6cmの立方体を，4点B，D，H，Fを通る平面で切ってできる2つの立体のうちの1つの表面積を求めなさい。', 30),
        ('直方体で，AD＝4cm，AI＝3cm，∠IAD＝90°です。線分IDの長さを求めなさい。また，△AIDを底面とし，高さが5cmの三角柱の体積を求めなさい。', 30)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '2つの面を平らに広げて、まっすぐ結ぶ')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], m(r'4\sqrt5\ \text{cm}'), calc([(r'\text{横}=3+5=8,\ \text{たて}=4', '面 ABFE と BFGC を広げる'), (r'AG^2=8^2+4^2=80', '底辺² ＋ 高さ² ＝ 斜辺²'), (r'AG=\sqrt{80}=4\sqrt5', '')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], '3cm', calc([(r'\text{横}=12,\ \text{たて}=6', ''), (r'BP=6\times\dfrac{6}{12}=3', 'BF は横のまん中')], 'sm'))))
    o.append(akh('⑵', '2つの三角形をぬき出す → 等しい辺・角 → 合同条件'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], '下の証明', '<div class="pf" style="font-size:9.5pt">△ABP と △CBP において<br>AB＝CB（正方形の辺）…①<br>BP＝BP（共通）…②<br>∠ABP＝∠CBP＝45°（正方形の対角線）…③<br>①②③より 2組の辺とその間の角がそれぞれ等しいので △ABP≡△CBP<br>よって PA＝PC</div>'),
                   ac('⑵-2', Q['⑵-2'], '下の証明', '<div class="pf" style="font-size:9.5pt">△ABM と △ACM において<br>AB＝AC（仮定）…①<br>BM＝CM（M は中点）…②<br>AM＝AM（共通）…③<br>①②③より 3組の辺がそれぞれ等しいので △ABM≡△ACM</div>')))
    o.append(akh('⑶', '切り口の長さは三平方、表面積は面を1枚ずつ'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], m(r'(108+36\sqrt2)\ \text{cm}^2'), calc([(r'\text{直角二等辺三角形}\ 18\times2=36', '上と下'), (r'\text{正方形}\ 36\times2=72', '側面2枚'), (r'BD=6\sqrt2,\ \ 6\sqrt2\times6=36\sqrt2', '切り口')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], m(r'ID=5\ \text{cm},\ 30\ \text{cm}^3'), calc([(r'ID^2=3^2+4^2=25', ''), (r'ID=5', ''), (r'\dfrac{1}{2}\times3\times4\times5=30', '底面積×高さ')], 'sm'))))
    return o


B = [
    ('右の図のような，1辺の長さが6cmの正方形を底面とし，高さが10cmの直方体ABCD－EFGHがあり，辺AE上にAI＝4cmとなる点Iをとります。点Pが頂点Bを出発して毎秒1cmの速さで辺BF上を頂点Fまで動くとき，IP＋PGの長さが最も短くなるのは，点Pが頂点Bを出発してから何秒後か求めなさい。（4点）', 30, fig_b(0), 48),
    ('頂点Bを出発した後の点Pについて，△EPGは二等辺三角形になることを証明しなさい。（6点）', 50, fig_b('tri', 6), 44),
    ('頂点Bを出発してから4秒後の点Pについて，3点I，P，Cを通る平面で直方体を切ったときにできる2つの立体のうち，体積が大きい方の立体の表面積を求めなさい。（6点）', 50, fig_b('cut', 4), 44),
]


def b_answers():
    o = []
    o += bk(U, '⑴', ('空間図形', '展開図で最短の長さ'), B[0][0], '7秒後',
            step(1, '面 ABFE と面 BFGC を広げ、I と G をまっすぐ結ぶ', '<p>折れ線より<b>まっすぐな線がいちばん短い</b>。BF との交点が P。</p>', net(1), 62),
            step(2, '相似で BP を求める', '<p>I から右に線（Q，K）をひき、△IQP と △IKG をくらべる（同じ形）。</p>' + calc([(r'IK=12,\ KG=10-4=6', ''), (r'IQ=6\ \text{は}\ IK\ \text{の半分}', 'BF は横のまん中'),
                                                                                                      (r'QP=6\times\dfrac{1}{2}=3', ''), (r'BP=4+3=7', 'BQ＝AI＝4'), (r'7\div1=7\ \text{秒後}', '毎秒1cm')]), net(2), 62),
            fig=fig_b(0), fw=44, kt=['通る2つの面を平らに広げる', 'まっすぐ結ぶ線が最短', '相似（同じ形）で BP を出す'])
    o.append(wrap(miss(['× BP＝4（I と同じ高さ）→ ○ まっすぐ結ぶと BF を 7 の所で通る'])))
    pf = ('<div class="pf">△EFP と △GFP において<br>EF＝GF　<span class="rs">（正方形EFGHの辺）</span>　…<span class="no">①</span><br>'
          'FP＝FP　<span class="rs">（共通）</span>　…<span class="no">②</span><br>∠EFP＝∠GFP＝90°　<span class="rs">（直方体の側面は長方形）</span>　…<span class="no">③</span><br>'
          '①，②，③より<span class="rs">（2組の辺とその間の角がそれぞれ等しい）</span><br>△EFP≡△GFP<br>合同な図形の対応する辺は等しいので　EP＝GP<br>したがって，△EPG は二等辺三角形である。</div>')
    o += bk(U, '⑵', ('証明', '二等辺三角形であることの証明'), B[1][0], '下の証明',
            step(1, 'EP と GP をふくむ2つの三角形をぬき出し、向きをそろえる', '<div style="width:85mm">' + two() + '</div>' + '<p><span class="r">｜</span> EF＝GF　<span style="color:%s">｜｜</span> FP は共通　∠EFP＝∠GFP＝90°</p>' % GRN),
            step(2, '証明のテンプレに入れる', pf),
            fig=fig_b('tri', 6), fw=40, kt=['EP＝GP を言う → △EFP と △GFP の合同', '理由は（ ）に書く', '最後に「二等辺三角形である」まで'])
    faces = [('台形 IEHD', r'\dfrac{(6+10)\times6}{2}=48', '前と後ろ2枚 → 96'), ('正方形 EFGH（底面）', r'6\times6=36', ''), ('正方形 IEFP', r'6\times6=36', 'IE＝PF＝6'),
             ('長方形 DHGC', r'10\times6=60', ''), ('長方形 IPCD（切り口）', r'2\sqrt{13}\times6=12\sqrt{13}', '')]
    tb = '<table class="grid" style="font-size:11pt"><tr><th>面</th><th>面積</th><th></th></tr>%s</table>' % ''.join('<tr><td>%s</td><td>\\(%s\\)</td><td>%s</td></tr>' % f for f in faces)
    o += bk(U, '⑶', ('空間図形', '切り口で分けた立体の表面積'), B[2][0], m(r'(228+12\sqrt{13})\ \text{cm}^2'),
            step(1, '切り口を見つける', calc([(r'BP=4=AI', '4秒後')]) + '<p>I と P は同じ高さ → 切り口は <b class="r">長方形 IPCD</b>。</p>', fig_b('cut', 4), 44),
            step(2, '横から見て体積の大きい方を決める', calc([(r'\text{上}=\dfrac{1}{2}\times4\times6\times6=72', '△AID × 奥行き6'), (r'\text{全体}=6\times6\times10=360', ''), (r'\text{下}=360-72=288', '大きいのは下')]), side(1), 46),
            step(3, '切り口 ID の長さ', calc([(r'ID^2=4^2+6^2=52', '底辺² ＋ 高さ² ＝ 斜辺²'), (r'ID=\sqrt{52}=2\sqrt{13}', '')]) + rladder(52), side(2), 46),
            step(4, '面を1枚ずつたす', tb + calc([(r'96+36+36+60+12\sqrt{13}=228+12\sqrt{13}', '√ のある数とない数はまとめない')])),
            kt=['切り口の形を決める', '横から見た図で体積をくらべる', '面を1枚ずつ表にしてたす'])
    o.append(wrap(miss(['× 台形を1枚しか数えない → ○ 前と後ろの2枚', '× 切り口の面を入れ忘れる → ○ IPCD も表面'])))
    return o


def blocks():
    return page(T, '本番 大問4（直方体と動く点）と同じ型', A, a_answers(), B, b_answers(), '大問4 全3問（16点）。時間のめやす 15分')
