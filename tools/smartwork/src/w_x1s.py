"""上柴中1年 社会 冬休み課題。中身は x1s.py、問題ページは mk_x1s.py（pm/x1s.pdf）。答えは自分で解いたもの"""
import x1s
from hk import *
import mk_x1s, pmk, sk, rk, re, uon1
import wm
for _l in ('ナイル川 31.2,27 e', 'メッカ 39.8,21.4 s', 'エルサレム 35.2,31.8 e', 'ローマ 12.5,41.9 w'):
    if _l.split()[0] not in wm.WP: wm.wp(_l)
rk.U.clear(); RIKA = 1; ALLT = '社会プリント'; P_ = pmk.pos('x1s')
def bigs(pages):
    """{大問: (ページ, 枠, {番号: 位置})}"""
    o = {}
    for p in pages:
        for h in P_[p - 1]['h']: o[h['d']] = (p, h['box'], {k['l']: k['r'] for k in P_[p - 1]['k'] if k['d'] == h['d']})
    return o
def D_(nm, ti, B, col): p, b, K = B[nm]; sk.D(nm, p, b[0], b[1] + 14, ti, xr=b[2], xl=b[0], b=b[3] + 2, col=col); rk.U[-1]['D'][-1]['card'] = True; return K
for i_, (t, yz, B) in enumerate(x1s.S):
    pg = mk_x1s.UN[i_]; unit(i_ + 1, t, [(pmk.F_('x1s'), p) for p in pg], 'プリント', yz); G_ = bigs(pg)
    if not B:
        for c, (d, h, _, _, A) in enumerate(x1s.KK):
            K = D_(d, h, G_, c % 3 + 1)
            for l, a, w, f in A: r = K[l]; sk.i(l, r[0], (r[1] + r[3]) / 2, a, w, f)
            for j, it in enumerate(rk.U[-1]['D'][-1]['I']): it['c'] = (j + 1) * 10
        continue
    n = 0
    for c, (nm, ti, _, an) in enumerate(B):
        K = D_(nm, ti, G_, c % 3 + 1)
        for s in re.split(r'\|(?![^〔]*〕)', an):
            n += 1; a, _, w = s.partition('＝＝'); f = None; r = K[f'({n})']; w = w.strip()
            if w.startswith('＝'): w, _e, f = sk.K[w[1:]]
            elif '〔' in w: w, f = w.rstrip('〕').split('〔')
            sk.i(f'({n})', r[0], (r[1] + r[3]) / 2, a.strip(), w or None, f)
if sk.MISS: print('辞書になし', sk.MISS)
