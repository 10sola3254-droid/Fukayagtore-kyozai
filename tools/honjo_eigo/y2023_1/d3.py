# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "上の文と下の文は<b>ほぼ同じ意味</b>。① 2つの文で<b>同じ所</b>に線を引く　② 残った部分どうしをくらべる　③ 下の文の（　）の前後の語に合う形にする。")

q1 = qcard(1, "(1)", "", "Let's ～ ＝ Shall we ～?",
 prob("次の各組の英文がほぼ同じ意味を表す文になるように、（　）内に入る最も適切な1語を書きなさい。<br>Let's play soccer after school.<br>(　　　) we play soccer after school?") +
 askline("Let's ～（～しよう）とさそう文。下は we があり、<b>？</b>で終わる <b>疑問文</b>。") +
 tbl(["さそう言い方", "意味"], [["Let's play soccer.", "サッカーをしよう。"], [">Shall we play soccer?", "サッカーを<b>しませんか</b>。"], ["Why don't we play soccer?", "サッカーをしませんか。"]]) +
 ans("Shall") +
 miss("文のはじめなので<b>大文字</b> S で書く。Will we ～? は「私たちは～するでしょうか」で、さそう意味にならない。"))

q2 = qcard(2, "(2)", "", "so … that ～ couldn't ＝ too … to ～",
 prob("He was so tired that he couldn't help his mother.<br>He was (　　　) tired to help his mother.") +
 askline("上：とてもつかれていた<b>ので</b>手伝え<b>なかった</b>。下：（　）tired <b>to</b> help → <b>…すぎて～できない</b>。") +
 chunks([("He was", "彼は", 1), ("too", "…すぎて", 4), ("tired", "つかれて", 2), ("to help his mother.", "母を手伝えない", 3)]) +
 bub("<b>so ＋ 形容詞 ＋ that ＋ 主語 ＋ can't ～</b> ＝ <b>too ＋ 形容詞 ＋ to ～</b>。") +
 ans("too") +
 miss("so のままにしない。下の文には that も couldn't もない。too … to ～ は not がなくても「～でき<b>ない</b>」の意味。"))

q3 = qcard(3, "(3)", "", "現在完了（ずっと～している）＋ since",
 prob("Mike was sick in bed last Sunday. He is still sick in bed now.<br>Mike has been sick in bed (　　　) last Sunday.") +
 askline("この前の日曜日に病気 ＋ 今も病気 ＝ 日曜日<b>から</b>ずっと病気。has been ～ は「ずっと～している」。") +
 tbl(["語", "後ろに来るもの", "例"], [[">since", "<b>始まった時</b>（～から）", "since last Sunday ／ since 2020"], ["for", "<b>期間の長さ</b>（～の間）", "for three days ／ for a week"]]) +
 ans("since") +
 miss("for にしない。last Sunday は「長さ」ではなく「<b>始まった時</b>」なので since。from は現在完了の文ではふつう使わない。"))

q4 = qcard(4, "(4)", "", "cost less money ＝ cheaper（より安い）",
 prob("A bottle of water costs less money than orange juice.<br>A bottle of water is (　　　) than orange juice.") +
 askline("上：水はオレンジジュースより<b>お金がかからない</b>。下：is（　）than → <b>形容詞の比較級</b>。") +
 chunks([("水", "water", 1), ("＜", "ねだん", 0), ("オレンジジュース", "orange juice", 3)]) +
 bub("お金がかからない ＝ <b>安い</b>（cheap）。than があるので比較級 <b>cheaper</b>。") +
 ans("cheaper") +
 miss("cheap のままにしない（than の前は比較級）。less は is less than ～ となり「水はジュースより少ない」で意味が変わる。"))

D3 = {"n": 3, "title": "書きかえ（同じ意味の文）", "pt": "", "head": HEAD, "qs": [q1, q2, q3, q4]}
