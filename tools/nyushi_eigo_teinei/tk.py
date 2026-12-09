# -*- coding: utf-8 -*-
"""公立入試 英語「とてもていねいな解説」の部品（2026-12-09 ひろの依頼）

ねらい：英語が10点の生徒が「全部読めなくても、どこを見れば点になるか」がわかり、1人で解けるようにする。
数学のとてもていねいな解説と同じ流れ：
  問題 → この問題でやること → 使う道具（目じるしの言葉・文の形） → 最初の一手 → ステップ（1つずつ） → 答え（答案の書き方） → ここで間違える
英語に合わせたところ：
  ・本文は全部訳さない。答えに必要な1〜2文だけを、1語（ひとかたまり）ずつ下に意味をつけて見せる（wg）。
  ・「本文のどこを見るか」を段落の地図で見せる（pmap）。
  ・書く問題は、語数のマスに1語ずつ入れる形で見せる（boxes）。
  ・大問の最初に「何の話か（日本語3行）」と「とりやすい問題」をのせる（daimon）。
"""
import re
import os
import html as _h

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = "file://" + os.path.join(HERE, "..", "nyushi_eigo_r6", "imgs") + "/"
esc = _h.escape

CSS = r"""
* { box-sizing: border-box; }
html, body { margin:0; padding:0; }
body { font-family: "BIZ UDPGothic"; font-size: 12pt; line-height: 1.6; color: #222; }
p { margin: 0.8mm 0; }
.np { break-before: page; }
.dbar { background:#1F4E79; color:#fff; font-weight:bold; font-size:13pt; padding:1.4mm 3.5mm; border-radius:1mm; margin-bottom:2.5mm; }
.qhead { display:flex; align-items:center; gap:3mm; border-bottom:2.2pt solid #C00000; padding-bottom:1mm; margin-bottom:2.5mm; break-after:avoid; }
.qhead .no { background:#C00000; color:#fff; font-weight:bold; font-size:14pt; padding:0.6mm 3mm; border-radius:1mm; white-space:nowrap; }
.qhead .tt { font-weight:bold; font-size:14pt; color:#1F4E79; }
.qhead .pt { margin-left:auto; font-size:10.5pt; color:#555; white-space:nowrap; }
.mondai { background:#F3F3F3; border:1pt solid #bbb; border-radius:1.5mm; padding:1.8mm 3mm; margin-bottom:2.5mm; font-size:11pt; line-height:1.55; }
.mondai .l { display:inline-block; background:#666; color:#fff; font-size:9pt; padding:0 2mm; border-radius:0.8mm; margin-right:2mm; }
.mondai .ja { color:#1F4E79; font-size:10pt; }
.en { font-family: "BIZ UDPGothic"; }
.box { border:1.5pt solid; border-radius:1.5mm; margin-bottom:2mm; overflow:hidden; break-inside:avoid; }
.box > .h { color:#fff; font-weight:bold; font-size:11.5pt; padding:0.6mm 3mm; }
.box > .b { padding:1.4mm 3.5mm; }
.yaru { border-color:#2E7D32; } .yaru > .h { background:#2E7D32; } .yaru > .b { font-size:13pt; }
.dougu { border-color:#7B1FA2; } .dougu > .h { background:#F3E5F5; color:#7B1FA2; } .dougu > .h .tg { background:#7B1FA2; color:#fff; font-size:9pt; padding:0 1.8mm; border-radius:0.8mm; margin-right:2mm; }
.first { border:none; border-left:3pt solid #E07B00; background:#FFF4E5; border-radius:0 1.5mm 1.5mm 0; }
.first > .h { color:#E07B00; background:none; padding-bottom:0; }
.first b.k { color:#222; }
.step { border:1.5pt solid #1F4E79; border-radius:2mm; margin-bottom:2mm; break-inside:avoid; }
.step > .h { background:#EAF1F8; font-weight:bold; font-size:12.5pt; color:#1F4E79; padding:0.8mm 3mm; display:flex; align-items:center; gap:2.5mm; border-radius:2mm 2mm 0 0; }
.step > .h .n { display:inline-flex; width:7mm; height:7mm; border-radius:50%; background:#1F4E79; color:#fff; align-items:center; justify-content:center; font-size:12pt; flex:none; }
.step > .b { padding:1.4mm 3.5mm; }
.kotae { border:2pt solid #C00000; border-radius:2mm; margin-bottom:2.5mm; break-inside:avoid; overflow:hidden; }
.kotae .kh { background:#C00000; color:#fff; font-weight:bold; padding:0.5mm 3mm; font-size:11.5pt; }
.kotae .kb { padding:1.5mm 3.5mm; display:flow-root; }
.kotae .kv { color:#C00000; font-weight:bold; font-size:17pt; }
.kotae .kv small { font-size:10.5pt; color:#555; font-weight:normal; margin-left:3mm; }
.toan { border:1.5px dashed #C00000; border-radius:2mm; padding:1mm 3mm; margin:1.5mm 0 0.5mm; }
.toan .th { color:#C00000; font-weight:bold; font-size:10.5pt; }
.toan p { font-size:12.5pt; line-height:1.75; margin:0.3mm 0; }
.machi { border:1.5pt solid #E07B00; border-radius:2mm; padding:1.2mm 3.5mm; background:#FFFAF2; break-inside:avoid; margin-bottom:2mm; }
.machi .h { color:#E07B00; font-weight:bold; font-size:11.5pt; }
.machi p { font-size:11.5pt; margin:0.6mm 0; }
.r { color:#C00000; font-weight:bold; }
.b2 { color:#1F4E79; font-weight:bold; }
.g2 { color:#2E7D32; font-weight:bold; }
.hl { background:#FFF176; border-radius:0.6mm; padding:0 0.6mm; }
.small { font-size:10pt; color:#555; }
.arrow { color:#1F4E79; font-weight:bold; font-size:14pt; padding:0 1.5mm; }

/* 1語（ひとかたまり）ずつ意味をつけた英文 */
.wg { margin:1mm 0 1.5mm; line-height:1.2; }
.wg .spk { display:inline-block; vertical-align:top; background:#1F4E79; color:#fff; font-size:9pt; padding:0.3mm 1.5mm; border-radius:0.8mm; margin:1.2mm 1.5mm 0 0; }
.wg .c { display:inline-block; vertical-align:top; text-align:center; margin:0 0.8mm 1.2mm 0; padding:0.4mm 1.2mm 0.6mm; border-bottom:1.6pt solid #b9c6d6; }
.wg .c .k { display:block; font-size:8pt; color:#1E6FD9; }
.wg .c .e { display:block; font-size:14pt; font-weight:bold; }
.wg .c .j { display:block; font-size:9.5pt; color:#444; margin-top:0.4mm; }
.wg .c.y { background:#FFF59D; border-bottom-color:#E0B000; border-radius:1mm 1mm 0 0; }
.wg .c.a { background:#FDE2E2; border-bottom-color:#C00000; border-radius:1mm 1mm 0 0; }
.wg .c.a .e { color:#C00000; }
.wg .c.s { background:#E3F2FD; border-bottom-color:#1E6FD9; border-radius:1mm 1mm 0 0; }
.wg .c.s .e { color:#1E6FD9; }
.wg .c.g { color:#999; } .wg .c.g .e { color:#999; font-weight:normal; }
.wg .yaku { font-size:11pt; color:#1F4E79; margin:0.2mm 0 0 1mm; }
.wg .yaku::before { content:"訳　"; font-size:9pt; background:#1F4E79; color:#fff; padding:0 1.2mm; border-radius:0.6mm; margin-right:1mm; }

/* 本文の地図 */
.pmap { display:flex; flex-direction:column; gap:1mm; margin:1mm 0 1.5mm; }
.pmap .pr { display:flex; align-items:center; gap:2mm; border:1pt solid #bbb; border-radius:1.2mm; padding:0.3mm 2.5mm; font-size:10pt; line-height:1.4; color:#777; background:#fafafa; }
.pmap .pr .pl { font-weight:bold; color:#888; white-space:nowrap; font-size:9.5pt; }
.pmap .pr.on { border:2pt solid #C00000; background:#FFF8E1; color:#222; }
.pmap .pr.on .pl { color:#C00000; }
.pmap .pr .here { margin-left:auto; background:#C00000; color:#fff; font-weight:bold; font-size:9.5pt; padding:0 2mm; border-radius:0.8mm; white-space:nowrap; }

/* 書く問題：語数のマス */
.boxes { display:flex; flex-wrap:wrap; align-items:flex-end; gap:1.2mm; margin:1.5mm 0; }
.boxes .w { text-align:center; }
.boxes .w .n { display:block; font-size:8.5pt; color:#1E6FD9; font-weight:bold; }
.boxes .w .t { display:block; border:1.6pt solid #1E6FD9; border-radius:1mm; padding:0.6mm 2.2mm; font-size:14pt; font-weight:bold; min-width:12mm; background:#fff; }
.boxes .w.fix .t { border:1pt dashed #999; color:#666; font-weight:normal; background:#f7f7f7; }
.boxes .w.a .t { border-color:#C00000; color:#C00000; background:#FDECEC; }
.boxes .w .m { display:block; font-size:9pt; color:#444; }

/* 選択肢の○× */
table.ox { border-collapse:collapse; width:100%; font-size:11pt; margin:0.5mm 0 1mm; }
table.ox td { border:0.8pt solid #c8d3e0; padding:0.8mm 2mm; vertical-align:middle; }
table.ox td.s { width:9mm; text-align:center; font-weight:bold; }
table.ox td.m { width:9mm; text-align:center; font-weight:bold; font-size:15pt; }
table.ox tr.o td { background:#FFF0F0; }
table.ox tr.o td.m { color:#C00000; }
table.ox td.m.x { color:#777; }
table.ox td.w { font-size:10pt; color:#444; }
.tagx { display:inline-block; font-size:9pt; font-weight:bold; padding:0 1.5mm; border-radius:0.8mm; margin-right:1.2mm; }
.t-rev { background:#ffd9d9; color:#a00; } .t-none { background:#e5e5e5; color:#555; } .t-time { background:#e6d8ff; color:#5a2fb0; }
.t-ok { background:#d2f0d2; color:#1f7a2e; } .t-part { background:#ffe8c4; color:#a35a00; } .t-who { background:#cfe4ff; color:#1E6FD9; }

/* 道具の表 */
table.dt { border-collapse:collapse; margin:1mm 0; font-size:11pt; }
table.dt th { background:#F3E5F5; color:#7B1FA2; padding:0.6mm 2.5mm; border:0.8pt solid #d6b8e0; text-align:left; }
table.dt td { padding:0.6mm 2.5mm; border:0.8pt solid #d6b8e0; }
.tile { display:inline-block; border:1.6pt solid; border-radius:1.2mm; padding:0.4mm 2.2mm; margin:0.5mm 0.6mm; font-size:13pt; font-weight:bold; text-align:center; vertical-align:top; line-height:1.25; background:#fff; }
.tile small { display:block; font-size:9pt; font-weight:normal; color:#444; }
.tile .o { display:block; font-size:8.5pt; color:#fff; border-radius:0.6mm; margin:-0.2mm -1mm 0.4mm; }
.c1 { border-color:#1E6FD9; background:#EAF2FF; } .c1 .o { background:#1E6FD9; }
.c2 { border-color:#2E9E3E; background:#EDF8ED; } .c2 .o { background:#2E9E3E; }
.c3 { border-color:#E07B00; background:#FFF3E3; } .c3 .o { background:#E07B00; }
.c4 { border-color:#C00000; background:#FDECEC; } .c4 .o { background:#C00000; }
.c0 { border-color:#999; background:#f4f4f4; } .c0 .o { background:#999; }
.pic { display:block; margin:1mm auto; }
.flex { display:flex; gap:3mm; align-items:flex-start; }
.flex > * { flex:1; min-width:0; }
.choices { font-size:11pt; }
.choices span { display:inline-block; margin-right:4mm; }

/* 大問のはじめ */
.dmap { border:1.5pt solid #1F4E79; border-radius:2mm; padding:2mm 3.5mm; margin-bottom:3mm; background:#F7FAFD; }
.dmap .h { font-weight:bold; color:#1F4E79; font-size:12pt; }
.dmap .story { font-size:11.5pt; margin:0.8mm 0 1.5mm; }
table.ql { border-collapse:collapse; width:100%; font-size:10.5pt; }
table.ql td, table.ql th { border:0.8pt solid #c8d3e0; padding:0.5mm 2mm; }
table.ql th { background:#E8EEF5; color:#1F4E79; text-align:left; }
.star { color:#E07B00; letter-spacing:-0.5mm; }

/* 表紙 */
.cover h1 { font-size:20pt; color:#1F4E79; margin:0 0 1mm; }
.cover .sub { font-size:11.5pt; color:#555; margin-bottom:3mm; }
.rule { display:flex; gap:3mm; align-items:flex-start; border:1.5pt solid #2E7D32; border-radius:2mm; padding:2mm 3.5mm; margin-bottom:2.5mm; background:#F4FBF4; }
.rule .n { flex:none; width:9mm; height:9mm; border-radius:50%; background:#2E7D32; color:#fff; font-weight:bold; font-size:14pt; display:flex; align-items:center; justify-content:center; }
.rule .t { font-size:12pt; }
.rule .t b { color:#2E7D32; font-size:13pt; }
"""


def mk(s):
    """[[...]] → 黄色のマーカー、{{...}} → 赤太字、##...## → 太字"""
    s = re.sub(r"\[\[(.+?)\]\]", r'<span class="hl">\1</span>', s)
    s = re.sub(r"\{\{(.+?)\}\}", r'<span class="r">\1</span>', s)
    s = re.sub(r"##(.+?)##", r'<b>\1</b>', s)
    return s


def wg(en, ja, yaku="", kana=None, spk=None):
    """英文を「|」で区切り、1かたまりずつ下に意味を書く。
    かたまりの先頭の記号：* 黄（目じるし）、! 赤（答え）、^ 青（問題と同じ言葉）、~ 灰（読まなくてよい）"""
    es = [x.strip() for x in en.split("|")]
    js = [x.strip() for x in ja.split("|")]
    ks = [x.strip() for x in kana.split("|")] if kana else [""] * len(es)
    assert len(es) == len(js) == len(ks), (en, ja, kana)
    o = '<div class="wg">'
    if spk:
        o += f'<span class="spk">{spk}</span>'
    for e, j, k in zip(es, js, ks):
        cls = {"*": "y", "!": "a", "^": "s", "~": "g"}.get(e[:1], "")
        if cls:
            e = e[1:]
        kk = f'<span class="k">{k}</span>' if kana else ""
        o += f'<span class="c {cls}">{kk}<span class="e">{mk(e)}</span><span class="j">{mk(j)}</span></span>'
    if yaku:
        o += f'<div class="yaku">{mk(yaku)}</div>'
    return o + "</div>"


def qhead(no, title, pt, first=False):
    return f'<div class="qhead{"" if first else " np"}"><span class="no">{no}</span><span class="tt">{title}</span><span class="pt">{pt}</span></div>'


def dbar(t):
    return f'<div class="dbar">{t}</div>'


def mondai(t, ja=""):
    j = f'<div class="ja">{mk(ja)}</div>' if ja else ""
    return f'<div class="mondai"><span class="l">問題</span>{mk(t)}{j}</div>'


def yaru(t):
    return f'<div class="box yaru"><div class="h">この問題でやること</div><div class="b">{mk(t)}</div></div>'


def dougu(title, body):
    return f'<div class="box dougu"><div class="h"><span class="tg">使う道具</span>{title}</div><div class="b">{mk(body)}</div></div>'


def first(yaru_, naze):
    return (f'<div class="box first"><div class="h">最初の一手</div><div class="b"><p><b class="k">やること：</b>{mk(yaru_)}</p>'
            f'<p><b class="k">なぜ？：</b>{mk(naze)}</p></div></div>')


def step(n, title, body):
    return f'<div class="step"><div class="h"><span class="n">{n}</span>{mk(title)}</div><div class="b">{mk(body)}</div></div>'


def kotae(a, toan=None, note="", img=None):
    """答え。img: 答えに印をつけた絵（右に小さく置く）"""
    nn = f"<small>{mk(note)}</small>" if note else ""
    im = f'<img src="{IMG}{img[0]}" style="width:{img[1]};float:right;margin:-0.5mm 0 0 2mm">' if img else ""
    h = f'<div class="kotae"><div class="kh">答え</div><div class="kb">{im}<div class="kv">{mk(a)}{nn}</div>'
    if toan:
        h += '<div class="toan"><div class="th">答案の書き方（このとおり書けば点になる）</div>' + "".join(f"<p>{mk(t)}</p>" for t in toan) + "</div>"
    return h + "</div></div>"


def machi(items):
    return '<div class="machi"><div class="h">ここで間違える</div>' + "".join(f"<p>✗ {mk(t)}</p>" for t in items) + "</div>"


def pmap(rows, on, here="ここを読む"):
    """本文の地図。rows: [(ラベル, 中身)], on: 光らせる番号（0から）の集合"""
    on = {on} if isinstance(on, int) else set(on)
    o = '<div class="pmap">'
    for i, (l, t) in enumerate(rows):
        c = " on" if i in on else ""
        hh = f'<span class="here">{here}</span>' if i in on else ""
        o += f'<div class="pr{c}"><span class="pl">{l}</span><span>{mk(t)}</span>{hh}</div>'
    return o + "</div>"


def boxes(ws):
    """語数のマス。ws: [(語, 意味, 種類)] 種類 'a'＝書く所（番号つき） 'fix'＝問題に書いてある語"""
    o = '<div class="boxes">'
    n = 0
    for w in ws:
        e, m, k = (w + ("a",))[:3] if len(w) == 2 else w
        if k == "a":
            n += 1
            num = f'<span class="n">{n}語目</span>'
        else:
            num = '<span class="n">&nbsp;</span>'
        o += f'<span class="w {k}">{num}<span class="t">{mk(e)}</span><span class="m">{mk(m)}</span></span>'
    return o + "</div>"


TAG = {"逆": ("t-rev", "本文と逆"), "ない": ("t-none", "本文にない"), "時": ("t-time", "時がちがう"), "人": ("t-who", "人がちがう"),
       "一部": ("t-part", "一部だけ"), "話": ("t-none", "話に出ない"), "○": ("t-ok", "本文と同じ")}


def ox(rows):
    """rows: [(記号, 意味, ○/×, 理由タグ, ひとこと)]"""
    b = ""
    for s, t, m, why, w in rows:
        c, lab = TAG.get(why, ("t-none", why))
        b += (f'<tr{" class=o" if m == "○" else ""}><td class="s">{s}</td><td>{mk(t)}</td>'
              f'<td class="m{"" if m == "○" else " x"}">{m}</td><td class="w"><span class="tagx {c}">{lab}</span>{mk(w)}</td></tr>')
    return f'<table class="ox">{b}</table>'


def tiles(parts):
    """[(英語, 意味, 色0-4, 番号ラベル)]"""
    o = "<div>"
    for p in parts:
        e, j, c = p[:3]
        lab = f'<span class="o">{p[3]}</span>' if len(p) > 3 and p[3] else ""
        o += f'<span class="tile c{c}">{lab}{mk(e)}<small>{mk(j)}</small></span>'
    return o + "</div>"


def dt(head, rows):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{mk(c)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="dt"><tr>{h}</tr>{b}</table>'


def pic(name, w="80mm"):
    return f'<img class="pic" src="{IMG}{name}" style="width:{w}">'


def daimon(n, title, pt, story, qrows, first_=False, extra=""):
    """大問のはじめ：何の話か＋問題の一覧（やさしさ★）。qrows: [(番号, 何をする, 点, ★の数)]"""
    rows = "".join(f'<tr><td><b>{a}</b></td><td>{mk(b)}</td><td style="white-space:nowrap">{c}</td><td class="star">{"★" * d}{"☆" * (3 - d)}</td></tr>' for a, b, c, d in qrows)
    return (f'<div class="dbar{"" if first_ else " np"}">大問{n}　{title}<span style="float:right;font-weight:normal;font-size:11pt">{pt}</span></div>'
            f'<div class="dmap"><div class="h">何の話？（先に日本語で知っておく）</div><div class="story">{mk(story)}</div>'
            f'<table class="ql"><tr><th>問題</th><th>やること</th><th>点</th><th>とりやすさ</th></tr>{rows}</table>'
            f'<div class="small" style="margin-top:0.8mm">★★★ ＝ 英語が苦手でも、このプリントのやり方で必ずとれる問題。ここから先にとろう。</div></div>' + extra)


def page(body):
    return f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'


def lis_tips(extra_rows=()):
    """大問1（リスニング）のはじめにのせる「3つのコツ」"""
    rows = [["But", "でも", "本当のこと・反対のこと"], ["No", "いいえ", "前の物を消す"], ["especially", "特に", "いちばんの物"],
            ["decide(s) to ～", "～することに決める", "これからすること"], ["because", "なぜなら", "理由"], ["should ～", "～するべき", "すすめること"]] + list(extra_rows)
    return dougu("リスニングの3つのコツ（全部の問題で使う）",
        dt(["いつ", "やること", "どうして？"], [
            ["放送の前", "絵・選択肢を見て、<b>英語で言っておく</b>（絵）／<b>意味を読んでおく</b>（選択肢）", "知っている言葉は聞きとれる"],
            ["放送の前", "「何を聞くか」を決めて、<b>待つ言葉</b>をメモする", "全部聞かなくても、その1か所で答えが出る"],
            ["放送中", "<b>But・No・because・should</b> などが聞こえたら、そのあとに集中", "大事なことは、この言葉のあとに来る"]]) +
        "<p>英語が全部わからなくても大丈夫。<b>1語聞きとれれば点になる</b>のがリスニングです。</p>" +
        dt(["よく出る目じるし", "意味", "そのあとに来るもの"], rows))


def cover(title_line, easy, summary):
    rules = [
        ("全部読まなくていい。", "先に<b>問題</b>を読んで、本文で「さがす言葉」を決める。本文は、その言葉がある<b>1〜2文だけ</b>読めば答えが出る。"),
        ("問題の言葉と、本文の言葉は「同じ」か「言いかえ」。", "このプリントでは、問題と同じ言葉を<span style='background:#E3F2FD;color:#1E6FD9;font-weight:bold;padding:0 1mm'>青</span>、"
         "目じるしの言葉（But・because など）を<span class='hl'>黄色</span>、答えを<span class='r'>赤</span>にしています。"),
        ("英文は、1語ずつ下の意味を見ながら読む。", "かたまりの下に小さく意味を書いています。左から順に、意味だけつないで読めば大丈夫。"),
        ("選択肢は「消していく」。", "本文に<b>ない言葉</b>が入っている、本文と<b>逆</b>、<b>時</b>（昔・今）がちがう → ×。最後に残ったものが答え。"),
        ("書く問題は「型」に入れるだけ。", "1語ずつ<b>マス</b>に入れる形で見せています。型をまるごと覚えれば、毎年使える。"),
    ]
    rows = "".join(f'<tr><td class="star">{a}</td><td><b>{b}</b></td><td>{c}</td><td style="white-space:nowrap">{d}</td></tr>' for a, b, c, d in easy)
    return ('<div class="cover"><h1>英語が苦手な人のための とてもていねいな解説</h1>'
            f'<div class="sub">{title_line}　／　1問ずつ、1つずつ進めます。</div></div>'
            + "".join(f'<div class="rule"><span class="n">{i}</span><div class="t"><b>{a}</b><br>{b}</div></div>' for i, (a, b) in enumerate(rules, 1))
            + '<div class="dmap"><div class="h">点のとりやすい順（ここから先にとる）</div>'
            f'<table class="ql"><tr><th>とりやすさ</th><th>問題</th><th>やること</th><th>点</th></tr>{rows}</table>'
            f'<p style="margin-top:1.2mm">{summary}</p></div>')
