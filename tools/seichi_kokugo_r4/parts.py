# -*- coding: utf-8 -*-
"""正智深谷 国語 くわしい解説（国語プロンプト版 r4）の部品。WeasyPrint で A4 縦の PDF にする。
色は 黒・濃紺（MAIN）・赤（ACC）の3色＋薄い灰色。白黒印刷でも 太字・下線・記号 で区別できる。
本文中の記法：
  [[ ... ]]  … 答えの根拠（太字＋下線）
  {{ ... }}  … 正解・答えになる語（赤の太字）
  __ ... __  … 傍線部（下線）
"""
import re
from weasyprint import HTML

MAIN = "#1F3A68"
ACC = "#C00000"
GRAY = "#F2F2F2"

def css(title):
    return f"""
@page {{
  size: A4; margin: 12mm 15mm 13mm 15mm;
  @top-left {{ content: "{title}"; font-family: "BIZ UDPGothic"; font-size: 9pt; color: #666; }}
  @top-right {{ content: string(dai); font-family: "BIZ UDPGothic"; font-size: 9pt; color: #666; }}
  @bottom-center {{ content: counter(page); font-family: "BIZ UDPGothic"; font-size: 10.5pt; color: #333; }}
  @bottom-right {{ content: "© 2026 学習空間 深谷上柴教室"; font-family: "BIZ UDPGothic"; font-size: 7.5pt; color: #888; }}
}}
@page :first {{ @top-left {{ content: none; }} @top-right {{ content: none; }} }}
* {{ box-sizing: border-box; }}
body {{ font-family: "BIZ UDPGothic"; font-size: 12pt; line-height: 1.55; color: #222; margin: 0; }}
p {{ margin: 0 0 1.5mm; }}
b {{ font-weight: bold; }}
.small {{ font-size: 10.5pt; color: #444; line-height: 1.5; }}
.ev {{ font-weight: bold; text-decoration: underline; text-decoration-thickness: 1.2pt; text-underline-offset: 2.5pt; }}
.ok {{ color: {ACC}; font-weight: bold; }}
.bs {{ text-decoration: underline; text-underline-offset: 2.5pt; }}
.pb {{ break-before: page; }}
.mc {{ font-family: "BIZ UDPMincho"; }}

/* 表紙 */
.cover h1 {{ font-size: 22pt; color: {MAIN}; margin: 6mm 0 1mm; line-height: 1.35; }}
.cover .sub {{ font-size: 13pt; margin-bottom: 6mm; color: #333; }}
.cover h3 {{ font-size: 15pt; color: {MAIN}; margin: 6mm 0 2mm; border-bottom: 1.5pt solid {MAIN}; padding-bottom: 1mm; }}
.cover ol {{ margin: 0; padding-left: 7mm; }}
.cover li {{ margin-bottom: 1.5mm; }}
table.toc {{ border-collapse: collapse; width: 100%; font-size: 12pt; }}
table.toc td {{ border-bottom: 0.6pt solid #bbb; padding: 1.4mm 2mm; }}
table.toc td.pg {{ text-align: right; width: 22mm; }}
table.toc a {{ color: #222; text-decoration: none; }}
table.toc a::after {{ content: "p. " target-counter(attr(href), page); }}
.legend span {{ margin-right: 6mm; }}

/* 大問 */
h1.dai {{ string-set: dai content(text); font-size: 19pt; color: {MAIN}; border-bottom: 2pt solid {MAIN};
  margin: 0 0 3mm; padding-bottom: 1mm; break-after: avoid; }}
.ov {{ margin: 0 0 6mm; }}
.ov .t {{ font-size: 14.5pt; font-weight: bold; color: {MAIN}; margin: 2mm 0 1.5mm; break-after: avoid; }}

/* 小問 */
.q {{ margin: 0 0 7mm; break-inside: avoid; }}
.q.newpage {{ break-before: page; }}
.q.split {{ break-inside: auto; break-before: page; }}
.q.split .qpart {{ break-inside: avoid; }}
.q.split .qpart + .qpart {{ break-before: page; }}
.mkr {{ font-size: 1pt; color: #fff; }}
.cont {{ font-size: 14.5pt; font-weight: bold; color: {MAIN}; margin: 0 0 2mm; }}
.q h2 {{ font-size: 15pt; margin: 0 0 2mm; color: {MAIN}; break-after: avoid; }}
.q h2 .k {{ display: inline-block; font-size: 10.5pt; color: {MAIN}; border: 1pt solid {MAIN}; border-radius: 2pt;
  padding: 0 1.8mm; margin-left: 3mm; vertical-align: 2pt; font-weight: bold; }}
.prob {{ border: 1pt solid #999; border-radius: 2pt; padding: 2mm 3.5mm; margin-bottom: 2mm; break-inside: avoid; }}
.prob .ins {{ margin-bottom: 1mm; }}
.prob .ch {{ padding-left: 6mm; text-indent: -6mm; margin: 0.6mm 0; }}
.sec {{ margin: 2.2mm 0 0.6mm; break-inside: avoid; }}
.sec .h {{ font-size: 13pt; font-weight: bold; color: {MAIN}; margin-bottom: 1mm; break-after: avoid; }}
.sec .h .n {{ display: inline-block; width: 7mm; height: 7mm; border-radius: 50%; background: {MAIN}; color: #fff;
  text-align: center; line-height: 7mm; font-size: 12pt; margin-right: 2mm; }}
.sec .bd {{ padding-left: 9mm; }}
.ex {{ background: {GRAY}; border-radius: 2pt; padding: 2mm 3.5mm; margin: 0.8mm 0 1.2mm; line-height: 1.6; }}
.ex .lb {{ display: block; font-size: 10.5pt; font-weight: bold; color: #555; }}
.ex .yk {{ display: block; font-size: 11.5pt; color: #333; margin-top: 1mm; border-top: 0.6pt dashed #999; padding-top: 1mm; }}
.st {{ display: table; width: 100%; margin: 0 0 1.4mm; }}
.st .n {{ display: table-cell; width: 7mm; font-weight: bold; color: {MAIN}; vertical-align: top; }}
.st .b {{ display: table-cell; }}
table.ch {{ border-collapse: collapse; width: 100%; font-size: 12pt; margin: 0.5mm 0 1mm; }}
table.ch td {{ border-bottom: 0.6pt solid #bbb; padding: 1.2mm 2mm; vertical-align: top; line-height: 1.5; }}
table.ch td.no {{ width: 9mm; white-space: nowrap; font-weight: bold; text-align: center; }}
table.ch td.m {{ width: 9mm; text-align: center; font-weight: bold; font-size: 14pt; }}
table.ch tr.hit td {{ background: {GRAY}; }}
table.ch tr.hit td.m {{ color: {ACC}; }}
.ans {{ border: 2pt solid {ACC}; border-radius: 2pt; padding: 1.2mm 4mm; margin: 2.5mm 0 0; break-inside: avoid; }}
.ans .k {{ font-weight: bold; margin-right: 3mm; }}
.ans .v {{ color: {ACC}; font-weight: bold; font-size: 15pt; }}
.ans .why {{ font-size: 12pt; margin-top: 0.5mm; }}
.rule {{ border-left: 4pt solid {MAIN}; padding: 0.3mm 0 0.3mm 4mm; margin: 2.5mm 0 0; break-inside: avoid; }}
.rule .t {{ font-weight: bold; color: {MAIN}; font-size: 13pt; }}
.kak {{ border: 1.2pt dashed #555; border-radius: 2pt; padding: 1.5mm 4mm; margin: 3mm 0 0; break-inside: avoid; }}
.kak .t {{ font-weight: bold; font-size: 13pt; }}
.kak .t .s {{ font-size: 10pt; font-weight: normal; color: #555; margin-left: 2mm; }}
.kak .ref {{ font-size: 10.5pt; color: #444; text-align: right; }}
.kak .ref a {{ color: #444; text-decoration: none; }}
.kak .ref a::after {{ content: "p. " target-counter(attr(href), page); }}
a.pref {{ color: #444; text-decoration: none; }}
a.pref::after {{ content: "p. " target-counter(attr(href), page); }}
h2.kh {{ font-size: 16pt; color: {MAIN}; margin: 0 0 1mm; }}
.kak .ref a {{ color: #444; text-decoration: none; }}
.kak .ref a::after {{ content: "p. " target-counter(attr(href), page); }}
.wl {{ display: inline-block; border-bottom: 1pt solid #333; width: 40mm; }}

/* 図 */
.flow {{ margin: 1.5mm 0 2mm; }}
.flow .bx {{ border: 1pt solid #888; border-radius: 2pt; padding: 1mm 3mm; }}
.flow .bx.k {{ border: 2pt solid {MAIN}; font-weight: bold; }}
.flow .ar {{ text-align: center; color: {MAIN}; font-weight: bold; font-size: 13pt; line-height: 1.3; }}
.flow .ar .w {{ font-size: 10.5pt; color: #444; font-weight: normal; margin-left: 2mm; }}
table.tb {{ border-collapse: collapse; margin: 1.5mm 0 2mm; font-size: 12pt; width: 100%; }}
table.tb th, table.tb td {{ border: 0.8pt solid #888; padding: 1mm 2.5mm; vertical-align: top; line-height: 1.5; }}
table.tb th {{ background: {GRAY}; font-size: 11pt; text-align: left; }}
table.tb tr.k td {{ border: 2pt solid {MAIN}; font-weight: bold; }}
.vs {{ display: table; width: 100%; border-spacing: 2mm 0; margin: 1.5mm 0 2mm; }}
.vs > div {{ display: table-cell; width: 50%; border: 1pt solid #888; border-radius: 2pt; padding: 1.5mm 3mm; vertical-align: top; }}
.vs > div .h {{ font-weight: bold; color: {MAIN}; border-bottom: 0.6pt solid #bbb; margin-bottom: 1mm; }}
.masu {{ margin: 1.5mm 0 2mm; line-height: 1; }}
.masu span {{ display: inline-block; width: 7.5mm; height: 8.5mm; border: 0.8pt solid #888; margin: 0 -0.8pt -0.8pt 0;
  text-align: center; font-size: 13pt; line-height: 8.5mm; position: relative; }}
.masu span.on {{ border: 1.6pt solid {MAIN}; font-weight: bold; }}
.masu span i {{ position: absolute; top: -3.4mm; left: 0; width: 100%; font-size: 7.5pt; font-style: normal; color: #666; line-height: 1; }}
.masu .cap {{ display: block; font-size: 10.5pt; color: #444; margin-top: 1.5mm; line-height: 1.4; }}

/* 漢字 */
table.kj {{ border-collapse: collapse; width: 100%; margin: 1.5mm 0 2mm; }}
table.kj th, table.kj td {{ border: 0.8pt solid #888; padding: 1.2mm 2.5mm; vertical-align: top; line-height: 1.5; }}
table.kj th {{ background: {GRAY}; font-size: 11pt; text-align: left; }}
table.kj td.big {{ font-size: 17pt; font-weight: bold; white-space: nowrap; }}
table.kj tr.k td {{ border: 2pt solid {MAIN}; }}

/* 答え */
.ka {{ margin: 0 0 3.5mm; break-inside: avoid; }}
.ka .h {{ font-weight: bold; }}
.ka .a {{ color: {ACC}; font-weight: bold; }}
.ka .w {{ font-size: 11.5pt; color: #333; }}
"""

def mk(s):
    """記法を HTML に。"""
    if s is None: return ""
    s = re.sub(r"\[\[(.+?)\]\]", r'<span class="ev">\1</span>', s, flags=re.S)
    s = re.sub(r"\{\{(.+?)\}\}", r'<span class="ok">\1</span>', s, flags=re.S)
    s = re.sub(r"__(.+?)__", r'<span class="bs">\1</span>', s, flags=re.S)
    return s

# ---------- 図 ----------
def flow(*items):
    """縦の流れ図。item は文字列（箱）、('→', '理由') は矢印、'!文字列' は強調の箱。"""
    out = ['<div class="flow">']
    prev_box = False
    for it in items:
        if isinstance(it, tuple):
            out.append(f'<div class="ar">↓<span class="w">{mk(it[1])}</span></div>'); prev_box = False; continue
        if prev_box: out.append('<div class="ar">↓</div>')
        k = it.startswith("!")
        out.append(f'<div class="bx{" k" if k else ""}">{mk(it[1:] if k else it)}</div>'); prev_box = True
    out.append("</div>")
    return "".join(out)

def tb(head, rows, key=None):
    """表。key は強調する行の番号（0始まり）か、その集合。"""
    keys = set([key] if isinstance(key, int) else (key or []))
    h = "".join(f"<th>{mk(x)}</th>" for x in head)
    b = "".join(f'<tr{" class=\"k\"" if i in keys else ""}>' + "".join(f"<td>{mk(c)}</td>" for c in r) + "</tr>" for i, r in enumerate(rows))
    return f'<table class="tb"><tr>{h}</tr>{b}</table>'

def vs(lh, lt, rh, rt):
    return f'<div class="vs"><div><div class="h">{mk(lh)}</div>{mk(lt)}</div><div><div class="h">{mk(rh)}</div>{mk(rt)}</div></div>'

def masu(text, on=None, cap="", every=5):
    """字数を数えるマス。on は強調する文字の範囲 (start, end)（0始まり, end含まない）。5字ごとに番号。"""
    cells = []
    for i, ch in enumerate(text):
        o = on and on[0] <= i < on[1]
        n = (i - (on[0] if on else 0)) + 1
        lab = f"<i>{n}</i>" if (o and (n % every == 0 or n == 1)) else ""
        cells.append(f'<span class="{"on" if o else ""}">{lab}{ch}</span>')
    return f'<div class="masu">{"".join(cells)}<span class="cap" style="border:none;width:auto;height:auto">{mk(cap)}</span></div>'

# ---------- 小問 ----------
CIR = "①②③④⑤"
def shuffle_kaku(k, n):
    """確認問題の正解が①にかたよらないよう、選択肢の順番を入れかえる（問題文の最後に ①… が並ぶ形だけ）。"""
    import re
    if k.get("_done") or k["a"] not in CIR: return
    q = k["q"]; i = q.find("①")
    if i < 0: return
    tail = q[i:]
    parts = re.split(r"(?=[①-⑤])", tail)[1:]
    m = len(parts)
    if [p[0] for p in parts] != list(CIR[:m]) or m < 2: return
    a = CIR.index(k["a"])
    want = (n * 7 + 3) % m          # 番号ごとに決まった位置へ
    order = list(range(m)); order.remove(a)
    order.insert(want, a)            # order[新しい位置] = もとの番号
    newpos = {old: new for new, old in enumerate(order)}
    body = [parts[o][1:].rstrip() for o in order]
    sep = "　" if "<br>" not in tail else "　"
    k["q"] = q[:i] + sep.join(CIR[j] + body[j] for j in range(m))
    tr = {CIR[o]: CIR[newpos[o]] for o in range(m)}
    k["a"] = tr[k["a"]]
    k["why"] = "".join(tr.get(c, c) for c in k["why"])
    k["_done"] = True

class Q:
    def __init__(self, no, theme, kind, prob, choices_text=None, ask=None, where=None, think=None, fig=None,
                 check=None, ans=None, why=None, rule=None, kaku=None, newpage=False, body=None):
        self.__dict__.update(locals()); del self.__dict__["self"]

def ex(label, text, yaku=None):
    """本文の抜粋（灰色）。yaku は古文の現代語訳。"""
    y = f'<span class="yk">（訳）{mk(yaku)}</span>' if yaku else ""
    return f'<div class="ex"><span class="lb">{mk(label)}</span>{mk(text)}{y}</div>'

def render_q(q, kid, idx=0, split=False):
    o = [f'<div class="q{" newpage" if q.newpage else ""}{" split" if split else ""}"><div class="qpart"><span class="mkr">§Q{idx}§</span>']
    o.append(f'<h2>{q.no}　{mk(q.theme)}<span class="k">{q.kind}</span></h2>')
    # 問題
    p = f'<div class="prob"><div class="ins">{mk(q.prob)}</div>'
    if q.choices_text:
        p += "".join(f'<div class="ch">{mk(c)}</div>' for c in q.choices_text)
    p += "</div>"
    o.append(p)
    n = 0
    def sec(title, body):
        nonlocal n; n += 1
        return f'<div class="sec"><div class="h"><span class="n">{n}</span>{title}</div><div class="bd">{body}</div></div>'
    if q.ask: o.append(sec("何を聞かれている？", mk(q.ask)))
    if q.where:
        o.append(sec("本文のどこを見る？", "".join(w if w.startswith("<") else f"<p>{mk(w)}</p>" for w in q.where)))
    if split and not q.check and (q.think or q.fig):
        o.append(cont)
    if q.think or q.fig:
        b = ""
        if q.think:
            if len(q.think) == 1:
                b += f"<p>{mk(q.think[0])}</p>"
            else:
                b += "".join(f'<div class="st"><div class="n">{i}.</div><div class="b">{mk(t)}</div></div>' for i, t in enumerate(q.think, 1))
        if q.fig: b += q.fig
        o.append(sec("どう考える？", b))
    if q.body: o.append(q.body)
    cont = f'</div><div class="qpart"><div class="cont">{q.no}（つづき）</div>'
    if split and q.check:
        o.append(cont)
    if q.check:
        rows = "".join(f'<tr class="{"hit" if m.startswith("○") else ""}"><td class="no">{mk(no)}</td><td class="m">{m}</td><td>{mk(r)}</td></tr>' for no, m, r in q.check)
        o.append(sec("選択肢を確かめる", f'<table class="ch">{rows}</table>'))
    if q.ans:
        o.append(f'<div class="ans"><span class="k">正解</span><span class="v">{mk(q.ans)}</span>' + (f'<div class="why">{mk(q.why)}</div>' if q.why else "") + "</div>")
    ref = ""
    if q.kaku:
        kid[0] += 1; q.kaku["n"] = kid[0]; shuffle_kaku(q.kaku, kid[0])
        ref = f'<span class="small">　→ 確認問題 {kid[0]}（<a href="#kq{kid[0]}" class="pref"></a>）で練習</span>'
    if q.rule:
        o.append(f'<div class="rule"><div class="t">次の問題でも使える解き方{ref}</div>{mk(q.rule)}</div>')
    elif ref:
        o.append(f'<div style="text-align:right;margin-top:1.5mm">{ref}</div>')
    o.append("</div></div>")
    return "".join(o)

def build(meta, daimon, out_pdf, out_html, splits=()):
    title = f'正智深谷 {meta["year"]}年度 {meta["kai"]} 国語　くわしい解説'
    kid = [0]; qi = [0]
    body = []
    # 表紙
    toc = "".join(f'<tr><td>{d["id"]}　{d["title"]}</td><td class="pg"><a href="#d{i}"></a></td></tr>' for i, d in enumerate(daimon))
    toc += '<tr><td>確認問題の答え</td><td class="pg"><a href="#kans"></a></td></tr>'
    body.append(f'''<div class="cover"><h1>正智深谷高校 {meta["year"]}年度 {meta["kai"]}<br>国語 くわしい解説</h1>
<div class="sub">問題を解いたあとに読む解説です。先生がいなくても読めるように書いています。</div>
<h3>この解説の読み方</h3>
<ol>
<li>まず、自分の答えと <b>正解</b> をくらべる。</li>
<li>まちがえた問題は、<b>①何を聞かれている？ → ②本文のどこを見る？ → ③どう考える？</b> の順に読む。</li>
<li>選択問題は、<b>選択肢を確かめる</b> の表で、自分が選んだ番号がなぜ×なのかを確かめる。</li>
<li><b>次の問題でも使える解き方</b> を読んだら、大問の最後にある <b>確認問題</b> を解く（答えは最後のページ）。</li>
</ol>
<h3>記号の意味</h3>
<p class="legend"><span><span class="ev">太字＋下線</span>＝答えの根拠になる本文</span><span><span class="ok">赤い太字</span>＝正解</span><span>○＝合っている　×＝合っていない</span></p>
<p class="small">本文は、問題を解くのに必要なところだけをのせています（全文は問題用紙で確かめてください）。{meta.get("note","")}</p>
<h3>目次</h3><table class="toc">{toc}</table></div>''')
    for i, d in enumerate(daimon):
        s = f'<div class="pb" id="d{i}"></div><h1 class="dai">{d["id"]}　{d["title"]}</h1>'
        if d.get("ov"): s += f'<div class="ov">{d["ov"]}</div>'
        for q in d["qs"]:
            qi[0] += 1
            s += render_q(q, kid, qi[0], qi[0] in splits)
        ks = [q for q in d["qs"] if q.kaku]
        if ks:
            s += f'<div class="pb"></div><h2 class="kh">{d["id"]}の確認問題</h2><p class="small">この教材のために作った問題です（入試問題ではありません）。解説の「次の問題でも使える解き方」を使って解きましょう。答えは最後のページにあります。</p>'
            for q in ks:
                k = q.kaku
                s += (f'<div class="kak" id="kq{k["n"]}"><div class="t">確認問題 {k["n"]}<span class="s">（{q.no}「{mk(q.theme)}」の復習）</span></div>'
                      f'{mk(k["q"])}<div class="ref"><span style="float:left;font-size:12pt;color:#222">答え（　　　　　　　　　　　　）</span>答えの確認 → <a href="#ka{k["n"]}"></a></div></div>')
        body.append(s)
    # 確認問題の答え
    ka = ['<div class="pb" id="kans"></div><h1 class="dai">確認問題の答え</h1><p class="small">解いてから見ましょう。まちがえたら、その問題の解説の「次の問題でも使える解き方」を読み直します。</p>']
    for d in daimon:
        ka.append(f'<p style="font-weight:bold;color:{MAIN};margin-top:3mm">{d["id"]}　{d["title"]}</p>')
        for q in d["qs"]:
            if q.kaku:
                k = q.kaku
                ka.append(f'<div class="ka" id="ka{k["n"]}"><span class="h">確認問題 {k["n"]}</span>（{q.no}）　<span class="a">{mk(k["a"])}</span><br><span class="w">{mk(k["why"])}</span></div>')
    body.append("".join(ka))
    doc = f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>{title}</title><style>{css(title)}</style></head><body>{"".join(body)}</body></html>'
    open(out_html, "w", encoding="utf-8").write(doc)
    HTML(string=doc).write_pdf(out_pdf)
