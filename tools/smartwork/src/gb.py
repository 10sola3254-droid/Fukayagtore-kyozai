"""学校ワークの図形・証明の共通部品（くわしい解説・やさしい解説の両方で動く）。w_○○.py から使う。"""
from lib import *
import ez
from c1 import PPB, GJ
import vz as V
C3, C2, C1 = '[[3組の辺]]', '[[2組の辺とその間の角]]', '[[1組の辺とその両端の角]]'
def setup(secs): ez.SEC.update(secs)
def fin(c, cong, last, kind='辺の長さ'):
    """証明のおわりの文"""
    return f'①、②、③から、{c}が、それぞれ等しいので、\n{cong}' + (f'\n合同な図形では、対応する{kind}は等しいので、\n{last}' if last else '')
def kk(no, text, a, b, body, f='', ft=''):
    """仮定と結論。a＝仮定、b＝結論、f＝問題の図、ft＝2つ目のステップの図"""
    return q(no, text, f'仮定　{a}<br>結論　{b}', step(1, '「ならば」の前と後ろに分ける', '前（青）＝[[仮定]]（わかっていること）\n後ろ（オレンジ）＝[[結論]]（言いたいこと）', ez.gyfig(a, b)), *([step(2, '図で見る', body, ft or f)] if body else []), f=f)
def aq(no, text, ans, base, given, S, ms='', fk={}):
    """角度：S＝[(題, 説明, その時に書きこむ角 {}, 色をつける辺など {})…]"""
    out = []; call = dict(given); ang = {}
    for i, (t, b, add, *ex) in enumerate(S, 1):
        call = {k: (v if k in given else re.sub('^[rbgo]:', '', v)) for k, v in call.items()}; call.update(add); ang.update({k: '1' + (v[0] if v[1:2] == ':' else 'k') for k, v in call.items()})
        kw = dict(base); kw.update(ex[0] if ex else {}); kw['w'] = min(base.get('w', 180) * 1.05, 215)
        out.append(step(i, t, b, fig(**{'call': call, 'ang': ang, **kw})))
    return q(no, text, ans, *out, miss(ms) if ms else '', f=fig(call=given, **{**base, 'h': min(base.get('h', 150), 150)}))
def bar180(segs, total='180°'): return V.stackbar(segs, W=230, total=total)
# ---- 公式・流れ図・座標
KK = formula('仮定と結論', '「**A** ならば、**B** である」\n**A**＝[[仮定]]（わかっていること・もらえる情報）　　**B**＝[[結論]]（言いたいこと・ゴール）')
MV = formula('証明の流れ', '① 仮定と結論をはっきりさせる → ② 結論の辺（角）が入った**2つの三角形**をさがす\n→ ③ 等しいところを**3つ**さがす（仮定・対頂角・錯角・共通な辺）→ ④ **合同条件** → ⑤ 結論')
PL = formula('平行線と角', '2つの直線が平行ならば、[[同位角は等しい]]・[[錯角は等しい]]。　逆に、同位角（錯角）が等しいならば、2つの直線は平行。\n[[対頂角は等しい]]（平行でなくても、いつでも）。')
AN = formula('角の道具', '① 三角形の内角の和＝[[180°]]　② 三角形の外角＝[[となりにない2つの内角の和]]\n③ 四角形の内角の和＝[[360°]]　④ 多角形の外角の和＝いつでも[[360°]]　⑤ 平行線の同位角・錯角は等しい')
bxx = lambda t, c='#1769AA', bg='#E8F2FB': f'<span style="display:inline-block;border:1.5px solid {c};border-radius:5px;padding:1px 9px;background:{bg};font-weight:bold;margin:2px">{T(t)}</span>'
def flow(*rows): return '<div style="text-align:center;width:100%;line-height:1.5">' + '<br><b>↓</b><br>'.join(rows) + '</div>'
def pol(p, deg, r): return (p[0] + r * math.cos(math.radians(deg)), p[1] + r * math.sin(math.radians(deg)))
def mt(p, a, q, b):
    """pから向きa°の直線と、qから向きb°の直線の交点"""
    a, b = math.radians(a), math.radians(b); u, v = (math.cos(a), math.sin(a)), (math.cos(b), math.sin(b)); d = u[0] * v[1] - u[1] * v[0]
    t = ((q[0] - p[0]) * v[1] - (q[1] - p[1]) * v[0]) / d; return (p[0] + t * u[0], p[1] + t * u[1])
def lp(P, y, ww, a='AB', c='CD', x0=0, **k):
    """平行な2直線 ℓ（高さy）と m（高さ0）。a・c＝両はしの点の名前（出さない）"""
    P = dict(P); P[a[0]] = (x0, y); P[a[1]] = (ww, y); P[c[0]] = (x0, 0); P[c[1]] = (ww, 0)
    return dict(P=P, txt=[(x0 - .2, y + .02, 'ℓ', 'k'), (x0 - .2, .02, 'm', 'k')], **k)
def st1(no, text, ans, t, b, f, pf=''): return q(no, text, ans, step(1, t, b, f), f=pf)
# ---- 5章（二等辺三角形・直角三角形・平行四辺形・面積）
from c2 import ISO, gy
from c4 import JK, TE, AR, pj, wrap, RH, RHO, SQ, RC, R4, t4
C4, C5 = '[[斜辺と1つの鋭角]]', '[[斜辺と他の1辺]]'
_rt = 'A 0,1.2;B 0,0;C 1.8,0'
RTG = formula('直角三角形の合同条件', '直角の向かい側の、いちばん長い辺を[[斜辺]]という。', '<div style="display:flex;justify-content:space-around;width:100%;text-align:center;font-size:13.5px">' + f'<div>{fig(_rt, ["ABC"], rt=["ABC"], hl={"AC": "r"}, ang={"ACB": "1o"}, nolab="ABC", w=130)}<br>① <b class="r">斜辺と1つの鋭角</b>がそれぞれ等しい</div><div>{fig(_rt, ["ABC"], rt=["ABC"], hl={"AC": "r"}, tick={"AB": 1}, nolab="ABC", w=130)}<br>② <b class="r">斜辺と他の1辺</b>がそれぞれ等しい</div></div>')
_pg = 'A .6,1.2;B 0,0;C 2,0;D 2.6,1.2;O 1.3,.6'
PGP = formula('平行四辺形の性質', '2組の向かい合う辺が平行な四角形を**平行四辺形**（記号 ▱）という。', '<div style="display:grid;grid-template-columns:repeat(3,1fr);width:100%;text-align:center;font-size:13.5px;line-height:1.4">' + ''.join(f'<div>{fig(_pg, ["ABCD"], w=140, nolab="ABCDO", **k)}<br>{t}</div>' for t, k in (('① 向かい合う<b class="r">辺</b>は等しい', dict(tick={'AB': 1, 'DC': 1, 'AD': 2, 'BC': 2})), ('② 向かい合う<b class="r">角</b>は等しい', dict(ang={'BAD': '1o', 'BCD': '1o', 'ABC': '2b', 'ADC': '2b'})), ('③ 対角線は<b class="r">中点</b>で交わる', dict(segs=['AC', 'BD'], tick={'AO': 1, 'OC': 1, 'BO': 2, 'OD': 2})))) + '</div>')
def ft(p, a, b):
    """pから直線abにひいた垂線の足"""
    u = (b[0] - a[0], b[1] - a[1]); t = ((p[0] - a[0]) * u[0] + (p[1] - a[1]) * u[1]) / (u[0] ** 2 + u[1] ** 2); return (a[0] + t * u[0], a[1] + t * u[1])
def finr(c, cong, last=None):
    return f'①、②、③から、直角三角形の{c}が、それぞれ等しいので、\n{cong}' + (f'\n合同な図形では、対応する辺の長さは等しいので、\n{last}' if last else '')
mark = lambda b, **k: fig(**{**b, **k})
def side(sh, a, b, **k): return PPB(sh, a, b, **k)(((), ()))
def eqs(*F): return wrap('<b style="align-self:center;font-size:20px">＝</b>'.join(F))
def grid(xm, ym, P, polys=(), lines=(), hi=(), s=22, fills=None):
    """座標平面。P＝点、lines＝(点, 点, 色)"""
    X = lambda v: 20 + v * s; Y = lambda v: 14 + (ym - v) * s; o = ''.join(f'<line x1="{X(i)}" y1="{Y(0)}" x2="{X(i)}" y2="{Y(ym)}" stroke="#D3E2F0"/>' for i in range(xm + 1)) + ''.join(f'<line x1="{X(0)}" y1="{Y(i)}" x2="{X(xm)}" y2="{Y(i)}" stroke="#D3E2F0"/>' for i in range(ym + 1))
    for p, c in (fills or {}).items(): o += '<polygon points="' + ' '.join(f'{X(P[k][0])},{Y(P[k][1])}' for k in p) + f'" fill="{c}" fill-opacity=".75"/>'
    for p in polys: o += '<polygon points="' + ' '.join(f'{X(P[k][0])},{Y(P[k][1])}' for k in p) + '" fill="none" stroke="#222" stroke-width="1.5"/>'
    for a, b, c in lines: o += f'<line x1="{X(a[0])}" y1="{Y(a[1])}" x2="{X(b[0])}" y2="{Y(b[1])}" stroke="{c}" stroke-width="2" stroke-dasharray="5 3"/>'
    o += f'<line x1="{X(0) - 6}" y1="{Y(0)}" x2="{X(xm) + 8}" y2="{Y(0)}" stroke="#222" stroke-width="1.5"/><line x1="{X(0)}" y1="{Y(0) + 6}" x2="{X(0)}" y2="{Y(ym) - 8}" stroke="#222" stroke-width="1.5"/>'
    o += ''.join(f'<text x="{X(i)}" y="{Y(0) + 11}" class="t" style="font-size:10.5px">{i}</text>' for i in range(1, xm + 1)) + ''.join(f'<text x="{X(0) - 9}" y="{Y(i)}" class="t" style="font-size:10.5px">{i}</text>' for i in range(1, ym + 1))
    for k, (x, y) in P.items(): c = '#C00000' if k in hi else '#222'; o += f'<circle cx="{X(x)}" cy="{Y(y)}" r="3.4" fill="{c}"/><text x="{X(x) + 11}" y="{Y(y) - 8}" class="t" font-weight="bold" fill="{c}" style="stroke:#fff;stroke-width:3;paint-order:stroke">{k}</text>'
    return f'<svg width="{X(xm) + 16}" height="{Y(0) + 20}">{o}</svg>'
