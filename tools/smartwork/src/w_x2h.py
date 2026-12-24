"""上柴中2年 社会 冬休み課題。中身は x2h.py、問題ページは mk_x2h.py（pm/x2h.pdf）"""
from hk import *
import x2furi, x2h, pmk, hz, rk, sk
hz.RT = rk.RTF[0] = lambda s: s      # ふりがなは最後に fk が全部の漢字に付ける
hz.ERA[:] = [(a, '', c, d) for a, _, c, d in hz.ERA]
RIKA = 1; ALLT = '歴史復習テスト'; P_ = pmk.pos('x2h')
_QT = {}; _crop = rk.crop
def crop(src, x0, y0, x1, y1, w): return _QT.get((src[1], round(y0))) or _QT[(src[1], round(y0) - 2)]      # 問題文は画像ではなく文字で（ふりがなが付く）
rk.crop = crop; rk.CSS += '.qtx{text-align:left;font-size:15px;line-height:1.95;padding:0 4px}'
for k, (nm, t, bank, yz, _) in enumerate(x2h.SETS):
    R = x2h.rows(k); unit(k + 1, f'{nm} {t}', [(pmk.F_('x2h'), 3 * k + 1 + i_) for i_ in range(3)], f'復習テスト {nm}', yz)
    for i_, (h, e) in enumerate(x2h.PGS):
        p = 3 * k + 1 + i_; q = P_[p - 1]; H = q['h'][0]['r']
        sk.D(f'{h + 1}〜{e}', p, H[0], H[1] + 14, nm, xr=516, b=q['k'][-1]['row'][3], col=1 + i_, lead=False)
        for j, m in enumerate(q['k']):
            a, w, y, f = R[h + j]; r = m['row']; n = h + j + 1; _QT[(p, round(r[1]))] = f'<div class="qtx">{a}</div>'
            sk.i(f'({n})', m['r'][0], r[1] + 11, w, y, f, xl=80, xr=516, b=r[3], q=(80, r[1] + 2, 516, r[3] - 2))
if sk.MISS: print('辞書になし', sk.MISS)
