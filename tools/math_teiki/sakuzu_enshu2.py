# 中1 5章-9〜11＋② 作図 演習（コマ送り版 2026-12-15。sakuzu_enshu.py の作り直し）
from sakuzu_kit import *
from g import poly
from sakuzu_bunsho import sc_14

NAME = "sakuzu-5-09-11-enshu-r2"
TITLE = "5章-9〜11＋② 作図 演習"

def clip(p, q, P):
    """直線 pq と凸多角形 P の交点2つ"""
    from con import clip_line_poly
    return clip_line_poly(p, q, P)

# ① 折り目
def sc_fold(Pts, names, a, c, H=185):
    b = poly(Pts, FILL, INK, 1.8)
    cen = (sum(p[0] for p in Pts) / len(Pts), sum(p[1] for p in Pts) / len(Pts))
    for p, n in zip(Pts, names):
        u = norm(sub(p, cen)); b += lab(p, n, u[0] * 11, u[1] * 11 + 4)
    A, C = Pts[a], Pts[c]
    sc = Scene(240, H, b)
    st = [S(f"<b>言いかえ</b>「{names[a]} と {names[c]} が重なる折り目」＝ {names[a]}、{names[c]} から等しい距離 → 垂直二等分線", ("seg", A, C, "aux"), ruler=False)]
    s, i1, i2, _ = perpbis(A, C, r=dist(A, C) * 0.6, compact=True, kind="line", k=0.12, nA=names[a], nB=names[c])
    X, Y = clip(i1, i2, Pts)
    st += s + [S("紙（図形）の中の部分だけが折り目。両はしに X、Y", ("seg", X, Y, "ans"), ptm(X, "X", 9, -4), ptm(Y, "Y", 9, 12), ruler=False)]
    return sc.add(st)

# ② 3点を通る円の中心
def sc_c3(A, B, C, H=185):
    b = dot(A) + dot(B) + dot(C) + lab(A, "A", -10, 4) + lab(B, "B", 0, -8) + lab(C, "C", 10, 4)
    sc = Scene(240, H, b)
    s1, a1, a2, _ = perpbis(A, B, compact=True, kind="line", k=0.15)
    s2, c1, c2, _ = perpbis(B, C, compact=True, kind="line", k=0.15)
    s1[0]["cap"] = "「A、B から等しい」→ A と B に針で弧"; s1[1]["cap"] = "交点を結ぶ（AB の垂直二等分線）"
    s2[0]["cap"] = "「B、C から等しい」→ B と C に針で弧"; s2[1]["cap"] = "交点を結ぶ（BC の垂直二等分線）"
    O = inter(a1, a2, c1, c2)
    st = s1 + s2 + [S("2本の交点が中心 O（たしかめ：O を中心に円をかくと3点を通る）", ptm(O, "O", 10, 13), ("circ", O, dist(O, A), "aux"), ruler=False)]
    return sc.add(st)

# ③ 高さ（鈍角）：far＝辺をのばす向きの頂点（B または C）
def sc_h(A, B, C, at, ext_to, r, r2, H=190):
    b = poly([A, B, C], FILL, INK, 1.8) + lab(A, "A", 0, -7) + lab(B, "B", 0, 16) + lab(C, "C", 0, 16)
    sc = Scene(240, H, b)
    other = "C" if at == "B" else "B"
    V = B if at == "B" else C; W2 = C if at == "B" else B
    st = [S(f"辺 {other}{at} を、{at} の先まで定規でのばす（点線）", ("seg", V, ext_to, "aux"))]
    s, Hh, G = perp_out(A, ext_to, W2, r, r2, nP="A", kind="line", compact=True, line_name="直線 BC")
    st += s + [S("直線 BC との交点が H。<b>AH が高さ</b>", ("seg", A, Hh, "ans"), ("pt", Hh, "H", 0, 16, True), ("rm", Hh, A, W2), ruler=False)]
    return sc.add(st)

# ④ 2辺に接する円の中心（辺上の点 A で接する）
def sc_tou(onX, H=180):
    O = (25, 155); Y = (228, 155); ax = math.radians(-50); X = (O[0] + 185 * math.cos(ax), O[1] + 185 * math.sin(ax))
    A = (O[0] + 120 * math.cos(ax), O[1] + 120 * math.sin(ax)) if onX else (150, 155)
    b = line(O, X, INK, 1.8) + line(O, Y, INK, 1.8) + lab(O, "O", -8, 12) + lab(X, "X", 9, 4) + lab(Y, "Y", 4, 15) + dot(A)
    b += lab(A, "A", -11, -2) if onX else lab(A, "A", 0, 16)
    sc = Scene(240, H, b)
    side = "OX" if onX else "OY"
    d = sub(X, O) if onX else sub(Y, O)
    s2, G2, top = perp_on(A, d, 20, 34, up=True, kind="line", compact=True, length=150, nP="A", line_name="辺")
    if onX:   # OX 上では、角の内側（右下）へ
        s2, G2, top = perp_on(A, d, 20, 34, up=False, kind="line", compact=True, length=150, nP="A", line_name="辺")
    s2[0]["cap"] = f"「{side} 上の点 A で接する」→ 半径は接線に垂直 → A に針で弧"
    s2[1]["cap"] = "2つの交点に針。半径を大きくして同じ半径で弧"
    s2[2]["cap"] = f"A と交点を結ぶ（A を通る {side} の垂線）"
    s, G, end = anglebis(O, X, Y, 48, compact=True, kind="line", length=235)
    s[0]["cap"] = "「2辺に接する」→ 2辺から等しい距離 → O に針で弧"
    s[2]["cap"] = "O と交点を結ぶ（∠XOY の二等分線）"
    P = inter(O, G, A, G2)
    st = s2 + s + [S("2本の交点が中心 P（P を中心に A までの円が2辺に接する）", ptm(P, "P", 10, -4), ("circ", P, dist(P, A), "aux"), ruler=False)]
    return sc.add(st)

# ⑤ 75°
def sc_75(left, H=180):
    sgn = -1 if left else 1
    O = (170, 150) if left else (70, 150); A = (15, 150) if left else (225, 150)
    b = line(O, A, INK, 1.8) + dot(O) + lab(O, "O", 0, 17) + lab(A, "A", 0, 17)
    sc = Scene(240, H, b)
    back = (O[0] - sgn * 55, O[1])
    st = [S("AO を O の先までのばす（点線）", ("seg", O, back, "aux"))]
    s1, G, top = perp_on(O, (1, 0), 30, 50, kind="line", compact=True, length=135, nP="O")
    s1[-1]["cap"] = "O と交点を結ぶ → <b>90°</b>"
    s2, C, e60 = eq60(O, A, 85, kind="line", compact=True, length=140)
    s2[0]["cap"] = "O に針で弧 → 弧と OA の交点に針、<b>同じ半径</b>で弧 → 交わる"
    s2[1]["cap"] = "O と交点を結ぶ → <b>60°</b>"
    s3, G3, end = anglebis(O, e60, top, 85, compact=True, length=128)
    s3[0]["cap"] = "60°と90°の線の間：O に針で弧（①の弧と同じでよい）"
    s3[1]["cap"] = "2つの交点に針。同じ半径で弧 → 交わる"
    s3[2]["cap"] = "O と交点を結ぶ → 60°と90°のまん中で <b>75°</b>"
    s3[2]["ops"] += [("pt", end, "P", 6 * sgn, -3, True), ("ang", O, A, end, "75°")]
    return sc.add(st + s1 + s2 + s3)

Q3 = [(45, 112), (110, 45), (190, 108)]; T3 = [(40, 65), (160, 48), (138, 140)]
QH = [(40, 40), (100, 145), (225, 145)]; TH = [(195, 40), (20, 145), (145, 145)]
RECT = [(30, 40), (30, 150), (210, 150), (210, 40)]; TRI = [(85, 32), (25, 155), (220, 155)]

E1 = f'''
<div class="goal"><b>本日の学習</b>　テストによく出る作図（折り目・円の中心・接線・接する円・75°・高さ）を、3つの基本の作図を組み合わせてかける。<b>コマ送り図を1コマずつ</b>まねしてかこう。</div>
<div class="box"><span class="t">これだけ覚える！</span>　どの作図も ① <b>垂直二等分線</b>　② <b>角の二等分線</b>　③ <b>垂線</b> のどれか（または組み合わせ）。問題の言葉を、この3つに言いかえる。</div>
<table class="t1"><tr><th>問題の言葉</th><th>言いかえ</th><th>使う作図</th></tr>
<tr><td>A と C が重なるように折った<b>折り目</b></td><td>A と C から等しい距離の線</td><td class="r">AC の垂直二等分線</td></tr>
<tr><td>3点 A、B、C を通る<b>円の中心</b></td><td>3点から等しい距離の点</td><td class="r">垂直二等分線を2本</td></tr>
<tr><td>点 P を通る<b>接線</b></td><td>半径 OP に垂直な線</td><td class="r">P を通る OP の垂線</td></tr>
<tr><td>2辺に<b>接する円の中心</b>、点 A で接する</td><td>2辺から等しい距離 ＋ A で垂直</td><td class="r">角の二等分線 ＋ A の垂線</td></tr>
<tr><td><b>75°</b>（＝90°と60°のまん中）</td><td>90°の線と60°の線の間を2等分</td><td class="r">垂線＋正三角形＋角の二等分線</td></tr>
<tr><td>辺 BC を底辺とする<b>高さ</b></td><td>A から直線 BC に垂直な線</td><td class="r">A から BC への垂線（BC をのばす）</td></tr></table>
{legend()}
'''
E1 += f'''
<h2><span class="u">5章-9</span> 垂直二等分線を使う（折り目）</h2>
<div class="ex"><span class="q">長方形 ABCD の紙を、頂点 A と頂点 C が重なるように折る。折り目の線分を作図しなさい。</span></div>
{sc_fold(RECT, "ABCD", 0, 2).frames_html(3, "完成！ 赤い線分 XY が折り目")}
<div class="hint">折り目の上の点は、A と C から同じ距離 → 垂直二等分線。紙の外にはみ出した部分は答えにしない。</div>
'''
E2 = f'''
<h2><span class="u">5章-9</span> 垂直二等分線を使う（円の中心）</h2>
<div class="ex"><span class="q">3点 A、B、C を通る円の中心 O を作図しなさい。</span></div>
{sc_c3(*Q3).frames_html(3, "完成！ 赤い点 O が中心")}
<div class="hint">O は A・B・C から同じ距離。三角形の外に出ることもある。交点をそのまま答える。</div>
'''
E3 = f'''
<h2><span class="u">5章-11</span> 垂線を使う（接線）</h2>
<div class="ex"><span class="q">円 O の周上の点 P を通る、円 O の接線を作図しなさい。</span>　→ 接線は、接点を通る半径に<b>垂直</b>。</div>
{sc_14((95,88),60,-35,"P").frames_html(3, "完成！ 赤い直線が接線")}
<h2><span class="u">5章-11</span> 垂線を使う（鈍角三角形の高さ）</h2>
<div class="ex"><span class="q">△ABC で、辺 BC を底辺としたときの高さ AH を作図しなさい。</span></div>
{sc_h(*QH, "B", (8,145), 110, 45).frames_html(4, "完成！ AH が高さ")}
'''
E4 = f'''
<h2><span class="u">5章-10</span> 角の二等分線を使う（2辺に接する円）</h2>
<div class="ex"><span class="q">∠XOY の辺 OX、OY の両方に接する円のうち、辺 OY 上の点 A で接する円の中心 P を作図しなさい。</span></div>
{sc_tou(False).frames_html(3, "完成！ 赤い点 P が中心")}
<div class="miss"><span class="t">間違えやすい！</span>　A を中心にした円をかく → ×。中心は2本の線の交点 P。</div>
'''
E5 = f'''
<h2><span class="u">5章-10</span> 角の二等分線を使う（75°）</h2>
<div class="ex"><span class="q">∠AOP＝75° となる半直線 OP を作図しなさい。ただし、P は直線 OA の上側とする。</span>　75°＝60°と90°のまん中（45°＝90°の半分、30°＝60°の半分）</div>
{sc_75(False).frames_html(3, "完成！ ∠AOP＝75°")}
'''

U = ["5章-9", "5章-9", "5章-11", "5章-10", "5章-10", "5章-11"]
L = "コンパスと定規で作図しなさい。弧は消さずに残すこと。"
Q = [("長方形 ABCD の紙を、頂点 A と頂点 C が重なるように折る。折り目の線分を作図しなさい。", sc_fold([(30, 40), (30, 150), (210, 150), (210, 40)], "ABCD", 0, 2), "AC を結んで、その垂直二等分線。"),
     ("3点 A、B、C を通る円の中心 O を作図しなさい。", sc_c3(*Q3), "垂直二等分線を2本ひく（AB と BC）。"),
     ("円 O の周上の点 P を通る、円 O の接線を作図しなさい。", sc_14((95,88),60,-35,"P"), "まず OP を P の先までのばす。"),
     ("∠XOY の辺 OX、OY の両方に接する円のうち、辺 OY 上の点 A で接する円の中心 P を作図しなさい。", sc_tou(False), "角の二等分線と、A を通る OY の垂線。"),
     ("∠AOP＝75° となる半直線 OP を作図しなさい。ただし、P は直線 OA の上側とする。", sc_75(False), "90° と 60° をかいて、その間を2等分。"),
     ("△ABC で、辺 BC を底辺としたときの高さ AH を作図しなさい。", sc_h(*QH, "B", (8,145), 110, 45), "辺 CB を B の先までのばしてから垂線。")]
QA = [("赤い線分 XY", "AC そのものをかく × → 折り目は AC に垂直"),
      ("赤い点 O", "三角形の中にあるとは限らない → 交点をそのまま答える"),
      ("赤い直線（接線）", "O から P への線だけ × → 接線は OP に垂直"),
      ("赤い点 P", "A を中心にした円をかく × → 中心は P"),
      ("赤い半直線 OP", "30°の線を2等分して15° × → 75°は 60°と90°のまん中"),
      ("赤い線分 AH", "辺 BC の中に H をとる × → 鈍角のときは外")]
TT = [("△ABC の紙を、頂点 B と頂点 C が重なるように折る。折り目の線分を作図しなさい。", sc_fold(TRI, "ABC", 1, 2)),
      ("3点 A、B、C を通る円の中心 O を作図しなさい。", sc_c3(*T3)),
      ("円 O の周上の点 P を通る、円 O の接線を作図しなさい。", sc_14((130,90),60,160,"P")),
      ("∠XOY の辺 OX、OY の両方に接する円のうち、辺 OX 上の点 A で接する円の中心 P を作図しなさい。", sc_tou(True)),
      ("∠AOP＝75° となる半直線 OP を作図しなさい。ただし、P は直線 OA の上側とする。", sc_75(True)),
      ("△ABC で、辺 BC を底辺としたときの高さ AH を作図しなさい。", sc_h(*TH, "C", (232,145), 110, 45))]
TA = [("赤い線分", "BC の中点だけをとる × → 線分をかく"),
      ("赤い点 O", "AC の中点を O にする × → 3点から等しい距離"),
      ("赤い直線（接線）", "P を通らない線 × → 接点は P"),
      ("赤い点 P", "OY の垂線をひく × → A は OX の上"),
      ("赤い半直線 OP", "A の反対側に作る × → ∠AOP は A の側から測る"),
      ("赤い線分 AH", "辺 BC の中で止める × → 鈍角のときは外（C の先）")]

if __name__ == "__main__":
    make(NAME, TITLE, U, [("解説①", E1), ("解説②", E2), ("解説③", E3), ("解説④", E4), ("解説⑤", E5)],
         Q, QA, [], TT, TA, [], [15, 15, 15, 20, 20, 15], [1, 2, 3, 4, 5, 3], L)
