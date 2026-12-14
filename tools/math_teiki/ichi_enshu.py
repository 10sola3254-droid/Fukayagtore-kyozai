# 中1 6章-6・7＋② 空間の位置関係 演習（平面の決まり方・正しい？・切り取った立体・三角錐の高さ）
from kit import *
from g import *

NAME = "kuukan-6-06-07-enshu"
TITLE = "6章-6・7＋② 空間の位置関係 演習"

def proj(p, k=40, ox=20, oy=0, H=0):
    x, y, z = p
    return (ox + k * (x + 0.55 * y), oy + H - k * (z + 0.4 * y))

def solid(V, E, hidden=(), faces=(), k=40, w=200, h=150, ox=20, sc=1.0, extra=None, labpos=None, hi=()):
    P = {n: proj(p, k, ox, 0, h - 18) for n, p in V.items()}
    b = ""
    for f in faces: b += poly([P[n] for n in f], FILL, "none", 0)
    for a, c in E:
        hid = (a, c) in hidden or (c, a) in hidden
        col = RED if (a, c) in hi or (c, a) in hi else INK
        b += line(P[a], P[c], col, 2.4 if col == RED else 1.6, "4 3" if hid else None)
    cx = sum(p[0] for p in P.values()) / len(P); cy = sum(p[1] for p in P.values()) / len(P)
    for n, p in P.items():
        dx, dy = p[0] - cx, p[1] - cy; L = math.hypot(dx, dy) or 1
        if labpos and n in labpos: dx, dy = labpos[n]; L = 1
        b += T(p[0] + dx / L * 11, p[1] + dy / L * 11 + 4, n, 12)
    if extra: b += extra(P)
    return svg(w, h, b, sc)

import math
def box(sc=1.0, hi=(), facehi=None):
    V = {"A": (0, 1.6, 2), "B": (0, 0, 2), "C": (3, 0, 2), "D": (3, 1.6, 2), "E": (0, 1.6, 0), "F": (0, 0, 0), "G": (3, 0, 0), "H": (3, 1.6, 0)}
    E = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("E", "F"), ("F", "G"), ("G", "H"), ("H", "E"), ("A", "E"), ("B", "F"), ("C", "G"), ("D", "H")]
    hid = [("E", "F"), ("E", "H"), ("A", "E")]
    return solid(V, E, hid, faces=[facehi] if facehi else (), w=205, h=150, sc=sc, hi=hi)

def prism3(sc=1.0, hi=()):
    V = {"A": (0, 1.8, 2.2), "B": (0, 0, 2.2), "C": (2.6, 0, 2.2), "D": (0, 1.8, 0), "E": (0, 0, 0), "F": (2.6, 0, 0)}
    E = [("A", "B"), ("B", "C"), ("C", "A"), ("D", "E"), ("E", "F"), ("F", "D"), ("A", "D"), ("B", "E"), ("C", "F")]
    return solid(V, E, [("D", "E"), ("D", "F"), ("A", "D")], w=180, h=150, sc=sc, hi=hi)

def cut3(sc=1.0, hi=()):
    # 立方体 ABCD-EFGH を B・D・H・F を通る平面で切った三角柱 ABD-EFH
    V = {"A": (0, 2, 2), "B": (0, 0, 2), "D": (2, 2, 2), "E": (0, 2, 0), "F": (0, 0, 0), "H": (2, 2, 0)}
    E = [("A", "B"), ("B", "D"), ("D", "A"), ("E", "F"), ("F", "H"), ("H", "E"), ("A", "E"), ("B", "F"), ("D", "H")]
    return solid(V, E, [("E", "F"), ("E", "H"), ("A", "E")], k=42, w=175, h=160, sc=sc, hi=hi)

def pyr(ab, bc, bf, sc=1.0, hi=()):
    # B が直角の角。BA・BC・BF がたがいに垂直
    V = {"B": (0, 0, 0), "A": (0, 1.9, 0), "C": (2.8, 0, 0), "F": (0, 0, 2.2)}
    E = [("B", "A"), ("B", "C"), ("B", "F"), ("A", "C"), ("A", "F"), ("C", "F")]
    def ex(P):
        return (dim(P["B"], P["C"], f"{bc}cm", 14) + dim(P["F"], P["B"], f"{bf}cm", 14) +
                T((P["B"][0] + P["A"][0]) / 2 - 6, (P["B"][1] + P["A"][1]) / 2 - 8, f"{ab}cm", 11, BLUE, bg=True) +
                right_mark(P["B"], P["C"], P["F"], 7) )
    return solid(V, E, [("B", "A")], k=40, w=215, h=150, ox=48, sc=sc, extra=ex, hi=hi, labpos={"B": (-1, 0.6)})

E1 = f'''
<div class="goal"><b>本日の学習</b>　平面が1つに決まる条件、空間の直線・平面の位置関係（正しい？正しくない？）、切り取った立体のねじれの位置・三角錐の高さがわかる。</div>
<h2><span class="u">6章-6</span> 平面が1つに決まるとき</h2>
<table class="t1"><tr><th>1つに決まる ○</th><th>決まらない ×</th></tr>
<tr><td>① <b>一直線上にない3点</b>（3本足のいすはガタつかない）</td><td>2点だけ ／ 一直線上にある3点</td></tr>
<tr><td>② <b>1つの直線と、その上にない1点</b></td><td>1つの直線だけ</td></tr>
<tr><td>③ <b>交わる2直線</b></td><td><b>ねじれの位置</b>にある2直線（平面にのらない）</td></tr>
<tr><td>④ <b>平行な2直線</b></td><td></td></tr></table>
<h2><span class="u">6章-6</span> ねじれの位置の見つけ方（消去法）</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{prism3(1.0, hi=[("A", "B")])}</div>
<div style="flex:1">{steps("辺 AB と<br><b>交わる辺</b>を消す<br>→ BC、CA、AD、BE", "辺 AB と<br><b>平行な辺</b>を消す<br>→ DE", "残りが<br>ねじれの位置<br>→ <span class='r'>CF、DF、EF</span>")}
<div class="miss"><span class="t">間違えやすい！</span>　図の上で交わって見えなくても、<b>のばすと交わる辺</b>は「交わる」。例：辺 AB と辺 CF は、のばしても交わらず平行でもない → ねじれ。</div></div></div>
<div class="row"><div class="fig" style="flex:0 0 auto">{cut3(0.95, hi=[("A", "E")])}</div>
<div style="flex:1"><div class="ex"><span class="q">例題1　立方体を、4点 B、D、H、F を通る平面で切ってできた三角柱 ABD－EFH。辺 AE とねじれの位置にある辺は？</span>
{steps("交わる辺を消す<br>AB、AD、EF、EH", "平行な辺を消す<br>BF、DH", "残り → <span class='r'>BD、FH</span>")}</div>
<div class="hint">切り口にできた辺 BD・FH をわすれない。</div></div></div>
'''
E2 = f'''
<h2><span class="u">6章-7</span> 正しい？正しくない？（直方体で確かめる）</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{box(1.0)}</div>
<div style="flex:1"><div class="box"><span class="t">これだけ覚える！</span>　文を読んだら、<b>直方体の辺や面にあてはめて</b>、1つでも反例（あてはまらない例）があれば ×。</div>
<table class="t1"><tr><th>文</th><th>○×</th><th>直方体での例</th></tr>
<tr><td>1つの直線に垂直な2直線は平行</td><td class="r">×</td><td>AB⊥AE、AD⊥AE だが AB と AD は交わる</td></tr>
<tr><td>1つの平面に垂直な2直線は平行</td><td class="r">○</td><td>面 EFGH に垂直な AE と BF は平行</td></tr>
<tr><td>1つの平面に平行な2直線は平行</td><td class="r">×</td><td>面 EFGH に平行な AB と AD は交わる</td></tr>
<tr><td>1つの直線に平行な2直線は平行</td><td class="r">○</td><td>AE∥BF、AE∥CG → BF∥CG</td></tr>
<tr><td>1つの平面に平行な2平面は平行</td><td class="r">○</td><td>（面 EFGH をはさむ形を考える）</td></tr>
<tr><td>1つの平面に垂直な2平面は平行</td><td class="r">×</td><td>面 ABFE と面 BFGC はどちらも面 EFGH に垂直だが交わる</td></tr></table></div></div>
<h2><span class="u">6章-7</span> 面と辺の関係・三角錐の高さ</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{pyr(4, 5, 3)}</div>
<div style="flex:1"><div class="ex"><span class="q">例題2　直方体の角を切り取った三角錐 F－ABC（BA・BC・BF はたがいに垂直）。AB＝4cm、BC＝5cm、BF＝3cm。</span>
{steps("面 ABC を底面<br>→ 高さは底面に垂直な<br><span class='r'>辺 BF</span>", "面 BCF を底面<br>→ 高さは<br><span class='r'>辺 AB</span>", "体積＝" + fr("1", "3") + "×" + fr("4×5", "2") + "×3<br>＝" + fr("1", "3") + "×10×3＝<span class='r'>10</span> cm³")}</div>
<div class="hint">「辺が面に垂直」＝その面の<b>交わる2本の直線</b>に垂直。BF⊥BA、BF⊥BC なので BF⊥面 ABC。</div></div></div>
'''
U = ["6章-6", "6章-7", "6章-6", "6章-7", "6章-6", "6章-7"]
Q = [
 ("空間で、次のア〜オのうち、平面が1つに決まるものをすべて選びなさい。<br>ア 2点　イ 一直線上にない3点　ウ 交わる2直線<br>エ ねじれの位置にある2直線　オ 平行な2直線", "", "決まるのは4つの場合。ねじれの位置は平面にのらない。", True),
 ("空間の直線・平面について、正しいものには○、正しくないものには×をつけなさい。<br>(1) 1つの直線に垂直な2直線は平行である。<br>(2) 1つの平面に垂直な2直線は平行である。<br>(3) 1つの平面に平行な2直線は平行である。", "", "直方体の辺にあてはめて、反例をさがす。", True),
 ("右の三角柱で、辺 AB とねじれの位置にある辺をすべて答えなさい。", prism3(0.66), "交わる辺と平行な辺を消す。", True),
 ("右の直方体で、次の辺をすべて答えなさい。<br>(1) 面 ABCD に垂直な辺<br>(2) 面 ABFE に平行な辺", box(0.65), "(2) 面 ABFE と向かい合う面の辺。", True),
 ("立方体を、4点 B、D、H、F を通る平面で切った三角柱 ABD－EFH。<br>(1) 辺 BD と平行な辺<br>(2) 辺 AE とねじれの位置にある辺をすべて", cut3(0.6), "切り口の辺 BD・FH もわすれない。", True),
 ("BA・BC・BF がたがいに垂直な三角錐。AB＝4cm、BC＝5cm、BF＝3cm。<br>(1) 面 ABC を底面としたときの高さはどの辺か。<br>(2) 面 BCF を底面としたときの高さはどの辺か。<br>(3) 体積を求めなさい。", pyr(4, 5, 3, 0.66), "底面に垂直な辺が高さ。体積＝" + fr("1", "3") + "×底面積×高さ。", True),
]
QA = [
 ("イ、ウ、オ", steps("2点 × → 1本の直線のまわりに回る", "ねじれ × → 1つの平面にのらない", "イ・ウ・オ ○"), "エ を選ぶ × → ねじれの位置の2直線は同じ平面上にない"),
 ("(1) ×　(2) ○　(3) ×", steps("(1) AB⊥AE、AD⊥AE<br>でも AB と AD は交わる", "(2) 面に垂直な辺は<br>AE・BF・CG・DH で平行", "(3) 面 EFGH に平行な<br>AB と AD は交わる"), "(1) を ○ × → 平面（紙の上）なら平行だが、空間では交わることもある", box(0.55)),
 ("辺 CF、辺 DF、辺 EF", steps("交わる：BC・CA・AD・BE", "平行：DE", "残り：CF・DF・EF"), "辺 CF をわすれる × → のばしても交わらない", prism3(0.55, hi=[("A", "B"), ("C", "F"), ("D", "F"), ("E", "F")])),
 ("(1) AE、BF、CG、DH　(2) DC、CG、GH、HD", steps("(1) 上の面に垂直<br>→ たての辺4本", "(2) 面 ABFE と向かい合う<br>面 DCGH の辺4本"), "(2) で AD × → AD は面 ABFE と交わる", box(0.55, facehi=["D", "C", "G", "H"])),
 ("(1) 辺 FH　(2) 辺 BD、辺 FH", steps("(1) 上の切り口 BD と<br>下の切り口 FH", "(2) 交わる AB・AD・EF・EH<br>平行 BF・DH を消す", "残り BD・FH"), "(2) で BF × → AE と平行", cut3(0.55, hi=[("A", "E"), ("B", "D"), ("F", "H")])),
 ("(1) 辺 BF　(2) 辺 AB　(3) 10 cm³", steps("(1) BF⊥BA、BF⊥BC<br>→ BF⊥面 ABC", "(2) AB⊥BC、AB⊥BF<br>→ AB⊥面 BCF", "(3) " + fr("1", "3") + "×" + fr("4×5", "2") + "×3＝10"), "(3) で " + fr("1", "3") + " をかけ忘れて 30 × → 錐の体積は " + fr("1", "3")),
]
TT = [
 ("空間で、次のア〜オのうち、平面が1つに決まるものをすべて選びなさい。<br>ア 1つの直線と、その上にない1点　イ 1つの直線<br>ウ 平行な2直線　エ 一直線上にある3点　オ 交わる2直線", "", True),
 ("空間の直線・平面について、正しいものには○、正しくないものには×をつけなさい。<br>(1) 1つの平面に平行な2平面は平行である。<br>(2) 1つの直線に平行な2直線は平行である。<br>(3) 1つの平面に垂直な2平面は平行である。", "", True),
 ("右の三角柱で、辺 BE とねじれの位置にある辺をすべて答えなさい。", prism3(0.66), True),
 ("右の直方体で、次の辺をすべて答えなさい。<br>(1) 面 BFGC に垂直な辺<br>(2) 面 AEHD に平行な辺", box(0.65), True),
 ("立方体を、4点 B、D、H、F を通る平面で切った三角柱 ABD－EFH。<br>(1) 辺 AD と平行な辺<br>(2) 辺 BF とねじれの位置にある辺をすべて", cut3(0.6), True),
 ("BA・BC・BF がたがいに垂直な三角錐。AB＝6cm、BC＝4cm、BF＝5cm。<br>(1) 面 ABC を底面としたときの高さはどの辺か。<br>(2) 面 ABF を底面としたときの高さはどの辺か。<br>(3) 体積を求めなさい。", pyr(6, 4, 5, 0.7), True),
]
TA = [
 ("ア、ウ、オ", steps("直線1本だけ × → 回る", "一直線上の3点 × → 直線と同じ", "ア・ウ・オ ○"), "エ を選ぶ × → 3点が一直線上にあると決まらない"),
 ("(1) ○　(2) ○　(3) ×", steps("(1) 上の面と下の面の<br>ような関係 → 平行", "(2) AE∥BF、AE∥CG<br>→ BF∥CG", "(3) 面 ABFE と面 BFGC は<br>どちらも下の面に垂直だが交わる"), "(3) を ○ × → 直方体のとなり合う側面で確かめる", box(0.55)),
 ("辺 AC、辺 DF", steps("交わる：AB・BC・DE・EF", "平行：AD・CF", "残り：AC・DF"), "辺 CF × → BE と平行", prism3(0.55, hi=[("B", "E"), ("A", "C"), ("D", "F")])),
 ("(1) AB、DC、EF、HG　(2) BC、CG、GF、FB", steps("(1) 前の面に垂直<br>→ 奥へのびる辺4本", "(2) 面 AEHD と向かい合う<br>面 BFGC の辺4本"), "(1) で BF × → BF は面 BFGC の上にある", box(0.55, facehi=["B", "F", "G", "C"])),
 ("(1) 辺 EH　(2) 辺 AD、辺 EH", steps("(1) 上の AD と下の EH", "(2) 交わる AB・BD・EF・FH<br>平行 AE・DH を消す", "残り AD・EH"), "(2) で DH × → BF と平行", cut3(0.55, hi=[("B", "F"), ("A", "D"), ("E", "H")])),
 ("(1) 辺 BF　(2) 辺 BC　(3) 20 cm³", steps("(1) BF⊥面 ABC", "(2) BC⊥BA、BC⊥BF<br>→ BC⊥面 ABF", "(3) " + fr("1", "3") + "×" + fr("6×4", "2") + "×5＝" + fr("1", "3") + "×12×5＝20"), "(3) で 60 × → " + fr("1", "3") + " をかける"),
]
run(NAME, TITLE, U, [("解説①", E1), ("解説②", E2)], Q, QA, [2, 4], TT, TA, [2, 4], [15, 15, 15, 20, 15, 20], tpage=[1, 2, 1, 2, 1, 2], lead="", qbreak=4, tbreak=4)
