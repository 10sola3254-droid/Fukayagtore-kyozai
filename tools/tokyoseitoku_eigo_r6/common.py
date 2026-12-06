# -*- coding: utf-8 -*-
"""年度をこえて使う部品（core.py の上に重ねる）"""
from core import *

def tbl(head, rows):
    """条件の表。行の先頭に > をつけると正解の行（赤くぬる）"""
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

def cho(*xs):
    """選択肢を横に並べる（英語）"""
    return "<br>" + "".join(f"<span class='ch'>{x}</span>" for x in xs)

def en(t):
    return f"<span class='en'>{t}</span>"

INTRO4 = howto("この大問の解き方（4問とも同じ）", "① 説明文の<b>最初の名詞</b>（a vehicle ／ a machine など）で仲間を決める　② 残りの説明を<b>条件</b>に分ける　③ 選択肢を表で1つずつ○×にする。1つの単語だけを見て決めない。")
INTRO5 = howto("この大問の解き方", "次の各組の英文がほぼ同じ内容になるように、（　）に適切な語を入れる。① 2つの文を<b>上下に並べ</b>、変わった所に印をつける　② 変わった所の「<b>意味</b>」と「<b>形</b>」の両方を考える。")
INTRO6 = howto("この大問の解き方", "（　）に最も適する語（句）を、ア～エの中から1つずつ選ぶ。（　）の<b>前後</b>を見て、「<b>いつの話か</b>」と「<b>主語</b>」、会話なら<b>答えの文</b>をヒントにする。")
INTRO7 = howto("この大問の解き方", "日本文の意味になるように、（　）内のア～エの語（句）を並べかえて、記号で答える。いきなり全部を並べない。① 日本文から「<b>だれが・どうする</b>」の骨組みを作る　② 残りの語をまとまりにして後ろにつける。")
INTROQ = howto("この大問の解き方", "質問は英語。① 質問の<b>疑問詞</b>（What／Why／Who／What time など）で「何を答えるか」を決める　② その答えが書いてある発言をさがす　③ 選択肢を全部、本文とくらべる。")
