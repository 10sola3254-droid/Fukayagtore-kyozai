# -*- coding: utf-8 -*-
"""2021 学力検査 大問4 の類題（本番：⑴ △ABC∽△ACD の証明　⑵ 角の二等分線と BE　⑶ △GFC の面積）"""
from common import *   # noqa
from figs23 import ns  # noqa
from kit import L, inter  # noqa
import math

U = '大問4'
T = '2021 数学（学力検査）類題プリント　大問4'
YEL = '#fff59d'


def _tri(ab=12.0, ac=6.0, deg=68, k=24, B=(22, 200)):
    th = math.radians(deg)
    bc = math.sqrt(ab * ab + ac * ac - 2 * ab * ac * math.cos(th))
    beta = math.acos((ab * ab + bc * bc - ac * ac) / (2 * ab * bc))
    C = (B[0] + bc * k, B[1])
    A = (B[0] + ab * k * math.cos(beta), B[1] - ab * k * math.sin(beta))
    D = lerp(A, B, 3 / 12)          # AD＝3
    E = lerp(A, B, 6 / 12)          # AE＝6（BE＝6）
    F = lerp(B, C, 2 / 3)           # BF：FC＝2：1
    G = inter(A, F, E, C)
    H = inter(A, F, D, C)
    return A, B, C, D, E, F, G, H


TA, TB, TC, TD, TE, TF, TG, TH = _tri()


def fig(stage=0, fig2=False, hh=False):
    A, B, C, D, E, F, G, H = TA, TB, TC, TD, TE, TF, TG, TH
    s = ''
    if stage in ('ab',):
        s += poly([A, B, C], YEL, 'none', 0, 0.55) + poly([A, C, D], '#bbdefb', 'none', 0, 0.8)
    if stage == 'be':
        s += poly([B, C, D], '#ffe0b2', 'none', 0, 0.6)
    if stage == 'afc':
        s += poly([A, F, C], '#bbdefb', 'none', 0, 0.6)
    if stage == 'aec':
        s += poly([A, E, C], '#c8e6c9', 'none', 0, 0.6)
    if stage == 'agc':
        s += poly([A, G, C], '#ffe0b2', 'none', 0, 0.7) + poly([G, F, C], '#ffcdd2', 'none', 0, 0.95)
    if stage == 'adh':
        s += poly([A, C, F], '#bbdefb', 'none', 0, 0.55) + poly([A, D, H], YEL, 'none', 0, 0.9)
    s += poly([A, B, C]) + line(D, C) + line(E, C)
    if stage == 'adh':
        s += angmark(A, D, H, 30, RED, 1.6) + angmark(A, H, C, 36, RED, 1.6) + angmark(D, A, H, 18, GRN, 1.8) + angmark(C, A, B, 22, GRN, 1.8)
    if fig2:
        s += line(A, F)
    if stage == 'ab':
        s += angmark(A, B, C, 24, RED, 1.8) + angmark(B, A, C, 26, GRN, 1.8) + angmark(C, A, D, 30, GRN, 1.8)
    if stage == 'be':
        s += angmark(C, D, E, 36, ORG, 1.6) + angmark(C, E, B, 42, ORG, 1.6)
        s += dim(B, E, 'BE', 14, RED, 12, away=C) + dim(E, D, 'ED', 14, BLU, 12, away=C)
    if stage in ('afc', 'aec', 'agc'):
        s += angmark(A, B, F, 40, BLU, 1.5) + angmark(A, F, C, 46, BLU, 1.5)
    if stage == 'aec':
        s += tick(A, E, 2, GRN) + tick(A, C, 2, GRN)
    s += dim(A, D, '3cm', 16, BLU, 12, away=C) + dim(A, C, '6cm', 16, BLU, 12, away=B)
    nm = [(A, 'A', 6, -8), (B, 'B', -8, 12), (C, 'C', 8, 12), (D, 'D', -11, -3), (E, 'E', -11, -3)]
    if fig2:
        nm += [(F, 'F', 0, 17), (G, 'G', -4, -10)]
    if hh:
        nm += [(H, 'H', 12, -2)]
    for p, t, dx, dy in nm:
        s += L(p, t, dx, dy, 15)
    W = int(max(TA[0], TC[0]) + 48)
    return ns(svg(W, 228, '<g transform="translate(0,0)">%s</g>' % s))


def sim_pair():
    """△ABC（黄）と △ACD（青）を向きをそろえて並べる（A→A，B→C，C→D）"""
    A, B, C = TA, TB, TC
    ub = ((B[0] - A[0]) / math.dist(A, B), (B[1] - A[1]) / math.dist(A, B))
    uc = ((C[0] - A[0]) / math.dist(A, C), (C[1] - A[1]) / math.dist(A, C))
    k = 24
    T2 = [A, (A[0] + ub[0] * 6 * k, A[1] + ub[1] * 6 * k), (A[0] + uc[0] * 3 * k, A[1] + uc[1] * 3 * k)]

    def one(T, nm, fill, sides):
        xs = [p[0] for p in T]
        ys = [p[1] for p in T]
        ox, oy = min(xs) - 24, min(ys) - 24
        Q = [(p[0] - ox, p[1] - oy) for p in T]
        o = poly(Q, fill, '#000', 1.8, 0.8)
        o += angmark(Q[0], Q[1], Q[2], 20, RED, 1.8, fill='#ffcdd2') + angmark(Q[1], Q[0], Q[2], 18, GRN, 1.8, fill='#c8e6c9')
        cx, cy = sum(q[0] for q in Q) / 3, sum(q[1] for q in Q) / 3
        for q, c in zip(Q, nm):
            dx, dy = q[0] - cx, q[1] - cy
            dd = math.hypot(dx, dy) or 1
            o += L(q, c, dx / dd * 13, dy / dd * 13 + 4, 15, '#000', 'bold')
        for (i, j, lab) in sides:
            o += dim(Q[i], Q[j], lab, 12, BLU, 12, away=Q[3 - i - j])
        return ns(svg(int(max(xs) - min(xs) + 48), int(max(ys) - min(ys) + 48), o))
    return ('<div class="tri2"><div style="width:52mm">%s</div><div style="font-size:22pt;align-self:center">∽</div><div style="width:30mm">%s</div></div>'
            % (one([A, B, C], 'ABC', YEL, [(0, 1, 'AB'), (0, 2, '6')]), one(T2, 'ACD', '#bbdefb', [(0, 1, '6'), (0, 2, '3')])))


KAKU2 = koushiki('角の二等分線と線分の比', '<p>△ABC で ∠A の二等分線が BC と D で交わるとき</p><p style="font-size:13pt"><b>BD：DC＝AB：AC</b></p>')

A = [
    ('⑴', '相似の証明（2組の角）', [
        ('△PQR と △PST（S は PQ 上，T は PR 上）で，∠PQR＝∠PTS です。△PQR∽△PTS を証明するとき，「2組の角がそれぞれ等しい」の2組はどの角とどの角ですか。', 22),
        ('相似な三角形 △ABC∽△DEF で，AB＝8，BC＝10，DE＝4 のとき，EF の長さを求めなさい。', 18)]),
    ('⑵', '角の二等分線と線分の比', [
        ('△ABC で AB＝10，AC＝6，BC＝8 です。∠A の二等分線と辺 BC の交点を D とするとき，BD の長さを求めなさい。', 20),
        ('線分 PQ＝12cm を 3：1 に分ける点を R とするとき，PR の長さを求めなさい。', 14)]),
    ('⑶', '高さが同じ三角形の面積の比', [
        ('△ABC の面積が 24cm² で，辺 BC 上の点 D が BD：DC＝1：3 のとき，△ADC の面積を求めなさい。', 18),
        ('AB＝AC の二等辺三角形 ABC で，∠A の二等分線と BC の交点を M とします。BM と MC の長さはどうなりますか。', 16)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '仮定の角＋共通な角 → 2組の角。対応する順に書く')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], '∠PQR＝∠PTS（仮定），∠QPR＝∠TPS（共通）', ''),
                   ac('⑴-2', Q['⑴-2'], 'EF＝5', calc([(r'AB:DE=8:4=2:1', '相似比'), (r'EF=10\div2=5', '')], 'sm'))))
    o.append(akh('⑵', 'BD：DC＝AB：AC → 全体を比で分ける'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], 'BD＝5', calc([(r'BD:DC=10:6=5:3', ''), (r'BD=8\times\dfrac{5}{8}=5', '')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], '9 cm', calc([(r'12\times\dfrac{3}{3+1}=9', '')], 'sm'))))
    o.append(akh('⑶', '高さが同じ → 面積の比＝底辺の比'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], '18 cm²', calc([(r'24\times\dfrac{3}{1+3}=18', '底辺の比 3：4')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], 'BM＝MC（M は BC の中点）', '<p>BM：MC＝AB：AC＝1：1。さらに AM⊥BC。</p>')))
    return o


B = [
    ('右の図1のように，△ABC の辺 AB 上に，∠ABC＝∠ACD となる点 D をとります。また，∠BCD の二等分線と辺 AB との交点を E とします。AD＝3cm，AC＝6cm であるとき，次の各問に答えなさい。<br>△ABC と △ACD が相似であることを証明しなさい。（5点）', 56, fig(0), 54),
    ('図1において，線分 BE の長さを求めなさい。（5点）', 30),
    ('右の図2のように，∠BAC の二等分線と辺 BC との交点を F，線分 AF と線分 EC との交点を G とします。△ABC の面積が 18cm² であるとき，△GFC の面積を求めなさい。（5点）', 44, fig(0, True), 54),
]


def b_answers():
    o = []
    pf = ('<div class="pf">△ABC と △ACD において<br>'
          '仮定から　∠ABC＝∠ACD　…<span class="no">①</span><br>'
          '共通な角だから　∠BAC＝∠CAD　…<span class="no">②</span><br>'
          '①，②より<span class="rs">（2 組の角がそれぞれ等しい）</span><br>'
          '△ABC∽△ACD</div>')
    o += bk(U, '⑴', ('証明', '三角形の相似（2組の角）'), B[0][0], '下の「証明」',
            step(1, '2つの三角形を見つける', '<p>△ABC（黄）と，その中の △ACD（青）。どちらも ∠A をもっている。</p>', fig('ab'), 56),
            step(2, '向きをそろえて並べる', '<p>A→A，B→C，C→D が対応（緑の角＝仮定，赤の角＝共通）。</p>' + sim_pair()),
            step(3, '証明のテンプレに入れる', pf),
            kt=['2つの三角形をぬき出し，向きをそろえて並べる', '仮定の角（緑）と共通な角（赤）', '対応する順に △ACD と書く'])
    o.append(wrap(miss(['× △ABC∽△ADC → ○ B と C，C と D が対応するので △ACD', '× 合同条件を書く → ○ 相似は「2組の角がそれぞれ等しい」'])))
    o += bk(U, '⑵', ('相似', '相似比 → 角の二等分線の比'), B[1][0], '6 cm',
            KAKU2,
            step(1, '相似から AB を求める', calc([
                (r'AB:AC=AC:AD', 'AB と AC，AC と AD が対応'),
                (r'AB:6=6:3', ''),
                (r'3\times AB=36\quad AB=12', '外側どうし＝内側どうし'),
                (r'BD=12-3=9', '')]), fig('ab'), 54),
            step(2, '角の二等分線で BE：ED', calc([
                (r'BC:CD=AC:AD=6:3=2:1', 'BC と CD も対応する辺'),
                (r'BE:ED=CB:CD=2:1', 'CE は ∠BCD の二等分線'),
                (r'BE=9\times\dfrac{2}{2+1}=6', 'BD＝9 を 2：1 に分ける')]), fig('be'), 54),
            kt=['相似比 AC：AD から AB を出す', 'CE は ∠BCD の二等分線 → BE：ED＝CB：CD', 'CB：CD も相似比'])
    o.append(wrap(miss(['× BD のかわりに AB＝12 を 2：1 に分ける → ○ 分けるのは BD＝9', '× BE：ED＝AC：AD を AD の長さで計算 → ○ 比 2：1 で BD を分ける'])))
    o += bk(U, '⑶', ('相似', '面積の比（同じ高さの三角形）'), B[2][0], m(r'\dfrac{3}{2}') + ' cm²',
            step(1, 'AF は ∠A の二等分線 → △AFC', calc([
                (r'BF:FC=AB:AC=12:6=2:1', ''),
                (r'\triangle AFC=18\times\dfrac{1}{3}=6', '高さが同じ → 底辺の比')]), fig('afc', True), 54),
            step(2, 'AE＝AC → G は EC の中点 → △AGC', calc([
                (r'AE=12-6=6=AC', '△AEC は二等辺三角形'),
                (r'\triangle AEC=18\times\dfrac{6}{12}=9', 'AE：AB＝6：12'),
                (r'\triangle AGC=9\times\dfrac{1}{2}=\dfrac{9}{2}', '頂角の二等分線 → EG＝GC')]), fig('aec', True), 54),
            step(3, '△GFC＝△AFC−△AGC', calc([(r'6-\dfrac{9}{2}=\dfrac{12}{2}-\dfrac{9}{2}=\dfrac{3}{2}', '')]), fig('agc', True), 54),
            kt=['角の二等分線 → 辺の比で面積を分ける', 'AE＝AC に気づく → 二等辺三角形の頂角の二等分線は底辺を2等分', '引き算で △GFC'])
    o.append(wrap(miss(['× △GFC を △AFC の半分とする → ○ G は AF の中点ではない', '× △AEC の底辺を BE とする → ○ AE：AB で △ABC から出す'])))
    return o


def blocks():
    return page(T, '本番 大問4（相似・平面図形）と同じ型', A, a_answers(), B, b_answers(), '大問4 全3問（15点）。時間のめやす 15分')
