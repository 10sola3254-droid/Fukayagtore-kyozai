# -*- coding: utf-8 -*-
from yearbase import *
from common import *
import v3_y2025 as V


def o12(d, pr):
    h = H(d, pr) + junban(['かけ算を先にする（√2×√6＝√12）', '√27、√12 をはしご算で a√3 の形にする', '√3 の数どうしをひく'])
    s1 = step(1, 'かけ算をする', calc([(r'\sqrt{27}-\sqrt2\times\sqrt6=\sqrt{27}-\sqrt{12}', '√2×√6＝√(2×6)＝√12')]))
    s2 = step(2, 'はしご算で √ の中を小さくする', '<div class="sflex"><div>%s</div><div class="stx">%s</div><div>%s</div><div class="stx">%s</div></div>' % (
        ladder(27, [3, 3]), calc([(r'27=3\times3\times3', ''), (r'\sqrt{27}=3\sqrt3', '3 が 2 つで外に 3')]),
        ladder(12, [2, 2]), calc([(r'12=2\times2\times3', ''), (r'\sqrt{12}=2\sqrt3', '2 が 2 つで外に 2')])))
    s3 = step(3, 'ひく', calc([(r'3\sqrt3-2\sqrt3', ''), (r'=(3-2)\sqrt3=\sqrt3', '√3 を文字のように考える。1√3 は √3')]))
    return problem([h, s1, s2, s3 + miss([r'× \(\sqrt{27}-\sqrt{12}=\sqrt{15}\) → ○ √ の中どうしはひけない'])], pack=True)


def fig_c(stage=0):
    cx, cy, r = 120, 118, 92
    O = (cx, cy)
    A, B, C = circ_pts(cx, cy, r, 90), circ_pts(cx, cy, r, 234), circ_pts(cx, cy, r, 306)
    s = circle(O, r)
    if stage:
        s += poly([O, B, C], '#bbdefb', 'none', 0, 0.8)
    s += poly([A, B, C]) + line(O, B) + line(O, C) + dot(O)
    s += text((A[0], A[1] - 13), 'A', 16, '#000', 'middle', 'bold') + text((B[0] - 12, B[1] + 8), 'B', 16, '#000', 'middle', 'bold')
    s += text((C[0] + 12, C[1] + 8), 'C', 16, '#000', 'middle', 'bold') + text((O[0] + 12, O[1] - 6), 'O', 16, '#000', 'middle', 'bold')
    s += angmark(B, O, C, 26, BLU, 1.8, label='54°', at=(B[0] + 30, B[1] + 34), lcolor=BLU)
    s += angmark(B, A, O, 34, RED, 2, label='x', at=(B[0] - 34, B[1] - 46), lcolor=RED)
    if stage:
        s += angmark(C, B, O, 26, BLU, 1.8, label='54°', at=(C[0] - 30, C[1] + 34), lcolor=BLU)
        s += angmark(O, B, C, 16, ORG, 1.8, label='72°', at=(O[0] + 50, O[1] + 4), lcolor=ORG)
        s += angmark(A, B, C, 26, ORG, 1.8, label='36°', at=(A[0] + 44, A[1] + 30), lcolor=ORG)
    return svg(240, 250, s)


def o18(d, pr):
    h = H(d, pr, fig=fig_c(0), figw=52) + ENSHU + NITON
    h += kata(['OB と OC はどちらも半径 → △OBC は二等辺三角形', '中心角 ∠BOC の半分が円周角 ∠BAC', 'AB＝AC から ∠ABC を出して、∠OBC をひく'])
    s1 = step(1, '△OBC の角を求める（二等辺三角形の底角）', calc([
        (r'\angle OCB=\angle OBC=54^\circ', 'OB＝OC（半径）'),
        (r'\angle BOC=180^\circ-54^\circ\times2=72^\circ', '三角形の内角の和は 180°'),
    ]), fig_c(1), 56)
    s2 = step(2, '円周角 ∠BAC を求める（円周角の定理）', calc([(r'\angle BAC=\dfrac{72^\circ}{2}=36^\circ', '弧 BC の中心角の半分')]))
    s3 = step(3, '△ABC の底角 ∠ABC を求める', calc([
        (r'\angle ABC=\angle ACB', 'AB＝AC（二等辺三角形の底角）'),
        (r'\angle ABC=\dfrac{180^\circ-36^\circ}{2}=\dfrac{144^\circ}{2}=72^\circ', ''),
    ]))
    s4 = step(4, 'x を求める', calc([(r'x=\angle ABC-\angle OBC=72^\circ-54^\circ=18^\circ', '')]))
    return problem([h, s1, s2, s3, s4 + miss(['× 円周角を 72°×2＝144° とする → ○ 円周角は中心角の半分'])])


def o23(d, pr):
    h = H(d, pr) + junban(['(2) の式を整理する', 'y の係数を 4 と −4 にそろえる（①×4）', '縦に並べてたし、y を消して x を求める', 'x を①に代入して y を求める'])
    s1 = step(1, '式を整理する', calc([
        (r'x+y+170=600\ \to\ x+y=430', '170 を移項 …①'),
        (r'3(x+100)=4(70+y)+50\ \to\ 3x-4y=30', 'かっこをはずして移項 …②'),
    ]))
    s2 = step(2, '①を 4 倍する', hissan([
        dict(lab='①', t=['x', '+y', '=', '430']),
        dict(mul=True, t=[r'\times4', r'\times4', '', r'\times4']),
        dict(lab='①×4', t=['4x', '+4y', '=', '1720']),
    ]))
    s3 = step(3, '縦に並べてたす（y が消える）', hissan([
        dict(lab='①×4', t=['4x', '+4y', '=', '1720']),
        dict(lab='②', op='+)', t=['3x', '-4y', '=', '30']),
        dict(line=True, t=['7x', '', '=', '1750']),
    ]) + '<p class="g">縦にたす：4x＋3x＝7x、＋4y−4y＝0（y が消える）、1720＋30＝1750</p>' + calc([(r'x=\dfrac{1750}{7}=250', '両辺を 7 でわる')]))
    s4 = step(4, 'x＝250 を①に代入する', calc([
        (r'\textcolor{#c00000}{x}+y=430', '①'),
        (r'\fcolorbox{#c00000}{#ffebee}{$250$}+y=430', 'x のところに 250 を入れる'),
        (r'y=430-250=180', '250 を右へ移項'),
    ]) + why('確かめ：利用する 250＋100＝350 人、利用しない 70＋180＝250 人。3×350−4×250＝50 → OK'))
    return problem([h, s1, s2, s3, s4 + miss(['× ①×4 で右辺の 430 に 4 をかけ忘れる → ○ 全部の項にかける'])])


from figs import Plane

RC = (185, 104); RX, RY = 95, 62
RPOS = {'A': -90, 'B': 0, 'C': 90, 'D': 180}


def _rp(deg, k=1.0):
    t = math.radians(deg)
    return (RC[0] + RX * k * math.cos(t), RC[1] + RY * k * math.sin(t))


def _arc_arrow(d1, d2, color, w=2.2, k=1.0):
    n = 16
    pts = [_rp(d1 + (d2 - d1) * i / n, k) for i in range(n + 1)]
    s = pline(pts, color, w)
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    a = math.atan2(y2 - y1, x2 - x1)
    h1 = (x2 - 9 * math.cos(a - 0.45), y2 - 9 * math.sin(a - 0.45))
    h2 = (x2 - 9 * math.cos(a + 0.45), y2 - 9 * math.sin(a + 0.45))
    return s + poly([(x2, y2), h1, h2], color, color, 1)


def fig_ring2(labels, hi=None, hinum=None, arrows=True, title=None):
    """labels: {'A': '4、8', ...} マスの横に書く数。hi: 色をつけるマス"""
    s = '<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="none" stroke="#bbb" stroke-width="1.5"/>' % (RC[0], RC[1], RX, RY)
    if arrows:
        for k, d in RPOS.items():
            s += _arc_arrow(d + 18, d + 72, BLU, 2)
    lp = {'A': ((185, 16), 'middle'), 'B': ((302, 104), 'start'), 'C': ((185, 194), 'middle'), 'D': ((68, 104), 'end')}
    for k, d in RPOS.items():
        x, y = _rp(d)
        on = (k == hi)
        s += poly([(x - 17, y - 17), (x + 17, y - 17), (x + 17, y + 17), (x - 17, y + 17)], '#ffcdd2' if on else '#fff', RED if on else '#111', 2.4 if on else 1.8)
        s += text((x, y), k, 21, '#000', 'middle', 'bold')
        if k in labels:
            (lx, ly), an = lp[k]
            s += text((lx, ly), labels[k], 21, RED if on else '#333', an, 'bold' if on else 'normal')
    if title:
        s += text((185, 104), title, 13, '#555')
    return svg(400, 210, s)


def ring_val(m, n, val, ok):
    h = ['<table class="grid" style="font-size:12pt"><tr><th>%s</th>' % m + ''.join('<th>%d</th>' % b for b in range(1, 7)) + '</tr>']
    cnt = 0
    for a in range(1, 7):
        row = '<tr><th>%d</th>' % a
        for b in range(1, 7):
            v = val(a, b)
            if ok(a, b):
                cnt += 1
                row += '<td><span style="display:inline-block;border:2.2px solid #c00000;border-radius:50%%;width:1.7em;line-height:1.6em;color:#c00000;font-weight:bold">%s</span></td>' % v
            else:
                row += '<td style="color:#555">%s</td>' % v
        h.append(row + '</tr>')
    h.append('</table>')
    return ''.join(h), cnt


def o31(d, pr):
    h = H(d, pr, fig=V.fig_ring(), figw=50)
    h += kata(['A を 0 として、何マス進んだらどこに止まるかを図にかく（4 マスで 1 周）', 'さいころ 2 回は 6×6 の表。マスに「和」を書く'])
    s1 = step(1, '進んだ数を図にかく（1 周目）', '<p>右回りに 1 マスずつ進む。<br>B＝1、C＝2、D＝3、A＝4（ここで 1 周）</p>',
              fig_ring2({'A': '4', 'B': '1', 'C': '2', 'D': '3'}), 72)
    s2 = step(2, 'ア：もう 1 周すると、4 ずつ大きくなる', '<p>同じマスには 4 ふえるごとにもどってくる。<br>B は 1、<b class="r">5</b>、9 …<br>1 から 6 の目で B に止まるのは <b class="r">5</b> → ア＝5</p>',
              fig_ring2({'A': '4、8', 'B': '1、5', 'C': '2、6', 'D': '3、7'}, hi='B'), 72)
    s3 = step(3, 'イ：ちょうど 2 周して A にもどる', '<p>A は 4（1 周）、<b class="r">8</b>（2 周）。<br>→ 和が <b class="r">8</b> → イ＝8</p>',
              fig_ring2({'A': '4、8', 'B': '1、5', 'C': '2、6', 'D': '3、7'}, hi='A'), 72)
    tb, cnt = ring_val('1回目＼2回目', 0, lambda a, b: a + b, lambda a, b: a + b == 8)
    assert cnt == 5
    s4 = step(4, 'ウ：表のマスに「和」を書き、8 に赤○', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (tb, calc([
        (r'\text{赤○}=5\ \text{通り}', ''),
        (r'\text{全部}=6\times6=36\ \text{通り}', ''),
        (r'\text{ウ}=\dfrac{5}{36}', ''),
    ])) + '<p class="g">左が 1 回目の目、上が 2 回目の目。マスの数 ＝ 2 つの目の和。</p>')
    return problem([h, s1, s2, s3, s4 + miss(['× (2,6) と (6,2) を 1 つと数える → ○ 1 回目と 2 回目はちがう出方'])], nocol=True)


def o32(d, pr):
    h = H(d, pr) + kata(['右に a マス、左に b マス → 結局「a−b」マス右に進んだのと同じ', '図で、A に止まるのは「進んだ数」が 0、4、−4 のとき', '表のマスに「a−b」を書き、0、4、−4 に赤○'])
    s1 = step(1, '右と左は打ち消し合う', '<p>例：右に 5、左に 1 → 5−1＝4 マス右に進んだのと同じ。<br>例：右に 2、左に 6 → 2−6＝−4（左に 4）。</p>')
    s2 = step(2, 'A に止まる「進んだ数」を図にかく', '<p>右に進むと＋、左に進むと−。<br>A は 0、4、−4（1 周で 4）。<br>B は 1、5、−3 …</p>',
              fig_ring2({'A': '0、4、−4', 'B': '1、5、−3', 'C': '2、−2', 'D': '3、−1'}, hi='A', arrows=False), 72)
    tb, cnt = ring_val('a＼b', 0, lambda a, b: str(a - b).replace('-', '−'), lambda a, b: (a - b) % 4 == 0)
    assert cnt == 10
    s3 = step(3, '表のマスに「a−b」を書き、0、4、−4 に赤○', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (tb, calc([
        (r'0\ \text{が}\ 6\ \text{通り}', '同じ目'),
        (r'4\ \text{と}\ -4\ \text{が}\ 4\ \text{通り}', ''),
        (r'\dfrac{6+4}{36}=\dfrac{10}{36}=\dfrac{5}{18}', '2 で約分'),
    ])) + '<p class="g">左が 1 回目（右へ a）、上が 2 回目（左へ b）。</p>')
    return problem([h, s1, s2, s3 + miss(['× 0（同じ目）の 6 通りだけを数える → ○ 4 と −4 も 1 周して A にもどる'])], nocol=True)



SA, SB, SC, SD, SE = (95, 25), (25, 180), (205, 180), (85, 180), (245, 125)


def fig_s(stage=0):
    A, B, C, D, E = SA, SB, SC, SD, SE
    s = ''
    if stage == 1:
        s += poly([A, B, C], '#ffe082', 'none', 0, 0.6) + poly([A, D, E], '#bbdefb', 'none', 0, 0.6)
    if stage == 3:
        s += poly([A, B, D], '#ffe0b2', 'none', 0, 0.9)
    s += poly([A, B, C]) + line(A, D) + line(A, E) + line(D, E) + line(C, E)
    for p, nm, dx, dy in [(A, 'A', 0, -13), (B, 'B', -10, 10), (C, 'C', 4, 15), (D, 'D', 0, 15), (E, 'E', 12, 0)]:
        s += text((p[0] + dx, p[1] + dy), nm, 16, '#000', 'middle', 'bold')
    if stage == 2:
        s += angmark(D, E, C, 22, RED, 2, label='35°', at=(D[0] + 70, D[1] - 70), lcolor=RED)
        s += angmark(B, A, C, 22, ORG, 1.8, fill='#ffcc80') + angmark(D, A, E, 22, ORG, 1.8, fill='#ffcc80')
        s += text((B[0] + 30, B[1] - 12), '●', 10, ORG) + text((D[0] + 12, D[1] - 32), '●', 10, ORG)
    if stage == 3:
        s += angmark(B, A, D, 22, ORG, 1.8, fill='#ffcc80') + text((B[0] + 30, B[1] - 12), '●', 10, ORG)
        s += angmark(A, B, D, 30, RED, 2.2, label='?', at=(A[0] - 40, A[1] + 40), lcolor=RED)
        s += angmark(D, A, C, 18, BLU, 2.4, label='∠ADC', at=(D[0] + 70, D[1] - 28), lcolor=BLU)
    if stage == 4:
        s += angmark(D, A, E, 26, ORG, 1.8, fill='#ffcc80') + text((D[0] + 12, D[1] - 32), '●', 10, ORG)
        s += angmark(D, E, C, 20, RED, 2, label='35°', at=(D[0] + 70, D[1] - 70), lcolor=RED)
        s += angmark(D, A, C, 40, BLU, 1.6, dash=None) if False else ''
    if stage == 5:
        s += angmark(A, B, D, 30, RED, 2.2, label='35°', at=(A[0] - 44, A[1] + 40), lcolor=RED)
        s += angmark(D, E, C, 20, RED, 2, label='35°', at=(D[0] + 70, D[1] - 70), lcolor=RED)
    return svg(270, 205, s)


def o41(d, pr):
    h = H(d, pr, fig=fig_s(0), figw=56)
    h += kata(['△ABD∽△ACE の対応（A↔A、B↔C、D↔E）から、等しい比を書く', '∠BAC と ∠DAE に共通な ∠DAC を見つける', '2 つの三角形を向きをそろえて並べ、証明のテンプレに入れる。理由は（ ）'])
    s1 = step(1, 'ア：対応する辺', '<p>△ABD∽△ACE は A↔A、B↔C、D↔E。→ AB↔AC、AD↔AE</p>' + calc([
        (r'AB:AC=AD:AE', '→ ア＝AE'),
        (r'AB:AD=AC:AE', '内側の 2 つを入れかえても比の式は成り立つ …①'),
    ]))
    s2 = step(2, 'イ・ウ・エ：角を 2 つに分ける', '<p>∠BAC ＝ ∠BAD ＋ ∠DAC</p><p>∠DAE ＝ ∠CAE ＋ ∠DAC</p><p>∠BAD＝∠CAE（仮定）に、共通な ∠DAC をたす → ∠BAC＝∠DAE …②</p><p>→ イ ∠BAD　ウ ∠DAC　エ ∠CAE</p>', fig_s(1), 56)
    s3 = step(3, '向きをそろえて並べる', '<p>A を上、B と D を左下、C と E を右下にそろえる。● が等しい角。</p><div style="width:120mm;margin:0 auto">%s</div>' % pair(
        [SA, SB, SC], [SA, SD, SE], 'ABC', 'ADE', angs=[(0, ORG, '#ffcc80', None)]))
    s4 = step(4, '証明のテンプレに入れる', pf([
        ('△ABC と △ADE において',),
        ('AB：AD＝AC：<span class="r">AE</span>', '△ABD∽△ACE で対応する辺の比は等しい', '①'),
        ('∠BAC＝<span class="r">∠BAD</span>＋<span class="r">∠DAC</span>、∠DAE＝<span class="r">∠CAE</span>＋<span class="r">∠DAC</span>',),
        ('∠BAD＝∠CAE', '△ABD∽△ACE で対応する角は等しい'),
        ('よって　∠BAC＝∠DAE', '等しい角に共通な ∠DAC をたした', '②'),
        ('①，②より', '2 組の辺の比とその間の角がそれぞれ等しい'),
        ('△ABC∽△ADE',),
    ]))
    return problem([h, s1, s2, s3, s4 + miss(['× ア に AD と書く → ○ 対応の順（A↔A、D↔E）で AD に対応するのは AE'])])


def o42(d, pr):
    h = H(d, pr) + kata(['△ABC∽△ADE から ∠ABC＝∠ADE（●）', '∠ADC を 2 通りで表す（図で色の部分を見る）', '同じ ● を消す'])
    s1 = step(1, 'わかっている角に印をつける', '<p>△ABC∽△ADE で B と D が対応<br>→ ∠ABC＝∠ADE（<span style="color:#e67e22">●</span>）</p><p><span class="r">∠EDC＝35°</span>（問題の角）</p>', fig_s(2), 58)
    s2 = step(2, '∠ADC を △ABD の外角で表す', '<p>色の三角形 ABD で、D の外側の角 <b class="b">∠ADC</b> は、となりにない 2 つの内角の和。<br>求めたい <b class="r">?</b>＝∠BAD</p>' + calc([
        (r'\angle ADC=\bullet+\textcolor{#c00000}{?}', '外角 ＝ となりにない 2 つの内角の和'),
    ]), fig_s(3), 58)
    s3 = step(3, '∠ADC を D のところで 2 つに分ける', '<p>D の角 ∠ADC は、∠ADE（<span style="color:#e67e22">●</span>）と ∠EDC（35°）に分かれる。</p>' + calc([
        (r'\angle ADC=\bullet+35^\circ', ''),
    ]), fig_s(4), 58)
    s4 = step(4, '2 つの式をくらべて ● を消す', calc([
        (r'\bullet+\textcolor{#c00000}{?}=\bullet+35^\circ', 'どちらも ∠ADC'),
        (r'\textcolor{#c00000}{?}=\angle BAD=35^\circ', '両方から ● をひく'),
    ]), fig_s(5), 58)
    return problem([h, s1, s2, s3, s4 + miss(['× ∠BAD＝180°−35° とする → ○ 外角の性質と相似の角を組み合わせる'])], nocol=True)


def fig_q(stage):
    pl = Plane(300, 300, -4.6, 8.4, -1.2, 13.6)
    pl.curve(lambda x: x * x / 3, -4.4, 6.5)
    A, B, C, D = (-3, 3), (6, 3), (6, 12), (-3, 12)
    if stage == 'a':
        pl.seg(A, (-3, 0), RED, 1.6, '4,3'); pl.seg(A, (0, 3), RED, 1.6, '4,3')
        pl.lab((-3, 0), 'x＝−3', 0, 20, 20, RED, bold=True); pl.lab((0, 3), 'y＝3', 34, 0, 20, RED, bold=True)
        pl.pt(A, 'A(−3, 3)', -6, -16, RED, 20, 5)
        pl.lab((4.2, 9), 'y＝ax²', 0, 0, 20, BLU, bold=True)
        return pl.svg()
    if stage >= 1:
        pl.seg(A, B, RED if stage == 1 else '#111', 3 if stage == 1 else 2)
    if stage >= 2:
        pl.seg(B, C, RED if stage == 2 else '#111', 3 if stage == 2 else 2)
    if stage >= 4:
        pl.seg(C, D, '#111', 2); pl.seg(D, A, '#111', 2)
        pl.add('<polygon points="%s" fill="#bbdefb" fill-opacity="0.5" stroke="none"/>' % ' '.join('%.1f,%.1f' % (pl.X(p[0]), pl.Y(p[1])) for p in (A, B, C, D)))
    pl.pt(A, 'A(−3, 3)', -2, 18, '#111', 20)
    if stage >= 1:
        pl.pt(B, 'B(t, 3)' if stage < 4 else 'B(6, 3)', 4, 18, '#111', 20)
        pl.seg(B, (6, 0), '#999', 1.2, '4,3'); pl.lab((6, 0), 't' if stage < 4 else '6', 0, 20, 20, BLU, bold=True)
    if stage == 1:
        pl.lab((1.5, 3), 't＋3', 0, -14, 20, RED, bold=True)
    if stage == 2:
        pl.lab((1.5, 3), 't＋3', 0, -14, 20, '#111', bold=True)
        pl.lab((6, 7.5), 't＋3', 8, 0, 20, RED, 'start', bold=True)
        pl.pt(C, 'C(t, t＋6)', -34, -6, RED, 20, 5)
    if stage == 3:
        pl.seg(B, C, '#111', 2)
        pl.pt(C, 'C(t, t＋6)', -34, -6, RED, 20, 5)
        pl.lab((2.6, 10.3), 'グラフ上の点', 0, 0, 18, RED, bold=True)
        pl.curve(lambda x: x * x / 3, 4.6, 6.5, RED, 3.5)
    if stage == 4:
        pl.pt(C, 'C(6, 12)', -28, -6, RED, 20, 5); pl.lab(D, 'D', -12, -8, 15)
        pl.lab((1.5, 3), '9', 0, -12, 20, BLU, bold=True); pl.lab((6, 7.5), '9', 10, 0, 20, BLU, 'start', bold=True)
    return pl.svg()


def o51(d, pr):
    h = H(d, pr, fig=V.fig_sq(0, 0.8), figw=50) + kata(['わかっている点 A の x と y を、y＝ax² にそのまま入れる'])
    s1 = step(1, 'A の x と y を読む', '<p>A(−3, 3) → <span class="r">x＝−3、y＝3</span></p>', fig_q('a'), 52)
    s2 = step(2, 'y＝ax² に入れる', calc([
        (r'3=a\times(-3)^2', 'x に −3、y に 3'),
        (r'3=9a', '(−3)×(−3)＝9'),
        (r'a=\dfrac{3}{9}=\dfrac{1}{3}', '3 で約分'),
    ]))
    return problem([h, s1, s2], pack=True)


def o52(d, pr):
    h = H(d, pr) + kata(['わからない C の x 座標を t とおく', 'B は A と同じ高さ、C は B の真上（図で 1 つずつ）', '正方形なので AB＝BC', 'C はグラフ上 → 式を作る'])
    s1 = step(1, 'B を t で表し、AB の長さを出す', '<p>B は A と同じ高さ（y＝3）、C の真下（x＝t）。<br>→ <b>B(t, 3)</b></p>' + calc([(r'AB=t-(-3)=t+3', '右の x − 左の x')]), fig_q(1), 54)
    s2 = step(2, '正方形なので BC＝AB → C を t で表す', calc([
        (r'BC=AB=t+3', '正方形の辺はみな等しい'),
        (r'C\ \text{の}\ y=3+(t+3)=t+6', 'B の高さ 3 に BC をたす'),
    ]) + '<p>→ <b class="r">C(t, t＋6)</b></p>', fig_q(2), 54)
    s3 = step(3, 'C はグラフ上 → 式に入れる', calc([
        (r't+6=\dfrac{1}{3}t^2', r'\(y=\dfrac13x^2\) の x に t、y に t＋6'),
        (r'3t+18=t^2', '両辺に 3 をかける'),
        (r't^2-3t-18=0', '左右を入れかえて移項'),
    ]), fig_q(3), 54)
    s4 = step(4, '解いて C を求める', pairs(-18, -3, [(1, -18), (2, -9), (3, -6)]) + calc([
        (r'(t-6)(t+3)=0', 'かけて −18、たして −3 → 3 と −6'),
        (r't=6', 't＞0（C の x 座標は正）'),
        (r'C=(6,\ 6+6)=(6,\ 12)', ''),
    ]), fig_q(4), 54)
    return problem([h, s1, s2, s3, s4 + miss(['× BC を 3 とする → ○ BC＝AB＝t＋3（正方形）'])])


def o11(d, pr):
    h = H(d, pr) + junban(['わり算を先にする（分数にする）', 'マイナス ÷ マイナス ＝ プラス', 'たす'])
    s1 = step(1, 'わり算を分数にして計算する', calc([
        (r'\hl{-54\div(-9)}+3=\hl{\dfrac{-54}{-9}}+3', '÷(−9) は分母へ'),
        (r'=\hl{6}+3', '54 と 9 を約分。− と − でプラス'),
    ]))
    s2 = step(2, 'たす', calc([(r'=9', '')]))
    return problem([h, s1, s2 + miss(['× −54÷(−9)＝−6 とする → ○ マイナス ÷ マイナス はプラス'])], pack=True)



LAY = {1: (0, 2), 2: (0, 4), 3: (2, 6), 4: (4, 8)}
LCOL = {1: '#ffcc80', 2: '#90caf9', 3: '#a5d6a7', 4: '#f48fb1'}


def fig_rot(hl=(1, 2, 3, 4), labels=True):
    q = 30
    ax = 20 + 4 * q
    s = ''
    cells = [(1, 1), (2, 1), (2, 2), (3, 2), (3, 3), (4, 3), (4, 4)]
    for r, c in cells:
        x = ax - c * q; y = 20 + (r - 1) * q
        s += poly([(x, y), (x + q, y), (x + q, y + q), (x, y + q)], LCOL[r] if r in hl else '#f2f2f2', '#111', 1.5)
    s += line((ax, 8), (ax, 4 * q + 32), NAVY, 2.2, '8,4') + text((ax + 10, 12), 'ℓ', 18, NAVY)
    if labels:
        for r in range(1, 5):
            if r in hl:
                s += text((6, 20 + (r - 0.5) * q), '%d段' % r, 13, '#333', 'start', 'bold')
    s += text((ax + 40, 4 * q / 2 + 20), '→', 28, '#555', 'middle', 'bold')
    cx, u, k = 290, 10, 0.3
    top = 24
    H = 2 * u * 1.5
    for r in (4, 3, 2, 1):
        r1, r2 = LAY[r]
        R = r2 * u
        yt = top + (r - 1) * H
        yb = yt + H
        on = r in hl
        fc = LCOL[r] if on else '#f2f2f2'
        st = '#111' if on else '#aaa'
        s += '<path d="M %.1f %.1f L %.1f %.1f A %.1f %.1f 0 0 0 %.1f %.1f L %.1f %.1f Z" fill="%s" stroke="%s" stroke-width="1.5"/>' % (
            cx - R, yt, cx - R, yb, R, R * k, cx + R, yb, cx + R, yt, fc, st)
        s += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" stroke="%s" stroke-width="1.5"/>' % (cx, yt, R, R * k, fc, st)
        if r1 and on:
            ri = r1 * u
            s += line((cx - ri, yt), (cx - ri, yb), RED, 1.4, '4,3') + line((cx + ri, yt), (cx + ri, yb), RED, 1.4, '4,3')
            s += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="none" stroke="%s" stroke-width="1.4" stroke-dasharray="4,3"/>' % (cx, yb, ri, ri * k, RED)
    s += line((cx, 6), (cx, top + 4 * H + 30), NAVY, 1.6, '8,4')
    return svg(400, top + 4 * H + 40, s)


def o17(d, pr):
    h = H(d, pr) + kata(['横 1 段ずつ回転させる。軸にくっつく段は円柱、すき間がある段はドーナツ形（穴あき円柱）', 'どの段も高さは 2cm', '円柱 ＝ 半径 × 半径 × π × 高さ、ドーナツ ＝ 外の円柱 − 穴の円柱'])
    s1 = step(1, '段ごとに回転させた形を見る', '<p>左の図を ℓ のまわりに回すと、右の立体になる。<br>同じ色の段どうしが対応。赤の点線は穴（ドーナツ形の段）。</p>' + fig_rot())
    s2 = step(2, '1 段目・2 段目：軸にくっつく → 円柱', '<p>1 段目：半径 2（正方形 1 枚）<br>2 段目：半径 4（正方形 2 枚）</p>' + calc([
        (r'1\text{段目}=2\times2\times\pi\times2=8\pi', '半径 × 半径 × π × 高さ'),
        (r'2\text{段目}=4\times4\times\pi\times2=32\pi', ''),
    ]), fig_rot((1, 2), False), 74)
    s3 = step(3, '3 段目：軸から 2〜6 → ドーナツ形', '<p>軸のとなり（0〜2）は空いている → 半径 2 の穴。</p>' + calc([
        (r'6\times6\times\pi\times2-2\times2\times\pi\times2', '外の円柱 − 穴の円柱'),
        (r'=72\pi-8\pi=64\pi', ''),
    ]), fig_rot((3,), False), 74)
    s4 = step(4, '4 段目：軸から 4〜8 → ドーナツ形', '<p>軸から 0〜4 が空いている → 半径 4 の穴。</p>' + calc([
        (r'8\times8\times\pi\times2-4\times4\times\pi\times2', '外の円柱 − 穴の円柱'),
        (r'=128\pi-32\pi=96\pi', ''),
    ]), fig_rot((4,), False), 74)
    s5 = step(5, '合計する', calc([(r'8\pi+32\pi+64\pi+96\pi=200\pi', 'cm³')]))
    return problem([h, s1, s2, s3, s4, s5 + miss(['× 3 段目を半径 6 の円柱とする → ○ 軸のとなりが空いている（穴がある）'])], nocol=True)


OV = {'1（1）': o11, '1（7）': o17, '5（1）': o51, '5（2）': o52, '1（2）': o12, '1（8）': o18, '2（3）': o23, '3（1）': o31, '3（2）': o32, '4（1）': o41, '4（2）': o42}
TITLE, PROBS, COVER = make(2025, OV)
