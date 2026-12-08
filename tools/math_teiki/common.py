# 数学Gトレ（基本〜標準）教材をHTML→PDFで作る共通部品（2026-12 定期試験対策で追加）
import asyncio, os, re, subprocess
from pathlib import Path
from playwright.async_api import async_playwright

OUT = Path(__file__).parent / "out"; OUT.mkdir(exist_ok=True)
CIRC = "①②③④⑤⑥⑦⑧"

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; font-family: 'BIZ UDPGothic'; font-size: 11pt; color: #111; line-height: 1.5; }
.page { width: 210mm; height: 297mm; padding: 8mm 9mm 0 9mm; position: relative; overflow: hidden; break-after: page; }
.band { background: #1F4E79; color: #fff; border-radius: 7px; padding: 5px 10px; display: flex; align-items: center; gap: 8px; font-weight: bold; font-size: 12pt; }
.band .lab { background: #fff; color: #1F4E79; border-radius: 4px; padding: 0 8px; font-size: 13pt; }
.band .chip { border: 1.5px solid #fff; border-radius: 10px; padding: 0 7px; font-size: 9.5pt; font-weight: normal; }
.foot { position: absolute; left: 9mm; right: 9mm; bottom: 6mm; border-top: 1px solid #BBB; padding-top: 2px; font-size: 8pt; color: #777; display: flex; justify-content: space-between; }
.foot b { color: #111; font-size: 10pt; }
.goal { border: 1.5px solid #1F4E79; border-radius: 6px; padding: 3px 9px; margin: 6px 0; font-size: 10.5pt; }
.goal b { color: #1F4E79; }
h2 { margin: 8px 0 5px; padding: 0 0 0 8px; border-left: 7px solid #1F4E79; color: #1F4E79; font-size: 15pt; line-height: 1.3; }
h2 .u { font-size: 18pt; }
h3 { margin: 6px 0 4px; font-size: 11.5pt; background: #E8F1FA; border-left: 4px solid #2E75B6; padding: 1px 8px; }
.box { border: 2px solid #C07000; background: #FFF8EC; border-radius: 7px; padding: 4px 9px; margin: 5px 0; }
.box .t { color: #C07000; font-weight: bold; }
.blue { border: 1.5px solid #2E75B6; background: #F3F8FD; border-radius: 7px; padding: 4px 9px; margin: 5px 0; }
.blue .t { color: #1F4E79; font-weight: bold; }
.miss { border: 1.5px solid #C00000; background: #FDEDED; border-radius: 7px; padding: 3px 9px; margin: 5px 0; font-size: 10.5pt; }
.miss .t { color: #C00000; font-weight: bold; }
.row { display: flex; gap: 8px; align-items: stretch; }
.row > div { flex: 1; }
table.t1 { border-collapse: collapse; width: 100%; font-size: 10.5pt; margin: 4px 0; }
table.t1 th, table.t1 td { border: 1px solid #888; padding: 2px 5px; text-align: center; }
table.t1 th { background: #1F4E79; color: #fff; font-weight: bold; }
.r { color: #C00000; font-weight: bold; }
.y { background: #FFF176; }
.ex { border: 1.5px solid #2E75B6; border-radius: 7px; padding: 4px 9px; margin: 6px 0; }
.ex .q { font-weight: bold; }
.hint { background: #EEF7EE; border-left: 5px solid #2E7D32; padding: 1px 7px; margin: 3px 0; font-size: 9.5pt; color: #2E7D32; }
.steps { display: flex; gap: 5px; align-items: stretch; margin: 4px 0; }
.st { flex: 1; border: 1.5px solid #C00000; border-radius: 6px; padding: 3px 6px; font-size: 10pt; background: #fff; }
.st .sl { background: #C00000; color: #fff; border-radius: 3px; padding: 0 5px; font-size: 8.5pt; font-weight: bold; margin-right: 3px; }
.arr { align-self: center; color: #C00000; font-weight: bold; }
.ans { color: #C00000; font-weight: bold; font-size: 12pt; }
.ansl { background: #C00000; color: #fff; font-size: 9pt; border-radius: 3px; padding: 0 5px; margin-right: 4px; font-weight: bold; }
.fr { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; margin: 0 2px; line-height: 1.1; }
.fr .n { border-bottom: 1.3px solid #111; padding: 0 2px; }
.fr .d { padding: 0 2px; }
.cx { position: relative; display: inline-block; }
.cx::after { content: ""; position: absolute; left: -1px; right: -1px; top: 50%; border-top: 1.6px solid #C00000; transform: rotate(-35deg); }
.cx sup { position: absolute; top: -0.9em; right: -0.6em; color: #C00000; font-size: 8pt; font-weight: bold; }
ruby rt { font-size: 8pt; color: #333; }
/* 確認問題・チェックテスト */
.howto { display: flex; gap: 4px; margin: 5px 0; }
.howto div { flex: 1; border: 1.5px solid #2E75B6; background: #F3F8FD; border-radius: 5px; font-size: 8.5pt; padding: 2px 5px; line-height: 1.35; }
.howto b { color: #1F4E79; }
.grid { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
.qb { border: 1.5px solid #9BB4CC; border-radius: 8px; padding: 4px 8px; font-size: 10.5pt; position: relative; }
.qb .no { font-size: 15pt; color: #1F4E79; font-weight: bold; }
.utag { display: inline-block; border: 1.2px solid #1F4E79; color: #1F4E79; border-radius: 9px; font-size: 8.5pt; padding: 0 5px; margin: 0 4px; vertical-align: 2px; }
.same { font-size: 8.5pt; color: #333; }
.pt { position: absolute; right: 8px; top: 4px; color: #C00000; font-weight: bold; font-size: 9.5pt; }
.abox { display: flex; justify-content: flex-end; align-items: center; gap: 4px; margin-top: 3px; font-size: 9.5pt; }
.abox span { display: inline-block; border: 1.3px solid #555; border-radius: 4px; width: 55%; height: 26px; }
.fig { text-align: center; margin: 2px 0; }
.qb .fig svg { height: 92px; width: auto; }
table.rec { border-collapse: collapse; width: 100%; margin-top: 8px; font-size: 10pt; }
table.rec td { border: 1.4px solid #333; height: 26px; text-align: center; }
table.rec td.l { text-align: left; padding-left: 4px; width: 15%; font-weight: bold; background: #F0F0F0; font-size: 9.5pt; }
.namebar { display: flex; gap: 8px; margin: 6px 0; font-size: 10pt; }
.namebar div { border: 1.4px solid #555; border-radius: 4px; padding: 3px 8px; }
table.map { border-collapse: collapse; width: 100%; font-size: 9.5pt; margin: 4px 0; }
table.map td { border: 1px solid #777; text-align: center; padding: 1px; }
table.map td.l { text-align: left; font-weight: bold; background: #F0F0F0; width: 18%; padding-left: 4px; }
.aq { border: 1.5px solid #9BB4CC; border-radius: 8px; padding: 4px 8px; margin: 0 0 6px; font-size: 10pt; break-inside: avoid; }
.aq .re { background: #F2F2F2; border-radius: 5px; padding: 2px 6px; font-size: 9.5pt; color: #333; margin: 2px 0; }
.go { float: right; background: #C07000; color: #fff; border-radius: 4px; font-size: 8.5pt; padding: 0 6px; font-weight: bold; }
.go2 { float: right; background: #C00000; color: #fff; border-radius: 4px; font-size: 8.5pt; padding: 0 6px; font-weight: bold; }
"""

def fr(n, d):
    return f'<span class="fr"><span class="n">{n}</span><span class="d">{d}</span></span>'

def cx(v, rest=""):
    """赤い斜線で消す（約分）。rest は残った数（小さく赤）"""
    s = f'<sup>{rest}</sup>' if rest else ""
    return f'<span class="cx">{v}{s}</span>'

def page(label, chip, title, body, n, total, foot):
    return (f'<div class="page"><div class="band"><span class="lab">{label}</span><span class="chip">{chip}</span>'
            f'<span>{title}</span></div>{body}'
            f'<div class="foot"><span>Gトレ数学　{foot}</span><b>p. {n} / {total}</b></div></div>')

def steps(*items):
    out = []
    for i, it in enumerate(items, 1):
        if i > 1: out.append('<span class="arr">▶</span>')
        out.append(f'<div class="st"><span class="sl">STEP{i}</span>{it}</div>')
    return f'<div class="steps">{"".join(out)}</div>'

def howto():
    return ('<div class="howto"><div><b>STEP1</b> 15分で解く（ヒントを見てよい）</div>'
            '<div><b>STEP2</b> 解答で丸つけ → 記録表に○×</div>'
            '<div><b>STEP3</b> ×の問題は解説を読んで解き直し</div>'
            '<div><b>STEP4</b> ×と同じ番号のチェックテストへ</div></div>')

def record(units):
    n = len(units)
    nums = "".join(f'<td>{CIRC[i]}</td>' for i in range(n))
    us = "".join(f'<td>{u}</td>' for u in units)
    empty = "<td></td>" * n
    return (f'<table class="rec"><tr><td class="l">番号</td>{nums}</tr><tr><td class="l">単元</td>{us}</tr>'
            f'<tr><td class="l">確認問題 ○×</td>{empty}</tr><tr><td class="l">解き直し ✓</td>{empty}</tr>'
            f'<tr><td class="l">チェックテスト<br>○×</td>{empty}</tr></table>')

def qbox(i, unit, text, fig="", hint=None, ans=True, same=False, pt=None):
    tag = f'<span class="utag">{unit}</span>'
    s = f'<span class="same">確認問題{CIRC[i]}と同じ型</span>' if same else ""
    p = f'<span class="pt">{pt}点</span>' if pt else ""
    h = f'<div class="hint">💡ヒント　{hint}</div>' if hint else ""
    a = '<div class="abox">答え <span></span></div>' if ans else ""
    f = f'<div class="fig">{fig}</div>' if fig else ""
    return f'<div class="qb">{p}<span class="no">{CIRC[i]}</span>{tag}{s}<div>{text}</div>{f}{a}{h}</div>'

def testhead(units):
    n = len(units)
    nums = "".join(f'<td>{CIRC[i]}</td>' for i in range(n))
    us = "".join(f'<td>{u}</td>' for u in units)
    return ('<div class="namebar"><div style="flex:2">氏名</div><div style="flex:1">得点　　　／100</div>'
            '<div style="flex:2">目標時間　ゆっくり 25分　ふつう 20分　はやい 15分</div></div>'
            f'<table class="map"><tr><td class="l">確認問題で×の番号</td>{nums}</tr><tr><td class="l">解くチェックテスト</td>{nums}</tr>'
            f'<tr><td class="l">単元</td>{us}</tr></table>'
            '<div style="font-size:9.5pt">確認問題で×だった番号と同じ番号を解こう（全部○の人は全問）。<b>ヒントはありません。</b></div>')

async def build(name, pages_html):
    doc = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(pages_html)}</body></html>'
    (OUT / (name + ".html")).write_text(doc, encoding="utf-8")
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get("CHROME_PATH") or None)  # 環境によってはブラウザの場所を指定
        pg = await b.new_page()
        await pg.set_content(doc, wait_until="networkidle")
        # はみ出しチェック
        over = await pg.evaluate("""() => [...document.querySelectorAll('.page')].map((p,i)=>{
            const foot=p.querySelector('.foot').getBoundingClientRect().top;
            let m=0; p.querySelectorAll(':scope > *:not(.foot)').forEach(e=>{m=Math.max(m,e.getBoundingClientRect().bottom)});
            return m>foot-2 ? (i+1)+':'+Math.round(m-foot) : null}).filter(x=>x)""")
        if over: print("⚠ はみ出し", name, over)
        await pg.pdf(path=str(OUT / (name + ".pdf")), format="A4", print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
        await b.close()
    n = subprocess.run(["pdfinfo", str(OUT / (name + ".pdf"))], capture_output=True, text=True).stdout
    print(name, re.search(r"Pages:\s+(\d+)", n).group(1), "pages")
