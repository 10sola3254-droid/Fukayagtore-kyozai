# 中1 6章-1＋① 正多面体の表／6章-1＋② 立方体の展開図（重なる点・辺・向かい合う面）
from kit import *
from g import *
import string

NAME = "kuukan-6-01-seitamentai-tenkaizu"
TITLE = "6章-1＋①② 正多面体と立方体の展開図"
UA, UB = "6章-1＋①", "6章-1＋②"

def netfig(faces, sc=1.0, s=40, hi=None, show=True, mark=None):
    pts = set()
    for c, r in faces.values():
        for dx in (0, 1):
            for dy in (0, 1): pts.add((c + dx, r + dy))
    pts = sorted(pts, key=lambda p: (p[1], p[0]))
    lab = {p: string.ascii_uppercase[i] for i, p in enumerate(pts)}
    cols = max(c for c, r in faces.values()) + 1; rows = max(r for c, r in faces.values()) + 1
    pad = 18
    P = lambda x, y: (pad + x * s, pad + y * s)
    b = ""
    for k, (c, r) in faces.items():
        col = (hi or {}).get(k, FILL)
        b += poly([P(c, r), P(c + 1, r), P(c + 1, r + 1), P(c, r + 1)], col, INK, 1.6)
        b += T(P(c + 0.5, r + 0.5)[0], P(c + 0.5, r + 0.5)[1] + 5, k, 14, BLUE)
    for (x, y), L in lab.items():
        p = P(x, y)
        cs = [(c + 0.5, r + 0.5) for c, r in faces.values() if c <= x <= c + 1 and r <= y <= r + 1]
        mx = sum(q[0] for q in cs) / len(cs); my = sum(q[1] for q in cs) / len(cs)
        vx, vy = x - mx, y - my; L2 = (vx * vx + vy * vy) ** 0.5 or 1
        b += T(p[0] + vx / L2 * 10, p[1] + vy / L2 * 10 + 4, L, 11, RED if mark and L in mark else INK)
    if mark:
        for (x, y), L in lab.items():
            if L in mark: b += dot(P(x, y), RED, 3.5)
    return svg(cols * s + 2 * pad, rows * s + 2 * pad, b, sc)

N1 = {"ウ": (1, 1), "ア": (1, 0), "イ": (0, 1), "エ": (2, 1), "オ": (3, 1), "カ": (1, 2)}
N2 = {"ア": (0, 0), "イ": (0, 1), "ウ": (1, 1), "エ": (2, 1), "オ": (2, 2), "カ": (3, 2)}
N3 = {"ア": (0, 0), "イ": (0, 1), "ウ": (1, 1), "エ": (2, 1), "オ": (3, 1), "カ": (3, 2)}

def tetra(small=False):
    A, B, C, D = (50, 10), (12, 85), (70, 100), (95, 72)
    return svg(110, 110, poly([A, B, C], FILL) + poly([A, C, D], "#C9DDF2") + line(B, D, INK, 1.2, "4 3"), small=small)
def cube(small=False):
    return svg(110, 110, poly([(15, 35), (70, 35), (70, 95), (15, 95)], FILL) + poly([(15, 35), (40, 12), (95, 12), (70, 35)], "#C9DDF2") +
               poly([(70, 35), (95, 12), (95, 72), (70, 95)], "#B5D0EC") + line((15, 95), (40, 72), INK, 1.2, "4 3") + line((40, 72), (95, 72), INK, 1.2, "4 3") + line((40, 12), (40, 72), INK, 1.2, "4 3"), small=small)
def octa(small=False):
    T_, B_, L, R, F, K = (55, 5), (55, 105), (12, 55), (98, 55), (45, 66), (68, 45)
    return svg(110, 110, poly([T_, L, F], FILL) + poly([T_, F, R], "#C9DDF2") + poly([B_, L, F], "#C9DDF2") + poly([B_, F, R], "#B5D0EC") +
               line(L, K, INK, 1.2, "4 3") + line(K, R, INK, 1.2, "4 3") + line(T_, K, INK, 1.2, "4 3") + line(B_, K, INK, 1.2, "4 3"), small=small)

E1 = f'''
<div class="goal"><b>本日の学習</b>　5つの正多面体の面・辺・頂点の数を、計算で求められる。立方体の展開図で、重なる点・辺、向かい合う面がわかる。</div>
<h2><span class="u">{UA}</span> 正多面体は5種類だけ</h2>
<div class="row" style="align-items:center"><div class="fig" style="flex:0 0 auto">{tetra(True)}<br><b>正四面体</b></div><div class="fig" style="flex:0 0 auto">{cube(True)}<br><b>正六面体</b></div><div class="fig" style="flex:0 0 auto">{octa(True)}<br><b>正八面体</b></div>
<div class="box" style="flex:1"><span class="t">正多面体とは</span><br>・すべての面が<b>合同な正多角形</b><br>・どの頂点にも<b>同じ数の面</b>が集まる<br>・へこみがない<br>名前は「正＋<b>面の数</b>＋面体」</div></div>
<table class="t1"><tr><th>名前</th><th>面の形</th><th>面の数</th><th>1つの頂点に<br>集まる面</th><th>辺の数</th><th>頂点の数</th></tr>
<tr><td>正四面体</td><td>正三角形</td><td>4</td><td>3</td><td>6</td><td>4</td></tr>
<tr><td>正六面体（立方体）</td><td>正方形</td><td>6</td><td>3</td><td>12</td><td>8</td></tr>
<tr><td>正八面体</td><td>正三角形</td><td>8</td><td>4</td><td>12</td><td>6</td></tr>
<tr><td>正十二面体</td><td><b>正五角形</b></td><td>12</td><td>3</td><td>30</td><td>20</td></tr>
<tr><td>正二十面体</td><td>正三角形</td><td>20</td><td>5</td><td>30</td><td>12</td></tr></table>
<div class="box"><span class="t">これだけ覚える！（表を忘れても計算で出せる）</span><br>
<b>辺の数</b>＝{fr("面の数 × 1つの面の辺の数", "2")}（1本の辺を2つの面が使う）<br><b>頂点の数</b>＝{fr("面の数 × 1つの面の頂点の数", "1つの頂点に集まる面の数")}</div>
<div class="ex"><span class="q">例題1　正八面体の辺の数と頂点の数</span>
{steps("面は正三角形が 8 つ<br>→ 辺も頂点も 3 つずつ", "辺＝" + fr("8×3", "2") + "＝" + fr(cx("24", "12"), cx("2")) + "＝<span class='r'>12</span>", "頂点＝" + fr("8×3", "4") + "＝" + fr(cx("24", "6"), cx("4")) + "＝<span class='r'>6</span>")}
<div class="miss"><span class="t">間違えやすい！</span>　8×3＝24 をそのまま答える × → 辺は <b>2でわる</b>、頂点は <b>集まる面の数でわる</b>。</div></div>
'''
E2 = f'''
<h2><span class="u">{UB}</span> 立方体の展開図</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{netfig(N3, 1.0, 50, hi={"ア": "#FFE9B3", "カ": "#FFE9B3"}, mark=["A", "B", "E", "F"])}</div>
<div style="flex:1"><div class="box"><span class="t">コツ1　向かい合う面</span>　横一列にならんだ4つの面（イ－ウ－エ－オ）は <b>1つとばし</b> が向かい合う → イとエ、ウとオ。残った2つ（アとカ）が向かい合う。</div>
<div class="box"><span class="t">コツ2　重なる点・辺</span>　<b>90°の角をはさむ2辺</b>はくっつく（例：ア の右の辺 BD と ウ の上の辺 DE）。くっついた辺の先の点どうしが重なる → B と E。くっついた辺のとなりの辺も、順にくっつく。</div></div></div>
<div class="ex"><span class="q">例題2　上の展開図で組み立てた立方体について</span>
<table class="t1"><tr><th>問い</th><th>答え</th><th>考え方</th></tr>
<tr><td>面アと向かい合う面</td><td class="r">カ</td><td>イ・ウ・エ・オ の列で イとエ、ウとオ → 残りの ア と カ</td></tr>
<tr><td>点 B と重なる点</td><td class="r">E</td><td>辺 BD と辺 ED がくっつく（D で90°）</td></tr>
<tr><td>辺 AB と重なる辺</td><td class="r">辺 FE</td><td>A は F、B は E と重なる → 辺 AB と辺 FE</td></tr></table></div>
<div class="miss"><span class="t">間違えやすい！</span>　重なる点は <b>1つとは限らない</b>。立方体の頂点には面が3つ集まるので、展開図では最大3つの点が重なる。</div>
<div class="blue"><span class="t">入試のポイント</span>　迷ったら、紙に展開図をかいて切って組み立てる練習を1回しておく。頭の中で「底の面を決めて、まわりを立てる」と考える。</div>
'''
U = [UA, UA, UA, UB, UB, UB]
Q = [
 ("正八面体の、辺の数と頂点の数を求めなさい。", octa(), "1つの面は正三角形。1つの頂点に集まる面は4つ。", True),
 ("正十二面体の、1つの面の形と、辺の数を答えなさい。", "", "正十二面体だけ面が正五角形。辺＝面の数×5を2でわる。", True),
 ("正二十面体の頂点の数を求めなさい。ただし、1つの頂点に集まる面の数は5つである。", "", "面は正三角形。20×3 を 5 でわる。", True),
 ("右の展開図を組み立てて立方体をつくる。面アと向かい合う面はどれか。", netfig(N1, 0.75), "一列にならんだ面は1つとばしが向かい合う。", True),
 ("④の展開図で、点 A と重なる点をすべて答えなさい。", netfig(N1, 0.75), "点Aには3つの面の角が集まる。", True),
 ("④の展開図で、辺 AB と重なる辺を答えなさい。", netfig(N1, 0.75), "A と重なる点、B と重なる点をそれぞれ考える。", True),
]
QA = [
 ("辺 12、頂点 6", steps("辺＝" + fr("8×3", "2") + "＝12", "頂点＝" + fr("8×3", "4") + "＝6"), "頂点を 24 × → 1つの頂点に4つの面が集まるので 4 でわる"),
 ("正五角形、辺 30", steps("面は正五角形", "辺＝" + fr("12×5", "2") + "＝" + fr(cx("60", "30"), cx("2")) + "＝30"), "正六角形 × → 正多面体の面は 正三角形・正方形・正五角形 だけ"),
 ("12", steps("面は正三角形が 20", "頂点＝" + fr("20×3", "5") + "＝" + fr(cx("60", "12"), cx("5")) + "＝12"), "20 × → 面の数と頂点の数はちがう"),
 ("面カ", steps("たての列 ア－ウ－カ", "1つとばし → ア と カ"), "面ウ × → となりの面は向かい合わない", netfig(N1, 0.55, hi={"ア": "#FFE9B3", "カ": "#FFE9B3"})),
 ("点 C、点 G", steps("ア とイ の辺 AD・CD がくっつく<br>→ A と C", "ア の上の辺と オ の上の辺もくっつく<br>→ A と G"), "C だけ × → 立方体の頂点には3つの点が集まる", netfig(N1, 0.55, mark=["A", "C", "G"])),
 ("辺 GF", steps("A と重なる → G", "B と重なる → F", "辺 AB と 辺 GF"), "辺 FG と書いてもよい。辺 KL × → K・L は A・B と重ならない", netfig(N1, 0.55, mark=["A", "B", "F", "G"])),
]
TT = [
 ("正四面体の、辺の数と頂点の数を求めなさい。", tetra(), True),
 ("正二十面体の、1つの面の形と、辺の数を答えなさい。", "", True),
 ("正十二面体の頂点の数を求めなさい。ただし、1つの頂点に集まる面の数は3つである。", "", True),
 ("右の展開図を組み立てて立方体をつくる。面イと向かい合う面はどれか。", netfig(N2, 0.75), True),
 ("④の展開図で、点 A と重なる点をすべて答えなさい。", netfig(N2, 0.75), True),
 ("④の展開図で、辺 GH と重なる辺を答えなさい。", netfig(N2, 0.75), True),
]
TA = [
 ("辺 6、頂点 4", steps("辺＝" + fr("4×3", "2") + "＝6", "頂点＝" + fr("4×3", "3") + "＝4"), "辺 12 × → 2でわる"),
 ("正三角形、辺 30", steps("面は正三角形が 20", "辺＝" + fr("20×3", "2") + "＝30"), "60 × → 2でわる"),
 ("20", steps("面は正五角形が 12", "頂点＝" + fr("12×5", "3") + "＝" + fr(cx("60", "20"), cx("3")) + "＝20"), "60 × → 3でわる"),
 ("面エ", steps("横の列 イ－ウ－エ", "1つとばし → イ と エ"), "面ウ × → となり", netfig(N2, 0.55, hi={"イ": "#FFE9B3", "エ": "#FFE9B3"})),
 ("点 F、点 K", steps("A のまわりの辺が順にくっつく", "A・F・K が重なる"), "1つだけ答える ×", netfig(N2, 0.55, mark=["A", "F", "K"])),
 ("辺 ML", steps("G と重なる → M", "H と重なる → L", "辺 GH と 辺 ML"), "辺 LM と書いてもよい", netfig(N2, 0.55, mark=["G", "H", "L", "M"])),
]
run(NAME, TITLE, U, [("解説①", E1), ("解説②", E2)], Q, QA, [2, 4], TT, TA, [2, 4], [15, 15, 15, 15, 20, 20], tpage=[1, 1, 1, 2, 2, 2], lead="", qbreak=4, tbreak=4)
