# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("3問とも同じやり方", dt(["順番", "やること"], [["①", "2つの文を<b>上下に並べる</b>"], ["②", "<b>同じ所</b>を消して、<b>変わった所</b>だけ見る"], ["③", "変わった所の「<b>意味</b>」と「<b>形</b>」を考えて、1語を入れる"]]))

HEAD = head(5, "書きかえ（ほぼ同じ意味の文）",
    "上の文と下の文が<b>ほぼ同じ意味</b>になるように、（　）に1語を書く。",
    [("(1)", "so ～ that … can't → too ～ to …", 2), ("(2)", "go on foot → 1語", 3), ("(3)", "a good cook → good（　）cooking", 3)], extra=HOW)

q1 = card(5, 1, "so ～ that … can't ＝ too ～ to …",
 en("I'm so hungry that I can't concentrate. Let's eat out right now.<br>I'm（　　）hungry to concentrate. Let's eat out right now."),
 "「とてもおなかがすいて集中<b>できない</b>」を「おなかがすき<b>すぎて</b>集中できない」に言いかえる。",
 ("～すぎて…できない", dt(["形", "意味"], [["so ～ that 人 can't …", "とても～なので…できない"], ["<span class='r'>too</span> ～ to …", "<span class='r'>～すぎて…できない</span>"]])),
 ("下の文の hungry のあとの to を見る。", "〈（　）＋ 形容詞 ＋ to〉の形 → too。"),
 [("2つの文を上下に", two(wg("I'm|*so|hungry|that I can't|concentrate.", "私は～だ|とても|おなかがすいた|ので～できない|集中する"),
                       wg("I'm|!(　　)|hungry|*to|concentrate.", "私は～だ|？|おなかがすいた|～するには|集中する"))),
  ("当てはめる", "<p>I'm <span class='r'>too</span> hungry to concentrate.（おなかがすきすぎて集中できない）</p>")],
 "too", ["so をそのまま書く。→ to があるので too。", "to と書く。→「～すぎる」は too（o が2つ）。"], toan=["I'm（ <span class='r'>too</span> ）hungry to concentrate."])

q2 = card(5, 2, "go to school on foot ＝ walk to school",
 en("I have to go to school on foot today, because I've lost my bike key.<br>I've lost my bike key, so I have to（　　）to school today."),
 "「<b>歩いて</b>行く」（go … on foot）を<b>1語</b>で言う。",
 ("go on foot ＝ walk", tiles([("go", "行く", 1), ("on foot", "歩いて", 1), ("＝", "", 0), ("walk", "歩いて行く", 4)])),
 ("下の文で on foot が消えたことに気づく。", "消えた「歩いて」を、動詞1語に入れる。"),
 [("2つの文を上下に", two(wg("I have to|*go|to school|*on foot", "～しなければならない|行く|学校へ|歩いて"),
                       wg("I have to|!(　　)|to school", "～しなければならない|？|学校へ"))),
  ("形", "<p>have to のあとは動詞の原形 → <span class='r'>walk</span>（walks・walking にしない）。</p>")],
 "walk", ["go と書く。→「歩いて」が消えるので walk。"], toan=["I've lost my bike key, so I have to（ <span class='r'>walk</span> ）to school today."])

q3 = card(5, 3, "a good cook ＝ good at cooking",
 en("My father is a good cook. He bakes delicious cakes!<br>My father is good（　　）cooking. He bakes delicious cakes!"),
 "「上手な料理人だ」を「料理<b>が</b>上手だ」に言いかえる。",
 ("be good at ～ ＝ ～が上手だ", tiles([("be good", "上手だ", 1), ("at", "～が", 4, "セット"), ("cooking", "料理（ing の形）", 2)])),
 ("下の文の good（　）cooking を見る。", "good とセットになる語は at。"),
 [("2つの文を上下に", two(wg("My father is|^a good cook.", "父は～だ|上手な料理人"), wg("My father is|good|!(　　)|cooking.", "父は～だ|上手な|？|料理すること"))),
  ("当てはめる", "<p>good <span class='r'>at</span> cooking。at のあとなので cook が cooking になっている。</p>")],
 "at", ["in や for と書く。→ good とセットは at。"], toan=["My father is good（ <span class='r'>at</span> ）cooking."])

CARDS = [HEAD, q1, q2, q3]
