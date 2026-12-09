# -*- coding: utf-8 -*-
"""表紙（英語が苦手な人の5つのルール＋点のとりやすい順）と、追加の CSS"""
import re
import conv
from tk import mk

RULES = [
    ("全部読まなくていい。", "先に<b>問題</b>を読んで、本文で「さがす言葉」を決める。本文は、その言葉がある<b>1〜2文だけ</b>読めば答えが出る。"),
    ("問題の言葉と、本文の言葉は「同じ」か「言いかえ」。", "このプリントでは、答えの手がかりになる英語のかたまりを<span class='r'>赤</span>、大事な言葉を<span class='hl'>黄色</span>にしています。"),
    ("英文は、かたまりごとに下の意味を見ながら読む。", "かたまりの下に小さく意味を書いています。左から順に、意味だけつないで読めば大丈夫。"),
    ("選択肢は「消していく」。", "本文に<b>ない</b>、本文と<b>逆</b>、<b>人</b>や<b>時</b>がちがう、<b>形が合わない</b> → ×。最後に残ったものが答え。"),
    ("文法の問題は「（　）の前後」だけ見る。", "（　）のすぐ前とすぐ後ろの語に線を引けば、答えが決まる問題がほとんど。並べかえは<b>だれが → どうする</b>から作る。"),
]

DOING = {"oto": "1語ずつ声に出して、同じ音をさがす", "aku": "強く読む所を声に出してくらべる", "tekigo": "（　）の前後の語を見て選ぶ",
         "kakikae": "上の文とちがう所だけ考える", "kaiwa": "（　）のあとの返事から決める", "narabe": "骨組みから作り、4番目を数える",
         "chobun": "問題の言葉を本文でさがし、その1〜2文だけ読む"}


def cover(M, EX):
    rows = []
    for D in M.DAI:
        typ = conv.dtype(D["title"])
        if typ == "oto" and re.search("アクセント|強く", D["title"]):
            typ = "aku"
        nq = len(D["qs"])
        st = EX.get("DSTARS", {}).get(D["n"], conv.STARS[typ])
        rows.append((st, D["n"], D["title"], DOING[typ], nq))
    rows.sort(key=lambda r: -r[0])
    tr = "".join(f'<tr><td class="star">{"★" * s}{"☆" * (3 - s)}</td><td><b>大問{n}</b></td><td>{mk(t)}</td><td>{d}</td><td style="white-space:nowrap">{q}問</td></tr>'
                 for s, n, t, d, q in rows)
    total = sum(r[4] for r in rows)
    return (
        '<div class="cover"><h1>英語が苦手な人のための とてもていねいな解説</h1>'
        f'<div class="sub">{M.YEAR}年度 正智深谷高校 {M.KAI} 英語　大問{M.DAI[0]["n"]}〜{M.DAI[-1]["n"]}（全{total}問・すべて選ぶ問題）　／　1問ずつ、1つずつ進めます。</div></div>'
        + "".join(f'<div class="rule"><span class="n">{i}</span><div class="t"><b>{a}</b><br>{b}</div></div>' for i, (a, b) in enumerate(RULES, 1))
        + '<div class="dmap"><div class="h">点のとりやすい順（ここから先にとる）</div>'
        f'<table class="ql"><tr><th>とりやすさ</th><th>大問</th><th>問題</th><th>やること</th><th>問題数</th></tr>{tr}</table>'
        '<p style="margin-top:1.2mm">正智深谷の英語は<b>全部が記号を選ぶ問題</b>。書く問題はありません。<br>'
        '★★★ の大問から先に、このプリントの「最初の一手」をまねして解こう。わからなくても<b>必ずどれかをマーク</b>する。</p></div>'
    )


CSS2 = r"""
.flow { display:flex; flex-wrap:wrap; align-items:center; gap:1mm; margin:1mm 0; }
.flow .bx { border:1.3pt solid #1F4E79; border-radius:1.2mm; padding:0.6mm 2.5mm; background:#F7FAFD; font-size:11.5pt; }
.flow .ar { color:#1F4E79; font-weight:bold; font-size:13pt; }
.lk .row { display:flex; align-items:stretch; gap:2mm; margin:1mm 0; }
.lk .ph { flex:1; border:1.5pt solid #1E6FD9; border-radius:1.5mm; padding:0.6mm 2.5mm; background:#EAF2FF; }
.lk .ph.p2 { border-color:#C00000; background:#FDECEC; }
.lk .ph .lb { display:block; font-size:8.5pt; color:#555; }
.lk .ph .e { display:block; font-weight:bold; font-size:12.5pt; }
.lk .ph .j { display:block; font-size:10pt; color:#444; }
.lk .ar { align-self:center; font-weight:bold; font-size:16pt; color:#1F4E79; }
.bub2 { border-left:3pt solid #1F4E79; background:#F2F6FB; padding:1mm 3mm; margin:1.5mm 0 0.5mm; font-size:11.5pt; }
.bub2 b { color:#1F4E79; }
.filled { font-size:13.5pt; border:1.2pt dashed #C00000; border-radius:1.5mm; padding:1mm 3mm; line-height:1.7; background:#fff; }
ol.sl2 { margin:0.5mm 0; padding-left:6mm; }
.kata2 { border:1.3pt solid #7B4DD6; border-radius:1.5mm; padding:1mm 3mm; margin:1mm 0; }
.kata2 .h { color:#7B4DD6; font-weight:bold; font-size:10.5pt; }
.kata2 .fr { font-size:13pt; font-weight:bold; }
.kata2 .bl { display:inline-block; min-width:14mm; border-bottom:1.5pt solid #7B4DD6; }
.words2 { border:1pt solid #c8d3e0; border-radius:1.5mm; padding:1mm 2.5mm; margin-bottom:2.5mm; }
.words2 .h { font-weight:bold; color:#1F4E79; font-size:11pt; }
.words2 table { border-collapse:collapse; width:100%; font-size:10.5pt; }
.words2 td { padding:0.3mm 1.2mm; border-bottom:0.6pt solid #e3e8ef; }
.words2 td.e { font-weight:bold; }
.words2 td.k { font-size:8.5pt; color:#1E6FD9; }
.words2 td.sp { width:3mm; border:none; }
.lead2 { border:1.3pt solid #2E7D32; background:#F4FBF4; border-radius:1.5mm; padding:1.5mm 3mm; margin-bottom:2.5mm; font-size:11pt; }
.lead2 .lead b:first-child { color:#2E7D32; }
.ch { display:inline-block; margin-right:4mm; }
body { font-size:11.5pt; line-height:1.5; }
.wg .c .e { font-size:12.5pt; } .wg .c .j { font-size:9pt; } .wg { margin:0.6mm 0 1mm; }
.pmap { gap:0.6mm; } .pmap .pr { padding:0.2mm 2.5mm; font-size:9.5pt; }
.step { margin-bottom:1.6mm; } .step > .b { padding:1mm 3mm; } .step > .h { font-size:12pt; padding:0.5mm 3mm; }
.mondai { font-size:10.5pt; padding:1.4mm 3mm; margin-bottom:2mm; }
.yaru > .b { font-size:12pt; } .box { margin-bottom:1.6mm; } .box > .b { padding:1mm 3mm; }
table.ox { font-size:10pt; } table.ox td { padding:0.5mm 1.8mm; }
.kotae .kv { font-size:15pt; } .kotae { margin-bottom:2mm; }
.cover .sub { margin-bottom:2mm; } .rule { padding:1.2mm 3mm; margin-bottom:1.8mm; } .rule .t { font-size:11pt; } .rule .t b { font-size:12pt; }
table.ql td b { white-space:nowrap; }
.tile { font-size:12pt; }
.step .pmap { flex-direction:row; flex-wrap:wrap; } .step .pmap .pr { flex:0 1 auto; } .step .pmap .pr .here { margin-left:1.5mm; }
.lk .ph .e { font-size:11.5pt; } .lk .row { margin:0.6mm 0; }
"""
