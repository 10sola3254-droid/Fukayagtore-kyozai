# 中1 6章 空間図形の利用：展開図で考える ひも・糸の最短の長さ（2026-12 定期試験対策で追加）
import asyncio, math
from common import *

NAME = "kuukan-6-24-25-saitan"
CHIP = "中1 数学"
TITLE = "6章-24・25 空間図形の利用（ひも・糸の最短の長さ）"
FOOT = TITLE
L = 'stroke="#111" stroke-width="1.6" fill="none"'
D = 'stroke="#111" stroke-width="1.2" fill="none" stroke-dasharray="4 3"'
RED = 'stroke="#C00000" stroke-width="2.2" fill="none"'
FILL = 'fill="#DCEBF8"'

def svg(w, h, body, disp=None):
    st = f";height:{disp}px;width:auto" if disp else ""
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" style="font-family:BIZ UDPGothic{st}">{body}</svg>'

def t(x, y, s, size=11, c="#111", a="middle", b=False):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{c}" text-anchor="{a}"{" font-weight=\"bold\"" if b else ""}>{s}</text>'

# ── 直方体（見取図）と糸 ──
def box3d(a, b, h, string=True, lab=True, disp=None):
    k = min(130 / (a + b * 0.6), 95 / h)
    x0, y0 = 22, 18 + b * 0.35 * k
    dx, dy = b * 0.6 * k, -b * 0.35 * k
    A = (x0, y0); B = (x0 + a * k, y0); C = (B[0] + dx, B[1] + dy); Dd = (A[0] + dx, A[1] + dy)
    E = (A[0], A[1] + h * k); F = (B[0], B[1] + h * k); G = (C[0], C[1] + h * k); H = (Dd[0], Dd[1] + h * k)
    P = (B[0], B[1] + h * k * a / (a + b))
    def ln(p, q, s=L): return f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" {s}/>'
    body = f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]} {Dd[0]},{Dd[1]}" {FILL} {L}/>'
    body += ln(A, E) + ln(B, F) + ln(C, G) + ln(E, F) + ln(F, G) + ln(Dd, H, D) + ln(E, H, D) + ln(H, G, D)
    if string:
        body += f'<polyline points="{A[0]:.1f},{A[1]:.1f} {P[0]:.1f},{P[1]:.1f} {G[0]:.1f},{G[1]:.1f}" {RED}/>'
        body += f'<circle cx="{P[0]:.1f}" cy="{P[1]:.1f}" r="3.5" fill="#C00000"/>' + t(P[0] + 12, P[1] + 2, "P", 14, "#C00000", b=True)
    for nm, p, ox, oy in [("A", A, -11, 2), ("B", B, 4, -6), ("C", C, 11, 2), ("D", Dd, -9, -4), ("E", E, -11, 8), ("F", F, -4, 16), ("G", G, 11, 8), ("H", H, -13, -3)]:
        body += t(p[0] + ox, p[1] + oy, nm, 14, b=True)
    if lab:
        body += t((A[0] + B[0]) / 2, A[1] + h * k + 18, f"{a}cm", 13, "#1F4E79")
        body += t((F[0] + G[0]) / 2 + 16, (F[1] + G[1]) / 2 + 14, f"{b}cm", 13, "#1F4E79")
        body += t(C[0] + 6, (C[1] + G[1]) / 2, f"{h}cm", 13, "#1F4E79", a="start")
    return svg(int(G[0] + 48), int(F[1] + 26), body, disp)

# ── 展開図（面ABFE と 面BCGF を横に並べる）──
def net(a, b, h, mode="line", lab=True, w=200):
    k = min((w - 40) / (a + b), 85 / h)
    x0, y0 = 18, 14
    A = (x0, y0); B = (x0 + a * k, y0); C = (x0 + (a + b) * k, y0)
    E = (x0, y0 + h * k); F = (B[0], E[1]); G = (C[0], E[1])
    P = (B[0], y0 + h * k * a / (a + b))
    body = f'<rect x="{x0}" y="{y0}" width="{(a + b) * k:.1f}" height="{h * k:.1f}" {FILL} {L}/>'
    body += f'<line x1="{B[0]:.1f}" y1="{y0}" x2="{B[0]:.1f}" y2="{E[1]:.1f}" {L}/>'
    if mode == "line":
        body += f'<line x1="{A[0]}" y1="{A[1]}" x2="{G[0]:.1f}" y2="{G[1]:.1f}" {RED}/>'
        body += f'<circle cx="{P[0]:.1f}" cy="{P[1]:.1f}" r="2.8" fill="#C00000"/>' + t(P[0] + 9, P[1] - 2, "P", 11, "#C00000", b=True)
    elif mode == "choice":
        body += f'<polyline points="{A[0]},{A[1]} {F[0]:.1f},{F[1]:.1f} {G[0]:.1f},{G[1]:.1f}" stroke="#2E7D32" stroke-width="1.8" fill="none" stroke-dasharray="6 3"/>'
        body += f'<line x1="{A[0]}" y1="{A[1]}" x2="{G[0]:.1f}" y2="{G[1]:.1f}" stroke="#C07000" stroke-width="1.8"/>'
        body += f'<polyline points="{A[0]},{A[1]} {B[0]:.1f},{B[1]:.1f} {G[0]:.1f},{G[1]:.1f}" stroke="#6A1B9A" stroke-width="1.8" fill="none" stroke-dasharray="2 3"/>'
        body += t((A[0] + F[0]) / 2 - 8, (A[1] + F[1]) / 2 + 10, "ア", 11, "#2E7D32", b=True)
        body += t((A[0] + G[0]) / 2 + 2, (A[1] + G[1]) / 2 - 4, "イ", 11, "#C07000", b=True)
        body += t((B[0] + G[0]) / 2 + 8, (B[1] + G[1]) / 2 - 4, "ウ", 11, "#6A1B9A", b=True)
    for nm, p, ox, oy in [("A", A, -8, 4), ("B", B, 0, -4), ("C", C, 8, 4), ("E", E, -8, 6), ("F", F, 0, 13), ("G", G, 8, 6)]:
        body += t(p[0] + ox, p[1] + oy, nm, 11, b=True)
    if lab:
        body += t((A[0] + B[0]) / 2, E[1] + 13, f"{a}cm", 10, "#1F4E79")
        body += t((B[0] + C[0]) / 2, E[1] + 13, f"{b}cm", 10, "#1F4E79")
        body += t(C[0] + 4, (C[1] + G[1]) / 2 + 4, f"{h}cm", 10, "#1F4E79", a="start")
    return svg(int(C[0] + 36), int(E[1] + 20), body)

# ── 円錐（見取図）と糸 ──
def cone(l, r, string=True, disp=None):
    body = (f'<line x1="60" y1="16" x2="23" y2="100" {L}/><line x1="60" y1="16" x2="97" y2="100" {L}/>'
            f'<path d="M23,100 A37,10 0 0,0 97,100" {FILL} {L}/><path d="M23,100 A37,10 0 0,1 97,100" {D}/>'
            f'<line x1="60" y1="100" x2="97" y2="100" {D}/><circle cx="60" cy="100" r="1.8" fill="#111"/>')
    if string:
        body += ('<path d="M33,107 Q70,98 80,58" stroke="#C00000" stroke-width="2.2" fill="none"/>'
                 '<path d="M80,58 Q50,60 33,107" stroke="#C00000" stroke-width="1.6" fill="none" stroke-dasharray="4 3"/>')
        body += '<circle cx="33" cy="107" r="2.6" fill="#C00000"/>'
    body += t(28, 120, "A", 12, b=True) + t(60, 11, "O", 11, b=True)
    body += t(36, 56, f"{l}cm", 11, "#1F4E79", a="end") + t(82, 118, f"{r}cm", 11, "#1F4E79")
    return svg(125, 126, body, disp)

# ── 側面の展開図（おうぎ形）と最短の線 ──
def sector(l, deg, chord=True, lab=True, size=70):
    R = size; cx, cy = 80, 14 if deg <= 180 else 80
    a1, a2 = math.radians(90 + deg / 2), math.radians(90 - deg / 2)
    p1 = (cx + R * math.cos(a1), cy + R * math.sin(a1)); p2 = (cx + R * math.cos(a2), cy + R * math.sin(a2))
    big = 1 if deg > 180 else 0
    body = f'<path d="M{cx},{cy} L{p1[0]:.1f},{p1[1]:.1f} A{R},{R} 0 {big},0 {p2[0]:.1f},{p2[1]:.1f} Z" {FILL} {L}/>'
    if chord:
        body += f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" {RED}/>'
    body += t(cx, cy - 3, "O", 10, b=True) + t(p1[0] - 8, p1[1] + 4, "A", 11, b=True) + t(p2[0] + 9, p2[1] + 4, "A′", 11, b=True)
    if lab:
        body += t(cx, cy + 22 if deg <= 180 else cy - 14, f"{deg}°", 10, "#C00000", b=True)
        mx, my = (cx + p1[0]) / 2, (cy + p1[1]) / 2
        body += t(mx - 10, my, f"{l}cm", 10, "#1F4E79", a="end")
    hgt = int(max(p1[1], p2[1], cy + R * (1 if deg >= 180 else math.cos(math.radians(0)))) + 12) if deg > 0 else 100
    return svg(160, min(hgt, cy + R + 14), body)

# ───────── ページ ─────────
P = []

# 解説①
body = f'''
<div class="goal"><b>本日の学習</b>　立体の表面にかけたひも・糸の長さが一番短くなるのは、<b>展開図で2点をまっすぐ結んだとき</b>だとわかる。</div>
<h2><span class="u">6章-24</span> 直方体のひも（最短は展開図で直線）</h2>
<div class="box"><div class="t">これだけ覚える！</div>
① ひもが通る面を <span class="r"><ruby>展開図<rt>てんかいず</rt></ruby></span> にかく（ひもが通る面だけでよい）。<br>
② はじめの点と終わりの点を <span class="r">まっすぐな線（直線）</span> で結ぶ。<b>これが一番短いひも</b>。<br>
③ 直線が辺と交わる点が、ひもが辺を通る点。</div>
<h3>直方体：点Aから辺BFを通って点Gまでひもをかける</h3>
<div class="row" style="align-items:center"><div class="fig">{box3d(4, 8, 6)}</div><div style="flex:0 0 18px;color:#C00000;font-size:18pt">⇒</div><div class="fig">{net(4, 8, 6, w=260)}</div></div>
<div class="blue"><div class="t">展開図で見ると</div>面ABFEと面BCGFを横にならべると、<b>たて 6cm・横 4＋8＝12cm の長方形</b>になる。<br>
AとGを直線で結ぶ。<b>横に12進むと、たてに6下がる</b> → 横に1進むと、たてに {fr(6, 12)}＝{fr(1, 2)} 下がる（<ruby>比例<rt>ひれい</rt></ruby>）。</div>
<div class="ex"><span class="q">例題1　1辺6cmの立方体ABCD-EFGHで、点Aから辺BF上の点Pを通って点Gまでひもをかける。ひもの長さが最も短くなるとき、BPの長さを求めなさい。</span>
<div class="hint">💡ヒント（最初の一手）　面ABFEと面BCGFを横にならべた展開図をかき、AとGを直線で結ぶ。</div>
{steps("展開図は<br>たて6cm・横 6＋6＝12cm", "横に1進むと<br>たてに " + fr(6, 12) + "＝" + fr(1, 2) + " 下がる", "Bまで横に6進む<br>6×" + fr(1, 2) + "＝<span class='r'>3</span>")}
<span class="ansl">答え</span><span class="ans">BP＝3cm（ちょうど真ん中）</span></div>
<div class="miss"><span class="t">間違えやすい！</span>　見取図（立体の図）のまま直線を引かない。<b>かならず展開図にしてから</b>直線で結ぶ。</div>
'''
P.append(("解説①", body))

# 解説②
body = f'''
<h2><span class="u">6章-25</span> 円錐の糸（側面はおうぎ形）</h2>
<div class="row" style="align-items:center"><div class="fig">{cone(9, 3, disp=130)}</div><div style="flex:0 0 18px;color:#C00000;font-size:18pt">⇒</div><div class="fig">{sector(9, 120, size=75)}</div>
<div class="box" style="flex:1.3"><div class="t">円錐の側面＝おうぎ形</div>
・おうぎ形の半径＝円錐の <span class="r"><ruby>母線<rt>ぼせん</rt></ruby></span><br>
・<ruby>弧<rt>こ</rt></ruby>の長さ＝底面の円周<br>
・<ruby>中心角<rt>ちゅうしんかく</rt></ruby>＝360°×{fr("底面の半径", "母線")}<br>
・点Aから1周して点Aにもどる糸の最短 → 展開図で <b>AとA′を直線で結ぶ</b></div></div>
<div class="ex"><span class="q">例題2　母線が9cm、底面の半径が3cmの円錐の、側面の展開図の中心角を求めなさい。</span>
<div class="hint">💡ヒント（最初の一手）　中心角＝360°×{fr("底面の半径", "母線")} に数を入れる。</div>
{steps("360×" + fr(3, 9), "＝360×" + fr(1, 3) + "<br>（3でわって約分）", "＝<span class='r'>120</span>")}
<span class="ansl">答え</span><span class="ans">120°</span></div>
<h3>中心角が 60° や 180° のときは、最短の長さが計算できる</h3>
<div class="row">
<div class="blue"><div class="t">中心角 60° のとき</div><div class="row" style="align-items:center"><div class="fig" style="flex:0 0 120px">{sector("ℓ", 60, lab=False, size=62)}</div>
<div>三角形OAA′は、OA＝OA′で<br>頂角が60° → <span class="r">正三角形</span><br>→ 最短の長さ＝<b>母線と同じ</b></div></div></div>
<div class="blue"><div class="t">中心角 180° のとき</div><div class="row" style="align-items:center"><div class="fig" style="flex:0 0 150px">{sector("ℓ", 180, lab=False, size=55)}</div>
<div>おうぎ形は半円。<br>AとA′を結ぶ直線は<b>直径</b><br>→ 最短の長さ＝<b>母線×2</b></div></div></div></div>
<div class="ex"><span class="q">例題3　母線が6cm、底面の半径が1cmの円錐の点Aから、側面を1周して点Aまで糸をかける。糸の長さが最も短くなるときの長さを求めなさい。</span>
{steps("中心角＝360×" + fr(1, 6) + "＝<span class='r'>60°</span>", "三角形OAA′は<br>正三角形", "最短＝母線＝<span class='r'>6cm</span>")}
<span class="ansl">答え</span><span class="ans">6cm</span></div>
<div class="miss"><span class="t">間違えやすい！</span>　糸は<b>弧（曲がった線）ではなく直線（弦）</b>。円錐の「高さ」と「母線」をまちがえない（展開図の半径は母線）。</div>
'''
P.append(("解説②", body))

# 確認問題
U = ["6章-24", "6章-24", "6章-25", "6章-25", "6章-25"]
Q = [
 ("下の図は、直方体の面ABFEと面BCGFの展開図である。点Aから辺BFを通って点Gまでひもをかけるとき、ひもが最も短くなる線をア〜ウから選びなさい。", net(4, 8, 6, "choice", lab=False, w=190), "展開図では、2点を結ぶ線は「まっすぐ」が一番短い。"),
 ("AB＝4cm、BC＝8cm、BF＝6cmの直方体で、点Aから辺BF上の点Pを通って点Gまでひもをかける。ひもが最も短くなるとき、BPの長さを求めなさい。", box3d(4, 8, 6, string=True, disp=120), "展開図はたて6cm・横12cm。横に1進むとたてにいくつ下がるか。"),
 ("母線が12cm、底面の半径が3cmの円錐の、側面の展開図の中心角を求めなさい。", "", "中心角＝360°×（底面の半径）を（母線）でわった分数。"),
 ("母線が12cm、底面の半径が2cmの円錐で、底面のふちの点Aから側面を1周して点Aまで糸をかける。糸の最短の長さを求めなさい。", cone(12, 2, disp=110), "まず中心角を出す。60°なら正三角形。"),
 ("母線が8cm、底面の半径が4cmの円錐で、底面のふちの点Aから側面を1周して点Aまで糸をかける。糸の最短の長さを求めなさい。", "", "まず中心角を出す。180°なら半円で、AA′は直径。"),
]
body = howto() + '<div style="font-weight:bold;margin:3px 0">次の問いに答えなさい。</div><div class="grid">' + \
    "".join(qbox(i, U[i], q[0], q[1], q[2]) for i, q in enumerate(Q)) + '</div>' + record(U)
P.append(("確認問題", body))

def aq(i, q, ans, st, miss, go=True, p=None):
    lab = f'<span class="go">×だったら → チェックテスト{CIRC[i]}へ</span>' if go else f'<span class="go2">まだ×なら → p.{p}（{U[i]}）を読み直す</span>'
    return (f'<div class="aq">{lab}<b>{CIRC[i]}</b><span class="utag">{U[i]}</span><div class="re">{q}</div>'
            f'<span class="ansl">答え</span><span class="ans">{ans}</span>{st}<div class="miss" style="margin:2px 0"><span class="t">間違えやすい！</span> {miss}</div></div>')

redo = ('<div class="blue"><div class="t">解き直しのしかた</div>□ ① ×の問題の解説を読んで、どこで間違えたか見つける　□ ② 解説をかくして、ノートにもう一度自分で解く　'
        '□ ③ 解けたら記録表「解き直し」に✓　□ ④ ×だった番号と同じ番号のチェックテストを解く</div>')
A1 = [
 aq(0, Q[0][0], "イ", steps("展開図にしてある", "AとGを<b>まっすぐ</b>結んだ線", "→ イ"), "ア・ウ × → 角（F や B）で曲がると遠回り。直線が一番短い"),
 aq(1, Q[1][0], "2cm", steps("展開図：たて6cm<br>横 4＋8＝12cm", "横に1進むと<br>たてに " + fr(6, 12) + "＝" + fr(1, 2) + " 下がる", "Bまで横に4<br>4×" + fr(1, 2) + "＝<span class='r'>2</span>"), "3cm（BFの真ん中）× → 真ん中になるのは AB と BC が同じ長さのときだけ"),
 aq(2, Q[2][0], "90°", steps("360×" + fr(3, 12), "＝360×" + fr(1, 4) + "<br>（3でわって約分）", "＝<span class='r'>90</span>"), "360×" + fr(12, 3) + " × → 分子は底面の半径、分母は母線"),
]
A2 = [
 aq(3, Q[3][0], "12cm", steps("中心角＝360×" + fr(2, 12) + "<br>＝360×" + fr(1, 6) + "＝60°", "三角形OAA′は<br>正三角形", "最短＝母線＝<span class='r'>12cm</span>"), "弧の長さ（底面の円周）を答えない。糸は直線"),
 aq(4, Q[4][0], "16cm", steps("中心角＝360×" + fr(4, 8) + "<br>＝360×" + fr(1, 2) + "＝180°", "半円 → AA′は直径", "最短＝8×2＝<span class='r'>16cm</span>"), "8cm × → 180°のときは母線2つ分"),
]
P.append(("確認問題　解答・解説①", redo + "".join(A1)))
P.append(("確認問題　解答・解説②", "".join(A2) + '<div class="box"><div class="t">解き直しが終わったら</div>例：確認問題②と④が× → チェックテスト②と④を解く。全部○の人は全問解いて力だめし。</div>'))

# チェックテスト
T = [
 ("下の図は、直方体の面ABFEと面BCGFの展開図である。点Aから辺BFを通って点Gまでひもをかけるとき、ひもが最も短くなる線をア〜ウから選びなさい。", net(6, 3, 6, "choice", lab=False, w=190)),
 ("AB＝6cm、BC＝3cm、BF＝6cmの直方体で、点Aから辺BF上の点Pを通って点Gまでひもをかける。ひもが最も短くなるとき、BPの長さを求めなさい。", box3d(6, 3, 6, string=True, disp=120)),
 ("母線が10cm、底面の半径が4cmの円錐の、側面の展開図の中心角を求めなさい。", ""),
 ("母線が18cm、底面の半径が3cmの円錐で、底面のふちの点Aから側面を1周して点Aまで糸をかける。糸の最短の長さを求めなさい。", cone(18, 3, disp=110)),
 ("母線が6cm、底面の半径が3cmの円錐で、底面のふちの点Aから側面を1周して点Aまで糸をかける。糸の最短の長さを求めなさい。", ""),
]
PTS = [20, 20, 20, 20, 20]
body = testhead(U) + '<div style="font-weight:bold;margin:4px 0">次の問いに答えなさい。</div><div class="grid">' + \
    "".join(qbox(i, U[i], q[0], q[1], same=True, pt=PTS[i]) for i, q in enumerate(T)) + '</div>'
P.append(("チェックテスト", body))
B = [
 aq(0, T[0][0], "イ", steps("展開図で", "AとGをまっすぐ結んだ線 → イ"), "角で曲がる線は遠回り", go=False, p=1),
 aq(1, T[1][0], "4cm", steps("展開図：たて6cm<br>横 6＋3＝9cm", "横に1進むと<br>たてに " + fr(6, 9) + "＝" + fr(2, 3) + " 下がる", "Bまで横に6<br>6×" + fr(2, 3) + "＝<span class='r'>4</span>"), "横を 6＋6 にしない（BC＝3cm）", go=False, p=1),
 aq(2, T[2][0], "144°", steps("360×" + fr(4, 10), "＝360×" + fr(2, 5) + "<br>（2でわって約分）", "＝72×2＝<span class='r'>144</span>"), "分子と分母を逆にしない", go=False, p=2),
 aq(3, T[3][0], "18cm", steps("中心角＝360×" + fr(3, 18) + "<br>＝360×" + fr(1, 6) + "＝60°", "正三角形", "最短＝母線＝<span class='r'>18cm</span>"), "糸は直線（弧ではない）", go=False, p=2),
 aq(4, T[4][0], "12cm", steps("中心角＝360×" + fr(3, 6) + "<br>＝360×" + fr(1, 2) + "＝180°", "半円 → AA′は直径", "最短＝6×2＝<span class='r'>12cm</span>"), "6cm × → 180°のときは母線2つ分", go=False, p=2),
]
P.append(("チェックテスト　解答・解説①", "".join(B[:3])))
P.append(("チェックテスト　解答・解説②", "".join(B[3:])))

html = [page(lab, CHIP, TITLE, b, i + 1, len(P), FOOT) for i, (lab, b) in enumerate(P)]
asyncio.run(build(NAME, html))
