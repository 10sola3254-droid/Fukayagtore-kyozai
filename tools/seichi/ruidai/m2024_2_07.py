# -*- coding: utf-8 -*-
# 類題プリント 2024年度 第2回 数学 大問Ⅵ（正四角すい）
import math
from rcommon import *
from fig5 import solid, flat, RED, NAVY, GRN, K

META = META(2024, 2, "数学", "大問Ⅵ", "正四角すい")

s2 = math.sqrt(2)
PV = {k: tuple(3 * c for c in v) for k, v in dict(A=(0, 0, 0), B=(2, 0, 0), C=(2, 2, 0), D=(0, 2, 0), O=(1, 1, s2), H=(1, 1, 0)).items()}
PE = [("O", "A"), ("O", "B"), ("O", "C"), ("A", "B"), ("B", "C")]
PH = [("A", "D"), ("D", "C"), ("O", "D")]
PL = [("A", -12, 2), ("B", 8, 10), ("C", 12, 0), ("D", -10, -6), ("O", 0, -11)]
def pyr(mode="", w=50, e="4", b=None):
    if mode == "ac":
        return solid(PV, PE, PH, w, faces=[(["A", "B", "C", "D"], "#FFF6D5")], red=[("A", "C")], labels=PL)
    if mode == "oah":
        return solid(PV, PE, PH, w, faces=[(["O", "A", "H"], "#FFE08A")], red=[("O", "H")], dashred=[("A", "H")], labels=PL + [("H", 10, 4)], rmarks=[("H", "O", "A")])
    if mode == "vol":
        return solid(PV, PE, PH, w, faces=[(["A", "B", "C", "D"], "#D6E4F7")], red=[("O", "H")], labels=PL + [("H", 10, 4)])
    return solid(PV, PE, PH, w, labels=PL, dims=[("A", "B", b or e, -4, 14, NAVY), ("O", "C", e, 10, -4, NAVY)])
def sq(s, w=30):
    return flat(dict(A=(0, 0), B=(6, 0), C=(6, 6), D=(0, 6)), [["A", "B", "C", "D"]], w, red=[("A", "C")],
                labels=[("A", -10, 6), ("B", 10, 6), ("C", 10, -6), ("D", -10, -6)], dims=[("A", "B", s, 0, 14, NAVY), ("B", "C", s, 12, 0, NAVY), ("A", "C", "?", -12, -6, RED)],
                fill="#FFF6D5", rmarks=[("B", "A", "C")])
def tri(ah, oa, w=30):
    return flat(dict(A=(0, 0), H=(4.24, 0), O=(4.24, 4.24)), [["A", "H", "O"]], w, red=[("O", "H")], rmarks=[("H", "A", "O")],
                labels=[("A", -10, 4), ("H", 10, 6), ("O", 8, -8)], dims=[("A", "H", ah, 0, 14, NAVY), ("A", "O", oa, -14, -6, NAVY), ("H", "O", "?", 12, 0, RED)])

# ---------------- A 型の確認
QA1 = QA(1, "正方形の対角線", "直角二等辺三角形で三平方の定理", "1辺の長さが 5 の正方形 ABCD がある。", ["対角線 AC の長さは［ア］$\\sqrt{［イ］}$ である。"], space=60)
AA1 = PG("三平方の定理", "A 型の確認①", "正方形の対角線", "1辺 5 の正方形の対角線 AC", r"$5\sqrt{2}$", ans_note="（ア 5　イ 2）",
  blocks=[F_SANHEI(),
          ST("△ABC で三平方の定理", SIDE(L((r"AC^2=5^2+5^2=25+25=50", ""), (r"AC=\sqrt{50}=5\sqrt{2}", "50＝5×5×2")), FIG(sq("5", 34)), "38%")),
          G("正方形の対角線は 1辺 × √2"),
          MISS(("$AC=5+5=10$", "ななめの長さは、2乗してたしてから √"))])

QA2 = QA(2, "正四角すいの高さ", "頂点 O から底面のまん中 H へ", "底面が1辺 6 の正方形 ABCD で、側面の辺 OA、OB、OC、OD がすべて 5 の正四角すい O-ABCD がある。",
         ["この正四角すいの高さは $\\sqrt{［ウ］}$ である。"], space=60, fig=pyr(w=48, e="5", b="6"))
AA2 = PG("空間図形・三平方の定理", "A 型の確認②", "正四角すいの高さ", "底面1辺 6、側面の辺 5 の正四角すいの高さ", r"$\sqrt{7}$", ans_note="（ウ 7）",
  blocks=[ST("底面の対角線の半分 AH", SIDE(L((r"AC=6\sqrt{2}", "正方形の対角線は1辺×√2"), (r"AH=6\sqrt{2}\div2=3\sqrt{2}", "H は対角線のまん中")), FIG(pyr("oah", 50)), "46%")),
          ST("△OAH で三平方の定理", SIDE(L((r"OH^2=OA^2-AH^2", "斜辺は OA"), (r"=5^2-(3\sqrt{2})^2=25-18=7", "(3√2)²＝9×2＝18"), (r"OH=\sqrt{7}", "")), FIG(tri("3√2", "5", 32)), "36%")),
          MISS(("$OH^2=5^2+(3\\sqrt{2})^2$", "斜辺は OA。たすのではなく、ひく"))])

# ---------------- B 類題
LEAD = "図で、四角すい OABCD は、側面の1辺が 4 の正三角形でつくられた正四角すいである。次の問いに答えなさい。"
QB1 = QB("正四角すい", LEAD, [
    ("(i)", "底面 ABCD の対角線 AC の長さは［ア］$\\sqrt{［イ］}$ である。"),
    ("(ii)", "四角すい OABCD の高さは［ウ］$\\sqrt{［エ］}$ である。"),
    ("(iii)", "四角すい OABCD の体積は $\\dfrac{［オ］［カ］\\sqrt{［キ］}}{［ク］}$ である。")], fig=pyr(w=62), space=30)

B = []
B.append(PG("空間図形・三平方の定理", "B 類題(i)", "底面の対角線", "1辺 4 の正方形 ABCD の対角線 AC", r"$4\sqrt{2}$", ans_note="（ア 4　イ 2）",
  blocks=[ST("AC は底面の正方形の対角線",
             SIDE(FIG(pyr("ac", 50)), FIG(sq("4", 30), "底面を真上から見る") + L((r"AC^2=4^2+4^2=32", "△ABC で三平方"), (r"AC=\sqrt{32}=4\sqrt{2}", "32＝4×4×2")), "50%")),
          MISS(("AC を 4＋4＝8", "ななめの長さは2乗してたしてから √"))]))
B.append(PG("空間図形・三平方の定理", "B 類題(ii)", "正四角すいの高さ", "正四角すい OABCD の高さ OH", r"$2\sqrt{2}$", ans_note="（ウ 2　エ 2）",
  blocks=[ST("高さ OH と直角三角形 OAH", SIDE(FIG(pyr("oah", 50)), P("O から底面に下ろした垂線の足 H は、対角線の交点（まん中）。")
               + L((r"AH=4\sqrt{2}\div2=2\sqrt{2}", "AC の半分")) + P("OA＝4（正三角形の1辺）"), "50%")),
          ST("△OAH をぬき出して三平方の定理", SIDE(FIG(tri("2√2", "4", 32), "直角は H"),
               L((r"OH^2=OA^2-AH^2", "斜辺は OA"), (r"=4^2-(2\sqrt{2})^2=16-8=8", "(2√2)²＝4×2＝8"), (r"OH=\sqrt{8}=2\sqrt{2}", "8＝2×2×2")), "36%")),
          MISS(("高さを OA の 4", "OA はななめの辺。高さは底面に垂直な OH"))]))
B.append(PG("空間図形", "B 類題(iii)", "正四角すいの体積", "正四角すい OABCD の体積", r"$\dfrac{32\sqrt{2}}{3}$", ans_note="（オ 3　カ 2　キ 2　ク 3）",
  blocks=[          ST("底面積と高さ", SIDE(FIG(pyr("vol", 50)), P("底面（青）：$4\\times4=16$") + P("高さ OH：$2\\sqrt{2}$（(ii)）"), "50%")),
          ST("すいの体積の公式", L((r"V=16\times2\sqrt{2}\times\dfrac{1}{3}=\dfrac{32\sqrt{2}}{3}", "底面積×高さ×$\\dfrac{1}{3}$"))),
          MISS((r"$32\sqrt{2}$", "「すい」は必ず $\\dfrac{1}{3}$ をかける"))]))
cont(B, {"B 類題(iii)"})

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
CHECK = {"sqrt(50)": "5*sqrt(2)", "sqrt(25-(3*sqrt(2))**2)": "sqrt(7)", "sqrt(32)": "4*sqrt(2)", "sqrt(16-(2*sqrt(2))**2)": "2*sqrt(2)", "16*2*sqrt(2)/3": "32*sqrt(2)/3"}
