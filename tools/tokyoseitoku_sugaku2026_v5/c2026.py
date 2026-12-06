# -*- coding: utf-8 -*-
"""東京成徳大深谷 2026年度 数学 くわしい解説 v5（公立2026 r6 と同じ形）"""
import math
from lib import *
from figs import Fig, Plane

TITLE = '東京成徳大深谷高校 2026年度 数学 くわしい解説'


# ====================== 図 ======================
def fig_bar():
    s = ''
    x0, W = 20, 300
    cw = W / 10
    for i in range(10):
        fill = '#bbdefb' if i < 8 else '#eeeeee'
        s += poly([(x0 + i * cw, 50), (x0 + (i + 1) * cw, 50), (x0 + (i + 1) * cw, 82), (x0 + i * cw, 82)], fill, '#555', 1)
    s += poly([(x0, 50), (x0 + W, 50), (x0 + W, 82), (x0, 82)], 'none', '#000', 2)
    s += line((x0, 36), (x0 + W, 36), NAVY, 1.6) + line((x0, 30), (x0, 42), NAVY, 1.6) + line((x0 + W, 30), (x0 + W, 42), NAVY, 1.6)
    s += text((x0 + W / 2, 20), '定価 x 円（10 割＝1）', 15, NAVY, 'middle', 'bold')
    s += line((x0, 98), (x0 + 8 * cw, 98), BLU, 1.6) + line((x0, 92), (x0, 104), BLU, 1.6) + line((x0 + 8 * cw, 92), (x0 + 8 * cw, 104), BLU, 1.6)
    s += text((x0 + 4 * cw, 116), '代金 600 円（8 割＝0.8）', 15, BLU, 'middle', 'bold')
    s += text((x0 + 9 * cw, 116), '2 割引く', 13, '#666')
    return svg(340, 128, s)


def fig_fish():
    s = ''
    # 標本 25 匹（赤 6）
    s += text((40, 22), '取り出した', 13, '#000') + text((40, 40), '25 匹', 15, '#000', 'middle', 'bold')
    for i in range(25):
        c = RED if i < 6 else '#fff'
        s += circle((90 + (i % 13) * 17, 18 + (i // 13) * 20), 6.5, '#555', 1.2, c)
    s += text((330, 28), '赤 6 匹', 15, RED, 'start', 'bold')
    s += line((200, 58), (200, 92), NAVY, 2) + '<polygon points="200,98 194,88 206,88" fill="%s"/>' % NAVY
    s += text((212, 76), '赤の割合は同じ', 15, NAVY, 'start', 'bold')
    s += text((40, 122), '全部', 13, '#000') + text((40, 140), '500 匹', 15, '#000', 'middle', 'bold')
    s += poly([(80, 110), (320, 110), (320, 150), (80, 150)], '#f5f5f5', '#555', 1.4)
    s += poly([(80, 110), (80 + 240 * 6 / 25, 110), (80 + 240 * 6 / 25, 150), (80, 150)], '#ffcdd2', RED, 1.4)
    s += text((80 + 120 * 6 / 25, 130), '赤 ?', 15, RED, 'middle', 'bold')
    s += text((330, 130), 'x 匹', 15, RED, 'start', 'bold')
    return svg(420, 160, s)


# ---- 正四角すい ----
PY = dict(O=(130, 22), A=(45, 150), B=(100, 185), C=(215, 165), D=(160, 130))
PY_HID = {'AD', 'DC', 'OD'}


def fig_pyr(mode=0):
    P = PY
    s = ''
    if mode == 2:
        s += poly([P['A'], P['B'], P['C'], P['D']], '#fff59d', ORG, 1, 0.9)
    edges = ['OA', 'OB', 'OC', 'OD', 'AB', 'BC', 'CD', 'AD']
    for e in edges:
        a, b = P[e[0]], P[e[1]]
        dash = '6,4' if e in PY_HID else None
        col, w = '#000', 1.6
        if mode == 1 and e in ('OB', 'OC', 'AB', 'CD'):
            col, w = '#9e9e9e', 4
        if mode == 2 and e == 'AD':
            col, w = BLU, 4
        if mode == 3 and e in ('OA', 'OD'):
            col, w = ORG, 4.5
        if mode == 3 and e in ('OB', 'OC', 'AB', 'CD', 'AD'):
            col, w = '#c8c8c8', 1.4
        s += line(a, b, col, w, dash)
    s += line(P['B'], P['C'], RED, 4.5)
    off = dict(O=(0, -13), A=(-13, 0), B=(-4, 14), C=(13, 2), D=(9, -11))
    for k, (dx, dy) in off.items():
        s += text((P[k][0] + dx, P[k][1] + dy), k, 16, '#000', 'middle', 'bold')
    if mode == 1:
        for e in ('OB', 'OC', 'AB', 'CD'):
            a, b = P[e[0]], P[e[1]]
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            s += text((mx + 9, my - 2), '×', 18, '#616161', 'middle', 'bold')
    return svg(240, 200, s)


def fig_base():
    """底面 ABCD を見取図と同じ向きでぬき出す"""
    P = PY
    s = poly([P['A'], P['B'], P['C'], P['D']], '#fff59d', '#000', 1.6, 0.9)
    s = s.replace('points="', 'points="', 1)
    s += line(P['B'], P['C'], RED, 4.5) + line(P['A'], P['D'], BLU, 4.5)
    for e, col in (('BC', RED), ('AD', BLU)):
        a, b = P[e[0]], P[e[1]]
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        ux, uy = (b[0] - a[0]), (b[1] - a[1])
        L = math.hypot(ux, uy)
        ux, uy = ux / L, uy / L
        tip = (mx + ux * 7, my + uy * 7)
        nx, ny = -uy, ux
        s += '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s"/>' % (tip[0], tip[1], mx - ux * 5 + nx * 6, my - uy * 5 + ny * 6, mx - ux * 5 - nx * 6, my - uy * 5 - ny * 6, col)
    off = dict(A=(-13, 0), B=(-4, 14), C=(13, 2), D=(9, -11))
    for k, (dx, dy) in off.items():
        s += text((P[k][0] + dx, P[k][1] + dy), k, 16, '#000', 'middle', 'bold')
    s += text((130, 112), '底面（正方形）', 13, '#555')
    return '<svg class="fig" viewBox="20 100 220 100" xmlns="http://www.w3.org/2000/svg" style="font-family:\'BIZ UDPGothic\'">%s</svg>' % s


# ---- 確率の樹形図（6 個から戻さず 2 個） ----
def fig_tree6():
    rh = 22
    s = ''
    cnt = 0
    for col in range(3):
        x0 = 6 + col * 165
        y = 18
        for a in (1 + 2 * col, 2 + 2 * col):
            leaves = [b for b in range(1, 7) if b != a]
            ys = [y + k * rh for k in range(5)]
            ry = (ys[0] + ys[-1]) / 2
            ae = a % 2 == 0
            s += text((x0 + 14, ry), str(a), 19, RED if ae else '#000', 'middle', 'bold')
            for b, yy in zip(leaves, ys):
                ok = ae and b % 2 == 0
                s += line((x0 + 27, ry), (x0 + 72, yy), '#888', 1.1)
                s += text((x0 + 86, yy), str(b), 17, RED if ok else '#000', 'middle', 'bold' if ok else 'normal')
                if ok:
                    cnt += 1
                    s += text((x0 + 116, yy), '○', 17, RED, 'middle', 'bold')
            y = ys[-1] + rh * 1.7
    for col in range(3):
        x0 = 6 + col * 165
        s += text((x0 + 14, 262), '1回目', 12, '#666') + text((x0 + 86, 262), '2回目', 12, '#666')
    assert cnt == 6
    return svg(500, 272, s, maxw=560)


def dice_table(cond):
    h = ['<table class="grid" style="font-size:12pt"><tr><th>m＼n</th>' + ''.join('<th>%d</th>' % n for n in range(1, 7)) + '<th>○の数</th></tr>']
    tot = 0
    for mm in range(1, 7):
        c = 0
        row = '<tr><th>%d</th>' % mm
        for n in range(1, 7):
            if cond(mm, n):
                row += '<td class="y">○</td>'
                c += 1
            else:
                row += '<td class="gr">×</td>'
        tot += c
        h.append(row + '<td><b>%d</b></td></tr>' % c)
    h.append('</table>')
    return ''.join(h), tot


# ---- 正三角形と相似 ----
TB, TC = (25, 215), (245, 215)
TA = (135, 215 - 220 * math.sqrt(3) / 2)
TP = lerp(TB, TC, 0.4)
TQ = lerp(TB, TA, 0.24)


def fig_tri(stage=0, lens=False):
    A, B, C, P, Q = TA, TB, TC, TP, TQ
    s = ''
    if stage >= 1:
        s += poly([A, C, P], '#ffe082', ORG, 1, 0.75) + poly([P, B, Q], '#bbdefb', BLU, 1, 0.75)
    s += poly([A, B, C], 'none', '#000', 1.8) + line(A, P, '#000', 1.6) + line(P, Q, '#000', 1.6)
    s += text((A[0], A[1] - 13), 'A', 16, '#000', 'middle', 'bold') + text((B[0] - 12, B[1] + 4), 'B', 16, '#000', 'middle', 'bold')
    s += text((C[0] + 12, C[1] + 4), 'C', 16, '#000', 'middle', 'bold') + text((P[0], P[1] + 16), 'P', 16, '#000', 'middle', 'bold')
    s += text((Q[0] - 14, Q[1] - 2), 'Q', 16, '#000', 'middle', 'bold')
    # ∠APQ = 60°
    s += angmark(P, A, Q, 22, RED, 2, label='60°', at=(P[0] - 28, P[1] - 78), lcolor=RED)
    if stage >= 1:
        s += angmark(C, A, P, 24, BLU, 2, fill='#90caf9', label='60°', at=(C[0] + 4, C[1] - 58), lcolor=BLU)
        s += angmark(B, P, Q, 24, BLU, 2, fill='#90caf9', label='60°', at=(B[0] + 40, B[1] + 30), lcolor=BLU)
    if stage >= 2:
        s += angmark(A, P, C, 34, ORG, 2.2, fill='#ffcc80')
        s += angmark(P, Q, B, 34, ORG, 2.2, fill='#ffcc80')
        am = lerp(A, lerp(P, C, 0.5), 0.2)
        s += text(am, '●', 11, ORG)
        s += text((P[0] - 26, P[1] - 9), '●', 11, ORG)
    if lens:
        s += text(((B[0] + P[0]) / 2, B[1] + 16), '4', 16, BLU, 'middle', 'bold')
        s += text(((P[0] + C[0]) / 2, B[1] + 16), '6', 16, BLU, 'middle', 'bold')
        s += text(((A[0] + C[0]) / 2 + 14, (A[1] + C[1]) / 2), '10', 16, BLU, 'middle', 'bold')
    return svg(270, 252, s)


def _tri_pts(base_r, k, ox):
    """60° の頂点を右下、もう一方の辺の頂点を左下、残りを上に置く。
    base_r: (右下→左下の長さ, 右下→上の長さ)"""
    R = (ox, 170)
    L = (ox - base_r[0] * k, 170)
    T = (ox + base_r[1] * k * math.cos(math.radians(120)), 170 - base_r[1] * k * math.sin(math.radians(120)))
    return T, R, L


def fig_pair(lens=False):
    # △ACP：A 上、C 右下（60°）、P 左下。CP＝6、CA＝10
    A, C, P = _tri_pts((6, 10), 15, 130)
    # △PBQ：P 上、B 右下（60°）、Q 左下。BQ＝12/5、BP＝4
    P2, B2, Q2 = _tri_pts((2.4, 4), 34, 330)
    s = poly([A, C, P], '#ffe082', ORG, 1.8, 0.8) + poly([P2, B2, Q2], '#bbdefb', BLU, 1.8, 0.8)
    s += text((A[0], A[1] - 13), 'A', 16, '#000', 'middle', 'bold') + text((C[0] + 12, C[1] + 4), 'C', 16, '#000', 'middle', 'bold') + text((P[0] - 12, P[1] + 4), 'P', 16, '#000', 'middle', 'bold')
    s += text((P2[0], P2[1] - 13), 'P', 16, '#000', 'middle', 'bold') + text((B2[0] + 12, B2[1] + 4), 'B', 16, '#000', 'middle', 'bold') + text((Q2[0] - 12, Q2[1] + 4), 'Q', 16, '#000', 'middle', 'bold')
    s += angmark(C, A, P, 22, BLU, 2, fill='#90caf9') + angmark(B2, P2, Q2, 22, BLU, 2, fill='#90caf9')
    s += arrow_label((C[0] + 22, C[1] - 52), (C[0] - 10, C[1] - 10), '60°', 14, BLU)
    s += arrow_label((B2[0] + 22, B2[1] - 52), (B2[0] - 10, B2[1] - 10), '60°', 14, BLU)
    s += angmark(A, P, C, 26, ORG, 2, fill='#ffcc80') + angmark(P2, Q2, B2, 26, ORG, 2, fill='#ffcc80')
    s += text(lerp(A, lerp(P, C, 0.5), 0.16), '●', 10, ORG) + text(lerp(P2, lerp(Q2, B2, 0.5), 0.2), '●', 10, ORG)
    s += text((230, 120), '∽', 30, '#000', 'middle', 'bold')
    if lens:
        s += text(((A[0] + C[0]) / 2 + 14, (A[1] + C[1]) / 2), '10', 16, RED, 'middle', 'bold')
        s += text(((C[0] + P[0]) / 2, 186), '6', 16, RED, 'middle', 'bold')
        s += text(((P2[0] + B2[0]) / 2 + 12, (P2[1] + B2[1]) / 2), '4', 16, RED, 'middle', 'bold')
        s += text(((B2[0] + Q2[0]) / 2, 186), 'BQ', 15, RED, 'middle', 'bold')
    return svg(370, 195, s)


# ---- 関数 ----
def fig_q5(t=None, mark=0):
    pl = Plane(250, 290, -3.2, 3.6, -9.5, 10.5)
    pl.curve(lambda x: -x * x, -3.2, 3.2)
    pl.curve(lambda x: 2 * x + 3, -3.2, 3.6)
    pl.lab((3.35, 9.5), '①', size=16)
    pl.lab((2.75, -8.8), '②', size=16)
    tt = t if t else 2.2
    pl.seg((tt, 2 * tt + 3), (tt, -tt * tt), '#111', 1.8)
    pl.pt((tt, 2 * tt + 3), 'A', 12, -6)
    pl.pt((tt, -tt * tt), 'B', 14, 4)
    pl.pt((tt, 0), 'P', 12, -12)
    if mark == 1:
        pl.seg((0, 0), (tt, 2 * tt + 3), BLU, 2, '5,4')
        pl.seg((0, 0), (tt, -tt * tt), BLU, 2, '5,4')
        pl.seg((tt, 2 * tt + 3), (tt, -tt * tt), RED, 4)
        pl.seg((0, 0), (tt, 0), BLU, 4)
        pl.lab((tt, 2 * tt + 3), '(2, 7)', -36, 0, 15, RED, bold=True)
        pl.lab((tt, -tt * tt), '(2, −4)', -40, 0, 15, RED, bold=True)
        pl.lab((tt / 2, 0), '2', 0, 14, 16, BLU, bold=True)
    return pl.svg()


def fig_q51():
    pl = Plane(250, 230, -3.4, 2.2, -5.2, 4.2)
    pl.curve(lambda x: -x * x, -2.3, 2.1)
    pl.pt((-2, -4), '(−2, −4)', -8, -16, size=15)
    pl.pt((0, 0))
    pl.seg((-2, -4), (0, 0), BLU, 2.5)
    pl.lab((1.3, -3.2), 'y = −x²', 0, 0, 15)
    pl.lab((-1.5, 1.6), 'x：−2 → 0', 0, 0, 15, RED, bold=True)
    return pl.svg()


def fig_q53():
    pl = Plane(250, 300, -3.2, 4.4, -10.5, 11)
    pl.curve(lambda x: -x * x, -3.2, 3.3)
    pl.curve(lambda x: 2 * x + 3, -3.2, 4)
    pl.seg((3, 9), (3, -9), '#111', 1.8)
    pl.seg((0, 0), (3, 9), BLU, 2)
    pl.seg((0, 0), (3, -9), BLU, 2)
    pl.seg((3, 9), (3, 0), RED, 4)
    pl.seg((3, 0), (3, -9), ORG, 4)
    pl.pt((3, 9), 'A(3, 9)', -40, -4, size=15)
    pl.pt((3, -9), 'B(3, −9)', -44, 6, size=15)
    pl.pt((3, 0), 'P', 14, -12)
    pl.lab((3, 4.5), '9', 14, 0, 16, RED, bold=True)
    pl.lab((3, -4.5), '9', 14, 0, 16, ORG, bold=True)
    return pl.svg()


def pairs(prod, target, rows):
    """因数分解の組さがし表。rows: [(a, b), ...]"""
    h = '<table class="grid"><tr><th>かけて %s</th><th>たすと</th><th></th></tr>' % prod
    for a, b in rows:
        ok = a + b == target
        h += '<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (
            m('%s\\times%s' % (a if a >= 0 else '(%d)' % a, b if b >= 0 else '(%d)' % b)),
            m('%d' % (a + b)), '<span class="r">○ %d になる</span>' % target if ok else '<span style="color:#999">×</span>')
    return h + '</table>'


HENKA = (r'変化の割合（\(y=ax^2\)）',
         r'<p>\(x\) が \(x_1\) から \(x_2\) まで増えるとき</p><p style="font-size:14pt">変化の割合 ＝ \(a\times(x_1+x_2)\)</p>'
         r'<p class="g">（はじめの x と おわりの x をたして、a をかける）</p>')


# ====================== 大問1 ======================
U1 = '大問1'


def p1():
    h = section('大問1　小問集合（計算・方程式・図形）') + head('正負の数', U1 + '(1)', 'わり算を先に計算する')
    h += mondai(r'\(-8+16\div4\) を計算しなさい。') + answer(m('-4'))
    h += junban(['わり算（÷）を先に計算する', 'そのあと、たし算'])
    s = step(1, 'わり算 → たし算', calc([
        (r'-8+16\div4', ''),
        (r'=-8+\colorbox{#fff59d}{$4$}', '16÷4＝4（わり算だけ先）'),
        (r'=-4', '−8＋4：ちがう符号は ひき算。8−4＝4、大きい方（8）の − をつける'),
    ]))
    return problem([h, s + miss([r'× \(-8+16=8,\ 8\div4=2\)（左から順に計算した） → ○ ×÷ が先、＋− があと'])], pack=True)


def p2():
    h = head('文字式', U1 + '(2)', 'かっこをはずして、同じ文字をまとめる')
    h += mondai(r'\(2a+b+\dfrac{1}{3}(a-6b)\) を計算しなさい。') + answer(m(r'\dfrac{7}{3}a-b'))
    h += junban([r'\(\dfrac{1}{3}\) を、かっこの中の \(a\) と \(-6b\) の両方にかける',
                 r'\(2a\) を分母 1 の分数 \(\dfrac{2}{1}a\) にして、分母 3 に通分する', r'\(a\) どうし、\(b\) どうしをまとめる'])
    s1 = step(1, 'かっこをはずす（分配法則）', calc([
        (r'2a+b+\dfrac{1}{3}(a-6b)', ''),
        (r'=2a+b+\dfrac{1}{3}a-\dfrac{6}{3}b', r'① \(\frac{1}{3}\times a\)　② \(\frac{1}{3}\times(-6b)\)'),
        (r'=2a+b+\dfrac{1}{3}a-2b', '6÷3＝2'),
    ]))
    s2 = step(2, 'a どうし：分母を 1 にして通分', calc([
        (r'2a+\dfrac{1}{3}a=\dfrac{2}{1}a+\dfrac{1}{3}a', '2 は分母を 1 にする'),
        (r'=\dfrac{6}{3}a+\dfrac{1}{3}a', '分母と分子に 3 をかけて、分母を 3 にそろえる'),
        (r'=\dfrac{7}{3}a', '6＋1＝7'),
    ]))
    s3 = step(3, 'b どうしをまとめる', calc([
        (r'b-2b=1b-2b=-b', 'b は 1b。1−2＝−1'),
        (r'\text{答え}\ \ \dfrac{7}{3}a-b', ''),
    ]))
    return problem([h, s1, s2, s3 + miss([r'× \(\dfrac{1}{3}\) を \(a\) にだけかけて、\(-6b\) をそのまま残す → ○ かっこの中の全部の項にかける'])])


def p3():
    h = head('式の計算', U1 + '(3)', '単項式の乗法・除法')
    h += mondai(r'\(ab^2\div4ab\times(-12b)\) を計算しなさい。') + answer(m('-3b^2'))
    h += junban(['答えの符号を先に決める（− の数を数える）', '÷ のうしろの式を分母に入れて、1 本の分数にする', '数どうし・文字どうしを約分する'])
    s1 = step(1, '符号を決める', '<p>− は \\((-12b)\\) の 1 個（奇数）→ 答えは <span class="r">−</span></p>')
    s2 = step(2, '1 本の分数にして約分', calc([
        (r'ab^2\div4ab\times(-12b)', ''),
        (r'=-\dfrac{ab^2\times12b}{4ab}', '÷ のうしろ（4ab）だけ分母へ'),
        (r'=-\dfrac{a\times b\times b\times\overset{3}{\cancel{12}}\times b}{\cancel{4}\times a\times b}', 'かけ算の形にばらす。12÷4＝3'),
        (r'=-\dfrac{\cancel{a}\times\cancel{b}\times b\times3\times b}{\cancel{a}\times\cancel{b}}', '上と下の a, b を 1 つずつ消す'),
        (r'=-3\times b\times b', '残ったもの'),
        (r'=-3b^2', 'b×b＝b²'),
    ]))
    return problem([h, s1, s2 + miss([r'× \(-12b\) まで分母に入れる → ○ 分母に入るのは ÷ のすぐうしろの 4ab だけ'])])


def p4():
    h = head('平方根', U1 + '(4)', '4 回かけて展開する')
    h += mondai(r'\((\sqrt5+\sqrt3)(\sqrt5-2\sqrt3)\) を計算しなさい。') + answer(m(r'-1-\sqrt{15}'))
    h += junban(['前のかっこの 2 つの項を、うしろのかっこの 2 つの項に 1 回ずつかける（4 回）', r'\(\sqrt3\times\sqrt3=3\) のように、同じ √ どうしは √ がはずれる', '数どうし、√15 どうしをまとめる'])
    s1 = step(1, '4 回かける', calc([
        (r'(\sqrt5+\sqrt3)(\sqrt5-2\sqrt3)', ''),
        (r'=\sqrt5\times\sqrt5+\sqrt5\times(-2\sqrt3)+\sqrt3\times\sqrt5+\sqrt3\times(-2\sqrt3)', '①②③④の順にかける'),
        (r'=5-2\sqrt{15}+\sqrt{15}-2\times3', '√5×√5＝5、√3×√3＝3'),
        (r'=5-2\sqrt{15}+\sqrt{15}-6', '2×3＝6'),
    ]) + '<p class="g">① √5×√5　② √5×(−2√3)　③ √3×√5　④ √3×(−2√3)</p>')
    s2 = step(2, 'なかまどうしをまとめる', calc([
        (r'=5-6-2\sqrt{15}+\sqrt{15}', '数どうし、√15 どうしを近くに'),
        (r'=-1-\sqrt{15}', '5−6＝−1、−2√15＋1√15＝−1√15'),
    ]))
    return problem([h, s1, s2 + miss([r'× \(\sqrt3\times(-2\sqrt3)=-2\sqrt9\) のまま → ○ \(\sqrt9=3\) なので \(-6\)'])])


def p5():
    h = head('2次方程式', U1 + '(5)', '因数分解できない → 解の公式')
    h += mondai(r'2次方程式 \(x^2-2x-5=0\) を解きなさい。') + answer(m(r'x=1\pm\sqrt6'))
    h += junban(['かけて −5、たして −2 の 2 つの数を 1×〇 の順にさがす', 'ない → 解の公式を使う', r'√ の中を簡単にして、分子の 2 つの項を約分する'])
    s1 = step(1, '( )( ) にできるか、組をさがす', '<div class="sflex"><div>%s</div><div class="stx"><p>どちらも −2 にならない</p><p>→ <b>因数分解できない</b> → 解の公式</p></div></div>' % pairs(-5, -2, [(1, -5), (-1, 5)]))
    s2 = step(2, '解の公式に入れる', '<p>\\(a=1,\\ b=-2,\\ c=-5\\)　　解の公式 \\(x=\\dfrac{-b\\pm\\sqrt{b^2-4ac}}{2a}\\)</p>' + calc([
        (r'x=\dfrac{-(-2)\pm\sqrt{(-2)^2-4\times1\times(-5)}}{2\times1}', 'マイナスの数はかっこをつけて入れる'),
        (r'=\dfrac{2\pm\sqrt{4+20}}{2}=\dfrac{2\pm\sqrt{24}}{2}', '−(−2)＝2、−4×1×(−5)＝＋20'),
    ]))
    s3 = step(3, r'\(\sqrt{24}\) を簡単にして、約分する', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (
        ladder(24, [2, 2]), calc([
            (r'\sqrt{24}=\sqrt{2\times2\times6}=2\sqrt6', 'はしご算：2 が 2 つで √ の外に 2'),
            (r'x=\dfrac{2\pm2\sqrt6}{2}', ''),
            (r'=\dfrac{2}{2}\pm\dfrac{2\sqrt6}{2}', '分子を 2 つに分ける'),
            (r'=1\pm\sqrt6', '2÷2＝1'),
        ])))
    s4 = ''
    return problem([h, s1, s2, s3 + miss([r'× \(\dfrac{2\pm2\sqrt6}{2}=1\pm2\sqrt6\)（前の 2 だけ約分） → ○ 分子の 2 つの項を両方 2 でわる'])])


def p61():
    h = head('因数分解', U1 + '(6)①', '共通因数 → 2乗 − 2乗')
    h += mondai(r'\(3x^2-3y^2\) を因数分解しなさい。') + answer(m('3(x+y)(x-y)'))
    h += junban(['2 つの項に共通な 3 でくくる', r'\(x^2-y^2\) は「2乗 − 2乗」→ \((x+y)(x-y)\)', '4 回かけて、もとにもどるか確かめる'])
    s1 = step(1, '3 でくくって、公式を使う', calc([
        (r'3x^2-3y^2', ''),
        (r'=3(x^2-y^2)', '3 を前に出す'),
        (r'=3(x+y)(x-y)', '（たす）×（ひく）の形'),
    ]))
    s2 = step(2, '4 回かけて確かめる', calc([
        (r'(x+y)(x-y)=x\times x+x\times(-y)+y\times x+y\times(-y)', '①②③④'),
        (r'=x^2-xy+xy-y^2=x^2-y^2', '−xy と ＋xy が消える → もとにもどった'),
    ]))
    return problem([h, s1, s2 + miss([r'× \((3x+3y)(x-y)\) で止める → ○ 先に 3 でくくると、きれいな形になる'])], pack=True)


def p62():
    h = head('式の値', U1 + '(6)②', '因数分解してから代入する')
    h += mondai(r'\(x=\sqrt5+3,\ y=\sqrt5-3\) のとき，\(3x^2-3y^2\) の値を求めなさい。') + answer(m(r'36\sqrt5'))
    h += junban([r'①の答え \(3(x+y)(x-y)\) を使う', r'\(x+y\) と \(x-y\) を先に計算する', 'かけ算 1 回で答えを出す'])
    s1 = step(1, 'x＋y を計算する', calc([
        (r'x+y=(\sqrt5+3)+(\sqrt5-3)', ''),
        (r'=2\sqrt5', '＋3 と −3 が消える'),
    ]))
    s2 = step(2, 'x−y を計算する', calc([
        (r'x-y=(\sqrt5+3)-(\sqrt5-3)', ''),
        (r'=\sqrt5+3-\sqrt5+3', 'かっこの前が − → 中の符号が両方かわる'),
        (r'=6', '√5 が消え、3＋3＝6'),
    ]))
    s3 = step(3, '3(x＋y)(x−y) に入れる', calc([
        (r'3\times2\sqrt5\times6', ''),
        (r'=36\sqrt5', '3×2×6＝36'),
    ]))
    return problem([h, s1, s2, s3 + miss([r'× \(x-y=0\)（\(-(\sqrt5-3)\) の −3 の符号を変え忘れ） → ○ \(-(-3)=+3\)'])])


def p7():
    h = head('1次方程式の利用', U1 + '(7)', '2 割引き ＝ 0.8 倍')
    h += mondai(r'定価 \(x\) 円の品物を 2 割引きで買ったところ，代金は 600 円でした。このとき，\(x\) の値を求めなさい。ただし，消費税は考えないものとします。') + answer(m('x=750'))
    h += junban(['2 割引き → 払うのは残りの 8 割（0.8 倍）', '「定価 × 0.8 ＝ 代金」の式を作る', '両辺を 0.8 でわる（分数の形で書く）'])
    s1 = step(1, '図で関係を見る', '<p>定価を 10 マスに分けると、2 マス引いて、残りの 8 マスが代金 600 円。</p>', fig_bar(), 82)
    s2 = step(2, '式を作って解く', calc([
        (r'x\times0.8=600', '定価 × 0.8 ＝ 代金'),
        (r'0.8x=600', ''),
        (r'x=\dfrac{600}{0.8}', '両辺を 0.8 でわる'),
        (r'=\dfrac{6000}{8}', '分母と分子を 10 倍して小数をなくす'),
        (r'=750', '6000÷8＝750'),
    ]) + why('確かめ：750×0.8＝600 → 問題の代金と同じ。'))
    return problem([h, s1, s2 + miss([r'× \(x-0.2=600\) → ○ 2 割は「0.2 円」ではなく「定価の 0.2 倍」'])])


def p8():
    h = head('空間図形', U1 + '(8)', 'ねじれの位置')
    h += mondai('底面が正方形 ABCD である正四角すい OABCD で，直線 BC とねじれの位置にある直線を，次のア〜キから全て選びなさい。<br>'
                'ア 直線OA　イ 直線OB　ウ 直線OC　エ 直線OD　オ 直線AB　カ 直線CD　キ 直線DA', fig_pyr(0), 48) + answer('ア，エ')
    h += kata(['ねじれの位置 ＝「交わらない」かつ「平行でない」', 'BC と交わる直線を消す', 'BC と平行な直線を消す。残ったものが答え'], title='この問題で使う型')
    s1 = step(1, 'BC と交わる直線を消す', '<p>点 B か点 C を通る直線は BC と交わる。</p><p>→ <b>OB，OC，AB，CD を消す</b>（灰色の ×）</p><p>残り：OA，OD，DA</p>', fig_pyr(1), 56)
    s2 = step(2, 'BC と平行な直線を消す（底面を同じ向きでぬき出す）', '<p>底面 ABCD は正方形。向かい合う辺 <span class="b">DA</span> と <span class="r">BC</span> は平行（矢印の向きが同じ）。</p><p>→ <b>DA を消す</b></p>', fig_base(), 60)
    s3 = step(3, '残った直線が答え', '<p><span class="o">OA と OD</span> は、BC と交わらず、平行でもない。</p><p>→ <b>ア，エ</b></p>', fig_pyr(3), 56)
    return problem([h, s1, s2, s3 + miss(['× DA もねじれの位置に入れる → ○ 平行な直線はねじれの位置ではない'])])


# ====================== 大問2 ======================
def q21():
    h = section('大問2　標本調査・連立方程式') + head('標本調査', '大問2(1)', '比を使って全体の数を求める')
    h += mondai('赤色と白色の金魚が合計 500 匹います。25 匹を無作為に抽出したところ，赤色は 6 匹でした。赤色の金魚の数として最も適当なものを選びなさい。<br>ア およそ100匹　イ およそ120匹　ウ およそ140匹　エ およそ160匹') + answer('イ')
    h += kata(['取り出した 25 匹と全体の 500 匹は、赤の割合が同じと考える', '「全部：赤」の比を、言葉で書いてから、その下に数を書く', '比の式を、外側どうし＝内側どうし で解く'])
    s1 = step(1, '言葉の比の下に、数の比を書く', '''<table class="rt"><tr class="w"><td>取り出した全部</td><td>:</td><td>取り出した赤</td><td>＝</td><td>全体の全部</td><td>:</td><td>全体の赤</td></tr>
<tr class="n"><td>25 匹</td><td>:</td><td>6 匹</td><td>＝</td><td>500 匹</td><td>:</td><td><span class="r">x 匹</span></td></tr></table>''' + '<p class="g">赤の金魚を x 匹とする。左の比も右の比も「全部：赤」の順にそろえる。</p>' + '<div style="width:80mm;margin:0 auto">%s</div>' % fig_fish())
    s2 = step(2, '比の式を解く', calc([
        (r'25:6=500:x', '数の比'),
        (r'25\times x=6\times500', '外側どうし ＝ 内側どうし（6×500＝3000）'),
        (r'x=\dfrac{3000}{25}=120', '両辺を 25 でわる'),
    ]) + '<p>→ およそ 120 匹　<b>イ</b></p>')
    return problem([h, s1, s2 + miss(['× 25：6＝x：500 のように順番がずれる → ○ 言葉の比を先に書いて、同じ順に数を入れる', '× 25 匹のうち 6 匹だから 6 匹と答える → ○ 聞かれているのは 500 匹の中の赤'])])


def q221():
    h = head('連立方程式の利用', '大問2(2)①', '2 つの「合計」から式を作る')
    h += mondai(r'金魚は合計 500 匹で，代金は 2000 円でした。赤色は 1 匹 3 円，白色は 1 匹 7 円です。赤色の金魚を \(x\) 匹，白色の金魚を \(y\) 匹として，連立方程式をつくりなさい。') + answer(m(r'\begin{cases}x+y=500\\3x+7y=2000\end{cases}'))
    h += kata(['匹数の合計と代金の合計の 2 つで、式が 2 本できる', '表に整理して、横の行をそのまま式にする'])
    s1 = step(1, '表に整理して式にする', '<table class="grid"><tr><th></th><th>赤</th><th>白</th><th>合計</th></tr>'
              '<tr><th>匹数</th><td>\\(x\\)</td><td>\\(y\\)</td><td>500</td></tr>'
              '<tr><th>代金</th><td>\\(3x\\)</td><td>\\(7y\\)</td><td>2000</td></tr></table>'
              '<p class="g">代金 ＝ 1 匹の値段 × 匹数（赤は 3×x＝3x、白は 7×y＝7y）</p>' + calc([
                  (r'x+y=500', '匹数の行 …①'),
                  (r'3x+7y=2000', '代金の行 …②'),
              ]))
    return problem([h, s1 + miss(['× 3x＋7y＝500 → ○ 代金の式の右辺は、代金の合計 2000'])], pack=True)


def q222():
    h = head('連立方程式', '大問2(2)②', '加減法で x を消す')
    h += mondai(r'①の連立方程式 \(\begin{cases}x+y=500 &\cdots①\\3x+7y=2000 &\cdots②\end{cases}\) から，赤色の金魚と白色の金魚はそれぞれ何匹ずつか求めなさい。') + answer('赤色 375 匹，白色 125 匹')
    h += junban(['x の係数を 3 にそろえる（①×3）', '縦に並べて、②からひいて x を消し、y を求める', 'y を①に代入して x を求める'])
    st1 = step(1, '①を 3 倍して x の係数をそろえる', '<p class="g">全部の項に 3 をかける</p>' + hissan([
        dict(lab='①', t=['x', '+y', '=', '500']),
        dict(mul=True, t=[r'\times3', r'\times3', '', r'\times3']),
        dict(lab='①×3', t=['3x', '+3y', '=', '1500']),
    ]))
    st2 = step(2, '縦に並べてひく（x が消える）', hissan([
        dict(lab='②', t=['3x', '+7y', '=', '2000']),
        dict(lab='①×3', op='-)', t=['3x', '+3y', '=', '1500']),
        dict(line=True, t=['', '4y', '=', '500']),
    ]) + '<p class="g">縦にひく：3x−3x＝0（x が消える）、7y−3y＝4y、2000−1500＝500</p>' + calc([(r'y=\dfrac{500}{4}=125', '両辺を 4 でわる')]))
    st3 = step(3, 'y＝125 を①に代入する', calc([
        (r'x+\textcolor{#c00000}{y}=500', '①'),
        (r'x+\fcolorbox{#c00000}{#ffebee}{$125$}=500', 'y のところに 125 を入れる'),
        (r'x=500-125', '125 を右へ移項'),
        (r'x=375', ''),
    ]) + why('確かめ：3×375＋7×125＝1125＋875＝2000 → ②に合う。'))
    return problem([h, st1, st2, st3 + miss(['× ①×3 のとき右辺の 500 に 3 をかけ忘れる → ○ 全部の項にかける'])])


# ====================== 大問3 ======================
def q31():
    h = section('大問3　確率（玉の取り出し）') + head('確率', '大問3(1)', '玉を戻さないで 2 回取り出す')
    h += mondai(r'1〜6 の数字が書かれた 6 個の玉から 1 個取り出し，数字を \(a\) とします。玉を戻さずに 2 個目を取り出し，数字を \(b\) とします。\(a\)，\(b\) ともに偶数となる確率を求めなさい。') + answer(m(r'\dfrac{1}{5}'))
    h += kata(['戻さない → 2 回目は、1 回目に出た玉をのぞいた 5 個から', '樹形図を全部かいて、全部の数と ○ の数を数える'])
    s1 = step(1, '樹形図を全部かく（○＝ともに偶数）', '<p>1 回目に出た数は、2 回目には書かない。<span class="r">赤</span>は偶数（2、4、6）。</p>' + fig_tree6(), '')
    s2 = step(2, '数えて確率を出す', calc([
        (r'\text{全部}=5\times6=30\ \text{通り}', '1 回目 6 本、それぞれから 5 本'),
        (r'\text{○（ともに偶数）}=6\ \text{通り}', '2-4、2-6、4-2、4-6、6-2、6-4'),
        (r'\dfrac{6}{30}=\dfrac{1}{5}', '6 で約分'),
    ]))
    return problem([h, s1, s2 + miss(['× 2 回目も偶数を 3 通りと数える（3×3＝9） → ○ 1 回目に出た玉は袋にない'])], nocol=True)


def q32():
    h = head('確率', '大問3(2)', '表で 36 マスを調べる')
    h += mondai(r'1〜6 の玉から 1 個取り出し数字を \(m\) とし，玉を戻してよく混ぜてから 2 個目を取り出し数字を \(n\) とします。\(m^2\) が \(3n\) より大きくなる確率を求めなさい。') + answer(m(r'\dfrac{5}{9}'))
    tb, tot = dice_table(lambda a, b: a * a > 3 * b)
    assert tot == 20
    h += kata(['戻す → 2 回目も 1〜6 の 6 通り。6×6 の表をつくる', r'1 マスずつ \(m^2\) と \(3n\) をくらべる（等しいときは ×）'])
    s1 = step(1, '1 マスの調べ方', calc([
        (r'm=3,\ n=2:\ 3^2=9,\ 3\times2=6', '9＞6 → ○'),
        (r'm=3,\ n=3:\ 3^2=9,\ 3\times3=9', '9＝9 は「大きい」ではない → ×'),
    ]))
    s2 = step(2, '6×6 の表をうめる', '<div class="sflex"><div>%s</div><div class="stx"><p class="g">m＝1：1＞3n はない</p><p class="g">m＝2：4＞3n は n＝1</p><p class="g">m＝3：9＞3n は n＝1, 2</p><p class="g">m＝4：16＞3n は n＝1〜5</p><p class="g">m＝5, 6：全部 ○</p></div></div>' % tb)
    s3 = step(3, '数えて確率を出す', calc([
        (r'0+1+2+5+6+6=20\ \text{通り}', '表の ○ の数'),
        (r'\dfrac{20}{36}=\dfrac{5}{9}', '4 で約分'),
    ]))
    return problem([h, s1, s2, s3 + miss(['× m＝3, n＝3 を ○ にする → ○ 等しいときは「大きい」に入らない'])], nocol=True)


# ====================== 大問4 ======================
def q41():
    h = section('大問4　平面図形（正三角形と相似）') + head('相似の証明', '大問4(1)', '向きをそろえて、等しい角を 2 組')
    h += mondai('1 辺 10cm の正三角形 ABC で，点 P，Q を辺 BC，AB 上に ∠APQ＝60° となるようにとります。△ACP∽△PBQ の証明の空欄 ア，イ をうめなさい。<br>'
                '<span style="display:block;border:1px solid #999;padding:2px 6px;margin-top:3px;background:#fff">△ACP と △PBQ において，∠ACP＝∠PBQ＝60°…①<br>∠CPA＋∠CAP＝<b>ア</b>°，∠CPA＋∠BPQ＝<b>ア</b>° であるから，∠CAP＝∠BPQ…②<br>①，②より「<b>イ</b>」が成り立つ。よって △ACP∽△PBQ</span>',
                fig_tri(0), 62) + answer('ア　120　　イ　2組の角がそれぞれ等しい')
    h += kata(['証明する 2 つの三角形をぬき出し、向きをそろえて並べる', '等しい角に同じ印をつける', '証明のテンプレに入れる。理由は（ ）の中に書く'])
    s1 = step(1, '2 つの三角形を見つけ、60° に印をつける', '<p>△ACP（黄）と △PBQ（青）。</p><p>正三角形の角はどれも 60° → ∠ACP＝∠PBQ＝60°</p>', fig_tri(1), 64)
    s2 = step(2, 'アを求める：どちらも「∠CPA＋□＝120°」', calc([
        (r'\angle CPA+\angle CAP=180^\circ-60^\circ=120^\circ', '△ACP の内角の和 180° から ∠ACP をひく'),
        (r'\angle CPA+\angle BPQ=180^\circ-60^\circ=120^\circ', 'B, P, C は一直線（180°）から ∠APQ をひく'),
    ]) + '<p>同じ ∠CPA に、たして 120° → <b>∠CAP＝∠BPQ</b>（下の図の ●）</p>')
    s3 = step(3, '向きをそろえて並べる', '<p>60° の角（C と B）を右下、● の角（A と P）を上にそろえる。→ A↔P、C↔B、P↔Q</p>' + '<div style="width:120mm;margin:0 auto">%s</div>' % fig_pair())
    pf = ('<div class="pf">△ACP と △PBQ において<br>'
          '∠ACP＝∠PBQ＝60°　<span class="rs">（正三角形の 1 つの角は 60°）</span>　…<span class="no">①</span><br>'
          '∠CPA＋∠CAP＝<span class="r">120</span>°　<span class="rs">（三角形の内角の和 180° から ∠ACP＝60° をひいた）</span><br>'
          '∠CPA＋∠BPQ＝<span class="r">120</span>°　<span class="rs">（一直線の角 180° から ∠APQ＝60° をひいた）</span><br>'
          'よって　∠CAP＝∠BPQ　…<span class="no">②</span><br>'
          '①，②より　<span class="rs">（</span><span class="r">2組の角がそれぞれ等しい</span><span class="rs">）</span><br>'
          '△ACP∽△PBQ</div>')
    s4 = step(4, '証明のテンプレに入れる', pf)
    return problem([h, s1, s2, s3, s4 + miss(['× イに「3 組の角」と書く → ○ 相似条件は「2 組の角がそれぞれ等しい」', '× 理由を書かずに式だけ書く → ○（ ）の中に理由まで書くと、部分点がもらえる'])])


def q42():
    h = head('相似', '大問4(2)', '対応する辺の比で長さを求める')
    h += mondai('(1) の図で，BP＝4cm のとき，BQ の長さを求めなさい。') + answer(m(r'\dfrac{12}{5}\ \text{cm}'))
    h += kata(['△ACP∽△PBQ を向きをそろえて並べ、長さを書きこむ', '対応する辺で比の式を作る', '外側どうし ＝ 内側どうし で解く'])
    s1 = step(1, '長さを求めて、並べた図に書きこむ', calc([
        (r'PC=10-4=6', 'BC＝10 から BP＝4 をひく'),
        (r'AC=10', '正三角形の 1 辺'),
    ]) + '<div style="width:120mm;margin:0 auto">%s</div>' % fig_pair(True))
    s2 = step(2, '比の式を作って解く', calc([
        (r'AC:PB=CP:BQ', '上どうしの辺：右下どうしの辺'),
        (r'10:4=6:BQ', '長さを入れる'),
        (r'10\times BQ=4\times6', '外側どうし ＝ 内側どうし'),
        (r'BQ=\dfrac{24}{10}', '両辺を 10 でわる'),
        (r'=\dfrac{12}{5}', '2 で約分'),
    ]))
    return problem([h, s1, s2 + miss(['× 10：4＝BQ：6 → ○ 並べた図で、同じ位置にある辺どうしを比にする'])])


# ====================== 大問5 ======================
def q51():
    h = section('大問5　関数 \\(y=ax^2\\) と一次関数') + head(r'関数 \(y=ax^2\)', '大問5(1)', '変化の割合が等しい')
    h += mondai(r'①は \(y=ax+3\)，②は \(y=-x^2\) のグラフです。\(x\) の値が \(-2\) から \(0\) まで変化するときの，①の変化の割合と②の変化の割合は等しい。\(a\) の値を求めなさい。', fig_q5(), 48) + answer(m('a=2'))
    h += koushiki(*HENKA)
    h += kata(['①は 1 次関数 → 変化の割合はいつも傾き a', '②の変化の割合を公式で求める。それが a'])
    s1 = step(1, '②の変化の割合を公式で求める', calc([
        (r'(-1)\times\{(-2)+0\}', '②は y＝−1x² → 比例定数は −1'),
        (r'=(-1)\times(-2)', '−2＋0＝−2'),
        (r'=2', '− × − ＝ ＋'),
    ]), fig_q51(), 56)
    s2 = step(2, '①の傾き a と等しい', calc([(r'a=2', '①の変化の割合＝傾き a')]))
    return problem([h, s1, s2 + miss([r'× 比例定数を 1 にする → ○ \(y=-x^2\) の比例定数は \(-1\)'])])


def q52():
    h = head('関数と図形', '大問5(2)', 'たての辺 AB を底辺にする')
    h += mondai(r'①\(y=2x+3\)，②\(y=-x^2\)。\(x\) 軸上の点 P\((t,\ 0)\) を通り \(y\) 軸に平行な直線と ①，② の交点を A，B とします。\(t=2\) のとき，△OAB の面積を求めなさい。') + answer('11')
    h += kata(['A、B の y 座標を出す', 'たての辺 AB を底辺、OP を高さにする', r'面積 ＝ 底辺 × 高さ × \(\dfrac{1}{2}\)'])
    s1 = step(1, 'A と B の座標（x＝2 を代入）', calc([
        (r'A:\ y=2\times2+3=7', 'A(2, 7)'),
        (r'B:\ y=-2^2=-4', 'B(2, −4)'),
        (r'AB=7-(-4)=11', '上の y − 下の y'),
    ]), fig_q5(2, 1), 56)
    s2 = step(2, '面積を求める', '<p>O から直線 AB までは、x 軸にそって横に 2（OP＝2）→ これが高さ。</p>' + calc([
        (r'\triangle OAB=11\times2\times\dfrac{1}{2}', '底辺 11、高さ 2'),
        (r'=11', ''),
    ]))
    return problem([h, s1, s2 + miss(['× AB＝7−4＝3 → ○ B の y はマイナス。7−(−4)＝11'])])


def q53():
    h = head('関数と図形', '大問5(3)', 'OA＝OB → P は AB の真ん中')
    h += mondai(r'(2) と同じ ①，②，点 P\((t,\ 0)\)（\(t>0\)），A，B で，△OAB が OA＝OB の二等辺三角形になるような \(t\) の値を求めなさい。') + answer(m('t=3'))
    h += kata(['OP は AB に垂直。OA＝OB なら P は AB の真ん中', 'A の y ＋ B の y ＝ 0 の式を作る', '2 次方程式を、かけて・たしての組さがしで解く'])
    s1 = step(1, 'A、B の y 座標を t で表す', calc([
        (r'A:\ y=2t+3', '①に x＝t'),
        (r'B:\ y=-t^2', '②に x＝t'),
    ]) + '<p>P が真ん中 → 上に 2t＋3、下に t² で同じ長さ</p>', fig_q53(), 54)
    s2 = step(2, '式を作って ( )( ) にする', calc([
        (r'(2t+3)+(-t^2)=0', 'A の y ＋ B の y ＝ 0'),
        (r'-t^2+2t+3=0', ''),
        (r't^2-2t-3=0', '両辺に −1 をかける'),
    ]) + pairs(-3, -2, [(1, -3), (-1, 3)]) + calc([
        (r'(t+1)(t-3)=0', '1 と −3 の組'),
        (r't=-1,\ 3', ''),
    ]))
    s3 = step(3, '条件 t＞0 で選ぶ', '<p>t＝−1 は t＞0 に合わない → <b>t＝3</b></p><p class="g">確かめ：A(3, 9)、B(3, −9) → P(3, 0) は真ん中 ○</p>')
    return problem([h, s1, s2, s3 + miss(['× t＝−1 も答える → ○ 問題の条件 t＞0 を最後に見る'])])


# ====================== 確認問題 ======================
KQ = [
    ('1(1)', r'\(-9+20\div5\) を計算しなさい。', r'\(-5\)', [(r'-9+20\div5=-9+4', 'わり算が先'), (r'=-5', '')]),
    ('1(2)', r'\(3a-b+\dfrac{1}{2}(a+4b)\) を計算しなさい。', r'\(\dfrac{7}{2}a+b\)', [(r'=3a-b+\dfrac{1}{2}a+2b', r'\(\frac{1}{2}\) を両方にかける'), (r'=\dfrac{6}{2}a+\dfrac{1}{2}a-b+2b', r'3 は分母 1 の \(\frac{3}{1}\)、分母 2 に通分して \(\frac{6}{2}\)'), (r'=\dfrac{7}{2}a+b', '')]),
    ('1(3)', r'\(a^2b\div3ab\times(-6a)\) を計算しなさい。', r'\(-2a^2\)', [(r'=-\dfrac{a\times a\times b\times6\times a}{3\times a\times b}', 'わる式は分母'), (r'=-2a^2', '6÷3＝2、a×a が残る')]),
    ('1(4)', r'\((\sqrt7+\sqrt2)(\sqrt7-3\sqrt2)\) を計算しなさい。', r'\(1-2\sqrt{14}\)', [(r'=7-3\sqrt{14}+\sqrt{14}-6', '4 回かける'), (r'=1-2\sqrt{14}', '')]),
    ('1(5)', r'2次方程式 \(x^2-4x-1=0\) を解きなさい。', r'\(x=2\pm\sqrt5\)', [(r'x=\dfrac{4\pm\sqrt{16+4}}{2}=\dfrac{4\pm2\sqrt5}{2}', '√20＝2√5'), (r'=2\pm\sqrt5', '')]),
    ('1(6)①', r'\(2a^2-8b^2\) を因数分解しなさい。', r'\(2(a+2b)(a-2b)\)', [(r'=2(a^2-4b^2)=2(a+2b)(a-2b)', '2 でくくる')]),
    ('1(6)②', r'\(x=\sqrt3+2,\ y=\sqrt3-2\) のとき，\(2x^2-2y^2\) の値を求めなさい。', r'\(16\sqrt3\)', [(r'x+y=2\sqrt3,\ x-y=4', ''), (r'2\times2\sqrt3\times4=16\sqrt3', '')]),
    ('1(7)', r'定価 \(x\) 円の品物を 3 割引きで買ったところ，代金は 560 円でした。\(x\) の値を求めなさい。', r'\(x=800\)', [(r'0.7x=560', '3 割引き＝0.7 倍'), (r'x=\dfrac{5600}{7}=800', '')]),
    ('1(8)', '同じ正四角すい OABCD で，直線 AB とねじれの位置にある直線を，OA，OB，OC，OD，BC，CD，DA から全て選びなさい。', 'OC，OD', []),
    ('2(1)', '白と黒の碁石が合計 400 個あります。20 個を無作為に取り出したところ，黒は 7 個でした。黒い碁石はおよそ何個ですか。', 'およそ 140 個', [(r'\dfrac{400}{20}=20,\quad 7\times20=140', '')]),
    ('2(2)①', r'1 個 50 円のあめと 1 個 80 円のガムを合わせて 20 個買い，代金は 1300 円でした。あめを \(x\) 個，ガムを \(y\) 個として連立方程式をつくりなさい。', r'\(\begin{cases}x+y=20\\50x+80y=1300\end{cases}\)', []),
    ('2(2)②', 'すぐ上の連立方程式を解き，あめとガムの個数を求めなさい。', 'あめ 10 個，ガム 10 個', [(r'50x+80y-(50x+50y)=1300-1000', '上の式を 50 倍してひく'), (r'30y=300,\ y=10,\ x=10', '')]),
    ('3(1)', '1〜5 の数字が書かれた 5 個の玉から，戻さずに 2 個続けて取り出します。2 個とも奇数となる確率を求めなさい。', r'\(\dfrac{3}{10}\)', [(r'\text{全部}\ 5\times4=20,\ \text{奇数どうし}\ 3\times2=6', ''), (r'\dfrac{6}{20}=\dfrac{3}{10}', '')]),
    ('3(2)', r'3(2) と同じ取り出し方で，\(m^2\) が \(6n\) より大きくなる確率を求めなさい。', r'\(\dfrac{1}{3}\)', [(r'0+0+1+2+4+5=12', 'm＝3,4,5,6 で 1,2,4,5 通り'), (r'\dfrac{12}{36}=\dfrac{1}{3}', '')]),
    ('4(1)', '4(1) の図で，∠BPQ＝25° のとき，∠CAP の大きさを求めなさい。', '25°', [(r'\angle CAP=\angle BPQ=25^\circ', '(1) で示した')]),
    ('4(2)', '4(1) の図で，BP＝2cm のとき，BQ の長さを求めなさい。', r'\(\dfrac{8}{5}\) cm', [(r'10:2=8:BQ', 'PC＝10−2＝8'), (r'BQ=\dfrac{16}{10}=\dfrac{8}{5}', '')]),
    ('5(1)', r'\(y=-x^2\) で，\(x\) の値が \(-3\) から \(0\) まで変化するときの変化の割合を求めなさい。', r'\(3\)', [(r'(-1)\times\{(-3)+0\}=3', '')]),
    ('5(2)', r'5(2) と同じ ①，② で，\(t=1\) のときの △OAB の面積を求めなさい。', r'\(3\)', [(r'A(1,5),\ B(1,-1),\ AB=6', ''), (r'6\times1\times\dfrac{1}{2}=3', '')]),
    ('5(3)', r'①\(y=x+2\)，②\(y=-x^2\) で，同じように OA＝OB となる \(t\)（\(t>0\)）を求めなさい。', r'\(t=2\)', [(r't^2-t-2=0,\ (t+1)(t-2)=0', ''), (r't=2', 't＞0')]),
]


def kakunin():
    parts = [section('自分で解いてみよう（確認問題）') + '<p>解説を読んだら、解説をかくして同じ考え方の問題を解こう。答えは次のページから。</p>']
    for i, (no, q, a, c) in enumerate(KQ):
        parts.append('<div class="kq"><span class="kn">%d</span><span class="ks">（%s と同じ考え方）</span> %s</div>' % (i + 1, no, q))
    return problem(parts, nocol=True)


def kotae():
    parts = [section('確認問題の答え')]
    for i, (no, q, a, c) in enumerate(KQ):
        body = '<div class="ka"><span class="kn">%d</span> <span class="r">答え　%s</span>' % (i + 1, a)
        if c:
            body += calc(c, 'sm')
        body += '</div>'
        parts.append(body)
    return problem(parts, nocol=True)


COVER = ('<div class="prob"><div class="chunk cover"><h1>%s</h1>'
         '<div class="howto"><b>使い方</b>　① 問題を読んで、まず自分で解く。② 答えを見て、合っていたら「間違えやすい！」だけ読む。'
         '③ まちがえたら、ステップを 1 つずつ読んで、式をノートに写す。緑の「←」は、その行でしたことです。</div>'
         '<p style="font-size:9pt">※配点は学校が公表していないため、のせていません。入試問題の著作権は出題者および各原著作者に帰属します。解説・図の著作権は %s に帰属します。</p></div></div>' % (TITLE, KYOSHITSU))

PROBS = [p1(), p2(), p3(), p4(), p5(), p61(), p62(), p7(), p8(),
         q21(), q221(), q222(), q31(), q32(), q41(), q42(), q51(), q52(), q53()]
