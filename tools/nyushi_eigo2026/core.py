# -*- coding: utf-8 -*-
"""2026 公立入試 英語（学力検査）くわしい解説／マスタープリント 生成（WeasyPrint）"""
import sys, re
import os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "seichi"))
from seigen import CSS as BASECSS, mk, table, oxtable, esc
from weasyprint import HTML

IMG = "file://" + os.path.join(HERE, "imgs") + "/"

CSS = BASECSS + r"""
.qt { background:#1F4E79; color:#fff; font-weight:bold; font-size:10.5pt; padding:1mm 2.5mm; border-radius:1mm 1mm 0 0; margin:0 -2.2mm 1.4mm; margin-top:-1.8mm; }
.qt .pt { float:right; font-size:8.5pt; font-weight:normal; margin-top:0.6mm; }
.kt { border:1.1pt solid #1F4E79; border-radius:1mm; padding:0.8mm 2mm; margin-top:1.4mm; font-size:9.3pt; }
.kt .cap { color:#1F4E79; font-weight:bold; }
.ss { border-left:3pt solid #C07000; background:#fffaf2; padding:0.8mm 2mm; margin-top:1.4mm; font-size:9.3pt; }
.ss .cap { color:#C07000; font-weight:bold; }
.touan { border:1.2pt solid #C00000; border-radius:1mm; margin-top:1.4mm; break-inside:avoid; }
.touan .h { background:#C00000; color:#fff; font-weight:bold; font-size:9.3pt; padding:0.4mm 2mm; }
.touan .b { padding:1mm 2mm; font-size:9.6pt; }
.sl3 { line-height:1.2; margin:0.6mm 0; }
.ck .k { display:block; font-size:6.6pt; color:#1F4E79; }
.chain { display:table; width:100%; text-align:left; table-layout:fixed; border-collapse:separate; border-spacing:0; }
.chain > div { display:table-cell; vertical-align:middle; }
.chain .bx { border:1pt solid #1F4E79; border-radius:1mm; padding:0.6mm 1.2mm; font-size:8.6pt; text-align:left; background:#fff; }
.chain .bx b { display:block; font-size:7.6pt; color:#1F4E79; }
.chain .bx.m { border-color:#C07000; background:#fff9e0; }
.chain .bx.m b { color:#C07000; }
.chain .bx.a { border-color:#C00000; background:#fdecec; }
.chain .bx.a b { color:#C00000; }
.chain .ar { width:5mm; text-align:center; color:#1F4E79; font-weight:bold; }
.memo td.j { width:45%; }
.script { border:0.9pt solid #888; border-radius:1.2mm; padding:1mm 2mm; margin:1.4mm 0 0; background:#fcfcfc; }
.script .cap { display:inline-block; background:#555; color:#fff; font-size:8pt; padding:0 1.6mm; border-radius:0.8mm; }
.gok { font-size:7.4pt; color:#2E7D32; margin:-0.4mm 0 0.8mm 6mm; }
.hint2 { font-size:7.6pt; color:#C07000; margin:-0.4mm 0 0.8mm 6mm; }
.stc .fg.w { width: 86mm; }
.chunk { display:inline-block; border-radius:1mm; padding:0.3mm 1.5mm; margin:0.4mm 0.3mm; border:1pt solid; font-size:9.3pt; text-align:center; vertical-align:top; }
.chunk small { display:block; font-size:7pt; }
.k1 { border-color:#1F4E79; background:#e8f0f8; } .k2 { border-color:#2E7D32; background:#eef7ee; }
.k3 { border-color:#C07000; background:#fff4e5; } .k4 { border-color:#C00000; background:#fdecec; }
.pic { display:block; margin:0.6mm auto; }
.stc table.t { text-align:left; }
.daitop { break-before: page; }
.intro table.t td { font-size: 8.8pt; }
.passage .sl { margin:0.2mm 0; }
.para { font-size:7.6pt; color:#2E7D32; font-weight:bold; margin-top:0.8mm; }
.prob .en { font-size:9pt; line-height:1.45; }
.prob .note2 { font-size:7.8pt; color:#555; }
.wl { display:inline-block; border-bottom:0.8pt solid #333; min-width:22mm; }
.fill { color:#C00000; font-weight:bold; border-bottom:0.8pt solid #C00000; padding:0 1mm; }
.wc { font-size:7.6pt; color:#2E7D32; }
.made { font-size:7.5pt; color:#777; margin-top:0.6mm; }
.prac2 { border:1.2pt dashed #2E7D32; border-radius:1.5mm; padding:1.5mm 2mm; margin:1mm 0 1.4mm; }
.prac2 > .cap { font-weight:bold; color:#2E7D32; }
.prac2 .hint { color:#2E7D32; font-size:9pt; margin-top:0.8mm; }
.prac2 .space { border-bottom:0.8pt solid #999; height:8mm; }
.pans2 { border:1pt solid #C00000; border-radius:1.5mm; padding:1.5mm 2mm; margin:0 0 3mm; font-size:9.5pt; }
.pans2 > .cap { font-weight:bold; color:#C00000; }
"""

def K(*lines):
    """この問題で使う型 ①②③"""
    nums = "①②③④⑤"
    return [f"{nums[i]} {x}" for i, x in enumerate(lines)]

def chain(ask, ev, ans):
    return (f'<div class="chain"><div class="bx"><b>聞かれていること</b>{mk(ask)}</div><div class="ar">→</div>'
            f'<div class="bx m"><b>本文の根拠</b>{mk(ev)}</div><div class="ar">→</div>'
            f'<div class="bx a"><b>答え</b>{mk(ans)}</div></div>')

def chunks(parts):
    """[(英語, 意味ラベル, 色1-4)]"""
    return "".join(f'<span class="chunk k{c}">{mk(e)}<small>{mk(j)}</small></span>' for e, j, c in parts)

def wcards(words):
    return "".join(f'<span class="card">{mk(w)}</span>' for w in words)

def pic(name, w="80mm"):
    return f'<img class="pic" src="{IMG}{name}" style="width:{w}">'

def sl3(en, ja, kana=None, spk=None):
    es = [x.strip() for x in en.split(" / ")]
    js = [x.strip() for x in ja.split(" / ")]
    ks = [x.strip() for x in kana.split(" / ")] if kana else [""] * len(es)
    assert len(es) == len(js) == len(ks), (en, ja, kana)
    o = '<div class="sl sl3">'
    if spk:
        o += f'<span class="spk">{spk}</span>'
    for e, j, k in zip(es, js, ks):
        kk = f'<span class="k">{k}</span>' if kana else ""
        o += f'<span class="ck">{kk}<span class="e">{mk(e)}</span><span class="j">{mk(j)}</span></span>'
    return o + "</div>"

def gok(t):
    return f'<div class="gok">語句：{mk(t)}</div>'

def hint(t):
    return f'<div class="hint2">ヒント：{mk(t)}</div>'

def script(title, body):
    return f'<div class="script"><span class="cap">{title}</span>{body}</div>'

def stcard(i, st):
    t, body, fig = st[0], st[1], (st[2] if len(st) > 2 else None)
    wide = len(st) > 3 and st[3]
    if isinstance(body, (list, tuple)):
        body = "".join(f'<div style="margin:0.4mm 0">{mk(x)}</div>' for x in body)
    else:
        body = mk(body)
    if fig and not wide and any(x in fig for x in ('class="chain"', '<table', '<img')):
        wide = "full"
    if fig and not wide:
        wide = True
    if fig and wide == "full":
        return (f'<div class="stc"><div class="h"><span class="sc">ステップ{i}</span>{mk(t)}</div>'
                f'<div style="padding:1mm 2mm;font-size:9.6pt">{body}</div><div style="padding:0 2mm 1.2mm;text-align:center">{fig}</div></div>')
    fg = f'<div class="fg{" w" if wide else ""}">{fig}</div>' if fig else ""
    return f'<div class="stc"><div class="h"><span class="sc">ステップ{i}</span>{mk(t)}</div><div class="b"><div class="tx">{body}</div>{fg}</div></div>'

def qhtml(q, dai):
    kata = "<br>".join(mk(x) for x in q["kata"])
    steps = "".join(stcard(i + 1, s) for i, s in enumerate(q["ss"]))
    terms = "<br>".join(mk(t) for t in q.get("terms", []))
    miss = "<br>".join(mk(t) for t in q.get("miss", []))
    touan = ""
    if q.get("touan"):
        h, b = q["touan"]
        touan = f'<div class="touan"><div class="h">答案の書き方（{h}）</div><div class="b">{mk(b)}</div></div>'
    extra = q.get("extra", "")
    return f'''<div class="qblock" style="break-inside:auto;padding-top:1.8mm">
<div style="break-inside:avoid"><div class="qt"><span class="pt">{q["pt"]}</span>中3 英語｜{dai}（{q["no"]}）｜{q["ttl"]}</div>
<div class="ask"><b class="l">聞かれていること</b>{mk(q["ask"])}</div>
<div class="prob"><span class="l">問題</span>{mk(q["prob"])}</div></div>
<div style="break-inside:avoid"><div class="ansbox"><span class="c">答え</span><span class="a">{mk(q["ans"])}</span></div>
<div class="kt"><span class="cap">この問題で使う型</span><br>{kata}</div>
<div class="ss"><span class="cap">最初の一手の理由</span><br>{mk(q["first"])}</div></div>
{steps}
<div class="row2" style="break-inside:avoid"><div class="terms"><span class="cap">関連する語句</span><br>{terms}</div><div style="display:table-cell;width:2mm"></div>
<div class="miss"><span class="cap">間違えやすい！</span><br>{miss}</div></div>
{touan}{extra}
</div>'''

def prachtml(q, k):
    p = q["prac"]
    steps = "".join(stcard(i + 1, s) for i, s in enumerate(p["ss"]))
    touan = ""
    if p.get("touan"):
        h, b = p["touan"]
        touan = f'<div class="touan"><div class="h">答案の書き方（{h}）</div><div class="b">{mk(b)}</div></div>'
    return f'''<div class="prac2" style="break-inside:avoid"><span class="cap">練習{k}</span>　<span class="small">このプリントの{q["no"]}と同じ考え方</span>
<div class="prob" style="margin:0.8mm 0 0">{mk(p["q"])}</div>
<div class="hint">ヒント：{mk(p["hint"])}</div><div class="space"></div><div class="space"></div>
<div class="made">※練習用に作成した資料です。</div></div>
<div class="cut">✂　練習{k}の解答・解説（解いてから見よう）</div>
<div class="pans2"><div style="break-inside:avoid"><span class="cap">練習{k}の答え　</span><span class="r">{mk(p["a"])}</span>
<div class="prob" style="margin:0.8mm 0"><span class="l">問題</span>{mk(p["q"])}</div></div>{steps}{touan}</div>'''

NOTE = ('<div class="note">※入試問題の著作権は、出題者および各原著作者に帰属します。'
        '解説・類題・図解・構成の著作権は学習空間　深谷上柴教室に帰属します。</div>')

def page(title, right, body):
    return f'''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="hdr"><span class="r">{right}</span><span class="chip">中3 英語</span><span class="t">{title}</span></div>
{body}</body></html>'''

def daihead(d, first=False):
    cls = "dai" if first else "dai newpage"
    return f'<div class="{cls}">大問{d["n"]}　{d["title"]}（{d["pt"]}）</div>' + d.get("intro", "") + d.get("passage", "")

def build_kaisetsu(daimon, lead, out):
    t = "2026入試 英語［学力検査問題］くわしい解説"
    body = f'<h1>{t}</h1><div class="lead">{lead}</div>{NOTE}'
    for i, d in enumerate(daimon):
        body += daihead(d, i == 0)
        for q in d["qs"]:
            body += qhtml(q, f'大問{d["n"]}')
    HTML(string=page(t, "大問1〜5（ステップごとの図つき）", body)).write_pdf(out)

def build_master(d, lead, out):
    t = f'2026入試 英語 マスタープリント 大問{d["n"]}'
    body = f'<h1>{t}　{d["title"]}</h1><div class="lead">{lead}</div>'
    body += d.get("intro", "") + d.get("passage", "")
    for k, q in enumerate(d["qs"], 1):
        body += qhtml(q, f'大問{d["n"]}')
        if q.get("prac"):
            body += prachtml(q, k)
    body += NOTE
    HTML(string=page(t, "解説・練習（ステップごとの図つき）", body)).write_pdf(out)
