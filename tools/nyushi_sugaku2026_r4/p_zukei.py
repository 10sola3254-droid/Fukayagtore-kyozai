# -*- coding: utf-8 -*-
"""大問1 後半（図形・確率・文章題・説明）"""
import math
from lib import *

U1 = '大問1'


def _circ_pts(cx, cy, r, deg):
    return (cx + r * math.cos(math.radians(deg)), cy - r * math.sin(math.radians(deg)))




# ---------- 公式の図 ----------
def fig_enshu():
    cx, cy, r = 110, 110, 85
    O = (cx, cy)
    B = _circ_pts(cx, cy, r, 215)
    C = _circ_pts(cx, cy, r, 325)
    A1 = _circ_pts(cx, cy, r, 100)
    A2 = _circ_pts(cx, cy, r, 140)
    s = circle(O, r) + arcpath(O, r, 215, 325, RED, 4)
    s += line(A1, B) + line(A1, C) + line(A2, B, '#777', 1.3) + line(A2, C, '#777', 1.3)
    s += line(O, B, BLU, 2) + line(O, C, BLU, 2)
    s += angmark(A1, B, C, 20, ORG, 1.8, fill='#ffcc80', label='●', lsize=11, lcolor=ORG, ldist=30)
    s += angmark(A2, B, C, 20, ORG, 1.8, fill='#ffcc80', label='●', lsize=11, lcolor=ORG, ldist=30)
    s += angmark(O, B, C, 16, BLU, 1.8, fill='#90caf9', label='●●', lsize=11, lcolor=BLU, ldist=-24)
    s += dot(O) + text((O[0] + 4, O[1] - 12), 'O') + text((cx, cy + r + 14), '弧BC', 12, RED, 'middle', 'bold')
    s += text((B[0] - 12, B[1] + 4), 'B') + text((C[0] + 12, C[1] + 4), 'C')
    return svg(220, 220, s)


def fig_niton():
    A, B, C = (90, 20), (25, 140), (155, 140)
    s = poly([A, B, C], '#fff', '#000', 1.8) + tick(A, B, 1, RED) + tick(A, C, 1, RED)
    s += angmark(B, A, C, 22, ORG, 1.8, fill='#ffcc80') + angmark(C, A, B, 22, ORG, 1.8, fill='#ffcc80')
    s += text((B[0] + 40, B[1] - 8), '底角', 11, ORG, 'middle', 'bold') + text((C[0] - 40, C[1] - 8), '底角', 11, ORG, 'middle', 'bold')
    s += text((A[0], A[1] - 10), '頂角', 11)
    return svg(180, 160, s)


ENSHU = koushiki('円周角の定理',
                 '<p>① 1 つの弧に対する<b>円周角</b>（●）は、その弧に対する<b>中心角</b>（●●）の<span class="r">半分</span>。</p>'
                 '<p>　→ 中心角 ＝ 円周角 × 2</p><p>② 同じ弧に対する円周角は、どこにあっても<span class="r">等しい</span>。</p>', fig_enshu(), 44)
NITON = koushiki('二等辺三角形の底角',
                 '<p>2 つの辺が等しい三角形（二等辺三角形）では、<b>底角</b>（下の 2 つの角）が<span class="r">等しい</span>。</p>'
                 '<p>円の中で、中心 O と円周上の 2 点を結ぶと、2 辺とも<b>半径</b>なので二等辺三角形になる。</p>', fig_niton(), 36)


def _sunpo(p, q, label, off, color, size=17):
    """寸法線：辺 p-q と平行な点線を外側に引き、両はしに短い線、まん中に長さ（名前）を書く"""
    import math
    L = math.hypot(q[0] - p[0], q[1] - p[1]); ux, uy = (q[0] - p[0]) / L, (q[1] - p[1]) / L; nx, ny = uy, -ux
    a = (p[0] + nx * off, p[1] + ny * off); b = (q[0] + nx * off, q[1] + ny * off)
    s = line(a, b, color, 1.2, '4 3')
    for c in (a, b): s += line((c[0] - nx * 4, c[1] - ny * 4), (c[0] + nx * 4, c[1] + ny * 4), color, 1.3)
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    w = size * len(label) * 0.62 + 4
    s += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#fff"/>' % (m[0] - w / 2, m[1] - size * 0.65, w, size * 1.3)
    return s + text(m, label, size, color, 'middle', 'bold')


def fig_sanhei():
    C, A, B = (58, 118), (58, 30), (190, 118)
    s = poly([A, B, C], '#e3f2fd', '#000', 1.8, 0.6) + rightmark(C, A, B, 11)
    s += _sunpo(C, A, '高さ', 26, BLU) + _sunpo(B, C, '底辺', 18, BLU) + _sunpo(A, B, '斜辺', 17, RED)
    return svg(232, 158, s)


SANHEI = koushiki('三平方の定理',
                  '<p>直角三角形で、直角をはさむ 2 辺を<b>底辺</b>と<b>高さ</b>、直角の向かい側の辺を<b>斜辺</b>とすると</p>'
                  '<p style="font-size:15pt;text-align:center;margin:1px 0"><b>底辺² ＋ 高さ² ＝ 斜辺²</b></p>'
                  '<p class="g">短い 2 辺をそれぞれ 2 乗してたすと、斜辺の 2 乗になる。</p>', fig_sanhei(), 44)


# ---------- ⑽ 円周角 ----------
def _circ_pts(cx, cy, r, deg):
    return (cx + r * math.cos(math.radians(deg)), cy - r * math.sin(math.radians(deg)))


def fig10(stage):
    cx, cy, r = 175, 125, 95
    A = _circ_pts(cx, cy, r, 112)
    B = _circ_pts(cx, cy, r, 196)
    C = _circ_pts(cx, cy, r, 344)
    O = (cx, cy)
    s = circle(O, r)
    s += line(A, B) + line(A, C) + line(B, C)
    if stage >= 1:
        s += line(O, B, BLU, 2.2) + line(O, C, BLU, 2.2)
        s += angmark(O, B, C, 18, BLU, 1.6, label='148°', lsize=17, lcolor=BLU, at=(cx, 262))
    else:
        s += line(O, B) + line(O, C)
    s += angmark(A, B, C, 22, RED, 1.6, label='74°', lsize=17, lcolor=RED, at=(52, 34))
    if stage >= 2:
        s += tick(O, B, 1, ORG) + tick(O, C, 1, ORG)
        s += angmark(B, O, C, 44, GRN, 1.8, fill='#a5d6a7', label='16°', lsize=17, lcolor=GRN, at=(78, 236))
        s += angmark(C, O, B, 44, GRN, 1.8, fill='#a5d6a7', label='16°', lsize=17, lcolor=GRN, at=(272, 236))
    else:
        s += angmark(B, O, C, 44, '#000', 1.4, label='x', lsize=18, at=(78, 236))
    s += dot(O) + text((O[0] + 10, O[1] - 12), 'O') + text((A[0] - 4, A[1] - 13), 'A') + text((B[0] - 13, B[1] + 4), 'B') + text((C[0] + 13, C[1] + 4), 'C')
    return svg(350, 280, s, cls='fig angfig')


def p10(no='⑽'):
    h = head('円', U1 + no, '円周角と中心角・二等辺三角形')
    h += mondai(r'右の図のように，円Oの周上に3点A，B，Cがあります。∠BAC＝74°のとき，∠OBC の大きさ \(x\) を求めなさい。（4点）', fig10(0), 66) + answer('16°')
    h += ENSHU + NITON
    h += ''
    st1 = step(1, '中心角 ∠BOC を求める', calc([(r'\angle BOC=74^\circ\times2=148^\circ', '中心角＝円周角×2')]), fig10(1), 58)
    st2 = step(2, '二等辺三角形の底角を求める', calc([
        (r'180^\circ-148^\circ=32^\circ', '三角形の内角の和 180° からひく'),
        (r'x=32^\circ\div2=16^\circ', '残りを 2 つの底角で半分ずつ'),
    ]) + '<p class="g">OB＝OC（半径）→ 底角 ∠OBC＝∠OCB</p>', fig10(2), 58)
    return problem([h, st1, st2 + miss(['× 37°（74°÷2 とした） → ○ 中心角は円周角の 2 倍', '× 148°÷2＝74° → ○ 180° からひいてから 2 でわる'])])


# ---------- ⑾ 四捨五入 ----------
def fig11():
    x0, x1 = 30, 430
    def X(v):
        return x0 + (v - 3.4) / 0.2 * (x1 - x0)
    s = line((x0 - 10, 60), (x1 + 10, 60), '#000', 1.6)
    s += '<rect x="%.1f" y="52" width="%.1f" height="16" fill="#fff59d"/>' % (X(3.45), X(3.55) - X(3.45))
    for v, lab in [(3.4, '3.4'), (3.45, '3.45'), (3.5, '3.5'), (3.55, '3.55'), (3.6, '3.6')]:
        s += line((X(v), 54), (X(v), 66)) + text((X(v), 84), lab, 14)
    s += line((X(3.45), 60), (X(3.55), 60), RED, 4)
    s += circle((X(3.45), 60), 6, RED, 2, RED) + circle((X(3.55), 60), 6, RED, 2, '#fff')
    s += text((X(3.45), 32), '3.5 になる（ふくむ●）', 13, RED) + text((X(3.55) + 10, 32), '3.6 になる（ふくまない○）', 13, BLU)
    return svg(460, 100, s)


def p11(no='⑾'):
    h = head('近似値', U1 + no, '四捨五入して 3.5 になる範囲')
    h += mondai('ある数 \\(a\\) の小数第2位を四捨五入したところ，3.5 になりました。\\(a\\) のとりうる値の範囲として最も適切なものを，次のア〜エの中から一つ選び，その記号を書きなさい。（4点）<br>'
                'ア　\\(3.45\\leqq a\\leqq3.55\\)　イ　\\(3.45\\lt a\\leqq3.55\\)　ウ　\\(3.45\\leqq a\\lt 3.55\\)　エ　\\(3.45\\lt a\\lt 3.55\\)') + answer('ウ')
    h += kata(['両はしの数を、実際に四捨五入してみる', '3.5 になる → ふくむ（≦）、3.5 にならない → ふくまない（＜）'])
    st1 = step(1, '両はしを四捨五入してみる', calc([
        (r'3.45\ \to\ 3.5', '小数第2位の 5 は切り上げ → 3.5 になる → ふくむ（≦）'),
        (r'3.55\ \to\ 3.6', '5 は切り上げ → 3.6 になってしまう → ふくまない（＜）'),
    ]) + '<p>よって　\\(3.45\\leqq a\\lt 3.55\\)　→　<span class="r">ウ</span></p>' + fig11())
    return problem([h, st1 + miss(['× ア（3.55 もふくめた） → ○ 3.55 を四捨五入すると 3.6'])], pack=True)


# ---------- ⑿ 文章題 ----------
def p12(no='⑿'):
    h = head('2次方程式の利用', U1 + no, '2乗と2倍のまちがい')
    h += mondai('ある自然数 \\(n\\) を，2乗しなければならないところを間違えて2倍したため，計算の結果は本来の結果より255だけ小さくなりました。このとき，ある自然数 \\(n\\) を求めなさい。（4点）') + answer(m('n=17'))
    h += kata([r'（本来の結果）−（まちがえた結果）＝255 の式をつくる', '因数分解で解く（255 ははしご算で素因数分解）', '自然数（1, 2, 3, …）だけを答えにする'])
    st1 = step(1, '式をつくる', calc([
        (r'\text{本来}=n^2,\quad\text{まちがい}=2n', ''),
        (r'n^2-2n=255', '本来の方が 255 大きい'),
        (r'n^2-2n-255=0', '255 を左へ移項'),
    ]))
    pairs = '<table class="grid"><tr><th>かけて 255</th><th>2 数の差</th></tr>' + ''.join(
        '<tr><td class="%s">%s</td><td class="%s">%s</td></tr>' % ('y' if d == 2 else '', p, 'y' if d == 2 else '', ('%d ← これ！' % d) if d == 2 else d)
        for p, d in [('1 × 255', 254), ('3 × 85', 82), ('5 × 51', 46), ('15 × 17', 2)]) + '</table>'
    st2 = step(2, 'かけて −255、たして −2 になる 2 数をさがす', '<p>255 を 1×〇、3×〇、5×〇… と順にさがす。たして −2 → <b>差が 2</b> の組。</p><div style="display:flex;gap:8mm;align-items:center">%s%s</div>%s' % (
        ladder(255, [3, 5]), pairs, calc([
            (r'15\times17\ \to\ (-17)\times15=-255', ''),
            (r'(-17)+15=-2', '大きい方に −'),
            (r'(n-17)(n+15)=0', ''),
        ])))
    st3 = step(3, '4回かけて確かめ、n を決める', calc([
        (r'(n-17)(n+15)=n\times n+n\times15-17\times n-17\times15', '4回かける'),
        (r'=n^2-2n-255', 'もとの式にもどった'),
        (r'n=17,\ n=-15', ''),
    ]) + '<p>n は自然数なので　\\(n=-15\\) はだめ　→　<span class="r">n＝17</span></p>')
    return problem([h, st1, st2, st3 + miss(['× n＝17, −15 の両方を答える → ○ 自然数は正の整数だけ'])])


# ---------- ⒀ 確率（樹形図） ----------
MK = {'H': ('♥', '#d32f2f'), 'D': ('♦', '#d32f2f'), 'C': ('♣', '#111')}


def card(p, lab, size=15):
    k, n = lab[0], lab[1:]
    sym, col = MK[k]
    return text(p, '<tspan fill="%s">%s</tspan><tspan fill="#111">%s</tspan>' % (col, sym, n), size, col, 'middle', 'bold')


def tree(cards, cols=2):
    groups = []
    for i, a in enumerate(cards[:-1]):
        groups.append((a, cards[i + 1:]))
    # 列にふり分け（行数がほぼ同じになるように）
    total = sum(len(g[1]) for g in groups)
    per = math.ceil(total / cols)
    colg = [[] for _ in range(cols)]
    c, cnt = 0, 0
    for g in groups:
        if cnt + len(g[1]) > per + 1 and c < cols - 1:
            c += 1
            cnt = 0
        colg[c].append(g)
        cnt += len(g[1])
    rows = max(sum(len(g[1]) for g in cg) + 0.5 * (len(cg) - 1) for cg in colg)
    rh = 22
    W = 175 * cols
    H = int(rows * rh + 20)
    s = ''
    same = diff = 0
    for ci, cg in enumerate(colg):
        x0 = 10 + ci * 175
        y = 18
        for a, leaves in cg:
            ys = [y + k * rh for k in range(len(leaves))]
            ry = (ys[0] + ys[-1]) / 2
            s += card((x0 + 18, ry), a, 16)
            for b, yy in zip(leaves, ys):
                s += line((x0 + 36, ry), (x0 + 80, yy), '#888', 1.2)
                s += card((x0 + 98, yy), b, 15)
                ok = a[0] != b[0]
                if ok:
                    diff += 1
                else:
                    same += 1
                s += text((x0 + 140, yy), '○' if ok else '×', 15, RED if ok else '#888', 'middle', 'bold')
            y = ys[-1] + rh * 1.5
    return svg(W, H, s, maxw=440), same, diff


def cards_line(cards):
    out = []
    for c in cards:
        sym, col = MK[c[0]]
        out.append('<b><span style="color:%s">%s</span>%s</b>' % (col, sym, c[1:]))
    return '　'.join(out)


def prob_cards(no, nH, pts, unit_no):
    cards = ['H%d' % i for i in range(1, nH + 1)] + ['D1', 'D2', 'C1']
    n = len(cards)
    tr, same, diff = tree(cards)
    total = same + diff
    from math import gcd
    g = gcd(diff, total)
    ans = r'\dfrac{%d}{%d}' % (diff // g, total // g)
    h = head('確率', U1 + unit_no, '2枚を同時に取り出す')
    h += mondai('ハート（♥）%d枚，ダイヤ（♦）2枚，クラブ（♣）1枚の合計%d枚のカードがあります。この%d枚のカードを箱に入れて，そこから同時に2枚を取り出すとき，2枚が異なるマークのカードである確率を求めなさい。ただし，箱の中は見えず，どのカードの取り出し方も同様に確からしいものとします。（%d点）' % (nH, n, n, pts)) + answer(m(ans))
    h += kata(['同じマークのカードも、番号をつけて区別する（♥1, ♥2 …）', '「同時に 2 枚」は順番を考えない → 樹形図は前の札より右の札とだけ組む', '全部の数と、あてはまる数（○）を数える'])
    st1 = step(1, 'カードに名前をつける', '<p style="font-size:14pt">%s</p>' % cards_line(cards) + why('同じ♥でも別のカード。区別しないと数えまちがえる。'))
    st2 = step(2, '樹形図を全部かく（○＝ちがうマーク、×＝同じマーク）',
               '<p>♥1 と ♥2 を取るのと、♥2 と ♥1 を取るのは同じ取り出し方。だから、右にある札とだけ線を結ぶ。</p>' + tr)
    st3 = step(3, '数えて確率を出す', calc([
        (r'\text{全部}=%s=%d\ \text{通り}' % ('+'.join(str(k) for k in range(n - 1, 0, -1)), total), '樹形図の枝の数'),
        (r'\text{○（ちがうマーク）}=%d\ \text{通り}' % diff, '×（同じマーク）は %d 通り' % same),
        ((r'\dfrac{%d}{%d}=%s' % (diff, total, ans)) if g > 1 else (r'\text{確率}=\dfrac{%d}{%d}' % (diff, total)), '約分する' if g > 1 else '○の数 ÷ 全部の数（これ以上約分できない）'),
    ]))
    return problem([h, st1, st2, st3 + miss(['× ♥1→♥2 と ♥2→♥1 を 2 回数える → ○ 同時に取り出すときは 1 回だけ',
                                              '× ○の数ではなく×の数を使った → ○ 聞かれているのは「異なるマーク」'])], nocol=True)


def p13(no='⒀'):
    return prob_cards(no, 3, 4, no)


def s8(no='⑻'):
    return prob_cards(no, 4, 5, no)


# ---------- 立方体（見取図） ----------
def cube_pts(o=(40, 210), a=150, dx=60, dy=-45):
    """前面左下E。上面ABCD、下面EFGH。A前左上 B前右上 C後右上 D後左上"""
    E = o
    F = (o[0] + a, o[1])
    A = (o[0], o[1] - a)
    B = (o[0] + a, o[1] - a)
    H = (E[0] + dx, E[1] + dy)
    G = (F[0] + dx, F[1] + dy)
    D = (A[0] + dx, A[1] + dy)
    C = (B[0] + dx, B[1] + dy)
    return dict(A=A, B=B, C=C, D=D, E=E, F=F, G=G, H=H)


def cube(P, hidden=True):
    s = ''
    for a, b in ['AB', 'BC', 'CD', 'DA', 'EF', 'FG', 'AE', 'BF', 'CG']:
        s += line(P[a], P[b], '#000', 1.5)
    for a, b in ['EH', 'HG', 'DH']:
        s += line(P[a], P[b], '#000', 1.2, '5,4')
    return s


def lab(P, names, off=None):
    off = off or {}
    d = dict(A=(-12, -6), B=(10, 12), C=(12, -8), D=(-10, -10), E=(-12, 8), F=(12, 10), G=(13, 4), H=(-12, -4))
    d.update(off)
    return ''.join(text((P[n][0] + d[n][0], P[n][1] + d[n][1]), n, 15) for n in names)


def fig14(stage):
    P = cube_pts((30, 205), 140, 62, -50)
    s = ''
    if stage >= 1:
        s += poly([P['A'], P['B'], P['C']], '#ffe082', ORG, 1.5, 0.7)
        s += poly([P['A'], P['B'], P['F']], '#ffcc80', ORG, 1.5, 0.7)
        s += poly([P['B'], P['C'], P['F']], '#ffd54f', ORG, 1.5, 0.5)
    s += cube(P)
    s += line(P['A'], P['C'], RED, 2.2) + line(P['A'], P['F'], RED, 2.2) + line(P['C'], P['F'], RED, 2.2)
    s += lab(P, 'ABCDEFGH')
    return svg(250, 230, s)


def fig14b():
    # 見取図と同じ向きで、三角すい B−ACF だけをぬき出す
    P = cube_pts((20, 215), 140, 62, -50)
    A, B, C, F = P['A'], P['B'], P['C'], P['F']
    s = poly([A, B, C], '#ffe082', ORG, 2, 0.9)
    s += line(A, F, '#999', 1.3) + line(C, F, '#999', 1.3) + line(B, F, RED, 3)
    s += rightmark(B, A, C, 10) + rightmark(B, A, F, 10) 
    s += text((A[0] - 12, A[1]), 'A') + text((B[0] + 6, B[1] + 14), 'B') + text((C[0] + 12, C[1]), 'C') + text((F[0] + 12, F[1] + 4), 'F')
    s += text(((A[0] + B[0]) / 2, A[1] - 12), '6', 15, BLU, 'middle', 'bold') + text(((B[0] + C[0]) / 2 + 12, (B[1] + C[1]) / 2 + 8), '6', 15, BLU, 'middle', 'bold')
    s += text((B[0] - 14, (B[1] + F[1]) / 2), '6', 15, RED, 'middle', 'bold')
    s += text((110, 230), '黄色＝底面 △ABC　赤＝高さ BF', 12)
    return svg(250, 240, s)


def p14(no='⒁'):
    h = head('空間図形', U1 + no, '立方体を切り取った三角すいの体積')
    h += mondai('右の図のような，1辺の長さが6cmの立方体ABCD−EFGHがあります。3点A，C，Fを通る平面でこの立方体を切ったとき，頂点Bを含む立体の体積を求めなさい。（4点）', fig14(0), 52) + answer(m(r'36\ \text{cm}^3'))
    h += kata(['切り取られた立体の形を見きわめる（頂点が 4 つ → 三角すい）', '底面と高さが立方体の辺になるように選ぶ', r'三角すいの体積＝\(\dfrac{1}{3}\)×底面積×高さ'])
    h += first('切り口は △ACF。B をふくむ側は、頂点が A, B, C, F の 4 つだけ。', '三角すい B−ACF と見て、底面を △ABC、高さを BF にする。')
    st1 = step(1, 'B をふくむ立体の形をつかむ', '<p>切り口 △ACF の B 側は、<b>三角すい</b>（頂点 A, B, C, F）。</p>'
               '<p>B に集まる 3 本の辺 BA, BC, BF はどれも 6cm で、たがいに垂直。</p>', fig14(1), 60)
    st2 = step(2, '見取図と同じ向きで、底面積と高さを決める', calc([
        (r'\text{底面積}=\triangle ABC=\dfrac{1}{2}\times AB\times BC', '∠B＝90°'),
        (r'=\dfrac{1}{2}\times6\times6=18', 'AB＝BC＝6'),
        (r'\text{高さ}=BF=6', 'BF⊥底面'),
    ]), fig14b(), 58)
    st3 = step(3, '体積を求める', calc([
        (r'\dfrac{1}{3}\times18\times6', ''),
        (r'=\dfrac{1}{\cancel{3}}\times\overset{6}{\cancel{18}}\times6', '18÷3＝6'),
        (r'=36\ (\text{cm}^3)', '6×6'),
    ]) + why('確かめ：立方体は 6×6×6＝216。36 はその \\(\\dfrac{1}{6}\\) で、小さい方として合う。'))
    return problem([h, st1, st2, st3 + miss([r'× 108（\(\dfrac{1}{3}\) をかけ忘れ） → ○ すいの体積は柱の \(\dfrac{1}{3}\)', '× 72（底面を正方形 6×6 にした） → ○ 底面は三角形'])])


# ---------- ⒂ 直角三角形の中の正方形 ----------
def fig15(stage):
    k = 14
    C = (30, 150)
    A = (30, 150 - 8 * k)
    B = (30 + 15 * k, 150)
    x = 120 / 23
    D = (30 + x * k, 150 - x * k)
    E = (30 + x * k, 150)
    F = (30, 150 - x * k)
    s = ''
    if stage == 2:
        s += poly([A, F, D], '#ffe082', ORG, 2, 0.8)
    s += poly([A, B, C]) + rightmark(C, A, B)
    if stage >= 1:
        s += poly([F, D, E, C], '#bbdefb', BLU, 1.8, 0.6)
    s += line(D, E) + line(D, F)
    s += text((A[0] - 12, A[1]), 'A') + text((B[0] + 10, B[1] + 6), 'B') + text((C[0] - 12, C[1] + 8), 'C') + text((D[0] + 8, D[1] - 10), 'D') + text((E[0], E[1] + 14), 'E') + text((F[0] - 12, F[1] + 6), 'F')
    s += text((C[0] - 16, (A[1] + C[1]) / 2 - 22), '8', 14, '#000') if stage == 0 else ''
    s += text(((A[0] + B[0]) / 2 + 14, (A[1] + B[1]) / 2 - 10), '17', 14)
    if stage >= 1:
        s += text(((C[0] + E[0]) / 2, C[1] + 14), 'x', 15, BLU, 'middle', 'bold') + text(((F[0] + D[0]) / 2, F[1] - 10), 'x', 15, BLU, 'middle', 'bold')
        s += text(((E[0] + B[0]) / 2, B[1] + 14), '15 − x', 13) + text((C[0] - 22, (A[1] + F[1]) / 2 + 4), '8−x', 12, ORG, 'middle', 'bold')
    if stage == 0:
        s += text(((C[0] + B[0]) / 2, B[1] + 14), '?', 14)
    return svg(270, 175, s)


def fig15sim():
    # 向きをそろえた △AFD と △ACB
    k = 9
    def tri(ox, oy, sc, la, lb, lc, l1, l2, col):
        A = (ox, oy - 8 * sc * k)
        C = (ox, oy)
        B = (ox + 15 * sc * k, oy)
        s = poly([A, B, C], col, '#000', 1.8, 0.7) + rightmark(C, A, B)
        s += text((A[0] - 10, A[1] - 6), la) + text((C[0] - 4, C[1] + 14), lc) + text((B[0] + 10, B[1] + 6), lb)
        s += text((C[0] - 20, (A[1] + C[1]) / 2 + 6), l1, 13, ORG, 'middle', 'bold') + text(((C[0] + B[0]) / 2, C[1] + 14), l2, 13, BLU, 'middle', 'bold')
        return s
    s = tri(40, 105, 0.5, 'A', 'D', 'F', '8−x', 'x', '#ffe082')
    s += tri(175, 105, 0.85, 'A', 'B', 'C', '8', '15', '#e0e0e0')
    s += text((150, 80), '∽', 22)
    return svg(310, 130, s)


def p15(no='⒂'):
    h = head('相似・三平方', U1 + no, '直角三角形の中の正方形')
    h += mondai('下の図のような，AB＝17cm，AC＝8cm，∠ACB＝90°の直角三角形ABCがあります。辺AB上に点Dをとり，Dから辺BC，ACにそれぞれ垂線をひき，辺BC，ACとの交点をそれぞれE，Fとします。四角形DECFが正方形となるとき，DEの長さを求めなさい。（4点）', fig15(0), 62) + answer(m(r'\dfrac{120}{23}\ \text{cm}'))
    h += SANHEI
    h += kata(['三平方の定理で BC を出す', '正方形の 1 辺を x とおき、まわりの長さを x で表す', '相似な三角形の辺の比で方程式をつくる'])
    h += first('正方形の 1 辺 DE がわからない。でも DF∥BC なので、小さい △AFD と大きい △ACB が相似。', '比の式をつくるために、まず BC の長さを出す。')
    st1 = step(1, '三平方の定理で BC を求める', '<div class="sflex"><div class="stx">%s</div><div>%s</div></div>' % (calc([
        (r'8^2+BC^2=17^2', '底辺²＋高さ²＝斜辺²。斜辺は AB＝17'),
        (r'BC^2=17^2-8^2', '8² を右へ移項'),
        (r'=289-64=225', ''),
        (r'BC=\sqrt{225}=\sqrt{3\times3\times5\times5}', '右のはしご算'),
        (r'=3\times5=15', '3 が 2 つ、5 が 2 つ → 3 と 5 が外へ'),
    ]), rladder(225, eq=False)))
    st2 = step(2, '正方形の 1 辺を x とおく', calc([
        (r'DE=DF=FC=CE=x', '正方形の 4 辺は等しい'),
        (r'AF=AC-FC=8-x', ''),
    ]), fig15(1), 66)
    st3 = step(3, '向きをそろえて相似な三角形を並べる', '<p>DF∥BC だから、△AFD ∽ △ACB（2組の角がそれぞれ等しい）。</p>'
               '<p>対応する辺：AF ↔ AC、FD ↔ CB</p>', fig15sim(), 76)
    st4 = step(4, '比の式を解く', calc([
        (r'AF:AC=FD:CB', ''),
        (r'(8-x):8=x:15', ''),
        (r'15(8-x)=8x', '外側どうし＝内側どうし'),
        (r'120-15x=8x', '分配法則'),
        (r'120=23x', '−15x を右へ移項'),
        (r'x=\dfrac{120}{23}', ''),
    ]))
    return problem([h, st1, st2, st3, st4 + miss(['× BC＝17−8＝9 → ○ 辺の長さは三平方の定理で求める', '× (8−x):8＝x:17（斜辺と比べた） → ○ FD に対応するのは CB'])])


# ---------- ⒃ ピザ（説明） ----------
def piece(kind, w=170, h=130):
    s = ''
    if kind == 'a':
        c, r = (85, 65), 50
        s += circle(c, r, '#000', 1.6, '#ffe0b2') + line(c, (c[0] + r, c[1]), RED, 2.4) + text((c[0] + 24, c[1] - 11), 'r', 16, RED, 'middle', 'bold')
        s += text((85, 124), 'ア：円（360°）', 12, '#000', 'middle', 'bold')
    if kind == 'i':
        c, r = (85, 95), 72
        s += '<path d="M%.1f %.1f A%.1f %.1f 0 0 1 %.1f %.1f Z" fill="#ffe0b2" stroke="#000" stroke-width="1.6"/>' % (c[0] - r, c[1], r, r, c[0] + r, c[1])
        s += line(c, (c[0] + r, c[1]), RED, 2.4) + sfrac((c[0] + 32, c[1] + 18), 3, 2, 13, RED, '', 'r')
        s += angmark(c, (c[0] + r, c[1]), (c[0], c[1] - r), 14, BLU, 1.4)
        s += text((50, 124), 'イ：180°', 12, '#000', 'middle', 'bold')
    if kind == 'u':
        c, r = (85, 108), 86
        p1 = (c[0] + r * math.cos(math.radians(30)), c[1] - r * math.sin(math.radians(30)))
        p2 = (c[0] + r * math.cos(math.radians(150)), c[1] - r * math.sin(math.radians(150)))
        s += '<path d="M%.1f %.1f L%.1f %.1f A%.1f %.1f 0 0 0 %.1f %.1f Z" fill="#ffe0b2" stroke="#000" stroke-width="1.6"/>' % (c[0], c[1], p1[0], p1[1], r, r, p2[0], p2[1])
        s += line(c, p1, RED, 2.4) + sfrac((c[0] + 52, c[1] - 6), 9, 5, 13, RED, '', 'r')
        s += angmark(c, p1, p2, 16, BLU, 1.4, label='120°', lsize=11, lcolor=BLU, ldist=30)
        s += text((85, 124), 'ウ：120°', 12, '#000', 'middle', 'bold')
    return svg(w, h, s)


def bars():
    vals = [('ア', 200), ('ウ', 216), ('イ', 225)]
    s = ''
    for i, (nm, v) in enumerate(vals):
        y = 22 + i * 36
        L = v * 1.25
        s += text((20, y + 10), nm, 15, '#000', 'middle', 'bold')
        s += '<rect x="40" y="%d" width="%.1f" height="22" fill="%s" stroke="#000" stroke-width="1"/>' % (y, L, '#ffcc80' if nm == 'イ' else '#ffe0b2')
        s += sfrac((40 + L + 30, y + 11), v, 200, 16, RED if nm == 'イ' else '#000')
    s += line((40 + 200 * 1.25, 12), (40 + 200 * 1.25, 125), '#999', 1, '4,3') + text((40 + 200 * 1.25, 8), 'ア（1 つ分）', 10, '#666')
    return svg(380, 130, s, maxw=430)


def p16(no='⒃'):
    h = head('おうぎ形', U1 + no, 'ピザの面積をくらべる（説明）')
    h += mondai('Sサイズのピザをア（円），Mサイズのピザを2等分した一切れをイ，Lサイズのピザを3等分した一切れをウとします（イ，ウはおうぎ形）。アの半径を \\(r\\) cmとすると，中心角と半径は次の表のとおりです。<br>'
                '<table class="grid" style="font-size:11pt"><tr><th></th><th>ア</th><th>イ</th><th>ウ</th></tr><tr><th>中心角（度）</th><td>360</td><td>180</td><td>120</td></tr><tr><th>半径（cm）</th><td>\\(r\\)</td><td>\\(\\dfrac{3}{2}r\\)</td><td>\\(\\dfrac{9}{5}r\\)</td></tr></table>'
                'ア〜ウの面積の大小関係を，途中の説明も書きながら，不等号を使って表しなさい。また，面積が最も大きいピザをア〜ウの中から一つ選び，その記号を書きなさい。（5点）') + answer('ア＜ウ＜イ　最も大きいピザ：イ')
    h += kata([r'おうぎ形の面積＝\(\pi\times(\text{半径})^2\times\dfrac{\text{中心角}}{360}\)', r'3 つとも「□\(\pi r^2\)」の形にして、□ の数だけくらべる', '分数をくらべるときは、分母を 1 にしてから通分'])
    sa = step(1, 'アの面積（円）', calc([(r'\text{ア}=\pi\times r^2=\pi r^2', '円の面積＝π×半径×半径'), (r'\square=1', 'πr² が 1 つ分')]), piece('a'), 46)
    si = step(2, 'イの面積（半径 \\(\\dfrac{3}{2}r\\)、中心角 180°）', calc([
        (r'\text{イ}=\pi\times\left(\dfrac{3}{2}r\right)^2\times\dfrac{180}{360}', ''),
        (r'=\pi\times\dfrac{9}{4}r^2\times\dfrac{1}{2}', r'\(\left(\dfrac{3}{2}\right)^2=\dfrac{9}{4}\)、\(\dfrac{180}{360}=\dfrac{1}{2}\)'),
        (r'=\dfrac{9}{8}\pi r^2', ''),
    ]), piece('i'), 46)
    su = step(3, 'ウの面積（半径 \\(\\dfrac{9}{5}r\\)、中心角 120°）', calc([
        (r'\text{ウ}=\pi\times\left(\dfrac{9}{5}r\right)^2\times\dfrac{120}{360}', ''),
        (r'=\pi\times\dfrac{81}{25}r^2\times\dfrac{1}{3}', r'\(\left(\dfrac{9}{5}\right)^2=\dfrac{81}{25}\)、\(\dfrac{120}{360}=\dfrac{1}{3}\)'),
        (r'=\dfrac{27}{25}\pi r^2', '81÷3＝27'),
    ]), piece('u'), 46)
    sc = step(4, '□ の数をくらべる（通分）', calc([
        (r'1=\dfrac{1}{1}', '1 は分母を 1 にする'),
        (r'\dfrac{1}{1},\ \dfrac{9}{8},\ \dfrac{27}{25}\ \to\ \dfrac{200}{200},\ \dfrac{225}{200},\ \dfrac{216}{200}', '1, 8, 25 の最小公倍数 200 に通分'),
    ]) + bars() + '<p>よって　<span class="r">ア＜ウ＜イ</span>　いちばん大きいのは <span class="r">イ</span></p>')
    t = toan(['アの面積は \\(\\pi r^2\\)，', 'イの面積は \\(\\pi\\times\\left(\\dfrac{3}{2}r\\right)^2\\times\\dfrac{180}{360}=\\dfrac{9}{8}\\pi r^2\\)，',
              'ウの面積は \\(\\pi\\times\\left(\\dfrac{9}{5}r\\right)^2\\times\\dfrac{120}{360}=\\dfrac{27}{25}\\pi r^2\\)',
              '\\(1=\\dfrac{200}{200},\\ \\dfrac{9}{8}=\\dfrac{225}{200},\\ \\dfrac{27}{25}=\\dfrac{216}{200}\\) だから　\\(\\pi r^2<\\dfrac{27}{25}\\pi r^2<\\dfrac{9}{8}\\pi r^2\\)',
              'よって　<b>ア＜ウ＜イ</b>　　面積が最も大きいピザは <b>イ</b>'], '5')
    return problem([h, sa, si, su, sc, miss(['× 半径がいちばん大きいウがいちばん大きい → ○ 中心角も考えて面積でくらべる',
                                             r'× \(\left(\dfrac{3}{2}r\right)^2\) を \(\dfrac{3}{2}r^2\) とした → ○ \(\dfrac{3}{2}\) も 2 乗して \(\dfrac{9}{4}\)']) + t])


# ---------- 学校選択 ⑺ ----------
def figs7(stage):
    """stage 0: 問題 / 1: ①∠BOD / 2: ②∠COD / 3: ③∠CBD。わかった角に番号と求め方をつける"""
    cx, cy, r = 215, 140, 95
    O = (cx, cy)
    A = _circ_pts(cx, cy, r, 110)
    B = _circ_pts(cx, cy, r, 218)
    C = _circ_pts(cx, cy, r, 300)
    D = _circ_pts(cx, cy, r, 6)
    s = circle(O, r) + line(A, B) + line(A, D)
    s += line(O, B, BLU if stage >= 1 else '#000', 2 if stage >= 1 else 1.5) + line(O, C, '#000', 1.5) + line(B, C) + line(B, D)
    if stage >= 1:
        s += line(O, D, BLU, 2)
    # 問題で与えられた角
    s += angmark(A, B, D, 22, RED, 1.6, fill='#ef9a9a', label='74°', lsize=16, lcolor=RED, at=(70, 42))
    s += angmark(O, B, C, 40, '#000', 1.4)
    s += arrow_label((48, 178), polar(O, 40, 259), '82°', 16, '#000')
    if stage >= 1:
        s += angmark(O, B, D, 18, BLU, 1.8, fill='#90caf9')
        s += arrow_label((330, 292), polar(O, 14, 335), '① 148°\n74°×2', 16, BLU, '#e3f2fd')
    if stage >= 2:
        s += angmark(O, C, D, 58, GRN, 1.8, fill='#a5d6a7')
        s += arrow_label((390, 205), polar(O, 52, 333), '② 66°\n148°−82°', 16, GRN, '#e8f5e9')
    if stage >= 3:
        s += angmark(B, C, D, 70, ORG, 1.8, fill='#ffcc80')
        s += arrow_label((70, 292), polar(B, 60, 7), '③ 33°\n66°÷2', 16, ORG, '#fff3e0')
    else:
        s += angmark(B, C, D, 70, '#000', 1.4)
        s += arrow_label((70, 292), polar(B, 62, 7), 'x', 18, '#000')
    s += dot(O) + text((O[0] - 4, O[1] - 13), 'O')
    s += text((A[0] - 2, A[1] - 13), 'A') + text((B[0] - 13, B[1] + 6), 'B') + text((C[0] + 8, C[1] + 12), 'C') + text((D[0] + 13, D[1]), 'D')
    return svg(440, 320, s, cls='fig angfig')


def s7(no='⑺'):
    h = head('円', U1 + no, '円周角と中心角')
    h += mondai('右の図のように，円Oの周上に4点A，B，C，Dがあります。∠BAD＝74°，∠BOC＝82°のとき，∠CBD の大きさ \\(x\\) を求めなさい。（5点）', figs7(0), 70) + answer('33°')
    h += ENSHU
    h += '<p class="g">わかった角には、わかった順に <b>① ② ③</b> の番号をつけ、図の中に「求め方」といっしょにかいていく。</p>'
    st1 = step(1, '① 弧BD の中心角 ∠BOD を求める', calc([(r'\angle BOD=74^\circ\times2=148^\circ', '弧BD の円周角は ∠BAD（74°）。中心角はその 2 倍')]) + bigfig(figs7(1)))
    st2 = step(2, '② 弧CD の中心角 ∠COD を求める', calc([(r'\angle COD=148^\circ-82^\circ=66^\circ', '① の ∠BOD から ∠BOC（82°）をひく')]) + bigfig(figs7(2)))
    st3 = step(3, '③ 弧CD の円周角 ∠CBD を求める', calc([(r'x=\angle CBD=66^\circ\div2=33^\circ', '弧CD の円周角は ② の中心角の半分')]) + bigfig(figs7(3)))
    return problem([h, st1, st2, st3 + miss(['× 74°−41°＝33° のように、たまたま合っても理由が書けない → ○ 中心角にそろえてから計算'])])


# ---------- 学校選択 ⑼ 立方体の切断（台形の断面） ----------
def figs9(stage):
    P = cube_pts((30, 215), 140, 62, -50)
    M = lerp(P['A'], P['B'], 0.5)
    N = lerp(P['B'], P['C'], 0.5)
    s = ''
    if stage >= 1:
        s += poly([M, P['B'], N], '#ffe082', ORG, 1.2, 0.7) + poly([P['E'], P['F'], P['G']], '#ffe082', ORG, 1.2, 0.5)
    if stage >= 2:
        Q = (P['B'][0], P['B'][1] - 140)
        s += line(P['B'], Q, RED, 2, '5,3') + line(M, Q, RED, 1.6, '5,3') + line(N, Q, RED, 1.6, '5,3')
        s += dot(Q, 3.5, RED) + text((Q[0] + 12, Q[1]), 'P', 15, RED)
    s += cube(P)
    s += poly([M, N, P['G'], P['E']], '#90caf9' if stage >= 1 else 'none', BLU, 2.2, 0.35)
    s += lab(P, 'ABCDEFGH') + dot(M) + dot(N) + text((M[0] - 2, M[1] + 14), 'M') + text((N[0] + 12, N[1] + 4), 'N')
    return svg(250, 240 if stage < 2 else 240, s)


def figs9b():
    # 横から見た図（面ABFE）：P, B, F と M, E
    k = 11
    F = (40, 215)
    E = (40 + 6 * k * 2, 215)
    B = (40, 215 - 6 * k * 1.6)
    Pp = (40, 215 - 12 * k * 1.6)
    M = (40 + 3 * k * 2, B[1])
    s = poly([Pp, F, E], '#e3f2fd', BLU, 1.6, 0.6)
    s += poly([Pp, B, M], '#ffe082', ORG, 1.6, 0.9)
    s += line(B, M) + dot(Pp, 3.5, RED)
    s += text((Pp[0] - 12, Pp[1]), 'P', 15, RED) + text((B[0] - 12, B[1]), 'B') + text((F[0] - 12, F[1] + 4), 'F') + text((E[0] + 10, E[1] + 4), 'E') + text((M[0] + 10, M[1] - 8), 'M')
    s += text((B[0] - 22, (B[1] + F[1]) / 2), '6', 14, RED, 'middle', 'bold') + text((Pp[0] - 22, (Pp[1] + B[1]) / 2), '6', 14, RED, 'middle', 'bold')
    s += text(((B[0] + M[0]) / 2, B[1] + 13), '3', 14, BLU, 'middle', 'bold') + text(((F[0] + E[0]) / 2, F[1] + 14), '6', 14, BLU, 'middle', 'bold')
    return svg(230, 235, s)


def s9(no='⑼'):
    h = head('空間図形', U1 + no, '立方体の切断と体積')
    h += mondai('右の図のような，1辺の長さが6cmの立方体ABCD−EFGHがあり，辺AB，BC上にそれぞれ中点M，Nをとります。4点M，N，G，Eを通る平面でこの立方体を切ったとき，頂点Bを含む立体の体積を求めなさい。（5点）', figs9(0), 50) + answer(m(r'63\ \text{cm}^3'))
    h += kata(['B をふくむ立体は、上が小さい三角形、下が大きい三角形の「すい台」', 'ME、NG、BF をのばして 1 点 P で交わらせ、大きい三角すい − 小さい三角すい', '横から見た平面の図で、相似から長さを出す'])
    h += ''
    st1 = step(1, 'B をふくむ立体の形を見る', '<p>上の面は △MBN（直角をはさむ辺 3cm）、下の面は △EFG（直角をはさむ辺 6cm）。</p><p>上と下が平行で形が同じ（相似）→ 三角すいの先を切った形。</p>', figs9(1), 58)
    st2 = step(2, '辺をのばして P をつくる（横から見た図）', calc([
        (r'BM:FE=3:6=1:2', 'MB∥EF なので △PBM ∽ △PFE'),
        (r'PB:PF=1:2', ''),
        (r'PB=BF=6,\quad PF=12', 'B は PF の真ん中'),
    ]), figs9b(), 56)
    st3 = step(3, '大きい三角すい − 小さい三角すい', calc([
        (r'\text{大}\ P\text{−}EFG=\dfrac{1}{3}\times\left(\dfrac{1}{2}\times6\times6\right)\times12=\dfrac{1}{3}\times18\times12=72', '底面 △EFG、高さ PF'),
        (r'\text{小}\ P\text{−}MBN=\dfrac{1}{3}\times\left(\dfrac{1}{2}\times3\times3\right)\times6=\dfrac{1}{3}\times\dfrac{9}{2}\times6=9', '底面 △MBN、高さ PB'),
        (r'72-9=63\ (\text{cm}^3)', ''),
    ], 'sm'))
    return problem([h, st1, st2, st3 + miss(['× (△MBN＋△EFG)÷2×高さ で計算 → ○ 台形の公式は立体には使えない', '× 小さい三角すいの高さを 12 にした → ○ 小さい方は PB＝6'])])
