# -*- coding: utf-8 -*-
"""正智深谷 入試 くわしい解説／解き直しプリント 生成（HTML→PDF：WeasyPrint）
データ（daimon のリスト）から2種類のPDFを作る。
  kaisetsu : 全大問を1冊・練習なし
  tokinaoshi: 大問ごと・各問のすぐ下に練習→点線→練習の解答
"""
import re, html, os
from weasyprint import HTML

CSS = r"""
@page { size: A4; margin: 15mm 11mm 13mm 11mm;
  @top-left { content: element(hdr); width: 100%; }
  @bottom-left { content: "© 2026 学習空間　深谷上柴教室　無断転載・複製・配布を禁じます"; font-family: "BIZ UDPGothic"; font-size: 7pt; color: #777; }
  @bottom-right { content: "- " counter(page) " -"; font-family: "BIZ UDPGothic"; font-size: 9pt; color: #333; }
}
* { box-sizing: border-box; }
body { font-family: "BIZ UDPGothic"; font-size: 10.5pt; line-height: 1.5; color: #222; margin: 0; }
.hdr { position: running(hdr); border-bottom: 1.5pt solid #1F4E79; padding-bottom: 1.5mm; font-size: 9pt; width: 188mm; }
.hdr .chip { background: #1F4E79; color: #fff; padding: 0.4mm 2mm; border-radius: 1mm; margin-right: 2mm; font-weight: bold; }
.hdr .t { font-weight: bold; color: #1F4E79; }
.hdr .r { color: #666; font-size: 8pt; float: right; margin-top: 0.6mm; }
h1 { font-size: 15pt; color: #1F4E79; margin: 0 0 1.5mm; border-bottom: 1pt solid #1F4E79; }
.lead { font-size: 9.5pt; margin: 0 0 2mm; }
.dai { background: #1F4E79; color: #fff; font-weight: bold; font-size: 11.5pt; padding: 1.2mm 3mm; margin: 3mm 0 2mm; border-radius: 1mm; break-after: avoid; }
.dai.newpage { break-before: page; margin-top: 0; }
.qblock { break-inside: avoid; border: 1pt solid #1F4E79; border-radius: 1.5mm; padding: 1.8mm 2.2mm; margin: 0 0 2.6mm; }
.qhead { display: flex; align-items: center; gap: 2mm; border-bottom: 1pt solid #1F4E79; padding-bottom: 0.8mm; margin-bottom: 1.4mm; }
.qhead .n { background: #1F4E79; color: #fff; font-weight: bold; padding: 0.2mm 2mm; border-radius: 1mm; font-size: 9.5pt; }
.qhead .tt { font-weight: bold; color: #1F4E79; flex: 1; }
.ask { border-left: 3pt solid #C07000; background: #fff4e5; padding: 0.8mm 2mm; margin-bottom: 1.4mm; font-size: 9.8pt; }
.ask b.l { color: #C07000; margin-right: 2mm; }
.prob { background: #F5F5F5; border: 0.8pt solid #bbb; border-radius: 1mm; padding: 1.2mm 2mm; font-size: 9.3pt; margin-bottom: 1.6mm; }
.prob .l { display: inline-block; background: #777; color: #fff; font-size: 8pt; padding: 0 1.5mm; border-radius: 0.8mm; margin-right: 1.5mm; }
.row { display: table; width: 100%; table-layout: fixed; border-collapse: separate; border-spacing: 0; }
.fig { display: table-cell; width: 53%; vertical-align: top; border: 1pt solid #2E7D32; border-radius: 1mm; padding: 1.2mm 1.8mm; font-size: 9.5pt; }
.fig > .cap, .side .cap { font-weight: bold; color: #2E7D32; font-size: 8.8pt; margin-bottom: 0.6mm; }
.side { display: table-cell; vertical-align: top; padding-left: 2mm; }
.side .steps { margin-top: 1.2mm; }
.ansbox { border: 1.2pt solid #C00000; border-radius: 1mm; padding: 0.8mm 2mm; }
.ansbox .c { display: inline-block; background: #C00000; color: #fff; font-size: 8.5pt; padding: 0 1.6mm; border-radius: 0.8mm; margin-right: 2mm; font-weight: bold; }
.ansbox .a { color: #C00000; font-weight: bold; font-size: 11.5pt; }
.steps { font-size: 9.5pt; }
.kata { border: 1pt solid #1F4E79; background: #f2f6fb; border-radius: 1mm; padding: 0.6mm 1.6mm; margin-top: 1.2mm; font-size: 8.8pt; }
.kata b { color: #1F4E79; margin-right: 1.5mm; }
.kata b::after { content: "："; }
.steps .s { margin: 0.5mm 0; }
.steps .sc { display: inline-block; background: #1F4E79; color: #fff; font-size: 7.8pt; padding: 0 1.4mm; border-radius: 0.8mm; margin-right: 1.2mm; }
.row2 { display: table; width: 100%; table-layout: fixed; margin-top: 1.4mm; }
.terms { display: table-cell; width: 50%; border: 1pt solid #2E7D32; background: #eef7ee; border-radius: 1mm; padding: 0.8mm 2mm; font-size: 8.8pt; }
.terms .cap { color: #2E7D32; font-weight: bold; }
.miss { display: table-cell; border: 1pt solid #C07000; background: #fff4e5; border-radius: 1mm; padding: 0.8mm 2mm; font-size: 8.8pt; }
.miss .cap { color: #C07000; font-weight: bold; }
.r { color: #C00000; font-weight: bold; }
.g { color: #2E7D32; }
.mk { background: #FFF6B3; }
.u { text-decoration: underline; }
.small { font-size: 8.5pt; }
table.t { border-collapse: collapse; width: 100%; font-size: 9pt; margin: 0.5mm 0; }
table.t th { background: #1F4E79; color: #fff; font-weight: bold; padding: 0.4mm 1.2mm; border: 0.6pt solid #1F4E79; text-align: left; }
table.t td { border: 0.6pt solid #999; padding: 0.4mm 1.2mm; vertical-align: top; }
table.t td.o { color: #C00000; font-weight: bold; text-align: center; width: 7mm; }
table.t td.x { color: #555; text-align: center; width: 7mm; }
.sl { line-height: 1.25; margin: 0.6mm 0; }
.ck { display: inline-block; vertical-align: top; margin: 0 0.6mm 1.2mm 0; padding-right: 1mm; border-right: 0.6pt dashed #aaa; }
.ck .e { display: block; font-size: 9.8pt; }
.ck .j { display: block; font-size: 7.4pt; color: #555; }
.spk { display: inline-block; background: #1F4E79; color: #fff; font-size: 7.5pt; padding: 0 1.2mm; border-radius: 0.8mm; margin-right: 1mm; vertical-align: top; margin-top: 0.4mm; }
.bub { border: 1pt solid #1F4E79; border-radius: 3mm; background: #f2f6fb; padding: 0.6mm 2mm; margin: 0.8mm 0; font-size: 9pt; }
.card { display: inline-block; border: 1pt solid #1F4E79; border-radius: 1mm; padding: 0.2mm 1.6mm; margin: 0.4mm 0.4mm; background: #fff; }
.card.c1 { border-color: #1F4E79; background: #e8f0f8; }
.card.c2 { border-color: #2E7D32; background: #eef7ee; }
.card.c3 { border-color: #C07000; background: #fff4e5; }
.card.c4 { border-color: #C00000; background: #fdecec; }
.card.on { border-color: #C00000; border-width: 1.6pt; color: #C00000; font-weight: bold; }
.arrow { color: #1F4E79; font-weight: bold; margin: 0 1mm; }
.box3 { display: table; width: 100%; table-layout: fixed; border-collapse: separate; border-spacing: 1mm 0; }
.box3 > div { display: table-cell; border: 0.8pt solid #1F4E79; border-radius: 1mm; padding: 0.6mm 1.4mm; font-size: 8.8pt; }
.box3 > div b { color: #1F4E79; display: block; font-size: 8pt; }
.intro { border: 1pt solid #1F4E79; border-radius: 1.5mm; padding: 1.5mm 2mm; margin-bottom: 2.6mm; break-inside: avoid; }
.intro .cap { font-weight: bold; color: #1F4E79; margin-bottom: 0.8mm; }
.passage { border: 1pt solid #2E7D32; border-radius: 1.5mm; padding: 1.5mm 2mm; margin-bottom: 2.6mm; }
.passage .cap { font-weight: bold; color: #2E7D32; margin-bottom: 0.8mm; }
.prac { border: 1.2pt dashed #2E7D32; border-radius: 1.5mm; padding: 1.5mm 2mm; margin: -1mm 0 1.4mm; break-inside: avoid; }
.prac .cap { font-weight: bold; color: #2E7D32; }
.prac .hint { color: #2E7D32; font-size: 9pt; margin-top: 0.8mm; }
.prac .space { border-bottom: 0.8pt solid #999; height: 7mm; margin-top: 1mm; }
.cut { border-top: 1.2pt dotted #777; margin: 1.4mm 0 1mm; padding-top: 0.6mm; font-size: 8.5pt; color: #555; text-align: center; break-after: avoid; }
.pans { border: 1pt solid #C00000; border-radius: 1.5mm; padding: 1.5mm 2mm; margin: 0 0 3mm; break-inside: avoid; font-size: 9.5pt; }
.pans .cap { font-weight: bold; color: #C00000; }
.made { font-size: 7.5pt; color: #777; }
.note { font-size: 7.5pt; color: #555; border-top: 0.6pt solid #ccc; margin-top: 3mm; padding-top: 1mm; }
.math { font-family: "BIZ UDPGothic"; }
.frac { display: inline-block; vertical-align: middle; text-align: center; margin: 0 0.6mm; font-size: 0.95em; }
.frac > span { display: block; padding: 0 0.6mm; }
.frac > span.d { border-top: 0.9pt solid #222; }
img.cut { display: block; }

.stc { border: 0.9pt solid #1F4E79; border-radius: 1.2mm; margin: 1.4mm 0 0; break-inside: avoid; }
.stc .h { background: #e8f0f8; border-bottom: 0.6pt solid #c9d8ea; padding: 0.5mm 2mm; font-weight: bold; color: #1F4E79; font-size: 9.8pt; }
.stc .h .sc { display: inline-block; background: #1F4E79; color: #fff; font-size: 8pt; padding: 0 1.6mm; border-radius: 0.8mm; margin-right: 1.6mm; }
.stc .b { display: table; width: 100%; table-layout: fixed; }
.stc .tx { display: table-cell; vertical-align: top; padding: 1mm 2mm; font-size: 9.6pt; }
.stc .fg { display: table-cell; width: 56mm; vertical-align: middle; text-align: center; padding: 1mm 1.5mm; border-left: 0.6pt dashed #c9d8ea; }
.stc .fg.w { width: 70mm; }
.ansrow { margin-top: 0.4mm; }

.qh3 { background: #1F4E79; color: #fff; font-weight: bold; font-size: 10pt; padding: 0.8mm 2.5mm; border-radius: 1mm; margin: -0.2mm 0 1.4mm; }
.kt { border: 1pt solid #1F4E79; background: #f2f6fb; border-radius: 1mm; padding: 0.8mm 2mm; margin-top: 1.4mm; font-size: 9pt; }
.kt .cap { display: inline-block; background: #1F4E79; color: #fff; font-size: 8pt; padding: 0 1.6mm; border-radius: 0.8mm; margin-bottom: 0.4mm; font-weight: bold; }
.fm { border-left: 3pt solid #C07000; padding: 0.6mm 2mm; margin-top: 1.4mm; font-size: 9pt; }
.fm b { color: #C07000; margin-right: 1.5mm; }
.ex { margin-top: 1mm; padding-top: 1mm; border-top: 0.6pt dashed #bbb; }
.ex .l2 { display: inline-block; background: #2E7D32; color: #fff; font-size: 7.8pt; padding: 0 1.4mm; border-radius: 0.8mm; margin-right: 1.4mm; }
.prac .space { border-bottom: 0.8pt solid #999; height: 12mm; margin-top: 1mm; }
"""

COPY_NOTE = ("※入試問題の著作権は、出題者および各原著作者に帰属します。"
             "解説・類題・図解・構成の著作権は学習空間　深谷上柴教室に帰属します。")

esc = html.escape

_SQ = re.compile(r"(\d*|[a-zA-Z]?)√(\d+|[a-zA-Z]|［[^］]*］|\([^)]*\))")
def sq(s):
    """文中の √ を \\sqrt の数式画像にする（Unicode の√ は使わない）"""
    def f(m):
        inner = m.group(2)
        if inner.startswith("［"):
            inner = "[" + inner[1:-1] + "]"
        if inner.startswith("("):
            inner = inner[1:-1].replace("－", "-").replace("＋", "+")
        return M(m.group(1) + r"\sqrt{" + inner + "}")
    return _SQ.sub(f, s) if "√" in s else s

def mk(s):
    """[[...]] → 薄い黄色マーカー、{{...}} → 赤太字"""
    s = sq(s)
    s = re.sub(r"\[\[(.+?)\]\]", r'<span class="mk">\1</span>', s)
    s = re.sub(r"\{\{(.+?)\}\}", r'<span class="r">\1</span>', s)
    return s

def sl(en, ja, spk=None):
    """スラッシュ区切り（en と ja を ' / ' で区切り、同じ数にする）"""
    def fix(parts):
        out, open_ = [], False
        for p in parts:
            if open_: p = "[[" + p
            open_ = p.count("[[") > p.count("]]")
            if open_: p = p + "]]"
            out.append(p)
        return out
    es = fix([x.strip() for x in en.split(" / ")])
    js = fix([x.strip() for x in ja.split(" / ")])
    assert len(es) == len(js), (en, ja)
    out = '<div class="sl">'
    if spk:
        out += f'<span class="spk">{spk}</span>'
    for e, j in zip(es, js):
        out += f'<span class="ck"><span class="e">{mk(e)}</span><span class="j">{mk(j)}</span></span>'
    return out + "</div>"

def frac(n, d):
    return f'<span class="frac"><span>{n}</span><span class="d">{d}</span></span>'

def table(head, rows, cls="t"):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = ""
    for r in rows:
        b += "<tr>" + "".join(
            (f'<td class="o">{c[2:]}</td>' if isinstance(c, str) and c.startswith("o:") else
             f'<td class="x">{c[2:]}</td>' if isinstance(c, str) and c.startswith("x:") else
             f"<td>{mk(str(c))}</td>") for c in r) + "</tr>"
    return f'<table class="{cls}"><tr>{h}</tr>{b}</table>'

def oxtable(rows):
    """内容一致などの○×表: rows = [(番号, 内容, '○' or '×', 根拠)]"""
    return table(["", "選択肢", "", "本文の根拠"],
                 [[n, t, ("o:○" if m == "○" else "x:×"), why] for n, t, m, why in rows])

def cards(words, cls=""):
    return "".join(f'<span class="card {cls}">{mk(w)}</span>' for w in words)

def stcard(i, st):
    t, body, fig = st[0], st[1], (st[2] if len(st) > 2 else None)
    wide = len(st) > 3 and st[3]
    if isinstance(body, (list, tuple)):
        body = "".join(f'<div style="margin:0.4mm 0">{mk(x)}</div>' for x in body)
    else:
        body = mk(body)
    fg = f'<div class="fg{" w" if wide else ""}">{fig}</div>' if fig else ""
    return f'<div class="stc"><div class="h"><span class="sc">ステップ{i}</span>{mk(t)}</div><div class="b"><div class="tx">{body}</div>{fg}</div></div>'

def qblock2(q):
    kata = ""
    if q.get("kata"):
        kata = '<div class="kata">' + "".join(f'<div><b>{k}</b>{mk(v)}</div>' for k, v in q["kata"]) + '</div>'
    terms = "<br>".join(mk(t) for t in q.get("terms", []))
    miss = "<br>".join(mk(t) for t in q.get("miss", []))
    cards = "".join(stcard(i + 1, st) for i, st in enumerate(q["ss"]))
    return f'''<div class="qblock" style="break-inside:auto">
<div style="break-inside:avoid"><div class="qhead"><span class="n">{q["no"]}</span><span class="tt">{q["ttl"]}</span></div>
<div class="ask"><b class="l">聞かれていること</b>{mk(q["ask"])}</div>
<div class="prob"><span class="l">問題</span>{mk(q["prob"])}</div>
<div class="ansbox"><span class="c">答え</span><span class="a">{mk(q["ans"])}</span></div>{kata}</div>
{cards}
<div class="row2" style="break-inside:avoid"><div class="terms"><span class="cap">関連する語句</span><br>{terms}</div><div style="display:table-cell;width:2mm"></div>
<div class="miss"><span class="cap">間違えやすい！</span><br>{miss}</div></div>
</div>'''

def _did(d):
    return d.replace("大問", "")

def qblock3(q, subj, did):
    from kata import pick, first_move, auto_steps
    kt, first, why = pick(subj, q, did)
    if q.get("kt"): kt = q["kt"]
    if q.get("_first"): first, why = q["_first"], q["_why"]
    fm = q.get("fm") or first_move(q, first, why)
    ss = q.get("ss") or auto_steps(q, subj)
    no = q["no"]
    lab = f"大問{_did(did)}" + ("" if no == did or no == _did(did) else (no if no.startswith(("(", "（", "［")) else f"（{no}）"))
    ex = f'<div class="ex"><span class="l2">本文</span>{mk(q["ex"])}</div>' if q.get("ex") else ""
    kth = '<div class="kt"><span class="cap">この問題で使う型</span>' + "".join(f'<div>{"①②③④⑤"[i]} {mk(x)}</div>' for i, x in enumerate(kt)) + '</div>'
    terms = "<br>".join(mk(t) for t in q.get("terms", []))
    miss = "<br>".join(mk(t) for t in q.get("miss", []))
    cards = "".join(stcard(i + 1, st) for i, st in enumerate(ss))
    return f'''<div class="qblock" style="break-inside:auto">
<div style="break-inside:avoid"><div class="qh3">中3 {subj}｜{lab}｜{q["ttl"]}</div>
<div class="ask"><b class="l">聞かれていること</b>{mk(q["ask"])}</div>
<div class="prob"><span class="l">問題</span>{mk(q["prob"])}{ex}</div>
<div class="ansbox"><span class="c">答え</span><span class="a">{mk(q["ans"])}</span></div>
{kth}<div class="fm"><b>最初の一手の理由</b>{mk(fm)}</div></div>
{cards}
<div class="row2" style="break-inside:avoid"><div class="terms"><span class="cap">関連する語句</span><br>{terms}</div><div style="display:table-cell;width:2mm"></div>
<div class="miss"><span class="cap">間違えやすい！</span><br>{miss}</div></div>
</div>'''

def pracblock3(q, k, subj):
    from kata import prac_fig, CHECK
    p = q["prac"]
    card = stcard(1, ("答えの出し方", [p["exp"], f'<span class="g small">{CHECK[subj]}</span>'], prac_fig(p)))
    return f'''<div class="prac"><span class="cap">練習{k}</span>　<span class="small">このプリントの{q["no"]}と同じ考え方</span><br>{mk(p["q"])}
<div class="hint">ヒント：{mk(p["hint"]) if p.get("hint") else "このプリントの例題の「使う型」を思い出そう。"}</div><div class="small" style="color:#888;margin-top:0.6mm">解く場所</div><div class="space"></div>
<div class="made">※練習用に作成した資料です。</div></div>
<div class="cut">✂　練習{k}の解答・解説（解いてから見よう）</div>
<div class="pans"><div class="prob" style="margin:0 0 0.8mm"><span class="l">練習{k}</span>{mk(p["q"])}</div>
<div class="ansbox"><span class="c">答え</span><span class="a">{mk(p["a"])}</span></div>{card}</div>'''

def tn_units(daimon, subj):
    """解き直しプリントの単位（数学の大問Ⅰは前半・後半に分ける）"""
    out = []
    for d in daimon:
        if subj == "数学" and len(d["qs"]) > 6:
            h = (len(d["qs"]) + 1) // 2
            a, b = d["qs"][:h], d["qs"][h:]
            out.append(dict(d, qs=a, title=d["title"] + f"　{a[0]['no']}〜{a[-1]['no']}"))
            out.append(dict(d, qs=b, title=d["title"] + f"　{b[0]['no']}〜{b[-1]['no']}", intro=d.get("intro")))
        else:
            out.append(d)
    return out

def qblock(q):
    if q.get("ss"):
        return qblock2(q)
    steps = "".join(f'<div class="s"><span class="sc">ステップ{i+1}</span>{mk(s)}</div>'
                    for i, s in enumerate(q["steps"]))
    kata = ""
    if q.get("kata"):
        kata = '<div class="kata">' + "".join(f'<div><b>{k}</b>{mk(v)}</div>' for k, v in q["kata"]) + '</div>'
    terms = "<br>".join(mk(t) for t in q.get("terms", []))
    miss = "<br>".join(mk(t) for t in q.get("miss", []))
    return f'''<div class="qblock">
<div class="qhead"><span class="n">{q["no"]}</span><span class="tt">{q["ttl"]}</span></div>
<div class="ask"><b class="l">聞かれていること</b>{mk(q["ask"])}</div>
<div class="prob"><span class="l">問題</span>{mk(q["prob"])}</div>
<div class="row"><div class="fig"><div class="cap">図で見る</div>{q["fig"]}</div>
<div class="side"><div class="ansbox"><span class="c">答え</span><span class="a">{mk(q["ans"])}</span></div>
{kata}<div class="steps">{steps}</div></div></div>
<div class="row2"><div class="terms"><span class="cap">関連する語句</span><br>{terms}</div><div style="display:table-cell;width:2mm"></div>
<div class="miss"><span class="cap">間違えやすい！</span><br>{miss}</div></div>
</div>'''

def pracblock(q, k):
    p = q["prac"]
    return f'''<div class="prac"><span class="cap">練習{k}</span>　<span class="small">このプリントの{q["no"]}と同じ考え方</span><br>{mk(p["q"])}
<div class="hint">ヒント：{mk(p["hint"])}</div><div class="space"></div>
{('<div class="made">' + p["made"] + '</div>') if p.get("made") else ''}</div>
<div class="cut">✂　練習{k}の解答・解説（解いてから見よう）</div>
<div class="pans"><span class="cap">練習{k}の答え　</span><span class="r">{mk(p["a"])}</span><br>
<div class="prob" style="margin:0.8mm 0"><span class="l">問題</span>{mk(p["q"])}</div>{mk(p["exp"])}</div>'''

def page(hdr_chip, hdr_title, hdr_right, body):
    return f'''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="hdr"><span class="r">{hdr_right}</span><span class="chip">{hdr_chip}</span><span class="t">{hdr_title}</span></div>
{body}</body></html>'''

def build_kaisetsu(meta, daimon, out):
    t = f'{meta["year"]}年度 正智深谷 {meta["kai"]} {meta["subj"]} くわしい解説'
    body = f'<h1>{t}</h1><div class="lead">{meta["lead"]}</div>'
    body += '<!--NOTE-->'
    if meta.get("anslist"):
        body += meta["anslist"]
    for i, d in enumerate(daimon):
        body += f'<div class="dai">{d["id"]}　{d["title"]}</div>'
        if d.get("intro"):
            body += d["intro"]
        if d.get("passage"):
            body += d["passage"]
        for q in d["qs"]:
            body += qblock3(q, meta["subj"], d["id"])
    body = body.replace('<!--NOTE-->', f'<div class="note">{COPY_NOTE}</div>', 1)
    HTML(string=page(meta["chip"], t, "くわしい解説", body), base_url=meta.get("base", ".")).write_pdf(out)

def build_tokinaoshi(meta, d, out):
    t = f'{meta["year"]}年度 正智深谷 {meta["kai"]} {meta["subj"]} 解き直し {d["id"]}'
    body = f'<h1>{t}　{d["title"]}</h1><div class="lead">{meta["lead2"]}</div>'
    if d.get("intro"):
        body += d["intro"]
    if d.get("passage"):
        body += d["passage"]
    for k, q in enumerate(d["qs"], 1):
        body += qblock3(q, meta["subj"], d["id"])
        if q.get("prac"):
            body += pracblock3(q, k, meta["subj"])
    body += f'<div class="note">{COPY_NOTE}</div>'
    HTML(string=page(meta["chip"], t, "マスタープリント（解説＋練習）", body), base_url=meta.get("base", ".")).write_pdf(out)

# ---- 数式（\sqrt・\dfrac を使い、根号に上線が入る形で画像化）----
import matplotlib as _mpl
_mpl.use("Agg")
from matplotlib import font_manager as _fm
from matplotlib.mathtext import math_to_image as _m2i
from matplotlib.font_manager import FontProperties as _FP
import io as _io, hashlib as _hl, logging as _lg
_lg.getLogger("matplotlib").setLevel(_lg.ERROR)
_fm.fontManager.addfont("/root/.fonts/BIZUDPGothic-Regular.ttf")
_fm.fontManager.addfont("/root/.fonts/BIZUDPGothic-Bold.ttf")
_mpl.rcParams.update({"mathtext.fontset": "custom", "mathtext.rm": "BIZ UDPGothic", "mathtext.it": "BIZ UDPGothic",
                      "mathtext.bf": "BIZ UDPGothic:bold", "mathtext.sf": "BIZ UDPGothic", "svg.fonttype": "path"})
MATHDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "math")
os.makedirs(MATHDIR, exist_ok=True)

def M(tex, size=10.5, color="#222222"):
    """数式を SVG にして <img> を返す（\\sqrt・\\dfrac が使える）。"""
    key = _hl.md5(f"{tex}|{size}|{color}".encode()).hexdigest()[:16]
    path = os.path.join(MATHDIR, key + ".svg")
    meta = path + ".d"
    if not os.path.exists(path):
        b = _io.BytesIO()
        depth = _m2i(f"${tex}$", b, prop=_FP(size=size), dpi=72, format="svg", color=color)
        svg = b.getvalue().decode()
        open(path, "w").write(svg); open(meta, "w").write(str(depth))
    depth = float(open(meta).read())
    svg = open(path).read()
    w = re.search(r'width="([\d.]+)pt"', svg).group(1); h = re.search(r'height="([\d.]+)pt"', svg).group(1)
    return f'<img src="file://{path}" style="width:{w}pt;height:{h}pt;vertical-align:-{depth}pt">'

def MR(tex, size=10.5):
    """赤い数式（答え）"""
    return M(tex, size, "#C00000")

def calc(lines):
    """途中式：[(式tex, メモ)] → 1行ずつ・＝をそろえる表"""
    rows = ""
    for t, memo in lines:
        img = t if t.startswith("<") else M(t)
        if len(t) > 34 and memo:
            rows += f'<tr><td style="padding:0.3mm 1mm">{img}<br><span class="g small">← {memo}</span></td></tr>'
        else:
            rows += f'<tr><td style="padding:0.3mm 1mm">{img}' + (f'<span class="g small">　← {memo}</span>' if memo else "") + '</td></tr>'
    return f'<table style="border-collapse:collapse;margin:0.5mm 0">{rows}</table>'
