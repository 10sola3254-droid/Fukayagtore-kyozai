# 中1 6章-1 いろいろな立体（多面体・正多面体）／6章-8 面や線を動かしてできる立体・回転体
import asyncio
from common import *

NAME = "kuukan-6-01-08-tamentai-kaitentai"
CHIP = "中1 数学"
TITLE = "6章-1・8 いろいろな立体（多面体）と回転体"
FOOT = TITLE
L = 'stroke="#111" stroke-width="1.6" fill="none"'
D = 'stroke="#111" stroke-width="1.3" fill="none" stroke-dasharray="4 3"'
AX = 'stroke="#C00000" stroke-width="1.4" stroke-dasharray="8 3 2 3"'
FILL = 'fill="#DCEBF8"'

def svg(w, h, body):
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" style="font-family:BIZ UDPGothic">{body}</svg>'

def t(x, y, s, size=11, c="#111", a="middle", b=False):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{a}"{" font-weight=\"bold\"" if b else ""}>{s}</text>'

# ── 立体の図 ──
def prism3(cap="三角柱"):
    return svg(90, 105, f'<polygon points="15,25 55,15 75,30" {FILL} {L}/><line x1="15" y1="25" x2="15" y2="80" {L}/><line x1="75" y1="30" x2="75" y2="85" {L}/>'
               f'<line x1="55" y1="15" x2="55" y2="70" {D}/><polyline points="15,80 75,85" {L}/><polyline points="15,80 55,70 75,85" {D}/>' + t(45, 100, cap))

def prism4(cap="四角柱"):
    return svg(90, 105, f'<polygon points="12,25 52,25 72,12 32,12" {FILL} {L}/><line x1="12" y1="25" x2="12" y2="82" {L}/><line x1="52" y1="25" x2="52" y2="82" {L}/><line x1="72" y1="12" x2="72" y2="69" {L}/>'
               f'<line x1="32" y1="12" x2="32" y2="69" {D}/><polyline points="12,82 52,82 72,69" {L}/><polyline points="12,82 32,69 72,69" {D}/>' + t(45, 100, cap))

def cylinder(cap="円柱"):
    return svg(90, 105, f'<ellipse cx="45" cy="20" rx="30" ry="9" {FILL} {L}/><line x1="15" y1="20" x2="15" y2="78" {L}/><line x1="75" y1="20" x2="75" y2="78" {L}/>'
               f'<path d="M15,78 A30,9 0 0,0 75,78" {L}/><path d="M15,78 A30,9 0 0,1 75,78" {D}/>' + t(45, 100, cap))

def pyramid4(cap="四角錐"):
    return svg(90, 105, f'<polyline points="12,78 52,78 72,65" {L}/><polyline points="12,78 32,65 72,65" {D}/>'
               f'<line x1="42" y1="10" x2="12" y2="78" {L}/><line x1="42" y1="10" x2="52" y2="78" {L}/><line x1="42" y1="10" x2="72" y2="65" {L}/><line x1="42" y1="10" x2="32" y2="65" {D}/>' + t(45, 100, cap))

def cone(cap="円錐"):
    return svg(90, 105, f'<line x1="45" y1="8" x2="15" y2="76" {L}/><line x1="45" y1="8" x2="75" y2="76" {L}/>'
               f'<path d="M15,76 A30,9 0 0,0 75,76" {L}/><path d="M15,76 A30,9 0 0,1 75,76" {D}/>' + t(45, 100, cap))

def sphere(cap="球"):
    return svg(90, 105, f'<circle cx="45" cy="45" r="32" {FILL} {L}/><path d="M13,45 A32,9 0 0,0 77,45" {L}/><path d="M13,45 A32,9 0 0,1 77,45" {D}/>' + t(45, 100, cap))

# ── 回転の図（平面図形 ＋ 軸 → 立体） ──
def rot_rect(h_lab="5cm", w_lab="2cm", top="A", bot="B", r1="D", r2="C", solid=True, small=False):
    """左の辺（AB）を軸に長方形を回す図（cm の比に合わせる）"""
    try: hc, wc = float(h_lab[:-2]), float(w_lab[:-2])
    except ValueError: hc, wc = 5, 2.5
    k = min(80 / hc, 50 / wc); H, W = hc * k, wc * k; y0 = 95 - H
    body = (f'<line x1="30" y1="5" x2="30" y2="105" {AX}/>' + t(30, 116, "軸", 9, "#C00000") +
            f'<rect x="30" y="{y0}" width="{W}" height="{H}" {FILL} {L}/>' +
            t(22, y0 + 3, top, 11, b=True) + t(22, 100, bot, 11, b=True) + t(38 + W, y0 + 3, r1, 11, b=True) + t(38 + W, 100, r2, 11, b=True) +
            t(14, 95 - H / 2, h_lab, 10, "#1F4E79") + t(30 + W / 2, 108, w_lab, 10, "#1F4E79") +
            '<path d="M40,8 A14,5 0 1,0 20,8" fill="none" stroke="#C00000" stroke-width="1.3" marker-end="url(#ar)"/>')
    if solid:
        body += ('<text x="100" y="60" font-size="18" fill="#C00000">⇒</text>' +
                 f'<g transform="translate(120,8)"><ellipse cx="40" cy="8" rx="40" ry="8" {FILL} {L}/><line x1="0" y1="8" x2="0" y2="87" {L}/><line x1="80" y1="8" x2="80" y2="87" {L}/>'
                 f'<path d="M0,87 A40,8 0 0,0 80,87" {L}/><path d="M0,87 A40,8 0 0,1 80,87" {D}/><line x1="40" y1="-4" x2="40" y2="100" {AX}/></g>')
    w = 210 if solid else 95
    return svg(w, 122, '<defs><marker id="ar" markerWidth="6" markerHeight="6" refX="3" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="#C00000"/></marker></defs>' + body)

def rot_tri(h_lab="6cm", w_lab="3cm", top="A", bot="C", r="B", solid=True):
    """左の辺（AC）を軸に直角三角形を回す図（∠C＝90°、cm の比に合わせる）"""
    try: hc, wc = float(h_lab[:-2]), float(w_lab[:-2])
    except ValueError: hc, wc = 6, 3
    k = min(80 / hc, 50 / wc); H, W = hc * k, wc * k; y0 = 95 - H
    body = (f'<line x1="30" y1="5" x2="30" y2="105" {AX}/>' + t(30, 116, "軸", 9, "#C00000") +
            f'<polygon points="30,{y0} 30,95 {30 + W},95" {FILL} {L}/><polyline points="30,87 38,87 38,95" stroke="#111" fill="none"/>' +
            t(22, y0 + 3, top, 11, b=True) + t(22, 100, bot, 11, b=True) + t(38 + W, 100, r, 11, b=True) +
            t(14, 95 - H / 2, h_lab, 10, "#1F4E79") + t(30 + W / 2, 108, w_lab, 10, "#1F4E79"))
    if solid:
        body += ('<text x="100" y="60" font-size="18" fill="#C00000">⇒</text>' +
                 f'<g transform="translate(120,8)"><line x1="40" y1="5" x2="0" y2="87" {L}/><line x1="40" y1="5" x2="80" y2="87" {L}/>'
                 f'<path d="M0,87 A40,8 0 0,0 80,87" {L}/><path d="M0,87 A40,8 0 0,1 80,87" {D}/><line x1="40" y1="-4" x2="40" y2="100" {AX}/></g>')
    return svg(210 if solid else 95, 122, body)

def rot_semi():
    body = (f'<line x1="30" y1="5" x2="30" y2="105" {AX}/>' + t(30, 116, "軸", 9, "#C00000") +
            f'<path d="M30,15 A40,40 0 0,1 30,95 Z" {FILL} {L}/>' +
            '<text x="100" y="60" font-size="18" fill="#C00000">⇒</text>' +
            f'<g transform="translate(120,8)"><circle cx="40" cy="47" r="40" {FILL} {L}/><path d="M0,47 A40,10 0 0,0 80,47" {L}/><path d="M0,47 A40,10 0 0,1 80,47" {D}/><line x1="40" y1="-4" x2="40" y2="100" {AX}/></g>')
    return svg(210, 122, body)

def move_face():
    """三角形を垂直に動かして三角柱"""
    return svg(200, 110,
               f'<polygon points="15,85 70,85 50,65" {FILL} {L}/>' + t(42, 104, "三角形", 10) +
               '<text x="85" y="60" font-size="18" fill="#C00000">⇒</text>' +
               f'<g transform="translate(110,0)"><polygon points="10,30 65,30 45,10" {FILL} {L}/><line x1="10" y1="30" x2="10" y2="85" {L}/><line x1="65" y1="30" x2="65" y2="85" {L}/><line x1="45" y1="10" x2="45" y2="65" {D}/>'
               f'<line x1="10" y1="85" x2="65" y2="85" {L}/><polyline points="10,85 45,65 65,85" {D}/>'
               '<line x1="80" y1="85" x2="80" y2="32" stroke="#C00000" stroke-width="1.5" marker-end="url(#ar2)"/></g>' +
               '<defs><marker id="ar2" markerWidth="6" markerHeight="6" refX="3" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="#C00000"/></marker></defs>' +
               t(150, 104, "三角柱（動かした長さ＝高さ）", 9.5))

# ───────── ページ ─────────
P = []
TOTAL = 8

# 解説①
body = f'''
<div class="goal"><b>本日の学習</b>　立体の名前と、面・辺・頂点の数を答えられる。回転させてできる立体（回転体）がわかる。</div>
<h2><span class="u">6章-1</span> いろいろな立体（多面体）</h2>
<div class="row" style="justify-content:space-around;text-align:center">
<div>{prism3()}</div><div>{prism4()}</div><div>{pyramid4()}</div><div>{cylinder()}</div><div>{cone()}</div><div>{sphere()}</div></div>
<div class="row">
<div class="box"><div class="t">これだけ覚える！</div>
・<ruby>角柱<rt>かくちゅう</rt></ruby>・<ruby>円柱<rt>えんちゅう</rt></ruby>：底面が2つ（上と下）。<br>
・<ruby>角錐<rt>かくすい</rt></ruby>・<ruby>円錐<rt>えんすい</rt></ruby>：底面が1つ ＋ とがった<ruby>頂点<rt>ちょうてん</rt></ruby>。<br>
・<b>平面だけ</b>で囲まれた立体を <span class="r"><ruby>多面体<rt>ためんたい</rt></ruby></span> という。<br>
　→ <b>曲がった面</b>がある円柱・円錐・球は多面体ではない。</div>
<div class="blue"><div class="t">面・辺・頂点の数（底面が □角形）</div>
<table class="t1"><tr><th></th><th>面</th><th>辺</th><th>頂点</th></tr>
<tr><td>□角柱</td><td>□＋2</td><td>□×3</td><td>□×2</td></tr>
<tr><td>□角錐</td><td>□＋1</td><td>□×2</td><td>□＋1</td></tr></table>
<span style="font-size:9.5pt">例：三角柱 → 面 3＋2＝5、辺 3×3＝9、頂点 3×2＝6</span></div></div>
<h3>正多面体（すべての面が同じ正多角形で、どの頂点にも同じ数の面が集まる）は 5種類だけ</h3>
<table class="t1"><tr><th>名前</th><th>正四面体</th><th>正六面体（立方体）</th><th>正八面体</th><th>正十二面体</th><th>正二十面体</th></tr>
<tr><td>面の形</td><td>正三角形</td><td>正方形</td><td>正三角形</td><td>正五角形</td><td>正三角形</td></tr>
<tr><td>面の数</td><td>4</td><td>6</td><td>8</td><td>12</td><td>20</td></tr></table>
<div class="ex"><span class="q">例題1　五角柱の面・辺・頂点の数を求めなさい。</span>
<div class="hint">💡ヒント（最初の一手）　底面の形（五角形 → □＝5）を見つけて、表の式に入れる。</div>
{steps("底面は五角形<br>→ □＝5", "面＝5＋2＝<span class='r'>7</span>", "辺＝5×3＝<span class='r'>15</span><br>（上5・下5・横5）", "頂点＝5×2＝<span class='r'>10</span><br>（上5・下5）")}
<span class="ansl">答え</span><span class="ans">面 7、辺 15、頂点 10</span></div>
<div class="miss"><span class="t">間違えやすい！</span>　五角柱の面を「5」としない（上と下の底面2つをたす → 7）。円柱・円錐・球は多面体ではない。</div>
'''
P.append(("解説①", body))

# 解説②
body = f'''
<h2><span class="u">6章-8</span> 面や線を動かしてできる立体・回転体</h2>
<h3>① 面を動かす：平面図形をまっすぐ上に動かすと柱になる</h3>
<div class="row"><div class="fig">{move_face()}</div>
<div class="box"><div class="t">ポイント</div>三角形 → 三角柱、円 → 円柱。<br>動かした長さが立体の<b>高さ</b>になる。<br>円柱・円錐の側面をえがく線分を <span class="r"><ruby>母線<rt>ぼせん</rt></ruby></span> という。</div></div>
<h3>② <ruby>回転体<rt>かいてんたい</rt></ruby>：平面図形を、1つの直線（<ruby>回転の軸<rt>かいてんのじく</rt></ruby>）のまわりに1回転させてできる立体</h3>
<table class="t1"><tr><th>長方形 → 円柱</th><th>直角三角形 → 円錐</th><th>半円 → 球</th></tr>
<tr><td>{rot_rect("", "", "", "", "", "")}</td><td>{rot_tri("", "", "", "", "")}</td><td>{rot_semi()}</td></tr></table>
<div class="ex"><span class="q">例題2　長方形ABCD（AB＝4cm、BC＝3cm）を、辺ABを軸として1回転させる。できる立体の名前と、底面の半径・高さを答えなさい。</span>
<div class="hint">💡ヒント（最初の一手）　軸の辺 → 高さ、軸から一番遠い所までの長さ → 底面の半径。</div>
<div class="row"><div class="fig" style="flex:0 0 220px">{rot_rect("4cm", "3cm")}</div>
{steps("長方形を回す<br>→ <span class='r'>円柱</span>", "軸 AB の長さ<br>→ 高さ＝<span class='r'>4cm</span>", "軸から辺CDまで<br>BC → 半径＝<span class='r'>3cm</span>")}</div>
<span class="ansl">答え</span><span class="ans">円柱、底面の半径 3cm、高さ 4cm</span></div>
<div class="ex"><span class="q">例題3　∠C＝90°の直角三角形ABC（AC＝4cm、BC＝3cm）を、辺ACを軸として1回転させる。できる立体の名前と、底面の半径・高さを答えなさい。</span>
<div class="row"><div class="fig" style="flex:0 0 220px">{rot_tri("4cm", "3cm")}</div>
{steps("直角三角形を回す<br>→ <span class='r'>円錐</span>", "軸 AC の長さ<br>→ 高さ＝<span class='r'>4cm</span>", "BC が回って底面に<br>→ 半径＝<span class='r'>3cm</span>")}</div>
<span class="ansl">答え</span><span class="ans">円錐、底面の半径 3cm、高さ 4cm</span></div>
<div class="miss"><span class="t">間違えやすい！</span>　半径と高さを逆にしない。<b>軸になった辺が高さ</b>。どの辺を軸にするかで、できる立体の形が変わる。</div>
'''
P.append(("解説②", body))

# 確認問題
U = ["6章-1", "6章-1", "6章-1", "6章-1", "6章-8", "6章-8"]
Q = [
 ("次のア〜オのうち、多面体をすべて選びなさい。<br>ア 三角柱　イ 円柱　ウ 四角錐　エ 球　オ 立方体", "", "曲がった面がある立体は多面体ではない。"),
 ("六角柱の面・辺・頂点の数をそれぞれ求めなさい。", "", "底面は六角形 → □＝6。面は□＋2、辺は□×3、頂点は□×2。"),
 ("四角錐の面・辺・頂点の数をそれぞれ求めなさい。", "", "角錐は底面が1つ。面は□＋1、辺は□×2、頂点は□＋1。"),
 ("すべての面が合同な正三角形で、面の数が8つの正多面体の名前を答えなさい。", "", "正多面体の名前は「正＋面の数＋面体」。"),
 ("長方形ABCD（AB＝5cm、BC＝2cm）を、辺ABを軸として1回転させる。できる立体の名前と、底面の半径・高さを答えなさい。", rot_rect("5cm", "2cm", solid=False), "軸になる辺 AB が高さ。"),
 ("∠C＝90°の直角三角形ABC（AC＝6cm、BC＝3cm）を、辺ACを軸として1回転させる。できる立体の名前と、底面の半径・高さを答えなさい。", rot_tri("6cm", "3cm", solid=False), "直角三角形を回すと円錐。軸 AC が高さ。"),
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
 aq(0, Q[0][0], "ア、ウ、オ", steps("曲がった面がある<br>イ 円柱・エ 球 → ×", "平面だけ<br>ア 三角柱・ウ 四角錐・オ 立方体 → ○"), "円柱を選んでしまう × → 円柱は側面が曲がっているので多面体ではない"),
 aq(1, Q[1][0], "面 8、辺 18、頂点 12", steps("底面は六角形<br>→ □＝6", "面＝6＋2＝8", "辺＝6×3＝18", "頂点＝6×2＝12"), "面 6 × → 上と下の底面をたして 8"),
 aq(2, Q[2][0], "面 5、辺 8、頂点 5", steps("底面は四角形<br>→ □＝4", "面＝4＋1＝5", "辺＝4×2＝8<br>（底面4・横4）", "頂点＝4＋1＝5<br>（底面4・上1）"), "辺 12 × → 角錐は □×2（角柱の □×3 とまちがえない）"),
 aq(3, Q[3][0], "正八面体", steps("面の数は 8", "正 ＋ 八 ＋ 面体<br>→ 正八面体"), "正八角形 × → 面の形ではなく、面の数で名前が決まる"),
]
A2 = [
 aq(4, Q[4][0], "円柱、底面の半径 2cm、高さ 5cm", steps("長方形を回す → 円柱", "軸 AB → 高さ＝5cm", "BC が半径 → 2cm"), "半径 5cm・高さ 2cm × → 軸の辺が高さ"),
 aq(5, Q[5][0], "円錐、底面の半径 3cm、高さ 6cm", steps("直角三角形を回す → 円錐", "軸 AC → 高さ＝6cm", "BC が回って底面 → 半径 3cm"), "円柱 × → 三角形を回すと先がとがった円錐"),
]
P.append(("確認問題　解答・解説①", redo + "".join(A1)))
P.append(("確認問題　解答・解説②", "".join(A2) + '<div class="box"><div class="t">解き直しが終わったら</div>例：確認問題②と⑤が× → チェックテスト②と⑤を解く。全部○の人は全問解いて力だめし。</div>'))

# チェックテスト
T = [
 ("次のア〜オのうち、多面体をすべて選びなさい。<br>ア 円錐　イ 三角錐　ウ 五角柱　エ 円柱　オ 正八面体", ""),
 ("八角柱の面・辺・頂点の数をそれぞれ求めなさい。", ""),
 ("五角錐の面・辺・頂点の数をそれぞれ求めなさい。", ""),
 ("すべての面が合同な正方形で、面の数が6つの正多面体の名前を答えなさい。", ""),
 ("長方形ABCD（AB＝3cm、BC＝4cm）を、辺ABを軸として1回転させる。できる立体の名前と、底面の半径・高さを答えなさい。", rot_rect("3cm", "4cm", solid=False)),
 ("∠C＝90°の直角三角形ABC（AC＝5cm、BC＝2cm）を、辺ACを軸として1回転させる。できる立体の名前と、底面の半径・高さを答えなさい。", rot_tri("5cm", "2cm", solid=False)),
]
PTS = [15, 15, 15, 15, 20, 20]
body = testhead(U) + '<div style="font-weight:bold;margin:4px 0">次の問いに答えなさい。</div><div class="grid">' + \
    "".join(qbox(i, U[i], q[0], q[1], same=True, pt=PTS[i]) for i, q in enumerate(T)) + '</div>'
P.append(("チェックテスト", body))
B = [
 aq(0, T[0][0], "イ、ウ、オ", steps("曲がった面がある<br>ア 円錐・エ 円柱 → ×", "平面だけ<br>イ・ウ・オ → ○"), "円錐を選ぶ × → 底面のまわりが曲がった面", go=False, p=1),
 aq(1, T[1][0], "面 10、辺 24、頂点 16", steps("□＝8", "面＝8＋2＝10", "辺＝8×3＝24", "頂点＝8×2＝16"), "面 8 × → 底面2つをたす", go=False, p=1),
 aq(2, T[2][0], "面 6、辺 10、頂点 6", steps("□＝5", "面＝5＋1＝6", "辺＝5×2＝10", "頂点＝5＋1＝6"), "辺 15 × → 角錐は □×2", go=False, p=1),
 aq(3, T[3][0], "正六面体（立方体）", steps("面の数は 6", "正 ＋ 六 ＋ 面体"), "正方形体 × → 面の数で名前をつける", go=False, p=1),
 aq(4, T[4][0], "円柱、底面の半径 4cm、高さ 3cm", steps("長方形 → 円柱", "軸 AB → 高さ 3cm", "BC → 半径 4cm"), "半径 3cm × → 軸 AB が高さ、BC が半径", go=False, p=2),
 aq(5, T[5][0], "円錐、底面の半径 2cm、高さ 5cm", steps("直角三角形 → 円錐", "軸 AC → 高さ 5cm", "BC → 半径 2cm"), "半径と高さを逆にしない", go=False, p=2),
]
P.append(("チェックテスト　解答・解説①", "".join(B[:3])))
P.append(("チェックテスト　解答・解説②", "".join(B[3:])))

html = [page(lab, CHIP, TITLE, b, i + 1, len(P), FOOT) for i, (lab, b) in enumerate(P)]
asyncio.run(build(NAME, html))
