# -*- coding: utf-8 -*-
"""2026 公立入試 英語（学力検査）くわしい解説 r6（版4の形＋つなぐ・○×・英作文の型）
HTML を作り、Chrome（playwright）で PDF にする。"""
import re, html, os
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = "file://" + os.path.join(HERE, "imgs") + "/"
esc = html.escape

# 問ごとの色（うすい色・こい色）
QC = {1: ("#FFF2A3", "#B89A00"), 2: ("#CFE4FF", "#1E6FD9"), 3: ("#D2F0D2", "#2E9E3E"), 4: ("#FFD6E0", "#D9365E"),
      5: ("#FFE0B8", "#E07B00"), 6: ("#E6D8FF", "#7B4DD6"), 7: ("#CDF1EE", "#0E9488"), 8: ("#EEE", "#777")}

CSS = r"""
* { box-sizing: border-box; }
html, body { margin:0; padding:0; }
body { font-family: "BIZ UDPGothic"; font-size: 10.5pt; line-height: 1.5; color: #222; }
.newpage { break-before: page; }
.dai { background:#1F4E79; color:#fff; font-weight:bold; font-size:12.5pt; padding:1.6mm 3.5mm; margin:0 0 2.2mm; border-radius:1.2mm; break-after:avoid; }
.dai .pt { float:right; font-weight:normal; font-size:10pt; margin-top:0.8mm; }
.cap { font-weight:bold; color:#1F4E79; margin-bottom:0.8mm; }
.r { color:#C00000; font-weight:bold; }
.g { color:#2E7D32; }
.b { color:#1F4E79; }
.small { font-size:8.5pt; }
.two { display:flex; gap:2.5mm; align-items:stretch; }
.two > * { flex:1; min-width:0; }

/* ---- この大問で聞かれること ---- */
.asklist { border:1.1pt solid #C07000; border-radius:1.5mm; padding:1.5mm 2.5mm 1.2mm; margin-bottom:2.2mm; background:#fffaf2; break-inside:avoid; }
.asklist .cap { color:#C07000; }
.asklist table { border-collapse:collapse; width:100%; }
.asklist td { padding:0.5mm 1.2mm; vertical-align:top; font-size:10pt; border-bottom:0.5pt dashed #e0c9a0; }
.asklist tr:last-child td { border-bottom:none; }
.asklist td.n { width:15mm; white-space:nowrap; }
.asklist td.w { width:52mm; color:#444; }
.qchip { display:inline-block; font-weight:bold; padding:0 1.8mm; border-radius:1mm; border:1pt solid; font-size:9.5pt; line-height:1.45; }

/* ---- 単語表 ---- */
.words { border:1pt solid #1F4E79; border-radius:1.5mm; padding:1.5mm 2.5mm 1.2mm; margin-bottom:2.2mm; break-inside:avoid; }
.words table { border-collapse:collapse; width:100%; }
.words td { padding:0.4mm 1.2mm; font-size:9.8pt; border-bottom:0.5pt solid #e3e8ef; vertical-align:top; }
.words td.e { font-weight:bold; width:33mm; }
.words td.k { color:#1F4E79; font-size:7.8pt; width:26mm; }
.words td.sp { width:4mm; border:none; }

/* ---- 本文 ---- */
.passage { border:1.2pt solid #2E7D32; border-radius:1.5mm; padding:1.6mm 2.5mm 1mm; margin-bottom:2.4mm; }
.passage .cap { color:#2E7D32; }
.passage .cap .how { font-weight:normal; color:#555; font-size:8.5pt; margin-left:3mm; }
.para { font-size:8.5pt; color:#2E7D32; font-weight:bold; margin:1.2mm 0 0.2mm; border-left:2pt solid #2E7D32; padding-left:1.5mm; line-height:1.3; }
.sl { line-height:1.2; margin:0.5mm 0 1.1mm; }
.ck { display:inline-block; vertical-align:top; margin:0 0.5mm 0.6mm 0; padding-right:1.2mm; border-right:0.6pt dashed #aaa; }
.ck:last-child { border-right:none; }
.ck .k { display:block; font-size:7.2pt; color:#1E6FD9; line-height:1.15; }
.ck .e { display:block; font-size:10.5pt; line-height:1.3; }
.ck .j { display:block; font-size:8.6pt; color:#444; line-height:1.25; margin-top:0.2mm; }
.spk { display:inline-block; background:#1F4E79; color:#fff; font-size:8pt; padding:0 1.4mm; border-radius:0.8mm; margin:0.6mm 1.2mm 0 0; vertical-align:top; line-height:1.5; }
.mk { border-radius:0.6mm; padding:0 0.6mm; box-decoration-break:clone; -webkit-box-decoration-break:clone; }
.tag { display:inline-block; font-style:normal; font-size:6.8pt; font-weight:bold; color:#fff; padding:0 1mm; border-radius:0.7mm; margin-right:0.6mm; vertical-align:0.5mm; line-height:1.4; }
.note2 { font-size:8.2pt; color:#555; margin-top:1mm; border-top:0.5pt dotted #aaa; padding-top:0.6mm; line-height:1.4; }
.en { font-size:9.8pt; line-height:1.45; }

/* ---- 問カード ---- */
.q { border:1pt solid #1F4E79; border-radius:1.6mm; margin:0 0 2.6mm; overflow:hidden; }
.q .qh { break-after:avoid; }
.grp { break-inside:avoid; }
.q .in > * { break-inside:avoid; }
.q .in > .lis, .q .in > .passage, .passage, .lis { break-inside:auto; }
.sl, .para, .hint { break-inside:avoid; }
.lis .cap, .passage .cap { break-after:avoid; }
table.ox { break-inside:auto; } table.ox tr { break-inside:avoid; }
.q .qh { display:flex; align-items:center; gap:2mm; background:#1F4E79; color:#fff; padding:0.9mm 2.5mm; font-weight:bold; font-size:11pt; }
.q .qh .nm { display:inline-block; padding:0 2mm; border-radius:1mm; font-size:10.5pt; color:#222; }
.q .qh .pt { margin-left:auto; font-weight:normal; font-size:9pt; }
.q .in { padding:1.6mm 2.5mm 1.8mm; }
.prob { background:#F5F5F5; border:0.8pt solid #bbb; border-radius:1mm; padding:1.2mm 2mm; font-size:9.8pt; margin-bottom:1.5mm; line-height:1.45; }
.prob .l { display:inline-block; background:#777; color:#fff; font-size:8pt; padding:0 1.5mm; border-radius:0.8mm; margin-right:1.5mm; vertical-align:0.3mm; }
.prob .ch { display:inline-block; margin-right:3mm; }
.ask { border-left:3pt solid #C07000; background:#fff4e5; padding:0.9mm 2mm; margin-bottom:1.5mm; font-size:10.2pt; }
.ask b.l { color:#C07000; margin-right:2mm; }
.link { border:1pt solid #999; border-radius:1.2mm; padding:1.2mm 2mm 1mm; margin-bottom:1.5mm; }
.link .cap { font-size:9.2pt; color:#555; margin-bottom:0.6mm; }
.link .row { display:flex; align-items:center; gap:1.5mm; margin:0.4mm 0; flex-wrap:wrap; }
.link .ar { font-weight:bold; color:#1F4E79; font-size:13pt; padding:0 0.5mm; }
.ph { display:inline-block; border:1.2pt solid; border-radius:1.2mm; padding:0.3mm 1.8mm 0.5mm; line-height:1.25; max-width:100%; }
.ph .lb { display:block; font-size:7.2pt; color:#666; letter-spacing:0.02em; }
.ph .e { display:block; font-size:10.5pt; font-weight:bold; }
.ph .j { display:block; font-size:8.4pt; color:#444; }
.bub { position:relative; border:1pt solid #1F4E79; border-radius:3mm; background:#f2f6fb; padding:0.9mm 2.2mm 0.9mm 7.5mm; margin:1.2mm 0 1.5mm; font-size:10pt; line-height:1.45; }
.bub::before { content:"💬"; position:absolute; left:2mm; top:0.8mm; font-size:10pt; }
.ans { border:1.4pt solid #C00000; border-radius:1.2mm; padding:1mm 2mm; margin:0 0 1.5mm; display:flex; align-items:center; gap:2.5mm; }
.ans .c { background:#C00000; color:#fff; font-size:9pt; padding:0 1.8mm; border-radius:0.8mm; font-weight:bold; flex:none; }
.ans .a { color:#C00000; font-weight:bold; font-size:12.5pt; line-height:1.35; }
.ans .a small { font-size:9pt; color:#555; font-weight:normal; margin-left:2mm; }
table.ox { border-collapse:collapse; width:100%; font-size:9.6pt; margin:0 0 1.2mm; }
table.ox th { background:#e8eef5; color:#1F4E79; font-weight:bold; padding:0.4mm 1.5mm; border:0.6pt solid #b9c6d6; text-align:left; font-size:8.8pt; }
table.ox td { border:0.6pt solid #b9c6d6; padding:0.5mm 1.5mm; vertical-align:middle; }
table.ox td.m { width:7mm; text-align:center; font-weight:bold; font-size:12pt; }
table.ox tr.o td { background:#fff3f3; }
table.ox tr.o td.m { color:#C00000; }
table.ox td.m.x { color:#555; }
table.ox td.sym { width:8mm; text-align:center; font-weight:bold; white-space:nowrap; }
.why { display:inline-block; font-size:8.2pt; padding:0 1.5mm; border-radius:0.8mm; font-weight:bold; margin-right:1.2mm; white-space:nowrap; line-height:1.5; }
.why.rev { background:#ffd9d9; color:#a00; }
.why.none { background:#e5e5e5; color:#555; }
.why.time { background:#e6d8ff; color:#5a2fb0; }
.why.who { background:#cfe4ff; color:#1E6FD9; }
.why.part { background:#ffe8c4; color:#a35a00; }
.why.ok { background:#d2f0d2; color:#1f7a2e; }
.ox .en { font-size:9.2pt; color:#333; }
.ox .ja { font-size:9.4pt; }
.miss { border-left:3pt solid #C07000; background:#fff8ee; padding:0.6mm 2mm; font-size:9.4pt; margin-top:0.6mm; }
.miss b { color:#C07000; margin-right:1.5mm; }

/* ---- 書く問題：作り方・型 ---- */
.steps { border:1pt solid #1F4E79; border-radius:1.2mm; padding:1.2mm 2mm 0.8mm; margin-bottom:1.5mm; }
.steps .cap { font-size:9.5pt; }
.st { display:flex; gap:2mm; align-items:flex-start; margin:0.5mm 0 1mm; }
.st .n { background:#1F4E79; color:#fff; font-size:8.5pt; padding:0 1.6mm; border-radius:0.8mm; flex:none; margin-top:0.6mm; line-height:1.5; }
.st .t { font-size:10pt; }
.chunks { margin-top:0.6mm; }
.chunk { display:inline-block; border-radius:1mm; padding:0.3mm 1.6mm; margin:0.4mm 0.8mm 0.4mm 0; border:1pt solid; font-size:10pt; text-align:center; vertical-align:top; line-height:1.3; background:#fff; }
.chunk small { display:block; font-size:7.8pt; color:#444; }
.chunk .no { display:block; font-size:7.5pt; font-weight:bold; }
.k1 { border-color:#1E6FD9; background:#eaf2ff; } .k2 { border-color:#2E9E3E; background:#edf8ed; }
.k3 { border-color:#E07B00; background:#fff3e3; } .k4 { border-color:#C00000; background:#fdecec; }
.k0 { border-color:#999; background:#f5f5f5; }
.chunk.k4 .e { color:#C00000; font-weight:bold; }
.kata { border:1.2pt solid #7B4DD6; background:#f6f1ff; border-radius:1.2mm; padding:1.2mm 2mm 1mm; margin-bottom:1.5mm; }
.kata .cap { color:#7B4DD6; font-size:9.5pt; }
.kata .frame { font-size:11pt; font-weight:bold; margin:0.4mm 0; }
.kata .frame .bl { display:inline-block; border-bottom:1.2pt solid #7B4DD6; min-width:16mm; color:#7B4DD6; font-weight:normal; font-size:9pt; padding:0 1mm; text-align:center; }
.kata .ex { font-size:9.6pt; margin:0.3mm 0 0.3mm 2mm; }
.kata .ex .j { color:#555; font-size:8.4pt; }
.touan { border:1.2pt solid #C00000; border-radius:1.2mm; margin-bottom:1.5mm; }
.touan .h { background:#C00000; color:#fff; font-weight:bold; font-size:9.3pt; padding:0.4mm 2mm; }
.touan .bd { padding:1mm 2.2mm; font-size:10.5pt; line-height:1.55; }
.fill { color:#C00000; font-weight:bold; border-bottom:1pt solid #C00000; padding:0 1mm; }
.wc { font-size:8.5pt; color:#2E7D32; }
.gen { font-size:9.6pt; }
.gen td { padding:0.3mm 1.5mm; vertical-align:top; border-bottom:0.5pt solid #ddd; }
.gen td.no { color:#a00; }
.gen td.yes { color:#1f7a2e; font-weight:bold; }
.pic { display:block; margin:0.8mm auto; }
.lis { border:1pt solid #888; border-radius:1.2mm; padding:1.2mm 2mm 0.6mm; margin-bottom:1.5mm; background:#fcfcfc; }
.lis .cap { color:#555; font-size:9.3pt; }
.pre { border:1pt dashed #1E6FD9; background:#f3f8ff; border-radius:1.2mm; padding:0.9mm 2mm; margin-bottom:1.5mm; font-size:10pt; }
.pre b { color:#1E6FD9; margin-right:1.5mm; }
.hint { font-size:8.6pt; color:#C07000; margin:-0.6mm 0 0.8mm 0.5mm; }
.lead { font-size:10pt; border:1pt solid #1F4E79; border-radius:1.5mm; padding:1.5mm 2.5mm; margin-bottom:2.4mm; background:#fff; }
.lead b { color:#1F4E79; }
.lead .ex { display:inline-block; margin:0.3mm 1.5mm 0.3mm 0; }
.cover h1 { font-size:17pt; color:#1F4E79; margin:0 0 1mm; }
.cover .sub { font-size:10pt; color:#555; margin-bottom:2.5mm; }
.flow { display:flex; align-items:center; gap:1.2mm; flex-wrap:wrap; font-size:9.8pt; margin:0.6mm 0; }
.flow .bx { border:1pt solid #1F4E79; border-radius:1mm; padding:0.3mm 1.8mm; background:#fff; }
.flow .ar { color:#1F4E79; font-weight:bold; }
"""

def qc(n):
    return QC[(int(n) - 1) % 8 + 1]

def mk(s):
    """[[n:...]] → 問n の色のマーカー＋タグ、[[...]] → 黄色、{{...}} → 赤太字、##...## → 太字"""
    def f(m):
        n = int(m.group(1)); lo, hi = qc(n)
        return f'<span class="mk" style="background:{lo}"><i class="tag" style="background:{hi}">({n})</i>{m.group(2)}</span>'
    s = re.sub(r"\[\[(\d+):(.+?)\]\]", f, s)
    s = re.sub(r"\[\[(.+?)\]\]", r'<span class="mk" style="background:#FFF2A3">\1</span>', s)
    s = re.sub(r"\{\{(.+?)\}\}", r'<span class="r">\1</span>', s)
    s = re.sub(r"##(.+?)##", r'<b>\1</b>', s)
    return s

def mkt(s, label="問"):
    return mk(s)

def chip(n, text=None):
    lo, hi = qc(n)
    return f'<span class="qchip" style="background:{lo};border-color:{hi};color:#222">{text or f"({n})"}</span>'

def sl(en, ja, kana=None, spk=None, label="問"):
    """スラッシュ区切り。en・ja（・kana）を ' / ' で同じ数に分ける。マーカーは [[n:...]] を部分ごとに閉じ直す"""
    def fix(parts):
        out, open_ = [], None
        for p in parts:
            if open_: p = f"[[{open_}:" + p if open_ != "y" else "[[" + p
            m = re.findall(r"\[\[(\d+):", p); plain = p.count("[[") - len(m)
            opened = p.count("[[") > p.count("]]")
            if opened:
                p = p + "]]"
                open_ = (m[-1] if m else "y")
            else:
                open_ = None
            out.append(p)
        return out
    es = fix([x.strip() for x in en.split(" / ")])
    js = [x.strip() for x in ja.split(" / ")]
    ks = [x.strip() for x in kana.split(" / ")] if kana else [""] * len(es)
    if not (len(es) == len(js) == len(ks)):
        print("SL-MISMATCH", len(es), len(js), "|", en[:70], "|", ja[:40])
        n = max(len(es), len(js)); es += [""] * (n - len(es)); js += [""] * (n - len(js)); ks = [""] * n
    o = '<div class="sl">'
    if spk:
        o += f'<span class="spk">{spk}</span>'
    for e, j, k in zip(es, js, ks):
        kk = f'<span class="k">{k}</span>' if kana else ""
        o += f'<span class="ck">{kk}<span class="e">{mkt(e, label)}</span><span class="j">{mk(j)}</span></span>'
    return o + "</div>"

def para(t):
    return f'<div class="para">{t}</div>'

def asklist(rows):
    """[(問番号n, 聞かれること, さがすもの[, チップの文字])]"""
    b = ""
    for r in rows:
        n, w, s = r[0], r[1], r[2]
        b += f'<tr><td class="n">{chip(n, r[3] if len(r) > 3 else None)}</td><td>{mk(w)}</td><td class="w">{mk(s)}</td></tr>'
    return (f'<div class="asklist"><div class="cap">この大問で聞かれること　<span class="small" style="font-weight:normal;color:#555">'
            f'先に読んでおくと、本文のどこをさがせばよいかがわかります。本文の色が、問の色です。</span></div><table>{b}</table></div>')

def words(ws, title="この大問の単語"):
    """[(英語, カナ, 意味)] を2列に"""
    half = (len(ws) + 1) // 2
    L, R = ws[:half], ws[half:]
    b = ""
    for i in range(half):
        l = L[i]; r = R[i] if i < len(R) else ("", "", "")
        b += (f'<tr><td class="e">{mk(l[0])}</td><td class="k">{l[1]}</td><td>{mk(l[2])}</td><td class="sp"></td>'
              f'<td class="e">{mk(r[0])}</td><td class="k">{r[1]}</td><td>{mk(r[2])}</td></tr>')
    return f'<div class="words"><div class="cap">{title}</div><table>{b}</table></div>'

def passage(title, body, how="英文はスラッシュ（／）で区切り、下に訳。色のついたところが答えの根拠（問の色と同じ）。"):
    return f'<div class="passage"><div class="cap">{title}<span class="how">{how}</span></div>{body}</div>'

def ph(e, j, n, lb=""):
    lo, hi = qc(n)
    l = f'<span class="lb">{lb}</span>' if lb else ""
    return f'<span class="ph" style="background:{lo};border-color:{hi}">{l}<span class="e">{mk(e)}</span><span class="j">{mk(j)}</span></span>'

def link(n, rows, cap="問題の言葉 と 本文の言葉 をつなぐ"):
    """rows: [(問題の言葉, 訳, 本文の言葉, 訳)] または [(左, 訳, 右, 訳, 矢印の文字)]"""
    o = f'<div class="link"><div class="cap">{cap}</div>'
    for r in rows:
        a = r[4] if len(r) > 4 else "＝"
        lb1 = r[5] if len(r) > 5 else "問題の言葉"; lb2 = r[6] if len(r) > 6 else "本文の言葉"
        o += f'<div class="row">{ph(r[0], r[1], n, lb1)}<span class="ar">{a}</span>{ph(r[2], r[3], n, lb2)}</div>'
    return o + "</div>"

def bub(t):
    return f'<div class="bub">{mk(t)}</div>'

def ans(a, note=""):
    nn = f"<small>{mk(note)}</small>" if note else ""
    return f'<div class="ans"><span class="c">答え</span><span class="a">{mk(a)}{nn}</span></div>'

WHY = {"逆": ("rev", "本文と逆"), "ない": ("none", "本文にない"), "時": ("time", "時がちがう"), "人": ("who", "人がちがう"),
       "一部": ("part", "一部だけ合う"), "話": ("none", "話に出ない"), "○": ("ok", "本文と同じ"),
       "合う": ("ok", "形も意味も合う"), "同じ音": ("ok", "同じ音"), "音がちがう": ("none", "音がちがう"), "会話": ("ok", "会話がつながる"),
       "形が合わない": ("rev", "形が合わない"), "意味が合わない": ("part", "意味が合わない"), "話に合わない": ("none", "話がつながらない"),
       "全体": ("ok", "全体の内容"), "順": ("ok", "順番が合う")}

def ox(rows, head=("", "選択肢の意味", "", "×の理由 ／ 本文のどこ")):
    """rows: [(記号, 訳（英語も可）, '○'|'×', 理由タグ, 根拠)]"""
    b = ""
    for r in rows:
        sym, t, m, why, ev = r[:5]
        hl = r[5] if len(r) > 5 else (m == "○")
        cls, lab = WHY.get(why, ("none", why))
        tr = ' class="o"' if hl else ""
        mc = "m" if m == "○" else "m x"
        b += (f'<tr{tr}><td class="sym">{sym}</td><td class="ja">{mk(t)}</td><td class="{mc}">{m}</td>'
              f'<td><span class="why {cls}">{lab}</span><span class="en">{mk(ev)}</span></td></tr>')
    h = "".join(f"<th>{x}</th>" for x in head)
    return f'<table class="ox"><tr>{h}</tr>{b}</table>'

def miss(t):
    return f'<div class="miss"><b>まちがえやすい！</b>{mk(t)}</div>'

def chunks(parts):
    """[(英語, 意味, 色0-4)]  色: 1青 2緑 3橙 4赤（答え） 0灰"""
    o = '<div class="chunks">'
    for e, j, c in parts:
        o += f'<span class="chunk k{c}"><span class="e">{mk(e)}</span>' + (f'<small>{mk(j)}</small>' if j else "") + '</span>'
    return o + "</div>"

def steps(items, cap="答えの作り方"):
    """[(文, 図html or None)]"""
    o = f'<div class="steps"><div class="cap">{cap}</div>'
    for i, it in enumerate(items, 1):
        t, fig = (it if isinstance(it, tuple) else (it, None))
        o += f'<div class="st"><span class="n">{i}</span><div class="t">{mk(t)}{fig or ""}</div></div>'
    return o + "</div>"

def kata(frames, exs=(), cap="この形で書ける（型）", note=""):
    """frames: [文字列（___ が空らん）], exs: [(英文, 訳)]"""
    o = f'<div class="kata"><div class="cap">{cap}</div>'
    for fr in frames:
        fr = re.sub(r"___(.*?)___", r'<span class="bl">\1</span>', fr)
        o += f'<div class="frame">{fr}</div>'
    if exs:
        o += '<div class="ex" style="color:#7B4DD6;font-weight:bold;margin-top:0.6mm">そのまま使える文</div>'
        for e, j in exs:
            o += f'<div class="ex">{mk(e)}　<span class="j">{mk(j)}</span></div>'
    if note:
        o += f'<div class="ex small" style="color:#555;margin-top:0.5mm">{mk(note)}</div>'
    return o + "</div>"

def touan(h, body):
    return f'<div class="touan"><div class="h">{h}</div><div class="bd">{mk(body)}</div></div>'

def gen(rows, cap="減点されやすいミス"):
    b = "".join(f'<tr><td class="no">× {mk(a)}</td><td class="yes">○ {mk(b2)}</td><td style="color:#555">{mk(c)}</td></tr>' for a, b2, c in rows)
    return f'<div class="steps" style="border-color:#C07000"><div class="cap" style="color:#C07000">{cap}</div><table class="gen">{b}</table></div>'

def pic(name, w="80mm"):
    return f'<img class="pic" src="{IMG}{name}" style="width:{w}">'

def pre(t):
    return f'<div class="pre"><b>放送の前に</b>{mk(t)}</div>'

def lis(title, body):
    return f'<div class="lis"><div class="cap">{title}</div>{body}</div>'

def hint(t):
    return f'<div class="hint">{mk(t)}</div>'

def prob(t):
    return f'<div class="prob"><span class="l">問題</span>{mk(t)}</div>'

def askline(t):
    return f'<div class="ask"><b class="l">聞かれていること</b>{mk(t)}</div>'

def qcard(n, no, pt, ttl, body, color=None):
    lo, hi = qc(color or n)
    return (f'<div class="q"><div class="qh"><span class="nm" style="background:{lo}">{no}</span><span>{ttl}</span><span class="pt">{pt}</span></div>'
            f'<div class="in">{body}</div></div>')

def daihead(n, title, pt, first=False):
    return f'<div class="dai{"" if first else " newpage"}">大問{n}　{title}<span class="pt">{pt}</span></div>'

FONTDIR = os.environ.get("BIZFONT", "/home/claude/fnt/biz")
def page(body):
    fl = "".join(f'<link rel="stylesheet" href="file://{FONTDIR}/{w}.css">' for w in ("400", "700")) if os.path.isdir(FONTDIR) else ""
    return f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8">{fl}<style>{CSS}</style></head><body>{body}</body></html>'

def grp(*parts):
    return '<div class="grp">' + "".join(parts) + '</div>'
