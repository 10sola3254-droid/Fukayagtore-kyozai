# 中1 5章-9〜11＋② 作図 演習（折り目・円の中心・接線・接する円・75°・高さ）
from kit import *
from g import *
from con import *

NAME = "sakuzu-5-09-11-enshu"
TITLE = "5章-9〜11＋② 作図 演習"
W, H = 220, 150

def lab(p, s, dx, dy, c=INK): return T(p[0] + dx, p[1] + dy, s, 12, c)

# ① 折り目（長方形）
def f_rect(ans=False, sc=1.0):
    A, B, C, D = (25, 22), (25, 128), (200, 128), (200, 22)
    b = poly([A, B, C, D], FILL) + lab(A, "A", -9, -2) + lab(B, "B", -9, 10) + lab(C, "C", 9, 10) + lab(D, "D", 9, -2)
    if ans:
        b += line(A, C, "#888", 1, "4 3")
        s, i1, i2 = perp_bis(A, C, 0.56, 0.0)
        X, Y = clip_line_poly(i1, i2, [A, B, C, D])
        b += s + line(X, Y, RED, 2.2) + dot(X, RED) + dot(Y, RED) + lab(X, "X", 0, -6 if X[1] < 30 else 15, RED) + lab(Y, "Y", 0, 15 if Y[1] > 120 else -6, RED)
    return svg(W, H, b, sc)

# ① テスト：三角形を B と C が重なるように
def f_trifold(ans=False, sc=1.0):
    A, B, C = (70, 18), (20, 132), (205, 132)
    b = poly([A, B, C], FILL) + lab(A, "A", 0, -5) + lab(B, "B", -9, 8) + lab(C, "C", 9, 8)
    if ans:
        s, i1, i2 = perp_bis(B, C, 0.62, 0.0)
        X, Y = clip_line_poly(i1, i2, [A, B, C])
        b += s + line(X, Y, RED, 2.2) + dot(X, RED) + dot(Y, RED)
    return svg(W, H, b, sc)

# ② 3点を通る円の中心
def f_3pt(P3, ans=False, sc=1.0):
    A, B, C = P3
    b = dot(A) + dot(B) + dot(C) + lab(A, "A", -9, 4) + lab(B, "B", 0, -7) + lab(C, "C", 9, 4)
    if ans:
        s1, a1, a2 = perp_bis(A, B, 0.7, 0.15); s2, c1, c2 = perp_bis(B, C, 0.7, 0.15)
        O = inter(a1, a2, c1, c2)
        b = circle(O, dist(O, A), "none", "#888", 1, "4 3") + s1 + s2 + b + dot(O, RED, 3.2) + lab(O, "O", 10, 12, RED)
    return svg(W, H, b, sc)

# ③ 接線
def f_tan(deg, ans=False, sc=1.0):
    O = (95, 78); r = 48
    P = (O[0] + r * math.cos(math.radians(deg)), O[1] + r * math.sin(math.radians(deg)))
    b = circle(O, r) + dot(O) + lab(O, "O", -8, 14) + dot(P) + lab(P, "P", 10 * math.cos(math.radians(deg)) + 4, 10 * math.sin(math.radians(deg)) + 4)
    if ans:
        u = norm(sub(P, O)); far = add(P, mul(u, 40))
        b += line(O, far, "#888", 1.2, "4 3")
        s, g = perp_at(P, u, 22, 30, 70, both=True)
        b += s + T(add(P, mul((-u[1], u[0]), 62))[0], add(P, mul((-u[1], u[0]), 62))[1], "接線", 10, RED)
    return svg(W, H, b, sc)

# ④ 2辺に接し、点Aで接する円の中心
def f_tou(onX=False, ans=False, sc=1.0):
    O = (22, 128); Y = (212, 128); ax = math.radians(-48); X = (O[0] + 175 * math.cos(ax), O[1] + 175 * math.sin(ax))
    if onX:
        A = (O[0] + 120 * math.cos(ax), O[1] + 120 * math.sin(ax))
    else:
        A = (140, 128)
    b = line(O, X) + line(O, Y) + lab(O, "O", -8, 10) + lab(X, "X", 8, 4) + lab(Y, "Y", 4, 14) + dot(A) + lab(A, "A", (-10 if onX else 0), (-4 if onX else 15))
    if ans:
        s, g = bisector(O, X, Y, 45, 40, 200)
        d = sub(X, O) if onX else sub(Y, O)
        s2, g2 = perp_at(A, d, 18, 26, 95, side=(1 if onX else -1) * (1 if not onX else 1))
        # 交点 P
        P = inter(O, g, A, g2)
        b += s + s2 + circle(P, dist(P, A), "none", "#888", 1, "4 3") + dot(P, RED, 3.2) + lab(P, "P", 10, -4, RED)
    return svg(W, H, b, sc)

# ⑤ 75°
def f_75(left=False, ans=False, sc=1.0):
    if not left:
        O, A = (60, 128), (210, 128); sgn = 1
    else:
        O, A = (160, 128), (10, 128); sgn = -1
    b = line(O, A) + dot(O) + lab(O, "O", 0, 15) + lab(A, "A", 0, 15)
    if ans:
        back = (O[0] - sgn * 45, O[1])
        b += line(O, back, "#888", 1.2, "4 3")
        s1, gB = perp_at(O, (1, 0), 25, 36, 115, side=-1)          # 90°
        r = 70; E = (O[0] + sgn * r, O[1])
        Cp = (O[0] + sgn * r * math.cos(math.radians(60)), O[1] - r * math.sin(math.radians(60)))   # 60°
        s2 = arc(O, r, ang(O, Cp), 24) + arc(E, r, ang(E, Cp), 14) + line(O, add(O, mul(norm(sub(Cp, O)), 120)), "#888", 1.2, "4 3")
        Bp = (O[0], O[1] - r)
        s3, gP = bisector(O, Cp, Bp, r, 26, 125)
        Pp = add(O, mul(norm(sub(gP, O)), 125))
        b += s1 + s2 + s3 + lab(Pp, "P", 6 * sgn, -4, RED) + T(O[0] + sgn * 34, O[1] - 14, "75°", 10, RED)
    return svg(W, H, b, sc)

# ⑥ 高さ（鈍角三角形）
def f_h(P3, ans=False, sc=1.0):
    A, B, C = P3
    b = poly([A, B, C], FILL) + lab(A, "A", 0, -6) + lab(B, "B", 0, 15) + lab(C, "C", 0, 15)
    if ans:
        s, Hh = perp_from(A, B, C)
        far = Hh
        b += line(B if dist(Hh, B) < dist(Hh, C) else C, add(Hh, mul(norm(sub(Hh, B if dist(Hh, B) < dist(Hh, C) else C)), 12)), "#888", 1.2, "4 3")
        b += s + line(A, Hh, RED, 2.2) + dot(Hh, RED) + lab(Hh, "H", 0, 15, RED) + right_mark(Hh, A, B if dist(Hh, C) < dist(Hh, B) else C, 7, RED)
    return svg(W, H, b, sc)

Q3 = [(35, 95), (100, 28), (180, 92)]; T3 = [(30, 45), (150, 30), (125, 120)]
QH = [(28, 30), (85, 120), (200, 120)]; TH = [(195, 30), (20, 120), (135, 120)]

# ── 解説 ──
E1 = f'''
<div class="goal"><b>本日の学習</b>　テストによく出る作図（折り目・円の中心・接線・接する円・75°・高さ）を、3つの基本の作図を組み合わせてかける。</div>
<div class="box"><span class="t">これだけ覚える！</span>　どの作図も ① <b>垂直二等分線</b>　② <b>角の二等分線</b>　③ <b>垂線</b> のどれか（または組み合わせ）。問題の言葉を、この3つに言いかえる。</div>
<table class="t1"><tr><th>問題の言葉</th><th>言いかえ</th><th>使う作図</th></tr>
<tr><td>A と C が重なるように折った<b>折り目</b></td><td>A と C から等しい距離の線</td><td class="r">AC の垂直二等分線</td></tr>
<tr><td>3点 A、B、C を通る<b>円の中心</b></td><td>3点から等しい距離の点</td><td class="r">垂直二等分線を2本</td></tr>
<tr><td>点 P を通る<b>接線</b></td><td>半径 OP に垂直な線</td><td class="r">P を通る OP の垂線</td></tr>
<tr><td>2辺に<b>接する円の中心</b>、点 A で接する</td><td>2辺から等しい距離 ＋ A で垂直</td><td class="r">角の二等分線 ＋ A の垂線</td></tr>
<tr><td><b>75°</b>（＝90°と60°のまん中）</td><td>90°の線と60°の線の間を2等分</td><td class="r">垂線＋正三角形＋角の二等分線</td></tr>
<tr><td>辺 BC を底辺とする<b>高さ</b></td><td>A から直線 BC に垂直な線</td><td class="r">A から BC への垂線（BC をのばす）</td></tr></table>
<h2><span class="u">5章-9</span> 垂直二等分線を使う（折り目・円の中心）</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{f_rect(True, 0.95)}</div>
<div>{steps("A を中心に弧", "C を中心に<br>同じ半径の弧", "2つの交点を<br>直線で結ぶ<br>→ 折り目 XY")}
<div class="hint" style="margin-top:4px">折り目の上の点は、A と C から同じ距離 → 垂直二等分線。紙の中（辺と辺の間）だけが答え。</div></div></div>
<div class="row"><div class="fig" style="flex:0 0 auto">{f_3pt(Q3, True, 0.95)}</div>
<div>{steps("AB の<br>垂直二等分線", "BC の<br>垂直二等分線", "2本の交点が<br>円の中心 O")}
<div class="hint" style="margin-top:4px">O は A・B・C から同じ距離 → O を中心に OA の半径で円をかくと、3点を通る。</div></div></div>
'''
E2 = f'''
<h2><span class="u">5章-11</span> 垂線を使う（接線・高さ）</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{f_tan(-35, True, 0.9)}</div>
<div>{steps("OP を P の先まで<br>のばす", "P を中心に弧<br>→ 直線と2点で交わる", "その2点から弧<br>→ 交点と P を結ぶ")}
<div class="hint" style="margin-top:4px">接線は、接点を通る半径に<b>垂直</b>。</div></div></div>
<div class="row"><div class="fig" style="flex:0 0 auto">{f_h(QH, True, 0.9)}</div>
<div>{steps("辺 CB を B の先まで<br>のばす（点線）", "A から垂線をひく", "直線との交点が H<br>→ AH が高さ")}
<div class="miss"><span class="t">間違えやすい！</span>　角 B が<b>鈍角</b>のとき、H は辺 BC の<b>外</b>に出る。辺をのばさないと作図できない。</div></div></div>
<h2><span class="u">5章-10</span> 角の二等分線を使う（接する円・75°）</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{f_tou(False, True, 0.9)}</div>
<div>{steps("∠XOY の<br>二等分線", "A を通る<br>OY の垂線", "2本の交点が<br>円の中心 P")}
<div class="hint" style="margin-top:4px">2辺に接する → 2辺から等しい距離 → 角の二等分線の上。A で接する → A で半径と垂直。</div></div></div>
<div class="row"><div class="fig" style="flex:0 0 auto">{f_75(False, True, 0.9)}</div>
<div>{steps("O で垂線 → 90°", "O と A 側の点で<br>正三角形 → 60°", "60°と90°の間を<br>2等分 → 75°")}
<div class="hint" style="margin-top:4px">75°＝60°＋15°（30°の半分）。45°＝90°の半分、30°＝60°の半分、135°＝90°＋45°。</div></div></div>
'''

U = ["5章-9", "5章-9", "5章-11", "5章-10", "5章-10", "5章-11"]
Q = [
 ("長方形 ABCD の紙を、頂点 A と頂点 C が重なるように折る。折り目の線分を作図しなさい。", f_rect(), "AC を結んで、その垂直二等分線。", False),
 ("3点 A、B、C を通る円の中心 O を作図しなさい。", f_3pt(Q3), "垂直二等分線を2本ひく（AB と BC）。", False),
 ("円 O の周上の点 P を通る、円 O の接線を作図しなさい。", f_tan(-35), "まず OP を P の先までのばす。", False),
 ("∠XOY の辺 OX、OY の両方に接する円のうち、辺 OY 上の点 A で接する円の中心 P を作図しなさい。", f_tou(False), "角の二等分線と、A を通る OY の垂線。", False),
 ("∠AOP＝75° となる半直線 OP を作図しなさい。ただし、P は直線 OA の上側とする。", f_75(False), "90° と 60° をかいて、その間を2等分。", False),
 ("△ABC で、辺 BC を底辺としたときの高さ AH を作図しなさい。", f_h(QH), "辺 CB を B の先までのばしてから垂線。", False),
]
QA = [
 ("赤い線分 XY", steps("A を中心に弧", "C を中心に同じ半径の弧", "交点を結ぶ（紙の中だけ）"), "AC そのものをかく × → 折り目は AC に垂直", f_rect(True, 0.92)),
 ("赤い点 O", steps("AB の垂直二等分線", "BC の垂直二等分線", "交点が O"), "三角形の中にあるとは限らない → 交点をそのまま答える", f_3pt(Q3, True, 0.92)),
 ("赤い直線（接線）", steps("OP をのばす", "P を中心に弧 → 2点", "2点から弧 → P と結ぶ"), "O から P への線だけ × → 接線は OP に垂直", f_tan(-35, True, 0.92)),
 ("赤い点 P", steps("∠XOY の二等分線", "A を通る OY の垂線", "交点が P"), "A を中心にした円をかく × → 中心は P", f_tou(False, True, 0.92)),
 ("赤い半直線 OP", steps("O で垂線（90°）", "正三角形の頂点（60°）", "60°と90°の間を2等分"), "30°の線を2等分して15° × → 75°は 60°と90°のまん中", f_75(False, True, 0.92)),
 ("赤い線分 AH", steps("CB をのばす", "A から垂線", "交点が H"), "辺 BC の中に H をとる × → 鈍角のときは外", f_h(QH, True, 0.92)),
]
TT = [
 ("△ABC の紙を、頂点 B と頂点 C が重なるように折る。折り目の線分を作図しなさい。", f_trifold(), False),
 ("3点 A、B、C を通る円の中心 O を作図しなさい。", f_3pt(T3), False),
 ("円 O の周上の点 P を通る、円 O の接線を作図しなさい。", f_tan(160), False),
 ("∠XOY の辺 OX、OY の両方に接する円のうち、辺 OX 上の点 A で接する円の中心 P を作図しなさい。", f_tou(True), False),
 ("∠AOP＝75° となる半直線 OP を作図しなさい。ただし、P は直線 OA の上側とする。", f_75(True), False),
 ("△ABC で、辺 BC を底辺としたときの高さ AH を作図しなさい。", f_h(TH), False),
]
TA = [
 ("赤い線分", steps("B を中心に弧", "C を中心に同じ半径の弧", "交点を結ぶ（紙の中だけ）"), "BC の中点だけをとる × → 線分をかく", f_trifold(True, 0.92)),
 ("赤い点 O", steps("AB の垂直二等分線", "BC の垂直二等分線", "交点が O"), "AC の中点を O にする × → 3点から等しい距離", f_3pt(T3, True, 0.92)),
 ("赤い直線（接線）", steps("OP をのばす", "P で垂線", "P の両側へのばす"), "P を通らない線 × → 接点は P", f_tan(160, True, 0.92)),
 ("赤い点 P", steps("∠XOY の二等分線", "A を通る OX の垂線", "交点が P"), "OY の垂線をひく × → A は OX の上", f_tou(True, True, 0.92)),
 ("赤い半直線 OP", steps("O で垂線（90°）", "正三角形（60°）", "間を2等分"), "A の反対側に作る × → ∠AOP は A の側から測る", f_75(True, True, 0.92)),
 ("赤い線分 AH", steps("BC を C の先までのばす", "A から垂線", "交点が H"), "辺 BC の中で止める × → 鈍角のときは外", f_h(TH, True, 0.92)),
]
run(NAME, TITLE, U, [("解説①", E1), ("解説②", E2)], Q, QA, [2, 4], TT, TA, [2, 4], [15, 15, 15, 20, 20, 15], tpage=[1, 1, 2, 2, 2, 2], lead="", qbreak=4, tbreak=4)
