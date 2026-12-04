# -*- coding: utf-8 -*-
# 2025年度 第2回 数学：ステップごとの図
import math
from seigen import M, MR, calc, table
from svgfig import Fig, onc
from vis import *
from ss_s2026_1 import sorted_cards
from s2025_2 import D5, D10

C = calc

def cir(step):
    f = Fig(-1.3, 1.3, -1.25, 1.25, 44)
    O = (0, 0); Pp = onc(O, 1, 100); L = onc(O, 1, 190); B = onc(O, 1, 265); R1 = onc(O, 1, 45); R2 = onc(O, 1, -30)
    if step == 1: f.arc(O, 1, 190, 330, "#1F4E79", 0.1, fill="#e8f0f8")
    f.circle(O, 1)
    for p, q in [(Pp, L), (Pp, B), (O, L), (O, R2), (R1, B), (R1, R2)]:
        f.line(p, q)
    if step in (1, 3): f.line(Pp, R2, RED, 1.6, "4,3")
    if step == 1:
        sarc(f, O, L, R2, 0.22, BLUE); f.text(O, "140°", 4, 22, BLUE, 9, True)
        sarc(f, Pp, L, R2, 0.3, RED); f.text(Pp, "70°", 4, 30, RED, 9, True)
    if step == 2:
        f.line(Pp, R2, GREEN, 1.6, "4,3")
        sarc(f, R1, B, R2, 0.3, GREEN); f.text(R1, "38°", -4, 30, GREEN, 9, True)
        sarc(f, Pp, B, R2, 0.42, GREEN); f.text(Pp, "38°", 22, 34, GREEN, 9, True)
    if step == 3:
        sarc(f, Pp, L, B, 0.25, RED); f.text(Pp, "x", -8, 26, RED, 11, True)
    f.dot(O)
    for p, t, dx, dy in [(Pp, "P", 0, -9), (L, "L", -9, 0), (B, "B", 0, 10), (R1, "Q", 7, -6), (R2, "R", 8, 6), (O, "O", 0, -8)]:
        f.text(p, t, dx, dy, size=10, bold=True)
    return f.svg()

def sq(step):
    f = Fig(-5, 70, -8, 52, 46)
    A, B, Cc, D = (0, 0), (45, 0), (45, 45), (0, 45); r = 45 * 2 ** 0.5; E = (r, 0)
    if step >= 3:
        f.arc(A, r, 0, 45, ORANGE, 1.4, fill="#fff4e5")
    if step >= 3: f.poly([A, Cc, E], fill=YEL if step == 3 else "#e8f0f8", col="none")
    f.poly([A, B, Cc, D], fill="none", col="#222", w=1.4)
    f.line(A, Cc, RED, 2)
    if step >= 3:
        f.line(A, E, "#222", 1.4); f.line(Cc, E, "#222", 1.4); f.line(Cc, B, BLUE, 2, "3,3")
    for p, t, dx, dy in [(A, "A", -8, 6), (B, "B", 0, 10), (Cc, "C", 6, -6), (D, "D", -8, -4)]:
        f.text(p, t, dx, dy, bold=True)
    if step >= 3: f.text(E, "E", 6, 8, bold=True)
    f.text((22, 0), "a＝45", 0, 10, BLUE, 9, True); f.text((20, 24), "r", -6, -4, RED, 11, True)
    if step >= 3: f.text((8, 3), "45°", 6, -6, ORANGE, 9, True)
    if step == 4: f.text((54, 12), "斜線部", 0, 0, RED, 9, True)
    return f.svg()

def cont(step):
    s = S3((-0.8, 9.0), (-0.8, 12.6), 40)
    h = 3
    A, B, Cc, D = (0, 0, h), (6, 0, h), (6, 6, h), (0, 6, h)
    E, F, G, H = (0, 0, h + 6), (6, 0, h + 6), (6, 6, h + 6), (0, 6, h + 6)
    O = (3, 3, 0); Hh = (3, 3, h)
    if step == 1: s.poly([O, A, Hh], fill=YEL)
    if step == 2:
        s.poly([O, A, B], fill="#e8f0f8", op=0.6); s.poly([A, B, F, E], fill="#eef7ee", op=0.5)
    if step == 3:
        s.poly([O, A, B], fill="#cfe3f5", op=0.8)
        w = h + 2
        s.poly([(0, 0, w), (6, 0, w), (6, 0, h), (0, 0, h)], fill="#cfe3f5", op=0.8)
        s.poly([(0, 0, w), (6, 0, w), (6, 6, w), (0, 6, w)], fill="#9fc5e8", op=0.6)
    for p, q in [(A, B), (B, Cc), (E, F), (F, G), (G, H), (H, E), (A, E), (B, F), (Cc, G), (O, A), (O, B), (O, Cc)]:
        s.seg(p, q)
    for p, q in [(Cc, D), (D, A), (D, H), (O, D)]:
        s.seg(p, q, "#333", 1.1, True)
    if step == 1:
        s.seg(O, Hh, RED, 2); s.seg(A, Hh, ORANGE, 2)
    for p, t, dx, dy in [(A, "A", -8, 2), (B, "B", 8, 6), (Cc, "C", 8, 0), (D, "D", -7, -4), (O, "O", 0, 10), (E, "E", -8, 0), (F, "F", 8, 4), (G, "G", 8, 0), (H, "H", -8, -2)]:
        s.pt(p, t, dx, dy, dot=False)
    if step == 3: s.txt((6, 0, h + 1), "2cm", RED, 9, 16, 0)
    return s.svg()

P2 = lambda extra: plane((-4, 5), (-1, 17), 40, [("curve", lambda x: x * x, -4, 4.2, BLUE)] + extra)

SS = {
("Ⅰ", "(i)"): [
 ("わり算を分数にして先に計算", [C([(r"\dfrac{48}{-3}=-16", "")])], '<span class="card c1">＋ を － でわる</span><span class="arrow">→</span><span class="card c4">－16</span>'),
 ("ひき算をたし算に直す", [C([(r"-9-(-16)=-9+16=7", "")])], numline(-10, 8, -9, 7, step=1, note="＋16", show=[-10, -5, 0, 5])),
],
("Ⅰ", "(ii)"): [
 ("－3(x－3y) をはずす", ["－3 を両方にかける。"], dist("－3", ["x", "－3y"], ["－3x", "＋9y"])),
 ("同類項をまとめる", [C([(r"7x-y-3x+9y=4x+8y", "")])], tiles([("x の項", "c1", ["7x", "－3x"]), ("y の項", "c2", ["－y", "＋9y"])], "4x＋8y")),
],
("Ⅰ", "(iii)"): [
 ("√ の中をはしご算で小さくする", ["32・50・18 をそれぞれ ○√2 にする。2√50＝2×5√2＝10√2。"],
  ladder(32) + "<hr style='border:0;border-top:0.6pt dashed #ccc;margin:1mm 0'>" + ladder(50, 2) + "<hr style='border:0;border-top:0.6pt dashed #ccc;margin:1mm 0'>" + ladder(18), True),
 ("√2 どうしをまとめる", [C([(r"4\sqrt{2}+10\sqrt{2}-3\sqrt{2}=11\sqrt{2}", "")])], tiles([("√2 の項", "c1", ["4√2", "＋10√2", "－3√2"])], "11√2")),
],
("Ⅰ", "(iv)"): [
 ("2乗・3乗を先に計算", [C([(r"(-4xy^2)^2=16x^2y^4", ""), (r"(2x^2y)^3=8x^6y^3", "")])], flow("(－4xy²)² → －×－＝＋、4²＝16", "(2x²y)³ → 2³＝8、x⁶、y³")),
 ("1つの分数にして約分", [C([(r"\dfrac{16x^2y^4\times3x^7y}{8x^6y^3}=6x^3y^2", "")])], expo([["数", M(r"\dfrac{16\times3}{8}"), "{{6}}"], ["x", "2＋7－6", "{{x³}}"], ["y", "4＋1－3", "{{y²}}"]], ("", "計算", "結果"))),
],
("Ⅰ", "(v)"): [
 ("3でくくる", [C([(r"3x^2-3x-60=3(x^2-x-20)", "")])], flow("3x²　3x　60", "どれも 3 でわれる", "3(x²－x－20)")),
 ("かけて－20、たして－1", [C([(r"=3(x-5)(x+4)", "")])], pairs(-20, -1)),
],
("Ⅰ", "(vi)"): [
 ("( )² の形にする", [C([(r"x^2-6x+9=(x-3)^2", "")])], area(-3, -3, 38)),
 ("x－3 を代入", [C([(r"x-3=\sqrt{2}", ""), (r"(\sqrt{2})^2=2", "")])], '<span class="card c1">x－3＝(3＋√2)－3＝√2</span><br>(√2)²＝<span class="r">2</span>'),
],
("Ⅰ", "(vii)"): [
 ("a・b・c を書き出す", [], coef("1", "－6", "1")),
 ("代入して √ を小さく", [C([(r"x=\dfrac{6\pm\sqrt{36-4}}{2}=\dfrac{6\pm\sqrt{32}}{2}", "")])], ladder(32)),
 ("2で約分", [C([(r"\dfrac{6\pm4\sqrt{2}}{2}=3\pm2\sqrt{2}", "")])], flow("6 も 4√2 も 2 でわれる", "{{3±2√2}}")),
],
("Ⅰ", "(viii)"): [
 ("x の係数をそろえる", ["上の式を2倍する。"], eqs([("①×2", "[[2x]]＋8y＝26", ""), ("②", "[[2x]]＋3y＝16", "ひく"), ("", "5y＝10 → {{y＝2}}", "")])),
 ("x を求める", [C([(r"x+8=13\ \to\ x=5", "")])], eqs([("①", "x＋4×[[2]]＝13", ""), ("", "{{x＝5}}", "")])),
],
("Ⅰ", "(ix)"): [
 ("中心角140° → 円周角70°", ["弧LR（下側）の中心角は140°。同じ弧の円周角 ∠LPR は半分の70°。"], cir(1)),
 ("同じ弧の円周角は等しい", ["弧BR の円周角：∠BPR＝∠BQR＝38°。"], cir(2)),
 ("ひき算で x", [C([(r"x=70^\circ-38^\circ=32^\circ", "")])], cir(3)),
],
("Ⅰ", "(x)"): [
 ("和が5の倍数（5・10）", ["5：4通り、10：3通り → 7通り。"], D5),
 ("和が2けた（10以上）", ["10：3通り、11：2通り、12：1通り → 6通り。", C([(r"\dfrac{7}{36}>\dfrac{6}{36}", "")]), "p＞q → ①"], D10),
],
("Ⅰ", "(xi)"): [
 ("1年生の中央値", ["7人 → 4番目＝20。"], sorted_cards([17, 18, 19, 20, 22, 23, 24], (4,))),
 ("2年生の中央値から a", ["2年は20＋2＝22。8人 → 4番目と5番目の平均。", C([(r"\dfrac{21+a}{2}=22\ \to\ a=23", "")])], sorted_cards([19, 20, 20, 21, "a", 24, 25, 25], (4, 5))),
],
("Ⅰ", "(xii)"): [
 ("点の x・y を代入", [C([(r"-4=2a+2\ \to\ a=-3", "")])], plane((-1, 3), (-5, 3), 30, [("line", (-1, 5), (2.33, -5), BLUE), ("pt", (0, 2), "2", -9, 0), ("pt", (2, -4), "(2,－4)", -20, 4, RED)])),
],
("Ⅱ", "Ⅱ"): [
 ("2025 を素因数分解して a", ["2025＝3⁴×5²＝(3²×5)²＝45² → a＝45"], ladder(2025)),
 ("対角線 r を三平方で", [C([(r"r^2=a^2+a^2=2a^2\ \to\ r=45\sqrt{2}", "")])], sq(2)),
 ("おうぎ形 ACE と △ACE", [C([(r"\pi(45\sqrt{2})^2\times\dfrac{45}{360}=\dfrac{2025}{4}\pi", "おうぎ形"), (r"\dfrac{1}{2}\times45\sqrt{2}\times45=\dfrac{2025\sqrt{2}}{2}", "△ACE（高さ CB）")])], sq(3)),
 ("ひき算で斜線部", [C([(r"\dfrac{2025}{4}\pi-\dfrac{2025\sqrt{2}}{2}=\dfrac{2025}{4}(\pi-2\sqrt{2})", "")])], sq(4)),
],
("Ⅲ", "Ⅲ"): [
 ("位の数を文字で表す", ["十の位 t、一の位 u → X＝10t＋u。"], table(["", "十の位", "一の位", "数"], [["X", "t", "u", "10t＋u"], ["入れかえ", "u", "t", "10u＋t"]])),
 ("条件①から u＝2t", [C([(r"4(t+u)=10t+u\ \to\ 3u=6t\ \to\ u=2t", "")])], eqs([("①", "4t＋4u＝10t＋u", ""), ("", "3u＝6t → [[u＝2t]]", "")])),
 ("条件②から t", [C([(r"(10u+t)-(10t+u)=18\ \to\ u-t=2", ""), (r"2t-t=2\ \to\ t=2,\ u=4", "")]), "X＝24（確かめ：4×6＝24、42－24＝18）"],
  '<span class="card c1">十 2</span><span class="card c3">一 4</span> → <span class="r">24</span><br>入れかえ <span class="card c3">4</span><span class="card c1">2</span> → 42'),
],
("Ⅳ", "(i)"): [
 ("交点を求める", [C([(r"x^2=x+2\ \to\ (x+1)(x-2)=0", ""), (r"A(-1,1),\ B(2,4)", "")])], P2([("line", (-3, -1), (4, 6), GREEN), ("pt", (-1, 1), "A", -9, -5, RED), ("pt", (2, 4), "B", 9, 0, RED)])),
 ("y軸で2つに分けて面積", [C([(r"\dfrac{1}{2}\times2\times1+\dfrac{1}{2}\times2\times2=3", "")])], P2([("poly", [(0, 0), (-1, 1), (0, 2)], YEL, ORANGE), ("poly", [(0, 0), (2, 4), (0, 2)], "#e8f0f8", BLUE), ("line", (-3, -1), (4, 6), GREEN), ("pt", (-1, 1), "A", -9, -5), ("pt", (2, 4), "B", 9, 0), ("pt", (0, 2), "2", -8, -4)])),
],
("Ⅳ", "(ii)"): [
 ("長さの比＝x座標の大きさの比", ["AC：CB＝3：4 → A の x＝－3k、B の x＝4k。"], P2([("line", (-4, 8), (5, 17), GREEN), ("pt", (-3, 9), "A", -9, -4, RED), ("pt", (4, 16), "B", 9, 0, RED), ("pt", (0, 12), "C", -9, -4), ("seg", (-3, 9), (-3, 0), GRAY, 1, "3,3"), ("seg", (4, 16), (4, 0), GRAY, 1, "3,3"), ("txt", (-1.5, 1), "3", RED, 10), ("txt", (2, 1), "4", RED, 10)])),
 ("交点の x を代入して k と b", [C([(r"(-3k)^2=-3k+b,\ \ (4k)^2=4k+b", ""), (r"9k^2+3k=16k^2-4k\ \to\ k=1", ""), (r"b=9+3=12", "")])], eqs([("A", "9k²＝－3k＋b", ""), ("B", "16k²＝4k＋b", "ひく"), ("", "7k²－7k＝0 → {{k＝1}}", ""), ("", "{{b＝12}}", "")])),
],
("Ⅴ", "(i)"): [
 ("△OAH で三平方", [C([(r"AH=\dfrac{6\sqrt{2}}{2}=3\sqrt{2}", "対角線の半分"), (r"OH=\sqrt{(3\sqrt{3})^2-(3\sqrt{2})^2}=3", "")])], cont(1)),
],
("Ⅴ", "(ii)"): [
 ("立方体＋四角すい", [C([(r"6^3=216", "立方体"), (r"\dfrac{1}{3}\times36\times3=36", "四角すい"), (r"216+36=252", "")])], cont(2)),
],
("Ⅴ", "(iii)"): [
 ("まず四角すいが満たされる", [C([(r"108-36=72", "立方体部分の水")])], cont(3)),
 ("立方体部分の水の高さ", [C([(r"\dfrac{72}{36}=2", "底面積36"), (r"3+2=5", "O から水面まで")])], flow("四角すいの高さ 3cm", "＋ 立方体部分 2cm", "{{5cm}}")),
],
}
