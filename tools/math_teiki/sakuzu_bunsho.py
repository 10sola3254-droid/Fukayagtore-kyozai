# 中1 5章-12〜16＋① 文章題の作図（コマ送り版 2026-12-15）
from sakuzu_kit import *
from g import poly

NAME = "sakuzu-5-12-16-r4"
TITLE = "5章-12〜16＋① 文章題の作図"

def F(cap):  # 前半・後半の札
    return cap

def tri_base(A, B, C, names="ABC"):
    return poly([A, B, C], FILL, INK, 1.8) + lab(A, names[0], 0, -7) + lab(B, names[1], -9, 12) + lab(C, names[2], 9, 12)

# 5章-12 直線 ℓ 上 ＋ 2点から等しい距離
def sc_12(A, B, ly, W=240, H=185):
    L1, L2 = (10, ly), (230, ly)
    b = line(L1, L2, INK, 1.8) + lab(L1, "ℓ", 4, -6) + dot(A) + dot(B) + lab(A, "A", -10, 4) + lab(B, "B", 10, 4)
    sc = Scene(W, H, b)
    st = [S("<b>前半</b>「直線 ℓ 上」→ もう線がある。ℓ をなぞるだけ（作図なし）", ("hl", L1, L2), ruler=False)]
    s, i1, i2, _ = perpbis(A, B, compact=True, kind="line", cut=lambda i1, i2: line_cut(i1, i2, y=ly))
    s[0]["cap"] = "<b>後半</b>「2点 A、B から等しい距離」→ 点が2つ → A と B に針（同じ半径）で弧"
    s[1]["cap"] = "2つの交点を結ぶ（AB の垂直二等分線）"
    P = inter(i1, i2, L1, L2)
    st += s + [S("2本の線（ℓ と垂直二等分線）の交点が <b>P</b>", ptm(P, "P", 8, 15), ruler=False)]
    return sc.add(st)

# 5章-12（テスト）△ABC の辺 BC 上 ＋ 2点 A、C から等しい
def sc_12t(A, B, C):
    sc = Scene(240, 185, tri_base(A, B, C))
    st = [S("<b>前半</b>「辺 BC 上」→ BC をなぞるだけ", ("hl", B, C), ruler=False)]
    s, i1, i2, _ = perpbis(A, C, compact=True, kind="line", cut=lambda i1, i2: line_cut(i1, i2, y=B[1]))
    s[0]["cap"] = "<b>後半</b>「2点 A、C から等しい距離」→ A と C に針（同じ半径）で弧"
    s[1]["cap"] = "交点を結ぶ（AC の垂直二等分線）"
    P = inter(i1, i2, B, C)
    st += s + [S("辺 BC との交点が <b>P</b>", ptm(P, "P", 0, 16), ruler=False)]
    return sc.add(st)

# 5章-13 2辺から等しい（角の二等分線）＋ 辺の上
def sc_13(V, P1, P2, side, vname, r, sidecap, H=185, base=None, Pdy=16):
    sc = Scene(240, H, base)
    s, G, end = anglebis(V, P1, P2, r, compact=True, kind="line", nO=vname, length=None)
    L = 400
    end = add(V, mul(norm(sub(G, V)), L))
    P = inter(V, end, side[0], side[1])
    end = add(P, mul(norm(sub(P, V)), 12))
    s[-1]["ops"] = [("seg", V, end, "line")]
    s[0]["cap"] = f"<b>前半</b>「2辺から等しい距離」→ 直線が2本 → 頂点 {vname} に針で弧"
    s[1]["cap"] = "2つの交点に針。同じ半径で弧 → 交わる"
    s[2]["cap"] = f"{vname} と交点を結ぶ（∠{vname} の二等分線）"
    st = s + [S(f"<b>後半</b>「{sidecap}」→ その線をなぞるだけ", ("hl", side[0], side[1]), ruler=False),
              S("2本の線の交点が <b>P</b>", ptm(P, "P", 8, Pdy), ruler=False)]
    return sc.add(st)

# 5章-14 円の接線
def sc_14(O, r, deg, nA="A"):
    A = (O[0] + r * math.cos(math.radians(deg)), O[1] + r * math.sin(math.radians(deg)))
    u = norm(sub(A, O))
    b = circle(O, r, "none", INK, 1.8) + dot(O) + lab(O, "O", -9, 14) + dot(A) + lab(A, nA, u[0] * 13 - u[1] * 9, u[1] * 13 + u[0] * 9 + 4)
    sc = Scene(240, 168, b)
    far = add(A, mul(u, 45))
    st = [S(f"<b>言いかえ</b>「接線」＝ 半径 O{nA} に垂直な線。まず O{nA} を {nA} の先までのばす（点線）", ("seg", O, far, "aux"))]
    v = (-u[1], u[0]); up = True
    E, Fp = add(A, mul(u, -24)), add(A, mul(u, 24))
    r2 = 40
    g1, g2 = cc(E, r2, Fp, r2)
    st += [S(f"{nA} に針。のばした線の上に、{nA} の両側に弧 → 交点2つ", ("arc", A, 24, E, 14), ("arc", A, 24, Fp, 14), ("pt", E, "", 0, 0, False), ("pt", Fp, "", 0, 0, False)),
           S("2つの交点に針。半径を大きくして同じ半径で弧 → 2か所で交わる", ("arc", E, r2, g1, 13), ("arc", Fp, r2, g1, 13), ("arc", E, r2, g2, 13), ("arc", Fp, r2, g2, 13), ("pt", g1, "", 0, 0, False), ("pt", g2, "", 0, 0, False)),
           S(f"2つの交点を結ぶ → {nA} を通る接線", ("seg", add(g1, mul(norm(sub(g1, g2)), 25)), add(g2, mul(norm(sub(g2, g1)), 25)), "ans"))]
    return sc.add(st)

# 5章-15 3点を通る円
def sc_15(A, B, C, H=200):
    b = dot(A) + dot(B) + dot(C) + lab(A, "A", -10, 4) + lab(B, "B", 0, -8) + lab(C, "C", 10, 4)
    sc = Scene(240, H, b)
    s1, a1, a2, _ = perpbis(A, B, compact=True, kind="line", k=0.15)
    s2, c1, c2, _ = perpbis(B, C, compact=True, kind="line", k=0.15)
    s1[0]["cap"] = "「A、B から等しい」→ A と B に針で弧"
    s1[1]["cap"] = "交点を結ぶ（AB の垂直二等分線）"
    s2[0]["cap"] = "「B、C から等しい」→ B と C に針で弧"
    s2[1]["cap"] = "交点を結ぶ（BC の垂直二等分線）"
    O = inter(a1, a2, c1, c2)
    st = s1 + s2 + [S("2本の交点が中心 O", ptm(O, "O", 9, 14), ruler=False),
                     S("O に針、えんぴつを A に合わせて円をかく → B、C も通る", ("arc", O, dist(O, A), A, 1), ("circ", O, dist(O, A), "ans"), ruler=False)]
    return sc.add(st)

# 5章-15＋① 角の2辺に接する円（辺上の点 P で接する）
def sc_15b(V, X, Y, P, vname, onname, other, H=190, base=None):
    """V＝頂点、X＝P がある辺の先、Y＝もう1つの辺の先"""
    sc = Scene(240, H, base)
    s, G, end = anglebis(V, X, Y, 45, compact=True, kind="line", nO=vname, length=230)
    s[0]["cap"] = f"<b>後半</b>「{other}にも接する」→ 2辺から等しい距離 → 頂点 {vname} に針で弧"
    s[1]["cap"] = "2つの交点に針。同じ半径で弧 → 交わる"
    s[2]["cap"] = f"{vname} と交点を結ぶ（角の二等分線）"
    d = sub(X, V)
    s2, G2, top = perp_on(P, d, 22, 36, kind="line", compact=True, length=150, nP="P", line_name="辺")
    s2[0]["cap"] = f"<b>前半</b>「{onname}に点 P で接し」→ 接線と半径は垂直 → P に針で弧"
    s2[1]["cap"] = "2つの交点に針。半径を大きくして同じ半径で弧"
    s2[2]["cap"] = "P と交点を結ぶ（P を通る垂線）"
    Q = inter(V, G, P, G2)
    st = s2 + s + [S("2本の交点が円の中心", ptm(Q, "", 0, 0), ruler=False),
                   S("中心に針、えんぴつを P に合わせて円をかく", ("arc", Q, dist(Q, P), P, 1), ("circ", Q, dist(Q, P), "ans"), ruler=False)]
    return sc.add(st)

# 5章-16＋① 最短経路
def sc_16(A, B, ly, r=45, H=190):
    L1, L2 = (10, ly), (230, ly)
    b = line(L1, L2, INK, 1.8) + lab(L1, "ℓ", 4, -6) + dot(A) + dot(B) + lab(A, "A", -10, 4) + lab(B, "B", 10, 4)
    sc = Scene(240, H, b)
    d = ly - B[1]; w = math.sqrt(r * r - d * d)
    E, Fp = (B[0] - w, ly), (B[0] + w, ly)
    B2 = (B[0], ly + d)
    P = inter(A, B2, L1, L2)
    st = [S("B に針。ℓ と2か所で交わる弧", ("arc", B, r, (B[0], ly), math.degrees(math.asin(w / r)) + 10), ("pt", E, "", 0, 0, False), ("pt", Fp, "", 0, 0, False)),
          S("2つの交点に針。<b>半径はそのまま</b>で ℓ の反対側に弧 → B′（B を ℓ で折り返した点）", ("arc", E, r, B2, 14), ("arc", Fp, r, B2, 14), ("pt", B2, "B′", 12, 4, False)),
          S("A と B′ を定規で結ぶ（点線）", ("seg", A, B2, "aux")),
          S("ℓ との交点が P。AP と PB を結ぶ → 最短", ptm(P, "P", -2, -9), ("seg", A, P, "ans"), ("seg", P, B, "ans"), ruler=False)]
    return sc.add(st)

# ── 図の位置 ──
ANG_BASE = lambda O, A, B, ln="": (line(O, A, INK, 1.8) + line(O, B, INK, 1.8) + lab(O, "O", -9, 12) + lab(A, "A", 4, 15) + lab(B, "B", 7, -3) + ln)

def ex13():
    A, B, C = (90, 30), (25, 160), (220, 160)
    return sc_13(B, A, C, (A, C), "B", 45, "辺 AC 上", base=tri_base(A, B, C), Pdy=-2, H=174)
def ex15b():
    O, A, B, P = (25, 160), (228, 160), (140, 28), (150, 160)
    return sc_15b(O, A, B, P, "O", "辺 OA ", "辺 OB ", base=ANG_BASE(O, A, B) + dot(P) + lab(P, "P", 0, 17))

E1 = f'''
<div class="goal"><b>この教材の使い方</b>　① 解説（コマ送り図）を1コマずつ読む → ② 確認問題（ヒントあり）→ ③ チェックテスト（ヒントなし）。<b>コンパスと定規を用意！</b></div>
<h3>文章題の作図は「、」で区切る！</h3>
<div class="box"><span class="t">これだけ覚える！　3ステップ</span><br>① 問題の文を「、」で2つに区切る（<span style="background:#FFE2B8">前半の条件</span>、<span style="background:#E6D9F5">後半の条件</span>）<br>
② 前半・後半を、それぞれ作図の言葉に直す（下の表）→ 線を1本ずつかく<br>③ <b>2本の線が交わった点が答え！</b><br>
<span style="font-size:9pt">※「2点 A、B」のように名前を並べる「、」では区切らない。条件と条件の間の「、」で区切る。</span></div>
<table class="t1"><tr><th>文章の言葉</th><th>パターン</th><th>作図すること</th></tr>
<tr><td>「2点 A、B から等しい距離」「AP＝BP」</td><td>① 点が2つ</td><td class="r">線分 AB の垂直二等分線</td></tr>
<tr><td>「2辺（2直線）から等しい距離」「2辺に接する円」</td><td>② 直線が2本</td><td class="r">角の二等分線</td></tr>
<tr><td>「点 A を通り〜に垂直」「接線」「点 P で接する」</td><td>③ 点と直線</td><td class="r">垂線</td></tr>
<tr><td>「直線 ℓ 上」「辺 AC 上」</td><td>―</td><td>作図しなくてよい（その線をなぞるだけ）</td></tr>
<tr><td>「3点を通る円」「円の中心」</td><td>① を2回</td><td class="r">垂直二等分線を2本</td></tr>
<tr><td>「AP＋BP が最短」</td><td>③ を使う</td><td class="r">B を ℓ で折り返した B′ をつくる</td></tr></table>
{legend()}
'''
E1 += f'''
<h2><span class="u">5章-12</span> やってみよう</h2>
<div class="ex"><span class="q"><span style="background:#FFE2B8">直線 ℓ 上にあって</span>、<span style="background:#E6D9F5">2点 A、B から等しい距離にある</span>点 P を作図しなさい。</span></div>
{sc_12((55,95),(170,65),160).frames_html(3, "完成！ P が答え（PA＝PB）")}
'''
E2 = f'''
<h2><span class="u">5章-13</span> 例題1　2辺から等しい距離＋辺の上</h2>
<div class="ex"><span class="q">△ABC の<span style="background:#FFE2B8">2辺 BA、BC から等しい距離にあり</span>、<span style="background:#E6D9F5">辺 AC 上にある</span>点 P を作図しなさい。</span></div>
{ex13().frames_html(3, "完成！ P が答え")}
<h2><span class="u">5章-14</span> 例題2　円の接線</h2>
<div class="ex"><span class="q">円 O の周上の点 A を通る接線を作図しなさい。</span>　→ 言いかえると「<span style="background:#FFE2B8">点 A を通り</span>、<span style="background:#E6D9F5">半径 OA に垂直な直線</span>」</div>
{sc_14((95,88),60,-35).frames_html(3, "完成！ 赤い直線が接線（OA と垂直）")}
'''
E3 = f'''
<h2><span class="u">5章-15</span> 例題3　3点を通る円（円の中心）</h2>
<div class="ex"><span class="q">3点 A、B、C を通る円を作図しなさい。</span>　→「中心 O は <span style="background:#FFE2B8">A、B から等しく</span>、<span style="background:#E6D9F5">B、C からも等しい</span>」</div>
{sc_15((55,100),(125,50),(190,115),H=200).frames_html(3, "完成！ 赤い円が答え")}
<div class="miss"><span class="t">間違えやすい！</span>　垂直二等分線は2本でよい（3本目の AC はかかなくても中心は決まる）。中心だけで終わらず、<b>円までかく</b>。</div>
'''
E4 = f'''
<h2><span class="u">5章-15＋①</span> 例題4　2辺に接する円</h2>
<div class="ex"><span class="q">∠AOB の<span style="background:#FFE2B8">辺 OA に点 P で接し</span>、<span style="background:#E6D9F5">辺 OB にも接する</span>円を作図しなさい。</span></div>
{ex15b().frames_html(3, "完成！ 赤い円が答え")}
<div class="miss"><span class="t">間違えやすい！</span>　中心を見つけただけで終わり → ×。問題は「円を作図」なので、<b>円までかく</b>。</div>
'''
E5 = f'''
<h2><span class="u">5章-16＋①</span> 例題5　最短経路</h2>
<div class="ex"><span class="q"><span style="background:#FFE2B8">直線 ℓ 上にあって</span>、<span style="background:#E6D9F5">AP＋BP が最短となる</span>点 P を作図しなさい。</span></div>
<div style="font-size:10pt">A と B が ℓ の同じ側 → B を ℓ で<b>折り返した点 B′</b> をつくる。PB＝PB′ なので、AP＋PB＝AP＋PB′。A と B′ を<b>まっすぐ</b>結べば最短。</div>
{sc_16((45,45),(185,75),115).frames_html(3, "完成！ AP＋PB が最短")}
<div class="miss"><span class="t">間違えやすいポイント</span><br>1. 「2点 A、B」の「、」では区切らない。条件と条件の間で区切る。<br>2. 「〜上にある」は作図しなくてよい。その線と、もう1つの条件の線の交点をとる。<br>
3. 答えの点には必ず P などの名前を書く。円の問題は円までかく。<br>4. 弧や途中の線は消さない。</div>
<div class="blue"><span class="t">まとめ　答えはいつも「2本の線の交点」</span>　条件が2つ → 線が2本 → 交わった点が答え。線が1本しか引けないときは、もう1つの条件を読み落としていないか確認しよう。</div>
'''

U = ["5章-12", "5章-13", "5章-14", "5章-15", "5章-15＋①", "5章-16＋①"]
L = "問題文の「、」で区切ってから作図しよう。弧は消さずに残すこと。"
qA = ((100, 30), (25, 160), (220, 160))
q5 = ((25, 160), (225, 160), (110, 28), (130, 160))
Q = [("直線 ℓ 上にあって、2点 A、B から等しい距離にある点 P を作図しなさい。", sc_12((50,60),(185,95),155), "前半 → ℓ をなぞる。後半 → AB の垂直二等分線"),
     ("△ABC の2辺 AB、AC から等しい距離にあり、辺 BC 上にある点 P を作図しなさい。", sc_13(qA[0], qA[1], qA[2], (qA[1], qA[2]), "A", 40, "辺 BC 上", base=tri_base(*qA)), "前半 → ∠A の二等分線。後半 → BC"),
     ("円 O の周上の点 A を通る接線を作図しなさい。", sc_14((115,92),62,140), "OA を A の先までのばし、A を通る垂線"),
     ("3点 A、B、C を通る円を作図しなさい。", sc_15((50,85),(140,40),(175,140),H=190), "AB と BC の垂直二等分線の交点が中心"),
     ("∠AOB の辺 OA に点 P で接し、辺 OB にも接する円を作図しなさい。", sc_15b(q5[0], q5[1], q5[2], q5[3], "O", "辺 OA ", "辺 OB ", base=ANG_BASE(*q5[:3]) + dot(q5[3]) + lab(q5[3], "P", 0, 17)), "前半 → P を通る OA の垂線／後半 → ∠O の二等分線"),
     ("直線 ℓ 上にあって、AP＋BP が最短となる点 P を作図しなさい。", sc_16((40,55),(170,70),115), "B を ℓ で折り返した B′ をつくり、A と結ぶ")]
QA = [("赤い点 P", "「2点 A、B」の「、」で区切る × → 条件の間の「、」で区切る"),
      ("赤い点 P", "BC の垂直二等分線をひく × →「2辺から等しい」は角の二等分線"),
      ("赤い直線（接線）", "O と A を結んだ線を答える × → 接線は OA に垂直"),
      ("赤い円", "中心 O だけで終わる × → 円までかく"),
      ("赤い円", "P を通る OB の垂線 × → P は OA の上なので OA の垂線"),
      ("赤い点 P", "A と B を結んで ℓ との交点 × → B′ をつくってから")]
t2 = dict(O=(30, 160), A=(228, 160), B=(150, 30))
def t2s():
    O, A, B = t2["O"], t2["A"], t2["B"]
    l1, l2 = (165, 175), (215, 20)
    base = ANG_BASE(O, A, B) + line(l1, l2, INK, 1.8) + lab(l2, "ℓ", 8, 8)
    return sc_13(O, A, B, (l1, l2), "O", 34, "直線 ℓ 上", base=base, Pdy=-4)
t5 = ((95, 30), (25, 160), (225, 160), (130, 160))
TT = [("△ABC の辺 BC 上にあって、2点 A、C から等しい距離にある点 P を作図しなさい。", sc_12t((80,30),(25,160),(215,160))),
      ("2直線 OA、OB から等しい距離にあり、直線 ℓ 上にある点 P を作図しなさい。", t2s()),
      ("円 O の周上の点 P を通る接線を作図しなさい。", sc_14((100,90),60,35,"P")),
      ("3点 A、B、C を通る円を作図しなさい。", sc_15((70,75),(175,55),(160,150),H=180)),
      ("△ABC の辺 BC に点 P で接し、辺 AB にも接する円を作図しなさい。", sc_15b(t5[1], t5[2], t5[0], t5[3], "B", "辺 BC ", "辺 AB ", base=tri_base(*t5[:3]) + dot(t5[3]) + lab(t5[3], "P", 0, 17))),
      ("直線 ℓ 上にあって、AP＋BP が最短となる点 P を作図しなさい。", sc_16((55,75),(185,55),118, r=80))]
TA = [("赤い点 P", "∠C の二等分線をひく × →「2点から等しい」は垂直二等分線"),
      ("赤い点 P", "ℓ の垂線をひく × →「直線 ℓ 上」はなぞるだけ"),
      ("赤い直線（接線）", "P を通らない線 × → 接点は P"),
      ("赤い円", "AC の垂直二等分線を使ってもよい。2本あれば OK"),
      ("赤い円", "∠C の二等分線 × → 接する2辺 AB、BC の間の角は ∠B"),
      ("赤い点 P", "A を折り返してもよい（A′ と B を結ぶ）。どちらか1つ")]

if __name__ == "__main__":
    make(NAME, TITLE, U, [("解説①", E1), ("解説②", E2), ("解説③", E3), ("解説④", E4), ("解説⑤", E5)],
         Q, QA, [], TT, TA, [], [15, 15, 15, 20, 20, 15], [1, 2, 2, 3, 4, 5], L)
