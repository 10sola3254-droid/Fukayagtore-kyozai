# 中2 5章-16 平行線と面積（等積変形）
import asyncio
from common import *

NAME = "heikousen-menseki-5-16"
CHIP = "中2 数学"
TITLE = "5章-16 平行線と面積"
FOOT = TITLE
L = 'stroke="#111" stroke-width="1.6" fill="none"'
LN = 'stroke="#2E75B6" stroke-width="1.4"'
DS = 'stroke="#C00000" stroke-width="1.3" stroke-dasharray="5 3"'
F1 = 'fill="#FFD9D9" fill-opacity="0.75"'
F2 = 'fill="#D6E8FA" fill-opacity="0.75"'

def svg(w, h, body):
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" style="font-family:BIZ UDPGothic">{body}</svg>'

def t(x, y, s, size=12, c="#111", b=True):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="middle"{" font-weight=\"bold\"" if b else ""}>{s}</text>'

def poly(pts, attr):
    return f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" {attr}/>'

def para_lines(p="P", q="Q", a="A", b="B", l="ℓ", m="m", shade=None):
    """ℓ∥m、ℓ上に P・Q、m上に A・B"""
    P, Q, A, B = (60, 22), (170, 22), (40, 102), (130, 102)
    s = ""
    if shade in ("P", "both"): s += poly([P, A, B], F1)
    if shade in ("Q", "both"): s += poly([Q, A, B], F2)
    return svg(230, 122, s + f'<line x1="10" y1="22" x2="220" y2="22" {LN}/><line x1="10" y1="102" x2="220" y2="102" {LN}/>' +
               poly([P, A, B], L) + poly([Q, A, B], L) +
               t(P[0], 15, p) + t(Q[0], 15, q) + t(A[0], 118, a) + t(B[0], 118, b) + t(222, 18, l, 11, "#2E75B6") + t(222, 98, m, 11, "#2E75B6") +
               '<line x1="195" y1="22" x2="195" y2="102" stroke="#555" stroke-width="1" stroke-dasharray="2 2"/>' + t(205, 66, "h", 11, "#555", False))

TA, TD, TB, TC = (70, 20), (160, 20), (25, 112), (225, 112)
def _o():
    # AC と BD の交点
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = TA, TC, TB, TD
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / d
    py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / d
    return round(px, 1), round(py, 1)
TO = _o()

def trap(shade=(), lab_ad="", lab_bc="", h=""):
    s = ""
    for pts, f in shade: s += poly(pts, f)
    body = s + poly([TA, TD, TC, TB], L) + f'<line x1="{TA[0]}" y1="{TA[1]}" x2="{TC[0]}" y2="{TC[1]}" {L}/><line x1="{TB[0]}" y1="{TB[1]}" x2="{TD[0]}" y2="{TD[1]}" {L}/>' + \
        t(TA[0] - 6, 14, "A") + t(TD[0] + 6, 14, "D") + t(TB[0] - 8, 124, "B") + t(TC[0] + 8, 124, "C") + t(TO[0], TO[1] - 8, "O", 11)
    body += '<text x="112" y="24" font-size="10" fill="#2E75B6">▶</text><text x="122" y="116" font-size="10" fill="#2E75B6">▶</text>'
    if lab_ad: body += t(115, 12, lab_ad, 10, "#1F4E79", False)
    if lab_bc: body += t(125, 134, lab_bc, 10, "#1F4E79", False)
    if h: body += f'<line x1="70" y1="20" x2="70" y2="112" stroke="#555" stroke-dasharray="2 2"/>' + t(80, 72, h, 10, "#555", False)
    return svg(250, 138, body)

def parag(shade=True):
    A, D, B, C, P = (60, 20), (210, 20), (25, 110), (175, 110), (130, 20)
    s = poly([P, B, C], F1) if shade else ""
    return svg(240, 128, s + poly([A, D, C, B], L) + poly([P, B, C], L) + t(A[0] - 6, 14, "A") + t(D[0] + 6, 14, "D") + t(B[0] - 8, 124, "B") + t(C[0] + 8, 124, "C") + t(P[0], 13, "P"))

def tosekiq(show_e=True, shade=False):
    """四角形ABCD → Dを通りACに平行な線とBCの延長の交点E"""
    A, B, C, D, E = (60, 20), (20, 115), (150, 115), (170, 50), (231, 115)
    s = poly([A, B, E], F1) if shade else ""
    body = s + poly([A, B, C, D], L) + f'<line x1="{A[0]}" y1="{A[1]}" x2="{C[0]}" y2="{C[1]}" {DS}/>'
    if show_e:
        body += f'<line x1="{C[0]}" y1="{C[1]}" x2="{E[0]}" y2="{E[1]}" {L}/><line x1="{D[0]}" y1="{D[1]}" x2="{E[0]}" y2="{E[1]}" {DS}/>' + t(E[0] + 5, 130, "E")
        if shade: body += f'<line x1="{A[0]}" y1="{A[1]}" x2="{E[0]}" y2="{E[1]}" stroke="#C00000" stroke-width="1.6"/>'
    body += t(A[0] - 6, 14, "A") + t(B[0] - 6, 130, "B") + t(C[0], 130, "C") + t(D[0] + 9, 48, "D")
    return svg(250, 134, body)

def tosekiq2(shade=False):
    """チェックテスト用：Aを通りBDに平行な線とCBの延長の交点E"""
    A, B, C, D, E = (80, 40), (110, 120), (230, 120), (170, 30), (27, 120)
    s = poly([E, C, D], F1) if shade else ""
    body = s + poly([A, B, C, D], L) + f'<line x1="{B[0]}" y1="{B[1]}" x2="{D[0]}" y2="{D[1]}" {DS}/>' + \
        f'<line x1="{E[0]}" y1="{E[1]}" x2="{B[0]}" y2="{B[1]}" {L}/><line x1="{A[0]}" y1="{A[1]}" x2="{E[0]}" y2="{E[1]}" {DS}/>' + \
        t(A[0] - 8, 38, "A") + t(B[0], 135, "B") + t(C[0] + 6, 135, "C") + t(D[0] + 6, 25, "D") + t(E[0] - 4, 135, "E")
    return svg(250, 140, body)

P = []
# 解説①
body = f'''
<div class="goal"><b>本日の学習</b>　平行線を使って、面積が等しい三角形を見つけられる。四角形を面積を変えずに三角形にかえられる（<ruby>等積変形<rt>とうせきへんけい</rt></ruby>）。</div>
<h2><span class="u">5章-16</span> 平行線と面積</h2>
<div class="row"><div class="fig" style="flex:0 0 245px">{para_lines(shade="both")}</div>
<div class="box"><div class="t">これだけ覚える！</div>
ℓ∥m のとき、<b>底辺 AB が同じ</b>で、頂点 P・Q が ℓ 上にある三角形は<br>
<b>高さ h が同じ</b> → <span class="r">△PAB＝△QAB</span>（面積が等しい）<br>
<span style="font-size:9.5pt">三角形の面積＝底辺×高さ×{fr(1, 2)}　→ 底辺も高さも同じなので、面積も同じ。</span></div></div>
<div class="blue"><div class="t">見つけ方の3ステップ</div>
① 平行な2本の線（ℓ∥m、AD∥BC など）を見つける　② 一方の線の上に<b>共通の底辺</b>をとる　③ もう一方の線の上に頂点がある三角形をさがす</div>
<div class="ex"><span class="q">例題1　AD∥BC の台形 ABCD で、対角線の交点を O とする。(1) △ABC と面積が等しい三角形　(2) △ABO と面積が等しい三角形　を答えなさい。</span>
<div class="hint">💡ヒント（最初の一手）　AD∥BC → 底辺 BC が共通で、頂点が AD 上にある三角形をさがす。</div>
<div class="row"><div class="fig" style="flex:0 0 255px">{trap(shade=[([TA, TB, TC], F1), ([TD, TB, TC], F2)])}</div>
<div>{steps("(1) 底辺 BC が共通<br>頂点 A・D は AD 上", "AD∥BC → 高さが同じ<br>△ABC＝<span class='r'>△DBC</span>")}
{steps("(2) △ABC から △OBC をひく → △ABO", "△DBC から △OBC をひく → △DCO", "同じものから同じものをひく<br>→ △ABO＝<span class='r'>△DCO</span>")}</div></div>
<span class="ansl">答え</span><span class="ans">(1) △DBC　(2) △DCO</span></div>
<div class="miss"><span class="t">間違えやすい！</span>　△ABO と △ADO（となりどうし）は等しいとは限らない。「共通の底辺」と「平行線」を必ず確かめる。</div>
'''
P.append(("解説①", body))

# 解説②
body = f'''
<h2><span class="u">5章-16</span> 平行四辺形の中の三角形・等積変形</h2>
<h3>① 平行四辺形の辺上に頂点がある三角形</h3>
<div class="row"><div class="fig" style="flex:0 0 245px">{parag()}</div>
<div class="ex" style="margin:0"><span class="q">例題2　平行四辺形 ABCD の面積は 40cm² である。辺 AD 上に点 P をとるとき、△PBC の面積を求めなさい。</span>
<div class="hint">💡ヒント（最初の一手）　△PBC は底辺 BC・高さが平行四辺形と同じ → 平行四辺形の半分。</div>
{steps("底辺 BC・高さが<br>平行四辺形と同じ", f"△PBC＝40×{fr(1, 2)}", f"＝{fr(cx(40, 20), cx(2))}＝<span class='r'>20</span>")}
<span class="ansl">答え</span><span class="ans">20cm²</span></div></div>
<h3>② <ruby>等積変形<rt>とうせきへんけい</rt></ruby>：四角形を、面積を変えずに三角形にかえる</h3>
<div class="ex"><span class="q">例題3　四角形 ABCD で、点 D を通り対角線 AC に平行な直線と、辺 BC の延長との交点を E とする。四角形 ABCD と面積が等しい三角形を答えなさい。</span>
<div class="hint">💡ヒント（最初の一手）　AC∥DE → 底辺 AC が共通な △ACD と △ACE は面積が等しい。</div>
<div class="row"><div class="fig" style="flex:0 0 255px">{tosekiq(shade=True)}</div>
<div>{steps("四角形ABCD<br>＝△ABC＋<span class='y'>△ACD</span>", "AC∥DE、底辺 AC が共通<br><span class='y'>△ACD</span>＝<span class='y'>△ACE</span>", "△ABC＋△ACE<br>＝<span class='r'>△ABE</span>")}</div></div>
<span class="ansl">答え</span><span class="ans">△ABE</span></div>
<div class="miss"><span class="t">間違えやすい！</span>　△ACE と答えない。四角形全体と等しいのは、△ABC と △ACE を合わせた <b>△ABE</b>。</div>
'''
P.append(("解説②", body))

U = ["5章-16"] * 6
Q = [
 ("ℓ∥m で、点 P・Q は ℓ 上、点 A・B は m 上にある。△PAB と面積が等しい三角形を答えなさい。", para_lines(), "底辺 AB が共通。頂点が ℓ 上にあるもう1つの三角形は？"),
 ("AD∥BC の台形 ABCD で、対角線の交点を O とする。△ABD と面積が等しい三角形を答えなさい。", trap(), "AD∥BC → 底辺 AD が共通で、頂点が BC 上にある三角形。"),
 ("②の台形で、△ABO と面積が等しい三角形を答えなさい。", "", "△ABC と △DBC から、同じ △OBC をひく。"),
 ("平行四辺形 ABCD の面積は 36cm² である。辺 AD 上に点 P をとるとき、△PBC の面積を求めなさい。", parag(False), "△PBC は平行四辺形の半分。"),
 ("AD∥BC の台形 ABCD で、AD＝4cm、BC＝8cm、高さは 5cm である。△ABC の面積を求めなさい。", trap(lab_ad="4cm", lab_bc="8cm", h="5cm"), "底辺 BC＝8cm、高さ＝5cm。"),
 ("四角形 ABCD で、点 D を通り AC に平行な直線と、辺 BC の延長との交点を E とする。四角形 ABCD と面積が等しい三角形を答えなさい。", tosekiq(), "△ACD＝△ACE を使う。"),
]
body = howto() + '<div style="font-weight:bold;margin:3px 0">次の問いに答えなさい。</div><div class="grid">' + \
    "".join(qbox(i, U[i], q[0], q[1], q[2]) for i, q in enumerate(Q)) + '</div>' + record(U)
P.append(("確認問題", body))

def aq(i, q, ans, st, miss, fig="", go=True, p=None):
    lab = f'<span class="go">×だったら → チェックテスト{CIRC[i]}へ</span>' if go else f'<span class="go2">まだ×なら → p.{p}（{U[i]}）を読み直す</span>'
    f = f'<div class="fig" style="flex:0 0 255px">{fig}</div>' if fig else ""
    return (f'<div class="aq">{lab}<b>{CIRC[i]}</b><span class="utag">{U[i]}</span><div class="re">{q}</div>'
            f'<span class="ansl">答え</span><span class="ans">{ans}</span><div class="row">{f}<div>{st}</div></div><div class="miss" style="margin:2px 0"><span class="t">間違えやすい！</span> {miss}</div></div>')

redo = ('<div class="blue"><div class="t">解き直しのしかた</div>□ ① ×の問題の解説を読んで、どこで間違えたか見つける　□ ② 解説をかくして、ノートにもう一度自分で解く　'
        '□ ③ 解けたら記録表「解き直し」に✓　□ ④ ×だった番号と同じ番号のチェックテストを解く</div>')
A = [
 aq(0, Q[0][0], "△QAB", steps("底辺 AB が共通", "P・Q は ℓ 上、ℓ∥m<br>→ 高さが同じ", "△PAB＝△QAB"), "△PQA × → 底辺 AB が共通な三角形をさがす"),
 aq(1, Q[1][0], "△ACD", steps("底辺 AD が共通", "B・C は BC 上<br>AD∥BC → 高さが同じ", "△ABD＝△ACD"), "△DBC と答える × → 底辺 AD をもつ三角形をさがす"),
 aq(2, Q[2][0], "△DCO", steps("△ABC＝△DBC", "どちらからも △OBC をひく", "△ABO＝△DCO"), "△ADO × → 等しいとは限らない"),
]
A2 = [
 aq(3, Q[3][0], "18cm²", steps("底辺・高さが平行四辺形と同じ", f"△PBC＝36×{fr(1, 2)}", f"＝{fr(cx(36, 18), cx(2))}＝18"), "36cm² × → 三角形は半分"),
 aq(4, Q[4][0], "20cm²", steps("△ABC は底辺 BC＝8、高さ 5", f"8×5×{fr(1, 2)}＝{fr(cx(40, 20), cx(2))}", "＝20"), "AD＝4 を底辺にしない × → △ABC の底辺は BC"),
 aq(5, Q[5][0], "△ABE", steps("四角形ABCD＝△ABC＋△ACD", "AC∥DE → △ACD＝△ACE", "△ABC＋△ACE＝△ABE"), "△ACE × → △ABC と合わせて △ABE", fig=tosekiq(shade=True)),
]
P.append(("確認問題　解答・解説①", redo + "".join(A)))
P.append(("確認問題　解答・解説②", "".join(A2) + '<div class="box"><div class="t">解き直しが終わったら</div>例：確認問題②と⑤が× → チェックテスト②と⑤を解く。全部○の人は全問解いて力だめし。</div>'))

T = [
 ("ℓ∥m で、点 R・S は ℓ 上、点 C・D は m 上にある。△RCD と面積が等しい三角形を答えなさい。", para_lines("R", "S", "C", "D")),
 ("AD∥BC の台形 ABCD で、対角線の交点を O とする。△ABC と面積が等しい三角形を答えなさい。", trap()),
 ("②の台形で、△DCO と面積が等しい三角形を答えなさい。", ""),
 ("平行四辺形 ABCD の面積は 50cm² である。辺 AD 上に点 P をとるとき、△PBC の面積を求めなさい。", parag(False)),
 ("AD∥BC の台形 ABCD で、AD＝3cm、BC＝10cm、高さは 6cm である。△DBC の面積を求めなさい。", trap(lab_ad="3cm", lab_bc="10cm", h="6cm")),
 ("四角形 ABCD で、点 A を通り BD に平行な直線と、辺 CB の延長との交点を E とする。四角形 ABCD と面積が等しい三角形を答えなさい。", tosekiq2()),
]
PTS = [15, 15, 15, 15, 20, 20]
body = testhead(U) + '<div style="font-weight:bold;margin:4px 0">次の問いに答えなさい。</div><div class="grid">' + \
    "".join(qbox(i, U[i], q[0], q[1], same=True, pt=PTS[i]) for i, q in enumerate(T)) + '</div>'
P.append(("チェックテスト", body))
B = [
 aq(0, T[0][0], "△SCD", steps("底辺 CD が共通", "ℓ∥m → 高さが同じ", "△RCD＝△SCD"), "△RSC × → 底辺 CD が共通な三角形", go=False, p=1),
 aq(1, T[1][0], "△DBC", steps("底辺 BC が共通", "AD∥BC → 高さが同じ", "△ABC＝△DBC"), "△ACD × → 底辺 BC をもつ三角形", go=False, p=1),
 aq(2, T[2][0], "△ABO", steps("△DBC＝△ABC", "どちらからも △OBC をひく", "△DCO＝△ABO"), "△BCO × → 等しいとは限らない", go=False, p=1),
 aq(3, T[3][0], "25cm²", steps("平行四辺形の半分", f"50×{fr(1, 2)}＝{fr(cx(50, 25), cx(2))}", "＝25"), "50cm² × → 半分にする", go=False, p=2),
 aq(4, T[4][0], "30cm²", steps("△DBC は底辺 BC＝10、高さ 6", f"10×6×{fr(1, 2)}＝{fr(cx(60, 30), cx(2))}", "＝30"), "AD＝3 を使う × → 底辺は BC", go=False, p=2),
 aq(5, T[5][0], "△ECD（△DEC）", steps("四角形ABCD＝△ABD＋△BCD", "AE∥BD → △ABD＝△EBD", "△EBD＋△BCD＝△ECD"), "△EBD × → △BCD と合わせて △ECD", fig=tosekiq2(shade=True), go=False, p=2),
]
P.append(("チェックテスト　解答・解説①", "".join(B[:3])))
P.append(("チェックテスト　解答・解説②", "".join(B[3:])))

html = [page(lab, CHIP, TITLE, b, i + 1, len(P), FOOT) for i, (lab, b) in enumerate(P)]
asyncio.run(build(NAME, html))
