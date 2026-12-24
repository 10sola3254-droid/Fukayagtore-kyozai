"""社会の学校ワークを組む部品。rk（理科）の unit・D・i に、社会用の書き方を足したもの。
 A(はじめの番号, x, y, 間, (答え, 上, 下)…, xl=, xr=)  … 右の解答らんに番号がならぶ所。y から「間」ずつ下がる。上・下＝問題文を切り出す高さ（やさしい解説）
 i(番号, x, y, 答え, なぜ, 図, やさしい)  … ふつうの1問。答えが辞書（kg.py 地理／kh.py 歴史）にあれば、答えだけでよい
 図は関数か文字列。'mp:瀬戸内海|広島' のように書くと sg.mp になる（｜の右はぬる県）。"""
import re
import rk, sr
from rk import *
from sg import *
rk.RTF[0] = sr.RT; rk.CSS += sr.CSS
MARU = rk.MARU
HT = {}      # 歴史：図を HTML 版（ふりがなが付く）にする。hk.py が入れる
def F(f):
    """図の短い書き方：'mp:場所|県|地方'／'ef:…/…/…'／'cp:a/b'／'tl:…'"""
    if not isinstance(f, str) or f.startswith('<') or ':' not in f: return f
    f = f.replace('\\n', '\n')      # 文の中に書いた \\n（2文字）も改行にする
    k, v = f.split(':', 1); hl = None
    if k == 'mp': a = (v.split('|') + ['', '', ''])[:4]; return lambda: mp(a[0], a[1], a[2] or None, note=a[3])
    m = re.search(r'#(\d*)$', v); w = v[:m.start()] if m else v; hl = int(m[1]) if m and m[1] else None
    if k == 'ef': return lambda: (HT.get('ef') or ef)(*w.split('/'), hl=hl)
    if k == 'cp': return lambda: HT['cp'](*(tuple(x.split('|')) for x in w.split('/')), hl=hl or 0) if 'cp' in HT else cp(*w.split('/'), hl=hl or 0)
    if k == 'tl': t, _, h = v.partition('#'); return lambda: (HT.get('tl') or tl)(t, h)
    if k == 'wm':      # 'wm:国 国|都市|A>B:文字|範囲'（｜のあとは順番どおりでなくてよい：> があれば矢印、範囲の名前なら範囲、ほかは都市）
        import wm as _wm
        P = v.split('|'); kw = dict(pins='', arr='', box=None)
        for x in P[1:]:
            if not x: continue
            if '>' in x: kw['arr'] = x
            elif x in _wm.BOX: kw['box'] = x
            else: kw['pins'] = x
        return lambda: _wm.wm(P[0], **kw)
    if k == 'uon': return lambda: uon(v)
    if k == 'bo': t, _, h = v.partition('#'); return lambda: bo(t, h)
    if k == 'obi': t, _, h = v.partition('#'); return lambda: obi([tuple(r.split('=', 1)) for r in t.split('/')], h)
    raise ValueError(f)
_i, _D = rk.i, rk.D
def _p(p):
    """元PDFの通しページ → 単元の中の何ページ目か"""
    return None if p is None else [x for _, x in rk.U[-1]['src']].index(p) + 1
def D(name, p, *a, f=(), **k): _D(name, _p(p), *a, f=[(_p(t[0]), *t[1:]) for t in f], **k)
def i(lab, x, y, ans, why=None, fig=None, easy=None, p=None, **k):
    if why is None:
        key = next((c for c in (ans, re.sub('[（）]', '', ans), re.sub('（.*?）|［.*?］', '', ans), re.sub('^.*?：', '', ans)) if c in K), None)
        if key is None: MISS.append(ans); why = '？' + ans
        else: a = K[key]; why = a[0]; easy = easy or a[1]; fig = fig or a[2]
    _i(lab, x, y, ans, why, F(fig), easy, p=_p(p), **k)
MISS = []
def A(lab, x, y, dy, *L, xl=70, xr=545, p=None, w=175):
    """解答らんの番号の列"""
    n = MARU.index(lab)
    for j, t in enumerate(L):
        a, y0, y1, *r = t; i(MARU[n + j], x + w, y + dy * j, a, *r, q=(xl, y0, xr, y1), p=p)
def k(n, w, e=None, f=None):
    for m in n.split('＝'): K[m] = (w, e, F(f))
