# 作図の答え（コンパスの弧・線）を描く部品。座標は画面（y 下向き）
import math
from g import line, T, dot, RED, INK

def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def mul(a, k): return (a[0] * k, a[1] * k)
def norm(a): L = math.hypot(*a); return (a[0] / L, a[1] / L)
def dist(a, b): return math.hypot(a[0] - b[0], a[1] - b[1])

def arc(c, r, center_ang, span=22, col=RED, w=1.2):
    """中心 c、半径 r、角 center_ang（画面の度）のまわり ±span の弧"""
    pts = []
    for k in range(13):
        a = math.radians(center_ang - span + 2 * span * k / 12)
        pts.append(f"{c[0] + r * math.cos(a):.1f},{c[1] + r * math.sin(a):.1f}")
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="{w}"/>'

def ang(c, p): return math.degrees(math.atan2(p[1] - c[1], p[0] - c[0]))

def cc(c1, r1, c2, r2):
    """2円の交点"""
    d = dist(c1, c2); a = (r1 * r1 - r2 * r2 + d * d) / (2 * d); h = math.sqrt(max(r1 * r1 - a * a, 0))
    u = norm(sub(c2, c1)); m = add(c1, mul(u, a)); v = (-u[1], u[0])
    return add(m, mul(v, h)), add(m, mul(v, -h))

def ext(p, q, k1=0.25, k2=0.25):
    d = sub(q, p); return add(p, mul(d, -k1)), add(q, mul(d, k2))

def mark_arcs(c, r, p, span=18):
    return arc(c, r, ang(c, p), span)

def perp_bis(a, b, rr=0.72, k=0.35, col=RED):
    """線分 ab の垂直二等分線。返り値 (svg, 交点1, 交点2)"""
    r = dist(a, b) * rr
    i1, i2 = cc(a, r, b, r)
    s = mark_arcs(a, r, i1) + mark_arcs(a, r, i2) + mark_arcs(b, r, i1) + mark_arcs(b, r, i2)
    p, q = ext(i1, i2, k, k)
    s += line(p, q, col, 1.6)
    return s, i1, i2

def bisector(o, pa, pb, r=40, r2=None, length=1.0, col=RED):
    """∠(pa)O(pb) の二等分線。返り値 (svg, 方向の点 g)"""
    e = add(o, mul(norm(sub(pa, o)), r)); f = add(o, mul(norm(sub(pb, o)), r))
    r2 = r2 or r * 0.9
    g1, g2 = cc(e, r2, f, r2)
    g = g1 if dist(g1, o) > dist(g2, o) else g2
    s = arc(o, r, (ang(o, e) + ang(o, f)) / 2 if abs(ang(o, e) - ang(o, f)) < 180 else (ang(o, e) + ang(o, f)) / 2 + 180,
            abs(((ang(o, e) - ang(o, f) + 180) % 360) - 180) / 2 + 8)
    s += mark_arcs(e, r2, g) + mark_arcs(f, r2, g)
    end = add(o, mul(norm(sub(g, o)), length))
    s += line(o, end, col, 1.6)
    return s, g

def perp_at(p, d, r=28, r2=None, length=60, side=1, col=RED, both=False):
    """直線（向き d）上の点 p で垂線。side=1/-1 で上下"""
    u = norm(d); e = add(p, mul(u, r)); f = add(p, mul(u, -r))
    r2 = r2 or r * 1.5
    g1, g2 = cc(e, r2, f, r2)
    nrm = (-u[1] * side, u[0] * side)
    g = g1 if (g1[0] - p[0]) * nrm[0] + (g1[1] - p[1]) * nrm[1] > 0 else g2
    s = arc(p, r, ang(p, e), 14) + arc(p, r, ang(p, f), 14) + mark_arcs(e, r2, g) + mark_arcs(f, r2, g)
    end = add(p, mul(norm(sub(g, p)), length))
    start = add(p, mul(norm(sub(g, p)), -length)) if both else p
    s += line(start, end, col, 1.6)
    return s, g

def perp_from(a, b, c, r=None, col=RED, k=0.3):
    """点 a から直線 bc への垂線。返り値 (svg, 足 h)"""
    u = norm(sub(c, b))
    t = (a[0] - b[0]) * u[0] + (a[1] - b[1]) * u[1]
    h = add(b, mul(u, t)); dd = dist(a, h)
    r = r or dd * 1.35
    w = math.sqrt(r * r - dd * dd)
    e, f = add(h, mul(u, -w)), add(h, mul(u, w))
    r2 = r
    g1, g2 = cc(e, r2, f, r2)
    g = g1 if dist(g1, a) > dist(g2, a) else g2
    s = mark_arcs(a, r, e, 10) + mark_arcs(a, r, f, 10) + mark_arcs(e, r2, g) + mark_arcs(f, r2, g)
    s += line(a, add(h, mul(sub(h, a), 0.35)), col, 1.6)
    return s, h

def clip_line_poly(p, q, poly):
    """直線 pq と凸多角形の交点（2つ）"""
    out = []
    n = len(poly)
    d = sub(q, p)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]; e = sub(b, a)
        den = d[0] * e[1] - d[1] * e[0]
        if abs(den) < 1e-9: continue
        t = ((a[0] - p[0]) * e[1] - (a[1] - p[1]) * e[0]) / den
        s = ((a[0] - p[0]) * d[1] - (a[1] - p[1]) * d[0]) / den
        if -1e-6 <= s <= 1 + 1e-6: out.append(add(p, mul(d, t)))
    out.sort(key=lambda z: (z[0], z[1]))
    return out[0], out[-1]

def inter(p1, p2, p3, p4):
    d1, d2 = sub(p2, p1), sub(p4, p3)
    den = d1[0] * d2[1] - d1[1] * d2[0]
    t = ((p3[0] - p1[0]) * d2[1] - (p3[1] - p1[1]) * d2[0]) / den
    return add(p1, mul(d1, t))
