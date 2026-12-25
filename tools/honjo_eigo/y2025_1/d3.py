# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "上の文と下の文は<b>ほぼ同じ意味</b>。① 2つの文で<b>同じ所</b>に線を引く　② 残った部分どうしをくらべる　③ 下の文の（　）の前後の語に合う形にする。")

q1 = qcard(1, "(1)", "", "3人をくらべる → 最上級",
 prob("次の各組の英文がほぼ同じ意味を表す文になるように、（　）内に入る最も適切な1語を書きなさい。<br>Fred is taller than Jim, but is shorter than Peter.<br>Peter is the (　　　) of the three boys.") +
 askline("3人の背の順をならべる。the （　） of the three ＝「3人の中で<b>いちばん</b>～」。") +
 chunks([("Jim", "低い", 0), ("＜", "", 0), ("Fred", "まん中", 1), ("＜", "", 0), ("Peter", "いちばん高い", 4)]) +
 steps(["Fred is taller than Jim → フレッドはジムより高い。", "(Fred) is shorter than Peter → フレッドはピーターより低い ＝ <b>ピーターがいちばん高い</b>。",
        "the ＋ <b>最上級</b> ＋ of the three → tall の最上級は <b>tallest</b>。"], cap="考え方") +
 ans("tallest") +
 miss("taller（比較級）のままにしない。前に <b>the</b>、後ろに <b>of the three</b> があれば最上級（-est）。"))

q2 = qcard(2, "(2)", "", "both A and B（AもBも両方）",
 prob("Mary and Jane like swimming.<br>(　　　) Mary and Jane like swimming.") +
 askline("下の文は Mary and Jane の<b>前</b>に1語。and とセットで使う語は？") +
 chunks([("Both", "両方とも", 4), ("Mary", "メアリー", 1), ("and", "と", 4), ("Jane", "ジェーン", 1), ("like swimming.", "水泳が好き", 2)]) +
 bub("<b>both A and B</b> ＝「AもBも<b>両方とも</b>」。2人とも水泳が好き、という意味を強める。") +
 ans("Both") +
 miss("文のはじめなので<b>大文字</b> B で書く。either A or B（AかBのどちらか）とまちがえない。"))

q3 = qcard(3, "(3)", "", "belong to me ＝ mine（私のもの）",
 prob("This book belongs to me.<br>This book is (　　　).") +
 askline("belong to ～ ＝「～のものである」。「私<b>のもの</b>」を1語で言うと？") +
 tbl(["～は", "～の", "～を・に", "<b>～のもの</b>"], [["I", "my", "me", "<b>mine</b>"], ["you", "your", "you", "yours"], ["he", "his", "him", "his"], ["she", "her", "her", "hers"]]) +
 chunks([("This book", "この本は", 1), ("belongs to me", "私のものだ", 2), ("＝", "", 0), ("is", "～だ", 0), ("mine", "私のもの", 4)]) +
 ans("mine") +
 miss("This book is <b>my</b>. は×（my の後ろには名詞がいる）。me も×。「私のもの」は mine。"))

q4 = qcard(4, "(4)", "", "each other（おたがい）",
 prob("I help my brother, and he also helps me.<br>We help (　　　) other.") +
 askline("私は弟（兄）を助け、彼も私を助ける ＝ 2人は<b>おたがいに</b>助け合う。") +
 chunks([("I", "私", 1), ("⇄", "助ける", 4), ("my brother", "兄・弟", 1)]) +
 bub("<b>each other</b> ＝「おたがい（に・を）」。2語で1つのまとまり。other の前に入るのは <b>each</b>。") +
 ans("each") +
 miss("help <b>with</b> each other とはしない。help each other で「おたがい<b>を</b>助ける」。one another も同じ意味だが、ここは other があるので each。"))

D3 = {"n": 3, "title": "書きかえ（同じ意味の文）", "pt": "", "head": HEAD, "qs": [q1, q2, q3, q4]}
