# -*- coding: utf-8 -*-
# 2024年度 第2回 数学：ステップごとの図
import math
from seigen import M, MR, calc, table
from svgfig import Fig, inter
from vis import *
from s2024_2 import D12

C = calc

def vfig(a1, a2, given, step, w=50):
    """l の上の2点から下へのびる2本の直線が m の下で交わる（内角 a1・a2）"""
    f = Fig(-1, 11, -0.6, 5.6, w)
    L1, L2 = (2, 4.5), (8.5, 4.5)
    d1, d2 = math.radians(-a1), math.radians(180 + a2)
    X = inter(L1, (L1[0] + math.cos(d1), L1[1] + math.sin(d1)), L2, (L2[0] + math.cos(d2), L2[1] + math.sin(d2)))
    if step == 3: f.poly([L1, L2, X], fill=YEL)
    f.line((-1, 4.5), (11, 4.5)); f.line((-1, 2.4), (11, 2.4))
    f.line((L1[0] - 1.2 * math.cos(d1), L1[1] - 1.2 * math.sin(d1)), X); f.line((L2[0] - 1.2 * math.cos(d2), L2[1] - 1.2 * math.sin(d2)), X)
    f.text((-0.7, 4.5), "l", 0, -7, "#222", 10, True); f.text((-0.7, 2.4), "m", 0, -7, "#222", 10, True)
    f.text(L1, given[0], -24, 12, "#777", 8.5); f.text(L2, given[1], 18, -10, "#777", 8.5)
    if step >= 1:
        sarc(f, L1, (11, 4.5), X, 0.6, BLUE); f.text(L1, f"{a1}°", 22, 10, BLUE, 9, True)
    if step >= 2:
        sarc(f, L2, (-1, 4.5), X, 0.6, GREEN); f.text(L2, f"{a2}°", -22, 10, GREEN, 9, True)
    if step == 3:
        sarc(f, X, L1, L2, 0.5, RED); f.text(X, "x", 0, -18, RED, 11, True)
    return f.svg()

PT = dict(A=(170, 150), Bt=(230, 80), Cr=(480, 80), D=(230, 340), E=(490, 335), F=(310, 385))
def star(step):
    p = {k: (v[0] / 100, -v[1] / 100) for k, v in PT.items()}
    f = Fig(1.4, 5.2, -4.2, -0.5, 44)
    Y = inter(p["Bt"], p["E"], p["Cr"], p["F"])
    if step in (1, 3): f.poly([p["Bt"], p["F"], Y], fill=YEL)
    if step in (2, 3): f.poly([p["A"], p["Cr"], Y, p["E"], p["D"]], fill="#e8f0f8" if step == 2 else "#eef7ee", op=0.8)
    for a, b in [("Bt", "F"), ("Bt", "E"), ("Cr", "F"), ("A", "Cr"), ("A", "D"), ("D", "E")]:
        f.line(p[a], p[b])
    f.dot(Y, RED); f.text(Y, "y", 10, 2, RED, 10, True)
    if step in (1, 3):
        for k in ("Bt", "F"): f.dot(p[k], ORANGE, 3.4)
    if step in (2, 3):
        for k in ("A", "Cr", "E", "D"): f.dot(p[k], BLUE, 3.4)
    return f.svg()

L4 = lambda extra: plane((-4, 4), (-1, 7), 42, [("line", (-3.5, -1), (0.5, 7), GREEN), ("line", (-4, 7), (4, -1), BLUE)] + extra)

def slider(sel):
    objs = []
    for a, col in [(1, BLUE), (2.5, BLUE), (-1, GREEN), (-2.5, GREEN), (5, RED), (-5, RED)]:
        if sel is None or a in sel:
            objs.append(("curve", (lambda k: (lambda x: k * x * x))(a), -2.5, 2.5, col, 1.6 if abs(a) == 5 else 1.2))
            if sel is not None or abs(a) == 5:
                y = 4.6 if a > 0 else -4.6
                objs.append(("txt", ((y / a) ** 0.5 + 0.35, y), f"a＝{a:g}".replace("-", "－"), col, 8.5))
    return plane((-3, 3), (-5.5, 5.5), 40, objs)

def pyr(step):
    h = 2 ** 0.5
    s = S3((-0.6, 3.2), (-0.6, 2.4), 40)
    A, B, Cc, D = (0, 0, 0), (2, 0, 0), (2, 2, 0), (0, 2, 0); O = (1, 1, h); H = (1, 1, 0)
    if step == 1: s.poly([A, B, Cc, D], fill="#e8f0f8")
    if step == 2: s.poly([O, A, H], fill=YEL)
    for p, q in [(A, B), (B, Cc), (O, A), (O, B), (O, Cc)]:
        s.seg(p, q)
    for p, q in [(A, D), (D, Cc), (O, D)]:
        s.seg(p, q, "#333", 1.1, True)
    if step == 1: s.seg(A, Cc, RED, 2)
    if step == 2: s.seg(O, H, RED, 2); s.seg(A, H, ORANGE, 2); s.pt(H, "H", 6, 8)
    for p, t, dx, dy in [(A, "A", -7, 6), (B, "B", 6, 8), (Cc, "C", 8, 0), (D, "D", -7, -4), (O, "O", 0, -9)]:
        s.pt(p, t, dx, dy, dot=False)
    return s.svg()

SS = {
("Ⅰ", "(i)"): [
 ("わり算を分数にして先に計算", [C([(r"\dfrac{12}{-3}=-4", "")])], '<span class="card c1">＋ を － でわる</span><span class="arrow">→</span><span class="card c4">－4</span>'),
 ("ひき算をたし算に直す", [C([(r"6-(-4)=6+4=10", "")])], numline(5, 11, 6, 10, note="＋4")),
],
("Ⅰ", "(ii)"): [
 ("－(2b－a) をはずす", [], dist("－", ["2b", "－a"], ["－2b", "＋a"])),
 ("同類項をまとめる", [C([(r"a-2b-2b+a=2a-4b", "")])], tiles([("a の項", "c1", ["a", "＋a"]), ("b の項", "c2", ["－2b", "－2b"])], "2a－4b")),
],
("Ⅰ", "(iii)"): [
 ("√ の中をはしご算で小さくする", ["2√28 は 2×2√7＝4√7。"], ladder(63) + "<hr style='border:0;border-top:0.6pt dashed #ccc;margin:1mm 0'>" + ladder(28, 2), True),
 ("√7 どうしをまとめる", [C([(r"3\sqrt{7}+4\sqrt{7}-5\sqrt{7}=2\sqrt{7}", "")])], tiles([("√7 の項", "c1", ["3√7", "＋4√7", "－5√7"])], "2√7")),
],
("Ⅰ", "(iv)"): [
 ("2乗を先に、分数でわる → 逆数をかける", [C([(r"4a^4b^2\times\dfrac{1}{6a^3b^4}\times3a^2b^4", "")])], flow("(－2a²b)²＝4a⁴b²", "6a³b⁴ でわる → 分母へ", M(r"\dfrac{1}{3a^2b^4}") + " でわる → 3a²b⁴ をかける")),
 ("約分", [C([(r"\dfrac{12a^6b^6}{6a^3b^4}=2a^3b^2", "")])], expo([["数", M(r"\dfrac{4\times3}{6}"), "{{2}}"], ["a", "4＋2－3", "{{a³}}"], ["b", "2＋4－4", "{{b²}}"]], ("", "計算", "結果"))),
],
("Ⅰ", "(v)"): [
 ("－2 でくくる", [C([(r"-2x^2+2x+12=-2(x^2-x-6)", "")]), "－ でくくると中の符号は反対。"], flow("－2x²　＋2x　＋12", "－2(x²　－x　－6)")),
 ("かけて－6、たして－1", [C([(r"=-2(x+2)(x-3)", "")])], pairs(-6, -1)),
],
("Ⅰ", "(vi)"): [
 ("因数分解する", [C([(r"x^2-11x-26=(x-13)(x+2)", "")])], pairs(-26, -11)),
 ("x＝23 を代入", [C([(r"10\times25=250", "")])], '<span class="card c1">x－13＝10</span>×<span class="card c3">x＋2＝25</span><br>＝<span class="r">250</span>'),
],
("Ⅰ", "(vii)"): [
 ("2乗して9 → ±3", [C([(r"x-17=\pm3", "")])], numline(13, 21, 17, 20, note="＋3")),
 ("2つの解", [C([(r"x=17-3=14,\ \ x=17+3=20", "")])], numline(13, 21, 17, 14, note="－3")),
],
("Ⅰ", "(viii)"): [
 ("x の係数を12にそろえる", [], eqs([("上×3", "[[12x]]＋21y＝－3", ""), ("下×4", "[[12x]]＋16y＝12", "ひく"), ("", "5y＝－15 → {{y＝－3}}", "")])),
 ("x を求める", [C([(r"3x-12=3\ \to\ x=5", "")])], eqs([("", "3x＋4×([[－3]])＝3", ""), ("", "{{x＝5}}", "")])),
],
("Ⅰ", "(ix)"): [
 ("124° のとなりの角", [C([(r"180^\circ-124^\circ=56^\circ", "")])], vfig(56, 43, ("124°", "137°"), 1)),
 ("137° のとなりの角", [C([(r"180^\circ-137^\circ=43^\circ", "")])], vfig(56, 43, ("124°", "137°"), 2)),
 ("三角形の内角の和", [C([(r"x=180^\circ-56^\circ-43^\circ=81^\circ", "")])], vfig(56, 43, ("124°", "137°"), 3)),
],
("Ⅰ", "(x)"): [
 ("積が12の組を表で数える", ["(2,6)(6,2)(3,4)(4,3) の4通り。", C([(r"\dfrac{4}{36}=\dfrac{1}{9}", "")])], D12),
],
("Ⅱ", "Ⅱ"): [
 ("交点 Y でできる三角形", ["上の頂点と下の頂点の印2つは、Y をふくむ三角形の角。", "→ 2つの和＝180°－y"], star(1)),
 ("へこんだ五角形", ["残り4つの印は、Y がへこんだ五角形の角。内角の和540°、Y の内角は 360°－y。", "→ 4つの和＝540°－(360°－y)＝180°＋y"], star(2)),
 ("合計する", [C([(r"(180^\circ-y)+(180^\circ+y)=360^\circ", "")])], star(3)),
],
("Ⅲ", "Ⅲ"): [
 ("食塩の量を出す", [C([(r"300\times\dfrac{8}{100}=24", "はじめ"), (r"400\times\dfrac{13}{100}=52", "あと")])],
  segbar([("はじめ", [(24, "食塩24", YEL), (276, "水276", "#e8f0f8")]), ("あと", [(52, "食塩52", YEL), (348, "水348", "#e8f0f8")])], total=400)),
 ("加えた水", [C([(r"52-24=28", "加えた食塩"), (r"400-300=100", "加えた全部"), (r"100-28=72", "加えた水")])], segbar([("加えた", [(28, "食塩28", YEL), (72, "水72", "#cfe3f5")])], total=100)),
],
("Ⅳ", "(i)"): [
 ("2つの式を＝でつなぐ", [C([(r"2x+6=-x+3\ \to\ x=-1,\ y=4", "")])], L4([("pt", (-1, 4), "P(－1,4)", -24, -4, RED)])),
],
("Ⅳ", "(ii)"): [
 ("△QOR から △PTR をひく", [C([(r"\triangle QOR=\dfrac{1}{2}\times3\times6=9", ""), (r"\triangle PTR=\dfrac{1}{2}\times3\times1=\dfrac{3}{2}", "")])],
  L4([("poly", [(-3, 0), (0, 0), (0, 6)], "#e8f0f8", BLUE), ("poly", [(-1, 4), (0, 3), (0, 6)], "#fdecec", RED), ("pt", (-1, 4), "P", -9, -4), ("pt", (-3, 0), "Q", -4, 10), ("pt", (0, 6), "R", 8, 0), ("pt", (0, 3), "T", 8, 2)])),
 ("ひき算", [C([(r"9-\dfrac{3}{2}=\dfrac{15}{2}", "")])], L4([("poly", [(-1, 4), (-3, 0), (0, 0), (0, 3)], YEL, ORANGE), ("pt", (-1, 4), "P", -9, -4), ("pt", (-3, 0), "Q", -4, 10), ("pt", (0, 3), "T", 8, 2)])),
],
("Ⅳ", "(iii)"): [
 ("回すと円すいになる", ["半径 OT＝3、高さ OS＝3 の円すい。", C([(r"\dfrac{1}{3}\times\pi\times3^2\times3=9\pi", "")])],
  plane((-1, 4.5), (-3.8, 3.8), 38, [("poly", [(0, 0), (3, 0), (0, 3)], YEL, ORANGE), ("seg", (0, -3), (3, 0), GRAY, 1, "3,3"), ("seg", (0, 3), (0, -3), RED, 1.4, "3,3"), ("pt", (0, 3), "T", -8, 0), ("pt", (3, 0), "S", 0, -9)])),
],
("Ⅴ", "(i)〜(iv)"): [
 ("細さは a の絶対値で決まる", ["絶対値が大きいほど細い。a＝－5→－1 は値は大きくなるが太くなる → (i) ②"], slider((-5, -1))),
 ("y＝ax² と y＝－ax²", ["上下に折り返した形 → x軸について対称 → (ii) ①。a が負で絶対値が大きい → 細い → (iii) ①"], slider((2.5, -2.5))),
 ("a＝0 のとき", ["y＝0 は x軸（直線）で放物線ではない → (iv) ②"], plane((-3, 3), (-2, 2), 34, [("line", (-3, 0), (3, 0), RED, 2.4), ("txt", (1.5, 0.6), "y＝0", RED, 9)])),
],
("Ⅴ", "［41］"): [
 ("a＝－5 は下に開いていちばん細い", ["a＜0 → 下に開く（[4]〜[6]）。絶対値が最大 → いちばん細い → [4]"], slider((-5, -2.5, -1))),
],
("Ⅵ", "(i)"): [
 ("底面の対角線", [C([(r"\sqrt{2^2+2^2}=2\sqrt{2}", "")])], pyr(1)),
],
("Ⅵ", "(ii)"): [
 ("△OAH で三平方", [C([(r"AH=\dfrac{2\sqrt{2}}{2}=\sqrt{2}", ""), (r"OH=\sqrt{2^2-(\sqrt{2})^2}=\sqrt{2}", "")])], pyr(2)),
],
("Ⅵ", "(iii)"): [
 ("体積", [C([(r"\dfrac{1}{3}\times4\times\sqrt{2}=\dfrac{4\sqrt{2}}{3}", "")])], flow("底面 2×2＝4", "高さ √2", "×3分の1")),
],
}
