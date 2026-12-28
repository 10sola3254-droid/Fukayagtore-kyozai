# -*- coding: utf-8 -*-
"""国語 暗記教材（入試に出る知識）の共通部品。
HTML を組み立てて Chrome（headless）で A4 縦の PDF にする。
1冊の形：解説（図・イラスト）→ 確認問題 → 解答・解説（問題文を再掲・答えは赤）。
"""
import html, os, re, subprocess, tempfile

CSS = r"""
@page { size: A4; margin: 11mm 11mm 12mm 11mm;
  @bottom-center { content: counter(page); } }
* { box-sizing: border-box; }
body { font-family: 'BIZ UDPGothic', 'IPAGothic', sans-serif; font-size: 11.5pt; line-height: 1.6; color: #222; margin: 0; }
.page { page-break-after: always; position: relative; }
.page:last-child { page-break-after: auto; }
.band { display: flex; align-items: center; gap: 3mm; background: #1F3A68; color: #fff; padding: 1.6mm 4mm; border-radius: 2mm; font-weight: bold; font-size: 12pt; margin-bottom: 3mm; }
.band .k { background: #fff; color: #1F3A68; border-radius: 1.5mm; padding: 0 2.5mm; font-size: 11pt; }
.band.q { background: #2E7D32; } .band.q .k { color: #2E7D32; }
.band.a { background: #C62828; } .band.a .k { color: #C62828; }
.band .p { margin-left: auto; font-size: 9.5pt; font-weight: normal; }
h1 { font-size: 19pt; margin: 1mm 0 1mm; color: #1F3A68; line-height: 1.3; }
h1 .no { display: inline-block; background: #F9A825; color: #222; font-size: 12pt; border-radius: 2mm; padding: 0.5mm 2.5mm; margin-right: 2mm; vertical-align: middle; }
.lead { font-size: 10.5pt; color: #444; margin: 0 0 2.5mm; }
h2 { font-size: 13.5pt; border-left: 2.2mm solid #F9A825; padding: 0.3mm 0 0.3mm 2.5mm; margin: 4mm 0 2mm; color: #1F3A68; break-after: avoid; }
h3 { font-size: 12pt; margin: 3mm 0 1.5mm; color: #1F3A68; break-after: avoid; }
.src { border: 1.2px solid #1F3A68; border-radius: 2mm; padding: 1.5mm 3mm; margin: 0 0 3mm; font-size: 10pt; background: #F4F7FC; }
.src b { color: #1F3A68; }
.src .t { display: inline-block; background: #1F3A68; color: #fff; border-radius: 1.2mm; padding: 0 1.8mm; margin: 0 1mm 0.8mm 0; font-size: 9pt; }
.r { color: #C62828; font-weight: bold; }
table.t th .r { color: #FFE082; }
.b { color: #1F3A68; font-weight: bold; }
.mk { background: linear-gradient(transparent 55%, #FFF176 55%); font-weight: bold; }
.u { text-decoration: underline; text-underline-offset: 1mm; }
.box { border: 1.5px solid #1F3A68; border-radius: 2.5mm; padding: 2.5mm 3.5mm; margin: 2mm 0 3mm; break-inside: avoid; }
.box > .h { font-weight: bold; color: #1F3A68; margin-bottom: 1mm; }
.memo { border: 2px dashed #F9A825; background: #FFFDE7; border-radius: 2.5mm; padding: 2.2mm 3.5mm; margin: 2mm 0 3mm; break-inside: avoid; }
.memo > .h { font-weight: bold; color: #E65100; }
.memo > .h::before { content: "💡 "; }
.warn { border: 2px solid #C62828; background: #FFEBEE; border-radius: 2.5mm; padding: 2.2mm 3.5mm; margin: 2mm 0 3mm; break-inside: avoid; }
.warn > .h { font-weight: bold; color: #C62828; }
.warn > .h::before { content: "⚠ "; }
table.t { border-collapse: collapse; width: 100%; margin: 1.5mm 0 3mm; font-size: 10.5pt; break-inside: auto; }
table.t th { background: #1F3A68; color: #fff; padding: 1mm 1.5mm; border: 1px solid #1F3A68; font-weight: bold; }
table.t td { border: 1px solid #9AA8C0; padding: 1mm 1.8mm; vertical-align: middle; }
table.t tr { break-inside: avoid; }
table.t tr:nth-child(even) td { background: #F6F8FB; }
table.t td.c, table.t th.c { text-align: center; }
.cards { display: grid; grid-template-columns: repeat(2, 1fr); gap: 2.2mm; margin: 2mm 0 3mm; }
.cards.c3 { grid-template-columns: repeat(3, 1fr); }
.cards.c1 { grid-template-columns: 1fr; }
.card { border: 1.3px solid #9AA8C0; border-radius: 2.5mm; padding: 1.8mm 2.5mm; break-inside: avoid; background: #fff; display: flex; gap: 2.5mm; align-items: flex-start; }
.card .em { font-size: 22pt; line-height: 1.1; min-width: 11mm; text-align: center; }
.card .w { font-weight: bold; font-size: 12.5pt; color: #1F3A68; }
.card .y { font-size: 9pt; color: #666; }
.card .m { font-size: 10.5pt; }
.card .ex { font-size: 9.5pt; color: #444; border-top: 1px dotted #bbb; margin-top: 0.8mm; padding-top: 0.5mm; }
.card .tag { display: inline-block; font-size: 8.5pt; background: #FFE0B2; color: #E65100; border-radius: 1mm; padding: 0 1.2mm; margin-left: 1mm; vertical-align: middle; font-weight: bold; }
.flow { display: flex; align-items: stretch; gap: 1.5mm; margin: 2mm 0 3mm; }
.flow .s { flex: 1; border: 1.5px solid #1F3A68; border-radius: 2.5mm; padding: 1.8mm 2mm; background: #F4F7FC; font-size: 10.5pt; }
.flow .s .n { display: inline-block; background: #1F3A68; color: #fff; border-radius: 50%; width: 5.5mm; height: 5.5mm; text-align: center; line-height: 5.5mm; font-size: 9.5pt; margin-right: 1mm; }
.flow .ar { align-self: center; font-size: 16pt; color: #F9A825; font-weight: bold; }
.fig { text-align: center; margin: 2mm 0 3mm; break-inside: avoid; }
.fig svg { max-width: 100%; }
.cap { font-size: 9pt; color: #555; text-align: center; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 3mm; }
.mincho { font-family: 'BIZ UDPMincho', serif; }
/* 確認問題 */
.q { border-bottom: 1px dotted #aaa; padding: 1.2mm 0 1.2mm; break-inside: avoid; }
.qn { display: inline-block; background: #2E7D32; color: #fff; font-weight: bold; border-radius: 1.5mm; padding: 0 2mm; margin-right: 1.5mm; }
.qs { display: inline-block; font-size: 8.5pt; border: 1px solid #2E7D32; color: #2E7D32; border-radius: 1mm; padding: 0 1.2mm; margin-right: 1.5mm; vertical-align: 1px; }
.ch { margin: 1mm 0 0 4mm; font-size: 10.8pt; }
.ch span { display: inline-block; margin-right: 4.5mm; }
.ch.col span { display: block; margin: 0.3mm 0; }
.ansline { text-align: right; font-size: 9.5pt; color: #555; margin-top: -0.5mm; line-height: 1.3; }
.q::after { content: ''; display: block; clear: both; }
.ansline i { display: inline-block; width: 26mm; border-bottom: 1px solid #555; font-style: normal; }
.hint { font-size: 9.5pt; color: #2E7D32; margin: 0.8mm 0 0 4mm; }
.hint::before { content: "ヒント："; font-weight: bold; }
/* 解答・解説 */
.a { border: 1.2px solid #ddd; border-radius: 2.5mm; padding: 2mm 3mm; margin: 0 0 2.5mm; break-inside: avoid; }
.re { background: #F1F1F1; border-radius: 1.8mm; padding: 1.3mm 2.5mm; font-size: 9.8pt; color: #333; }
.re .ch { font-size: 9.6pt; margin-left: 2mm; }
.ans { margin: 1.3mm 0 0.5mm; font-size: 11.5pt; }
.ans .l { display: inline-block; background: #C62828; color: #fff; border-radius: 1.5mm; padding: 0 2mm; margin-right: 2mm; font-size: 10pt; font-weight: bold; }
.ans .v { color: #C62828; font-weight: bold; }
.why { font-size: 10.5pt; }
.why .ng { color: #C62828; font-weight: bold; }
.small { font-size: 9.5pt; }
.foot { font-size: 8.5pt; color: #777; margin-top: 2mm; }
"""

CIRC = "①②③④⑤⑥⑦⑧⑨⑩"

def esc(s):
    return html.escape(str(s), quote=False)

def md(s):
    """かんたんな記法：**太字（紺）** ==マーカー== !!赤!!"""
    s = str(s)
    s = re.sub(r"\*\*(.+?)\*\*", r'<span class="b">\1</span>', s)
    s = re.sub(r"==(.+?)==", r'<span class="mk">\1</span>', s)
    s = re.sub(r"!!(.+?)!!", r'<span class="r">\1</span>', s)
    return s

def table(head, rows, cls="", center=()):
    h = "".join(f'<th>{md(x)}</th>' for x in head)
    b = ""
    for r in rows:
        b += "<tr>" + "".join(f'<td class="{"c" if i in center else ""}">{md(x)}</td>' for i, x in enumerate(r)) + "</tr>"
    return f'<table class="t {cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'

def card(em, w, m, ex="", y="", tag=""):
    t = f'<span class="tag">{tag}</span>' if tag else ""
    yy = f' <span class="y">{md(y)}</span>' if y else ""
    e = f'<div class="ex">{md(ex)}</div>' if ex else ""
    return f'<div class="card"><div class="em">{em}</div><div><div class="w">{md(w)}{yy}{t}</div><div class="m">{md(m)}</div>{e}</div></div>'

def cards(items, cols=2):
    c = {1: " c1", 2: "", 3: " c3"}[cols]
    return f'<div class="cards{c}">' + "".join(card(*it) for it in items) + "</div>"

def flow(*steps):
    o = []
    for i, s in enumerate(steps, 1):
        o.append(f'<div class="s"><span class="n">{i}</span>{md(s)}</div>')
        if i < len(steps): o.append('<div class="ar">▶</div>')
    return '<div class="flow">' + "".join(o) + "</div>"

def memo(h, body): return f'<div class="memo"><div class="h">{md(h)}</div>{md(body)}</div>'
def warn(h, body): return f'<div class="warn"><div class="h">{md(h)}</div>{md(body)}</div>'
def box(h, body): return f'<div class="box"><div class="h">{md(h)}</div>{md(body)}</div>'

def src(items, school="正智深谷"):
    """（学校）ではこう出た：[(年度回, 内容), ...]"""
    body = "".join(f'<span class="t">{a}</span>{md(b)}　' for a, b in items)
    return f'<div class="src"><b>📝 {school}の入試ではこう出た</b><br>{body}</div>'


def _adds():
    """add_*.py（学校ごとの追加分。例 add_nousan.py＝東京農大三）の ADD = {"01": (ページのリスト, Qのリスト)} を集める"""
    import glob, importlib, os as _os
    here = _os.path.dirname(_os.path.abspath(__file__))
    out = []
    for f in sorted(glob.glob(_os.path.join(here, "add_*.py"))):
        out.append(importlib.import_module(_os.path.basename(f)[:-3]).ADD)
    return out

def extra_pages(no):
    # 学校ごとの追加は、改ページせずに続けてならべる（空きページを作らない。2026-12-28）
    ps = [p for a in _adds() for p in a.get(no, ([], []))[0]]
    return ['<div style="height:3mm"></div>'.join(ps)] if ps else []

def extra_qs(no):
    return [q for a in _adds() for q in a.get(no, ([], []))[1]]

def _choices(ch, col=False):
    if not ch: return ""
    cls = "ch col" if col else "ch"
    return f'<div class="{cls}">' + "".join(f'<span>{CIRC[i]} {md(c)}</span>' for i, c in enumerate(ch)) + "</div>"

def Q(text, choices=None, ans="", why="", src="", col=None, hint=""):
    if col is None:
        col = bool(choices) and max(len(re.sub(r"<[^>]+>|\*\*|==|!!", "", c)) for c in choices) > 12
    return dict(text=text, choices=choices, ans=ans, why=why, src=src, col=col, hint=hint)

def render(meta, pages_explain, questions, out_pdf, q_per_page=None):
    """meta: no, title, lead, subj_line
    pages_explain: 解説ページ（HTML）のリスト
    questions: Q() のリスト"""
    no, title = meta["no"], meta["title"]
    total_html = []
    def band(kind, label):
        cls = {"k": "", "q": " q", "a": " a"}[kind]
        return f'<div class="band{cls}"><span class="k">{label}</span>{esc(meta["short"])}<span class="p">深谷Gトレ 国語｜入試に出る暗記</span></div>'
    head = f'<h1><span class="no">国語{no}</span>{md(title)}</h1><div class="lead">{md(meta.get("lead", ""))}</div>'
    BR = '<div style="page-break-before:always"></div>'
    total_html.append(f'<div class="page">{band("k", "解説")}{head}' + BR.join(pages_explain) + '</div>')
    # 確認問題
    qh = []
    for n, q in enumerate(questions, 1):
        s = f'<span class="qs">{q["src"]}</span>' if q["src"] else ""
        hint = f'<div class="hint">{md(q["hint"])}</div>' if q["hint"] else ""
        qh.append(f'<div class="q"><span class="qn">問{n}</span>{s}{md(q["text"])}{_choices(q["choices"], q["col"])}{hint}<div class="ansline">答え <i></i></div></div>')
    total_html.append(f'<div class="page">{band("q", "確認問題")}'
                      f'<div class="lead">解説を読んだら、答えを見ないで解こう。<span class="qs">20XX第N回</span>の札がついた問題は、入試で実際に出た問題（札に学校名がないものは正智深谷、「農三」は東京農大三、「東京成徳」は東京成徳深谷、「本庄東」は本庄東高校、「埼玉公立」は県の公立入試）（一部、形を整えています）。札のない問題は練習用に作った問題です。</div>'
                      + "".join(qh) + "</div>")
    # 解答・解説
    ah = []
    for n, q in enumerate(questions, 1):
        s = f'<span class="qs">{q["src"]}</span>' if q["src"] else ""
        ah.append(f'<div class="a"><div class="re"><b>問{n}</b> {s}{md(q["text"])}{_choices(q["choices"], q["col"])}</div>'
                  f'<div class="ans"><span class="l">答え</span><span class="v">{md(q["ans"])}</span></div>'
                  f'<div class="why">{md(q["why"])}</div></div>')
    total_html.append(f'<div class="page">{band("a", "解答・解説")}' + "".join(ah) + "</div>")
    doc = f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>国語{no} {esc(meta["short"])}</title><style>{CSS}</style></head><body>{"".join(total_html)}</body></html>'
    os.makedirs(os.path.dirname(os.path.abspath(out_pdf)), exist_ok=True)
    hp = os.path.splitext(out_pdf)[0] + ".html"
    with open(hp, "w", encoding="utf-8") as f: f.write(doc)
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={os.path.abspath(out_pdf)}", "file://" + os.path.abspath(hp)],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    return out_pdf
