# -*- coding: utf-8 -*-
"""2026年度 第1回：大問3 の英文（スラッシュ訳）・文法の図解・覚えるチェッカーの問題"""
from zu import *

# 大問3 の英文（答えを入れた形）。「英語 / 英語」と「和訳 / 和訳」は同じ数に区切る。{{ }} は答えの語
S3 = [
    ("{{Thursday}} is / between Wednesday and Friday.", "木曜日は / 水曜日と金曜日の間にある。"),
    ("We {{visited}} Kyoto / on our school trip / last year.", "私たちは京都を訪れた / 修学旅行で / 去年。"),
    ("There were {{many children}} / on the bus.", "たくさんの子どもたちがいた / バスに。"),
    ("He has been sick in bed / {{for}} a week.", "彼はずっと病気で寝ている / 1週間。"),
    ("In Japan, / you need to take {{off}} your shoes / before entering the house.", "日本では / くつをぬぐ必要がある / 家に入る前に。"),
]
W3 = [("between A and B", "ビトゥイーン", "AとBの間"), ("school trip", "スクール トリップ", "修学旅行"), ("visit", "ヴィズィット", "訪れる"),
      ("children", "チルドレン", "子どもたち（child の複数形）"), ("sick in bed", "スィック", "病気で寝ている"), ("take off", "テイク オフ", "ぬぐ"),
      ("enter", "エンタァ", "入る")]

ZU = {
 (3, 1): zukai(
    cap("曜日は<b>順番</b>で覚える。月曜から1つずつ右へ。") +
    strip([("Mon.", "月", "g"), ("Tue.", "火", "g"), ("Wed.", "水", "b"), ("Thu.", "木 ← ここ", "r"), ("Fri.", "金", "b"), ("Sat.", "土", "g"), ("Sun.", "日", "g")]),
    cap("between A and B ＝ A と B の<b>間</b>") +
    strip([("Wednesday", "A", "b"), ("（　　）", "間", "r"), ("Friday", "B", "b")]),
    vs(("🔥", "<b>Tu</b>esday", "火曜日（チューズデイ）", ""), ("🌳", "<b>Th</b>ursday", "木曜日（サーズデイ）", "")) +
    say("Tu ＝ 火、Th ＝ 木。最初の2文字で見分ける。")),
 (3, 2): zukai(
    cap("（　）のすぐ後ろに <b>Kyoto（場所）</b>。間に何もない！") +
    blocks([("We", "だれが", "w"), ("（　　）", "した", "r"), ("Kyoto", "場所", "o")]),
    cap("「行く・来る・着く」は、場所の前に<b>小さい語</b>（to / in）が要る") +
    blocks([("went", "行った", "g"), ("to", "～へ", "y"), ("Kyoto", "場所", "o")], "×") +
    blocks([("came", "来た", "g"), ("to", "～へ", "y"), ("Kyoto", "場所", "o")], "×") +
    blocks([("arrived", "着いた", "g"), ("in", "～に", "y"), ("Kyoto", "場所", "o")], "×") +
    blocks([("visited", "訪れた", "r"), ("Kyoto", "場所", "o")], "○"),
    say("visit は場所と<b>じかに</b>くっつく。visit to Kyoto とは言わない。", "🧲")),
 (3, 3): zukai(
    cap("were ＝ 主語が<b>2人以上</b>のときの形 → 名詞も2人以上の形") +
    vs(("🧒", "child", "子ども 1人", "×"), ("🧒🧒🧒", "children", "子どもたち（2人以上）", "○")),
    cap("「たくさんの」は2種類。<b>数えられるか</b>で分ける") +
    vs(("🍎🍎🍎　🧒🧒🧒", "many ＋ 数えられる", "many apples ／ many children", "○"), ("💧🥛", "much ＋ 数えられない", "much water ／ much milk", "")),
    blocks([("There were", "～がいた（2人以上）", "b"), ("many", "たくさんの", "r"), ("children", "子どもたち", "r"), ("on the bus", "バスに", "g")]) +
    say("数えられる → many、数えられない → much")),
 (3, 4): zukai(
    cap("has been ～ ＝ 前から今まで<b>ずっと</b>～している") +
    timeline(spans=[(10, 95, "ずっと病気で寝ている", "b")], left="1週間前", right="今"),
    cap("<b>for</b> ＋ 長さ（どのくらいの間）") +
    timeline(spans=[(10, 95, "for a week（1週間）", "r")], left="", right="今"),
    cap("<b>since</b> ＋ 始まった時（いつから）") +
    timeline(marks=[(10, "since Monday（月曜から）", "o")], spans=[], left="", right="今") +
    say("a week は<b>長さ</b> → for。始まりの日なら since。", "⏱")),
 (3, 5): zukai(
    cap("off ＝ <b>はなれる</b>、on ＝ <b>くっつく</b>") +
    vs(("👟↗️", "take {{off}}", "ぬぐ（足からはなれる）", "○"), ("👟↘️", "put on", "はく・着る（体にくっつく）", "")),
    cap("ほかの take ～ と区別する") +
    table(["形", "意味", "絵"], [["take {{off}}", "ぬぐ", "👟➡️🚪"], ["take away", "持ち去る", "📦🏃"], ["take back", "取りもどす・返品する", "🔙"], ["take down", "下ろす・書きとる", "⬇️📝"]]),
    say("take off ⇔ put on をセットで覚える。")),
 (4, 1): zukai(
    cap("日本語を<b>かたまり</b>に分けてから英語にする") +
    strip([("彼は", "He", "w"), ("孤独を感じ", "felt alone", "b"), ("そして", "and", "y"), ("わからなかった", "didn't know", "o"), ("何をすべきか", "what to do", "g")], arrows=False),
    cap("全部並べてから、（　）の中だけ数える") +
    slots([("felt", "4", "感じた"), ("alone", "1", "孤独に"), ("and", "2", "そして"), ("didn't", "3", "～しなかった"), ("know", "5", "わかる"), ("what", "6", "何を")]),
    say("3番目 ＝ and（2）、5番目 ＝ know（5）→ 2－5", "🎯")),
 (4, 5): zukai(
    cap("to ＋ 動詞 は3つの使い方。<b>どこにあるか</b>で見分ける") +
    vs(("🟰", "～すること", "is の後ろ・主語の場所<br>His dream <b>is to be</b> …", "○"), ("👈", "～するための", "名詞のすぐ後ろ<br>something <b>to eat</b>", ""), ("🎯", "～するために／～して", "動作・気持ちの後ろ<br>left <b>to study</b>／surprised <b>to hear</b>", "")),
    cap("本文の形：A is to ～ ＝ A は ～すること") +
    blocks([("the best thing", "いちばんよいこと", "b"), ("is", "＝", "g"), ("to start", "始めること", "r")]) +
    blocks([("His dream", "彼の夢", "b"), ("is", "＝", "g"), ("to be a player", "選手になること", "r")]),
    say("is のすぐ後ろの to ～ は「～すること」")),
 (5, 2): zukai(
    cap("まず骨組み「犬は 社交的な動物 である」") +
    blocks([("Dogs", "犬は", "b"), ("are", "である", "g"), ("social animals", "社交的な動物", "o")]),
    cap("「集団で生活する」は動物の説明 → <b>that</b> で後ろからつなぐ") +
    arrow("social animals", "that live in groups", "どんな動物？"),
    slots([("dogs", "2", "犬は"), ("are", "1", "である"), ("social animals", "6", "社交的な動物"), ("that", "7", "（説明）"), ("live", "4", "生活する"), ("in", "5", "～の中で"), ("groups", "3", "集団")]) +
    say("social animals は2語でも<b>1つ</b>と数える。3番目＝6、5番目＝4", "🎯")),
 (5, 6): zukai(
    cap("not A but B ＝ <b>A ではなく B</b>") +
    blocks([("not", "～ではなく", "g"), ("the leader", "A：リーダー", "w"), ("but", "そうではなく", "r"), ("your follower", "B：従う者", "o")]),
    vs(("👑❌", "A（リーダー）", "ちがう", ""), ("🐕✅", "B（従う者）", "本当はこっち", "○")) +
    say("not を見たら、後ろの but をさがす", "👀")),
}

# 覚えるチェッカー（単語は大問4・5の単語表から自動で作る。ここは熟語・連語・文法）
# (種類, 問題, 答え, [ほかの選択肢3つ], 例文, 例文の訳, ひとこと)
CHK = [
 ("熟語・連語", "take off ～ の意味は？", "～をぬぐ", ["～を持ち去る", "～を取りもどす", "～を下ろす"], "take off your shoes", "くつをぬぐ", "反対は put on（はく・着る）"),
 ("熟語・連語", "between A and B の意味は？", "AとBの間", ["AとBの前", "AかBのどちらか", "AもBも"], "between Wednesday and Friday", "水曜日と金曜日の間", ""),
 ("熟語・連語", "「ひとりで（家に）残される」は？", "be left alone", ["be left home", "be alone left", "leave alone be"], "Dogs are left alone at home.", "犬が家にひとりで残される。", "left は leave（残す）の過去分詞"),
 ("熟語・連語", "in silence の意味は？", "だまって", ["急いで", "いっしょに", "大声で"], "The two men walked in silence.", "2人はだまって歩いた。", "silence ＝ 静けさ"),
 ("熟語・連語", "depend on ～ の意味は？", "～しだいだ", ["～をこわす", "～を守る", "～を選ぶ"], "It depends on the bowl.", "それは入れ物しだいだ。", ""),
 ("熟語・連語", "be full of ～ の意味は？", "～でいっぱいだ", ["～がない", "～を待つ", "～がこわい"], "Every day was full of problems.", "毎日が問題だらけだった。", ""),
 ("熟語・連語", "not A but B の意味は？", "AではなくB", ["AもBも", "AかB", "AのあとでB"], "It is not the leader but your follower.", "それはリーダーではなく、あなたに従う者だ。", "not を見たら but をさがす"),
 ("熟語・連語", "what to do の意味は？", "何をすべきか", ["どうやってするか", "いつするか", "何をしたか"], "He didn't know what to do.", "彼は何をすべきかわからなかった。", "疑問詞 ＋ to ～"),
 ("熟語・連語", "as much as you want の意味は？", "好きなだけ", ["少しだけ", "もっと速く", "いつでも"], "You can play with your dog as much as you want.", "好きなだけ犬と遊べる。", ""),
 ("文法", "We (　) Kyoto last year.　「京都を訪れた」", "visited", ["went", "arrived", "came"], "We visited Kyoto.", "私たちは京都を訪れた。", "visit の後ろは場所がじかに来る（to がいらない）"),
 ("文法", "There were (　) on the bus.", "many children", ["much children", "many child", "little child"], "There were many children on the bus.", "バスにたくさんの子どもたちがいた。", "数えられる名詞 → many"),
 ("文法", "He has been sick (　) a week.", "for", ["since", "from", "in"], "He has been sick for a week.", "彼は1週間ずっと病気だ。", "for ＋ 長さ、since ＋ 始まった時"),
 ("文法", "He has been sick (　) last Monday.", "since", ["for", "during", "in"], "He has been sick since last Monday.", "彼はこの前の月曜からずっと病気だ。", "since ＋ 始まった時"),
 ("文法", "His dream is to be a player. の to be の意味は？", "～になること", ["～になるために", "～になるための", "～になって"], "His dream is to be a professional baseball player.", "彼の夢はプロ野球選手になることだ。", "is の後ろの to ～ ＝ ～すること"),
 ("文法", "something hot to eat の to eat の意味は？", "食べるための", ["食べること", "食べるために", "食べて"], "Can I have something hot to eat?", "何か温かい食べ物をもらえますか。", "名詞のすぐ後ろの to ～ ＝ ～するための"),
 ("文法", "Dogs are social animals (　) live in groups.", "that", ["what", "who are", "and are"], "Dogs are social animals that live in groups.", "犬は集団で生活する社交的な動物だ。", "that ＋ 動詞 で前の名詞を説明"),
 ("単語", "Thursday は何曜日？", "木曜日", ["火曜日", "水曜日", "土曜日"], "Thursday is between Wednesday and Friday.", "木曜日は水曜日と金曜日の間。", "Tu ＝ 火、Th ＝ 木"),
]
