# 作図の「コマ送り」図（2026-12-15 先生の指示：作図の手順を目で見てわかるように）
# 1コマ＝1手順。前の手順はうすい灰色、いまの手順だけ色つき。
# コンパスは「針（赤い○）」と「えんぴつの先」を脚でつないだ絵で、どこに針をさして、どこまで開くかを見せる。
# 定規の手順は、線にそって黄色い定規の帯を置く。
import math
from g import T, line, dot, circle, svg, right_mark, INK, RED, BLUE, FILL
from con import sub, add, mul, norm, dist, cc, inter, ang

ORG = "#E07000"      # いまかく弧
GRY = "#A9B4BF"      # もうかいた線・弧
CMP = "#3D6A99"      # コンパスの脚
GRN = "#2E7D32"

def _arc_pts(c, r, a_center, span):
    pts = []
    for k in range(17):
        a = math.radians(a_center - span + 2 * span * k / 16)
        pts.append((c[0] + r * math.cos(a), c[1] + r * math.sin(a)))
    return pts

def _poly(pts, col, w, dash=None, op=1):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    s = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{s}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" opacity="{op}"{d}/>'

def compass(c, r, a_deg, op=0.9):
    """針 c、えんぴつ c+r(角 a)。脚の付け根は上側にもち上げる"""
    a = math.radians(a_deg)
    p = (c[0] + r * math.cos(a), c[1] + r * math.sin(a))
    m = ((c[0] + p[0]) / 2, (c[1] + p[1]) / 2)
    n = norm((-(p[1] - c[1]), p[0] - c[0]))
    if n[1] > 0: n = (-n[0], -n[1])
    h = add(m, mul(n, max(14, min(r * 0.45, 40))))
    s = (f'<g opacity="{op}">'
         + line(c, h, CMP, 2.6) + line(h, p, CMP, 2.6)
         + line(h, add(h, mul(n, 9)), CMP, 3.4)
         + f'<circle cx="{h[0]:.1f}" cy="{h[1]:.1f}" r="3.2" fill="#fff" stroke="{CMP}" stroke-width="1.6"/>'
         + f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="2.8" fill="#F2C200" stroke="{CMP}" stroke-width="1"/>'
         + '</g>'
         + f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="5.5" fill="none" stroke="{RED}" stroke-width="2"/>')
    return s

def ruler(p, q, wd=9):
    u = norm(sub(q, p)); n = (-u[1], u[0])
    a = add(p, mul(u, -10)); b = add(q, mul(u, 10))
    pts = [add(a, mul(n, 1)), add(b, mul(n, 1)), add(b, mul(n, wd)), add(a, mul(n, wd))]
    s = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{s}" fill="#FFE07A" fill-opacity="0.55" stroke="#C9A100" stroke-width="0.8"/>'

def lab(p, s, dx, dy, c=INK, size=12):
    return T(p[0] + dx, p[1] + dy, s, size, c)

# ── 手順（op）の描き方 ──
# ("arc", 中心, 半径, ねらう点, 幅)        コンパスの弧（ねらう点の向きに ±幅度）
# ("seg", p, q, kind)  kind: "ans"(答え・赤) "aux"(補助の点線) "line"(作図の直線)
# ("pt", 点, 名前, dx, dy, ans)          交わった点
# ("circ", 中心, 半径, kind)              円（"ans" 赤 / "aux" 点線）
# ("txt", x, y, 文字, 色, 大きさ)
# ("ang", 頂点, 点1, 点2, 文字)           角の印と角度

def draw(op, mode):
    """mode: past / now / final"""
    k = op[0]
    if k == "arc":
        _, c, r, aim, span = op[:5]
        pts = _arc_pts(c, r, ang(c, aim), span)
        if mode == "now": return _poly(pts, ORG, 2.4)
        return _poly(pts, GRY if mode == "past" else "#8A97A5", 1.3)
    if k == "seg":
        _, p, q, kind = op
        if kind == "ans":
            return line(p, q, RED, 2.6 if mode != "past" else 1.8)
        if kind == "aux":
            return line(p, q, "#6E7E8E" if mode != "now" else ORG, 1.3 if mode != "now" else 1.8, "5 3")
        return line(p, q, (GRY if mode == "past" else "#8A97A5") if mode != "now" else RED, 1.4 if mode != "now" else 2.4)
    if k == "pt":
        _, p, name, dx, dy, a = op
        c = RED if (a or mode == "now") else "#55616D"
        s = dot(p, c, 3.3 if (a or mode == "now") else 2.6)
        if mode == "now" and not a:
            s += f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="7" fill="none" stroke="{RED}" stroke-width="1.2" stroke-dasharray="2 2"/>'
        if name: s += lab(p, name, dx, dy, c, 12)
        return s
    if k == "circ":
        _, c, r, kind = op
        if kind == "ans": return circle(c, r, "none", RED, 2.4 if mode != "past" else 1.6)
        return circle(c, r, "none", "#6E7E8E" if mode != "now" else ORG, 1.2 if mode != "now" else 1.8, "5 3")
    if k == "txt":
        _, x, y, s, c, size = op
        if mode == "past": c = "#7A8794"
        return T(x, y, s, size, c)
    if k == "ang":
        _, v, p1, p2, s = op; s, _, R = s.partition('@'); R = float(R or 33)      # '30°@56'＝文字を中心から56の所に（前の角度と重ならないように）
        a1, a2 = ang(v, p1), ang(v, p2)
        d = (a2 - a1 + 540) % 360 - 180
        pts = [(v[0] + (R - 15) * math.cos(math.radians(a1 + d * t / 12)), v[1] + (R - 15) * math.sin(math.radians(a1 + d * t / 12))) for t in range(13)]
        m = math.radians(a1 + d / 2)
        c = GRN if mode != "past" else "#7A8794"
        return _poly(pts, c, 1.6) + T(v[0] + R * math.cos(m), v[1] + R * math.sin(m) + 4, s, 11, c)
    if k == "rm":
        _, v, p1, p2 = op
        return right_mark(v, p1, p2, 8, RED if mode != "past" else "#7A8794")
    if k == "hl":
        _, p, q = op
        if mode == "now": return line(p, q, ORG, 7, None).replace('/>', ' stroke-opacity="0.45" stroke-linecap="round"/>')
        return ""
    return ""

def tools_for(step):
    """いまの手順にコンパス・定規の絵を足す"""
    s = ""
    seen = set()
    for op in step["ops"]:
        if op[0] == "arc":
            c, r, aim = op[1], op[2], op[3]
            key = (round(c[0]), round(c[1]))
            if key in seen: continue
            seen.add(key)
            s += compass(c, r, ang(c, aim))
        if op[0] == "seg" and op[3] in ("ans", "line") and step.get("ruler", True):
            s = ruler(op[1], op[2]) + s
    return s

def badge(n, W):
    return (f'<circle cx="13" cy="13" r="11" fill="{ORG}"/>'
            f'<text x="13" y="17.5" font-size="13" fill="#fff" text-anchor="middle" font-weight="bold">{n}</text>')

class Scene:
    def __init__(self, W, H, base):
        self.W, self.H, self.base = W, H, base   # base は svg の本体（問題の図）
        self.steps = []
    def add(self, steps):
        self.steps += steps; return self
    def frame(self, k, final=False):
        b = ""
        if final:
            b += "".join(draw(op, "final") for st in self.steps for op in st["ops"] if not (op[0] in ("seg", "circ", "pt") and op[-1] in ("ans", True)))
            b += self.base
            b += "".join(draw(op, "final") for st in self.steps for op in st["ops"] if op[0] in ("seg", "circ", "pt") and op[-1] in ("ans", True))
            return b
        b += "".join(draw(op, "past") for st in self.steps[:k] for op in st["ops"])
        b += self.base
        st = self.steps[k]
        b += "".join(draw(op, "now") for op in st["ops"])
        b += tools_for(st) + badge(k + 1, self.W)
        return b
    def problem_svg(self, scale=1.0, small=False):
        return svg(self.W, self.H, self.base, scale, small)
    def answer_svg(self, scale=1.0, small=False):
        return svg(self.W, self.H, self.frame(len(self.steps), True), scale, small)
    def frames_html(self, cols=3, final_cap="完成！赤い線が答え", final=True):
        cells = []
        for k, st in enumerate(self.steps):
            sv = f'<svg viewBox="0 0 {self.W} {self.H}" xmlns="http://www.w3.org/2000/svg" font-family="BIZ UDPGothic" style="width:100%;height:auto">{self.frame(k)}</svg>'
            cells.append(f'<div class="kf">{sv}<div class="kc"><span class="kn">{k + 1}</span>{st["cap"]}</div></div>')
        if final:
            sv = f'<svg viewBox="0 0 {self.W} {self.H}" xmlns="http://www.w3.org/2000/svg" font-family="BIZ UDPGothic" style="width:100%;height:auto">{self.frame(0, True)}</svg>'
            cells.append(f'<div class="kf fin">{sv}<div class="kc"><span class="kn ok">✓</span>{final_cap}</div></div>')
        return f'<div class="koma" style="grid-template-columns:repeat({cols},1fr)">{"".join(cells)}</div>'

KOMA_CSS = """
.koma { display: grid; gap: 5px; margin: 4px 0 6px; }
.kf { border: 1.4px solid #9BB4CC; border-radius: 7px; padding: 2px 3px 3px; background: #fff; break-inside: avoid; }
.kf.fin { border: 2px solid #C00000; background: #FFF7F7; }
.kc { font-size: 9.5pt; line-height: 1.35; margin-top: 1px; }
.kn { display: inline-block; background: #E07000; color: #fff; border-radius: 50%; width: 1.35em; height: 1.35em; text-align: center; line-height: 1.35em; font-weight: bold; font-size: 9pt; margin-right: 3px; }
.kn.ok { background: #C00000; }
.legend { display: flex; gap: 10px; align-items: center; font-size: 9.5pt; border: 1.5px dashed #2E75B6; border-radius: 7px; padding: 3px 8px; margin: 5px 0; background: #F7FBFF; }
.legend svg { flex: 0 0 auto; }
.kai { border: 1.5px solid #9BB4CC; border-radius: 8px; padding: 4px 8px; margin: 0 0 6px; font-size: 10pt; break-inside: avoid; }
.kai .re { background: #F2F2F2; border-radius: 5px; padding: 2px 6px; font-size: 9.5pt; color: #333; margin: 2px 0; }
.kai .hd { display: flex; align-items: center; gap: 4px; }
.kai .hd .sp { flex: 1; }
"""

def legend():
    c = (30, 34); sv = (f'<svg width="96" height="52" viewBox="0 0 96 52" xmlns="http://www.w3.org/2000/svg" font-family="BIZ UDPGothic">'
         + _poly(_arc_pts(c, 44, 0, 18), ORG, 2.4) + compass(c, 44, -8) + '</svg>')
    sv2 = (f'<svg width="84" height="40" viewBox="0 0 84 40" xmlns="http://www.w3.org/2000/svg">'
           + ruler((8, 22), (76, 22)) + line((8, 22), (76, 22), RED, 2.4) + '</svg>')
    return (f'<div class="legend">{sv}<div><b>コマ送り図の見かた</b>　<span style="color:{RED}">赤い○＝コンパスの針をさす点</span>、'
            f'<span style="color:#B08A00">黄色の点＝えんぴつの先</span>（脚の開き＝半径）。<span style="color:{ORG}"><b>オレンジ</b></span>がいまかく弧、'
            f'<span style="color:#8A97A5">灰色</span>は前にかいた弧。</div>{sv2}<div>定規の帯＝定規で線を引く手順</div></div>')

# ── 基本の作図（手順のリストを返す） ──
def S(cap, *ops, ruler=True):
    return {"cap": cap, "ops": list(ops), "ruler": ruler}

def _ext(p, q, k1, k2):
    d = sub(q, p); return add(p, mul(d, -k1)), add(q, mul(d, k2))

def perpbis(A, B, r=None, nA="A", nB="B", span=16, k=0.3, kind="ans", compact=False, cut=None, names=("", "")):
    """線分 AB の垂直二等分線。返り値 (steps, i1, i2, 直線の両はし)"""
    r = r or dist(A, B) * 0.72
    i1, i2 = cc(A, r, B, r)
    p, q = _ext(i1, i2, k, k)
    if cut: p, q = cut(i1, i2)
    a1 = [("arc", A, r, i1, span), ("arc", A, r, i2, span)]
    a2 = [("arc", B, r, i1, span), ("arc", B, r, i2, span), ("pt", i1, names[0], 0, -6, False), ("pt", i2, names[1], 0, 14, False)]
    ln = [("seg", p, q, kind)]
    if compact:
        st = [S(f"{nA} と {nB} に針。同じ半径（{nA}{nB} の半分より長く）で弧を2つずつ → 交点2つ", *(a1 + a2)),
              S("2つの交点を定規で結ぶ", *ln)]
    else:
        st = [S(f"{nA} に針。{nA}{nB} の半分より長く開いて、上と下に弧", *a1),
              S(f"{nB} に針。<b>半径はそのまま</b>で弧 → 2か所で交わる", *a2),
              S("2つの交点を定規で結ぶ", *ln)]
    return st, i1, i2, (p, q)

def anglebis(O, PA, PB, r=40, r2=None, length=None, nO="O", kind="ans", compact=False, span_extra=8):
    """∠PA-O-PB の二等分線。返り値 (steps, G, 終点)"""
    E = add(O, mul(norm(sub(PA, O)), r)); F = add(O, mul(norm(sub(PB, O)), r))
    r2 = r2 or dist(E, F) * 0.8
    g1, g2 = cc(E, r2, F, r2)
    G = g1 if dist(g1, O) > dist(g2, O) else g2
    a_e, a_f = ang(O, E), ang(O, F)
    d = (a_f - a_e + 540) % 360 - 180
    mid = a_e + d / 2
    aim = (O[0] + r * math.cos(math.radians(mid)), O[1] + r * math.sin(math.radians(mid)))
    L = length or dist(O, G) * 1.7
    end = add(O, mul(norm(sub(G, O)), L))
    s1 = [("arc", O, r, aim, abs(d) / 2 + span_extra), ("pt", E, "", 0, 0, False), ("pt", F, "", 0, 0, False)]
    s2 = [("arc", E, r2, G, 14)]
    s3 = [("arc", F, r2, G, 14), ("pt", G, "", 0, 0, False)]
    ln = [("seg", O, end, kind)]
    if compact:
        st = [S(f"頂点 {nO} に針。弧をかいて、2辺との交点を2つ", *s1),
              S("2つの交点に針。同じ半径で弧 → 交わる", *(s2 + s3)),
              S(f"{nO} と交点を定規で結ぶ", *ln)]
    else:
        st = [S(f"頂点 {nO} に針。弧をかいて、2辺と交わる点を2つつくる", *s1),
              S("1つめの交点に針。2辺の間に弧", *s2),
              S("2つめの交点に針。<b>半径はそのまま</b>で弧 → 交わる", *s3),
              S(f"{nO} と交点を定規で結ぶ", *ln)]
    return st, G, end

def perp_out(P, L1, L2, r=None, r2=None, nP="P", kind="ans", compact=False, length_past=0.35, line_name="直線"):
    """直線 L1L2 の外の点 P から垂線。返り値 (steps, 足 H, G)"""
    u = norm(sub(L2, L1))
    t = (P[0] - L1[0]) * u[0] + (P[1] - L1[1]) * u[1]
    H = add(L1, mul(u, t)); dd = dist(P, H)
    r = r or dd * 1.45
    w = math.sqrt(r * r - dd * dd)
    E, F = add(H, mul(u, -w)), add(H, mul(u, w))
    r2 = r2 or r
    g1, g2 = cc(E, r2, F, r2)
    G = g1 if dist(g1, P) > dist(g2, P) else g2
    sp = math.degrees(math.asin(min(1, w / r))) + 10
    end = add(G, mul(norm(sub(G, P)), 14))
    s1 = [("arc", P, r, H, sp), ("pt", E, "", 0, 0, False), ("pt", F, "", 0, 0, False)]
    s2 = [("arc", E, r2, G, 14)]
    s3 = [("arc", F, r2, G, 14), ("pt", G, "", 0, 0, False)]
    ln = [("seg", P, end, kind)]
    if compact:
        st = [S(f"{nP} に針。{line_name}と2か所で交わる弧", *s1),
              S(f"2つの交点に針。同じ半径で、{line_name}の反対側に弧 → 交わる", *(s2 + s3)),
              S(f"{nP} と交点を定規で結ぶ", *ln)]
    else:
        st = [S(f"{nP} に針。{line_name}と2か所で交わるように大きく弧", *s1),
              S(f"1つめの交点に針。{line_name}の反対側に弧", *s2),
              S(f"2つめの交点に針。<b>半径はそのまま</b>で弧 → 交わる", *s3),
              S(f"{nP} と交点を定規で結ぶ", *ln)]
    return st, H, G

def perp_on(P, d, r=26, r2=None, up=True, length=None, nP="P", kind="ans", compact=False, both=False, line_name="直線"):
    """直線（向き d）上の点 P で垂線。up=True で画面の上側へ"""
    u = norm(d); E, F = add(P, mul(u, -r)), add(P, mul(u, r))
    r2 = r2 or r * 1.55
    g1, g2 = cc(E, r2, F, r2)
    G = g1 if (g1[1] < g2[1]) == up else g2
    L = length or dist(P, G) * 1.6
    end = add(P, mul(norm(sub(G, P)), L))
    start = add(P, mul(norm(sub(G, P)), -L * 0.6)) if both else P
    s1 = [("arc", P, r, E, 13), ("arc", P, r, F, 13), ("pt", E, "", 0, 0, False), ("pt", F, "", 0, 0, False)]
    s2 = [("arc", E, r2, G, 14)]
    s3 = [("arc", F, r2, G, 14), ("pt", G, "", 0, 0, False)]
    ln = [("seg", start, end, kind)]
    if compact:
        st = [S(f"{nP} に針。{line_name}の両側に弧 → 交点2つ", *s1),
              S("2つの交点に針。半径を大きくして同じ半径で弧 → 交わる", *(s2 + s3)),
              S(f"{nP} と交点を定規で結ぶ", *ln)]
    else:
        st = [S(f"{nP} に針。{line_name}の両側に弧 → 交点2つ", *s1),
              S("1つめの交点に針。<b>半径を大きく</b>して弧", *s2),
              S("2つめの交点に針。<b>半径はそのまま</b>で弧 → 交わる", *s3),
              S(f"{nP} と交点を定規で結ぶ", *ln)]
    return st, G, end

def eq60(O, B, r=60, up=True, nO="O", kind="ans", length=None, compact=False):
    """O を頂点、半直線 OB から 60° の半直線。返り値 (steps, C, 終点)"""
    u = norm(sub(B, O)); E = add(O, mul(u, r))
    c1, c2 = cc(O, r, E, r)
    C = c1 if (c1[1] < c2[1]) == up else c2
    L = length or r * 1.75
    end = add(O, mul(norm(sub(C, O)), L))
    s1 = [("arc", O, r, add(O, mul(norm(add(sub(E, O), sub(C, O))), r)), 40), ("pt", E, "", 0, 0, False)]
    s2 = [("arc", E, r, C, 16), ("pt", C, "", 0, 0, False)]
    ln = [("seg", O, end, kind)]
    if compact:
        st = [S(f"{nO} に針で弧 → 交点に針、<b>同じ半径</b>で弧 → 交わる", *(s1 + s2)),
              S(f"{nO} と交点を結ぶ（正三角形の角＝60°）", *ln)]
    else:
        st = [S(f"{nO} に針。弧をかいて、直線と交わる点をつくる", *s1),
              S("その交点に針。<b>半径はそのまま</b>で弧 → 交わる", *s2),
              S(f"{nO} と交点を結ぶ → 正三角形の1つの角で 60°", *ln)]
    return st, C, end
