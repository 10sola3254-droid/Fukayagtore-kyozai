# 図の部品（2026-12 中1図形の演習教材で追加）。寸法線つき。
import math
INK = "#111"; RED = "#C00000"; BLUE = "#1F4E79"; FILL = "#DCEBF8"; RFILL = "#FBDADA"

MINW, MINH = 258, 268   # 2in1 でも読める大きさ（relayout.py の TARGET 190pt×200pt 以上）
def svg(w, h, body, scale=1.0, small=False):
    if not small:
        scale = max(scale, min(MINW / w, MINH / h))
    return (f'<svg width="{w*scale:.0f}" height="{h*scale:.0f}" style="width:{w*scale:.0f}px;height:{h*scale:.0f}px" '
            f'viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" font-family="BIZ UDPGothic">{body}</svg>')

def T(x, y, s, size=12, c=INK, a="middle", b=True, bg=False):
    r = ""
    if bg:
        wd = len(str(s)) * size * 0.62 + 4
        r = f'<rect x="{x - wd/2:.1f}" y="{y - size*0.85:.1f}" width="{wd:.1f}" height="{size*1.1:.1f}" fill="#fff"/>'
    return r + f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{c}" text-anchor="{a}"{" font-weight=\"bold\"" if b else ""}>{s}</text>'

def line(p, q, c=INK, w=1.6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{c}" stroke-width="{w}"{d}/>'

def poly(pts, fill="none", c=INK, w=1.6, dash=None, op=1):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    s = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{s}" fill="{fill}" fill-opacity="{op}" stroke="{c}" stroke-width="{w}"{d}/>'

def path(d, fill="none", c=INK, w=1.6, dash=None):
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{ds}/>'

def dot(p, c=INK, r=2.6):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{c}"/>'

def circle(p, r, fill="none", c=INK, w=1.6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r:.1f}" fill="{fill}" stroke="{c}" stroke-width="{w}"{d}/>'

def dim(p, q, label, off=14, c=BLUE, size=11):
    """寸法線：辺 p-q の外側に平行な点線（両はしに短い線）、まん中に長さ。off は左側(+)/右側(-)へのずらし"""
    dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    a = (p[0] + nx * off, p[1] + ny * off); b = (q[0] + nx * off, q[1] + ny * off)
    tk = 4
    s = line(a, b, c, 1.1, "3 2")
    for e in (a, b):
        s += line((e[0] - nx * tk, e[1] - ny * tk), (e[0] + nx * tk, e[1] + ny * tk), c, 1.2)
    m = ((a[0] + b[0]) / 2 + nx * 2, (a[1] + b[1]) / 2 + ny * 2 + size * 0.35)
    return s + T(m[0], m[1], label, size, c, bg=True)

def right_mark(v, p, q, s=8, c=INK):
    """角 p-v-q が直角の印"""
    def u(a):
        dx, dy = a[0] - v[0], a[1] - v[1]; L = math.hypot(dx, dy); return dx / L, dy / L
    a, b = u(p), u(q)
    p1 = (v[0] + a[0] * s, v[1] + a[1] * s); p2 = (p1[0] + b[0] * s, p1[1] + b[1] * s); p3 = (v[0] + b[0] * s, v[1] + b[1] * s)
    return f'<polyline points="{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" fill="none" stroke="{c}" stroke-width="1.1"/>'

def arcpath(cx, cy, r, a1, a2, c=INK, w=1.6, dash=None, fill="none", sector=False):
    """角度は数学の向き（反時計回り、度）。画面では y を下向きに変換"""
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1))
    x2, y2 = cx + r * math.cos(math.radians(a2)), cy - r * math.sin(math.radians(a2))
    large = 1 if (a2 - a1) % 360 > 180 else 0
    d = f"M{x1:.1f},{y1:.1f} A{r:.1f},{r:.1f} 0 {large},0 {x2:.1f},{y2:.1f}"
    if sector: d = f"M{cx:.1f},{cy:.1f} L{x1:.1f},{y1:.1f} A{r:.1f},{r:.1f} 0 {large},0 {x2:.1f},{y2:.1f} Z"
    return path(d, fill, c, w, dash)

def angle_arc(v, a1, a2, r=14, c=RED, label=None, size=10):
    s = arcpath(v[0], v[1], r, a1, a2, c, 1.3)
    if label:
        m = math.radians((a1 + a2) / 2)
        s += T(v[0] + (r + 10) * math.cos(m), v[1] - (r + 10) * math.sin(m) + 4, label, size, c)
    return s

def pt(cx, cy, r, ang):
    return (cx + r * math.cos(math.radians(ang)), cy - r * math.sin(math.radians(ang)))

# ── 方眼 ──
class Grid:
    def __init__(self, cols, rows, s=20, pad=14):
        self.cols, self.rows, self.s, self.pad = cols, rows, s, pad
        self.W = cols * s + 2 * pad; self.H = rows * s + 2 * pad
    def P(self, x, y):  # 方眼の座標（左下が 0,0、上が +）
        return (self.pad + x * self.s, self.pad + (self.rows - y) * self.s)
    def base(self):
        s = ""
        for i in range(self.cols + 1):
            s += line(self.P(i, 0), self.P(i, self.rows), "#B8C7D6", 0.8)
        for j in range(self.rows + 1):
            s += line(self.P(0, j), self.P(self.cols, j), "#B8C7D6", 0.8)
        return s
    def tri(self, pts, names, c=INK, fill=FILL, w=1.8, off=None):
        P = [self.P(*p) for p in pts]
        s = poly(P, fill, c, w)
        cx = sum(p[0] for p in P) / len(P); cy = sum(p[1] for p in P) / len(P)
        for p, n in zip(P, names):
            dx, dy = p[0] - cx, p[1] - cy; L = math.hypot(dx, dy) or 1
            s += dot(p, c) + T(p[0] + dx / L * 11, p[1] + dy / L * 11 + 4, n, 12, c)
        return s
    def arrow(self, a, b, c=INK):
        p, q = self.P(*a), self.P(*b)
        return (f'<defs><marker id="ah{id(self)}" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="{c}"/></marker></defs>'
                f'<line x1="{p[0]}" y1="{p[1]}" x2="{q[0]}" y2="{q[1]}" stroke="{c}" stroke-width="2" marker-end="url(#ah{id(self)})"/>')
    def svg(self, body, scale=1.0):
        return svg(self.W, self.H, self.base() + body, scale)
