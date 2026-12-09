# -*- coding: utf-8 -*-
"""農三（東京農業大学第三高校）2026 第1回 数学 類題プリント（大問別）の共通部品。
公立入試 数学 類題プリント（../ruidai_sugaku2024_2025・../ruidai_sugaku2026）と同じ形・見た目：
  A 型の確認（1つの型につき2問）→ A の答えと解説 → B 本番と同じ形の類題 → B の答えと解説
割り算は分数の形で書く（先生の指示）。答えはすべて kenzan.py で検算（python3 kenzan.py）。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.abspath(os.path.join(HERE, '..', 'ruidai_sugaku2024_2025'))
if p not in sys.path:
    sys.path.insert(0, p)
from common import *   # noqa

MARU = '①②③④⑤⑥⑦⑧'


def choices(items):
    """解答群（本番と同じ ①〜⑧ の4列）"""
    cells = ['%s %s' % (MARU[i], m(s)) for i, s in enumerate(items)]
    rows = ''.join('<tr>%s</tr>' % ''.join('<td style="padding:1mm 3mm;border:1px solid #bbb">%s</td>' % c for c in cells[k:k + 4]) for k in (0, 4))
    return '<table style="border-collapse:collapse;margin:1.5mm 0 0;font-size:11.5pt"><tr><td rowspan="2" style="padding:1mm 2mm;border:1px solid #bbb;background:#eee">解答群</td>%s</table>' % rows[4:]


def freq(rows, head_=('階級(点)', '度数(人)'), extra=None):
    h = '<table class="grid" style="font-size:10.5pt"><tr>%s</tr>' % ''.join('<th>%s</th>' % x for x in head_)
    for r in rows:
        h += '<tr>%s</tr>' % ''.join('<td>%s</td>' % x for x in r)
    return h + '</table>'


def sugo(rem, hits):
    """6×6 の表：1回目＼2回目、ゴールのマスに赤○"""
    h = '<table class="grid" style="font-size:10pt;text-align:center"><tr><th>1回目＼2回目</th>%s</tr>' % ''.join('<th>%d</th>' % j for j in range(1, 7))
    for i in range(1, 7):
        h += '<tr><th>%d</th>' % i
        for j in range(1, 7):
            v = i + j
            h += ('<td style="color:#c00000;font-weight:bold;border-radius:50%%;outline:2px solid #c00000;outline-offset:-3px">%d</td>' % v) if (i, j) in hits else '<td>%d</td>' % v
        h += '</tr>'
    return h + '</table>'


# ---------- 円（大問2⑷） ----------
CC, CR = (135, 125), 92


def cpt(d):
    return (CC[0] + CR * math.cos(math.radians(d)), CC[1] - CR * math.sin(math.radians(d)))


def lab_(p, n):
    dx, dy = p[0] - CC[0], p[1] - CC[1]
    L = math.hypot(dx, dy)
    return text((p[0] + dx / L * 14, p[1] + dy / L * 14 + 5), n, 15, '#000', 'middle', 'bold')


def parmark(p, q, t, col):
    c = lerp(p, q, t)
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    tip = (c[0] + ux * 6, c[1] + uy * 6)
    return pline([(c[0] - ux * 2 + nx * 6, c[1] - uy * 2 + ny * 6), tip, (c[0] - ux * 2 - nx * 6, c[1] - uy * 2 - ny * 6)], col, 2)


def fig_en5(t, st=0):
    """本番と同じ形：BD は直径、EC∥AB、∠ECA＝t。st1=∠BAD 90°、2=錯角、3=∠CAD、4=答え"""
    A, B, D = cpt(234), cpt(306), cpt(126)
    E = cpt(234 - 2 * t)
    C = cpt(180 - (234 - 2 * t))
    s = circle(CC, CR)
    if st == 1:
        s += line(D, B, BLU, 3.5)
    if st == 2:
        s += line(E, C, ORG, 3.5) + line(A, B, ORG, 3.5)
    for p_, q in ((D, B), (E, C), (A, B), (A, C), (A, D), (D, E)):
        s += line(p_, q)
    s += parmark(E, C, 0.55, '#000') + parmark(A, B, 0.55, '#000')
    s += dot(CC) + text((CC[0] - 12, CC[1] + 14), 'O', 15, '#000', 'middle', 'bold')
    for p_, n in ((D, 'D'), (E, 'E'), (C, 'C'), (A, 'A'), (B, 'B')):
        s += lab_(p_, n)
    s += angmark(C, E, A, 26, ORG if st >= 2 else '#000', 1.6, fill='#ffe0b2' if st >= 2 else 'none', label='%d°' % t, lsize=14, lcolor=ORG if st >= 2 else '#000', at=(C[0] + 10, C[1] - 50))
    if st >= 1:
        s += angmark(A, B, D, 18, BLU, 1.6, label='90°', lsize=14, lcolor=BLU, at=(A[0] - 42, A[1] + 26))
    if st >= 2:
        s += angmark(A, B, C, 40, ORG, 1.6, fill='#ffe0b2', label='%d°' % t, lsize=14, lcolor=ORG, at=(A[0] + 96, A[1] + 30))
    if st >= 3:
        s += angmark(A, C, D, 30, RED, 1.6, fill='#ffcdd2', label='%d°' % (90 - t), lsize=14, lcolor=RED, at=(A[0] - 48, A[1] - 50))
    if st >= 4:
        s += angmark(E, D, C, 28, RED, 1.6, fill='#ffcdd2', label='%d°' % (90 - t), lsize=14, lcolor=RED, at=(E[0] - 6, E[1] - 48))
    if st == 0:
        s += angmark(E, D, C, 24, RED, 2) + text((E[0] + 38, E[1] - 12), '?', 16, RED, 'middle', 'bold')
    return svg(275, 255, s, cls='fig angfig')


def fig_enA1(st=0):
    """BD 直径、∠BDC＝28°、∠CAD を求める"""
    B, D, C, A = cpt(330), cpt(150), cpt(26), cpt(230)
    s = circle(CC, CR)
    if st:
        s += line(B, D, BLU, 3.5)
    for p_, q in ((B, D), (D, C), (B, C), (A, C), (A, D)):
        s += line(p_, q)
    s += dot(CC) + text((CC[0] - 4, CC[1] + 18), 'O', 15, '#000', 'middle', 'bold')
    for p_, n in ((B, 'B'), (D, 'D'), (C, 'C'), (A, 'A')):
        s += lab_(p_, n)
    s += angmark(D, B, C, 34, '#000', 1.6, label='28°', lsize=14, at=(D[0] + 70, D[1] - 34))
    if st >= 1:
        s += rightmark(C, B, D, 10, BLU)
        s += angmark(B, D, C, 26, RED, 1.6, fill='#ffcdd2', label='62°', lsize=14, lcolor=RED, at=(B[0] + 4, B[1] + 50))
        s += angmark(A, C, D, 26, RED, 1.6, fill='#ffcdd2', label='62°', lsize=14, lcolor=RED, at=(A[0] - 30, A[1] + 22))
    else:
        s += angmark(A, C, D, 24, RED, 2) + text((A[0] + 2, A[1] - 34), '?', 16, RED, 'middle', 'bold')
    return svg(275, 255, s, cls='fig angfig')


def fig_enA2(st=0):
    """EC∥AB、∠ECA＝40°、∠BEC を求める"""
    E, C, A, B = cpt(150), cpt(30), cpt(230), cpt(310)
    s = circle(CC, CR)
    if st:
        s += line(E, C, ORG, 3.5) + line(A, B, ORG, 3.5)
    for p_, q in ((E, C), (A, B), (A, C), (E, B)):
        s += line(p_, q)
    s += parmark(E, C, 0.3, '#000') + parmark(A, B, 0.3, '#000')
    for p_, n in ((E, 'E'), (C, 'C'), (A, 'A'), (B, 'B')):
        s += lab_(p_, n)
    s += angmark(C, E, A, 30, ORG if st else '#000', 1.6, fill='#ffe0b2' if st else 'none', label='40°', lsize=14, lcolor=ORG if st else '#000', at=(C[0] + 14, C[1] - 40))
    if st >= 1:
        s += angmark(A, C, B, 30, ORG, 1.6, fill='#ffe0b2', label='40°', lsize=14, lcolor=ORG, at=(A[0] - 24, A[1] + 34))
    if st >= 2:
        s += angmark(E, C, B, 30, RED, 1.6, fill='#ffcdd2', label='40°', lsize=14, lcolor=RED, at=(E[0] - 18, E[1] - 40))
    if st == 0:
        s += angmark(E, C, B, 26, RED, 2) + text((E[0] + 30, E[1] + 30), '?', 16, RED, 'middle', 'bold')
    return svg(275, 255, s, cls='fig angfig')


# ---------- 放物線と正方形（大問3） ----------
def fig_sq(k, b, st=0, showD=False, w=250, h=270):
    """y＝k x²、B(0,b)、正方形 OABC。st1=直線AB、2=D、3=四角形OADC、4=2等分線"""
    t = b / 2
    dx = -2 * t       # D の x
    D = (dx, k * dx * dx)
    xr = (dx - 1.5 if (showD or st >= 2) else -t - 2.5, t + 2.5)
    yr = (-1, (D[1] + 1.5) if (showD or st >= 2) else b + 2)
    polys, segs, pts, lines = [], [], [], []
    if st >= 3:
        polys.append(([(0, 0), (t, t), D, (-t, t)], '#fff59d'))
    if st == 3:
        polys.append(([(0, b), D, (-t, t)], '#ffcc80'))
    segs += [((0, 0), (t, t), '#000', 1.8), ((t, t), (0, b), '#000', 1.8), ((0, b), (-t, t), '#000', 1.8), ((-t, t), (0, 0), '#000', 1.8)]
    if st >= 1:
        lines.append((-1, b, BLU, ''))
    if st == 4:
        segs.append(((0, 0), (0, b), '#888', 1))
        segs.append(((t, t), (-t, t), '#888', 1))
        lines.append((-1.5, t, RED, ''))
    pts += [(0, b, 'B', 12, -2), (t, t, 'A', 12, 6), (-t, t, 'C', -12, 6)]
    if st >= 2 or showD:
        pts.append((D[0], D[1], 'D', -12, 4))
    if st == 4:
        pts.append((0, t, 'M', 12, 4))
    w = max(160, int(50 + (xr[1] - xr[0]) * (h - 40) / (yr[1] - yr[0])))
    return fig_par(k, xr, yr, pts, segs, polys, lines, w, h)


def fig_sqP(st=0):
    """正方形 O, A(3,3), B(0,6), C(−3,3) と P(6,9)"""
    segs = [((0, 0), (3, 3), '#000', 1.8), ((3, 3), (0, 6), '#000', 1.8), ((0, 6), (-3, 3), '#000', 1.8), ((-3, 3), (0, 0), '#000', 1.8)]
    lines = []
    if st:
        segs += [((0, 0), (0, 6), '#888', 1), ((3, 3), (-3, 3), '#888', 1)]
        lines.append((1, 3, RED, ''))
    pts = [(0, 6, 'B', 12, -2), (3, 3, 'A', 12, 6), (-3, 3, 'C', -12, 6), (6, 9, 'P', 12, 4)] + ([(0, 3, 'M', 12, 14)] if st else [])
    return fig_par(0, (-5, 8), (-1, 10.5), pts, segs, (), lines, 268, 230, curve=False)


# ---------- 直角三角形と半円（大問4） ----------
def fig_hc(ab, ac, st=0, lab_ab=None, lab_ac=None, lab_bc=None, w=300, h=230):
    """∠A＝90°、AB は左、AC は右。斜辺 BC 上に中心 O、半径 r＝ab·ac/(ab+ac)。
    st1=OD・OE（半径）、2=△ABO と △ACO に色、3=正方形ADOE と四分円"""
    r = ab * ac / (ab + ac)
    # 座標：A を原点、AB 方向 u、AC 方向 v（直角）。BC を水平に置く
    bc = math.hypot(ab, ac)
    ang = math.atan2(ac, ab)          # ∠B
    sc = (w - 50) / bc
    Bp = (25, h - 30)
    Cp = (25 + bc * sc, h - 30)
    Ap = (Bp[0] + ab * sc * math.cos(ang), Bp[1] - ab * sc * math.sin(ang))
    uB = ((Bp[0] - Ap[0]) / (ab * sc), (Bp[1] - Ap[1]) / (ab * sc))
    uC = ((Cp[0] - Ap[0]) / (ac * sc), (Cp[1] - Ap[1]) / (ac * sc))
    D = (Ap[0] + uB[0] * r * sc, Ap[1] + uB[1] * r * sc)
    E = (Ap[0] + uC[0] * r * sc, Ap[1] + uC[1] * r * sc)
    O = (D[0] + uC[0] * r * sc, D[1] + uC[1] * r * sc)
    R_ = r * sc
    s = ''
    if st == 2:
        s += poly([Ap, Bp, O], '#bbdefb', 'none', 0, 0.9) + poly([Ap, Cp, O], '#ffe0b2', 'none', 0, 0.9)
    if st == 3:
        s += poly([Ap, D, O, E], '#fff59d', ORG, 2)
    # かげ：正方形 ADOE − 四分円
    shade = 'M%.1f %.1f L%.1f %.1f A%.1f %.1f 0 0 1 %.1f %.1f Z' % (Ap[0], Ap[1], D[0], D[1], R_, R_, E[0], E[1])
    s += '<path d="%s" fill="#9e9e9e" fill-opacity="0.55" stroke="none"/>' % shade
    s += poly([Ap, Bp, Cp])
    # 半円（BC の上側）
    s += '<path d="M%.1f %.1f A%.1f %.1f 0 0 1 %.1f %.1f" fill="none" stroke="#000" stroke-width="1.6"/>' % (O[0] - R_, O[1], R_, R_, O[0] + R_, O[1])
    s += rightmark(Ap, Bp, Cp, 9)
    if st >= 1:
        s += line(O, D, RED, 2) + line(O, E, RED, 2) + rightmark(D, Ap, O, 7, RED) + rightmark(E, Ap, O, 7, RED)
        s += text(lerp(O, D, 0.5), 'r', 14, RED, 'end', 'bold') + text((lerp(O, E, 0.5)[0] + 8, lerp(O, E, 0.5)[1]), 'r', 14, RED, 'start', 'bold')
    if st >= 2:
        s += line(Ap, O, '#555', 1.2, '4,3')
    s += dot(O, 3) + text((O[0], O[1] + 17), 'O', 14, '#000', 'middle', 'bold')
    s += text((Bp[0] - 10, Bp[1] + 6), 'B', 15, '#000', 'middle', 'bold') + text((Cp[0] + 10, Cp[1] + 6), 'C', 15, '#000', 'middle', 'bold')
    s += text((Ap[0], Ap[1] - 9), 'A', 15, '#000', 'middle', 'bold')
    s += text((D[0] - 12, D[1] - 2), 'D', 14, '#000', 'middle', 'bold')
    if st >= 1:
        s += text((E[0] + 12, E[1] - 2), 'E', 14, '#000', 'middle', 'bold')
    mAB, mAC = lerp(Ap, Bp, 0.75), lerp(Ap, Cp, 0.75)
    if lab_ab:
        s += text((mAB[0] - 18, mAB[1]), lab_ab, 13, BLU, 'middle', 'bold')
    if lab_ac:
        s += text((mAC[0] + 18, mAC[1]), lab_ac, 13, BLU, 'middle', 'bold')
    if lab_bc:
        s += text(((Bp[0] + Cp[0]) / 2, Bp[1] + 20), lab_bc, 13, BLU, 'middle', 'bold')
    return svg(w, h, s, cls='fig angfig')


# ---------- 共通の小物 ----------
def hlist(items):
    return '<p>' + '　'.join(items) + '</p>'


def wide(fig, w=90):
    return '<div style="width:%dmm;margin:1mm auto">%s</div>' % (w, fig)


def cards(groups):
    """袋とカード。groups = [(袋の名前, [カードの字...])]"""
    h = ''
    for name, cs in groups:
        h += '<div style="display:inline-block;margin:0 3mm 1mm 0;vertical-align:top"><div style="font-size:10pt;text-align:center">%s</div>' % name
        h += ''.join('<span style="display:inline-block;border:1.5px solid #333;border-radius:1mm;min-width:6mm;text-align:center;margin:0.5mm;padding:0.3mm 1mm;font-weight:bold">%s</span>' % c for c in cs)
        h += '</div>'
    return '<div>%s</div>' % h


# ---------- ヒストグラム ----------
def fig_hist(counts, xlab='（冊）', ylab='（人）', ymax=None, w=260, h=190, hl=None):
    ymax = ymax or max(counts) + 1
    n = len(counts)
    x0, y0, x1, y1 = 34, h - 28, w - 24, 16
    bw = (x1 - x0) / (n + 1)
    sy = (y0 - y1) / ymax
    s = ''
    for k in range(ymax + 1):
        yy = y0 - k * sy
        s += line((x0, yy), (x1, yy), '#ccc', 0.8) + text((x0 - 8, yy + 4), str(k), 11, '#000', 'end')
    for i, c in enumerate(counts):
        if c:
            xa = x0 + (i + 0.5) * bw
            fill = '#ffcc80' if hl and i in hl else '#90caf9'
            s += poly([(xa, y0), (xa + bw, y0), (xa + bw, y0 - c * sy), (xa, y0 - c * sy)], fill, '#1f4e79', 1.2)
        s += text((x0 + (i + 1) * bw, y0 + 15), str(i), 11)
    s += line((x0, y0), (x1, y0), '#000', 1.4) + line((x0, y0), (x0, y1 - 6), '#000', 1.4)
    s += text((x1 + 2, y0 + 15), xlab, 10, '#000', 'start') + text((x0 - 4, y1 - 8), ylab, 10, '#000', 'middle')
    return svg(w + 20, h, s)


# ---------- 三角形の内接円（接点 D・E と頂点 C の間の影） ----------
def fig_incircle(r, cd, beta=72, st=0, labr='', labcd='', w=300, h=210):
    """∠C＝2·atan(r/cd)。B の角は beta°。st1=OC・OE・直角、2=合同な2つの直角三角形に色、3=おうぎ形"""
    gam = 2 * math.atan(r / cd)
    bet = math.radians(beta)
    bd = r / math.tan(bet / 2)
    bc = bd + cd
    # A：B から角 beta、C から角 gam
    al = math.pi - bet - gam
    ab = bc * math.sin(gam) / math.sin(al)
    sc = (w - 50) / bc
    Bp = (25, h - 30)
    Cp = (25 + bc * sc, h - 30)
    Ap = (Bp[0] + ab * sc * math.cos(bet), Bp[1] - ab * sc * math.sin(bet))
    if Ap[1] < 12:
        k = (h - 42) / (Bp[1] - Ap[1])
        sc *= k
        Cp = (25 + bc * sc, h - 30)
        Ap = (Bp[0] + ab * sc * math.cos(bet), Bp[1] - ab * sc * math.sin(bet))
    R_ = r * sc
    D = (Bp[0] + bd * sc, Bp[1])
    O = (D[0], D[1] - R_)
    # E：AC との接点（C から CA 方向に cd）
    ux, uy = (Ap[0] - Cp[0]), (Ap[1] - Cp[1])
    L = math.hypot(ux, uy)
    E = (Cp[0] + ux / L * cd * sc, Cp[1] + uy / L * cd * sc)
    # 影：D→C→E→（弧）→D
    aD = math.atan2(D[1] - O[1], D[0] - O[0])
    aE = math.atan2(E[1] - O[1], E[0] - O[0])
    da = (aD - aE) % (2 * math.pi)
    if da > math.pi:
        da -= 2 * math.pi
    arc = [(O[0] + R_ * math.cos(aE + da * t / 30), O[1] + R_ * math.sin(aE + da * t / 30)) for t in range(31)]
    s = ''
    if st == 2:
        s += poly([O, D, Cp], '#bbdefb', 'none', 0, 0.9) + poly([O, E, Cp], '#ffe0b2', 'none', 0, 0.9)
    s += poly([D, Cp, E] + arc, '#9e9e9e', 'none', 0, 0.55)
    if st == 3:
        s += poly([O] + arc, '#c8e6c9', GRN, 1.2, 0.8)
    s += poly([Ap, Bp, Cp]) + circle(O, R_)
    s += line(O, D, RED if st else '#000', 2 if st else 1.4)
    if st:
        s += line(O, E, RED, 2) + line(O, Cp, '#555', 1.2, '4,3') + rightmark(D, Cp, O, 7, RED) + rightmark(E, Cp, O, 7, RED)
    s += dot(O, 3) + text((O[0] - 10, O[1] - 4), 'O', 13, '#000', 'middle', 'bold')
    s += text((Bp[0] - 10, Bp[1] + 6), 'B', 14, '#000', 'middle', 'bold') + text((Cp[0] + 10, Cp[1] + 6), 'C', 14, '#000', 'middle', 'bold')
    s += text((Ap[0], Ap[1] - 7), 'A', 14, '#000', 'middle', 'bold') + text((D[0], D[1] + 15), 'D', 13, '#000', 'middle', 'bold')
    if st:
        s += text((E[0] + 9, E[1] - 3), 'E', 13, '#000', 'middle', 'bold')
    if labr:
        s += text((O[0] + 4, (O[1] + D[1]) / 2 + 4), labr, 12, BLU, 'start', 'bold')
    if labcd:
        s += text(((D[0] + Cp[0]) / 2, D[1] + 15), labcd, 12, BLU, 'middle', 'bold')
    return svg(w, h, s, cls='fig angfig')


# ---------- 直方体 ABCD-EFGH（上面 A 左・B 手前・C 右・D 奥） ----------
def fig_box(ab, ad, ae, q=None, st=0, w=230, h=230, labs=True):
    """st1=AC と P、2=△EPQ（∠EPQ＝90°）、3=△CPQ に色、4=三角すい F-CPQ と高さ"""
    ux, uy, vx, vy = 0.62, 0.42, 0.78, -0.30   # AB 方向・AD 方向（画面）
    raw = [(x * ux + y * vx, x * uy + y * vy + z) for x in (0, ab) for y in (0, ad) for z in (0, ae)]
    mnx, mxx = min(p[0] for p in raw), max(p[0] for p in raw)
    mny, mxy = min(p[1] for p in raw), max(p[1] for p in raw)
    s3 = min((w - 50) / (mxx - mnx), (h - 40) / (mxy - mny))

    def P3(x, y, z):
        return (22 + (x * ux + y * vx - mnx) * s3, 18 + (x * uy + y * vy + z - mny) * s3)
    A, B, C, D = P3(0, 0, 0), P3(ab, 0, 0), P3(ab, ad, 0), P3(0, ad, 0)
    E, F, G, H = P3(0, 0, ae), P3(ab, 0, ae), P3(ab, ad, ae), P3(0, ad, ae)
    Pp = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
    s = ''
    Q = P3(ab, ad, q) if q is not None else None
    if st == 3 and Q:
        s += poly([C, Pp, Q], '#fff59d', ORG, 1.5)
    if st == 4 and Q:
        s += poly([C, Pp, Q], '#fff59d', 'none', 0, 0.8) + poly([F, Pp, Q], '#bbdefb', 'none', 0, 0.5)
    for p_, q_ in ((A, B), (B, C), (C, D), (D, A), (A, E), (B, F), (C, G), (E, F), (F, G)):
        s += line(p_, q_)
    for p_, q_ in ((D, H), (H, E), (H, G)):
        s += line(p_, q_, '#000', 1.2, '4,3')
    if st >= 1:
        s += line(A, C, BLU, 2) + dot(Pp, 3.5, RED)
    else:
        s += line(A, C) + dot(Pp, 3)
    if st == 2 and Q:
        s += line(E, Pp, RED, 2) + line(Pp, Q, RED, 2) + line(E, Q, RED, 1.2, '4,3') + rightmark(Pp, E, Q, 8, RED)
        s += line(E, G, '#888', 1, '3,3')
    if st == 4 and Q:
        M = ((E[0] + G[0]) / 2, (E[1] + G[1]) / 2)
        s += line(F, Pp, '#1f4e79', 1.4) + line(F, Q, '#1f4e79', 1.4) + line(F, C, '#1f4e79', 1.4) + line(F, M, RED, 1.8, '4,3') + dot(M, 3, RED)
        s += line(E, G, '#888', 1, '3,3')
    if Q:
        s += dot(Q, 3.5, RED if st >= 2 else '#000') + text((Q[0] + 10, Q[1] + 4), 'Q', 13, '#000', 'start', 'bold')
    if labs:
        for p_, n, dx, dy in ((A, 'A', -10, 0), (B, 'B', -4, 15), (C, 'C', 11, 4), (D, 'D', 2, -6), (E, 'E', -10, 4), (F, 'F', -2, 16), (G, 'G', 11, 4), (H, 'H', 8, -5)):
            s += text((p_[0] + dx, p_[1] + dy), n, 13, '#000', 'middle', 'bold')
        s += text((Pp[0], Pp[1] - 7), 'P', 13, RED if st else '#000', 'middle', 'bold')
    return svg(w, h, s, cls='fig angfig')


def fig_sect(ap, ae, cq, st=0, w=260, h=170):
    """長方形 AEGC（直方体の対角線の断面）。P は AC の中点、Q は CG 上（CQ＝cq）。st1=△EAP∽△PCQ の色"""
    ac = 2 * ap
    sc = min((w - 50) / ac, (h - 40) / ae)
    def P(x, z):
        return (25 + x * sc, 18 + z * sc)
    A, C, G, E = P(0, 0), P(ac, 0), P(ac, ae), P(0, ae)
    Pp, Q = P(ap, 0), P(ac, cq)
    s = ''
    if st:
        s += poly([E, A, Pp], '#bbdefb', 'none', 0, 0.9) + poly([Pp, C, Q], '#ffe0b2', 'none', 0, 0.9)
    s += poly([A, C, G, E]) + line(E, Pp, RED, 2) + line(Pp, Q, RED, 2) + rightmark(Pp, E, Q, 8, RED) + rightmark(A, C, E, 8) + rightmark(C, A, G, 8)
    if st:
        s += angmark(E, A, Pp, 24, BLU, 1.6, fill='#1f6fb5') + angmark(Pp, C, Q, 24, BLU, 1.6, fill='#1f6fb5')
    for p_, n, dx, dy in ((A, 'A', -10, 0), (C, 'C', 10, 0), (G, 'G', 10, 10), (E, 'E', -10, 10), (Pp, 'P', 0, -7), (Q, 'Q', 12, 4)):
        s += text((p_[0] + dx, p_[1] + dy), n, 13, '#000', 'middle', 'bold')
    return svg(w, h, s, cls='fig angfig')


# ---------- 長方形の中の2つの円（外接） ----------
def fig_2circ(r1, r2, ab, ad, st=0, w=230, h=230, labs=True):
    """円O（半径 r1）は AD・AB に、円O′（半径 r2）は BC・CD に接し、2円は外接。st1=OO′ を斜辺とする直角三角形"""
    sc = min((w - 40) / ab, (h - 40) / ad)
    def P(x, y_):
        return (20 + x * sc, h - 20 - y_ * sc)
    A, B, C, D = P(0, 0), P(ab, 0), P(ab, ad), P(0, ad)
    O, O2 = P(r1, r1), P(ab - r2, ad - r2)
    s = poly([A, B, C, D]) + circle(O, r1 * sc) + circle(O2, r2 * sc)
    if st:
        K = (O2[0], O[1])
        s += poly([O, K, O2], '#fff59d', ORG, 1.8) + rightmark(K, O, O2, 8, ORG)
        s += text(((O[0] + K[0]) / 2, O[1] + 14), '横', 12, ORG, 'middle', 'bold') + text((K[0] + 12, (K[1] + O2[1]) / 2), '縦', 12, ORG, 'start', 'bold')
        s += line(O, O2, RED, 2)
    else:
        s += line(O, O2, '#888', 1, '4,3')
    s += dot(O, 3) + dot(O2, 3) + text((O[0] - 8, O[1] + 14), 'O', 12, '#000', 'middle', 'bold') + text((O2[0] + 10, O2[1] - 6), 'O′', 12, '#000', 'middle', 'bold')
    if labs:
        for p_, n_, dx, dy in ((A, 'A', -8, 12), (B, 'B', 8, 12), (C, 'C', 8, -4), (D, 'D', -8, -4)):
            s += text((p_[0] + dx, p_[1] + dy), n_, 13, '#000', 'middle', 'bold')
    return svg(w, h, s, cls='fig angfig')


# ---------- 半円と弦（AB 直径、M は AC の中点、BD は M を通る） ----------
def fig_semi(ab, ac, st=0, w=260, h=160):
    """st1=∠ACB・∠ADB の直角、2=△AMD ∽ △BMC、3=△ABC と △ACD に色"""
    r = ab / 2
    sc = (w - 40) / ab
    O = (w / 2, h - 22)
    def P(x, y_):
        return (O[0] + x * sc, O[1] - y_ * sc)
    cx = -r + ac * ac / (2 * r)
    cy = math.sqrt(max(r * r - cx * cx, 0))
    A, B, C = P(-r, 0), P(r, 0), P(cx, cy)
    Mx, My = (-r + cx) / 2, cy / 2
    dx, dy = Mx - r, My
    # B + t(d) が円上：(r+t dx)^2 + (t dy)^2 = r^2 → t = -2 r dx / (dx^2+dy^2)
    t = -2 * r * dx / (dx * dx + dy * dy)
    D = P(r + t * dx, t * dy)
    M = P(Mx, My)
    s = ''
    if st == 2:
        s += poly([A, M, D], '#bbdefb', 'none', 0, 0.9) + poly([B, M, C], '#ffe0b2', 'none', 0, 0.9)
    if st == 3:
        s += poly([A, B, C], '#ffe0b2', 'none', 0, 0.9) + poly([A, C, D], '#bbdefb', 'none', 0, 0.9)
    s += '<path d="M%.1f %.1f A%.1f %.1f 0 0 1 %.1f %.1f" fill="none" stroke="#000" stroke-width="1.6"/>' % (A[0], A[1], r * sc, r * sc, B[0], B[1])
    s += line(A, B) + line(A, C) + line(C, B) + line(A, D) + line(D, B)
    s += tick(A, M, 2) + tick(M, C, 2)
    if st >= 1:
        s += rightmark(C, A, B, 8, RED) + rightmark(D, A, B, 8, RED)
    s += dot(P(0, 0), 2.5) + text((O[0], O[1] + 15), 'O', 12, '#000', 'middle', 'bold')
    for p_, n_, ddx, ddy in ((A, 'A', -9, 5), (B, 'B', 9, 5), (C, 'C', 0, -7), (D, 'D', -8, -5), (M, 'M', -2, 15)):
        s += text((p_[0] + ddx, p_[1] + ddy), n_, 13, '#000', 'middle', 'bold')
    return svg(w, h, s, cls='fig angfig')


# ---------- 円：AC が直径、弦 BD と AC の交点 E（2025 第2回 大問2⑷） ----------
def fig_enE(bc, cd, st=0, labs=None):
    """弧 BC＝bc°、弧 CD＝cd°（中心角）。labs = {'AEB': '125°', 'x': True} など。
    st1=∠BDC＝x、∠CBD＝2x、∠BCA＝90°−x を色で"""
    labs = labs or {}
    C = cpt(-45)
    B = cpt(-45 - bc)
    D = cpt(-45 + cd)
    A = cpt(135)
    s = circle(CC, CR)
    x1, y1 = A; x2, y2 = C; x3, y3 = B; x4, y4 = D
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / d
    E = (x1 + t * (x2 - x1), y1 + t * (y2 - y1))
    for p_, q in ((A, C), (B, D), (D, C), (B, C)):
        s += line(p_, q)
    s += dot(CC, 2.5) + text((CC[0] + 2, CC[1] - 8), 'O', 13, '#000', 'middle', 'bold')
    for p_, n_ in ((A, 'A'), (B, 'B'), (C, 'C'), (D, 'D')):
        s += lab_(p_, n_)
    s += text((E[0] - 14, E[1] + 4), 'E', 13, '#000', 'middle', 'bold')
    if 'AEB' in labs:
        s += angmark(E, A, B, 16, '#000', 1.4, label=labs['AEB'], lsize=13, at=(E[0] - 70, E[1] - 10))
    if 'BEC' in labs:
        s += angmark(E, B, C, 16, RED, 1.6, fill='#ffcdd2', label=labs['BEC'], lsize=13, lcolor=RED, at=(E[0] + 10, E[1] + 50))
    if 'x' in labs:
        s += angmark(D, B, C, 26, RED if st else '#000', 1.6, fill='#ffcdd2' if st else 'none', label=labs['x'], lsize=13, lcolor=RED if st else '#000', at=(D[0] + 34, D[1] + 50))
    if 'CBD' in labs:
        s += angmark(B, C, D, 26, BLU, 1.6, fill='#bbdefb', label=labs['CBD'], lsize=13, lcolor=BLU, at=(B[0] + 70, B[1] + 30))
    if 'BCA' in labs:
        s += angmark(C, B, A, 22, GRN, 1.6, fill='#c8e6c9', label=labs['BCA'], lsize=13, lcolor=GRN, at=(C[0] + 6, C[1] + 34))
    if st >= 2:
        s += line(A, B, '#888', 1, '4,3') + rightmark(B, A, C, 8, GRN)
    return svg(275, 255, s, cls='fig angfig')


# ---------- 三角柱 ABC-DEF（∠ABC＝90°、B が手前） ----------
def fig_tri_prism(ab, bc, ad, g=None, st=0, w=230, h=220, lab=True):
    """st1=CG＋GD（最短の線）、2=三角すい G-DEF に色"""
    ux, uy, vx, vy = -0.75, -0.35, 0.85, -0.38   # BA 方向・BC 方向
    raw = [(x_ * ux + y_ * vx, x_ * uy + y_ * vy + z) for x_ in (0, ab) for y_ in (0, bc) for z in (0, ad)]
    mnx, mxx = min(p[0] for p in raw), max(p[0] for p in raw)
    mny, mxy = min(p[1] for p in raw), max(p[1] for p in raw)
    s3 = min((w - 50) / (mxx - mnx), (h - 40) / (mxy - mny))

    def P(x_, y_, z):
        return (25 + (x_ * ux + y_ * vx - mnx) * s3, 18 + (x_ * uy + y_ * vy + z - mny) * s3)
    B, A, C = P(0, 0, 0), P(ab, 0, 0), P(0, bc, 0)
    E, D, F = P(0, 0, ad), P(ab, 0, ad), P(0, bc, ad)
    s = ''
    G = P(0, 0, g) if g is not None else None
    if st == 2 and G:
        s += poly([D, E, F], '#fff59d', 'none', 0, 0.9) + poly([G, D, F], '#bbdefb', 'none', 0, 0.5)
    for p_, q in ((A, B), (B, C), (C, A), (A, D), (B, E), (C, F), (D, E), (E, F)):
        s += line(p_, q)
    s += line(D, F, '#000', 1.2, '4,3')
    s += rightmark(B, A, C, 8)
    if G:
        col = RED if st else '#000'
        s += line(C, G, col, 2 if st else 1.4) + line(G, D, col, 2 if st else 1.4) + dot(G, 3, col)
        s += text((G[0] + 11, G[1] + 2), 'G', 13, '#000', 'middle', 'bold')
        if st == 2:
            s += line(G, F, '#1f4e79', 1.2) + line(G, E, RED, 2.2)
    if lab:
        for p_, n_, dx, dy in ((A, 'A', -10, -2), (B, 'B', -2, 16), (C, 'C', 10, -2), (D, 'D', -10, 4), (E, 'E', 0, 16), (F, 'F', 10, 4)):
            s += text((p_[0] + dx, p_[1] + dy), n_, 13, '#000', 'middle', 'bold')
    return svg(w, h, s, cls='fig angfig')


def fig_net(ab, bc, ad, st=1, w=280, h=160):
    """側面 ADEB と BEFC を BE で開いた図。C（上）と D（下）を結ぶ直線が最短"""
    sc = min((w - 40) / (ab + bc), (h - 40) / ad)
    def P(x_, z):
        return (20 + x_ * sc, 18 + z * sc)
    A, B, C = P(0, 0), P(ab, 0), P(ab + bc, 0)
    D, E, F = P(0, ad), P(ab, ad), P(ab + bc, ad)
    gz = ad * bc / (ab + bc)
    G = P(ab, gz)
    s = poly([A, B, E, D], '#e3f2fd', '#000', 1.4) + poly([B, C, F, E], '#fff3e0', '#000', 1.4)
    if st:
        s += line(C, D, RED, 2.2) + dot(G, 3.5, RED)
        s += poly([C, B, G], 'none', ORG, 1.2, 1, '4,3') + poly([D, E, G], 'none', ORG, 1.2, 1, '4,3')
    for p_, n_, dx, dy in ((A, 'A', -8, -4), (B, 'B', 0, -6), (C, 'C', 8, -4), (D, 'D', -8, 12), (E, 'E', 0, 14), (F, 'F', 8, 12)):
        s += text((p_[0] + dx, p_[1] + dy), n_, 13, '#000', 'middle', 'bold')
    if st:
        s += text((G[0] + 10, G[1] - 4), 'G', 13, RED, 'start', 'bold')
    s += text(((A[0] + B[0]) / 2, A[1] - 5), '%g' % ab, 11, BLU, 'middle', 'bold') + text(((B[0] + C[0]) / 2, B[1] - 5), '%g' % bc, 11, BLU, 'middle', 'bold')
    s += text((A[0] - 4, (A[1] + D[1]) / 2), '%g' % ad, 11, BLU, 'end', 'bold')
    return svg(w, h, s, cls='fig angfig')


def dice(fn, cond, corner='大＼小'):
    """6×6 の表：中身 fn(i, j)、cond(i, j) が真のマスに赤○"""
    h = '<table class="grid" style="font-size:10pt;text-align:center"><tr><th>%s</th>%s</tr>' % (corner, ''.join('<th>%d</th>' % j for j in range(1, 7)))
    for i in range(1, 7):
        h += '<tr><th>%d</th>' % i
        for j in range(1, 7):
            v = fn(i, j)
            h += ('<td style="color:#c00000;font-weight:bold;outline:2px solid #c00000;outline-offset:-3px;border-radius:50%%">%s</td>' % v) if cond(i, j) else '<td>%s</td>' % v
        h += '</tr>'
    return h + '</table>'


# ---------- ひし形 ABCD（A 上・B 左・C 下・D 右）、AB 上の E で CB＝CE（2024 第1回 大問2⑶） ----------
def fig_rh(beta, st=0, labs=None, w=260, h=200):
    """labs: {'B': '76°', 'ADE': 'x', 'BCE': '?', 'CDE': '?'}。st1=二等辺 △CBE に色、2=二等辺 △CED にも色"""
    labs = labs or {}
    s_ = 120
    hb = math.radians(beta / 2)
    Bp = (25, h / 2)
    A_ = (Bp[0] + s_ * math.cos(hb), Bp[1] - s_ * math.sin(hb))
    C_ = (Bp[0] + s_ * math.cos(hb), Bp[1] + s_ * math.sin(hb))
    D_ = (Bp[0] + 2 * s_ * math.cos(hb), Bp[1])
    t = 2 * math.cos(math.radians(beta))
    E_ = (Bp[0] + t * (A_[0] - Bp[0]), Bp[1] + t * (A_[1] - Bp[1]))
    s = ''
    if st >= 1:
        s += poly([Bp, C_, E_], '#bbdefb', 'none', 0, 0.8)
    if st >= 2:
        s += poly([C_, E_, D_], '#ffe0b2', 'none', 0, 0.8)
    s += poly([A_, Bp, C_, D_], 'none', '#000', 1.6) + line(E_, C_) + line(E_, D_)
    if st >= 1:
        s += line(C_, Bp, BLU, 2.4) + line(C_, E_, BLU, 2.4)
    if st >= 2:
        s += line(C_, D_, BLU, 2.4)
    for p_, n_, dx, dy in ((A_, 'A', 0, -8), (Bp, 'B', -12, 5), (C_, 'C', 0, 18), (D_, 'D', 12, 5), (E_, 'E', -10, -4)):
        s += text((p_[0] + dx, p_[1] + dy), n_, 13, '#000', 'middle', 'bold')
    if 'B' in labs:
        s += angmark(Bp, E_, C_, 22, '#000', 1.4, label=labs['B'], lsize=12, at=(Bp[0] + 40, Bp[1] + 5))
    if 'BEC' in labs:
        s += angmark(E_, Bp, C_, 18, BLU, 1.4, fill='#bbdefb', label=labs['BEC'], lsize=12, lcolor=BLU, at=(E_[0] - 30, E_[1] - 16))
    if 'BCE' in labs:
        s += angmark(C_, Bp, E_, 26, RED, 1.6, fill='#ffcdd2', label=labs['BCE'], lsize=12, lcolor=RED, at=(C_[0] - 34, C_[1] - 28))
    if 'ECD' in labs:
        s += angmark(C_, E_, D_, 20, GRN, 1.4, fill='#c8e6c9', label=labs['ECD'], lsize=12, lcolor=GRN, at=(C_[0] + 26, C_[1] - 38))
    if 'CDE' in labs:
        s += angmark(D_, C_, E_, 30, ORG, 1.6, fill='#ffe0b2', label=labs['CDE'], lsize=12, lcolor=ORG, at=(D_[0] - 30, D_[1] + 30))
    if 'ADE' in labs:
        s += angmark(D_, E_, A_, 40, RED, 1.6, fill='#ffcdd2', label=labs['ADE'], lsize=12, lcolor=RED, at=(D_[0] - 34, D_[1] - 34))
    return svg(w + 20, h, s, cls='fig angfig')


# ---------- 円周を12等分する点 A〜L と、J の接線・直線 DX の交点 P（2024 第1回 大問4） ----------
def fig_12(X='L', st=0, w=260, h=250, shade=True, lab_r=None):
    """X＝直線 D→X（X は 'K','L','A'）。st1=O・半径・直角・∠PDJ、2=四角形 OJPX とおうぎ形"""
    names = 'ABCDEFGHIJKL'
    deg = {n_: 90 + 30 * i for i, n_ in enumerate(names)}
    xd = deg[X] % 360
    r = 70
    O = (95, h - 20 - r - (0 if X != 'A' else 0))
    # P の y（座標）： D(−r,0) から X へ、x＝r で
    Xc = (r * math.cos(math.radians(xd)), r * math.sin(math.radians(xd)))
    tP = 2 * r / (Xc[0] + r)
    Py = tP * Xc[1]
    top = Py + 15
    sc = min(1, (h - 30) / (top + r))
    r *= sc
    O = (25 + r, h - 26 - r)
    pt = lambda d: (O[0] + r * math.cos(math.radians(d)), O[1] - r * math.sin(math.radians(d)))
    D_, J_, Xp = pt(180), pt(0), pt(xd)
    P_ = (J_[0], O[1] - Py * sc)
    s = ''
    if shade:
        arc = [pt(xd * k / 40) for k in range(41)]
        s += poly([P_] + arc[::-1], '#cfd8dc' if st < 2 else '#fff59d', 'none', 0, 0.9)
    if st >= 2:
        s += poly([O, J_, P_, Xp], 'none', ORG, 1.4, 1, '4,3')
        s += poly([O] + [pt(xd * k / 40) for k in range(41)], '#bbdefb', 'none', 0, 0.7)
    s += circle(O, r)
    s += line(D_, J_, '#000', 1.2) + line(D_, P_) + line(J_, (J_[0], P_[1] - 12))
    s += rightmark(J_, D_, P_, 7)
    for n_ in names:
        p_ = pt(deg[n_])
        s += dot(p_, 2.2)
        q = (O[0] + (r + 11) * math.cos(math.radians(deg[n_])), O[1] - (r + 11) * math.sin(math.radians(deg[n_])) + 4)
        s += text(q, n_, 11, '#000', 'middle', 'bold')
    s += text((P_[0] + 10, P_[1] + 2), 'P', 13, '#000', 'middle', 'bold')
    if st >= 1:
        s += dot(O, 2.5) + text((O[0], O[1] + 13), 'O', 11, '#000', 'middle', 'bold')
        s += line(O, Xp, BLU, 1.6) + line(O, J_, BLU, 1.6)
        s += angmark(O, J_, Xp, 14, BLU, 1.2, label='%d°' % xd, lsize=11, lcolor=BLU, at=(O[0] + 22, O[1] - 10))
        s += angmark(D_, J_, P_, 30, RED, 1.6, fill='#ffcdd2', label='%g°' % (xd / 2), lsize=11, lcolor=RED, at=(D_[0] + 44, D_[1] - 8))
    if lab_r:
        s += text(((O[0] + J_[0]) / 2, O[1] + 13), lab_r, 11, BLU, 'middle', 'bold')
    return svg(w, h, s, cls='fig angfig')


# ---------- 円外の点 P から引いた2本の接線 PJ・PL（四角形 − おうぎ形） ----------
def fig_kite(deg, st=0, rlab='', w=230, h=200):
    r = 55
    th = math.radians(deg)
    L_ = (r * math.cos(th), r * math.sin(th))
    pd = r / math.cos(th / 2)
    Pv = (pd * math.cos(th / 2), pd * math.sin(th / 2))
    xs = [0, -r, Pv[0], r]
    ys = [-r, r, Pv[1]]
    sc = min((w - 40) / (max(xs) - min(xs)), (h - 40) / (max(ys) - min(ys)))
    O = (20 - min(xs) * sc, 22 + max(ys) * sc)
    T = lambda p: (O[0] + p[0] * sc, O[1] - p[1] * sc)
    J_, Lp, P_ = T((r, 0)), T(L_), T(Pv)
    arc = [T((r * math.cos(th * k / 40), r * math.sin(th * k / 40))) for k in range(41)]
    s = poly([P_] + arc[::-1], '#cfd8dc' if not st else '#fff59d', 'none', 0, 0.9)
    if st:
        s += poly([T((0, 0))] + arc, '#bbdefb', 'none', 0, 0.7)
        s += poly([T((0, 0)), J_, P_, Lp], 'none', ORG, 1.4, 1, '4,3')
    s += circle(T((0, 0)), r * sc) + line(P_, J_) + line(P_, Lp) + line(T((0, 0)), J_, '#000', 1.2) + line(T((0, 0)), Lp, '#000', 1.2)
    s += rightmark(J_, T((0, 0)), P_, 7) + rightmark(Lp, T((0, 0)), P_, 7)
    s += angmark(T((0, 0)), J_, Lp, 14, BLU, 1.2, label='%d°' % deg, lsize=11, lcolor=BLU, at=(O[0] + 24, O[1] - 12))
    s += dot(T((0, 0)), 2.5) + text((O[0] - 10, O[1] + 4), 'O', 12, '#000', 'middle', 'bold')
    for p_, n_, dx, dy in ((J_, 'J', 10, 12), (Lp, 'L', -8, -6), (P_, 'P', 10, -4)):
        s += text((p_[0] + dx, p_[1] + dy), n_, 13, '#000', 'middle', 'bold')
    if rlab:
        s += text(((O[0] + J_[0]) / 2, O[1] + 13), rlab, 11, BLU, 'middle', 'bold')
    return svg(w, h, s, cls='fig angfig')


# ---------- 直角三角形 PDJ（∠J＝90°）を斜辺 PD のまわりに1回転 ----------
def fig_rot(pj, dj, st=0, labs=('', '', ''), w=240, h=170):
    """labs=(DJ, PJ, PD) の長さの文字。st1=J から PD への垂線 JH と、反対側の J′（2つの円すい）"""
    pd = math.hypot(dj, pj)
    ux, uy = dj / pd, pj / pd
    dh = dj * dj / pd
    Hu = (ux * dh, uy * dh)
    J2u = (2 * Hu[0] - dj, 2 * Hu[1])
    pts = [(0, 0), (dj, 0), (dj, pj)] + ([J2u] if st else [])
    mnx, mxx = min(p[0] for p in pts), max(p[0] for p in pts)
    mny, mxy = min(p[1] for p in pts), max(p[1] for p in pts)
    sc = min((w - 60) / (mxx - mnx), (h - 40) / (mxy - mny))
    T = lambda p: (30 + (p[0] - mnx) * sc, h - 20 - (p[1] - mny) * sc)
    D_, J_, P_, H_ = T((0, 0)), T((dj, 0)), T((dj, pj)), T(Hu)
    vx, vy = ux, -uy
    s = ''
    if st:
        J2 = T(J2u)
        s += poly([D_, J_, P_, J2], '#e3f2fd', BLU, 1.2, 1, '4,3')
        s += line(J_, J2, RED, 2) + dot(H_, 2.5, RED) + text((H_[0] - 12, H_[1] - 4), 'H', 12, RED, 'middle', 'bold')
        s += text((J2[0] - 4, J2[1] - 6), "J′", 12, BLU, 'middle', 'bold')
    s += poly([D_, J_, P_], '#fff3e0', '#000', 1.6) + rightmark(J_, D_, P_, 7)
    s += line(D_, (D_[0] - 18 * vx, D_[1] - 18 * vy), '#888', 1, '3,3') + line(P_, (P_[0] + 18 * vx, P_[1] + 18 * vy), '#888', 1, '3,3')
    for p_, n_, dx, dy in ((D_, 'D', -10, 4), (J_, 'J', 10, 6), (P_, 'P', 12, 4)):
        s += text((p_[0] + dx, p_[1] + dy), n_, 13, '#000', 'middle', 'bold')
    if labs[0]:
        s += text(((D_[0] + J_[0]) / 2, D_[1] + 14), labs[0], 11, BLU, 'middle', 'bold')
    if labs[1]:
        s += text((J_[0] + 6, (J_[1] + P_[1]) / 2), labs[1], 11, BLU, 'start', 'bold')
    if labs[2]:
        s += text(((D_[0] + P_[0]) / 2 + 10, (D_[1] + P_[1]) / 2 + 14), labs[2], 11, BLU, 'middle', 'bold')
    return svg(w, h, s, cls='fig angfig')


def below(fig, w=34):
    """答えの下にまん中寄せで図を置く（式と重ならない）"""
    return '<div style="width:%dmm;margin:1mm auto 0">%s</div>' % (w, fig)


# ---------- 円 O と6点 A〜F（AD・BE は直径、CF ⊥ AD、弧AB＝弧EF）2024 第2回 大問2⑷ ----------
def fig_6pt(th, st=0, labs=None, w=250, h=240):
    """labs: {'CFD': '36°', 'x': 'x', 'ADF': ..., 'AOF': ...}。st1=CF と AD の交点 G の直角、2=OF と中心角"""
    labs = labs or {}
    a0 = 45
    dg = {'A': a0, 'D': a0 + 180, 'C': a0 + 180 - 2 * th}
    dg['F'] = 2 * a0 - dg['C']
    dg['B'] = a0 + th
    dg['E'] = dg['B'] + 180
    P = {k: cpt(v) for k, v in dg.items()}
    s = circle(CC, CR)
    for p_, q in (('A', 'D'), ('B', 'E'), ('C', 'F'), ('D', 'F'), ('C', 'A')):
        s += line(P[p_], P[q])
    s += dot(CC, 2.5) + text((CC[0] - 12, CC[1] + 4), 'O', 12, '#000', 'middle', 'bold')
    for k in 'ABCDEF':
        s += lab_(P[k], k)
    # G
    x1, y1 = P['A']; x2, y2 = P['D']; x3, y3 = P['C']; x4, y4 = P['F']
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / d
    G = (x1 + t * (x2 - x1), y1 + t * (y2 - y1))
    s += rightmark(G, P['D'], P['F'], 7, RED if st else '#000')
    if st:
        s += text((G[0] - 4, G[1] + 16), 'G', 12, RED, 'middle', 'bold')
    if st >= 2:
        s += line(CC, P['F'], BLU, 2)
    if 'CFD' in labs:
        s += angmark(P['F'], P['C'], P['D'], 30, '#000', 1.4, label=labs['CFD'], lsize=12, at=(P['F'][0] - 34, P['F'][1] + 14))
    if 'x' in labs:
        s += angmark(CC, P['A'], P['B'], 16, RED, 1.6, fill='#ffcdd2', label=labs['x'], lsize=12, lcolor=RED, at=(CC[0] + 16, CC[1] - 44))
    if 'EOF' in labs:
        s += angmark(CC, P['E'], P['F'], 16, RED, 1.6, fill='#ffcdd2', label=labs['EOF'], lsize=12, lcolor=RED, at=(CC[0] + 22, CC[1] + 48))
    if 'ADF' in labs:
        s += angmark(P['D'], P['A'], P['F'], 34, GRN, 1.6, fill='#c8e6c9', label=labs['ADF'], lsize=12, lcolor=GRN, at=(P['D'][0] + 48, P['D'][1] + 18))
    if 'AOF' in labs:
        s += angmark(CC, P['F'], P['A'], 22, BLU, 1.6, fill='#bbdefb', label=labs['AOF'], lsize=12, lcolor=BLU, at=(CC[0] + 50, CC[1] + 6))
    return svg(275, 255, s, cls='fig angfig')


# ---------- 正四角すい O−ABCD（P＝AB の中点、Q＝BC の中点、R＝OP の中点）2024 第2回 大問4 ----------
def fig_sqpyr(st=0, w=230, h=220, lab=True, R_=True):
    """st1=底面の PQ と △PBQ、2=高さ OH と △OAH、3=四面体 R−PBQ と R の高さ"""
    s3 = 1.0
    def P3(x_, y_, z):
        return (30 + (x_ + 0.55 * y_) * 28 * s3, h - 26 - (z + 0.42 * y_) * 28 * s3)
    sd, ht = 4, 5
    A3, B3, C3, D3 = (0, 0, 0), (sd, 0, 0), (sd, sd, 0), (0, sd, 0)
    O3 = (sd / 2, sd / 2, ht)
    H3 = (sd / 2, sd / 2, 0)
    P3_, Q3 = (sd / 2, 0, 0), (sd, sd / 2, 0)
    R3 = ((O3[0] + P3_[0]) / 2, (O3[1] + P3_[1]) / 2, ht / 2)
    S3 = ((H3[0] + P3_[0]) / 2, (H3[1] + P3_[1]) / 2, 0)
    A, B, C, D, O, H, P, Q, R, S = [P3(*v) for v in (A3, B3, C3, D3, O3, H3, P3_, Q3, R3, S3)]
    s = ''
    if st == 1:
        s += poly([P, B, Q], '#fff59d', 'none', 0, 0.9)
    if st == 2:
        s += poly([O, A, H], '#bbdefb', 'none', 0, 0.8)
    if st == 3:
        s += poly([P, B, Q], '#fff59d', 'none', 0, 0.9) + poly([R, P, Q], '#ffe0b2', 'none', 0, 0.6) + poly([R, B, Q], '#ffcc80', 'none', 0, 0.5)
    for p_, q in ((O, A), (O, B), (O, C), (A, B), (B, C)):
        s += line(p_, q)
    for p_, q in ((O, D), (A, D), (D, C)):
        s += line(p_, q, '#000', 1.2, '4,3')
    s += line(O, P, '#000', 1.2)
    s += line(P, Q, RED if st == 1 else '#000', 2.2 if st == 1 else 1.2, None if st == 1 else '4,3')
    if st == 2:
        s += line(O, H, RED, 2) + line(A, H, BLU, 2) + rightmark(H, A, O, 6, RED) + dot(H, 2.5)
        s += text((H[0] + 10, H[1] + 4), 'H', 12, '#000', 'middle', 'bold')
    if st == 3:
        s += line(R, B, RED, 1.6) + line(R, Q, RED, 1.6) + line(R, P, RED, 1.6) + line(R, S, BLU, 1.8, '3,2') + dot(S, 2.2, BLU)
        s += line(O, H, '#888', 1, '3,2')
    if R_:
        s += dot(R, 2.5) + text((R[0] - 10, R[1]), 'R', 12, '#000', 'middle', 'bold')
    if lab:
        for p_, n_, dx, dy in ((O, 'O', 0, -6), (A, 'A', -10, 6), (B, 'B', 10, 6), (C, 'C', 10, 0), (D, 'D', -10, -2), (P, 'P', 0, 15), (Q, 'Q', 11, 6)):
            s += text((p_[0] + dx, p_[1] + dy), n_, 12, '#000', 'middle', 'bold')
    return svg(w, h, s, cls='fig angfig')


# ---------- 円 O と5点（BE は直径、AC と BD の交点 F）2023 第1回 大問2⑷ ----------
def fig_5pt(alpha, thc, thd, st=0, labs=None):
    """labs: {'AFB','DCF','x','BDC','FDC','BAC'}。st1=A と B を結ぶ、2=直角 ∠BAE"""
    labs = labs or {}
    P = {'A': cpt(alpha), 'B': cpt(180), 'E': cpt(0), 'C': cpt(-thc), 'D': cpt(-thd)}
    s = circle(CC, CR)
    for p_, q in (('B', 'E'), ('A', 'C'), ('B', 'D'), ('A', 'E'), ('C', 'D')):
        s += line(P[p_], P[q])
    x1, y1 = P['A']; x2, y2 = P['C']; x3, y3 = P['B']; x4, y4 = P['D']
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / d
    F = (x1 + t * (x2 - x1), y1 + t * (y2 - y1))
    if st >= 1:
        s += line(P['A'], P['B'], BLU, 1.8)
    if st >= 2:
        s += rightmark(P['A'], P['B'], P['E'], 8, GRN)
    s += dot(CC, 2.5) + text((CC[0], CC[1] + 14), 'O', 12, '#000', 'middle', 'bold')
    for k in 'ABCDE':
        s += lab_(P[k], k)
    s += text((F[0] - 2, F[1] - 8), 'F', 12, '#000', 'middle', 'bold')
    if 'AFB' in labs:
        s += angmark(F, P['A'], P['B'], 16, '#000', 1.4, label=labs['AFB'], lsize=12, at=(F[0] - 66, F[1] - 36))
    if 'DCF' in labs:
        s += angmark(P['C'], P['D'], P['A'], 26, '#000', 1.4, label=labs['DCF'], lsize=12, at=(P['C'][0] + 30, P['C'][1] - 34))
    if 'x' in labs:
        s += angmark(P['A'], P['C'], P['E'], 26, RED, 1.6, fill='#ffcdd2', label=labs['x'], lsize=12, lcolor=RED, at=(P['A'][0] + 36, P['A'][1] + 30))
    if 'BDC' in labs:
        s += angmark(P['D'], P['B'], P['C'], 24, ORG, 1.6, fill='#ffe0b2', label=labs['BDC'], lsize=12, lcolor=ORG, at=(P['D'][0] + 26, P['D'][1] + 26))
    if 'BAC' in labs:
        s += angmark(P['A'], P['B'], P['C'], 22, BLU, 1.6, fill='#bbdefb', label=labs['BAC'], lsize=12, lcolor=BLU, at=(P['A'][0] - 40, P['A'][1] + 22))
    return svg(275, 255, s, cls='fig angfig')


def fig_bags(a_, b_, w=230, h=110):
    """袋A・袋B の玉"""
    s = ''
    for k, (nm, rng, x0) in enumerate((('A', a_, 10), ('B', b_, 125))):
        s += '<path d="M%d,30 Q%d,22 %d,30 L%d,100 Q%d,108 %d,100 Z" fill="#fff8e1" stroke="#000" stroke-width="1.4"/>' % (x0, x0 + 47, x0 + 95, x0 + 95, x0 + 47, x0)
        s += text((x0 + 47, 18), '袋' + nm, 12, '#000', 'middle', 'bold')
        for i, v in enumerate(rng):
            cx = x0 + 18 + (i % 3) * 29
            cy = 50 + (i // 3) * 30
            s += circle((cx, cy), 12, '#1f4e79', 1.2, '#e3f2fd') + text((cx, cy + 4), str(v), 11, '#000', 'middle', 'bold')
    return svg(w, h, s, cls='fig angfig')


# ---------- 直角三角形 ABC ＋ おうぎ形 BCD（中心 B、半径 BC）を直線 AD で1回転 ----------
def fig_cone_hemi(ab, bc, st=0, labs=('', ''), w=200, h=220):
    """st0=平面の図、st1=回転してできる立体（円すい＋半球）"""
    sc = min((h - 30) / (ab + bc), (w - 60) / (bc * (2 if st else 1)))
    Bp = (w / 2 if st else 40, 15 + ab * sc)
    A_ = (Bp[0], 15)
    C_ = (Bp[0] + bc * sc, Bp[1])
    D_ = (Bp[0], Bp[1] + bc * sc)
    r = bc * sc
    s = ''
    if not st:
        s += poly([A_, Bp, C_], '#e3f2fd', '#000', 1.6)
        arc = [(Bp[0] + r * math.cos(math.radians(-a)), Bp[1] - r * math.sin(math.radians(-a))) for a in range(0, 91, 3)]
        s += poly([Bp] + arc, '#fff3e0', '#000', 1.6) + rightmark(Bp, A_, C_, 7)
        s += line(A_, (A_[0], A_[1] - 8), '#888', 1, '4,3') + line(D_, (D_[0], D_[1] + 8), '#888', 1, '4,3')
        for p_, n_, dx, dy in ((A_, 'A', -10, 4), (Bp, 'B', -10, 4), (C_, 'C', 10, 4), (D_, 'D', -10, 4)):
            s += text((p_[0] + dx, p_[1] + dy), n_, 12, '#000', 'middle', 'bold')
        if labs[0]:
            s += text((A_[0] - 6, (A_[1] + Bp[1]) / 2), labs[0], 11, BLU, 'end', 'bold')
        if labs[1]:
            s += text(((Bp[0] + C_[0]) / 2, Bp[1] - 5), labs[1], 11, BLU, 'middle', 'bold')
    else:
        L_ = (Bp[0] - r, Bp[1])
        s += '<path d="M%.1f,%.1f A%.1f,%.1f 0 0 0 %.1f,%.1f" fill="#fff3e0" stroke="#000" stroke-width="1.6"/>' % (L_[0], L_[1], r, r, C_[0], C_[1])
        s += poly([A_, L_, C_], '#e3f2fd', '#000', 1.6)
        s += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="none" stroke="#000" stroke-width="1.4"/>' % (Bp[0], Bp[1], r, r * 0.28)
        s += line(A_, D_, '#888', 1, '4,3') + line(Bp, C_, RED, 1.6)
        s += text((A_[0] + 8, A_[1] + 4), 'A', 12, '#000', 'start', 'bold')
        s += text(((A_[0] + C_[0]) / 2 + 12, (A_[1] + C_[1]) / 2), '母線', 11, RED, 'start', 'bold')
        s += text((Bp[0], D_[1] - r * 0.45), '半球', 11, ORG, 'middle', 'bold') + text((Bp[0], (A_[1] + Bp[1]) / 2 + 22), '円すい', 11, BLU, 'middle', 'bold')
    return svg(w, h, s, cls='fig angfig')
