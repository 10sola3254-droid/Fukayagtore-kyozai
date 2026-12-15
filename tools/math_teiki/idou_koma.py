# 図形の移動のコマ送り図（2026-12-15 先生の指示：移動・回転の順番を目で見てわかるように）
# 方眼の上で頂点を1つずつ動かす。いま動かす点の道すじはオレンジの矢印、前に動かした点は灰色。
import math
from g import T, line, dot, poly, svg, right_mark, Grid, INK, RED, BLUE, FILL, RFILL
from koma import ORG, GRY, KOMA_CSS

GRN = "#2E7D32"

def ahead(p, q, col, w=2.2, size=7):
    """p→q の矢印"""
    dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    b = (q[0] - ux * size, q[1] - uy * size)
    l = (b[0] - uy * size * 0.55, b[1] + ux * size * 0.55); r = (b[0] + uy * size * 0.55, b[1] - ux * size * 0.55)
    return (line(p, b, col, w) + f'<polygon points="{q[0]:.1f},{q[1]:.1f} {l[0]:.1f},{l[1]:.1f} {r[0]:.1f},{r[1]:.1f}" fill="{col}"/>')

def lpath(g, a, b, col=ORG, lab=True, first="x", size=11):
    """方眼の点 a から b へ、横→たて（first='y' なら たて→横）のL字の矢印とマスの数"""
    if first == "x": m = (b[0], a[1])
    else: m = (a[0], b[1])
    s = ""
    for p, q in ((a, m), (m, b)):
        if p == q: continue
        P, Q = g.P(*p), g.P(*q)
        s += ahead(P, Q, col, 2.4)
        if lab:
            n = abs(q[0] - p[0]) + abs(q[1] - p[1])
            if q[0] != p[0]:
                w = ("右" if q[0] > p[0] else "左") + f"{n}"
                c = ((P[0] + Q[0]) / 2, P[1] + (-6 if (b[1] >= a[1]) else 14))
            else:
                w = ("上" if q[1] > p[1] else "下") + f"{n}"
                c = (P[0] + (16 if True else -16), (P[1] + Q[1]) / 2 + 4)
            s += T(c[0], c[1], w, size, col, bg=True)
    return s

def cnt(d):
    """(dx,dy) → '右3・上1'"""
    out = []
    if d[0]: out.append(("右" if d[0] > 0 else "左") + str(abs(d[0])))
    if d[1]: out.append(("上" if d[1] > 0 else "下") + str(abs(d[1])))
    return "・".join(out) or "0"

class FS:
    """コマの集まり：frames=[(説明, svg本体)]、W,H は viewBox"""
    def __init__(self, W, H):
        self.W, self.H, self.fr = W, H, []
    def add(self, cap, body): self.fr.append((cap, body)); return self
    def html(self, cols=3, final=None):
        cells = []
        n = len(self.fr)
        for k, (cap, body) in enumerate(self.fr):
            fin = final and k == n - 1
            badge = "" if fin else (f'<circle cx="13" cy="13" r="11" fill="{ORG}"/><text x="13" y="17.5" font-size="13" fill="#fff" text-anchor="middle" font-weight="bold">{k + 1}</text>')
            sv = f'<svg viewBox="0 0 {self.W} {self.H}" xmlns="http://www.w3.org/2000/svg" font-family="BIZ UDPGothic" style="width:100%;height:auto">{body}{badge}</svg>'
            kn = '<span class="kn ok">✓</span>' if fin else f'<span class="kn">{k + 1}</span>'
            cells.append(f'<div class="kf{" fin" if fin else ""}">{sv}<div class="kc">{kn}{cap}</div></div>')
        return f'<div class="koma" style="grid-template-columns:repeat({cols},1fr)">{"".join(cells)}</div>'

# ── 方眼の移動（頂点を1つずつ） ──
def gtri(g, pts, names, col=INK, fill=FILL, w=1.8, lab=True):
    P = [g.P(*p) for p in pts]
    s = poly(P, fill, col, w)
    cx = sum(p[0] for p in P) / 3; cy = sum(p[1] for p in P) / 3
    for p, n in zip(P, names):
        s += dot(p, col, 3)
        if lab:
            dx, dy = p[0] - cx, p[1] - cy; L = math.hypot(dx, dy) or 1
            s += T(p[0] + dx / L * 12, p[1] + dy / L * 12 + 4, n, 12, col)
    return s

def gpt(g, p, name, col=RED, dx=10, dy=-6):
    P = g.P(*p)
    return dot(P, col, 3.6) + T(P[0] + dx, P[1] + dy, name, 12, col)

def ghost_tri(g, pts, col=RED):
    P = [g.P(*p) for p in pts]
    return poly(P, "none", col, 1.2, "3 3")

def move_frames(g, src, dst, names_s, names_d, base, kind, O=None, X0=None, arrow=None, final_cap="完成！赤い三角形が答え"):
    """kind: trans / rot180 / rot90ccw / rot90cw / ref(縦の軸 X0)"""
    fs = FS(g.W, g.H)
    gb = g.base() + base
    done = ""; dlab = ""
    if kind == "trans":
        a0, a1 = arrow
        d = (a1[0] - a0[0], a1[1] - a0[1])
        fs.add(f"矢印のマスを数える → <b>{cnt(d)}</b>", gb + gtri(g, src, names_s) + lpath(g, a0, a1))
    for i, (p, q, nd) in enumerate(zip(src, dst, names_d)):
        if kind == "trans":
            body = lpath(g, p, q)
            cap = f"{names_s[i]} を {cnt((q[0] - p[0], q[1] - p[1]))} → <b>{nd}</b>"
        elif kind == "rot180":
            d = (p[0] - O[0], p[1] - O[1])
            body = (line(g.P(*p), g.P(*q), "#7A8794", 1.2, "4 3") + lpath(g, O, p, BLUE) + lpath(g, O, q, ORG))
            cap = f"O から {names_s[i]} は <span style='color:{BLUE}'>{cnt(d)}</span> → 反対へ <b>{cnt((-d[0], -d[1]))}</b> → {nd}"
        elif kind in ("rot90ccw", "rot90cw"):
            d = (p[0] - O[0], p[1] - O[1])
            e = (q[0] - O[0], q[1] - O[1])
            body = (line(g.P(*O), g.P(*p), BLUE, 1.3, "4 3") + line(g.P(*O), g.P(*q), ORG, 1.3, "4 3")
                    + lpath(g, O, p, BLUE, first="x") + lpath(g, O, q, ORG, first="y") + rot_arc(g, O, p, q, kind == "rot90ccw"))
            cap = f"O から {names_s[i]}：<span style='color:{BLUE}'>{cnt(d)}</span> → 90°回すと <b>{cnt(e)}</b> → {nd}"
        elif kind == "ref":
            n = abs(X0 - p[0])
            m = (X0, p[1])
            body = (lpath(g, p, m, BLUE) + lpath(g, m, q, ORG) + right_mark(g.P(*m), g.P(*q), g.P(X0, p[1] + 1), 7, RED))
            cap = f"{names_s[i]} から ℓ まで <span style='color:{BLUE}'>{n}マス</span> → 反対側へ <b>{n}マス</b> → {nd}"
        fs.add(cap, gb + gtri(g, src, names_s) + done + dlab + body + gpt(g, q, nd))
        done += dot(g.P(*q), RED, 3.2)
        dlab += T(g.P(*q)[0] + 10, g.P(*q)[1] - 6, nd, 12, RED)
        # 前に動かした点の道すじは灰色で残す
        if kind == "trans": done += lpath(g, p, q, GRY, lab=False)
        elif kind == "rot180": done += line(g.P(*p), g.P(*q), GRY, 1.1, "4 3")
        elif kind in ("rot90ccw", "rot90cw"): done += line(g.P(*O), g.P(*p), GRY, 1.1, "4 3") + line(g.P(*O), g.P(*q), GRY, 1.1, "4 3")
        elif kind == "ref": done += line(g.P(*p), g.P(*q), GRY, 1.1, "4 3")
    fs.add(f"{'・'.join(names_d)} を定規で結ぶ", gb + gtri(g, src, names_s) + done + gtri(g, dst, names_d, RED, RFILL))
    fs.add(final_cap, gb + gtri(g, src, names_s) + done.replace(f'stroke="{GRY}"', 'stroke="#C9D2DA"') + gtri(g, dst, names_d, RED, RFILL))
    return fs

def rot_arc(g, O, p, q, ccw):
    """O を中心に、p の向きから q の向きへ回る矢印つきの弧と「90°」"""
    Op = g.P(*O); P = g.P(*p); Q = g.P(*q)
    r = 22
    a1 = math.atan2(P[1] - Op[1], P[0] - Op[0]); a2 = math.atan2(Q[1] - Op[1], Q[0] - Op[0])
    d = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
    pts = [(Op[0] + r * math.cos(a1 + d * t / 14), Op[1] + r * math.sin(a1 + d * t / 14)) for t in range(15)]
    s = f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{GRN}" stroke-width="2"/>'
    s += ahead(pts[-3], pts[-1], GRN, 2, 6)
    m = a1 + d / 2
    s += T(Op[0] + (r + 13) * math.cos(m), Op[1] + (r + 13) * math.sin(m) + 4, "90°", 10, GRN, bg=True)
    return s

# ── しきつめ図形（正方形を8つの直角二等辺三角形に） ──
S0, X0_, Y0_ = 62, 22, 16
def TP(x, y): return (X0_ + x * S0, Y0_ + y * S0)
TA_, TB_, TC_, TD_ = TP(0, 0), TP(2, 0), TP(2, 2), TP(0, 2)
TPp, TQ, TR, TS, TO = TP(1, 0), TP(2, 1), TP(1, 2), TP(0, 1), TP(1, 1)
TRIS = {"ア": (TA_, TPp, TS), "イ": (TO, TPp, TS), "ウ": (TPp, TB_, TQ), "エ": (TO, TPp, TQ),
        "オ": (TQ, TC_, TR), "カ": (TO, TQ, TR), "キ": (TR, TD_, TS), "ク": (TO, TS, TR)}
RIGHT = {"ア": TA_, "イ": TO, "ウ": TB_, "エ": TO, "オ": TC_, "カ": TO, "キ": TD_, "ク": TO}
TW, TH = 170, 156

def cen(t): return (sum(p[0] for p in t) / 3, sum(p[1] for p in t) / 3)

def tile(hi=None, extra="", lab=True, marks=False):
    b = ""
    for k, t in TRIS.items():
        b += poly(t, (hi or {}).get(k, "#fff"), INK, 1.5)
    b += extra
    if marks:  # 直角の印（marks に名前のリスト）
        for k, v in RIGHT.items():
            if k not in marks: continue
            t = TRIS[k]; o = [p for p in t if p != v]
            b += right_mark(v, o[0], o[1], 7, "#7A8794")
    for k, t in TRIS.items():
        c = cen(t); b += T(c[0], c[1] + 5, k, 14, BLUE)
    if lab:
        for p, n, o in [(TA_, "A", (-9, -3)), (TB_, "B", (9, -3)), (TC_, "C", (9, 12)), (TD_, "D", (-9, 12)), (TPp, "P", (0, -4)),
                        (TQ, "Q", (10, 4)), (TR, "R", (0, 15)), (TS, "S", (-10, 4)), (TO, "O", (9, -6))]:
            b += T(p[0] + o[0], p[1] + o[1], n, 12)
    return b

def rot_pt(p, deg, c=TO):
    a = math.radians(deg); dx, dy = p[0] - c[0], p[1] - c[1]
    return (c[0] + dx * math.cos(a) - dy * math.sin(a), c[1] + dx * math.sin(a) + dy * math.cos(a))

def tile_rot_arc(src, deg, col=GRN):
    """O のまわりに src の重心から deg 度（画面で時計回り＋）の矢印"""
    c = cen(src); r = math.hypot(c[0] - TO[0], c[1] - TO[1]) + 4
    a1 = math.atan2(c[1] - TO[1], c[0] - TO[0])
    pts = [(TO[0] + r * math.cos(a1 + math.radians(deg) * t / 20), TO[1] + r * math.sin(a1 + math.radians(deg) * t / 20)) for t in range(21)]
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="2.2"/>'
            + ahead(pts[-3], pts[-1], col, 2.2, 7))

def slide_arrows(src, dst, col=ORG):
    s = ""
    for p, q in zip(src, dst):
        s += ahead(p, q, col, 1.8, 6)
    return s
