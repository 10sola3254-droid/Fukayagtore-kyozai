"""上柴中1年 数学 冬休みの課題・2学期期末テストの問題ページ（打ち直し）。 SMART_SET=x1m python3 mk_x1m.py（x1t も同時に作る）"""
import sys; sys.path.insert(0, '..')
import re, json, pmk, xm
from lib import T
CSSX = '''.sec{margin:0 0 8px}.ld{font-size:14.5px;line-height:1.75;margin:3px 0 6px}.lf{text-align:center;margin:4px 0}.g{display:grid;gap:4px 18px}.it{font-size:16px;line-height:1.75}.it .f{text-align:center;margin-top:4px}.it .t{display:flex;gap:8px;align-items:flex-start}.it .t>i.k{white-space:nowrap;padding-top:1px}.sd{display:grid;grid-template-columns:1fr auto;gap:12px;align-items:start}
table.tb{border-collapse:collapse;margin:0 auto}table.tb td,table.tb th{border:1px solid #333;padding:2px 9px;text-align:center}table.tb th{background:#EEF3F8}.r{color:inherit}'''
def page(name, U, title, tag):
    P = []; un = []
    for no, t, D in xm.grab(U):
        hd = f'<div class="ttl"><span class="g" style="display:block">中1 数学</span>{title}<span class="nm">氏名＿＿＿＿＿＿＿＿</span></div>'; f = len(P); S = []
        for d in D:
            s = f'<div class="h" data-d="{d["n"]}">{d["n"][2:]}．{T(d["t"])}</div>'
            side = d['lf'] and 'width' in d['lf'] and len(d['lead']) < 260 and d['n'] + name in SIDE
            its = [f'<div class="it" style="padding-bottom:calc({x["gap"] if x["gap"] is not None else d["gap"]}px + var(--x))"><div class="t"><i class="k" data-d="{d["n"]}" data-l="{x["no"]}">{x["no"] or "　"}</i><div>{T(x["text"])}</div></div>' + (f'<div class="f">{x["f"]}</div>' if x['f'] else '') + '</div>' for x in d['items']]
            if d['lead']: s += f'<div class="ld">{T(d["lead"])}</div>'
            grid = lambda I, c: f'<div class="g" style="grid-template-columns:repeat({c},1fr)">{"".join(I)}</div>'
            if side: s += f'<div class="sd"><div>{"".join(its)}</div><div>{d["lf"]}</div></div>'
            else: s += (f'<div class="lf">{d["lf"]}</div>' if d['lf'] else '') + (BRK.get(name + d['n']) and grid(its[:BRK[name + d['n']]], d['cols']) + '\0' + grid(its[BRK[name + d['n']]:], d['cols']) or grid(its, d['cols']))
            S.append((d['n'], f'<div class="sec">{s}</div>'))
        cur = hd
        for n, s in S:
            if name + n in NP and cur != hd: P.append(cur); cur = hd
            a, z, b = s.partition('\0'); cur += a + ('</div>' if z else '')
            if z: P.append(cur); cur = hd + f'<div class="sec"><div class="ld">{n}（つづき）</div>' + b
        P.append(cur); un.append(list(range(f + 1, len(P) + 1)))
    H = lambda X: ''.join(f'<div class="pg" style="--x:{x}px">{p}<div class="no">- {j + 1} -</div></div>' for j, (p, x) in enumerate(zip(P, X)))
    r = pmk.build(name, H([0] * len(P)), CSSX); X = [min(75, max(0, int((1000 - q['bot']) / max(1, len({round(k['r'][1] / 14) for k in q['k']}))))) for q in r]; pmk.build(name, H(X), CSSX)      # あいた所は、書きこむ場所にする
    json.dump(un, open(pmk.PM + name + '.un.json', 'w')); return un
SIDE = {'大問12x1m', '大問13x1m', '大問14x1m', '大問7x1t', '大問8x1t', '大問11x1t', '大問9x1t', '大問3x1t'}
NP = {'x1m大問5', 'x1m大問8', 'x1m大問12', 'x1m大問13', 'x1m大問15', 'x1t大問3', 'x1t大問6', 'x1t大問8', 'x1t大問11'}
BRK = {'x1t大問5': 1, 'x1m大問15': 4}
if __name__ == '__main__': print(page('x1m', xm.UM, '冬休みの課題（4月〜12月の総復習）', '')); print(page('x1t', xm.UT, '2学期 期末テスト', ''))
