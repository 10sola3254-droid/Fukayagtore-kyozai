# 中1 5章-6〜8＋② 図形の移動 演習（コマ送り版 2026-12-15。idou_enshu.py の作り直し）
from sakuzu_kit import *
from idou_koma import *
from g import Grid, poly, svg

NAME = "heimen-5-06-08-enshu-r2"
TITLE = "5章-6〜8＋② 図形の移動 演習"

def trans(pts, v): return [(x + v[0], y + v[1]) for x, y in pts]
def rot180(pts, O): return [(2 * O[0] - x, 2 * O[1] - y) for x, y in pts]
def rot90ccw(pts, O): return [(O[0] - (y - O[1]), O[1] + (x - O[0])) for x, y in pts]
def refx(pts, x0): return [(2 * x0 - x, y) for x, y in pts]
ABC = ["A", "B", "C"]; DEF = ["D", "E", "F"]; PQR = ["P", "Q", "R"]

def odot(g, O):
    p = g.P(*O); return dot(p, INK, 3.4) + T(p[0] - 9, p[1] + 15, "O", 12)
def axis(g, x0, rows):
    q = g.P(x0, rows)
    return line(g.P(x0, 0), g.P(x0, rows), RED, 2.2, "8 3 2 3") + T(q[0] + 9, q[1] + 12, "ℓ", 13, RED)

# 問題の図（大きい）と コマ送り
class GP:
    """方眼の問題1つ"""
    def __init__(self, kind, src, cols=12, rows=9, O=None, v=None, arrow=None, X0=None):
        self.kind, self.src, self.O, self.v, self.arrow, self.X0 = kind, src, O, v, arrow, X0
        self.g = Grid(cols, rows, 22)
        g = self.g
        self.base = (odot(g, O) if O else "") + (axis(g, X0, rows) if X0 is not None else "")
        if arrow: self.base += ahead(g.P(*arrow[0]), g.P(*arrow[1]), INK, 2)
        self.dst = {"trans": lambda: trans(src, v), "rot180": lambda: rot180(src, O), "rot90ccw": lambda: rot90ccw(src, O),
                    "ref": lambda: refx(src, X0)}[kind]()
    def problem_svg(self):
        return self.g.svg(self.base + gtri(self.g, self.src, ABC))
    def fs(self):
        return move_frames(self.g, self.src, self.dst, ABC, DEF, self.base, self.kind, O=self.O, X0=self.X0, arrow=self.arrow)
    # make() で使う形にあわせる
    @property
    def steps(self): return self.fs().fr[:-1]
    @property
    def W(self): return self.g.W
    @property
    def H(self): return self.g.H
    def frames_html(self, cols=3): return self.fs().html(cols, final=True)

# 対称移動の性質の図
def sym_base(names1, names2, mid):
    L1 = [(30, 30), (20, 95), (78, 82)]; X = 110
    L2 = [(2 * X - x, y) for x, y in L1]
    b = line((X, 8), (X, 120), RED, 2, "8 3 2 3") + T(X + 10, 18, "ℓ", 13, RED)
    b += poly(L1, FILL) + poly(L2, FILL)
    off = [(-10, -2), (-10, 10), (6, 14)]
    for p, n, o in zip(L1, names1, off): b += T(p[0] + o[0], p[1] + o[1], n, 12)
    for p, n, o in zip(L2, names2, off): b += T(p[0] - o[0], p[1] + o[1], n, 12)
    return b, L1, L2, X

class SYM:
    def __init__(self, names1, names2, mid, seg):
        self.b, L1, L2, X = sym_base(names1, names2, mid)
        self.p, self.q = L1[seg], L2[seg]; self.M = (X, self.p[1]); self.mid = mid
        self.n1, self.n2 = names1[seg], names2[seg]
        self.W, self.H = 220, 128
    def problem_svg(self, scale=0.85, small=True): return svg(220, 128, self.b, scale, small)
    def fs(self):
        f = FS(220, 128); p, q, M = self.p, self.q, self.M
        tick = lambda a, c: line((a[0] + (c[0] - a[0]) / 2, a[1] - 5), (a[0] + (c[0] - a[0]) / 2, a[1] + 5), ORG, 2)
        f.add(f"対応する点 {self.n1} と {self.n2} を点線で結ぶ", self.b + line(p, q, ORG, 2, "5 3") + dot(p, ORG) + dot(q, ORG))
        f.add(f"ℓ と交わる所が {self.mid}。<b>直角</b>に交わる → ℓ ⊥ {self.n1}{self.n2}",
              self.b + line(p, q, INK, 1.3, "4 3") + dot(M, RED, 3.2) + T(M[0] + 9, M[1] - 6, self.mid, 12, RED) + right_mark(M, q, (M[0], 8), 9, RED))
        f.add(f"{self.mid} は<b>まん中</b> → {self.n1}{self.mid}＝{self.n2}{self.mid}（同じ印）",
              self.b + line(p, q, INK, 1.3, "4 3") + dot(M, RED, 3.2) + T(M[0] + 9, M[1] - 6, self.mid, 12, RED) + right_mark(M, q, (M[0], 8), 9, RED)
              + tick(p, M) + tick(M, q))
        f.add("完成！ 軸 ℓ は線分の<b>垂直二等分線</b>", f.fr[-1][1])
        return f
    @property
    def steps(self): return self.fs().fr[:-1]
    def frames_html(self, cols=4): return self.fs().html(cols, final=True)

# しきつめ図形
class TILE:
    W, H = TW, TH
    def __init__(self, src, trans_to, rots, axis, axis_name, fold_to):
        self.src, self.tt, self.rots, self.axis, self.an, self.ft = src, trans_to, rots, axis, axis_name, fold_to
    def problem_svg(self, scale=1.15, small=True): return svg(TW, TH, tile(), scale, small)
    def fs(self):
        f = FS(TW, TH); s = self.src; S = TRIS[s]
        B = "#DCEBF8"; R_ = "#FBDADA"
        f.add(f"{s} の<b>直角の向き</b>を見る（直角の印）", tile({s: B}, marks=[s]))
        f.add(f"(1) 平行移動＝向きがまったく同じ → <b>{self.tt}</b> へすべらせる", tile({s: B, self.tt: R_}, slide_arrows(S, TRIS[self.tt]), marks=[s, self.tt]))
        for deg, k in self.rots:
            f.add(f"(2) O を中心に時計回りに {deg}° 回す → <b>{k}</b>", tile({s: B, k: R_}, tile_rot_arc(S, deg) + poly([rot_pt(p, deg) for p in S], "none", RED, 2.2, "5 3")))
        a, b = self.axis
        f.add(f"(3) 直線 {self.an} で折り返す → <b>{self.ft}</b>", tile({s: B, self.ft: R_}, line(a, b, RED, 2.6, "8 3 2 3")
              + fold_arrow(S, TRIS[self.ft])))
        return f
    @property
    def steps(self): return self.fs().fr
    def frames_html(self, cols=3): return self.fs().html(cols)

def fold_arrow(S, D):
    c1, c2 = cen(S), cen(D)
    m = ((c1[0] + c2[0]) / 2, (c1[1] + c2[1]) / 2)
    n = (-(c2[1] - c1[1]), c2[0] - c1[0]); L = math.hypot(*n) or 1
    ctrl = (m[0] + n[0] / L * 28, m[1] + n[1] / L * 28)
    pts = [((1 - t) ** 2 * c1[0] + 2 * (1 - t) * t * ctrl[0] + t * t * c2[0], (1 - t) ** 2 * c1[1] + 2 * (1 - t) * t * ctrl[1] + t * t * c2[1]) for t in [i / 16 for i in range(17)]]
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{GRN}" stroke-width="2.2"/>' + ahead(pts[-3], pts[-1], GRN, 2.2, 7))

# ── データ（前の版と同じ問題） ──
q1 = GP("trans", [(1, 6), (1, 3), (4, 3)], v=(3, 2), arrow=((7, 1), (10, 3)))
q2 = GP("rot180", [(2, 5), (3, 2), (5, 3)], O=(6, 4))
q3 = GP("rot90ccw", [(7, 3), (10, 3), (10, 5)], O=(5, 3))
q4 = GP("ref", [(2, 6), (1, 2), (4, 3)], rows=8, X0=6)
t1 = GP("trans", [(2, 6), (1, 3), (4, 4)], v=(4, -1), arrow=((7, 8), (11, 7)))
t2 = GP("rot180", [(2, 5), (4, 7), (5, 4)], O=(6, 4))
t3 = GP("rot90ccw", [(7, 4), (10, 4), (10, 6)], O=(6, 2))
t4 = GP("ref", [(1, 5), (3, 7), (4, 2)], rows=8, X0=5)
s5 = SYM(ABC, DEF, "P", 0); s5t = SYM(ABC, PQR, "M", 1)
tA = TILE("ア", "カ", [(90, "ウ"), (180, "オ"), (270, "キ")], (TPp, TR), "PR", "ウ")
tI = TILE("イ", "オ", [(90, "エ"), (180, "カ"), (270, "ク")], (TQ, TS), "QS", "ク")

# 解説用（別の位置）
ex_t = GP("trans", [(1, 5), (1, 2), (3, 2)], cols=11, rows=7, v=(3, 1), arrow=((6, 1), (9, 2)))
ex_r = GP("rot90ccw", [(7, 3), (9, 3), (9, 4)], cols=11, rows=8, O=(5, 3))
ex_h = GP("rot180", [(1, 5), (3, 6), (4, 4)], cols=11, rows=8, O=(5, 4))
ex_s = GP("ref", [(1, 5), (2, 2), (4, 3)], cols=11, rows=7, X0=5)

E1 = f'''
<div class="goal"><b>本日の学習</b>　方眼の上で、平行移動・回転移動・対称移動した図をかける。<b>コマ送り図を1コマずつ</b>まねして、頂点を1つずつ動かそう。</div>
<div class="box"><span class="t">これだけ覚える！</span>　方眼の問題は <b>頂点を1つずつ</b> 動かす → 点を3つ打ってから線で結ぶ。<b>マスを数える</b>のがすべて。
<br><span style="font-size:9.5pt"><span style="color:{BLUE}">青い矢印</span>＝もとの点までのマス　<span style="color:{ORG}">オレンジの矢印</span>＝いま動かす道すじ　<span style="color:{RED}">赤</span>＝できた点・答え</span></div>
<h2><span class="u">5章-6</span> 平行移動 … 矢印と同じだけずらす</h2>
{ex_t.frames_html(3)}
<div class="hint">形も向きも変わらない。AD・BE・CF は全部 <b>平行で同じ長さ</b>。</div>
'''
E2 = f'''
<h2><span class="u">5章-7</span> 回転移動 ① … 180°（点対称移動）</h2>
<div style="font-size:10pt">O から点までの「横○・たて○」を、<b>O をはさんだ反対側へ同じだけ</b>。点と O と動いた点は一直線にならぶ。</div>
{ex_h.frames_html(3)}
'''
E3 = f'''
<h2><span class="u">5章-7</span> 回転移動 ② … 反時計回りに 90°</h2>
<div style="font-size:10pt">O から点までの L 字（右 a・上 b）を、<b>L 字ごと 90° 回す</b>と「上 a・左 b」になる。</div>
{ex_r.frames_html(3)}
<table class="t1"><tr><th>回し方</th><th>O から見た点の位置</th><th>回したあと</th></tr>
<tr><td>反時計回り 90°</td><td>右 a・上 b</td><td class="r">左 b・上 a</td></tr>
<tr><td>時計回り 90°</td><td>右 a・上 b</td><td class="r">右 b・下 a</td></tr>
<tr><td>180°（点対称移動）</td><td>右 a・上 b</td><td class="r">左 a・下 b</td></tr></table>
'''
E4 = f'''
<h2><span class="u">5章-8</span> 対称移動 … 軸までのマスを数えて反対側へ</h2>
{ex_s.frames_html(3)}
<div class="hint">図形は <b>裏返し</b> になる。A と D は ℓ から同じ距離で、AD は ℓ と<b>垂直</b>。</div>
<h2><span class="u">5章-8</span> 移動の性質（記号で答える）</h2>
<table class="t1"><tr><th style="width:18%">移動</th><th>対応する点を結ぶ線分</th><th>例（△ABC → △DEF）</th></tr>
<tr><td>平行移動</td><td><b>平行</b>で、<b>長さが等しい</b></td><td>AD ∥ BE ∥ CF、AD＝BE＝CF</td></tr>
<tr><td>回転移動</td><td>中心 O からの<b>距離が等しい</b>。<b>回した角が等しい</b></td><td>OA＝OD、∠AOD＝∠BOE＝∠COF</td></tr>
<tr><td>対称移動</td><td>対称の軸と<b>垂直</b>に交わり、軸で<b>2等分</b>される</td><td>ℓ ⊥ AD、AP＝DP</td></tr></table>
<div class="ex"><span class="q">例題1　△ABC を直線ℓ について対称移動した図形が△DEF。AD と ℓ の交点を P とする。(1) ℓ と AD の関係を記号で　(2) AP と長さが等しい線分</span></div>
{s5.frames_html(4)}
<div><span class="ansl">答え</span><span class="ans">(1) ℓ ⊥ AD　(2) DP</span></div>
'''
E5 = f'''
<h2><span class="u">5章-6・7・8</span> しきつめ図形 … 3つの移動を見分ける</h2>
<div class="ex"><span class="q">例題2　正方形 ABCD を合同な8つの直角二等辺三角形に分けた（O は中心）。ア を (1) 平行移動 (2) O を中心に回転移動 (3) 直線 PR で対称移動 して重なる三角形は？</span></div>
{tA.frames_html(3)}
<div class="row"><div><span class="ansl">答え</span><span class="ans">(1) カ　(2) ウ、オ、キ　(3) ウ</span>
<div class="miss"><span class="t">間違えやすい！</span>　ア → イ は「重なる」けれど、直角の向きが逆なので平行移動ではない。</div></div>
<div class="blue"><span class="t">見分けるコツ</span>　<b>向きが同じ → 平行</b>　<b>回っている → 回転</b>　<b>裏返し → 対称</b></div></div>
'''

U = ["5章-6", "5章-7", "5章-7", "5章-8", "5章-8", "5章-6・7・8"]
L = "方眼の問題は、頂点を1つずつ動かしてからかこう。"
def side(text, fig): return f'<div>{text}</div><div class="fig">{fig}</div>'
Q = [("△ABC を、矢印の方向に矢印の長さだけ平行移動した△DEF をかきなさい。", q1, "矢印は「右に何マス・上に何マス」か数える。"),
     ("△ABC を、点 O を中心として 180° 回転移動（点対称移動）した△DEF をかきなさい。", q2, "O から A まで「左□・上□」→ 反対側へ「右□・下□」。"),
     ("△ABC を、点 O を中心として反時計回りに 90° 回転移動した△DEF をかきなさい。", q3, "「右 a・上 b」→「左 b・上 a」。A は右2・上0。"),
     ("△ABC を、直線ℓ を対称の軸として対称移動した△DEF をかきなさい。", q4, "A から ℓ まで横に何マスか数え、反対側へ同じだけ。"),
     ("△ABC を直線ℓ について対称移動した図形が△DEF。AD と ℓ の交点を P とする。<br>(1) ℓ と AD の関係を記号で表しなさい。<br>(2) AP と長さが等しい線分を答えなさい。", s5, "軸は AD の垂直二等分線。"),
     ("正方形を合同な8つの三角形に分けた（O は中心）。<br>(1) ア を平行移動して重なる三角形<br>(2) ア を O を中心に回転移動して重なる三角形をすべて<br>(3) ア を直線 PR で対称移動して重なる三角形", tA, "平行移動は「向きがまったく同じ」もの。")]
QA = [("赤い△DEF", "矢印の始まりの点に合わせて動かす × → 向きと長さだけを使う"),
      ("赤い△DEF", "O からの向きだけ逆にして、マスの数を変えてしまう × → 数は同じ"),
      ("赤い△DEF", "時計回りに回してしまう × → 反時計回りは「左・上」の向き"),
      ("赤い△DEF", "そのまま平行移動 × → 対称移動は裏返しになる"),
      ("(1) ℓ ⊥ AD　(2) DP", "ℓ ∥ AD × → 軸と対応する点を結ぶ線は「垂直」"),
      ("(1) カ　(2) ウ、オ、キ　(3) ウ", "(1) でイ × → イは直角の向きが逆")]
TT = [("△ABC を、矢印の方向に矢印の長さだけ平行移動した△DEF をかきなさい。", t1),
      ("△ABC を、点 O を中心として 180° 回転移動（点対称移動）した△DEF をかきなさい。", t2),
      ("△ABC を、点 O を中心として反時計回りに 90° 回転移動した△DEF をかきなさい。", t3),
      ("△ABC を、直線ℓ を対称の軸として対称移動した△DEF をかきなさい。", t4),
      ("△ABC を直線ℓ について対称移動した図形が△PQR。BQ と ℓ の交点を M とする。<br>(1) ℓ と BQ の関係を記号で表しなさい。<br>(2) BM と長さが等しい線分を答えなさい。", s5t),
      ("確認問題⑥と同じ図で答えなさい。<br>(1) イ を平行移動して重なる三角形<br>(2) イ を O を中心に回転移動して重なる三角形をすべて<br>(3) イ を直線 QS で対称移動して重なる三角形", tI)]
TA = [("赤い△DEF", "上へずらす × → 矢印は右下向き"),
      ("赤い△DEF", "O をこえないで止めてしまう × → O の反対側まで"),
      ("赤い△DEF", "「右 a・上 b」→「左 b・上 a」の a と b を入れかえ忘れる"),
      ("赤い△DEF", "軸からの距離をまちがえる → 1マスずつ数える"),
      ("(1) ℓ ⊥ BQ　(2) QM", "(2) で BQ × → 半分の長さは QM"),
      ("(1) オ　(2) エ、カ、ク　(3) ク", "(1) でカ × → カは直角の向きがちがう")]

def qfig(o):
    return o.problem_svg()

if __name__ == "__main__":
    import sakuzu_kit
    # 図の大きい問題（①〜④）と、文と図を横にならべる問題（⑤⑥）
    def qtext(i, items):
        t, o = items[i][0], items[i][1]
        return side(t, o.problem_svg()) if isinstance(o, (SYM, TILE)) else t
    class Wrap:
        def __init__(self, o, text): self.o, self.text = o, text
        def problem_svg(self): return "" if isinstance(self.o, (SYM, TILE)) else self.o.problem_svg()
        @property
        def steps(self): return self.o.steps
        @property
        def W(self): return self.o.W
        @property
        def H(self): return self.o.H
        def frames_html(self, cols=4): return self.o.frames_html(3 if isinstance(self.o, (GP, TILE)) else 4)
    Q2 = [(qtext(i, Q), Wrap(Q[i][1], ""), Q[i][2]) for i in range(6)]
    T2 = [(qtext(i, TT), Wrap(TT[i][1], "")) for i in range(6)]
    make(NAME, TITLE, U, [("解説①", E1), ("解説②", E2), ("解説③", E3), ("解説④", E4), ("解説⑤", E5)],
         Q2, QA, [], T2, TA, [], [15, 15, 20, 15, 15, 20], [1, 2, 3, 4, 4, 5], L)
