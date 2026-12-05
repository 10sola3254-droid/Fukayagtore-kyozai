# -*- coding: utf-8 -*-
"""正智深谷 数学 くわしい解説 r4（「中学生向け数学教材・解説改善プロンプト」版）

1問の形：【問題】→【最初に注目すること】→【解き方】（操作がわかる見出しつきのステップ）→【答え】→【自分で解いてみよう】
確認問題の答えは、冊子の最後の「確認問題の答え」にまとめる。
色は 黒・濃紺・赤（補助色）だけ。赤の所は太字にもして、白黒印刷でも区別できるようにする。

文章の書き方（データ側）
  $...$   … 数式（MathJax で SVG にする）
  **...**  … 太字
  !!...!!  … 赤の太字（注目する所）
数式の中
  \\hl{...} … 赤の太字（変化した所・計算する所）
"""
import re, os, json, hashlib, subprocess, html
from weasyprint import HTML

HERE = os.path.dirname(os.path.abspath(__file__))
MATHDIR = os.path.join(HERE, "math")
os.makedirs(MATHDIR, exist_ok=True)
NAVY, RED = "#1B3A6B", "#C62828"
MACROS = r"\definecolor{hlred}{RGB}{198,40,40}\newcommand{\hl}[1]{{\color{hlred}{\boldsymbol{#1}}}}"

# ------------------------------------------------------------------ 数式
_pending = {}

def _key(tex):
    return hashlib.md5(tex.encode()).hexdigest()[:16]

def T(tex, size=12.5):
    """数式 → あとで <img> に置きかわる印"""
    tex = tex.replace("［", "[").replace("］", "]")
    tex = re.sub(r"\\text\{(\[[^]]*\])\}", r"\1", tex)
    # 点・線分の名前（大文字）は図と同じ立体の文字にする
    tex = re.sub(r"(?<![\\a-zA-Z{])([A-Z]{1,4}'?)(?![a-zA-Z])", r"\\mathrm{\1}", tex)
    k = _key(tex)
    _pending[k] = tex
    return f"@@MJ:{k}:{size}@@"

def _render_all():
    todo = [[k, MACROS + t, 0] for k, t in _pending.items() if not os.path.exists(f"{MATHDIR}/{k}.svg")]
    if todo:
        env = dict(os.environ, NODE_PATH="/home/claude/mj/node_modules")
        r = subprocess.run(["node", f"{HERE}/tex2svg.js", MATHDIR], input=json.dumps(todo), text=True,
                           capture_output=True, env=env)
        if r.returncode or "ERR" in r.stderr:
            raise SystemExit("MathJax error:\n" + r.stderr)

def _img(k, size):
    svg = open(f"{MATHDIR}/{k}.svg").read()
    vb = re.search(r'viewBox="([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+)"', svg)
    _, miny, w, h = map(float, vb.groups())
    wpt, hpt = w / 1000 * size, h / 1000 * size
    depth = (h + miny) / 1000 * size
    return f'<img class="m" src="file://{MATHDIR}/{k}.svg" style="width:{wpt:.2f}pt;height:{hpt:.2f}pt;vertical-align:-{depth:.2f}pt">'

def _resolve(s):
    _render_all()
    return re.sub(r"@@MJ:(\w+):([\d.]+)@@", lambda m: _img(m.group(1), float(m.group(2))), s)

def tx(s, size=14):
    """文章：$..$ を数式に、**..** を太字、!!..!! を赤太字に"""
    s = re.sub(r"\$(.+?)\$", lambda m: T(m.group(1), size), s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"!!(.+?)!!", r'<b class="hl">\1</b>', s)
    return s

# ------------------------------------------------------------------ 部品
def P(s):
    """説明の1文（短く）"""
    return f'<p class="tx">{tx(s)}</p>'

def EQ(rows, size=18):
    """途中式。rows = [(左辺, 右辺, 理由)]。左辺が "" の行は「＝」の位置をそろえて続ける。
    理由は、その式のすぐ上に小さく書く（何をした結果の式なのかがわかるように）。"""
    out = ""
    for lhs, rhs, why in rows:
        if why:
            out += f'<tr class="w"><td></td><td></td><td class="why">{tx(why, 12)}</td></tr>'
        if rhs is None:
            out += f'<tr><td class="r" colspan="3">{T(lhs, size)}</td></tr>'
            continue
        l = T(lhs, size) if lhs else ""
        out += f'<tr><td class="l">{l}</td><td class="e">{T("=", size)}</td><td class="r">{T(rhs, size)}</td></tr>'
    return f'<table class="eq">{out}</table>'

def FIG(svg, cap=None, w=None):
    c = f'<div class="cap">{tx(cap, 11.5)}</div>' if cap else ""
    st = f' style="width:{w}"' if w else ""
    return f'<div class="fig"{st}>{svg}{c}</div>'

def SIDE(left, right, rw="72mm"):
    """図と文を左右に並べる（どうしても必要な所だけ）"""
    return f'<table class="side"><tr><td>{left}</td><td style="width:{rw}">{right}</td></tr></table>'

def NOTE(wrong, why, fix):
    """まちがえやすい所：どこで・なぜ・どう防ぐ"""
    return (f'<div class="note"><div class="nh">まちがえやすい</div>'
            f'<div><span class="nl">まちがい</span>{tx(wrong)}</div>'
            f'<div><span class="nl">なぜ</span>{tx(why)}</div>'
            f'<div><span class="nl">防ぐには</span>{tx(fix)}</div></div>')

def TABLE(head, rows, cls="tb"):
    h = "".join(f"<th>{tx(x, 12)}</th>" for x in head) if head else ""
    b = "".join("<tr>" + "".join(f"<td>{tx(str(c), 12)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="{cls}">' + (f"<tr>{h}</tr>" if h else "") + b + "</table>"

def ST(title, *parts):
    return dict(title=title, parts=parts)

def CHK(q, a, sol, space=38, fig=None):
    """確認問題：q 問題、a 答え、sol 解き方（短く。答えのページに出す）"""
    return dict(q=q, a=a, sol=sol, space=space, fig=fig)

def Q(no, title, prob, focus, steps, ans, chk, kind="", pb=False, probfig=None):
    return dict(no=no, title=title, prob=prob, focus=focus, steps=steps, ans=ans, chk=chk, kind=kind,
                pb=pb, probfig=probfig)

# ------------------------------------------------------------------ CSS
CSS = """
@page { size: A4; margin: 13mm 14mm 14mm 14mm;
  @top-left { content: string(run); font-family: "BIZ UDPGothic"; font-size: 8.5pt; color: #777; }
  @bottom-center { content: counter(page); font-family: "BIZ UDPGothic"; font-size: 10.5pt; color: #222; }
  @bottom-right { content: "© 学習空間 深谷上柴教室"; font-family: "BIZ UDPGothic"; font-size: 7pt; color: #999; }
}
@page :first { @top-left { content: none; } }
* { box-sizing: border-box; }
body { font-family: "BIZ UDPGothic", "IPAGothic"; font-size: 12pt; line-height: 1.6; color: #111; margin: 0; }
.run { string-set: run content(); display: none; }
h1 { font-size: 21pt; color: #1B3A6B; margin: 0 0 1.5mm; line-height: 1.3; }
.sub { font-size: 11pt; color: #333; margin-bottom: 3mm; }
.howto { border-top: 1.2pt solid #1B3A6B; border-bottom: 1.2pt solid #1B3A6B; padding: 2mm 0; margin-bottom: 3mm; font-size: 11.5pt; }
.howto ol { margin: 0; padding-left: 6mm; }
.toc { columns: 2; column-gap: 8mm; font-size: 10.5pt; margin-bottom: 3mm; line-height: 1.45; }
.toc div { border-bottom: 0.5pt solid #ddd; break-inside: avoid; }
.toc a { float: right; color: #555; text-decoration: none; }
.toc a::after { content: "p." target-counter(attr(href), page); }
.dai { font-size: 17pt; font-weight: bold; color: #fff; background: #1B3A6B; padding: 1.2mm 3mm; margin: 0 0 3mm; break-after: avoid; }
.q { margin: 0 0 7mm; }
.q.pb { break-before: page; }
.qh { font-size: 16pt; font-weight: bold; color: #1B3A6B; border-bottom: 1.5pt solid #1B3A6B; padding-bottom: 0.6mm; margin-bottom: 2mm; break-after: avoid; }
.qh { display: flex; justify-content: space-between; align-items: baseline; }
.qh .k { order: 2; font-size: 10.5pt; font-weight: normal; color: #555; }
.lab { font-weight: bold; color: #1B3A6B; font-size: 12.5pt; margin: 2.5mm 0 1mm; break-after: avoid; }
.prob { border: 1pt solid #888; padding: 2mm 3mm; break-inside: avoid; }
.prob img.o { display: block; margin: 1.5mm auto 0; }
.focus { margin: 0; padding-left: 6mm; }
.focus li { margin: 0.6mm 0; }
.step { margin: 2.5mm 0 0; }
.sh + .sb > *:first-child { break-before: avoid; }
.sh { font-weight: bold; font-size: 13pt; margin-bottom: 0.8mm; break-after: avoid; }
.sh .n { display: inline-block; width: 7mm; height: 7mm; line-height: 7mm; text-align: center; border-radius: 50%; background: #1B3A6B; color: #fff; font-size: 11pt; margin-right: 2mm; }
.sb { padding-left: 9mm; }
p.tx { margin: 0.6mm 0; }
table.eq { border-collapse: collapse; margin: 1mm 0 1.5mm; break-inside: avoid; }
table.eq td { padding: 1.2mm 0; vertical-align: middle; }
table.eq td.l { text-align: right; white-space: nowrap; }
table.eq td.e { padding: 1.2mm 1.6mm; }
table.eq td.r { white-space: nowrap; }
table.eq tr.w td { padding: 1.2mm 0 0; }
table.eq td.why { color: #1B3A6B; font-size: 11pt; line-height: 1.3; }
table.eq td.why::before { content: "↓ "; }
.hl { color: #C62828; }
.fig { text-align: center; margin: 1.5mm 0; break-inside: avoid; }
.fig .cap { font-size: 11.5pt; color: #333; margin-top: 0.5mm; }
table.side { width: 100%; border-collapse: collapse; }
table.side td { vertical-align: top; padding: 0; }
table.side td + td { padding-left: 4mm; }
.note { border-left: 3pt solid #C62828; padding: 1mm 0 1mm 3mm; margin: 2mm 0 1mm; break-inside: avoid; font-size: 11.5pt; }
.note .nh { font-weight: bold; color: #C62828; }
.note .nl { display: inline-block; min-width: 19mm; font-weight: bold; }
.ans { border: 1.8pt solid #111; padding: 1.5mm 3mm; margin-top: 3mm; font-size: 14pt; break-inside: avoid; break-before: avoid; }
.ans b.l { color: #1B3A6B; margin-right: 4mm; }
.chk { border: 1.2pt dashed #1B3A6B; padding: 2mm 3mm; margin-top: 3mm; break-inside: avoid; }
.chk .ch { font-weight: bold; color: #1B3A6B; }
.chk .space { margin-top: 1.5mm; }
.chk .ref { font-size: 10pt; color: #555; }
table.tb { border-collapse: collapse; margin: 1mm 0; break-inside: avoid; }
table.side { break-inside: avoid; }
table.tb th, table.tb td { border: 0.8pt solid #555; padding: 1mm 2.5mm; text-align: center; }
table.tb th { background: #eef1f6; font-weight: bold; }
table.dice td, table.dice th { width: 9mm; height: 7.5mm; border: 0.8pt solid #555; text-align: center; font-size: 12pt; padding: 0; }
table.dice { border-collapse: collapse; }
table.dice th { background: #eef1f6; }
table.dice td.o { font-weight: bold; color: #C62828; }
table.dice td.x { background: #c4c4c4; }
.ladder { border-collapse: collapse; font-size: 14pt; display: inline-table; margin: 0 5mm 0 0; vertical-align: top; }
.ladder td { padding: 0.3mm 2mm; }
.ladder td.d { border-right: 1.2pt solid #111; text-align: right; }
.ladder tr.u td.v { border-bottom: 1.2pt solid #111; }
.ansh { break-before: page; }
.akw { columns: 2; column-gap: 7mm; column-rule: 0.5pt solid #ccc; }
.ak { border-bottom: 0.8pt solid #bbb; padding: 2mm 0; break-inside: avoid; }
.ak .an { font-weight: bold; color: #1B3A6B; }
.ak .aa { font-size: 14pt; font-weight: bold; margin-left: 3mm; }
.small { font-size: 10.5pt; color: #444; }
img.m { display: inline-block; }
"""

# ------------------------------------------------------------------ 組み立て
def _qid(q):
    return "q" + hashlib.md5(q["no"].encode()).hexdigest()[:8]

def qhtml(q, ci):
    st = ""
    for i, s in enumerate(q["steps"], 1):
        body = "".join(s["parts"])
        st += f'<div class="step"><div class="sh"><span class="n">{i}</span>{tx(s["title"], 13)}</div><div class="sb">{body}</div></div>'
    focus = "".join(f"<li>{tx(f)}</li>" for f in q["focus"])
    c = q["chk"]
    cfig = c["fig"] or ""
    chk = (f'<div class="chk"><span class="ch">自分で解いてみよう　確認 {ci}</span>'
           f'<span class="ref">　（答えは「確認問題の答え」にあります）</span><div>{tx(c["q"])}</div>{cfig}'
           f'<div class="space" style="height:{c["space"]}mm"></div></div>')
    pf = q.get("probfig") or ""
    kind = f'<span class="k">{q["kind"]}</span>' if q["kind"] else ""
    return (f'<div class="q{" pb" if q["pb"] else ""}" id="{_qid(q)}"><div class="qh">{kind}{q["no"]}　{tx(q["title"], 16)}</div>'
            f'<div class="lab">問題</div><div class="prob">{tx(q["prob"])}{pf}</div>'
            f'<div class="lab">最初に注目すること</div><ul class="focus">{focus}</ul>'
            f'<div class="lab">解き方</div>{st}'
            f'<div class="ans"><b class="l">答え</b>{tx(q["ans"], 15)}</div>{chk}</div>')

def build(meta, daimon, out, only=None):
    """only: 大問の番号（0始まり）を1つだけ入れると、その大問だけの冊子（解き直し用）"""
    pass
    t = f'{meta["year"]}年度 {meta["kai"]} 数学'
    sel = [(i, d) for i, d in enumerate(daimon) if only is None or i == only]
    title = t + ("　くわしい解説" if only is None else f'　大問{sel[0][1]["id"]}　解き直し')
    body = f'<div class="run">正智深谷高校 {title}</div><div class="sub" style="margin:0">正智深谷高校 入試問題</div><h1>{title}</h1>'
    body += f'<div class="sub">{meta.get("sub", "")}</div>'
    body += ('<div class="howto"><ol>'
             '<li>【問題】を読んで、まず自分で解いてみる。</li>'
             '<li>わからなかったら【最初に注目すること】だけ読んで、もう一度ためす。</li>'
             '<li>それでもだめなら【解き方】を1ステップずつ読む。途中式はノートに写して自分で書く。</li>'
             '<li>最後に【自分で解いてみよう】を、解説をかくして解く。答えは最後のページ。</li></ol></div>')
    toc = ""
    for i, d in sel:
        for q in d["qs"]:
            toc += f'<div><a href="#{_qid(q)}"></a>{q["no"]}　{tx(q["title"], 12)}</div>'
    body += f'<div class="toc">{toc}</div>'
    ci = 0
    keys = []
    for n, (i, d) in enumerate(sel):
        brk = ' style="break-before:page"' if n > 0 else ""
        body += f'<div class="dai"{brk}>大問{d["id"]}　{d["title"]}</div>'
        if d.get("intro"):
            body += d["intro"]
        for q in d["qs"]:
            ci += 1
            body += qhtml(q, ci)
            keys.append((ci, q))
    ak = ""
    for ci, q in keys:
        c = q["chk"]
        sol = "".join(c["sol"]) if isinstance(c["sol"], (list, tuple)) else c["sol"]
        ak += f'<div class="ak"><span class="an">確認 {ci}（{q["no"]}）</span><span class="aa">{tx(c["a"], 14)}</span><div>{sol}</div></div>'
    body += f'<div class="ansh"><div class="dai">確認問題の答え</div><div class="akw">{ak}</div></div>'
    body += f'<p class="small" style="margin-top:4mm">※入試問題の著作権は出題校に帰属します。解説・確認問題・図の著作権は学習空間 深谷上柴教室に帰属します。確認問題は練習用に作った問題です。</p>'
    doc = f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>'
    doc = _resolve(doc)
    HTML(string=doc, base_url=HERE).write_pdf(out)
    return out

def LADDER(n):
    """はしご算（素因数分解）。商が素数になったら止める"""
    def prime(k):
        return k > 1 and all(k % d for d in range(2, int(k ** 0.5) + 1))
    h, m, p = "", n, 2
    while not prime(m) and m > 1:
        while m % p:
            p += 1
        h += f'<tr class="u"><td class="d">{p}</td><td class="v">{m}</td></tr>'
        m //= p
    h += f'<tr><td></td><td class="v">{m}</td></tr>'
    return f'<table class="ladder">{h}</table>'

def DICE(cond, rowlab="a", collab="b"):
    """さいころ2つの表。cond(a, b) が真のマスに○"""
    h = f'<tr><th>{rowlab}＼{collab}</th>' + "".join(f"<th>{b}</th>" for b in range(1, 7)) + "</tr>"
    n = 0
    for a in range(1, 7):
        h += f"<tr><th>{a}</th>"
        for b in range(1, 7):
            if cond(a, b):
                h += '<td class="o">○</td>'; n += 1
            else:
                h += "<td></td>"
        h += "</tr>"
    return f'<table class="dice">{h}</table>', n
