# -*- coding: utf-8 -*-
from yearbase import *
from common import *
import v3_y2024 as V
import re


def lad2(n1, d1, t1, n2, d2, t2):
    return '<div class="sflex"><div>%s</div><div class="stx">%s</div><div>%s</div><div class="stx">%s</div></div>' % (
        ladder(n1, d1), calc([t for t in t1 if not re.match(r'^\d+=', t[0])]), ladder(n2, d2), calc([t for t in t2 if not re.match(r'^\d+=', t[0])])) + LADDER_NOTE


def o12(d, pr):
    h = H(d, pr) + junban(['かけ算を先にする（√6×√3＝√18）', '√32、√18 をはしご算で a√2 の形にする', '√2 の数どうしをたす'])
    s1 = step(1, 'かけ算をする', calc([(r'\sqrt{32}+\sqrt6\times\sqrt3=\sqrt{32}+\sqrt{18}', '√6×√3＝√(6×3)＝√18')]))
    s2 = step(2, 'はしご算で √ の中を小さくする', lad2(32, [2, 2, 2, 2], [(r'32=2\times2\times2\times2\times2', ''), (r'\sqrt{32}=2\times2\sqrt2=4\sqrt2', '')],
                                                18, [3, 3], [(r'18=3\times3\times2', ''), (r'\sqrt{18}=3\sqrt2', '')]))
    s3 = step(3, 'たす', calc([(r'4\sqrt2+3\sqrt2=(4+3)\sqrt2=7\sqrt2', '√2 を文字のように考える')]))
    return problem([h, s1, s2, s3 + miss([r'× \(\sqrt{32}+\sqrt{18}=\sqrt{50}\) → ○ √ の中どうしはたせない'])], pack=True)


def o15(d, pr):
    h = H(d, pr) + junban(['√27、√12 をはしご算で小さくする', r'\(\dfrac{6}{2\sqrt3}\) を約分してから、分母と分子に √3 をかける', '√3 の数どうしをひく'])
    s1 = step(1, 'はしご算で √ の中を小さくする', lad2(27, [3, 3], [(r'27=3\times3\times3', ''), (r'\sqrt{27}=3\sqrt3', '')],
                                                12, [2, 2], [(r'12=2\times2\times3', ''), (r'\sqrt{12}=2\sqrt3', '')]))
    s2 = step(2, '約分してから有理化する', calc([
        (r'\dfrac{6}{\sqrt{12}}=\dfrac{6}{2\sqrt3}', '√12＝2√3'),
        (r'=\dfrac{3}{\sqrt3}', '6 と 2 を約分'),
        (r'=\dfrac{3\times\sqrt3}{\sqrt3\times\sqrt3}', '分母と分子に √3 をかける'),
        (r'=\dfrac{3\sqrt3}{3}=\sqrt3', '√3×√3＝3、3 で約分'),
    ]))
    s3 = step(3, 'ひく', calc([(r'3\sqrt3-\sqrt3=(3-1)\sqrt3=2\sqrt3', '√3 は 1√3')]))
    return problem([h, s1, s2, s3 + miss([r'× \(3\sqrt3-\sqrt3=3\) → ○ √3 は 1√3。前の数だけ 3−1'])])


def fig_z(stage=0):
    def go(p, ang, L):
        return (p[0] + L * math.cos(math.radians(ang)), p[1] + L * math.sin(math.radians(ang)))
    T1 = (50, 0)
    P = go(T1, -21, 230)
    Q = go(P, 216, 175)
    R = go(Q, -30, 150)
    yb = R[1]
    T = lambda p: (p[0] + 20, 30 - p[1])
    s = line(T((0, 0)), T((320, 0)), '#000', 2) + line(T((0, yb)), T((320, yb)), '#000', 2)
    s += text((T((320, 0))[0] + 14, T((0, 0))[1]), 'A', 16, '#000', 'middle', 'bold') + text((T((320, 0))[0] + 14, T((0, yb))[1]), 'B', 16, '#000', 'middle', 'bold')
    if stage:
        s += line(T((0, P[1])), T((320, P[1])), BLU, 1.4, '6,4') + line(T((0, Q[1])), T((320, Q[1])), BLU, 1.4, '6,4')
    s += pline([T(T1), T(P), T(Q), T(R)], '#000', 2.2)
    t1, p, q, r = T(T1), T(P), T(Q), T(R)
    s += angmark(t1, (t1[0] + 50, t1[1]), p, 34, BLU, 1.8, label='21°', at=(t1[0] + 30, t1[1] - 22), lcolor=BLU)
    s += angmark(r, (r[0] - 50, r[1]), q, 34, BLU, 1.8, label='30°', at=(r[0] - 40, r[1] + 22), lcolor=BLU)
    if not stage:
        s += angmark(p, t1, q, 24, BLU, 1.8, label='57°', at=(p[0] + 42, p[1] - 26), lcolor=BLU)
        s += angmark(q, p, r, 24, RED, 2, label='x', at=(q[0] - 44, q[1] - 26), lcolor=RED)
    else:
        pl = (p[0] - 60, p[1])
        s += angmark(p, t1, pl, 30, RED, 2, label='21°', at=(p[0] - 80, p[1] - 26), lcolor=RED)
        s += angmark(p, pl, q, 30, ORG, 2, label='36°', at=(p[0] - 80, p[1] + 26), lcolor=ORG)
        qr = (q[0] + 60, q[1])
        s += angmark(q, p, qr, 30, ORG, 2, label='36°', at=(q[0] + 80, q[1] - 26), lcolor=ORG)
        s += angmark(q, qr, r, 30, BLU, 2, label='30°', at=(q[0] + 80, q[1] + 26), lcolor=BLU)
    return svg(380, int(30 - yb + 40), s)


def o18(d, pr):
    h = H(d, pr, fig=fig_z(0), figw=58) + kata(['折れ目を通る、A・B に平行な補助線（点線）を引く', '平行線の錯角（Z の形）で、角を折れ目へ移す', '折れ目の角を 2 つに分けて考える'])
    s1 = step(1, '補助線を引いて、錯角で角を移す', '<p>上の折れ目では、A との錯角で <span class="r">21°</span> が移る。</p><p>下の折れ目では、B との錯角で 30° が移る。</p>', fig_z(1), 72)
    s2 = step(2, '57° を 2 つに分けて、x を求める', calc([(r'57^\circ-21^\circ=36^\circ', '57° ＝ 21°（A との錯角）＋ 36°'), (r'x=36^\circ+30^\circ=66^\circ', '36° は補助線どうしの錯角、30° は B との錯角')]))
    return problem([h, s1, s2 + miss(['× x＝57°＋30° とする → ○ 57° の中には A との錯角 21° がふくまれている'])], nocol=True)


def o22(d, pr):
    h = H(d, pr) + junban(['分数の式は両辺に 8 をかけて分数をなくす', 'y の係数が同じ 1 → 縦に並べてひく', 'x を代入して y を求める'])
    s1 = step(1, '2 つ目の式の両辺に 8 をかける', calc([
        (r'\dfrac{x}{4}\times8+\dfrac{y}{8}\times8=1\times8', '分母 4 と 8 の最小公倍数 8'),
        (r'2x+y=8', r'\(\dfrac{8}{4}=2,\ \dfrac{8}{8}=1\) …③'),
    ]))
    s2 = step(2, '縦に並べてひく（y が消える）', hissan([
        dict(lab='③', t=['2x', '+y', '=', '8']),
        dict(lab='①', op='-)', t=['x', '+y', '=', '6']),
        dict(line=True, t=['x', '', '=', '2']),
    ]) + '<p class="g">縦にひく：2x−x＝x、y−y＝0（y が消える）、8−6＝2</p>')
    s3 = step(3, 'x＝2 を①に代入する', calc([
        (r'\textcolor{#c00000}{x}+y=6', '①'),
        (r'\fcolorbox{#c00000}{#ffebee}{$2$}+y=6', 'x のところに 2 を入れる'),
        (r'y=6-2=4', ''),
    ]) + why('確かめ：歩き 2km は 2÷4＝½ 時間、自転車 4km は 4÷8＝½ 時間。合わせて 1 時間 → OK'.replace('2÷4＝½ 時間', '\\(\\dfrac{2}{4}=\\dfrac{1}{2}\\) 時間').replace('4÷8＝½ 時間', '\\(\\dfrac{4}{8}=\\dfrac{1}{2}\\) 時間')))
    return problem([h, s1, s2, s3 + miss(['× 両辺に 8 をかけるとき、右辺の 1 に 8 をかけ忘れる → ○ 全部の項にかける'])])


def sim(rolls):
    pos = 0
    for r in rolls:
        pos += r
        if pos > 7:
            pos = 14 - pos
        if pos == 5:
            pos = 0
    return pos


def o32(d, pr):
    h = H(d, pr) + kata(['S から G までは 7 マス', '6×6 の表で、1 回ずつコマを動かして確かめる', '1 回目に［5］に止まると S にもどる'])
    tb, tot = dice_table(lambda a, b: sim([a, b]) == 7)
    assert tot == 5
    s1 = step(1, '6×6 の表で、ちょうどゴールに ○', '<div class="sflex"><div>%s</div><div class="stx"><p class="g">和が 7 の組は 6 つ。</p><p class="g">そのうち (5, 2) は 1 回目で［5］→ S にもどり、2 回目の 2 で［2］。ゴールではない → ×</p></div></div>' % tb)
    s2 = step(2, '確率', calc([(r'\text{○}=5\ \text{通り},\quad\text{全部}=6\times6=36\ \text{通り}', ''), (r'\dfrac{5}{36}', '')]))
    return problem([h, s1, s2 + miss(['× (5, 2) も数えて 6 通りにする → ○［5］でスタートにもどるルールを使う'])], nocol=True)


def o33(d, pr):
    h = H(d, pr) + kata(['3 回目の 1 でゴール → 2 回目が終わったとき［6］にいればよい', '6×6 の表で、2 回動かして［6］にいる出方に ○', '［5］で S にもどる・G で折り返すルールを 1 つずつ確かめる'])
    tb, tot = dice_table(lambda a, b: sim([a, b]) == 6)
    assert tot == 9
    s1 = step(1, '6×6 の表で、2 回目が終わって［6］にいる出方に ○', '<div class="sflex"><div>%s</div><div class="stx"><p class="g">和が 6：(1,5)(2,4)(3,3)(4,2)</p><p class="g">和が 8（G で 1 もどる）：(2,6)(3,5)(4,4)(6,2)</p><p class="g">(5,6)：［5］→ S → 6 進んで［6］</p><p class="g">(5,1)(5,3) は S にもどるので ×</p></div></div>' % tb)
    s2 = step(2, '数える', calc([(r'4+4+1=9\ \text{通り}', '表の ○ の数')]))
    return problem([h, s1, s2 + miss(['× (5, 6) を数え忘れる → ○ S にもどったあとも進める'])], nocol=True)


XA, XD, XC, XB, XO = (30, 25), (190, 25), (30, 135), (190, 135), (110, 80)


def o4(d, pr):
    h = H(d, pr) + kata(['証明する 2 つの三角形（△AOC と △BOD）をぬき出し、向きをそろえて並べる', '等しい辺・角に同じ印をつける', '証明のテンプレに入れる。理由は（ ）の中に書く'])
    s1 = step(1, '2 つの三角形を見つける', '<p>△AOC（黄）と △BOD（青）。O で向かい合う角（●）は<b>対頂角</b> → Ⅰ＝ウ</p>', V.fig_x(1), 56)
    s2 = step(2, '向きをそろえて並べ、印をつける', '<p>O を上、A と B を左下、C と D を右下にそろえる。</p><div style="width:110mm;margin:0 auto">%s</div>' % pair(
        [XO, XA, XC], [XO, XB, XD], 'OAC', 'OBD', angs=[(0, ORG, '#ffcc80', None)], sym='≡')
        + '<p><span class="r">AO＝BO</span>（仮定）、<span class="b">CO＝DO</span>（仮定）、● ∠AOC＝∠BOD（対頂角）→ 2 辺とその<b>間の角</b> → Ⅱ＝オ</p>')
    s3 = step(3, '証明のテンプレに入れる', pf([
        ('△AOC と △BOD において',),
        ('AO＝BO', '仮定', '①'),
        ('CO＝DO', '仮定', '②'),
        ('∠AOC＝∠BOD', '<span class="r">対頂角</span>は等しい', '③'),
        ('①，②，③より', '<span class="r">2 組の辺とその間の角</span>がそれぞれ等しい'),
        ('△AOC≡△BOD',),
        ('よって　∠ACO＝∠BDO', '合同な図形の対応する角は等しい'),
        ('<span class="r">錯角</span>が等しいので　AC∥DB', '錯角が等しければ 2 直線は平行'),
    ]) + '<p>→ Ⅲ＝イ（錯角）</p>')
    return problem([h, s1, s2, s3 + miss(['× Ⅱ を「カ 2 組の辺と 1 組の角」とする → ○ 2 辺がはさむ「間の角」でないと合同とはいえない'])])


def o11(d, pr):
    h = H(d, pr) + junban(['わり算を先にする（÷ は分数にして、左から順に）', '− (−2) を ＋2 に直してたす'])
    s1 = step(1, 'わり算の部分を分数にして計算する', calc([
        (r'2-\hl{(-16)\div4\div2}', 'わり算の部分に色'),
        (r'=2-\hl{\dfrac{-16}{4\times2}}', '÷4、÷2 は分母へ'),
        (r'=2-\hl{\dfrac{-16}{8}}=2-(-2)', '16 と 8 を約分。符号はマイナス'),
    ]))
    s2 = step(2, 'ひき算をたし算に直す', calc([(r'=2+2=4', '−(−2)＝＋2')]))
    return problem([h, s1, s2 + miss(['× 2−(−16)＝18 を先に計算する → ○ ÷ が先、＋− はあと'])], pack=True)


from figs import Plane

# ---------- 1(7) 展開図 ----------
NET = {'ア': (2, 0), 'イ': (2, 1), 'ウ': (1, 1), 'エ': (1, 2), 'オ': (0, 2), 'カ': (0, 3)}
PAIRC = {'ア': '#ffcc80', 'エ': '#ffcc80', 'イ': '#bbdefb', 'オ': '#bbdefb', 'ウ': '#c8e6c9', 'カ': '#c8e6c9'}


def fig_net2(mode=0):
    q = 52
    s = ''
    for k, (r, c) in NET.items():
        x, y = 12 + c * q, 12 + r * q
        fill = '#fff'
        if mode == 1:
            fill = '#ffcc80' if k == 'ア' else ('#e0e0e0' if k in ('イ', 'ウ') else '#fff')
        if mode == 2:
            fill = '#ffcc80' if k in ('ア', 'エ') else '#fff'
        if mode == 3:
            fill = PAIRC[k]
        s += poly([(x, y), (x + q, y), (x + q, y + q), (x, y + q)], fill, '#111', 1.8)
        s += text((x + q / 2, y + q / 2), k, 22, '#000', 'middle', 'bold')
        if mode == 1 and k in ('イ', 'ウ'):
            s += text((x + q - 10, y + 12), '×', 16, RED, 'middle', 'bold')
    if mode == 2:
        pts = [(12 + 0.5 * q, 12 + 2.5 * q), (12 + 1.5 * q, 12 + 2.5 * q), (12 + 1.5 * q, 12 + 1.5 * q), (12 + 2.5 * q, 12 + 1.5 * q)]
        s += pline(pts, RED, 2.2, '6,4')
        s += text((12 + 1.5 * q + 16, 12 + 2.5 * q + 16), '1 つとばし', 14, RED, 'start', 'bold')
    return svg(4 * q + 24, 3 * q + 24, s)


def fig_cube():
    F = [(50, 100), (160, 100), (160, 210), (50, 210)]
    dx, dy = 60, -50
    T = [F[0], F[1], (F[1][0] + dx, F[1][1] + dy), (F[0][0] + dx, F[0][1] + dy)]
    R = [F[1], (F[1][0] + dx, F[1][1] + dy), (F[2][0] + dx, F[2][1] + dy), F[2]]
    H = (F[3][0] + dx, F[3][1] + dy)
    s = poly(F, PAIRC['カ'], '#111', 2) + poly(T, PAIRC['エ'], '#111', 2) + poly(R, PAIRC['イ'], '#111', 2)
    s += line(F[3], H, '#777', 1.4, '5,4') + line(H, (F[2][0] + dx, F[2][1] + dy), '#777', 1.4, '5,4') + line(H, T[3], '#777', 1.4, '5,4')
    s += text(((F[0][0] + F[2][0]) / 2, (F[0][1] + F[2][1]) / 2), 'カ', 24, '#000', 'middle', 'bold')
    s += text(((T[0][0] + T[2][0]) / 2, (T[0][1] + T[2][1]) / 2), 'エ', 24, '#000', 'middle', 'bold')
    s += text(((R[0][0] + R[2][0]) / 2, (R[0][1] + R[2][1]) / 2), 'イ', 24, '#000', 'middle', 'bold')
    s += text((105, 236), 'ア（下）', 18, '#b45309', 'middle', 'bold') + line((105, 224), (115, 190), '#b45309', 1.4, '3,3')
    s += text((300, 40), 'ウ（奥）', 18, '#2e7d32', 'end', 'bold') + line((232, 46), (190, 90), '#2e7d32', 1.4, '3,3')
    s += text((6, 150), 'オ', 18, '#1565c0', 'start', 'bold') + text((6, 172), '（左）', 14, '#1565c0', 'start', 'bold')
    s += text((262, 140), '↕', 26, RED, 'middle', 'bold')
    s += text((262, 175), 'エ と ア', 15, RED, 'middle', 'bold') + text((262, 195), '上と下', 15, RED, 'middle', 'bold')
    return svg(310, 250, s)


def o17(d, pr):
    h = H(d, pr, fig=V.fig_net(0), figw=44) + kata(['立体で平行な面 ＝ 向かい合う面', '展開図では「1 つとばして となり」の面が向かい合う', '組み立てた立体で確かめる'])
    s1 = step(1, 'ア のとなりの面を消す', '<p>ア と辺でくっつく イ、組み立てると ア にくっつく ウ は、平行ではない（×）。</p>', fig_net2(1), 46)
    s2 = step(2, '「1 つとばし」の面をさがす', '<p>ア→イ→ウ→エ と、階段のように並んでいる。<br>ア から 1 つとばした ウ の先、<b class="r">エ</b> が ア と向かい合う。</p>', fig_net2(2), 46)
    s3 = step(3, '向かい合う面の組に色をぬる', '<p>同じ色どうしが向かい合う面。<br><span style="background:#ffcc80">ア と エ</span>、<span style="background:#bbdefb">イ と オ</span>、<span style="background:#c8e6c9">ウ と カ</span></p>', fig_net2(3), 46)
    s4 = step(4, '組み立てて確かめる', '<p>ア を下の面にして組み立てると、<br>イ が右、ウ が奥、<b class="r">エ が上</b>、オ が左、カ が手前。<br>→ ア（下）と エ（上）は平行。</p>', fig_cube(), 60)
    return problem([h, s1, s2, s3, s4 + miss(['× となりの イ を答える → ○ 辺でくっつく面は垂直。平行な面は 1 つとばし'])], nocol=True)


# ---------- 大問3 すごろく ----------
BW = 50


def _cx(i):
    return 12 + i * BW + (BW - 6) / 2


def _arc(i, j, color, lab, below=False, lift=0):
    x1, x2 = _cx(i), _cx(j)
    y0 = 148 if below else 72
    k = 1 if below else -1
    hgt = 16 + 3 * abs(j - i) + lift
    mx = (x1 + x2) / 2
    d = 'M %.1f %.1f Q %.1f %.1f %.1f %.1f' % (x1, y0, mx, y0 + k * hgt * 2, x2, y0)
    s = '<path d="%s" fill="none" stroke="%s" stroke-width="2.4"/>' % (d, color)
    a = math.atan2(0 - k * hgt * 2, x2 - mx) if False else math.atan2(y0 - (y0 + k * hgt * 2), x2 - mx)
    h1 = (x2 - 10 * math.cos(a - 0.45), y0 - 10 * math.sin(a - 0.45))
    h2 = (x2 - 10 * math.cos(a + 0.45), y0 - 10 * math.sin(a + 0.45))
    s += poly([(x2, y0), h1, h2], color, color, 1)
    s += text((mx, y0 + k * (hgt + 14)), lab, 18, color, 'middle', 'bold')
    return s


def fig_bd(arcs=(), hl=None, note=None):
    labels = ['S', '1', '2', '3', '4', '5', '6', 'G']
    s = ''
    for i, t in enumerate(labels):
        x = 12 + i * BW
        fill = '#e8edf3' if t in ('S', 'G') else ('#fbd9bd' if t == '5' else '#fff')
        if hl is not None and i == hl:
            fill = '#ffcdd2'
        s += poly([(x, 90), (x + BW - 6, 90), (x + BW - 6, 130), (x, 130)], fill, RED if (hl == i) else '#111', 2.6 if hl == i else 1.6)
        s += text((x + (BW - 6) / 2, 110), t, 19, '#000', 'middle', 'bold')
    for a in arcs:
        s += _arc(*a)
    if note:
        s += text((8 * BW + 10, 195), note, 15, '#333', 'end', 'bold')
    return svg(8 * BW + 20, 205, s)


def bd(arcs=(), hl=None, note=None, w=100):
    return '<div style="width:%dmm;margin:1mm 0">%s</div>' % (w, fig_bd(arcs, hl, note))


def o31(d, pr):
    h = H(d, pr) + kata(['1 回ずつ、コマを図の上で動かす', '［5］に止まったら S にもどる', 'G をこえたら、こえた分だけもどる（折り返す）'])
    s1 = step(1, '1 回目：5', '<p>S から 5 進んで［5］に止まる → <b class="r">S にもどる</b>。</p>' + bd([(0, 5, BLU, '5 進む'), (5, 0, RED, 'S にもどる', True)], 0))
    s2 = step(2, '2 回目：4', '<p>S から 4 進んで［4］。</p>' + bd([(0, 4, BLU, '4 進む')], 4))
    s3 = step(3, '3 回目：6（G で折り返す）', '<p>［4］から G までは 3 マス。6 は 3 より 3 多い → G から <b class="r">3 もどる</b>。<br>4 → 5 → 6 → G → 6 → 5 → <b class="r">4</b></p>' + bd([(4, 7, BLU, '3 進む'), (7, 4, RED, '3 もどる', True)], 4))
    return problem([h, s1, s2, s3 + miss(['× 3 回目で［5］を通ったから S にもどる → ○ もどるのは［5］に「止まった」ときだけ'])], nocol=True)


def _lb(p):
    return 'S' if p == 0 else ('G' if p == 7 else str(p))


def o32(d, pr):
    h = H(d, pr) + kata(['S から G までは 7 マス', '図で、1 回目に［5］に止まると S にもどることを確かめる', '6×6 の表のマスに「2 回目のあとの位置」を書き、G に赤○'])
    s1 = step(1, 'ゴールできる例・できない例を図で見る', '<p>（1, 6）：1 → 7 マス目 ＝ <b class="r">G</b>（○）</p>' + bd([(0, 1, BLU, '1'), (1, 7, BLU, '6 進む')], 7, w=100)
             + '<p>（5, 2）：［5］で S にもどる → 2 進んで［2］（×）</p>' + bd([(0, 5, BLU, '5'), (5, 0, RED, 'S にもどる', True), (0, 2, ORG, '2', False, 30)], 2, w=100))
    tb, cnt = val_table('1回目＼2回目', lambda a, b: _lb(sim([a, b])), lambda a, b: sim([a, b]) == 7)
    assert cnt == 5
    s2 = step(2, '表のマスに「2 回目のあとの位置」を書き、G に赤○', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (tb, calc([
        (r'\text{赤○}=5\ \text{通り}', ''),
        (r'\text{全部}=6\times6=36\ \text{通り}', ''),
        (r'\dfrac{5}{36}', ''),
    ])) + '<p class="g">1 回目が 5 の行は、いったん S にもどってから 2 回目を進める。</p>')
    return problem([h, s1, s2 + miss(['× （5, 2）も数えて 6 通りにする → ○［5］でスタートにもどるルールを使う'])], nocol=True)


def o33(d, pr):
    h = H(d, pr) + kata(['3 回目の 1 でゴール → 2 回目が終わったとき［6］にいればよい', '6×6 の表のマスに「2 回目のあとの位置」を書き、6 に赤○', '［5］で S にもどる・G で折り返すルールを図で確かめる'])
    s1 = step(1, '3 回目に 1 でゴールするには', '<p>［6］から 1 進むと G。→ 2 回目のあとに<b class="r">［6］</b>にいればよい。</p>' + bd([(6, 7, BLU, '3 回目 1')], 6, w=100))
    s2 = step(2, '折り返し・もどるの例を図で見る', '<p>（2, 6）：2 → 2＋6＝8 は G をこえる → 1 もどって［6］（○）</p>' + bd([(0, 2, BLU, '2'), (2, 7, BLU, '5 進む'), (7, 6, RED, '1 もどる', True)], 6, w=100)
             + '<p>（5, 6）：［5］で S にもどる → 6 進んで［6］（○）</p>' + bd([(0, 5, BLU, '5'), (5, 0, RED, 'S にもどる', True), (0, 6, ORG, '6 進む', False, 34)], 6, w=100))
    tb, cnt = val_table('1回目＼2回目', lambda a, b: _lb(sim([a, b])), lambda a, b: sim([a, b]) == 6)
    assert cnt == 9
    s3 = step(3, '表のマスに「2 回目のあとの位置」を書き、6 に赤○', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (tb, calc([
        (r'\text{赤○}=9\ \text{通り}', ''),
    ])) + '<p class="g">（5, 1）（5, 3）は 2 回目に［5］に止まって S にもどる。</p>')
    return problem([h, s1, s2, s3 + miss(['× （5, 6）を数え忘れる → ○ S にもどったあとも進める'])], nocol=True)


# ---------- 大問4 ----------
def fig_x2(mode):
    A, D, C, B, O = XA, XD, XC, XB, XO
    s = ''
    if mode == 1:
        s += poly([A, O, C], '#ffe082', 'none', 0, 0.8) + poly([B, O, D], '#bbdefb', 'none', 0, 0.8)
    s += line(A, B) + line(C, D)
    s += line(A, C, RED if mode == 2 else '#000', 3 if mode == 2 else 1.6) + line(D, B, RED if mode == 2 else '#000', 3 if mode == 2 else 1.6)
    for p, nm, dx, dy in [(A, 'A', -12, -6), (D, 'D', 12, -6), (C, 'C', -12, 8), (B, 'B', 12, 8), (O, 'O', 0, -16)]:
        s += text((p[0] + dx, p[1] + dy), nm, 17, '#000', 'middle', 'bold')
    if mode == 1:
        s += angmark(O, A, C, 16, ORG, 1.8, fill='#ffcc80') + angmark(O, B, D, 16, ORG, 1.8, fill='#ffcc80')
        s += text((O[0] - 34, O[1]), '●', 10, ORG) + text((O[0] + 34, O[1]), '●', 10, ORG)
    if mode == 2:
        s += angmark(C, A, O, 22, BLU, 2.2, fill='#bbdefb') + angmark(D, B, O, 22, BLU, 2.2, fill='#bbdefb')
        s += pline([(C[0] + 4, C[1] - 4), (D[0] - 4, D[1] + 4)], BLU, 0)
        s += text((C[0] + 40, C[1] - 6), '錯角', 14, BLU, 'start', 'bold') + text((D[0] - 40, D[1] + 8), '錯角', 14, BLU, 'end', 'bold')
    return svg(220, 160, s)


def o4(d, pr):
    h = H(d, pr) + kata(['証明する 2 つの三角形（△AOC と △BOD）をぬき出し、向きをそろえて並べる', '等しい辺・角に同じ印をつける', '合同 → 対応する角が等しい → 錯角が等しい → 平行'])
    s1 = step(1, '2 つの三角形を見つける', '<p>△AOC（黄）と △BOD（青）。<br>O で向かい合う角（●）は<b>対頂角</b> → Ⅰ＝ウ</p>', fig_x2(1), 52)
    s2 = step(2, '向きをそろえて並べ、印をつける', '<p>O を上、A と B を左下、C と D を右下にそろえる。</p><div style="width:110mm;margin:0 auto">%s</div>' % pair(
        [XO, XA, XC], [XO, XB, XD], 'OAC', 'OBD', angs=[(0, ORG, '#ffcc80', None)], sym='≡')
        + '<p><span class="r">AO＝BO</span>（仮定）、<span class="b">CO＝DO</span>（仮定）、● ∠AOC＝∠BOD（対頂角）→ 2 辺とその<b>間の角</b> → Ⅱ＝オ</p>')
    s3 = step(3, '合同 → 錯角が等しい → 平行', '<p>合同なので ∠ACO＝∠BDO（青の角）。<br>この 2 つの角は、直線 CD をはさんで Z の形の位置 ＝ <b class="r">錯角</b>。<br>錯角が等しい → AC∥DB（赤の線） → Ⅲ＝イ</p>', fig_x2(2), 52)
    s4 = step(4, '証明のテンプレに入れる', pf([
        ('△AOC と △BOD において',),
        ('AO＝BO', '仮定', '①'),
        ('CO＝DO', '仮定', '②'),
        ('∠AOC＝∠BOD', '<span class="r">対頂角</span>は等しい', '③'),
        ('①，②，③より', '<span class="r">2 組の辺とその間の角</span>がそれぞれ等しい'),
        ('△AOC≡△BOD',),
        ('よって　∠ACO＝∠BDO', '合同な図形の対応する角は等しい'),
        ('<span class="r">錯角</span>が等しいので　AC∥DB', '錯角が等しければ 2 直線は平行'),
    ]))
    return problem([h, s1, s2, s3, s4 + miss(['× Ⅱ を「カ 2 組の辺と 1 組の角」とする → ○ 2 辺がはさむ「間の角」でないと合同とはいえない'])], nocol=True)


# ---------- 大問5 ----------
def fig_g(stage):
    pl = Plane(270, 270, -3.4, 5.2, -0.9, 9.4)
    pl.curve(lambda x: x * x / 2, -3.2, 4.3)
    A, B = (-2, 2), (4, 8)
    if stage == '1':
        pl.seg(A, (-2, 0), RED, 1.6, '4,3'); pl.seg(A, (0, 2), RED, 1.6, '4,3')
        pl.lab((-2, 0), 'x＝−2', 0, 21, 18, RED, bold=True); pl.lab((0, 2), 'y＝2', 30, 0, 21, RED, bold=True)
        pl.pt(A, 'A(−2, 2)', -8, -16, RED, 21, 5)
        return pl.svg()
    if stage != '3a':
        pl.seg((-3.2, 0.8), (5.0, 9.0), '#111', 2)
    pl.pt(A, 'A', -14, -8, '#111', 18); pl.pt(B, 'B', 14, 6, '#111', 18)
    if stage == '2a':
        pl.seg(A, (4, 2), BLU, 3); pl.seg((4, 2), B, RED, 3)
        pl.lab((1, 2), 'x の増加量 6', 0, 21, 21, BLU, bold=True)
        pl.lab((4, 5), 'y の増加量 6', -8, 0, 21, RED, 'end', bold=True)
    if stage == '2b':
        pl.pt((0, 4), '切片 4', -40, -6, RED, 21, 6)
        pl.lab((2.5, 6.5), 'y＝x＋b', -60, -10, 21, BLU, bold=True)
    if stage == '3a':
        pl.seg((-3.2, 2), (5, 2), RED, 1.6, '5,4'); pl.lab((4.6, 2), 'y＝2', 0, -12, 21, RED, bold=True)
        pl.pt((2, 2), 'P(2, 2)', 6, 20, RED, 21, 5)
        pl.lab((-2, 2), '', 0, 0)
    if stage == '3c':
        pl.seg((2, -0.6), (2, 9), '#888', 1.4, '5,3')
        pl.add('<polygon points="%s" fill="#ffe0b2" stroke="none"/>' % ' '.join('%.1f,%.1f' % (pl.X(p[0]), pl.Y(p[1])) for p in (A, (2, 2), (2, 6))))
        pl.seg((2, 2), (2, 6), RED, 3.5); pl.lab((2, 4), '底辺 4', 10, 0, 21, RED, 'start', bold=True)
        pl.seg(A, (2, 2), BLU, 3.5); pl.lab((0, 2), '高さ 4', 0, 21, 21, BLU, bold=True)
        pl.pt((2, 6), 'Q', -14, -8, '#111', 18); pl.pt((2, 2), 'P', 14, 14, '#111', 18)
    if stage == '4a':
        P, M = (1, 0.5), (1, 5)
        for tri, col in (((A, P, M), '#ffe0b2'), ((B, P, M), '#bbdefb')):
            pl.add('<polygon points="%s" fill="%s" stroke="#111" stroke-width="1.6"/>' % (' '.join('%.1f,%.1f' % (pl.X(p[0]), pl.Y(p[1])) for p in tri), col))
        pl.pt(P, 'P', 14, 12, '#111', 18); pl.pt(M, 'M', -16, -8, RED, 21, 5)
        pl.lab(((A[0] + M[0]) / 2, (A[1] + M[1]) / 2), '〇', -6, -12, 15, RED, bold=True)
        pl.lab(((B[0] + M[0]) / 2, (B[1] + M[1]) / 2), '〇', -6, -12, 15, RED, bold=True)
    if stage == '4c':
        pl.seg((1, -0.6), (1, 9.2), RED, 3); pl.lab((1, 9.0), 'x＝1', 34, 6, 21, RED, bold=True)
        pl.pt((1, 5), 'M(1, 5)', -42, -6, RED, 21, 5); pl.pt((1, 0.5), 'P', 14, 12, '#111', 18)
    return pl.svg()


def o51(d, pr):
    h = H(d, pr) + kata(['グラフ上の点 A の x、y を y＝ax² にそのまま入れる'])
    s1 = step(1, 'A の x と y を読む', '<p>A(−2, 2) → <span class="r">x＝−2、y＝2</span></p>', fig_g('1'), 58)
    s2 = step(2, 'y＝ax² に入れる', calc([
        (r'2=a\times(-2)^2', 'x に −2、y に 2'),
        (r'2=4a', '(−2)×(−2)＝4'),
        (r'a=\dfrac{2}{4}=\dfrac{1}{2}', '2 で約分'),
    ]) + why('確かめ：B(4, 8) も　\\(\\dfrac12\\times4^2=8\\) → OK'))
    return problem([h, s1, s2], nocol=True)


def o52(d, pr):
    h = H(d, pr) + kata(['傾き ＝ y の増加量 を x の増加量 でわる（図の直角三角形）', 'y＝x＋b に A を入れて切片 b を求める'])
    s1 = step(1, '傾きを求める', '<p>A から B へ、横に <b class="b">6</b>、たてに <b class="r">6</b> 進む。</p>' + calc([
        (r'x\ \text{の増加量}=4-(-2)=6', ''),
        (r'y\ \text{の増加量}=8-2=6', ''),
        (r'\text{傾き}=\dfrac{6}{6}=1', 'y の増加量 を x の増加量 でわる'),
    ]), fig_g('2a'), 58)
    s2 = step(2, 'A(−2, 2) を入れて切片を求める', calc([
        (r'y=x+b', '傾き 1'),
        (r'2=-2+b', 'x に −2、y に 2'),
        (r'b=4', '−2 を移項'),
    ]) + '<p>→ <b class="r">y＝x＋4</b>（y 軸と 4 で交わる）</p>', fig_g('2b'), 58)
    return problem([h, s1, s2], nocol=True)


def o53(d, pr):
    h = H(d, pr) + kata(['PQ はたての線。PQ を底辺にすると、高さは A から ℓ までの横のきょり'])
    s1 = step(1, 'P の座標を求める（y＝2 の横線と放物線）', calc([
        (r'2=\dfrac{1}{2}x^2', 'P の y は 2'),
        (r'x^2=4,\quad x=\pm2', ''),
    ]) + '<p>x＝−2 は A。だから <b class="r">P(2, 2)</b></p>', fig_g('3a'), 58)
    s2 = step(2, 'Q の座標と PQ の長さ', calc([
        (r'Q:\ y=2+4=6', 'y＝x＋4 に x＝2'),
        (r'PQ=6-2=4', '上の y − 下の y'),
    ]), V.fig_p24(1, 0.9), 58)
    s3 = step(3, '底辺 PQ、高さ（A から ℓ まで）で面積', calc([
        (r'\text{高さ}=2-(-2)=4', '右の x − 左の x'),
        (r'\triangle APQ=\dfrac{4\times4}{2}=8', '底辺 × 高さ を 2 でわる'),
    ]), fig_g('3c'), 58)
    return problem([h, s1, s2, s3 + miss(['× 高さを A の y 座標 2 とする → ○ たての底辺には「横のきょり」が高さ'])], nocol=True)


def o54(d, pr):
    h = H(d, pr) + kata(['ℓ は △APB の頂点 P を通る', '頂点を通る直線が面積を 2 等分するのは、向かい側の辺 AB の中点 M を通るとき'])
    s1 = step(1, 'なぜ中点を通ればよいのか', '<p>ℓ と AB の交点を M とすると、△APM（オレンジ）と △BPM（青）は頂点 P が同じ。<br>AM＝MB（〇）なら底辺が等しいので、面積も等しい。</p>', fig_g('4a'), 58)
    s2 = step(2, 'AB の中点 M を求める', calc([
        (r'M=\left(\dfrac{-2+4}{2},\ \dfrac{2+8}{2}\right)=(1,\ 5)', 'x どうし、y どうしをたして 2 でわる'),
    ]), V.fig_p24(2, 0.9), 58)
    s3 = step(3, 'ℓ の式', '<p>ℓ は x 軸に垂直で M を通る → x 座標がいつも 1。</p>' + calc([(r'x=1', '')]), fig_g('4c'), 58)
    return problem([h, s1, s2, s3 + miss(['× y＝5 と答える → ○ たての直線は x＝□'])], nocol=True)


OV = {'1（1）': o11, '1（7）': o17, '3（1）': o31, '5（1）': o51, '5（2）': o52, '5（3）': o53, '5（4）': o54, '1（2）': o12, '1（5）': o15, '1（8）': o18, '2（2）': o22, '3（2）': o32, '3（3）': o33, '4': o4}
TITLE, PROBS, COVER = make(2024, OV)
