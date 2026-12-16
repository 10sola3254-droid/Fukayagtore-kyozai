# -*- coding: utf-8 -*-
"""2022 学力検査 大問4 の類題（本番：⑴ 接線の長さ PA＝PB の証明　⑵ 2つの円と共通接線、PC の長さ）"""
from common import *   # noqa
from figs23 import ns  # noqa
import y22d
from y24d import two_tri  # noqa

U = '大問4'
T = '2022 数学（学力検査）類題プリント　大問4'


def L_(p, s, dx, dy, col='#000', size=14):
    return text((p[0] + dx, p[1] + dy), s, size, col, 'middle', 'bold')


# 円 O（半径6）と円 R（半径2）。OR＝8、OP＝12、θ＝30°
RO, RR, K = 6, 2, 17
CY = 150
PP = (25, CY)
OO = (PP[0] + 12 * K, CY)
RRc = (OO[0] - 8 * K, CY)
TH = math.asin(RO / 12)


def _foot(C, r):
    return (C[0] - r * K * math.sin(TH), C[1] - r * K * math.cos(TH))


def fig_two(stage):
    O, R, P = OO, RRc, PP
    A, A2 = _foot(O, RO), _foot(R, RR)
    Q = (R[0] + RR * K, CY)
    C = (Q[0], CY - (Q[0] - P[0]) * math.tan(TH))
    X = lerp(O, A, (RO - RR) / RO)
    end = 19 * K
    s = circle(O, RO * K) + circle(R, RR * K)
    s += line(P, (P[0] + end * math.cos(TH), CY - end * math.sin(TH))) + line(P, (P[0] + end * math.cos(TH), CY + end * math.sin(TH)))
    s += line((Q[0], 18), (Q[0], 282), '#000', 1.2)
    if stage >= 1:
        s += line(O, A, RED, 1.8) + line(R, A2, BLU, 1.8) + line(R, O, '#555', 1.4)
        s += rightmark(A, P, O, 8, RED) + rightmark(A2, P, R, 8, BLU)
    if stage == 1:
        s += dim(R, Q, '2', 24, BLU, 12, side=-1) + dim(Q, O, '6', 24, RED, 12, side=-1)
    if stage == 2:
        s += poly([R, X, O], '#fff59d', ORG, 2, 0.8) + line(R, X, ORG, 2.4) + rightmark(X, R, O, 8, ORG)
        s += L_(X, 'X', 10, 10, ORG, 13) + L_(cen(R, O), '8', 0, 16, '#000', 13) + L_(cen(X, O), '4', 10, 0, ORG, 13)
    if stage == 3:
        s += line(C, Q, GRN, 2) + L_(C, 'C', -6, -10, GRN)
        s += tick(A2, C, 1, GRN) + tick(C, Q, 1, GRN) + tick(C, A, 1, GRN)
    if stage == 4:
        s += poly([P, A, O], '#bbdefb', 'none', 0, 0.45) + line(P, A, RED, 3) + L_(cen(P, A), 'PA', -4, -14, RED, 13)
    s += dot(O, 3) + dot(R, 3) + L_(O, 'O', 10, -4) + L_(R, 'R', -2, -10) + L_(P, 'P', -8, -10) + L_(A, 'A', 6, -10) + L_(Q, 'Q', 9, 14)
    if stage >= 2:
        s += L_(A2, "A'", -6, -10, BLU, 13)
    if stage != 3:
        s += L_(C, 'C', -6, -10, '#000', 13)
    s += L_((Q[0], 16), 'n', 9, 6, '#000', 13) + L_((P[0] + end * math.cos(TH), CY - end * math.sin(TH)), 'ℓ', 8, 4, '#000', 13) + L_((P[0] + end * math.cos(TH), CY + end * math.sin(TH)), 'm', 8, 4, '#000', 13)
    return ns(svg(360, 300, s))


def fig_line2(stage):
    """直線 ℓ に接し、たがいに外接する半径 4 と 1 の円"""
    k = 22
    y = 175
    O = (70 + 0, y - 4 * k)
    R = (O[0] + 4 * k, y - 1 * k)   # OR の水平距離 4（＝2√(4×1)）
    A, A2 = (O[0], y), (R[0], y)
    s = line((20, y), (260, y), '#000', 1.4) + circle(O, 4 * k) + circle(R, 1 * k)
    if stage >= 1:
        X = (O[0], R[1])
        s += line(O, A, RED, 1.6) + line(R, A2, BLU, 1.6) + line(O, R, '#555', 1.4)
        s += poly([O, X, R], '#fff59d', ORG, 2, 0.8) + rightmark(X, O, R, 8, ORG) + L_(X, 'X', -10, 4, ORG, 13)
        s += L_(cen(O, R), '5', 6, -8, '#000', 13) + L_(cen(O, X), '3', -10, 0, ORG, 13)
    s += dot(O, 3) + dot(R, 3) + L_(O, 'O', -10, -6) + L_(R, 'R', 10, -6) + L_(A, 'A', 0, 16) + L_(A2, "A'", 0, 16) + L_((260, y), 'ℓ', 6, -6, '#000', 13)
    return ns(svg(280, 200, s))


A = [
    ('⑴', '接線と半径は垂直 → 直角三角形の合同', [
        ('直角三角形の合同条件を2つ書きなさい。', 22),
        ('円Oの外の点Pから円Oに接線をひき，接点をAとします。円Oの半径が5cm，OP＝13cm のとき，PA の長さを求めなさい。', 22)]),
    ('⑵', '2つの円の共通接線・相似', [
        ("下の図のように，半径4cmの円Oと半径1cmの円Rが外側で接し，どちらも直線ℓに接しています。ℓとの接点をそれぞれA，A'とするとき，AA' の長さを求めなさい。", 30, fig_line2(0), 38),
        ('△ABC の辺 AB 上に点 D，辺 AC 上に点 E があり，DE∥BC です。AD＝2cm，DB＝3cm，DE＝4cm のとき，BC の長さを求めなさい。', 24)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '接点を通る半径は接線に垂直（90°）')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], '下の2つ', '<p>① <b>斜辺と1つの鋭角</b>がそれぞれ等しい<br>② <b>斜辺と他の1辺</b>がそれぞれ等しい</p><p class="g">どちらも「斜辺」が入る。</p>'),
                   ac('⑴-2', Q['⑴-2'], '12 cm', calc([(r'\angle OAP=90^\circ', '接線と半径は垂直'), (r'PA^2+5^2=13^2', '底辺²＋高さ²＝斜辺²'), (r'PA^2=169-25=144,\ PA=12', '')], 'sm'))))
    o.append(akh('⑵', '中心から半径に垂線 → 直角三角形で三平方。平行なら相似'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], '4 cm', calc([(r'OR=4+1=5', '外側で接する → 半径の和'), (r'OX=4-1=3', ''), (r'RX^2+3^2=5^2,\ RX=4', "AA'＝RX")], 'sm')),
                   ac('⑵-2', Q['⑵-2'], '10 cm', calc([(r'AD:AB=2:5', 'AB＝2＋3'), (r'DE:BC=2:5', '△ADE∽△ABC'), (r'2\times BC=4\times5,\ BC=10', '外×外＝内×内')], 'sm'))))
    return o


B = [
    ('下の図のように，点Oを中心とする円Oの外の点Pから円Oに2本の接線をひき，接点をそれぞれA，Bとします。このとき，∠APO＝∠BPO であることを証明しなさい。（6点）', 70, y22d.fig41(0), 60),
    ('下の図のように，点Pからひいた2本の直線ℓ，mに接し，円Oに点Qで接する円の中心をRとします。また，点Qを通る円Oと円Rの共通の接線をnとし，ℓとnとの交点をCとします。円Oの半径が6cm，円Rの半径が2cmであるとき，線分PCの長さを求めなさい。（5点）', 60, fig_two(0), 70),
]


def b_answers():
    o = []
    pf = ('<div class="pf">△APO と △BPO において<br>'
          '円の接線は接点を通る半径に垂直だから<br>∠PAO＝∠PBO＝90°　…<span class="no">①</span><br>'
          '円 O の半径だから　AO＝BO　…<span class="no">②</span><br>'
          '共通な辺だから　PO＝PO　…<span class="no">③</span><br>'
          '①，②，③より<span class="rs">（直角三角形の斜辺と他の1辺がそれぞれ等しい）</span><br>'
          '△APO≡△BPO<br>'
          '合同な図形の対応する角は等しいから　∠APO＝∠BPO</div>')
    o += bk(U, '⑴', ('証明', '直角三角形の合同 → 対応する角'), B[0][0], '下の「証明」',
            step(1, '補助線 OA，OB，OP をひいて2つの三角形をつくる', '<p>△APO（黄）と △BPO（青）。接線と半径は垂直なので、どちらも<b>直角三角形</b>。斜辺はどちらも PO。</p>', y22d.fig41(1), 60),
            step(2, '等しいものに印をつける', '<p><span class="r">直角</span> ∠PAO＝∠PBO＝90°　｜ OA＝OB（半径）　｜ <span class="g">共通</span> PO＝PO（斜辺）</p><p>→ <b>斜辺と他の1辺</b>がそれぞれ等しい。</p>'),
            step(3, '証明のテンプレに入れる', pf),
            fig=y22d.fig41(0), fw=48, kt=['接点と中心を結ぶ（半径⊥接線）', '直角三角形の合同条件（斜辺と他の1辺）', '合同 → 対応する角（辺）が等しい'])
    o.append(wrap(miss(['× 「2辺とその間の角」と書く → ○ 直角は 2 辺の間の角ではない。直角三角形の合同条件を使う', '× 最後の「∠APO＝∠BPO」を書き忘れる → ○ 合同のあと、対応する角が等しいと書く'])))
    o += bk(U, '⑵', ('三平方の定理', '2つの円に接する直線（共通接線）'), B[1][0], r'\(4\sqrt{3}\) cm',
            step(1, '半径をひいて長さを書きこむ', "<p>ℓ と円 R の接点を A' とする。OA と RA' はどちらも ℓ に垂直なので平行。RO＝2＋6＝8（2つの円は Q で接する）。</p>", fig_two(1), 66),
            step(2, "直角三角形 RXO で A'A を求める", calc([(r'OX=6-2=4', "XA＝RA'＝2 だから"), (r'RX^2+4^2=8^2', '底辺²＋高さ²＝斜辺²'), (r'RX^2=64-16=48', '')]) + rladder(48)
                 + calc([(r"A'A=RX=4\sqrt3", "四角形 A'AXR は長方形")]), fig_two(2), 66),
            step(3, "C は A'A の中点", "<p>C から円 R へひいた接線 CA'，CQ は等しい。C から円 O へひいた接線 CQ，CA も等しい。</p>"
                 + calc([(r"CA'=CQ=CA", '1点から円へひいた2本の接線の長さは等しい'), (r"CA=\dfrac{4\sqrt3}{2}=2\sqrt3", "A'A の半分")]), fig_two(3), 66),
            step(4, '相似で PA を求めて、PC を出す', '<p>RX∥PA なので △OXR∽△OAP（相似比 OX：OA＝4：6＝2：3）。</p>'
                 + calc([(r'RX:PA=2:3', ''), (r'4\sqrt3:PA=2:3', ''), (r'2\times PA=4\sqrt3\times3', '外×外＝内×内'), (r'PA=6\sqrt3', ''), (r'PC=PA-CA=6\sqrt3-2\sqrt3=4\sqrt3', '')]), fig_two(4), 66),
            kt=["半径と接線は垂直 → OA∥RA'", 'R から OA に垂線 → 直角三角形で三平方', '接線の長さは等しい → C は中点', '相似で PA、PC＝PA−CA'])
    o.append(wrap(miss(['× OX を 6＋2 にする → ○ OX＝OA−XA＝6−2＝4', "× PC＝PA とする → ○ C は A と A' のまん中。PA から CA をひく"])))
    return o


def blocks():
    return page(T, '本番 大問4（円と接線の証明・共通接線）と同じ型', A, a_answers(), B, b_answers(), '大問4 全2問（11点）。時間のめやす 10分')
