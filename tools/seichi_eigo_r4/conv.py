# -*- coding: utf-8 -*-
"""正智深谷 英語 くわしい解説を、再設計プロンプトの形（1列・2色・1問1ページ内・確認問題は巻末に答え）で作り直す。
データは ../seichi/e年_回.py（問題・正解・手順・図・練習）をそのまま使い、定型文（使う型・最初の一手）は入れない。
使い方: python3 conv.py e2026_1   → out/seichi-2026-1-eigo-r4-kaisetsu.pdf
"""
import sys, os, re, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "seichi"))
sys.path.insert(0, HERE)
import seigen
from parts import CSS as BASECSS, MAIN, ACC

def strip(s):
    return re.sub(r"\[\[(.+?)\]\]", r"\1", re.sub(r"\{\{(.+?)\}\}", r"\1", s))

_SPK = {"v": ""}
def my_sl(en, ja, spk=None):
    es = [x.strip() for x in en.split(" / ")]
    js = [x.strip() for x in ja.split(" / ")]
    e = " / ".join(strip(x) for x in es)
    j = " / ".join(re.sub(r"\{\{(.+?)\}\}", "（空所）", x).replace("[[", "").replace("]]", "") for x in js)
    sp = f'<b>{spk}:</b> ' if spk else ""
    return f'<div class="ln"><div class="no">文#</div><div class="tx"><div class="e">{sp}{e}</div><div class="j">{j}</div></div></div>'
seigen.sl = my_sl

EXTRA = f"""
.mk {{ font-weight: bold; text-decoration: underline; text-decoration-thickness: 1pt; text-underline-offset: 2pt; }}
.r {{ color: {ACC}; font-weight: bold; }}
.figw {{ margin: 1mm 0 2mm 9mm; font-size: 12pt; }}
.figw .small, .small {{ font-size: 10.5pt; color: #444; }}
table.t {{ border-collapse: collapse; margin: 1mm 0 1.5mm; font-size: 11.5pt; }}
table.t th {{ background: #EEF3F8; color: #222; font-size: 10.5pt; border: 0.8pt solid #888; padding: 0.8mm 2mm; text-align: left; }}
table.t td {{ border: 0.8pt solid #888; padding: 0.8mm 2mm; vertical-align: top; }}
table.t td.o {{ color: {ACC}; font-weight: bold; text-align: center; }}
table.t td.x {{ text-align: center; }}
.card {{ display: inline-block; border: 1pt solid #888; border-radius: 2pt; padding: 0.5mm 2mm; margin: 0.6mm 0.4mm; font-size: 13.5pt; }}
.card.on {{ border: 2pt solid {MAIN}; font-weight: bold; }}
.arrow {{ color: {MAIN}; font-weight: bold; margin: 0 1mm; }}
.bub {{ border-left: 3pt solid #bbb; padding: 0.3mm 0 0.3mm 2.5mm; margin: 1mm 0; font-size: 11pt; }}
.box3 {{ display: block; }}
.box3 > div {{ display: block; border: 0.8pt solid #999; border-radius: 2pt; padding: 0.8mm 2.5mm; margin: 0 0 1mm; font-size: 12pt; }}
.box3 > div b {{ color: {MAIN}; margin-right: 2mm; }}
.intro {{ margin: 0 0 4mm; break-inside: avoid; }}
.intro .cap {{ font-weight: bold; color: {MAIN}; font-size: 13.5pt; margin-bottom: 1mm; }}
.passage {{ margin: 0 0 4mm; }}
.passage > .cap {{ font-size: 14pt; font-weight: bold; color: {MAIN}; margin: 2mm 0 2mm; }}
.passage .ln .e b {{ color: #333; }}
.ask {{ font-size: 12pt; margin: 1.5mm 0 0; padding-top: 1.5mm; border-top: 0.6pt dashed #aaa; }}
.ask b {{ margin-right: 2mm; }}
.made {{ display: none; }}
"""

def mk(s):
    return seigen.mk(s)

KAK = []

D = "①②③④⑤⑥"
def shuffle_choice(q, a, exp, n):
    """確認問題の正解が①にかたよらないよう、選択肢の並びを入れかえる（中身は変えない）"""
    if not a or a[0] not in D or any(c in (exp or "") for c in D):
        return q, a
    if any(q.count(D[j]) > 1 for j in range(6)):
        return q, a
    i0 = q.find("①")
    if i0 < 0:
        return q, a
    if "番目" in q or (i0 > 0 and q[i0-1] in "(（"):
        return q, a   # 並べかえは元の並びのまま（入れかえると正しい語順になることがある）
    end = len(q)
    seg = q[i0:end]
    parts = re.split("([①-⑥])", seg)[1:]
    labs, opts = parts[0::2], parts[1::2]
    k = len(opts)
    if k < 2 or "".join(labs) != D[:k]:
        return q, a
    ci = D.index(a[0])
    if ci >= k: return q, a
    t = (n * 5 + 1) % k
    if t == ci: return q, a
    # 最後の選択肢の後ろの文字（？や空白）を保つ
    tail = opts[-1][len(opts[-1].rstrip()):]
    core = [o.rstrip() if j == k-1 else o for j, o in enumerate(opts)]
    seps = [o[len(o.rstrip()):] for o in core[:-1]]
    body = [o.rstrip() for o in core]
    order = [j for j in range(k) if j != ci]
    order.insert(t, ci)
    nb = [body[j] for j in order]
    newseg = "".join(D[j] + nb[j] + (seps[j] if j < k-1 else "") for j in range(k)) + tail
    return q[:i0] + newseg + q[end:], D[t] + a[1:]
def q_html(d, q):
    steps = "".join(f'<div class="st"><div class="n"><span>{i+1}</span></div><div class="b">{mk(s)}</div></div>' for i, s in enumerate(q.get("steps", [])))
    fig = f'<div class="figw">{q["fig"]}</div>' if q.get("fig") else ""
    terms = q.get("terms", [])[:2]
    ob = ('<div class="oboe"><div class="t">覚えること</div>' + "".join(f'<div class="it">{mk(t)}</div>' for t in terms) + "</div>") if terms else ""
    miss = q.get("miss", [])[:2]
    ms = ('<div class="miss"><span class="t">よくある間違い　</span>' + "<br>".join(mk(m) for m in miss) + "</div>") if miss else ""
    kk = ""
    p = q.get("prac")
    if p:
        n = len(KAK) + 1
        pq, pa = shuffle_choice(p["q"], p["a"], p.get("exp", ""), n)
        p = dict(p, q=pq, a=pa)
        KAK.append((n, p["q"], p["a"], p.get("exp", "")))
        kk = (f'<div class="kak"><div class="t">確認問題 {n}<span class="s">入試問題ではありません。同じ知識で解けるか試そう</span></div>'
              f'<div>{strip(p["q"])}</div><div class="ref"><a href="#ka{n}">答え → </a></div></div>')
    no = q["no"] if q["no"].startswith("(") else f'({q["no"]})'
    return (f'<div class="q"><h2>{d["id"]} {no}<span class="theme">{strip(q["ttl"])}</span></h2>'
            f'<div class="prob"><div class="ch">{strip(q["prob"])}</div><div class="ask"><b>答えること</b>{strip(q["ask"])}</div></div>'
            f'<div class="lab">解き方</div>{steps}{fig}'
            f'<div class="ans"><span class="k">正解</span><span class="v">{mk(q["ans"])}</span></div>{ob}{ms}{kk}</div>')

def renum(passage):
    c = [0]
    def f(m):
        c[0] += 1
        return f'<div class="no">文{c[0]}</div>'
    return re.sub(r'<div class="no">文#</div>', f, passage)

def build(modname):
    mod = importlib.import_module(modname)
    M = mod.META
    y = M["year"]; k = 1 if "第1回" in M["kai"] else 2
    title = f'正智深谷高校 {y}年度 {M["kai"]}<br>英語 くわしい解説'
    nq = sum(len(d["qs"]) for d in mod.DAIMON)
    body = [f'''<div class="cover"><h1>{title}</h1><div class="sub">全{len(mod.DAIMON)}大問・{nq}問の解き方と、確認問題</div>
<h3>この解説の使い方</h3><ol>
<li>まず問題を自分で解く（答えは書きこんでおく）。</li>
<li>1問ずつ「解き方」を①から順に読む。<b>正解を見る前に</b>、どこを見ればよかったかを確かめる。</li>
<li>まちがえた問題は「よくある間違い」を読み、自分のまちがいの原因を見つける。</li>
<li>「覚えること」（1問に1〜2個）をノートに書く。</li>
<li>「確認問題」（入試問題ではない練習）を解き、最後のページで答え合わせをする。</li></ol>
<p class="small" style="margin-top:2mm">※ 正解は教室で問題と照らし合わせて確かめたものです（学校からの正式な解答は公表されていません）。長文の本文は、設問に関係する部分を中心にのせています。<br>{seigen.COPY_NOTE}</p>
<h3>もくじ</h3><table class="toc">''' + "".join(
        f'<tr><td>{d["id"]}　{d["title"]}　{len(d["qs"])}問</td><td class="pg"><a href="#d{i}"></a></td></tr>' for i, d in enumerate(mod.DAIMON))
        + '<tr><td>確認問題の答え</td><td class="pg"><a href="#key"></a></td></tr></table></div>']
    for i, d in enumerate(mod.DAIMON):
        body.append(f'<h1 class="dai pb" id="d{i}">{d["id"]}　{d["title"]}</h1>')
        if d.get("intro"):
            body.append(d["intro"])
        if d.get("passage"):
            body.append(renum(d["passage"]))
        for q in d["qs"]:
            body.append(q_html(d, q))
    body.append('<h1 class="dai pb" id="key">確認問題の答え</h1>')
    for n, q, a, exp in KAK:
        body.append(f'<div class="ka" id="ka{n}"><span class="h">確認問題 {n}</span>　<span class="a">{mk(a)}</span><br><span style="font-size:11.5pt">{mk(exp)}</span></div>')
    css = BASECSS.replace("東京成徳大深谷 2026年度 英語　くわしい解説", f"正智深谷 {y}年度 {M['kai']} 英語　くわしい解説") + EXTRA
    html = f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>正智深谷 {y}年度 {M["kai"]} 英語 くわしい解説</title><style>{css}</style></head><body>' + "".join(body) + "</body></html>"
    out = os.path.join(HERE, "out"); os.makedirs(out, exist_ok=True)
    base = f"seichi-{y}-{k}-eigo-r4-kaisetsu"
    open(os.path.join(out, base + ".html"), "w", encoding="utf-8").write(html)
    from weasyprint import HTML
    doc = HTML(string=html, base_url=out).render()
    doc.write_pdf(os.path.join(out, base + ".pdf"))
    print(base, "pages", len(doc.pages), "q", nq, "kak", len(KAK))

if __name__ == "__main__":
    build(sys.argv[1])
