# 中1 5章-6〜8 図形の移動（平行移動・回転移動・対称移動）（コマ送り版 2026-12-15）
from sakuzu_kit import *
from idou_koma import *
from idou_enshu2 import SYM, TILE, fold_arrow
from g import poly, svg

NAME = "heimen-5-06-08-r5"
TITLE = "5章-6〜8 図形の移動（平行移動・回転移動・対称移動）"
W, H = 240, 170

def tri(P, names, col=INK, fill=FILL, w=1.8, dash=None, lab=True, op=1):
    s = poly(P, fill, col, w, dash, op)
    if lab:
        cx = sum(p[0] for p in P) / 3; cy = sum(p[1] for p in P) / 3
        for p, n in zip(P, names):
            dx, dy = p[0] - cx, p[1] - cy; L = math.hypot(dx, dy) or 1
            s += dot(p, col, 2.8) + T(p[0] + dx / L * 12, p[1] + dy / L * 12 + 4, n, 12, col)
    return s

ABC = ["A", "B", "C"]; DEF = ["D", "E", "F"]; A2 = ["A′", "B′", "C′"]

# ── 解説：3つの移動のイメージ ──
def ov_trans():
    S = [(40, 40), (40, 125), (95, 125)]; v = (115, 20); D = [(x + v[0], y + v[1]) for x, y in S]
    M = [(x + v[0] / 2, y + v[1] / 2) for x, y in S]
    f = FS(W, H)
    f.add("もとの形 △ABC", tri(S, ABC))
    f.add("3つの点を<b>同じ向き・同じ長さ</b>だけ動かす（矢印）", tri(S, ABC) + tri(M, DEF, GRY, "none", 1.2, "4 3", lab=False) + slide_arrows(S, D))
    f.add("ずれた形 △DEF。<b>向きはそのまま</b>", tri(S, ABC) + slide_arrows(S, D, GRY) + tri(D, DEF, RED, RFILL))
    return f

def ov_rot():
    O = (120, 120); S = [(148, 120), (222, 120), (222, 82)]
    f = FS(W, 175); od = dot(O, INK, 3.4) + T(O[0] - 4, O[1] + 16, "O", 12)
    f.add("中心 O と △ABC", od + tri(S, ABC))
    R45 = [rot_pt(p, -45, O) for p in S]; R90 = [rot_pt(p, -90, O) for p in S]; R180 = [rot_pt(p, -180, O) for p in S]
    arc = lambda deg, p: arc_O(O, p, deg)
    f.add("O を中心に、くるっと回していく（45°）", od + tri(S, ABC) + tri(R45, DEF, GRY, "none", 1.2, "4 3", lab=False) + arc(-45, S[1]))
    f.add("90° 回すと △DEF。<b>向きが回る</b>", od + tri(S, ABC) + tri(R90, DEF, RED, RFILL) + arc(-90, S[1]) + line(O, S[1], BLUE, 1.2, "4 3") + line(O, R90[1], RED, 1.2, "4 3"))
    f.add("180° 回すと<b>点対称移動</b>。B、O、E が一直線", od + tri(S, ABC) + tri(R180, DEF, RED, RFILL) + line(S[1], R180[1], RED, 1.3, "4 3") + arc(-180, S[1]))
    return f

def arc_O(O, p, deg, col=GRN):
    r = math.hypot(p[0] - O[0], p[1] - O[1]) * 0.55
    a1 = math.atan2(p[1] - O[1], p[0] - O[0])
    pts = [(O[0] + r * math.cos(a1 + math.radians(deg) * t / 20), O[1] + r * math.sin(a1 + math.radians(deg) * t / 20)) for t in range(21)]
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="2.2"/>' + ahead(pts[-3], pts[-1], col, 2.2, 7))

def ov_ref():
    X = 120; S = [(70, 35), (40, 130), (100, 120)]
    D = [(2 * X - x, y) for x, y in S]; M = [(X - (X - x) * 0.35, y) for x, y in S]
    ax = line((X, 8), (X, 162), RED, 2, "8 3 2 3") + T(X + 9, 18, "ℓ", 13, RED)
    f = FS(W, H)
    f.add("対称の軸 ℓ と △ABC", ax + tri(S, ABC))
    f.add("ℓ で<b>パタンと折る</b>（折っている途中）", ax + tri(S, ABC) + tri(M, DEF, GRY, "#EEF2F6", 1.2, "4 3", lab=False) + fold_arrow(S, D))
    f.add("重なった所が △DEF。<b>裏返し</b>になる", ax + tri(S, ABC) + tri(D, DEF, RED, RFILL))
    return f

# ── 性質のコマ ──
def prop_trans(names2=DEF, seg=None):
    S = [(30, 45), (30, 130), (85, 130)]; v = (120, -20); D = [(x + v[0], y + v[1]) for x, y in S]
    f = FS(W, H); base = tri(S, ABC) + tri(D, names2)
    tick = lambda p, q: (lambda m: line((m[0] - 4, m[1] - 5), (m[0] + 4, m[1] + 5), ORG, 2))(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2))
    acc = ""
    for i in range(3):
        n1, n2 = ABC[i], names2[i]
        f.add(f"対応する点 {n1} と {n2} を結ぶ", base + acc + ahead(S[i], D[i], ORG, 2.2))
        acc += ahead(S[i], D[i], GRY, 1.6)
    f.add(f"3本とも<b>平行</b>で<b>同じ長さ</b>（同じ印）", base + "".join(ahead(S[i], D[i], RED, 2) + tick(S[i], D[i]) for i in range(3)))
    return f

def prop_rot(names2=A2):
    O = (100, 150); S = [(160, 132), (222, 120), (200, 78)]; R = [rot_pt(p, -70, O) for p in S]
    f = FS(W, H); od = dot(O, INK, 3.4) + T(O[0] - 4, O[1] + 16, "O", 12)
    base = od + tri(S, ABC) + tri(R, names2)
    f.add(f"O と A、O と {names2[0]} を結ぶ", base + line(O, S[0], ORG, 2) + line(O, R[0], ORG, 2))
    r = math.hypot(S[0][0] - O[0], S[0][1] - O[1])
    f.add(f"O を中心に円をかくと A も {names2[0]} も通る → <b>OA＝O{names2[0]}</b>", base + line(O, S[0], RED, 2) + line(O, R[0], RED, 2) + circle(O, r, "none", ORG, 1.4, "5 3"))
    f.add(f"<b>∠AO{names2[0]}＝∠BO{names2[1]}＝∠CO{names2[2]}</b>（回した角）", base + line(O, S[0], RED, 2) + line(O, R[0], RED, 2) + arc_O(O, S[0], -70) + line(O, S[1], GRY, 1.2, "4 3") + line(O, R[1], GRY, 1.2, "4 3") + arc_O(O, S[1], -70, ORG))
    return f

def circle(c, r, fill, col, w, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r:.1f}" fill="{fill}" stroke="{col}" stroke-width="{w}"{d}/>'

class FW:
    """FS を make() の形にあわせる（問題の図と、解答のコマ）"""
    def __init__(self, fs, prob, cols=4, final=False):
        self.f, self.prob, self.cols, self.final = fs, prob, cols, final
        self.W, self.H = fs.W, fs.H
    def problem_svg(self): return self.prob
    @property
    def steps(self): return self.f.fr
    def frames_html(self, cols=4): return self.f.html(self.cols, final=self.final)

def FW3(fs, prob): return FW(fs, prob, cols=3)

def tile_sub(src, kind, to, rots=None, axis=None, an=None):
    f = FS(TW, TH); S = TRIS[src]; B = "#DCEBF8"; R_ = "#FBDADA"
    if kind == "trans":
        f.add(f"{src} の<b>直角の向き</b>を見る（直角が{dirname(src)}）", tile({src: B}, marks=[src]))
        f.add(f"同じ向きの三角形をさがす → <b>{to}</b> だけ（直角の位置も同じ）", tile({src: B, to: R_}, slide_arrows(S, TRIS[to]), marks=[src, to]))
    if kind == "rot":
        for deg, k in rots:
            f.add(f"O を中心に時計回りに {deg}° → <b>{k}</b>", tile({src: B, k: R_}, tile_rot_arc(S, deg) + poly([rot_pt(p, deg) for p in S], "none", RED, 2.2, "5 3")))
    if kind == "ref":
        a, b = axis
        f.add(f"直線 {an} を引いて見る", tile({src: B}, line(a, b, RED, 2.6, "8 3 2 3")))
        f.add(f"{an} で折り返す → <b>{to}</b>（裏返し）", tile({src: B, to: R_}, line(a, b, RED, 2.6, "8 3 2 3") + fold_arrow(S, TRIS[to])))
    return f

def dirname(k):
    return {"ア": "左上", "イ": "まん中（O）", "ウ": "右上", "オ": "右下", "キ": "左下"}.get(k, "")

# 問題の図
def par_prob(names2=DEF):
    S = [(30, 45), (30, 130), (85, 130)]; v = (120, -20); D = [(x + v[0], y + v[1]) for x, y in S]
    return svg(W, H, tri(S, ABC) + tri(D, names2), 0.8, True)
def rot_prob():
    O = (100, 150); S = [(160, 132), (222, 120), (200, 78)]; R = [rot_pt(p, -70, O) for p in S]
    return svg(W, H, dot(O, INK, 3.4) + T(O[0] - 4, O[1] + 16, "O", 12) + tri(S, ABC) + tri(R, A2), 0.62, True)

def side(text, fig): return f'<div class="row" style="align-items:center"><div>{text}</div><div style="flex:0 0 auto">{fig}</div></div>'

E1 = f'''
<div class="goal"><b>この教材の使い方</b>　① 解説（コマ送り図）を1コマずつ読む → ② 確認問題（ヒントあり）→ ③ チェックテスト（ヒントなし）。</div>
<div class="box"><span class="t">これだけ覚える！　3つの移動</span>
<table class="t1" style="margin-top:3px"><tr><th>移動</th><th>動かし方</th><th>見分けるコツ</th></tr>
<tr><td><b>平行移動</b></td><td>向きを変えずに<b>ずらす</b></td><td>形の向きが<b>同じ</b></td></tr>
<tr><td><b>回転移動</b></td><td>1点（中心）のまわりに<b>回す</b></td><td>向きが<b>回っている</b>（180°回す＝点対称移動）</td></tr>
<tr><td><b>対称移動</b></td><td>直線（対称の軸）で<b>折り返す</b></td><td><b>裏返し</b>になる</td></tr></table></div>
<h2><span class="u">5章-6</span> 平行移動 … ずらす</h2>
{ov_trans().html(3)}
'''
E2 = f'''
<h2><span class="u">5章-7</span> 回転移動 … 回す</h2>
{ov_rot().html(3)}
<h2><span class="u">5章-8</span> 対称移動 … 折り返す</h2>
{ov_ref().html(3)}
<div class="blue"><span class="t">見分けるコツ</span>　<b>向きが同じ → 平行</b>　<b>回っている → 回転</b>　<b>裏返し → 対称</b></div>
'''
E3 = f'''
<h2><span class="u">5章-6・7・8</span> 移動の性質（入試でよく出る）</h2>
<h3>平行移動：対応する点を結ぶ線分は、平行で長さが等しい</h3>
{prop_trans().html(4)}
<div style="font-size:10pt">AD ∥ BE ∥ CF、AD＝BE＝CF</div>
<h3>回転移動：中心からの距離が等しい・回した角が等しい</h3>
{prop_rot().html(3)}
<h3>対称移動：対応する点を結ぶ線分は、軸と垂直に交わり、軸で2等分される</h3>
{SYM(ABC, A2, "P", 0).frames_html(4)}
'''
E4 = f'''
<h2><span class="u">5章-6・7・8</span> しきつめ図形で見分ける</h2>
<div class="ex"><span class="q">例題　正方形 ABCD を合同な8つの直角二等辺三角形に分けた（O は中心）。ア を (1) 平行移動 (2) O を中心に回転移動 (3) 直線 PR で対称移動 して重なる三角形は？</span></div>
{TILE("ア", "カ", [(90, "ウ"), (180, "オ"), (270, "キ")], (TPp, TR), "PR", "ウ").frames_html(3)}
<div class="row"><div><span class="ansl">答え</span><span class="ans">(1) カ　(2) ウ、オ、キ　(3) ウ</span>
<div class="miss"><span class="t">間違えやすい！</span>　ア → イ は「重なる」けれど、直角の向きが逆なので平行移動ではない。</div></div>
<div class="blue"><span class="t">入試のポイント</span>　「1回の移動で重なるものをすべて選べ」「対称の軸はどれか」がよく出る。まず <b>直角の向き</b> を見て、同じ → 平行、回っている → 回転、裏返し → 対称。</div></div>
'''

tf = svg(TW, TH, tile(), 1.25, True)
U = ["5章-6", "5章-7", "5章-8", "5章-6", "5章-8"]
L = "右の図は、正方形 ABCD を合同な8つの直角二等辺三角形ア〜クに分けたものです（O は中心）。①〜③に答えなさい。"
Q = [(side("ア を平行移動して重なる三角形を答えなさい。", tf), FW3(tile_sub("ア", "trans", "カ"), ""), "向き（直角の位置）がまったく同じものをさがす"),
     (side("ア を、点 O を中心に回転移動して重なる三角形をすべて答えなさい。", tf), FW3(tile_sub("ア", "rot", None, rots=[(90, "ウ"), (180, "オ"), (270, "キ")]), ""), "O を中心に 90°、180°、270° 回してみる"),
     (side("ア を、直線 PR を対称の軸として対称移動すると、どの三角形に重なりますか。", tf), FW3(tile_sub("ア", "ref", "ウ", axis=(TPp, TR), an="PR"), ""), "PR で折ると、ア はどこへ？"),
     (side("△ABC を平行移動すると△DEF に重なります。線分 AD と線分 BE の関係を、「平行」「長さ」の言葉を使って答えなさい。", par_prob()), FW(prop_trans(), ""), "対応する点を結ぶ線分どうしの性質"),
     (side("△ABC を、直線 ℓ を軸として対称移動した△A′B′C′ があります。線分 AA′ と直線 ℓ の関係を答えなさい。", SYM(ABC, A2, "P", 0).problem_svg()), FW(SYM(ABC, A2, "P", 0).fs(), "", final=True), "ℓ は AA′ の「垂直二等分線」")]
QA = [("カ", "「形が同じ」だけで選ぶ × → 直角の向きまで同じもの"),
      ("ウ、オ、キ", "90° だけで終わる × → 180°・270° もためす"),
      ("ウ", "折り返しと平行移動をまちがえる → 裏返しになる所"),
      ("AD と BE は平行で、長さが等しい", "「平行」だけ × → 長さも等しい（両方書く）"),
      ("ℓ ⊥ AA′、ℓ は AA′ を2等分", "「垂直」だけ × →「2等分」も")]
TL = "確認問題と同じ図で答えなさい（O は中心）。"
T_ = [(side("イ を平行移動して重なる三角形を答えなさい。", tf), FW3(tile_sub("イ", "trans", "オ"), "")),
      (side("イ を、点 O を中心に回転移動して重なる三角形をすべて答えなさい。", tf), FW3(tile_sub("イ", "rot", None, rots=[(90, "エ"), (180, "カ"), (270, "ク")]), "")),
      (side("イ を、直線 QS を対称の軸として対称移動すると、どの三角形に重なりますか。", tf), FW3(tile_sub("イ", "ref", "ク", axis=(TQ, TS), an="QS"), "")),
      (side("△ABC を平行移動して△DEF に重ねたとき、線分 BE と線分 CF の関係を、「平行」「長さ」の言葉を使って答えなさい。", par_prob()), FW(prop_trans(), "")),
      (side("△ABC を直線 ℓ について対称移動した△DEF があります。線分 BE と直線 ℓ の関係を答えなさい。", SYM(ABC, DEF, "M", 1).problem_svg()), FW(SYM(ABC, DEF, "M", 1).fs(), "", final=True))]
TA = [("オ", "カ × → カは直角の向きがちがう（イは直角が上と左）"),
      ("エ、カ、ク", "時計回りでも反時計回りでも、重なるものは同じ3つ"),
      ("ク", "QS は横の線。上下に折り返す"),
      ("BE と CF は平行で、長さが等しい", "「平行」だけ × → 長さも等しい"),
      ("ℓ ⊥ BE、BM＝EM", "「平行」× → 対称の軸は対応する点を結ぶ線分と垂直")]

if __name__ == "__main__":
    make(NAME, TITLE, U, [("解説①", E1), ("解説②", E2), ("解説③", E3), ("解説④", E4)],
         Q, QA, [], T_, TA, [], [20, 20, 20, 20, 20], [4, 4, 4, 3, 3], "①〜③は右の図（正方形 ABCD を合同な8つの直角二等辺三角形ア〜クに分けたもの。O は中心）、④⑤はそれぞれの図で答えなさい。",
         qpage_split=3, tpage_split=3)
