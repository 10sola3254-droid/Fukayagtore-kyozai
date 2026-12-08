# -*- coding: utf-8 -*-
"""農三 英語くわしい解説 用の追加部品（core.py の上に重ねる）"""
from core import *

CSS_ADD = r"""
table.lt { border-collapse:collapse; width:100%; font-size:9.6pt; margin:0 0 2mm; }
table.lt th { background:#1F4E79; color:#fff; padding:0.6mm 1.5mm; font-size:8.8pt; text-align:left; border:0.6pt solid #1F4E79; }
table.lt td { border:0.6pt solid #b9c6d6; padding:0.8mm 1.5mm; vertical-align:top; }
table.lt td.no { width:9mm; text-align:center; font-weight:bold; color:#1F4E79; }
table.lt td.qq { width:46mm; }
table.lt td.qq .j { display:block; font-size:8.4pt; color:#555; }
table.lt td.cs .c { display:block; line-height:1.4; }
table.lt td.cs .c.o { color:#C00000; font-weight:bold; }
table.lt td.cs .c .j { font-size:8.4pt; color:#555; font-weight:normal; margin-left:1.5mm; }
table.lt td.pt { width:47mm; font-size:9pt; color:#2E7D32; }
table.lt tr { break-inside:avoid; } table.lt { break-inside:avoid; }
.nolis { border:1pt dashed #999; border-radius:1.2mm; padding:1mm 2.2mm; font-size:9.2pt; color:#444; margin-bottom:2mm; background:#fafafa; }
.seiri { font-size:9.6pt; }
"""

def tbl(head, rows):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = ""
    for r in rows:
        ok = r[0].startswith(">")
        cells = [r[0].lstrip(">")] + list(r[1:])
        b += f'<tr{" class=o" if ok else ""}>' + "".join(f"<td>{mk(c)}</td>" for c in cells) + "</tr>"
    return f'<table class="ox"><tr>{h}</tr>{b}</table>'

def howto(title, text):
    return f'<div class="lead"><b>{title}</b>　{mk(text)}</div>'

def note(t):
    return f'<div class="note2">{mk(t)}</div>'

def en(t):
    return f"<span class='en'>{t}</span>"

def ch(*xs):
    """選択肢を横に並べる"""
    return "<br>" + "".join(f"<span class='ch'>{x}</span>" for x in xs)

def chl(*xs):
    """選択肢を縦に並べる"""
    return "<br>" + "<br>".join(xs)

def lt(rows):
    """リスニングの表。rows: (番号, 質問英語 or '', 質問訳 or '', [(記号, 英語, 訳)], 正解記号, 聞き取るポイント)"""
    b = ""
    for no, qe, qj, cs, a, p in rows:
        q = (f'{qe}<span class="j">{qj}</span>' if qe else f'<span class="j">（質問は放送だけ）</span>')
        c = "".join(f'<span class="c{" o" if s == a else ""}">{s} {e}<span class="j">{j}</span>{"　← 答え" if s == a else ""}</span>' for s, e, j in cs)
        b += f'<tr><td class="no">{no}</td><td class="qq">{q}</td><td class="cs" data-ans="{a}">{c}</td><td class="pt">{mk(p)}</td></tr>'
    return f'<table class="lt"><tr><th>番号</th><th>質問</th><th>選択肢（意味）</th><th>聞く前に決めておくこと</th></tr>{b}</table>'

NOLIS = ('<div class="nolis">放送文は学校が公表していないため、このプリントには放送の英文がのっていません。'
         'ここでは<b>答え</b>と<b>選択肢の意味</b>、放送の前に<b>何を聞き取ればよいか</b>をのせています。'
         '選択肢を先に読んで「何が聞かれそうか」を決めておくと、聞く量がへります。</div>')

INTRO3 = howto("この大問の解き方", "（　）の<b>前後の語</b>を見る。① 時（last year ／ for a week など）② 主語が1人か2人以上か ③ セットで使う語（take off など）のどれがヒントかを決めてから選ぶ。")
INTROL = howto("長文の読み方", "① 先に「この大問で聞かれること」を読む　② 本文は段落ごとに読み、<b>問の色</b>がついた所で止まって問題を解く　③ 選択肢は全部、本文とくらべて○×をつける。")
SEIRI = ("「3番目と5番目」を聞く並べかえは、<b>全部並べてから</b>番号を数える。"
         "途中で数えるとずれやすい。")

def build_answers(html):
    """HTML から答えの番号（①〜④）を順に取り出す（照合用）"""
    out = []
    for m in re.finditer(r'data-ans="(.)"|<span class="a">(.)', html):
        out.append(m.group(1) or m.group(2))
    return out
