# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "上の文と下の文は<b>ほぼ同じ意味</b>。① 2つの文で<b>同じ所</b>に線を引く　② 残った部分どうしをくらべる　③ 下の文の（　）の前後の語に合う形にする。")

q1 = qcard(1, "(1)", "", "like A more than B ＝ like A better than B",
 prob("次の各組の英文がほぼ同じ意味になるように、（　）に入る最も適切な1語を書きなさい。<br>Masa likes apples more than oranges.<br>Masa likes apples (　　　) than oranges.") +
 askline("「オレンジ<b>より</b>りんごの<b>ほうが好き</b>」。than の前なので<b>比較級</b>が入る。") +
 chunks([("likes apples", "りんごが好き", 0), ("more", "もっと", 1), ("＝", "", 0), ("better", "もっと", 4), ("than oranges", "オレンジより", 2)]) +
 ans("better") +
 miss("like ～ very much の比較級は <b>better</b>（または more）。good・best にしない。「いちばん好き」は like ～ the <b>best</b>。"))

q2 = qcard(2, "(2)", "", "behind（後ろに）⇔ in front of（前に）",
 prob("Cathy is standing behind Jim.<br>Jim is standing in (　　　) of Cathy.") +
 askline("主語が<b>入れかわっている</b>。「キャシーはジムの<b>後ろ</b>」＝「ジムはキャシーの<b>前</b>」。") +
 chunks([("Jim", "ジム（前）", 4), ("←", "前　　後ろ", 0), ("Cathy", "キャシー（後ろ）", 1)]) +
 steps(["behind ～ ＝ ～の<b>後ろに</b>。", "反対は <b>in front of ～</b> ＝ ～の<b>前に</b>。in と of があるので front が入る。"], cap="考え方") +
 ans("front") +
 miss("in <b>the</b> front of ～ とはしない（「～の中の前のほう」という別の意味になる）。つづりは f-r-o-n-t。"))

q3 = qcard(3, "(3)", "", "きのうが日曜日 → 今日は？",
 prob("Yesterday was Sunday.<br>Today is (　　　).") +
 askline("きのう（Yesterday）が日曜日なら、今日（Today）は<b>次の曜日</b>。") +
 chunks([("Sunday", "日（きのう）", 1), ("→", "", 0), ("Monday", "月（今日）", 4), ("→", "", 0), ("Tuesday", "火（あした）", 0)]) +
 ans("Monday") +
 miss("曜日はいつも<b>大文字</b>で始める（monday は×）。前にもどって Saturday にしない。"))

q4 = qcard(4, "(4)", "", "It is … to ～ ＝ 動名詞（～ing）が主語",
 prob("It is important to study.<br>(　　　) is important.") +
 askline("「<b>勉強すること</b>は大切だ」。1語で「勉強すること」を表す形は？") +
 steps(["It is important to study. の It は形だけの主語。本当の主語は <b>to study</b>（勉強すること）。",
        "（　）は<b>1語</b>なので to study（2語）は入らない → <b>動名詞 Studying</b>（勉強すること）。"], cap="考え方") +
 chunks([("It is important", "大切だ", 1), ("to study", "勉強することは", 4), ("＝", "", 0), ("Studying", "勉強することは", 4), ("is important", "大切だ", 1)]) +
 ans("Studying") +
 miss("文のはじめなので<b>大文字</b> S で書く。Study（原形）のままでは主語にできない。つづりは study ＋ ing（y を i に変えない）。"))

D3 = {"n": 3, "title": "書きかえ（同じ意味の文）", "pt": "", "head": HEAD, "qs": [q1, q2, q3, q4]}
