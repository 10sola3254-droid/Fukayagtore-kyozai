# -*- coding: utf-8 -*-
"""2024年度 第1回"""
from zu import *

S3 = [
    ("The cat {{called}} Tama / is lying under the table.", "タマと呼ばれるネコが / テーブルの下で寝そべっている。"),
    ("{{Will}} you tell me more / about the accident?", "もっと話してくれませんか / その事故について。"),
    ("I {{was watching}} TV / when my father came home.", "私はテレビを見ていた / 父が帰ってきたとき。"),
    ("I am {{too}} tired / to study hard.", "私は疲れすぎて / 一生けんめい勉強できない。"),
    ("I will give {{you a camera}} / on your birthday.", "あなたにカメラをあげる / あなたの誕生日に。"),
]
W3 = [("call A B", "コール", "AをBと呼ぶ"), ("lie - lying", "ライイング", "横になる・寝そべる"), ("Will you ～?", "ウィル", "～してくれませんか"), ("accident", "アクスィデント", "事故"),
      ("come home", "カム ホウム", "帰宅する"), ("too ～ to …", "トゥー", "～すぎて…できない"), ("tired", "タイアド", "疲れた"), ("give 人 もの", "ギヴ", "人にものをあげる")]

ZU = {
 (3, 1): zukai(
    cap("The cat を<b>後ろから</b>説明する。ネコは「呼ぶ」側？「呼ばれる」側？") +
    arrow("The cat", "called Tama", "どんなネコ？"),
    vs(("🗣", "人が call する", "呼ぶ側", ""), ("🐱", "ネコは call される", "呼ばれる側 → called（過去分詞）", "○")),
    blocks([("The cat called Tama", "主語のかたまり", "b"), ("is lying", "寝そべっている", "o"), ("under the table", "テーブルの下", "g")]) +
    say("名詞 ＋ 過去分詞 ＝「～された（呼ばれる）名詞」")),
 (3, 2): zukai(
    cap("お願いの文。文の最後は ?（疑問文）") +
    table(["はじめ", "意味"], [["{{Will you}} ～?", "🙏 ～してくれませんか（たのむ）"], ["Shall I ～?", "～しましょうか（申し出る）"], ["May I ～?", "～してもいいですか（許可）"], ["Why ～?", "なぜ（理由）"]]),
    blocks([("Will you", "してくれませんか", "r"), ("tell me more", "もっと話す", "o"), ("about the accident?", "事故について", "g")]) +
    say("「あなたが～してくれる？」→ Will you ～?")),
 (3, 3): zukai(
    cap("父が帰ってきた<b>とき</b>、その<b>最中</b>だったこと") +
    timeline(marks=[(60, "父が帰ってきた", "r")], spans=[(20, 95, "テレビを見ていた（最中）", "b")], left="", right="そのあと"),
    blocks([("I", "私は", "b"), ("was", "過去", "r"), ("watching", "～ing", "r"), ("TV", "テレビを", "o")]),
    say("過去進行形 ＝ was ／ were ＋ ～ing（～していた）")),
 (3, 4): zukai(
    cap("too ～ to … ＝ <b>～すぎて…できない</b>") +
    blocks([("I am", "私は", "b"), ("too tired", "疲れすぎて", "r"), ("to study hard", "一生けんめい勉強できない", "o")]),
    vs(("😵", "too tired to study", "疲れすぎて勉強できない", "○"), ("😴", "very tired", "とても疲れている（to … とはつながらない）", "")),
    say("後ろに to ～ があれば too")),
 (3, 5): zukai(
    cap("give は「<b>人 ＋ もの</b>」の順にならべられる") +
    blocks([("give", "あげる", "g"), ("you", "人", "b"), ("a camera", "もの", "o")], "○") +
    blocks([("give", "あげる", "g"), ("a camera", "もの", "o"), ("to you", "to ＋ 人", "b")], "○"),
    vs(("🎁", "give you a camera", "人 ＋ もの", "○"), ("❌", "a camera for you ／ a camera you", "この形では give につながらない", "×")) +
    say("人を後ろにするなら to が要る（give a camera to you）")),
 (4, 4): zukai(
    cap("want ＋ 人 ＋ to ～ ＝ <b>人に～してほしい</b>") +
    blocks([("want", "ほしい", "g"), ("them", "人", "b"), ("to eat", "食べること", "r"), ("the elephant", "象を", "o")]),
    cap("過去の否定 → did not want") +
    slots([("did", "1", ""), ("not", "3", "～ない"), ("want", "7", "ほしい"), ("them", "5", "彼らに"), ("to", "6", ""), ("eat", "2", "食べる"), ("the elephant", "4", "象を")]) +
    say("3番目＝want（7）、5番目＝to（6）→ 7－6", "🎯")),
 (4, 5): zukai(
    cap("some animals（<b>動物</b>）を後ろの文で説明する") +
    arrow("some animals（動物）", "which would cut the skin", "どんな動物？"),
    table(["前の名詞", "使う語"], [["🧑 人", "who"], ["🐆 もの・動物", "{{which}}"], ["🧑＋の", "whose"]]),
    say("動物は人ではない → which")),
 (5, 4): zukai(
    cap("骨組み「積雲は ふくらんだ雲 です」") +
    blocks([("Cumulus clouds", "積雲は", "b"), ("are", "です", "g"), ("puffy clouds", "ふくらんだ雲", "o")]),
    cap("「綿の玉のように見える」は雲の説明 → that でつなぐ") +
    arrow("puffy clouds", "that look like balls of cotton", "どんな雲？"),
    slots([("are", "1", "です"), ("puffy clouds", "6", "ふくらんだ雲"), ("that", "7", "（説明）"), ("look", "4", "見える"), ("like", "3", "～のように"), ("balls", "2", "玉"), ("of", "5", "～の")]) +
    say("3番目＝that（7）、5番目＝like（3）→ 7－3", "🎯")),
}

CHK = [
 ("熟語・連語", "look for ～ の意味は？", "～をさがす", ["～を見る", "～の世話をする", "～を待つ"], "The jackal was looking for food.", "ジャッカルは食べ物をさがしていた。", "look at ＝ 見る"),
 ("熟語・連語", "Will you ～? の意味は？", "～してくれませんか", ["～しましょうか", "～してもいいですか", "なぜ～？"], "Will you tell me more about the accident?", "事故についてもっと話してくれませんか。", ""),
 ("熟語・連語", "too tired to study の意味は？", "疲れすぎて勉強できない", ["勉強して疲れた", "とても疲れたが勉強した", "勉強すると疲れない"], "I am too tired to study hard.", "疲れすぎて一生けんめい勉強できない。", "too ～ to …"),
 ("熟語・連語", "be about to ～ の意味は？", "まさに～しようとしている", ["～について話す", "～のまわりにいる", "～しそうにない"], "The leopard was about to eat its meat.", "ヒョウはまさに肉を食べようとしていた。", ""),
 ("熟語・連語", "in order to ～ の意味は？", "～するために", ["～の順番に", "～を命令して", "～のかわりに"], "In order to eat the meat, the jackal needed some animals.", "肉を食べるために、ジャッカルには動物が必要だった。", ""),
 ("文法", "The cat (　) Tama is lying under the table.", "called", ["to call", "was called", "which called"], "The cat called Tama is lying under the table.", "タマと呼ばれるネコがテーブルの下で寝そべっている。", "名詞 ＋ 過去分詞"),
 ("文法", "I (　) TV when my father came home.", "was watching", ["has watched", "is watching", "will watch"], "I was watching TV when my father came home.", "父が帰ってきたとき、私はテレビを見ていた。", "過去進行形"),
 ("文法", "I will give (　) on your birthday.", "you a camera", ["a camera for you", "a camera with you", "a camera you"], "I will give you a camera on your birthday.", "誕生日にカメラをあげる。", "give 人 もの"),
 ("文法", "The jackal did not want them (　) the elephant.", "to eat", ["eat", "eating", "ate"], "The jackal did not want them to eat the elephant.", "ジャッカルは彼らに象を食べてほしくなかった。", "want 人 to ～"),
 ("文法", "some animals (　) would cut the skin", "which", ["what", "whom", "whose"], "Some animals which would cut the tough skin came.", "かたい皮を切ってくれる動物が来た。", "動物 → which"),
 ("文法", "puffy clouds that look (　) balls of cotton", "like", ["as", "to", "for"], "Cumulus clouds are puffy clouds that look like balls of cotton.", "積雲は綿の玉のように見えるふくらんだ雲だ。", "look like ～ ＝ ～のように見える"),
]
