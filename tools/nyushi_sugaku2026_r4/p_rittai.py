# -*- coding: utf-8 -*-
"""学校選択 空間図形（⑼・大問5）：計算のステップごとに図"""
import math
from lib import *
from p_zukei import cube_pts, cube, lab, figs9, figs9b, SANHEI, U1


# ---------- 共通：平らな直角三角形 ----------
def rtri(legs, names, area, color, fill, k=22, labs=None, extra=''):
    """直角三角形を平面でかく（直角は左下）。legs=(横,たて)、names=(上,直角,右)"""
    a, b = legs
    R = (44, 30 + b * k)
    T = (44, 30)
    W = (44 + a * k, 30 + b * k)
    la, lb = labs or ('%g' % a, '%g' % b)
    s = poly([T, R, W], fill, color, 2, 0.8) + rightmark(R, T, W, 10)
    s += text((T[0] + 2, T[1] - 14), names[0], 15) + text((R[0] - 12, R[1] + 13), names[1], 15) + text((W[0] + 14, W[1] - 4), names[2], 15)
    s += (dim(R, T, lb, 16, BLU, 14, away=W) if lb else '') + (dim(R, W, la, 16, BLU, 14, away=T) if la else '')
    if isinstance(area, tuple):
        s += sfrac((R[0] + a * k * 0.3, R[1] - b * k * 0.3), area[0], area[1], 15, color)
    elif area:
        s += text((R[0] + a * k * 0.3, R[1] - b * k * 0.3), area, 15, color, 'middle', 'bold')
    s += extra
    return svg(int(80 + a * k + 20), int(b * k + 66), s)


def pair(flat, fw, solid, sw=64):
    return ('<div style="display:flex;gap:8mm;justify-content:center;align-items:flex-end;margin-top:1mm">'
            '<div style="width:%dmm">%s</div><div style="width:%dmm">%s</div></div>' % (fw, flat, sw, solid))


def side(at_left, inner, w=62):
    return '<div class="sflex"><div class="stx">%s</div><div class="sfig" style="width:%dmm">%s</div></div>' % (at_left, w, inner)


# ---------- ⑼ ----------
def c9():
    P = cube_pts((30, 355), 140, 62, -50)
    P['M'] = lerp(P['A'], P['B'], 0.5)
    P['N'] = lerp(P['B'], P['C'], 0.5)
    P['P'] = (P['B'][0], P['B'][1] - 140)
    return P


def fig9x(mode):
    """mode: ext（のばして P）/ big（大きい三角すい P−EFG）/ small（小さい三角すい P−MBN）"""
    P = c9()
    s = ''
    if mode == 'big':
        s += poly([P['E'], P['F'], P['G']], '#ffe082', ORG, 1.5, 0.9)
        s += poly([P['P'], P['E'], P['F']], '#ffcc80', ORG, 1.2, 0.35) + poly([P['P'], P['F'], P['G']], '#ffcc80', ORG, 1.2, 0.25)
    if mode == 'small':
        s += poly([P['M'], P['B'], P['N']], '#ef9a9a', RED, 1.5, 0.9)
        s += poly([P['P'], P['M'], P['B']], '#ef9a9a', RED, 1.2, 0.35) + poly([P['P'], P['B'], P['N']], '#ef9a9a', RED, 1.2, 0.25)
    if mode == 'ext':
        s += poly([P['M'], P['N'], P['G'], P['E']], '#90caf9', BLU, 2, 0.3)
    s += cube(P)
    s += poly([P['M'], P['N'], P['G'], P['E']], 'none', BLU, 2)
    s += line(P['B'], P['P'], '#000', 1.4, '5,3') + line(P['M'], P['P'], '#000', 1.4, '5,3') + line(P['N'], P['P'], '#000', 1.4, '5,3')
    if mode == 'big':
        s += line(P['P'], P['E'], ORG, 2) + line(P['P'], P['G'], ORG, 2)
        s += line(P['P'], P['F'], RED, 3.2)
        s += text((P['P'][0] + 40, P['P'][1] + 50), '高さ PF＝12', 17, RED, 'start', 'bold')
        s += text((150, 372), '底面 △EFG', 17, ORG, 'middle', 'bold')
    if mode == 'small':
        s += line(P['P'], P['M'], RED, 2) + line(P['P'], P['N'], RED, 2)
        s += line(P['P'], P['B'], RED, 3.2)
        s += text((P['P'][0] + 40, P['P'][1] + 50), '高さ PB＝6', 17, RED, 'start', 'bold')
        s += text((240, 232), '底面 △MBN', 16, RED, 'start', 'bold')
    if mode == 'ext':
        for u, v in [('E', 'M'), ('G', 'N'), ('F', 'B')]:
            s += line(P[u], P[v], RED, 2.6) + line(P[v], P['P'], RED, 2.6, '6,3')
    s += dot(P['P'], 4, RED) + text((P['P'][0] + 14, P['P'][1]), 'P', 16, RED, 'middle', 'bold')
    s += lab(P, 'ABCDEFGH') + dot(P['M']) + dot(P['N']) + text((P['M'][0] - 2, P['M'][1] + 15), 'M') + text((P['N'][0] + 13, P['N'][1] + 4), 'N')
    return svg(340, 385, s)


def fig9minus():
    """大 − 小 ＝ 答えの立体"""
    P = c9()

    def mini(mode):
        s = ''
        if mode == 'big':
            s += poly([P['E'], P['F'], P['G']], '#ffe082', ORG, 2, 0.9)
            s += poly([P['P'], P['E'], P['F']], '#ffcc80', ORG, 2, 0.5) + poly([P['P'], P['F'], P['G']], '#ffcc80', ORG, 2, 0.4)
        if mode == 'small':
            s += poly([P['P'], P['M'], P['B']], '#ef9a9a', RED, 2, 0.6) + poly([P['P'], P['B'], P['N']], '#ef9a9a', RED, 2, 0.5) + poly([P['M'], P['B'], P['N']], '#ef9a9a', RED, 2, 0.9)
        if mode == 'ans':
            s += poly([P['E'], P['F'], P['G']], '#90caf9', BLU, 2, 0.5)
            s += poly([P['M'], P['B'], P['F'], P['E']], '#90caf9', BLU, 2, 0.5) + poly([P['B'], P['N'], P['G'], P['F']], '#90caf9', BLU, 2, 0.35) + poly([P['M'], P['B'], P['N']], '#90caf9', BLU, 2, 0.8)
        return s
    out = '<g transform="translate(0,-20) scale(0.6)">%s</g>' % mini('big')
    out += text((185, 150), '−', 44, '#000', 'middle', 'bold')
    out += '<g transform="translate(180,-20) scale(0.6)">%s</g>' % mini('small')
    out += text((370, 150), '＝', 40, '#000', 'middle', 'bold')
    out += '<g transform="translate(360,-20) scale(0.6)">%s</g>' % mini('ans')
    out += text((100, 225), '大 72', 22, ORG, 'middle', 'bold') + text((285, 225), '小 9', 22, RED, 'middle', 'bold') + text((470, 225), '63', 22, BLU, 'middle', 'bold')
    return svg(560, 240, out)


def s9(no='⑼'):
    h = head('空間図形', U1 + no, '立方体の切断と体積')
    h += mondai('右の図のような，1辺の長さが6cmの立方体ABCD−EFGHがあり，辺AB，BC上にそれぞれ中点M，Nをとります。4点M，N，G，Eを通る平面でこの立方体を切ったとき，頂点Bを含む立体の体積を求めなさい。（5点）', figs9(0), 50) + answer(m(r'63\ \text{cm}^3'))
    h += kata(['B をふくむ立体は、上が小さい三角形、下が大きい三角形の「すい台」', 'EM、GN、FB をのばして 1 点 P で交わらせ、大きい三角すい − 小さい三角すい', '横から見た平面の図で、相似から長さを出す'])
    st1 = step(1, 'B をふくむ立体の形を見る', '<p>上の面は △MBN（直角をはさむ辺 3cm）、下の面は △EFG（直角をはさむ辺 6cm）。</p><p>上と下が平行で形が同じ（相似）→ 三角すいの先を切った形。</p>', figs9(1), 58)
    st2 = step(2, '辺 EM・GN・FB をのばして 1 点 P で交わらせる', '<p>赤い 3 本の線を上にのばすと、1 点 P で交わる。</p><p>B をふくむ立体 ＝「大きい三角すい P−EFG」から「小さい三角すい P−MBN」を切りとった形。</p>', fig9x('ext'), 60)
    st3 = step(3, '横から見た図で PB と PF を求める', calc([
        (r'BM:FE=3:6=1:2', 'MB∥EF なので △PBM と △PFE は相似'),
        (r'PB:PF=1:2', '相似な図形は、対応する辺の比が同じ'),
        (r'PB=BF=6,\quad PF=12', 'PB は PF の半分 → B は PF の真ん中'),
    ]), figs9b(), 56)
    st4 = step(4, '大きい三角すい P−EFG の体積', (calc([
        (r'\text{底面積}=\triangle EFG', '下の平らな三角形（黄色）'),
        (r'=\dfrac{1}{2}\times6\times6=18', ''),
        (r'\text{高さ}=PF=12', 'ステップ3 で求めた（赤い線）'),
        (r'\text{体積}=\dfrac{1}{3}\times18\times12=72', r'三角すい＝\(\dfrac{1}{3}\)×底面積×高さ'),
    ]) + pair(rtri((6, 6), ('E', 'F', 'G'), '18', ORG, '#ffe082', 20), 50, fig9x('big'))))
    st5 = step(5, '小さい三角すい P−MBN の体積', (calc([
        (r'\text{底面積}=\triangle MBN', '上の平らな三角形（赤）'),
        (r'=\dfrac{1}{2}\times3\times3=\dfrac{9}{2}', 'MB＝BN＝6÷2＝3'),
        (r'\text{高さ}=PB=6', 'ステップ3 で求めた（赤い線）'),
        (r'\text{体積}=\dfrac{1}{3}\times\dfrac{9}{2}\times6=9', ''),
    ]) + pair(rtri((3, 3), ('M', 'B', 'N'), (9, 2), RED, '#ef9a9a', 30), 42, fig9x('small'))))
    st6 = step(6, '大きい三角すい − 小さい三角すい', calc([
        (r'72-9=63\ (\text{cm}^3)', ''),
    ]) + bigfig(fig9minus(), 120))
    return problem([h, st1, st2, st3, st4, st5, st6 + miss(['× (△MBN＋△EFG)÷2×高さ で計算 → ○ 台形の公式は立体には使えない', '× 小さい三角すいの高さを 12 にした → ○ 小さい方は PB＝6'])], nocol=True)


# ---------- 大問5 直方体（底面 3×3、高さ 12） ----------
def bx():
    a, hgt = 60, 200
    dx, dy = 40, -30
    E = (40, 255)
    F = (E[0] + a, E[1])
    H = (E[0] + dx, E[1] + dy)
    G = (F[0] + dx, F[1] + dy)
    P = dict(E=E, F=F, H=H, G=G, A=(E[0], E[1] - hgt), B=(F[0], F[1] - hgt), D=(H[0], H[1] - hgt), C=(G[0], G[1] - hgt))
    return P


def box5(mode):
    """mode: AEGC / EFG / M / AEM / OP / sec"""
    P = bx()
    A, B, C, D, E, F, G, H = (P[k] for k in 'ABCDEFGH')
    s = ''
    if mode in ('AEGC', 'M', 'AEM'):
        s += poly([A, E, G, C], '#bbdefb', BLU, 1.5, 0.5)
    if mode == 'EFG':
        s += poly([E, F, G, H], '#bbdefb', BLU, 1.5, 0.6)
    if mode == 'sec':
        s += poly([lerp(A, E, .5), lerp(B, F, .5), lerp(C, G, .5), lerp(D, H, .5)], '#ffe082', ORG, 1.8, 0.8)
    for u, v in ['AB', 'BC', 'CD', 'DA', 'EF', 'FG', 'AE', 'BF', 'CG']:
        s += line(P[u], P[v], '#000', 1.5)
    for u, v in ['EH', 'HG', 'DH']:
        s += line(P[u], P[v], '#000', 1.1, '4,3')
    if mode == 'EFG':
        s += line(E, G, RED, 2.4)
    else:
        s += line(A, G, RED, 2)
    if mode in ('M', 'AEM'):
        Mx = lerp(A, G, 144 / 162)
        if mode == 'AEM':
            s += poly([A, E, Mx], '#ffcc80', ORG, 1.8, 0.9)
        s += line(E, Mx, ORG, 2) + dot(Mx, 3.5, ORG) + text((Mx[0] + 12, Mx[1]), 'M', 14, ORG, 'middle', 'bold')
    if mode in ('OP', 'sec'):
        O = lerp(A, G, 0.5)
        Pp = lerp(B, F, 0.5)
        if mode == 'OP':
            s += poly([O, G, Pp], '#ffe082', ORG, 1.8, 0.8)
        s += line(O, Pp, RED, 2.4) + dot(O, 3.5, RED) + dot(Pp, 3.5, RED)
        s += text((O[0] - 12, O[1] - 4), 'O', 14, RED, 'middle', 'bold') + text((Pp[0] + 12, Pp[1]), 'P', 14, RED, 'middle', 'bold')
    off = dict(A=(-12, -4), B=(4, -12), C=(12, -6), D=(-4, -12), E=(-12, 6), F=(6, 12), G=(12, 4), H=(-12, -2))
    for n in 'ABCDEFGH':
        s += text((P[n][0] + off[n][0], P[n][1] + off[n][1]), n, 14)
    return svg(160, 275, s)


def aeg(mode, k=17):
    """長方形 AEGC を平面でかく。mode: rect / AG / area1 / area2 / AM / ans"""
    w = 3 * math.sqrt(2) * k * 2.3   # 横は見やすいように広げてかく
    A = (70, 25)
    E = (70, 25 + 12 * k)
    G = (70 + w, E[1])
    C = (70 + w, 25)
    gx, gy = G[0] - A[0], G[1] - A[1]
    t = ((E[0] - A[0]) * gx + (E[1] - A[1]) * gy) / (gx * gx + gy * gy)
    M = (A[0] + gx * t, A[1] + gy * t)
    s = poly([A, E, G, C], '#f5f9ff' if mode != 'rect' else '#bbdefb', '#9ab', 1.2, 0.8)
    B = lambda p, q, t, c, dx=0, dy=0, sz=18: text(((p[0] + q[0]) / 2 + dx, (p[1] + q[1]) / 2 + dy), t, sz, c, 'middle', 'bold')
    if mode in ('AG', 'area1', 'area2'):
        s += poly([A, E, G], '#ffe082', ORG, 1.8, 0.8) + rightmark(E, A, G, 9)
    if mode in ('AM', 'ans'):
        s += poly([A, E, M], '#ffcc80', ORG, 1.8, 0.9) + rightmark(M, A, E, 8, ORG) + line(M, G, '#999', 1.2)
    if mode == 'rect':
        s += line(A, G, RED, 2.2) + B(A, G, '?', RED, 16, -10)
    if mode == 'AG':
        s += line(A, G, RED, 3) + dim(A, E, '12', 32, BLU, 15, away=G) + dim(E, G, '3√2', 18, BLU, 15, away=A) + B(A, G, 'AG？', RED, 30, -10)
    if mode == 'area1':
        s += line(A, E, RED, 3.4) + line(E, G, BLU, 3.4)
        s += dim(A, E, '高さ 12', 32, RED, 14, away=G) + dim(E, G, '底辺 3√2', 18, BLU, 14, away=A)
    if mode == 'area2':
        s += line(A, G, BLU, 3.4) + line(E, M, RED, 3) + rightmark(M, A, E, 8, RED) + dot(M, 3.5, RED)
        s += B(A, G, '底辺', BLU, 40, -22) + B(A, G, '9√2', BLU, 40, 0) + B(E, M, '高さ EM', RED, -30, 16)
    if mode == 'AM':
        s += line(A, M, RED, 3) + dim(A, E, '12', 32, BLU, 15, away=G) + dim(E, M, '4', 16, BLU, 15, away=A) + B(A, M, 'AM？', RED, 30, -6)
    if mode == 'ans':
        s += dim(A, M, '8√2', 16, RED, 15, away=E) + dim(E, M, '4', 16, BLU, 15, away=A)
    if mode in ('area2', 'AM', 'ans'):
        s += text((M[0] + 14, M[1] - 6), 'M', 17, ORG if mode != 'area2' else RED, 'middle', 'bold')
    s += text((A[0] - 12, A[1]), 'A') + text((E[0] - 12, E[1] + 4), 'E') + text((G[0] + 12, G[1] + 4), 'G') + text((C[0] + 12, C[1]), 'C')
    return svg(int(w + 120), int(12 * k + 60), s)


def sq3():
    s = poly([(30, 20), (30, 110), (120, 110), (120, 20)], '#e3f2fd', BLU, 1.6, 0.6)
    s += poly([(30, 110), (120, 110), (120, 20)], '#ffe082', ORG, 1.6, 0.8) + rightmark((120, 110), (30, 110), (120, 20), 9)
    s += line((30, 110), (120, 20), RED, 2.6)
    s += text((20, 12), 'H') + text((20, 120), 'E') + text((134, 124), 'F') + text((128, 10), 'G')
    s += dim((30, 110), (120, 110), '3', 14, BLU, 14, side=-1) + dim((120, 110), (120, 20), '3', 14, BLU, 14, side=-1) + text((62, 55), 'EG？', 14, RED, 'middle', 'bold')
    return svg(160, 140, s)


def row(*items):
    """(幅mm, 図) をならべる"""
    return ('<div style="display:flex;gap:6mm;justify-content:center;align-items:flex-end;margin-top:1mm">%s</div>'
            % ''.join('<div style="width:%dmm">%s</div>' % (w, f) for w, f in items))


def s51(no='⑴', unit='大問5'):
    h = head('空間図形', unit + no, '直方体の対角線と三角形の面積')
    h += mondai('図1のような，1辺の長さが3cmの正方形を底面とし，高さが12cmの直方体ABCD−EFGHがあります。対角線AGをひきます。頂点Eから対角線AGに垂線をひき，AGとの交点をMとするとき，△AEMの面積を求めなさい。（6点）', box5('M'), 34) + answer(m(r'16\sqrt2\ \text{cm}^2'))
    h += SANHEI
    h += kata(['A, E, G, C をふくむ長方形 AEGC を取り出して、平面で考える', '三平方の定理で EG と AG を出す', '直角三角形 AEG の面積を 2 通りで表して EM を出す'])
    st1 = step(1, '長方形 AEGC を取り出す（立体 → 平面）', '<p>△AEM は、立体の中の長方形 AEGC（青）の中にある。立体のままでは長さが見えないので、長方形 AEGC だけを平らにかく。</p>'
               + row((30, box5('AEGC')), (12, svg(40, 40, text((20, 20), '→', 30, '#000', 'middle', 'bold'))), (48, aeg('rect'))))
    st2 = step(2, '底面の対角線 EG を求める（真上から見た図）', calc([
        (r'EG^2=3^2+3^2=18', '直角三角形 EFG で 底辺²＋高さ²＝斜辺²'),
        (r'EG=\sqrt{18}=\sqrt{3\times3\times2}=3\sqrt2', '3 が 2 つ → 3 が外へ'),
    ]) + rladder(18) + row((30, box5('EFG')), (40, sq3())))
    st3 = step(3, '直角三角形 AEG で AG を求める', '<div class="sflex"><div class="stx">%s</div><div class="sfig" style="width:38mm">%s</div></div>' % (calc([
        (r'AG^2=AE^2+EG^2', '直角三角形 AEG で三平方'),
        (r'=12^2+(3\sqrt2)^2', ''),
        (r'=144+18=162', '(3√2)²＝3×3×2＝18'),
        (r'AG=\sqrt{162}=\sqrt{3\times3\times3\times3\times2}', '右のはしご算'),
        (r'=3\times3\sqrt2=9\sqrt2', '3 のペアが 2 組 → 3×3 が外へ'),
    ]), rladder(162, eq=False)) + row((56, aeg('AG'))))
    st4 = step(4, '△AEG の面積を 2 通りで表して EM を求める', '<p>同じ △AEG の面積を、底辺を変えて 2 通りに表す。</p>' + row((56, aeg('area1')), (12, svg(40, 40, text((20, 20), '＝', 30, '#000', 'middle', 'bold'))), (56, aeg('area2'))) + calc([
        (r'\dfrac{1}{2}\times3\sqrt2\times12=\dfrac{1}{2}\times9\sqrt2\times EM', '左の図 ＝ 右の図'),
        (r'3\sqrt2\times12=9\sqrt2\times EM', '両辺を 2 倍'),
        (r'36\sqrt2=9\sqrt2\times EM', ''),
        (r'EM=\dfrac{36\sqrt2}{9\sqrt2}=4', '√2 が消える。36÷9＝4'),
    ]))
    st5 = step(5, '直角三角形 AEM で AM を求める', '<div class="sflex"><div class="stx">%s</div><div class="sfig" style="width:38mm">%s</div></div>' % (calc([
        (r'AM^2+EM^2=AE^2', '直角は M。斜辺は AE'),
        (r'AM^2=12^2-4^2=144-16=128', ''),
        (r'AM=\sqrt{128}', '右のはしご算'),
        (r'=\sqrt{2\times2\times2\times2\times2\times2\times2}', ''),
        (r'=2\times2\times2\sqrt2=8\sqrt2', '2 のペアが 3 組'),
    ]), rladder(128, eq=False)) + row((56, aeg('AM'))))
    st6 = step(6, '△AEM の面積を求める', '<div class="sflex"><div class="stx">%s</div><div class="sfig" style="width:80mm">%s</div></div>' % (calc([
        (r'\triangle AEM=\dfrac{1}{2}\times AM\times EM', '直角をはさむ 2 辺'),
        (r'=\dfrac{1}{2}\times8\sqrt2\times4', ''),
        (r'=16\sqrt2\ (\text{cm}^2)', ''),
    ]), row((26, box5('AEM')), (46, aeg('ans')))))
    return problem([h, st1, st2, st3, st4, st5, st6 + miss(['× EG＝3 にした → ○ 正方形の対角線は 3√2', '× △AEG の面積を答えた → ○ 聞かれているのは △AEM'])], nocol=True)


def sec():
    s = poly([(40, 20), (40, 130), (150, 130), (150, 20)], '#ffe082', ORG, 1.6, 0.6)
    O = (95, 75)
    P = (150, 130)
    s += line((40, 20), (150, 130), '#999', 1.2, '4,3')
    s += line(O, P, RED, 3) + dot(O, 4, RED) + dot(P, 4, RED) + text((O[0] - 14, O[1] - 6), 'O', 15, RED) + text((P[0] + 12, P[1] + 4), 'P', 15, RED)
    s += dim((40, 130), (150, 130), '3', 14, BLU, 14, side=-1) + dim((40, 130), (40, 20), '3', 14, BLU, 14, side=1)
    s += text((85, 30), '対角線 3√2', 13, '#666', 'middle', 'bold')
    return svg(185, 165, s)


def agline():
    A, G = (20, 40), (320, 40)
    O = (170, 40)
    s = line(A, G, RED, 3) + dot(A) + dot(G) + dot(O, 4.5, RED)
    s += text((A[0], A[1] - 16), 'A', 15) + text((G[0], G[1] - 16), 'G', 15) + text((O[0], O[1] - 16), 'O', 15, RED, 'middle', 'bold')
    s += '<path d="M20 55 Q170 95 320 55" fill="none" stroke="%s" stroke-width="1.4"/>' % BLU
    s += text((170, 100), 'AG＝9√2（⑴ で求めた）', 14, BLU, 'middle', 'bold')
    s += '<path d="M170 34 Q245 2 320 34" fill="none" stroke="%s" stroke-width="1.4"/>' % ORG
    s += text((245, 6), 'OG＝半分', 13, ORG, 'middle', 'bold')
    return svg(340, 112, s)


def cone(vals=False):
    s = ''
    A, G = (30, 120), (330, 120)
    O = (180, 120)
    s += line(A, G, RED, 1.6, '6,4') + text((A[0] - 4, A[1] - 12), 'A', 14, RED) + text((G[0] + 10, G[1]), 'G', 14)
    Ptop = (180, 65)
    Pbot = (180, 175)
    s += '<ellipse cx="180" cy="120" rx="16" ry="55" fill="#ffe082" fill-opacity="0.6" stroke="#000" stroke-width="1.4"/>'
    s += poly([Ptop, G, Pbot], 'none', '#000', 1.4)
    s += poly([O, G, Ptop], '#ffcc80', ORG, 1.8, 0.7)
    s += dot(O, 3.5, RED) + text((O[0] - 12, O[1] + 12), 'O', 14, RED, 'middle', 'bold') + text((Ptop[0], Ptop[1] - 12), 'P', 14, RED, 'middle', 'bold')
    if vals:
        s += text((150, 88), '半径', 16, BLU, 'end', 'bold') + sfrac((128, 114), '3√2', 2, 16, BLU)
        s += text((236, 150), '高さ', 16, BLU, 'end', 'bold') + sfrac((264, 152), '9√2', 2, 16, BLU)
    else:
        s += text((168, 92), '半径 OP', 13, BLU, 'end', 'bold') + text((255, 136), '高さ OG', 13, BLU, 'middle', 'bold')
    s += rightmark(O, Ptop, G, 8)
    return svg(360, 190, s)


def s52(no='⑵', unit='大問5'):
    h = head('空間図形', unit + no, '回転体（円すい）の体積')
    h += mondai('図3のように，対角線AGの中点をOとします。Oから辺BFに垂線をひき，BFとの交点をPとするとき，△OGPを対角線AGを軸として1回転させてできる立体の体積を求めなさい。（6点）', box5('OP'), 34) + answer(m(r'\dfrac{27\sqrt2}{4}\pi\ \text{cm}^3'))
    h += kata(['OP が軸 AG に垂直なら、△OGP を回すと「半径 OP、高さ OG の円すい」', 'O を通る高さ 6cm の断面（正方形）を平面でかいて OP を出す', r'円すいの体積＝\(\dfrac{1}{3}\times\pi\times(\text{半径})^2\times\text{高さ}\)'])
    st1 = step(1, 'O と P がある「高さ 6cm の断面」を見つける', '<p>O は AG の真ん中 → 直方体のちょうど真ん中の高さ（6cm）。P は BF の真ん中 → これも高さ 6cm。</p>'
               '<p>高さ 6cm で水平に切った断面（黄色）は 1 辺 3cm の正方形。O はその中心、P はかど。</p>' + row((30, box5('sec')), (12, svg(40, 40, text((20, 20), '→', 30, '#000', 'middle', 'bold'))), (48, sec())))
    st2 = step(2, '断面の正方形で OP を求める', calc([
        (r'\text{対角線}=3\sqrt2', '1 辺 3 の正方形（⑴ の EG と同じ）'),
        (r'OP=\dfrac{1}{2}\times3\sqrt2=\dfrac{3\sqrt2}{2}', 'O は中心 → OP は対角線の半分'),
    ]), sec(), 46)
    st3 = step(3, 'OG を求める', calc([
        (r'OG=\dfrac{1}{2}\times AG=\dfrac{1}{2}\times9\sqrt2=\dfrac{9\sqrt2}{2}', 'O は AG の真ん中'),
    ]) + row((90, agline())))
    st4 = step(4, '回転させた形を見る', '<p>OP は軸 AG と垂直（O は中心、OP は水平）。だから △OGP を AG のまわりに回すと、<b>半径 OP、高さ OG の円すい</b>になる。</p>' + row((95, cone())))
    st5 = step(5, '円すいの体積を計算する', calc([
        (r'\dfrac{1}{3}\times\pi\times\left(\dfrac{3\sqrt2}{2}\right)^2\times\dfrac{9\sqrt2}{2}', '半径 OP、高さ OG を入れる'),
        (r'=\dfrac{1}{3}\times\pi\times\dfrac{18}{4}\times\dfrac{9\sqrt2}{2}', '(3√2)²＝9×2＝18、2²＝4'),
        (r'=\dfrac{18\times9\sqrt2}{3\times4\times2}\pi', '分子どうし、分母どうしをかける'),
        (r'=\dfrac{162\sqrt2}{24}\pi', ''),
        (r'=\dfrac{27\sqrt2}{4}\pi\ (\text{cm}^3)', '6 で約分'),
    ]) + row((90, cone(True))))
    return problem([h, st1, st2, st3, st4, st5 + miss([r'× \(\dfrac{1}{3}\) をかけ忘れる → ○ 円すいは円柱の \(\dfrac{1}{3}\)', '× 半径を OG、高さを OP と逆にする → ○ 軸の上にある OG が高さ'])], nocol=True)
