# 作図教材（コマ送り版）の組み立て（2026-12-15）
import asyncio, re
import common
from common import *
from koma import *
common.CSS += KOMA_CSS

REDO = ('<div class="blue"><div class="t">解き直しのしかた</div>□ ① ×の問題のコマ送り図を1コマずつ見て、どこで間違えたか見つける　□ ② 図をかくして、もう一度自分で作図する　'
        '□ ③ 解けたら記録表「解き直し」に✓　□ ④ ×だった番号と同じ番号のチェックテストを解く</div>')

def kai(U, i, q, sc, ans, miss, go=True, p=None, cols=4):
    q = re.sub(r'<div style="flex:0 0 auto"><svg.*?</svg></div>', '', q, flags=re.S)
    q = re.sub(r'<div class="fig"><svg.*?</svg></div>', '', q, flags=re.S)
    lab = f'<span class="go">×だったら → チェックテスト{CIRC[i]}へ</span>' if go else f'<span class="go2">まだ×なら → p.{p}（{U[i]}）を読み直す</span>'
    return (f'<div class="kai"><div class="hd"><b style="font-size:14pt;color:#1F4E79">{CIRC[i]}</b><span class="utag">{U[i]}</span>'
            f'<span class="ansl">答え</span><span class="ans">{ans}</span><span class="sp"></span>{lab}</div>'
            f'<div class="re">{q}</div>{sc.frames_html(cols)}'
            f'<div class="miss" style="margin:2px 0"><span class="t">間違えやすい！</span> {miss}</div></div>')

def make(NAME, TITLE, U, EXPL, Q, QA, QPAGES, T, TA, TPAGES, PTS, tpage, qlead, qpage_split=4, tpage_split=4):
    """EXPL=[(ラベル, html)]、Q=[(文, Scene, ヒント)]、QA=[(答え, まちがい)]、*PAGES=解答ページの区切り（例 [2,4]）"""
    P = list(EXPL)
    qb = [qbox(i, U[i], Q[i][0], Q[i][1].problem_svg(), Q[i][2], ans=False) for i in range(len(Q))]
    lead = f'<div style="font-weight:bold;margin:3px 0">{qlead}</div>'
    P.append(("確認問題", howto() + lead + '<div class="grid">' + "".join(qb[:qpage_split]) + '</div>'))
    P.append(("確認問題", '<div class="grid">' + "".join(qb[qpage_split:]) + '</div>' + record(U)))
    A = [kai(U, i, Q[i][0], Q[i][1], *QA[i]) for i in range(len(Q))]
    parts = pack(A, REDO)
    for k, part in enumerate(parts):
        extra = REDO if k == 0 else ""
        tail = ('<div class="box"><div class="t">解き直しが終わったら</div>例：確認問題②と⑤が× → チェックテスト②と⑤を解く。全部○の人は全問解いて力だめし。</div>'
                if k == len(parts) - 1 else "")
        P.append(("確認問題　解答・解説" + CIRC[k], extra + "".join(part) + tail))
    tb = [qbox(i, U[i], T[i][0], T[i][1].problem_svg(), same=True, pt=PTS[i], ans=False) for i in range(len(T))]
    P.append(("チェックテスト", testhead(U) + '<div style="font-size:10pt;font-weight:bold;margin:3px 0">' + qlead + '</div><div class="grid">' + "".join(tb[:tpage_split]) + '</div>'))
    P.append(("チェックテスト", '<div class="grid">' + "".join(tb[tpage_split:]) + '</div>'))
    B = [kai(U, i, T[i][0], T[i][1], *TA[i], go=False, p=tpage[i]) for i in range(len(T))]
    parts = pack(B, "")
    for k, part in enumerate(parts):
        P.append(("チェックテスト　解答・解説" + CIRC[k], "".join(part)))
    html = [page(lab, "中1 数学", TITLE, b, i + 1, len(P), TITLE) for i, (lab, b) in enumerate(P)]
    asyncio.run(build(NAME, html))

def measure(items):
    """各ブロックの高さと、1ページに使える高さを実際に測る"""
    from playwright.sync_api import sync_playwright
    import os
    body = "".join(f'<div class="m">{x}</div>' for x in items)
    doc = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{common.CSS} .m{{display:flow-root}}</style></head><body>'
           + page("確認問題　解答・解説①", "中1 数学", "x", "<div id=box></div>", 1, 1, "x").replace("<div id=box></div>", body).replace('class="page"', 'class="page" style="height:auto"')
           + page("x", "x", "x", "", 1, 1, "x") + '</body></html>')
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROME_PATH") or None)
        pg = b.new_page(); pg.set_content(doc, wait_until="networkidle")
        hs = pg.evaluate("() => [...document.querySelectorAll('.m')].map(e => e.getBoundingClientRect().height)")
        cap = pg.evaluate("() => { const p = document.querySelectorAll('.page')[1]; return p.querySelector('.foot').getBoundingClientRect().top - p.querySelector('.band').getBoundingClientRect().bottom - 6; }")
        b.close()
    return hs, cap

def pack(items, first=""):
    hs, cap = measure(([first] if first else []) + items)
    h = hs[0] if first else 0
    if first: hs = hs[1:]
    parts, cur = [], []
    for it, e in zip(items, hs):
        if cur and h + e > cap:
            parts.append(cur); cur, h = [], 0
        cur.append(it); h += e
    parts.append(cur)
    return parts

def line_cut(i1, i2, y=None, x=None, over=12, top=None):
    """i1-i2 を通る直線を、上は top まで、下は水平線 y（または縦線 x）をこえて over まで"""
    d = norm(sub(i2, i1))
    if d[1] < 0: d = (-d[0], -d[1])
    a = top if top is not None else add(i1, mul(d, -25))
    if y is not None:
        t = (y - i1[1]) / d[1]
    else:
        t = (x - i1[0]) / d[0]
    b = add(i1, mul(d, t + over))
    return a, b

def ptm(P, name, dx=8, dy=-6):
    return ("pt", P, name, dx, dy, True)
