# -*- coding: utf-8 -*-
# 類題プリント 2026年度 第1回 数学 大問Ⅱ（円と黒板の見え方）
import math
from rcommon import *
from svgfig import Fig
from fig5 import lab, rmark, callout, angtag, fig_tokubetsu, RED, NAVY, GRN, K, YEL

META = META(2026, 1, "数学", "大問Ⅱ", "円と黒板の見え方")

def board(Lb, mode, w=70):
    """黒板 AB（長さ Lb）を上に。mode: c45 / c60 / both / hd / ae"""
    r3 = math.sqrt(3); r2 = math.sqrt(2)
    A, B, H = (-Lb / 2, 0), (Lb / 2, 0), (0, 0)
    O, R1 = (0, -Lb / 2), Lb / r2
    O2, R2 = (0, -Lb / (2 * r3)), Lb / r3
    C, D = (0, -r3 * Lb / 2), (0, -(Lb / 2 + Lb / r2))
    E, F = (-Lb / 2, -Lb / r3), (-Lb / 2, -Lb)
    f = Fig(-Lb * 0.95, Lb * 0.95, -Lb * 1.3, Lb * 0.25, w)
    def s(x):
        return f"{x:g}"
    if mode in ("c45", "both", "hd", "ae"):
        f.circle(O, R1, K if mode == "c45" else "#888", 1.4, None if mode == "c45" else "5,4")
    if mode in ("c60", "both", "hd", "ae"):
        f.circle(O2, R2, K if mode == "c60" else "#888", 1.4, None if mode == "c60" else "5,4")
    f.line(A, B, K, 4)
    lab(f, A, "A", -12, -4, K, 14); lab(f, B, "B", 12, -4, K, 14)
    if mode == "c45":
        P = (O[0] + R1 * math.cos(math.radians(250)), O[1] + R1 * math.sin(math.radians(250)))
        f.line(P, A, NAVY, 1.4); f.line(P, B, NAVY, 1.4)
        angtag(f, P, A, B, Lb * 0.14, "45°", (P[0] - Lb * 0.32, P[1] + Lb * 0.12), NAVY)
        f.poly([O, A, B], fill="#FFE08A", col=K, w=1.6); rmark(f, O, A, B, Lb * 0.06, RED)
        f.dot(O, K, 3); lab(f, O, "O", 12, 8, K, 14); lab(f, P, "P", -8, 14, K, 14)
        f.line(O, A, RED, 3)
        callout(f, (O[0] + 0.2, O[1] + Lb * 0.05), (Lb * 0.62, -Lb * 0.25), ["中心角 90°", "（45°×2）"], RED, 10.5)
        f.text((0, 0), s(Lb), 0, -8, NAVY, 14, True)
    if mode == "c60":
        Q = (O2[0], O2[1] - R2)
        f.line(Q, A, NAVY, 1.4); f.line(Q, B, NAVY, 1.4)
        angtag(f, Q, A, B, Lb * 0.12, "60°", (Q[0] + Lb * 0.3, Q[1] + Lb * 0.05), NAVY)
        f.poly([O2, A, H], fill="#FFE08A", col=K, w=1.6); f.line(O2, B, K, 1.4)
        rmark(f, H, A, O2, Lb * 0.05)
        f.line(O2, A, RED, 3)
        f.dot(O2, K, 3); lab(f, O2, "O'", 14, 6, K, 14); lab(f, Q, "Q", 0, 16, K, 14); lab(f, H, "H", 0, -10, K, 14)
        f.text(((A[0] + H[0]) / 2, 0), s(Lb / 2), 0, -8, NAVY, 14, True)
        callout(f, (O2[0] - Lb * 0.03, O2[1] + Lb * 0.06), (-Lb * 0.72, -Lb * 0.4), ["∠AO'H＝60°", "（120°の半分）"], RED, 10.5)
    if mode == "hd":
        f.line(H, D, K, 1.2, "4,3"); f.line(C, D, RED, 4)
        for p, t in ((C, "C"), (D, "D"), (O, "O"), (O2, "O'")):
            f.dot(p, K, 3); lab(f, p, t, 14, 4, K, 13)
        lab(f, H, "H", 0, -10, K, 14)
        callout(f, C, (-Lb * 0.62, C[1]), ["C：60°の円"], NAVY, 10.5)
        callout(f, D, (-Lb * 0.62, D[1] + Lb * 0.1), ["D：45°の円"], NAVY, 10.5)
        callout(f, ((C[0] + D[0]) / 2, (C[1] + D[1]) / 2), (Lb * 0.62, (C[1] + D[1]) / 2), ["見やすい席"], RED, 10.5)
    if mode == "ae":
        f.line(A, F, K, 1.2, "4,3"); f.line(E, F, RED, 4)
        f.line(E, B, NAVY, 1.2); f.line(F, B, NAVY, 1.2)
        for p, t in ((E, "E"), (F, "F")):
            f.dot(p, K, 3); lab(f, p, t, -12, 4, K, 14)
        rmark(f, A, B, F, Lb * 0.05)
        angtag(f, E, A, B, Lb * 0.12, "60°", (E[0] + Lb * 0.32, E[1] - Lb * 0.06), NAVY)
        angtag(f, F, A, B, Lb * 0.16, "45°", (F[0] + Lb * 0.34, F[1] + Lb * 0.02), GRN)
        callout(f, ((E[0] + F[0]) / 2, (E[1] + F[1]) / 2), (-Lb * 0.75, (E[1] + F[1]) / 2 - Lb * 0.1), ["見やすい席"], RED, 10.5)
    return f.svg()

CH = ("⓪ 中点連結定理　① 接弦定理　② 三平方の定理　③ 円周角の定理")

# ---------------- A 型の確認
QA1 = QA(1, "円周角 45° の円の半径", "中心角＝円周角×2",
         "長さ 8 の弦 AB があり、$\\angle APB=45^\\circ$ となる点 P がえがく円の中心を O とする。",
         ["$\\angle AOB=$［ア］［イ］°、円 O の半径は［ウ］$\\sqrt{［エ］}$ である。"], fig=board(8, "c45", 56))
AA1 = PG("円・三平方の定理", "A 型の確認①", "円周角 45° の円の半径", "弦 AB＝8、$\\angle APB=45^\\circ$。$\\angle AOB$ と半径",
  r"$\angle AOB=90^\circ$、半径 $4\sqrt{2}$", ans_note="（ア 9　イ 0　ウ 4　エ 2）",
  blocks=[F_ENSHU(),
   ST("中心角", SIDE(L((r"\angle AOB=45^\circ\times2=90^\circ", "中心角＝円周角×2"))
                   + P("OA＝OB（半径）で、間の角が 90° → **直角二等辺三角形**（辺の比 $1:1:\\sqrt{2}$）。"),
                   FIG(board(8, "c45", 58)), "48%")),
   ST("半径 OA", SIDE(L((r"OA\times\sqrt{2}=8", "斜辺 AB は OA の √2 倍"), (r"OA=\dfrac{8}{\sqrt{2}}=\dfrac{8\sqrt{2}}{2}=4\sqrt{2}", "分母と分子に √2")),
                    FIG(fig_tokubetsu(w=56)), "48%")),
   MISS(("半径を AB の半分の 4 にする", "半径は O から A まで。AB の半分（AH）ではない"))])

QA2 = QA(2, "円周角 60° の円の半径", "30°・60°・90° の三角形",
         "長さ 6 の弦 AB があり、$\\angle AQB=60^\\circ$ となる点 Q がえがく円の中心を O'、AB の中点を H とする。",
         ["O'H＝$\\sqrt{［オ］}$、円 O' の半径は［カ］$\\sqrt{［キ］}$ である。"], fig=board(6, "c60", 56))
AA2 = PG("円・三平方の定理", "A 型の確認②", "円周角 60° の円の半径", "弦 AB＝6、$\\angle AQB=60^\\circ$。O'H と半径",
  r"O'H＝$\sqrt{3}$、半径 $2\sqrt{3}$", ans_note="（オ 3　カ 2　キ 3）",
  blocks=[ST("中心角を半分にする",
      SIDE(L((r"\angle AO'B=60^\circ\times2=120^\circ", "中心角＝円周角×2"), (r"\angle AO'H=120^\circ\div2=60^\circ", "O'H で半分"))
           + P("△AO'H は **30°・60°・90°** の直角三角形。$O'H:O'A:AH=1:2:\\sqrt{3}$"), FIG(board(6, "c60", 58)), "48%")),
   ST("AH＝3 から O'H と O'A",
      SIDE(L((r"O'H=\dfrac{3}{\sqrt{3}}=\dfrac{3\sqrt{3}}{3}=\sqrt{3}", "AH は O'H の √3 倍"), (r"O'A=2\times O'H=2\sqrt{3}", "O'A は O'H の 2 倍")),
           FIG(fig_tokubetsu(w=56)), "48%")),
   MISS(("$O'A=3\\times2=6$（AH を2倍）", "2倍になるのは 一番短い辺 O'H。AH ではない"))])

# ---------------- B 類題
LEAD = ("教室の黒板 AB の幅は 12m である。黒板を見る角が 45°以上60°以下になる場所が見やすい席とする。"
        "AB の中点を H とする。")
QB1 = QB("円と黒板の見え方", LEAD, [
    ("(1)", "$\\angle APB=45^\\circ$ となる点 P が、AB を弦とする円の周上にある理由になる定理は［ア］。<br>" + CH),
    ("(2)", "この円の中心を O とすると、$\\angle AOB=$［イ］［ウ］°、半径は［エ］$\\sqrt{［オ］}$ m である。"),
    ("(3)", "$\\angle AQB=60^\\circ$ となる点 Q の円（中心 O'）の半径は［カ］$\\sqrt{［キ］}$ m である。"),
    ("(4)", "H から黒板に垂直な線をひき、円 O'、円 O との交点を C、D とする。CH＝［ク］$\\sqrt{［ケ］}$ m で、"
            "黒板の中央が正面の見やすい席は、H から［ク］$\\sqrt{［ケ］}$ m 以上（［コ］＋［サ］$\\sqrt{［シ］}$）m 以下である。"),
    ("(5)", "A から黒板に垂直な線をひき、円 O'、円 O との交点を E、F とする。端 A が正面の見やすい席は、"
            "A から［ス］$\\sqrt{［セ］}$ m 以上［ソ］［タ］m 以下である。")], fig=board(12, "both", 60), space=15)

B = []
B.append(PG("円・三平方の定理", "B 類題(1)〜(3)", "見る角が同じ点は円の上にある", LEAD + "(1) 定理　(2) ∠AOB と半径　(3) 円 O' の半径",
  r"(1) ③　(2) $90^\circ$、$6\sqrt{2}$ m　(3) $4\sqrt{3}$ m", ans_note="（ア ③ イ 9 ウ 0 エ 6 オ 2 カ 4 キ 3）",
  blocks=[F_ENSHU(),
   ST("(1) 45° の点がならぶ理由", P("同じ弧 AB に対する円周角はどこでも等しい（**円周角の定理**）→ ［ア］は **③**")),
   ST("(2) 中心角と円 O の半径",
      SIDE(L((r"\angle AOB=45^\circ\times2=90^\circ", "中心角＝円周角×2"), (r"OA\times\sqrt{2}=12", "直角二等辺三角形 1：1：√2"),
             (r"OA=\dfrac{12}{\sqrt{2}}=\dfrac{12\sqrt{2}}{2}=6\sqrt{2}", "分母と分子に √2")),
           FIG(board(12, "c45", 58)), "48%")),
   ST("(3) 円 O' の半径",
      SIDE(L((r"\angle AO'B=120^\circ,\ \angle AO'H=60^\circ", "中心角を O'H で半分"), (r"AH=6", "AB の半分"),
             (r"O'H=\dfrac{6}{\sqrt{3}}=\dfrac{6\sqrt{3}}{3}=2\sqrt{3}", "1：√3（O'H：AH）"), (r"O'A=2\times2\sqrt{3}=4\sqrt{3}", "1：2（O'H：O'A）")),
           FIG(board(12, "c60", 58)), "48%")),
   MISS(("半径を AH＝6 にする", "半径は中心から円周まで（OA）"))]))
B.append(PG("円・三平方の定理", "B 類題(4)(5)", "見やすい席の範囲", "(4) CH と DH　(5) AE と AF",
  r"(4) $6\sqrt{3}$ m 以上 $(6+6\sqrt{2})$ m 以下　(5) $4\sqrt{3}$ m 以上 12 m 以下",
  ans_note="（ク 6 ケ 3 コ 6 サ 6 シ 2 ス 4 セ 3 ソ 1 タ 2）",
  blocks=[ST("(4) 中央の正面：CH と DH",
      SIDE(P("C より黒板に近いと 60° より大きく、D より遠いと 45° より小さい → 見やすいのは C から D まで。")
           + L((r"CH=O'H+O'C=2\sqrt{3}+4\sqrt{3}=6\sqrt{3}", "O'C は半径 4√3"),
               (r"OH=AH=6", "△OAH は直角二等辺三角形"), (r"DH=OH+OD=6+6\sqrt{2}", "OD は半径 6√2")),
           FIG(board(12, "hd", 70)), "52%")),
   ST("(5) 端 A の正面：AE と AF",
      SIDE(P("E は円 O' の上 → $\\angle AEB=60^\\circ$。$\\angle EAB=90^\\circ$ → 30°・60°・90°（$AE:AB=1:\\sqrt{3}$）")
           + L((r"AE=\dfrac{12}{\sqrt{3}}=\dfrac{12\sqrt{3}}{3}=4\sqrt{3}", ""))
           + P("F は円 O の上 → $\\angle AFB=45^\\circ$ → 直角二等辺三角形") + L((r"AF=AB=12", "")),
           FIG(board(12, "ae", 70)), "52%")),
   MISS(("CH を半径の $4\\sqrt{3}$ だけにする", "H から中心 O' までの $2\\sqrt{3}$ もたす"))]))

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
CHECK = {"12/sqrt(2)": "6*sqrt(2)", "6/sqrt(3)": "2*sqrt(3)", "6/sqrt(3)+12/sqrt(3)": "6*sqrt(3)", "12/sqrt(3)": "4*sqrt(3)",
         "8/sqrt(2)": "4*sqrt(2)", "3/sqrt(3)": "sqrt(3)"}
