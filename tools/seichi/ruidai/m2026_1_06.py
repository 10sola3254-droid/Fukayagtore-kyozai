# -*- coding: utf-8 -*-
# 類題プリント 2026年度 第1回 数学 大問Ⅴ（直方体の切断）
from rcommon import *
from fig5 import solid, flat, RED, NAVY, K, YEL

META = META(2026, 1, "数学", "大問Ⅴ", "直方体の切断")

def cub(ab, ad, ae, mode="plain", w=52, dims=True):
    V = dict(E=(0, 0, 0), F=(ab, 0, 0), G=(ab, ad, 0), H=(0, ad, 0), A=(0, 0, ae), B=(ab, 0, ae), C=(ab, ad, ae), D=(0, ad, ae))
    ed = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("A", "E"), ("B", "F"), ("C", "G"), ("E", "F"), ("F", "G")]
    hid = [("E", "H"), ("H", "G"), ("D", "H")]
    labels = [("A", -12, -4), ("B", 4, -12), ("C", 12, -6), ("D", -4, -12), ("E", -12, 8), ("F", 6, 13), ("G", 13, 4), ("H", -13, -4)]
    faces, red, dm = [], [], []
    if dims:
        dm = [("A", "B", str(ab), 0, -9, NAVY), ("B", "C", str(ad), 10, 0, NAVY), ("A", "E", str(ae), -12, 0, NAVY)]
    if mode == "af":
        faces = [(["A", "B", "F", "E"], "#D6E4F7")]; red = [("A", "F")]
    if mode == "sec":
        faces = [(["A", "F", "G", "D"], YEL)]; red = [("A", "F"), ("F", "G"), ("G", "D"), ("D", "A")]
    if mode == "cut":
        faces = [(["A", "E", "F"], "#D6E4F7"), (["A", "F", "G", "D"], YEL)]; red = [("A", "F"), ("D", "G")]
    for face in ("AEF", "DHG", "AEHD", "EFGH", "AFGD"):
        if mode == "f" + face:
            faces = [(list(face), YEL)]
    if mode.startswith("f"):
        ed = [("A", "E"), ("E", "F"), ("A", "F"), ("A", "D"), ("F", "G"), ("D", "G")]
        labels = [l for l in labels if l[0] not in "BC"]
        dm = []
    return solid(V, ed, hid, w=w, faces=faces, red=red, labels=labels, dims=dm)

def tri(a, b, c, names=("A", "E", "F"), w=34):
    """直角三角形（直角は2番目の点）。a＝たて、b＝横、c＝斜辺の文字"""
    V = {names[0]: (0, a), names[1]: (0, 0), names[2]: (b, 0)}
    return flat(V, [list(names)], w=w, rng=(-1.6, b + 2.6, -1.2, a + 1.0), red=[(names[0], names[2])], rmarks=[(names[1], names[0], names[2])],
                labels=[(names[0], -10, -4), (names[1], -10, 8), (names[2], 10, 8)],
                dims=[(names[0], names[1], str(a), -12, 0, NAVY), (names[1], names[2], str(b), 0, 14, NAVY), (names[0], names[2], c, 14, -6, RED)])

def rect(h, wd, names, lh, lw, w=34):
    V = {names[0]: (0, h), names[1]: (0, 0), names[2]: (wd, 0), names[3]: (wd, h)}
    return flat(V, [list(names)], w=w, labels=[(names[0], -10, -4), (names[1], -10, 8), (names[2], 10, 8), (names[3], 10, -4)],
                dims=[(names[0], names[1], lh, -14, 0, NAVY), (names[1], names[2], lw, 0, 14, NAVY)])

# ---------------- A 型の確認
QA1 = QA(1, "直方体の面の対角線", "面をぬき出して三平方",
         "直方体 ABCD-EFGH で、AB＝4、AD＝2、AE＝3 である。", ["線分 AF の長さは［ア］である。"], fig=cub(4, 2, 3, w=60))
AA1 = PG("空間図形・三平方の定理", "A 型の確認①", "直方体の面の対角線", "AB＝4、AD＝2、AE＝3 の直方体で AF の長さ", "5", ans_note="（ア 5）",
  blocks=[F_SANHEI(),
   ST("AF は正面の面 ABFE の対角線", SIDE(FIG(cub(4, 2, 3, "af", w=66)), P("A・E・F で直角三角形 AEF ができる（直角は E）。"), "52%")),
   ST("三角形だけをぬき出して三平方", SIDE(FIG(tri(3, 4, "?")), L((r"AF^2=3^2+4^2=9+16=25", ""), (r"AF=5", "5×5＝25")), "36%")),
   MISS(("AF＝3＋4＝7", "ななめの長さは2乗してたして√"))])

QA2 = QA(2, "三角柱の表面積", "面を1つずつ平らにして数える",
         "底面が、直角をはさむ2辺が 3、4、斜辺が 5 の直角三角形で、高さが 6 の三角柱がある。", ["表面積は［イ］［ウ］である。"])
AA2 = PG("空間図形", "A 型の確認②", "三角柱の表面積", "底面が 3・4・5 の直角三角形、高さ 6 の三角柱", "84", ans_note="（イ 8　ウ 4）",
  blocks=[ST("底面2つ", L((r"\dfrac{1}{2}\times3\times4=6", "直角三角形（底辺×高さ÷2）"), (r"6\times2=12", "上と下の2つ"))),
          ST("側面（長方形3つ）は1枚の長方形にまとめられる",
             SIDE(L((r"(3+4+5)\times6=12\times6=72", "横の長さ＝底面のまわりの長さ")),
                  FIG(rect(6, 12, "PQRS", "6", "3＋4＋5＝12", w=60)), "52%")),
          ST("たす", L((r"12+72=84", "底面2つ＋側面"))),
          MISS(("底面を1つしか数えない", "柱体の底面は上と下の2つ"))])

# ---------------- B 類題
LEAD = "図のような直方体 ABCD-EFGH がある。AB＝3、AD＝3、AE＝5 のとき、次の問いに答えなさい。"
QB1 = QB("直方体の切断", LEAD, [
    ("(i)", "線分 AF の長さは $\\sqrt{［ア］［イ］}$ である。"),
    ("(ii)", "この直方体を4点 A、F、G、D を通る平面で切ったとき、断面の面積は［ウ］$\\sqrt{［エ］［オ］}$ である。"),
    ("(iii)", "(ii) でできる立体 AEF-DHG の表面積は［カ］［キ］＋［ク］$\\sqrt{［ケ］［コ］}$ である。")], fig=cub(3, 3, 5, w=56), space=40)

B = []
B.append(PG("空間図形・三平方の定理", "B 類題(i)", "線分 AF の長さ", LEAD + "<br>(i) AF", r"$\sqrt{34}$", ans_note="（ア 3　イ 4）",
  probfig=cub(3, 3, 5, w=40), pfw="28%",
  blocks=[F_SANHEI(),
   ST("立体の中で AF を見つける", SIDE(FIG(cub(3, 3, 5, "af", w=66), "AF は面 ABFE の対角線"), P("A・E・F で直角三角形 AEF（直角は E）。") + P("AE＝5、EF＝AB＝3"), "52%")),
   ST("三角形 AEF だけにして三平方", SIDE(FIG(tri(5, 3, "?")), L((r"AF^2=5^2+3^2=25+9=34", ""), (r"AF=\sqrt{34}", "34 は同じ数2つに分けられない")), "34%")),
   MISS(("AF＝5＋3＝8", "2乗してたして√"))]))
B.append(PG("空間図形", "B 類題(ii)", "切り口の面積", "(ii) 4点 A、F、G、D を通る平面で切ったときの断面", r"$3\sqrt{34}$", ans_note="（ウ 3　エ 3　オ 4）",
  blocks=[ST("切り口はどの面か", SIDE(FIG(cub(3, 3, 5, "sec", w=66)), P("4点 A、F、G、D を結んだ四角形（黄色）が切り口。"), "55%")),
   ST("辺の長さと角を調べる",
      SIDE(P("AD＝FG＝3（奥行きの辺）") + P("AF＝DG＝$\\sqrt{34}$（(i) と同じ）")
           + P("AD は面 ABFE に垂直 → $\\angle DAF=90^\\circ$ → AFGD は**長方形**"),
           FIG(rect(5.83, 3, "AFGD", "√34", "3", w=36)), "40%")),
   ST("面積", L((r"AF\times AD=\sqrt{34}\times3=3\sqrt{34}", "長方形＝たて×横"))),
   MISS(("正方形だと思って $3\\times3=9$", "AF はななめの長さ √34。辺を1本ずつ確かめる"))]))
B.append(PG("空間図形", "B 類題(iii)", "切ってできた三角柱の表面積", "(iii) 立体 AEF-DHG の表面積", r"$39+3\sqrt{34}$",
  ans_note="（カ 3　キ 9　ク 3　ケ 3　コ 4）", split=3,
  blocks=[ST("立体の形", SIDE(FIG(cub(3, 3, 5, "cut", w=46)), P("立体 AEF-DHG は**三角柱**。面は5つ。"), "52%")),
   ST("△AEF と △DHG", SIDE(FIG(cub(3, 3, 5, "fAEF", w=40, dims=False)), FIG(tri(5, 3, "√34", w=30)) + L((r"\dfrac{1}{2}\times3\times5=\dfrac{15}{2}", "1つぶん"), (r"\dfrac{15}{2}\times2=15", "2つ")), "50%")),
   ST("長方形 AEHD", SIDE(FIG(cub(3, 3, 5, "fAEHD", w=40, dims=False)), FIG(rect(5, 3, "AEHD", "5", "3", w=24)) + L((r"5\times3=15", "")), "50%")),
   ST("正方形 EFGH", SIDE(FIG(cub(3, 3, 5, "fEFGH", w=40, dims=False)), L((r"3\times3=9", "")), "50%")),
   ST("長方形 AFGD（切り口）", SIDE(FIG(cub(3, 3, 5, "fAFGD", w=40, dims=False)), L((r"3\sqrt{34}", "(ii) の答え")), "50%")),
   ST("5つの面をたす",
      TABLE(["面", "△AEF＋△DHG", "AEHD", "EFGH", "AFGD"], [["面積", "15", "15", "9", r"$3\sqrt{34}$"]]),
      L((r"15+15+9+3\sqrt{34}=39+3\sqrt{34}", "√ の項はまとめない"))),
   MISS(("切り口 AFGD を入れ忘れる", "面が5つあるか数えてからたす"))]))

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
CHECK = {"sqrt(5**2+3**2)": "sqrt(34)", "Rational(15,2)*2+15+9": 39, "sqrt(9+16)": 5, "2*6+12*6": 84}
