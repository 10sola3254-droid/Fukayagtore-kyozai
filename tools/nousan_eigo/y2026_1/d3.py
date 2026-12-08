# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "水曜日と金曜日の間の曜日", "曜日の順番", "1"),
    (2, "（　）Kyoto ― 後ろに場所がすぐ来る動詞", "（　）のすぐ後ろに to がない", "2"),
    (3, "There were（　）― 「たくさんの子ども」", "were（複数）＋ 数えられる名詞", "3"),
    (4, "has been sick（　）a week ― 期間", "a week ＝ 期間の長さ", "4"),
    (5, "take（　）your shoes ― くつを「ぬぐ」", "take とセットの語", "5"),
])

q1 = qcard(1, "1", "", "曜日の順番",
 prob("(　　) is between Wednesday and Friday." + ch("① Monday", "② Saturday", "③ Thursday", "④ Tuesday")) +
 askline("between A and B ＝「AとBの<b>間</b>」。水曜日と金曜日の間の曜日。") +
 chunks([("Wednesday", "水曜日", 0), ("Thursday", "木曜日", 4), ("Friday", "金曜日", 0)]) +
 ans("③　Thursday") +
 ox([("①", "Monday 月曜日", "×", "順番がちがう", ""), ("②", "Saturday 土曜日", "×", "順番がちがう", ""),
     ("③", "Thursday 木曜日", "○", "○", "水 → <b>木</b> → 金"), ("④", "Tuesday 火曜日", "×", "順番がちがう", "")], head=("", "選択肢の意味", "", "理由")) +
 miss("Tuesday（火）と Thursday（木）はつづりが似ている。Thu ＝ 木（サーズデイ）。"))

q2 = qcard(2, "2", "", "visit ＋ 場所（to がいらない動詞）",
 prob("We (　　) Kyoto on our school trip last year." + ch("① arrived", "② came", "③ visited", "④ went")) +
 askline("（　）のすぐ後ろに Kyoto（場所）。<b>to や at なしで場所をすぐ置ける動詞</b>はどれか。") +
 bub("4つとも「行く・着く」の意味だが、<b>visit だけが後ろに場所をすぐ置ける</b>。ほかは to Kyoto ／ in Kyoto のように前置詞が必要。") +
 ans("③　visited") +
 ox([("①", "arrived 着いた", "×", "形が合わない", "arrive <b>in</b> Kyoto（in が必要）"), ("②", "came 来た", "×", "形が合わない", "come <b>to</b> Kyoto（to が必要）"),
     ("③", "visited 訪れた", "○", "○", "visit Kyoto（そのまま置ける）"), ("④", "went 行った", "×", "形が合わない", "go <b>to</b> Kyoto（to が必要）")], head=("", "選択肢の意味", "", "理由")) +
 miss("「京都に行った」の「行った」から went を選ばない。went なら went <b>to</b> Kyoto。"))

q3 = qcard(3, "3", "", "many ＋ 数えられる名詞の複数形",
 prob("There were (　　) on the bus." + ch("① few child", "② little child", "③ many children", "④ much children")) +
 askline("were（複数）に合う「<b>たくさんの子どもたち</b>」の形。") +
 steps(["were は主語が<b>2人以上</b>のときの形 → 名詞は複数形 <b>children</b>（child の複数形）。",
        "child は数えられる名詞 → 「たくさんの」は <b>many</b>。much は数えられない名詞（water など）に使う。"], cap="2つの手がかり") +
 ans("③　many children") +
 ox([("①", "few child", "×", "形が合わない", "child が単数（were と合わない）"), ("②", "little child", "×", "形が合わない", "little は数えられない名詞用。child も単数"),
     ("③", "many children", "○", "○", "many ＋ 複数形"), ("④", "much children", "×", "形が合わない", "much は数えられない名詞用")], head=("", "選択肢", "", "理由")) +
 miss("children はすでに複数形（childs とは言わない）。many と much の使い分けを確かめる。"))

q4 = qcard(4, "4", "", "現在完了 ＋ for ＋ 期間",
 prob("He has been sick in bed (　　) a week." + ch("① for", "② from", "③ in", "④ since")) +
 askline("has been（ずっと～している）＋（　）＋ a week（1週間＝<b>期間の長さ</b>）。") +
 tbl(["語", "後ろに来るもの", "例"], [[">for", "<b>期間の長さ</b>（～の間）", "for a week（1週間）"], ["since", "<b>始まった時</b>（～から）", "since last Monday（この前の月曜から）"]]) +
 ans("①　for") +
 ox([("①", "for ～の間", "○", "○", "for ＋ a week（期間）"), ("②", "from ～から", "×", "形が合わない", "has been と使わない"),
     ("③", "in ～の中に", "×", "形が合わない", "期間の「ずっと」を表さない"), ("④", "since ～から", "×", "形が合わない", "since の後ろは始まった時（last week など）")], head=("", "選択肢の意味", "", "理由")) +
 miss("「1週間<b>前から</b>」と考えて since を選ばない。a week は期間の長さなので for。"))

q5 = qcard(5, "5", "", "take off ＝ ぬぐ",
 prob("In Japan, you need to take (　　) your shoes before entering the house." + ch("① away", "② back", "③ down", "④ off")) +
 askline("家に入る前に、くつを「<b>ぬぐ</b>」。take とセットの語。") +
 ans("④　off") +
 ox([("①", "take away 持ち去る", "×", "意味が合わない", ""), ("②", "take back 返品する・取り戻す", "×", "意味が合わない", ""),
     ("③", "take down 下ろす・書き取る", "×", "意味が合わない", ""), ("④", "take off ぬぐ", "○", "○", "take off your shoes（くつをぬぐ）")], head=("", "選択肢の意味", "", "理由")) +
 miss("反対は put on（着る・はく）。take off ⇔ put on をセットで覚える。"))

D3 = dict(n=3, title="適語（句）選択", pt="", head=ASK + INTRO3, qs=[q1, q2, q3, q4, q5])
