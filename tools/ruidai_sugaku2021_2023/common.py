# -*- coding: utf-8 -*-
"""2021〜2023 公立入試 数学 類題プリント（大問別）の共通部品。
2026 の類題プリント（../ruidai_sugaku2026）と同じ形・見た目：
  A 型の確認（1つの型につき2問）→ A の答えと解説 → B 本番と同じ形の類題 → B の答えと解説
割り算は分数の形で書く（先生の指示）。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('../nyushi_sugaku_2021_2023', '../ruidai_sugaku2026', '../nyushi_sugaku2026_r4', '../nyushi_sugaku_2024_2025'):
    p = os.path.abspath(os.path.join(HERE, d))
    if p not in sys.path:
        sys.path.insert(0, p)
from figs import *          # noqa  （rd・lib の部品もここから）
import rd                   # noqa

NO = ['⑴', '⑵', '⑶', '⑷', '⑸', '⑹', '⑺', '⑻', '⑼', '⑽', '⑾', '⑿', '⒀', '⒁', '⒂', '⒃']


def fr(a, b):
    return r'\dfrac{%s}{%s}' % (a, b)


def AQ(A):
    return {'%s-%d' % (no, i + 1): c[0] for no, _, cs in A for i, c in enumerate(cs)}


def bk(U, no, ttl, q, ans, *parts, fig='', fw=55, kt=None):
    """B の答え1問分：見出し・問題（再掲）・答え・型、そのあとステップを1つずつ"""
    first_ = [wrap(head(ttl[0], U + no, ttl[1]), mondai(q, fig, fw) if fig else mondai(q), answer(ans), kata(kt) if kt else '')]
    return first_ + [wrap(p) for p in parts]


def page(T, sub, A, a_answers, B, b_answers, bsec, figs_after=None):
    """blocks を組み立てる。B = [(問題, 解く場所mm, 図, 図幅)]"""
    o = [wrap(title(T, sub)), sec('a', 'A　型の確認', '1つの型につき2問。解けたら次のページで答え合わせ')]
    for no, name, cs in A:
        o.append(kgroup(no, name, cs))
    o += [BRK, wrap(sec('ans', 'A の答えと解説', '○△×に印をつけよう。×の型は「くわしい解説」で同じ番号の問題を読もう'))]
    o += a_answers
    o += [BRK, wrap(sec('b', 'B　本番と同じ形の類題', bsec))]
    for i, b in enumerate(B):
        q, h = b[0], b[1]
        fig = b[2] if len(b) > 2 else ''
        fw = b[3] if len(b) > 3 else 55
        no = b[4] if len(b) > 4 else NO[i]
        if fig and fw >= 90:
            o.append(bq(no, q, h) + '<div style="width:%dmm;margin:1mm auto">%s</div>' % (fw, fig))
        else:
            o.append(bq(no, q, h, fig, fw or 55))
    o += [BRK, wrap(sec('ans', 'B の答えと解説'))]
    o += b_answers
    return o


# ---------- よく使う図 ----------
def fig_sector(deg, rl='', seg=True, stage=0, R=150):
    """おうぎ形 OAB（中心角 deg）。seg=True で弦 AB と弓形のかげ。stage1 で三角形 OAB に色"""
    O = (30, 175)
    A = (O[0] + R, O[1])
    B = cp(O[0], O[1], R, deg)
    a1, a2 = 0, deg
    path = 'M %.1f %.1f A %d %d 0 0 0 %.1f %.1f' % (A[0], A[1], R, R, B[0], B[1])
    s = ''
    if seg:
        s += '<path d="%s Z" fill="#cfd8dc" stroke="none"/>' % path
    if stage:
        s += poly([O, A, B], '#fff59d', ORG, 2)
    s += '<path d="%s" fill="none" stroke="#000" stroke-width="1.8"/>' % path
    s += line(O, A) + line(O, B)
    if seg:
        s += line(A, B)
    s += angmark(O, A, B, 26, '#000', 1.4, label='%d°' % deg, lsize=14, at=(O[0] + 40, O[1] - 10))
    s += text((O[0] - 10, O[1] + 16), 'O') + text((A[0] + 10, A[1] + 14), 'A') + text((B[0] + 2, B[1] - 8), 'B')
    if rl:
        s += text(((O[0] + A[0]) / 2, O[1] + 18), rl, 14, BLU, 'middle', 'bold')
    return svg(210, 200, s)


def fig_circ_p(a1, a2, stage=0):
    """円周上の A, B, C, D。直線 AD と BC の交点 P（2025 学力⑽ の形）。∠CAD＝a1、∠ADB＝a2、x＝a2−a1"""
    import y25z, kit
    A, B, C, D, P = y25z.A10, y25z.B10, y25z.C10, y25z.D10, y25z.P10
    c, r = y25z._c, y25z._r
    s = ''
    if stage == 2:
        s += poly([D, B, P], '#fff3c4', 'none', 0, 0.9)
    s += circle(c, r)
    if stage >= 1:
        s += arcpath(c, r, 331, 375, RED, 4.5)
    s += line(A, P) + line(B, P) + line(A, C) + line(B, D)
    s += angmark(A, C, D, 30, BLU, 1.6, fill='#90caf9' if stage >= 1 else 'none', label='%d°' % a1, lsize=16, lcolor=BLU, at=(205, 18))
    s += angmark(D, A, B, 22, GRN if stage == 2 else '#000', 1.6, fill='#a5d6a7' if stage == 2 else 'none', label='%d°' % a2, lsize=16, lcolor=GRN if stage == 2 else '#000', at=(300, 60))
    if stage >= 1:
        s += angmark(B, C, D, 46, BLU, 1.8, fill='#90caf9', label='① %d°' % a1, lsize=14, lcolor=BLU, at=(70, 268))
    if stage == 2:
        s += angmark(P, B, D, 44, RED, 2, fill='#ef9a9a', label='② x＝%d°' % (a2 - a1), lsize=14, lcolor=RED, at=(330, 240))
    else:
        s += angmark(P, B, D, 44, '#000', 1.4, label='x', lsize=17, at=(330, 230))
    s += dot(c, 3) + kit.L(c, 'O', -12, 4)
    s += kit.L(A, 'A', -6, -12) + kit.L(B, 'B', -12, 6) + kit.L(C, 'C', 4, 14) + kit.L(D, 'D', 12, -8) + kit.L(P, 'P', 12, 4)
    return svg(400, 290, s, cls='fig angfig')


def table(head_, rows, cls='grid', style='font-size:10.5pt'):
    h = '<table class="%s" style="%s"><tr>%s</tr>' % (cls, style, ''.join('<th>%s</th>' % x for x in head_))
    for r in rows:
        h += '<tr>%s</tr>' % ''.join('<td>%s</td>' % x for x in r)
    return h + '</table>'


def fig_pyr():
    import y25z
    return y25z.fig12(0)


def fig_par(a, xr, yr, pts=(), segs=(), polys=(), lines=(), w=300, h=280, curve=True, extra_curves=()):
    """座標平面と y＝a x²。xr=(xmin,xmax), yr=(ymin,ymax)。
    pts: [(x, y, 名前, dx, dy)]、segs: [((x1,y1),(x2,y2),色,太さ)]、polys: [([(x,y)...], 塗り)]、lines: 直線 [(m, b, 色, 名前)]"""
    x0, x1 = 30, w - 20
    y0, y1 = h - 25, 15
    sx = (x1 - x0) / (xr[1] - xr[0])
    sy = (y0 - y1) / (yr[1] - yr[0])

    def P(x, y):
        return (x0 + (x - xr[0]) * sx, y0 - (y - yr[0]) * sy)
    s = ''
    for pp, fill in polys:
        s += poly([P(*q) for q in pp], fill, 'none', 0, 0.85)
    s += line(P(xr[0], 0), P(xr[1], 0), '#000', 1.2) + line(P(0, yr[0]), P(0, yr[1]), '#000', 1.2)
    s += text((P(xr[1], 0)[0] - 4, P(xr[1], 0)[1] - 6), 'x', 13) + text((P(0, yr[1])[0] + 10, P(0, yr[1])[1] + 8), 'y', 13)
    s += text((P(0, 0)[0] - 9, P(0, 0)[1] + 15), 'O', 13)
    for aa in ([a] if curve else []) + list(extra_curves):
        q = []
        n = 120
        for i in range(n + 1):
            x = xr[0] + (xr[1] - xr[0]) * i / n
            y = aa * x * x
            if yr[0] - 1 <= y <= yr[1]:
                q.append(P(x, y))
        s += pline(q, '#000', 1.8)
    for m_, b_, col, nm in lines:
        xa, xb = xr[0], xr[1]
        if m_:
            xa = max(xa, (yr[0] - b_) / m_ if m_ > 0 else (yr[1] - b_) / m_)
            xb = min(xb, (yr[1] - b_) / m_ if m_ > 0 else (yr[0] - b_) / m_)
        s += line(P(xa, m_ * xa + b_), P(xb, m_ * xb + b_), col, 1.8)
        if nm:
            q = P(xb, m_ * xb + b_)
            s += text((q[0] + 6, q[1] + 4), nm, 13, col, 'start')
    for p, q, col, wd in segs:
        s += line(P(*p), P(*q), col, wd)
    for x, y, nm, dx, dy in pts:
        q = P(x, y)
        s += dot(q, 3.5) + text((q[0] + dx, q[1] + dy), nm, 13)
    return svg(w, h, s)
