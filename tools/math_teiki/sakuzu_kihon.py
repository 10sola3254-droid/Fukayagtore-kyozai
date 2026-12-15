# 中1 5章-9〜11＋①・16 基本の作図（コマ送り版 2026-12-15）
from sakuzu_kit import *
from g import poly

NAME = "sakuzu-5-09-16-r4"
TITLE = "5章-9〜11＋①・16 基本の作図"

def P2(A, B, nA="A", nB="B", W=240, H=170, seg=True):
    b = (line(A, B, INK, 1.8) if seg else "") + dot(A) + dot(B) + lab(A, nA, -10, 4) + lab(B, nB, 10, 4)
    return Scene(W, H, b)

def ANG(O, A, B, W=240, H=175):
    b = line(O, A, INK, 1.8) + line(O, B, INK, 1.8) + lab(O, "O", -9, 12) + lab(A, "A", 6, -4) + lab(B, "B", 4, 15)
    return Scene(W, H, b)

def LINEP(L1, L2, P, W=240, H=185, onl=False):
    b = line(L1, L2, INK, 1.8) + lab(L1, "ℓ", 4, -6) + dot(P) + lab(P, "P", 8, -6)
    return Scene(W, H, b)

def TRI(A, B, C, W=240, H=195):
    b = poly([A, B, C], FILL, INK, 1.8) + lab(A, "A", 0, -7) + lab(B, "B", 0, 16) + lab(C, "C", 0, 16)
    return Scene(W, H, b)

def RAY(O, B, W=240, H=175, extra=""):
    b = line(O, B, INK, 1.8) + dot(O) + lab(O, "O", 0, 17) + lab(B, "B", 0, 17) + extra
    return Scene(W, H, b)

# ── 組み立て ──
def sc_pb(A, B, compact, rr=0.72, H=170):
    sc = P2(A, B, H=H); st, *_ = perpbis(A, B, r=dist(A, B) * rr, compact=compact); return sc.add(st)

def sc_ab(O, A, B, r, compact):
    sc = ANG(O, A, B); st, *_ = anglebis(O, B, A, r, compact=compact); return sc.add(st)

def sc_perp(L1, L2, P, r, r2, compact):
    sc = LINEP(L1, L2, P); st, H, G = perp_out(P, L1, L2, r, r2, compact=compact, line_name="ℓ")
    return sc.add(st)

def sc_perp_on(L1, L2, P, compact):
    b = line(L1, L2, INK, 1.8) + lab(L1, "ℓ", 4, -6) + dot(P) + lab(P, "P", 0, 17)
    sc = Scene(240, 170, b); st, *_ = perp_on(P, sub(L2, L1), 32, 55, compact=compact, line_name="ℓ")
    return sc.add(st)

def sc_h(A, B, C, ext_to, r, r2, compact):
    sc = TRI(A, B, C)
    st = [S("辺 CB を、B の先まで定規でのばす（点線）", ("seg", B, ext_to, "aux"))]
    s2, Hh, G = perp_out(A, ext_to, C, r, r2, nP="A", kind="line", compact=compact, line_name="直線 BC")
    st += s2
    st += [S("直線 BC との交点が H。<b>AH が高さ</b>", ("seg", A, Hh, "ans"), ("pt", Hh, "H", 0, 16, True), ("rm", Hh, A, C), ruler=False)]
    return sc.add(st)

def sc_45(O, B, left, compact):
    """∠AOB＝45°。O は線分 OB のはし。B と反対側へのばしてから垂線"""
    sgn = -1 if left else 1
    back = (O[0] - sgn * 60, O[1])
    sc = RAY(O, B)
    st = [S("BO を O の先までのばす（点線）", ("seg", O, back, "aux"))]
    s1, G, top = perp_on(O, (1, 0), 38, 62, kind="line", compact=compact, length=112, nP="O")
    s1[-1]["cap"] = "O と交点を結ぶ → <b>90°</b>"
    st += s1
    s2, G2, end = anglebis(O, B, top, 62, compact=True, length=140)
    s2[-1]["cap"] = "O と交点を結ぶ → 90°の半分で <b>45°</b>"
    s2[-1]["ops"] += [("pt", end, "A", 4, -4, True), ("ang", O, B, end, "45°")]
    st += s2
    return sc.add(st)

def sc_60(O, B, compact):
    sc = RAY(O, B)
    up = True
    s, C, end = eq60(O, B, 75, compact=compact)
    s[-1]["ops"] += [("pt", end, "A", 6, -2, True), ("ang", O, B, end, "60°")]
    return sc.add(s)

def sc_30(O, B):
    sc = RAY(O, B)
    s, C, end = eq60(O, B, 70, kind="line", compact=True)
    s[-1]["cap"] = "O と交点を結ぶ → <b>60°</b>"
    s2, G, e2 = anglebis(O, B, end, 70, compact=True, length=150)
    s2[0]["cap"] = "O に針。<b>①と同じ弧</b>でよい（交点はもうある）"
    s2[-1]["cap"] = "O と交点を結ぶ → 60°の半分で <b>30°</b>"
    s2[-1]["ops"] += [("pt", e2, "A", 6, 0, True), ("ang", O, B, e2, "30°")]
    return sc.add(s + s2[1:])

# ── 解説 ──
E1 = f'''
<div class="goal"><b>この教材の使い方</b>　① 解説（コマ送り図）を1コマずつ読む → ② 確認問題（ヒントあり）→ ③ チェックテスト（ヒントなし）。<b>コンパスと定規を用意！</b></div>
<h3>作図のきまり</h3>
<div class="row"><div class="blue"><div class="t">道具は2つだけ</div>・定規：線を引くだけ（目もりで長さは測らない）<br>・コンパス：円や弧をかく／同じ長さをうつす<br>・かいた弧や線は<b>消さずに残す</b>（消すと×）</div>
<div class="box"><div class="t">いちばん大事！　コンパスの針は「点」に落とす</div>針をさせるのは<b>点だけ</b>。問題にある点か、線と弧・弧と弧が交わってできた点にさす。</div></div>
{legend()}
<h3>作図は 3パターンしかない！（点と直線を数える）</h3>
<div class="row">
<div class="blue"><div class="t">パターン①　点が2つ</div>→ <b class="r">垂直二等分線</b><div class="fig">{sc_pb((40,110),(200,70),True).answer_svg(0.8, True)}</div>こんな言葉：「2点から等しい距離」「中点」「A と B を重ねる（折り目）」</div>
<div class="blue"><div class="t">パターン②　直線が2本</div>→ <b class="r">角の二等分線</b><div class="fig">{sc_ab((35,150),(120,35),(215,150),55,True).answer_svg(0.8, True)}</div>こんな言葉：「2辺から等しい距離」「角を2等分」「45°・30°」</div>
<div class="blue"><div class="t">パターン③　点と直線</div>→ <b class="r">垂線</b><div class="fig">{sc_perp((15,105),(225,105),(115,40),85,62,True).answer_svg(0.8, True)}</div>こんな言葉：「垂直」「高さ」「接線」「最短距離」「90°」</div>
</div>
<div class="box"><span class="t">どの作図？の決め方</span>　① 問題の図の点と直線（辺）を見る → ② 点2つ＝パターン①／直線2本＝パターン②／点と直線＝パターン③ → ③ 次のページからのコマ送りの順にかく</div>
'''
E2 = f'''
<h2><span class="u">5章-9</span> パターン①　垂直二等分線（点が2つ）</h2>
<div style="font-size:10pt">線分 AB のまん中を通り、AB に垂直な直線。この線の上の点は、<b>A と B から等しい距離</b>。</div>
{sc_pb((45,100),(195,75),False,0.62,158).frames_html(3)}
<div class="miss"><span class="t">うまくいかないとき</span>　弧が交わらない → 半径が短すぎる（AB の半分より長く）。交点が紙からはみ出す → 半径を少し短く。</div>
<h2><span class="u">5章-10</span> パターン②　角の二等分線（直線が2本）</h2>
<div style="font-size:10pt">∠AOB を半分に分ける直線。この線の上の点は、<b>辺 OA と辺 OB から等しい距離</b>。</div>
{sc_ab((35,150),(125,32),(220,150),60,False).frames_html(3)}
'''
E3 = f'''
<h2><span class="u">5章-11</span> パターン③　垂線（点と直線）</h2>
<h3>点 P が直線 ℓ の外にあるとき</h3>
{sc_perp((15,100),(225,100),(115,38),85,62,False).frames_html(3)}
<h3>点 P が直線 ℓ の上にあるとき（90° をつくるときにも使う）</h3>
{sc_perp_on((15,135),(225,135),(120,135),False).frames_html(3)}
'''
E4 = f'''
<h2><span class="u">5章-11＋①</span> 三角形の高さ（パターン③の応用）</h2>
<div style="font-size:10pt">底辺を BC としたときの高さ AH ＝ <b>点 A から直線 BC への垂線</b>。角 B が鈍角のときは、H が辺 BC の<b>外</b>に出るので、先に辺をのばす。</div>
{sc_h((70,35),(118,140),(228,140),(10,140),118,62,False).frames_html(3, "完成！ AH が高さ（∠AHB＝90°）")}
<div class="miss"><span class="t">間違えやすい！</span>　辺 BC の中だけで H を探す → ×。鈍角の三角形は、<b>辺をのばしてから</b>垂線。</div>
'''
E5 = f'''
<h2><span class="u">5章-16</span> 角度の作図（分度器を使わずに）</h2>
<div style="font-size:10pt">出発点は <b>60°（正三角形）</b>と <b>90°（垂線）</b>。それを角の二等分線で半分にしていく。</div>
<h3>60° ＝ 正三角形の1つの角（コンパスの幅を変えない！）</h3>
{sc_60((45,140),(215,140),False).frames_html(3, "完成！∠AOB＝60°")}
<h3>30° ＝ 60° の半分（正三角形 → 角の二等分線）</h3>
{sc_30((40,145),(220,145)).frames_html(3, "完成！∠AOB＝30°")}
'''
E6 = f'''
<h2><span class="u">5章-16</span> 角度の作図（つづき）</h2>
<h3>45° ＝ 90° の半分（垂線 → 角の二等分線）</h3>
{sc_45((95,140),(215,140),False,True).frames_html(3, "完成！∠AOB＝45°")}
<div class="row"><div class="box"><div class="t">組み合わせでつくれる角</div>120°＝180°−60°（60°の反対側）<br>135°＝90°＋45°　　15°＝30°の半分　　75°＝60°と90°の間を2等分</div>
<div class="miss"><span class="t">間違えやすいポイント</span><br>① 作図した線の先に A などの名前を書く。<br>② 60° はコンパスの幅を<b>変えない</b>のがコツ。<br>③ 45° は、O の左にも線がないと垂線がかけない → BO をのばす。</div></div>
'''

U = ["5章-9", "5章-10", "5章-11", "5章-11＋①", "5章-16", "5章-16"]
L = "コンパスと定規で直接かこう。弧は消さずに残すこと。"
qs = [sc_pb((50,125),(190,60),True), sc_ab((40,150),(120,32),(215,150),55,True),
      sc_perp((15,130),(225,105),(95,42),82,60,True), sc_h((65,35),(112,140),(228,140),(10,140),118,62,True),
      sc_45((100,140),(215,140),False,True), sc_60((45,140),(215,140),True)]
Q = [("線分 AB の垂直二等分線を作図しなさい。", qs[0], "点が2つ → パターン①。A と B に針（同じ半径）"),
     ("∠AOB の二等分線を作図しなさい。", qs[1], "直線が2本 → パターン②。まず頂点 O に針"),
     ("点 P を通る、直線 ℓ の垂線を作図しなさい。", qs[2], "点と直線 → パターン③。P に針で ℓ と2か所交わる弧"),
     ("△ABC で、底辺を BC としたときの高さ AH を作図しなさい。", qs[3], "CB を B の先までのばしてから、A を通る垂線"),
     ("∠AOB＝45° となる半直線 OA を作図しなさい。", qs[4], "BO をのばす → O で垂線（90°）→ その二等分線（45°）"),
     ("∠AOB＝60° となる半直線 OA を作図しなさい。", qs[5], "正三角形をつくる。コンパスの幅を変えずに2回")]
QA = [("赤い直線", "弧を A のまわりだけにかく × → B にも同じ半径で針をさす"),
      ("赤い半直線", "辺の上ではない所に針をさす × → 針は弧と辺の交点"),
      ("赤い直線", "P から目分量で下ろす × → 交点2つから同じ半径の弧"),
      ("赤い線分 AH", "辺 BC の中で H を探す × → CB をのばしてから垂線"),
      ("赤い半直線 OA", "垂線をかかずに 45° をかく × → 90°の半分"),
      ("赤い半直線 OA", "2回目に幅を変える × → 同じ幅で正三角形")]
ts = [sc_pb((45,60),(195,125),True), sc_ab((35,150),(185,45),(215,150),70,True),
      sc_perp((15,90),(225,135),(150,30),90,65,True), sc_h((185,35),(128,140),(12,140),(230,140),118,62,True),
      sc_45((140,140),(25,140),True,True), sc_60((195,140),(25,140),True)]
TT = [("線分 AB の垂直二等分線を作図しなさい。", ts[0]),
      ("∠AOB の二等分線を作図しなさい。", ts[1]),
      ("点 P を通る、直線 ℓ の垂線を作図しなさい。", ts[2]),
      ("△ABC で、底辺を BC としたときの高さ AH を作図しなさい。", ts[3]),
      ("∠AOB＝45° となる半直線 OA を作図しなさい。", ts[4]),
      ("∠AOB＝60° となる半直線 OA を作図しなさい。", ts[5])]
TA = [("赤い直線", "AB の中点だけをとる × → 直線をかく"),
      ("赤い半直線", "角がせまくても同じ手順。O の弧は2辺の両方に交わらせる"),
      ("赤い直線", "ℓ がななめでも同じ。P の弧は ℓ と2か所で交わらせる"),
      ("赤い線分 AH", "BC を C の側へのばす × → H ができるのは B の外側"),
      ("赤い半直線 OA", "B と反対側に 45° をつくる × → ∠AOB は B の側"),
      ("赤い半直線 OA", "O 以外の点（B）に先に針 × → 頂点 O から")]

if __name__ == "__main__":
    make(NAME, TITLE, U, [("解説①", E1), ("解説②", E2), ("解説③", E3), ("解説④", E4), ("解説⑤", E5), ("解説⑥", E6)],
         Q, QA, [2, 4], TT, TA, [2, 4], [15, 15, 15, 20, 15, 20], [2, 2, 3, 4, 6, 5], L)
