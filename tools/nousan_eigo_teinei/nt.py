# -*- coding: utf-8 -*-
"""農三 英語「とてもていねいな解説」の部品（公立入試 英語のとてもていねいな解説 tools/nyushi_eigo_teinei/tk.py の上に重ねる）

1問の流れ（公立の見本と同じ）：
  問題 → この問題でやること → 使う道具 → 最初の一手 → ステップ（1つずつ） → 答え → ここで間違える
本文の文・選択肢の意味は、くわしい解説のデータ（src.py）から取り出して使う。"""
import os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "nyushi_eigo_teinei"))
import tk
from tk import *  # noqa
from src import Src, clean

tk.CSS += r"""
.lq { break-inside:avoid; margin-bottom:5mm; }
.lq + .lq { border-top:1.2pt dashed #b9c6d6; padding-top:3mm; }
.nolis { border:1pt dashed #999; border-radius:1.2mm; padding:1.2mm 3mm; font-size:10.5pt; color:#444; margin-bottom:2.5mm; background:#fafafa; }
.mondai .en { font-size:11pt; }
table.ox td.t2 { font-size:10.5pt; }
.cv .rule { padding:1.2mm 3mm; margin-bottom:1.6mm; }
.cv .rule .t { font-size:11pt; line-height:1.5; }
.cv .rule .t b { font-size:12pt; }
.cv table.ql { font-size:9.8pt; }
"""

# くわしい解説の「×の理由」→ とてもていねいな解説の札
TAGMAP = {"本文にない": "ない", "本文に書いていない": "ない", "時期がちがう": "時", "逆": "逆", "一部だけ合う": "一部", "○": "○", "話に合わない": "話", "時がちがう": "時", "人がちがう": "人"}


def oxs(src, i, fix=None):
    """くわしい解説の選択肢○×を、そのまま「消していく」表にする。fix: {記号: (意味, ひとこと)} で書きかえ"""
    rows = []
    for s, t, m, why, w in src.ox(i):
        if fix and s in fix:
            t, w = fix[s]
        rows.append((s, t, m, TAGMAP.get(why, why), w or ("" if m == "○" else "")))
    return ox(rows)


def sen(s, hl="", yaku=None, spk=None, drop=None):
    """本文の1文（くわしい解説のスラッシュ訳）を、1かたまりずつ下に意味をつけた形にする。
    hl: "!2 ^0 *1" … 2番目（0から）を赤（答え）、0番目を青（問題と同じ言葉）、1番目を黄（目じるし）。"""
    en = [x.strip() for x in clean(s["en"]).split(" / ")]
    ja = [x.strip() for x in clean(s["ja"]).split(" / ")]
    assert len(en) == len(ja), s
    marks = {}
    for t in hl.split():
        marks[int(t[1:])] = t[0]
    en = [marks.get(i, "") + e for i, e in enumerate(en)]
    if yaku is None:
        yaku = "".join(x.rstrip("、 ") for x in ja)
    return wg("|".join(en), "|".join(ja), yaku, spk=spk or s.get("spk"))


def pm(src, on=(), here="ここを読む"):
    """本文の地図（くわしい解説の段落の見出しから）"""
    rows = []
    for t in src.paras:
        a, _, b = t.partition("：")
        rows.append((a, b or a))
    return pmap(rows, on, here)


def daimon2(n, title, story, qrows, extra="", first_=False):
    """大問のはじめ：何の話か＋問題の一覧（とりやすさ★）。qrows: [(番号, やること, ★の数)]"""
    rows = "".join(f'<tr><td style="white-space:nowrap"><b>{a}</b></td><td>{mk(b)}</td><td class="star">{"★" * d}{"☆" * (3 - d)}</td></tr>' for a, b, d in qrows)
    EASY.extend((n, a, b, d) for a, b, d in qrows)
    return (f'<div class="dbar{"" if first_ else " np"}">大問{n}　{title}</div>'
            f'<div class="dmap"><div class="h">何の話？（先に日本語で知っておく）</div><div class="story">{mk(story)}</div>'
            f'<table class="ql"><tr><th>問題</th><th>やること</th><th>とりやすさ</th></tr>{rows}</table>'
            f'<div class="small" style="margin-top:0.8mm">★★★ ＝ 英語が苦手でも、このプリントのやり方で必ずとれる問題。ここから先にとろう。</div></div>' + extra)


EASY = []

NOLIS = ('<div class="nolis">放送文は学校が公表していないので、このプリントには放送の英文がのっていません。'
         'かわりに、<b>放送の前に何を読んで、何を聞きとればよいか</b>と、<b>答え</b>をのせています。</div>')

LTOOLS = dougu("リスニングの3つのコツ（全部の問題で使う）",
    dt(["いつ", "やること", "どうして？"], [
        ["放送の前", "選択肢を<b>全部読んで、意味を言っておく</b>", "知っている言葉は聞きとれる"],
        ["放送の前", "選択肢の形から<b>質問を予想</b>する（時計→何時、場所→どこ）", "聞く言葉が1つに決まる"],
        ["放送中", "<b>But・Actually・最後に決めたこと</b>に集中", "答えは、話が変わったあとに来ることが多い"],
    ]) +
    "<p>選択肢の形で、質問がわかる：</p>" +
    dt(["選択肢がこうなら", "質問は", "聞く言葉"], [
        ["時計・時刻（9:00 など）", "What time ～?（何時）", "数字・half（30分）・quarter（15分）"],
        ["At ～ ／ In ～（場所）", "Where ～?（どこ）", "場所の名前"],
        ["数字（715 など）", "Which ～? ／ How many ～?", "-teen（後ろを強く）と -ty（前を強く）"],
        ["He ～. ／ She ～.（文）", "What ～? ／ Why ～?", "その人がすること・理由（because）"],
    ]))


def lcard(src, i, title, yaru_, first_, machi_, tool=None, label=None):
    """リスニング1問（放送文なし）。くわしい解説の表の行（質問・選択肢・答え・ポイント）を使う。"""
    no, qe, qj, cs, a, p = src.lt[i - 1]
    n = src.D["n"]
    q = (f"<span class='en'>{qe}</span><div class='ja'>（質問の意味）{qj}</div>" if qe else "<div class='ja'>質問は放送だけ（問題用紙には選択肢だけ）。</div>")
    ch = dt(["", "選択肢", "意味"], [[s, f"<span class='en'>{e}</span>", j] for s, e, j in cs])
    aj = [j for s, e, j in cs if s == a][0]
    ae = [e for s, e, j in cs if s == a][0]
    body = (qhead(label or f"大問{n} No.{no}", title, "", first=True) + mondai(q) + yaru(yaru_) +
            dougu(tool[0] if tool else "放送の前に、選択肢の意味を読んでおく", (tool[1] if tool else "") + ch) +
            first(*first_) +
            step(1, "放送で聞きとる所", f"<p>{mk(p)}</p>") +
            kotae(f"{a}　{ae}", note=aj) + machi(machi_))
    return f'<div class="lq">{body}</div>'


def lpage(*cards):
    return '<div class="np"></div>' + "".join(cards)


RULES = [
    ("全部読まなくていい。", "先に<b>問題</b>を読んで、本文で「さがす言葉」を決める。本文は、その言葉がある<b>1〜2文だけ</b>読めば答えが出る。"),
    ("問題の言葉と、本文の言葉は「同じ」か「言いかえ」。", "このプリントでは、問題と同じ言葉を<span style='background:#E3F2FD;color:#1E6FD9;font-weight:bold;padding:0 1mm'>青</span>、"
     "目じるしの言葉（But・because など）を<span class='hl'>黄色</span>、答えを<span class='r'>赤</span>にしています。"),
    ("英文は、かたまりごとに下の意味を見ながら読む。", "かたまりの下に小さく意味を書いています。左から順に、意味だけつないで読めば大丈夫。"),
    ("選択肢は「消していく」。", "本文に<b>ない言葉</b>が入っている、本文と<b>逆</b>、<b>一部だけ</b>合う → ×。最後に残ったものが答え。"),
    ("並べかえは「かたまり」を作ってから数える。", "2〜3語のかたまり（felt alone ・ what to do など）を先に作り、全部並べてから「3番目と5番目」を数える。"),
]


def cover(title, sub):
    """表紙：5つのルール＋点のとりやすい順（大問のはじめの★から自動で作る）"""
    rows = ""
    cnt = {3: 0, 2: 0}
    for st in (3, 2):
        for n in range(1, 6):
            xs = [x for x in EASY if x[0] == n and x[3] == st]
            if not xs:
                continue
            cnt[st] += len(xs)
            rows += (f'<tr><td class="star">{"★" * st}{"☆" * (3 - st)}</td><td style="white-space:nowrap"><b>大問{n}</b> {"・".join(x[1] for x in xs)}</td>'
                     f'<td style="font-size:9.5pt">{"／".join(mk(x[2]) for x in xs)}</td></tr>')
    r3 = [None] * cnt[3]
    return ('<div class="cv"><div class="cover"><h1>英語が苦手な人のための とてもていねいな解説</h1>'
            f'<div class="sub">{sub}　／　1問ずつ、1つずつ進めます。</div></div>'
            + "".join(f'<div class="rule"><span class="n">{i}</span><div class="t"><b>{a}</b><br>{b}</div></div>' for i, (a, b) in enumerate(RULES, 1))
            + '<div class="dmap"><div class="h">とりやすい順（ここから先にとる）</div>'
            f'<table class="ql"><tr><th>とりやすさ</th><th>問題</th><th>やること</th></tr>{rows}</table>'
            f'<p style="margin-top:1.2mm">全部マークの問題です。<b>★★★の{len(r3)}問</b>から練習すれば、英語が苦手でも点は上がります。</p></div></div>')


def kv_answers(html):
    out = []
    for m in re.finditer(r'<div class="kv">(.*?)</div>', html):
        t = re.sub(r"<small>.*?</small>", "", m.group(1))
        out += re.findall(r"[①②③④⑤⑥]", t)
    return out
