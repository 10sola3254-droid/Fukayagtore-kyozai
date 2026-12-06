# -*- coding: utf-8 -*-
"""類題プリント（大問別）：前半＝類題の問題だけ（解く場所つき）、後半＝答え一覧 → 1問1ページの解説（r5 と同じ形）。

データ（例 s2026_1_iv.py）
  META = dict(title=..., footer=..., honban="本番 2026年度 第1回 大問Ⅳ", also="2025年度第2回Ⅳ…")
  SETS = [dict(label="類題1", kind="そっくり問題", lead="…", fig=svg, qs=[("(i)", "問題文"), ...], space=38), ...]
  ANS  = [("類題1", "(i)", "$\\dfrac{1}{3}$", "ア 1　イ 3"), ...]
  PAGES = [PG(...), ...]   … kaisetsu5 の部品で書く解説
"""
import os, sys, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "r5"))
import kaisetsu5 as K5
from kaisetsu5 import tx, css, FONTCSS, _resolve, page_html, merge_nofig, _spill

EXTRA_CSS = """
.rq { break-before: page; }
.rq.rq0 { break-before: auto; }
.rqh { display:flex; align-items:center; border-bottom: 2.4px solid #2E7D32; margin-bottom: 3mm; }
.rqh .tag { background:#2E7D32; color:#fff; font-weight:bold; font-size:12pt; padding:1.4mm 3.5mm; margin-right:3mm; white-space:nowrap; }
.rqh .tt { color:#2E7D32; font-weight:bold; font-size:15pt; }
.rqh .kd { margin-left:auto; font-size:10.5pt; color:#2E7D32; font-weight:bold; border:1.5px solid #2E7D32; border-radius:10px; padding:0.6mm 3mm; white-space:nowrap; }
.rtop { font-size:10pt; color:#444; margin: 0 0 2.5mm; }
.rbody { display:flex; gap:5mm; align-items:flex-start; margin-bottom: 2mm; }
.rbody .rt { flex:1; font-size:13pt; line-height:1.75; }
.rbody .rf { flex:0 0 44%; text-align:center; }
.rqq { font-size:13pt; line-height:1.75; margin-top: 2mm; break-inside: avoid; }
.rqq .no { font-weight:bold; margin-right: 2mm; }
.space { border: 1.3px solid #B8C4B8; border-radius: 4px; margin: 1.2mm 0 3mm; position: relative; }
.space::before { content: "解く場所"; position:absolute; left:2mm; top:1mm; font-size:8.5pt; color:#9AA79A; }
.ansh { display:flex; align-items:center; border-bottom: 2.4px solid #CC0000; margin-bottom: 3mm; break-before: page; }
.ansh .tag { background:#CC0000; color:#fff; font-weight:bold; font-size:12pt; padding:1.4mm 3.5mm; margin-right:3mm; }
.ansh .tt { color:#CC0000; font-weight:bold; font-size:15pt; }
table.ansl { border-collapse: collapse; width: 100%; font-size: 13pt; }
table.ansl td, table.ansl th { border: 1px solid #C9CED6; padding: 2mm 3mm; }
table.ansl th { background:#F2F3F5; font-size: 11pt; }
table.ansl td.a { color:#CC0000; font-weight:bold; }
table.ansl td.k { color:#555; font-size: 11pt; }
.also { margin-top: 4mm; font-size: 11pt; color:#333; border-left: 4px solid #2E7D32; padding: 1mm 3mm; background:#F3F8F3; }
"""

def _set_html(s, first, meta):
    qs = "".join(f'<div class="rqq"><span class="no">{no}</span>{tx(t)}'
                 f'<div class="space" style="height:{s.get("space", 38)}mm"></div></div>' for no, t in s["qs"])
    top = f'<div class="rtop">{tx(meta["top"])}</div>' if first and meta.get("top") else ""
    fig = f'<div class="rf">{s["fig"]}</div>' if s.get("fig") else ""
    return (f'<section class="rq{" rq0" if first else ""}"><div class="rqh"><span class="tag">{s["label"]}</span>'
            f'<span class="tt">{tx(meta["unit"])}</span><span class="kd">{s["kind"]}</span></div>{top}'
            f'<div class="rbody"><div class="rt">{tx(s["lead"])}</div>{fig}</div>{qs}</section>')

def _ans_html(meta, ans):
    rows = "".join(f'<tr><td>{a}</td><td>{b}</td><td class="a">{tx(c)}</td><td class="k">{tx(d)}</td></tr>' for a, b, c, d in ans)
    also = f'<div class="also">{tx(meta["also"])}</div>' if meta.get("also") else ""
    return (f'<div class="ansh"><span class="tag">答え</span><span class="tt">{tx(meta["unit"])}　答え合わせ</span></div>'
            f'<table class="ansl"><tr><th>類題</th><th>問い</th><th>答え</th><th>マスに入る数</th></tr>{rows}</table>'
            f'<p style="font-size:11pt;margin-top:3mm">まちがえた問題は、次のページからの解説を読み、途中式をノートに写してから、もう一度解く。</p>{also}')

def build(meta, sets, ans, pages, out_pdf, keep_html=None):
    pages = merge_nofig(pages)
    for i, q in enumerate(pages):
        q["_i"] = i
    for _ in range(4):
        _build(meta, sets, ans, pages, out_pdf, keep_html)
        bad = [i for i in _spill(out_pdf) if pages[i].get("zoom", 1) > 0.8]
        if not bad:
            break
        for i in bad:
            pages[i]["zoom"] = round(pages[i].get("zoom", 1) - 0.06, 2)
    return out_pdf

def _build(meta, sets, ans, pages, out_pdf, keep_html=None):
    pre = "".join(_set_html(s, i == 0, meta) for i, s in enumerate(sets)) + _ans_html(meta, ans)
    body = pre + "".join(page_html(q, "", False) for q in pages)
    links = "".join(f'<link rel="stylesheet" href="file://{FONTCSS}/{w}.css">' for w in ("400", "700"))
    doc = (f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>{meta["title"]}</title>{links}'
           f'<style>{css(meta["footer"])}{EXTRA_CSS}</style></head><body>{body}</body></html>')
    doc = _resolve(doc)
    tmp = keep_html or os.path.join(tempfile.mkdtemp(), "r.html")
    open(tmp, "w").write(doc)
    if os.path.exists(out_pdf):
        os.remove(out_pdf)
    r = subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files",
                        "--no-pdf-header-footer", "--virtual-time-budget=20000", "--run-all-compositor-stages-before-draw",
                        f"--print-to-pdf={out_pdf}", f"file://{tmp}"], capture_output=True, text=True, timeout=300)
    if not os.path.exists(out_pdf):
        raise SystemExit(r.stderr[-2000:])
    return out_pdf


# ================================================================ 形B（ひろさん 2026-12-06）
# 今の形を直す：小問ごとに［本番の最新くわしい解説］→［類題（問題と解く場所だけ）］→ 次のページに［類題の答えと解説］
B_CSS = """
.rhead { border-bottom: 2.6px solid #2E7D32; margin-bottom: 2mm; padding-bottom: 1mm; }
.rhead .t1 { font-size: 16pt; font-weight: bold; color: #2E7D32; }
.rhead .t2 { font-size: 10pt; color: #444; margin-top: 1mm; }
.rqs { break-before: page; }
.rqs .rqh .tag { font-size: 12pt; }
"""

def _ruidai_html(r, meta):
    fig = f'<div class="rf">{r["fig"]}</div>' if r.get("fig") else ""
    return (f'<section class="rq rqs"><span style="font-size:1px;color:#fff">§999§</span><div class="rqh"><span class="tag">類題 {r["no"]}</span>'
            f'<span class="tt">{tx(r["title"])}</span><span class="kd">本番{r["no"]}と同じ考え方</span></div>'
            f'<div class="rbody"><div class="rt">{tx(r["lead"])}</div>{fig}</div>'
            f'<div class="rqq">{tx(r["q"])}<div class="space" style="height:{r.get("space", 95)}mm"></div></div>'
            f'<div style="font-size:10pt;color:#555">答えと解説は次のページ。解いてから見ること。</div></section>')

def _spill_b(pdf):
    return [i for i in _spill(pdf) if i != 999]

def build_b(meta, seq, out_pdf, keep_html=None):
    """seq = [("k", PG), ("r", dict(no,title,lead,fig,q,space)), ("a", PG), ...]"""
    pgs = merge_nofig([x for t, x in seq if t in ("k", "a")])
    for i, q in enumerate(pgs):
        q["_i"] = i
    for _ in range(4):
        _build_b(meta, seq, out_pdf, keep_html)
        bad = [i for i in _spill_b(out_pdf) if pgs[i].get("zoom", 1) > 0.8]
        if not bad:
            break
        for i in bad:
            pgs[i]["zoom"] = round(pgs[i].get("zoom", 1) - 0.06, 2)
    return out_pdf

def _build_b(meta, seq, out_pdf, keep_html=None):
    head = (f'<div class="rhead"><div class="t1">{tx(meta.get("title2", meta["title"]))}</div><div class="t2">{tx(meta["top"])}</div></div>')
    body, first = "", True
    for t, x in seq:
        if t == "r":
            body += _ruidai_html(x, meta)
        else:
            body += page_html(x, head if first else "", first)
        first = False
    links = "".join(f'<link rel="stylesheet" href="file://{FONTCSS}/{w}.css">' for w in ("400", "700"))
    doc = (f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>{meta["title"]}</title>{links}'
           f'<style>{css(meta["footer"])}{EXTRA_CSS}{B_CSS}</style></head><body>{body}</body></html>')
    doc = _resolve(doc)
    tmp = keep_html or os.path.join(tempfile.mkdtemp(), "r.html")
    open(tmp, "w").write(doc)
    if os.path.exists(out_pdf):
        os.remove(out_pdf)
    r = subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files",
                        "--no-pdf-header-footer", "--virtual-time-budget=20000", "--run-all-compositor-stages-before-draw",
                        f"--print-to-pdf={out_pdf}", f"file://{tmp}"], capture_output=True, text=True, timeout=300)
    if not os.path.exists(out_pdf):
        raise SystemExit(r.stderr[-2000:])
    return out_pdf

# ================================================================ 形C（ひろさん 2026-12-06 決定）
# 1大問＝1冊。本番の解説は入れない（くわしい解説にまかせる）。
# A 型の確認 ①② → B 本番と同じ形の類題1セット。各問題のすぐあと（次のページ）に答えと解説。
C_CSS = """
.rqh.a { border-bottom-color: #1F3F73; } .rqh.a .tag { background:#1F3F73; } .rqh.a .tt, .rqh.a .kd { color:#1F3F73; border-color:#1F3F73; }
.nx { font-size:10pt; color:#555; margin-top: 1mm; }
"""

def _q_html(s, meta, first):
    head = (f'<div class="rhead"><div class="t1">{tx(meta.get("title2", meta["title"]))}</div><div class="t2">{tx(meta["top"])}</div></div>') if first else ""
    qs = "".join(f'<div class="rqq"><span class="no">{no}</span>{tx(t)}'
                 f'<div class="space" style="height:{s.get("space", 40)}mm"></div></div>' for no, t in s["qs"])
    fig = f'<div class="rf">{s["fig"]}</div>' if s.get("fig") else ""
    cls = "a" if s.get("kind_a") else ""
    return (f'<section class="rq{" rq0" if first else ""}"><span style="font-size:1px;color:#fff">§999§</span>{head}'
            f'<div class="rqh {cls}"><span class="tag">{s["label"]}</span><span class="tt">{tx(s["title"])}</span>'
            f'<span class="kd">{s["kind"]}</span></div>'
            f'<div class="rbody"><div class="rt">{tx(s["lead"])}</div>{fig}</div>{qs}'
            f'<div class="nx">答えと解説は次のページ。解いてから見ること。</div></section>')

def build_c(meta, seq, out_pdf, keep_html=None):
    """seq = [("q", dict(label,title,kind,lead,fig,qs,space,kind_a)), ("a", PG), ...]"""
    pgs = merge_nofig([x for t, x in seq if t == "a"])
    for i, q in enumerate(pgs):
        q["_i"] = i
    for _ in range(4):
        _build_c(meta, seq, out_pdf, keep_html)
        bad = [i for i in _spill_b(out_pdf) if pgs[i].get("zoom", 1) > 0.8]
        if not bad:
            break
        for i in bad:
            pgs[i]["zoom"] = round(pgs[i].get("zoom", 1) - 0.06, 2)
    return out_pdf

def _build_c(meta, seq, out_pdf, keep_html=None):
    body = ""
    for n, (t, x) in enumerate(seq):
        body += _q_html(x, meta, n == 0) if t == "q" else page_html(x, "", False)
    links = "".join(f'<link rel="stylesheet" href="file://{FONTCSS}/{w}.css">' for w in ("400", "700"))
    doc = (f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>{meta["title"]}</title>{links}'
           f'<style>{css(meta["footer"])}{EXTRA_CSS}{B_CSS}{C_CSS}</style></head><body>{body}</body></html>')
    doc = _resolve(doc)
    tmp = keep_html or os.path.join(tempfile.mkdtemp(), "r.html")
    open(tmp, "w").write(doc)
    if os.path.exists(out_pdf):
        os.remove(out_pdf)
    r = subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files",
                        "--no-pdf-header-footer", "--virtual-time-budget=20000", "--run-all-compositor-stages-before-draw",
                        f"--print-to-pdf={out_pdf}", f"file://{tmp}"], capture_output=True, text=True, timeout=300)
    if not os.path.exists(out_pdf):
        raise SystemExit(r.stderr[-2000:])
    return out_pdf
