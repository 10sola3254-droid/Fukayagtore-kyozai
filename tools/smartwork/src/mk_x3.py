"""藤沢中1年 冬休み課題の問題ページ（打ち直し）。 python3 mk_x3.py x3m|x3r|x3e  → ../pm/x3?.pdf。中身は x3.py（数学）・x3r.py（理科）・x3e.py（英語）"""
import os, sys; sys.path.insert(0, '..')
name = sys.argv[1] if len(sys.argv) > 1 else 'x3m'; os.environ['SMART_SET'] = 'x1m'
import json, importlib, re, pmk, xm
from lib import T
from mk_x1m import CSSX
MOD = {'x3m': ('x3', '数学', '冬休み課題'), 'x3r': ('x3r', '理科', '理科の復習 冬休み課題'), 'x3e': ('x3e', '英語', '冬休みの課題')}
def run(name):
    m, sj, ti = MOD[name]; M = importlib.import_module(m); fk = None
    if sj == '理科': import fk
    P = []; un = []; CS = CSSX + getattr(M, 'PCSS', '')
    for no, t, D in xm.grab(M.UN):
        hd = f'<div class="ttl"><span class="g" style="display:block">中1 {sj}</span><span>{T(getattr(M, "TT", {}).get(no, t))}</span><span class="nm">氏名＿＿＿＿＿＿</span></div>'; B = []
        for d in D:
            B.append((f'<div class="h" data-d="{d["n"]}">{re.sub("^大問", "", d["n"])}．{T(d["t"])}</div>' + (f'<div class="ld">{T(d["lead"])}</div>' if d['lead'] else '') + (f'<div class="lf">{d["lf"]}</div>' if d['lf'] else ''), 1))
            its = [f'<div class="it" style="padding-bottom:{x["gap"] if x["gap"] is not None else d["gap"]}px"><div class="t"><i class="k" data-d="{d["n"]}" data-l="{x["no"]}">{x["no"]}</i><div>{T(x["text"])}</div></div>' + (f'<div class="f">{x["f"]}</div>' if x['f'] else '') + '</div>' for x in d['items']]
            c = d['cols']
            for k in range(0, len(its), c): B.append((f'<div class="g" style="grid-template-columns:repeat({c},1fr)">{"".join(its[k:k + c])}</div>', 0))
        un.append((hd, B))
    # 高さをはかって、ページに詰める（大問の見出しは次の行とはなさない）
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); g = b.new_page(viewport={'width': 760, 'height': 1075})
        g.set_content(f'<!DOCTYPE html><meta charset="utf-8"><style>{pmk.CSS}{CS}</style>' + ''.join('<div class="pg" style="height:auto">' + f'<div class="x">{h}</div>' + ''.join(f'<div class="x" style="display:flow-root">{x}</div>' for x, _ in B) + '</div>' for h, B in un)); g.evaluate('document.fonts.ready')
        H = g.evaluate("[...document.querySelectorAll('.pg')].map(p=>[...p.querySelectorAll(':scope>.x')].map(e=>e.getBoundingClientRect().height))"); b.close()
    P = []; UNP = []
    for (hd, B), h in zip(un, H):
        f = len(P); cur = [hd]; y = h[0] + 12
        for i, (x, isH) in enumerate(B):
            need = h[i + 1] + (h[i + 2] if isH and i + 2 < len(h) else 0)
            if y + need > 1000 and len(cur) > 1: P.append(cur); cur = [hd]; y = h[0] + 12
            cur.append(f'<div style="display:flow-root">{x}</div>'); y += h[i + 1]
        P.append(cur); UNP.append(list(range(f + 1, len(P) + 1)))
    pmk.build(name, ''.join(f'<div class="pg">{"".join(p)}<div class="no">- {j} -</div></div>' for j, p in enumerate(P, 1)), CS)
    json.dump(UNP, open(pmk.PM + name + '.un.json', 'w')); print(UNP)
if __name__ == '__main__': run(name)
