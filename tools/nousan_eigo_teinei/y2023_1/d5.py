# -*- coding: utf-8 -*-
from nt import *
import nt
s = Src(nt.KEY, 5)

HEAD = daimon2(5, "長文（説明文：オーストラリアの野生のラクダ）",
    "オーストラリアには、世界でいちばん多くの<b>野生のラクダ</b>がいる。19世紀に連れてこられ、暑い砂漠で荷物を運んだ。1920年代に<b>車</b>がふえて必要なくなり、砂漠に放されて数がふえた。"
    "今は木や農地をあらすので、政府が数を<b>へらそう</b>としている、という説明文。",
    [("問1", "more … than any other の意味", 2), ("問2", "中西部でラクダが使われた理由", 2), ("問3", "to carry と同じ使い方の to", 1), ("問4", "（㋒）もう～されなくなった", 3),
     ("問5", "並べかえ（3番目と5番目）", 1), ("問6", "（㋔）not ～ problems", 2), ("問7", "政府が数をへらしたい理由", 2)],
    extra=dougu("本文の地図（日本語で）", pm(s) + "<p>時の言葉（19th century・1920s・Now）で段落が分かれる。問題の時で読む段落を決める。</p>"))

q1 = (qhead("大問5 問1", "more … than any other の意味", "") + mondai(s.prob(1)) +
 yaru("下線部「オーストラリアには、<b>ほかのどの国よりも多く</b>の野生のラクダがいる」と近い意味の文を選ぶ。") +
 dougu("比較級 ＋ than any other ＝ いちばん", dt(["言い方", "意味"], [["more … than any other country", "ほかのどの国よりも多い"], ["<span class='r'>the largest number</span>", "<span class='r'>いちばん多い</span>"]])) +
 first("下線部を「いちばん」に言いかえる。", "ほかのどの国よりも多い ＝ いちばん多い。") +
 step(1, "下線部", pm(s, 0) + sen(s.S("In fact"), "!1 *2", "実は、オーストラリアには世界のほかのどの国よりも多くの野生のラクダがいる。")) +
 step(2, "選択肢を消す", oxs(s, 1)) +
 kotae("③", note="オーストラリアが世界でいちばん多い") +
 machi(["④ smallest にする。→ smallest は「いちばん少ない」。more（多い）とは逆。"]))

q2 = (qhead("大問5 問2", "中西部でラクダが使われた理由", "") + mondai(s.prob(2)) +
 yaru("ラクダがオーストラリアの<b>中西部（砂漠）</b>で使われた理由を選ぶ。") +
 dougu("Because of this ＝ このため（this ＝ すぐ前の文）", "<p>理由は、Because of this の<b>すぐ前の文</b>にある。数字は<b>単位</b>まで確かめる（70 kilometers a day ＝ 1日に70キロ）。</p>") +
 first("Because of this のすぐ前の文を読む。", "ラクダができることが書いてある。") +
 step(1, "すぐ前の文と、次の文", pm(s, 1) + sen(s.S("Camels can travel"), "!0 !1", "ラクダは1日に70キロまで進めて、長い間水なしで生きられる。") +
  sen(s.S("Because of this"), "*0 ^2", "このため、人々は中部・西部の砂漠でよくラクダを使った。") +
  sen(s.S("The weather is very hot and dry"), "!0", "そこはとても暑くて乾いている。") +
  "<p>暑くて乾いた砂漠でも、長く歩けて水なしで平気 ＝ <b>過酷な環境でも働ける</b>。</p>") +
 step(2, "選択肢を消す", oxs(s, 2)) +
 kotae("②", note="過酷な環境でも働くことができたから") +
 machi(["④にする。→ 70は「70<b>キロ</b>（1日に）」。70日ではない。数字は単位まで読む。"]))

q3 = (qhead("大問5 問3", "to carry と同じ使い方の to", "") + mondai(s.prob(3)) +
 yaru("本文の to carry は「運ぶ<b>ために</b>」。同じ「～するために」の to を選ぶ。") +
 dougu("to ＋ 動詞 の3つの意味",
  dt(["意味", "見分け方", "例"], [["～すること", "is・It is ～ のあと", "his dream was <b>to be</b> ～"],
                              ["～するための", "名前（nothing など）のすぐ後ろ", "nothing <b>to do</b>"],
                              ["<span class='r'>～するために</span>", "「なぜ？」の答えになる", "studied hard <b>to pass</b> the test"]])) +
 first("本文の to carry の文を「なぜ使った？」と聞いてみる。", "答えが「運ぶため」→「～するために」。") +
 step(1, "本文の to carry", pm(s, 1) + sen(s.S("They rode the camels"), "*1", "人々はラクダに乗り、長い距離を品物を運ぶためにラクダを使った。")) +
 step(2, "選択肢の to を「なぜ？」で確かめる", oxs(s, 3)) +
 kotae("④", note="テストに合格するために一生けんめい勉強した") +
 machi(["② was to be にする。→ was のあとの to は「～すること」。「なぜ？」の答えになるのは④。"]))

q4 = (qhead("大問5 問4", "（㋒）もう～されなくなった", "") + mondai(s.prob(4)) +
 yaru("「車やトラックがふえた。<b>だから</b>ラクダはもう（㋒）されなくなった」の（㋒）を選ぶ。") +
 dougu("so（だから）の前が理由、後ろが結果", "<p>車で運べる → ラクダは<b>必要</b>なくなった → だから砂漠に放された（次の文）。</p>") +
 first("（㋒）の文の前半（so の前）と、次の文を読む。", "理由と結果の両方とつながる語を選ぶ。") +
 step(1, "（㋒）の文と次の文", pm(s, 2) + sen(s.S("At that time"), "^1 *2", "そのころ、車やトラックがふつうになってきたので、ラクダはもう（㋒）されなくなった。") +
  sen(s.S("Most of them were"), "!0", "ほとんどのラクダは、持ち主によって砂漠に放された。")) +
 step(2, "選択肢を消す", oxs(s, 4)) +
 kotae("④　needed", note="必要とされた") +
 machi(["③ loved にする。→ 車がふえたことと関係がない。運ぶ仕事が車にかわった → needed。"]))

q5 = (qhead("大問5 問5", "並べかえ（3番目と5番目）", "") + mondai(s.prob(5)) +
 yaru("日本文「現在オーストラリアには<b>およそ100万頭</b>の野生のラクダが<b>生息している</b>」に合わせて6つを並べ、3番目と5番目を答える。") +
 dougu("there are ＋ 名前 ＋ ～ing", tiles([("there are now", "今～がいる", 4), ("about one million", "およそ100万頭の", 3), ("wild camels", "野生のラクダ", 1, "名前"), ("living in", "～に住んでいる", 2, "説明")]) +
  "<p>about（およそ）は数字の<b>前</b>。living は wild camels を<b>後ろ</b>から説明する。</p>") +
 first("there のあとに are now を置く。", "「～がいる」＝ there are。") +
 step(1, "かたまりを作る", tiles([("are now", "2", 4), ("about", "1 およそ", 3), ("one million", "5 100万", 3), ("wild camels", "6 野生のラクダ", 1), ("living", "4 住んでいる", 2), ("in", "3", 2)])) +
 step(2, "全部並べてから数える",
  boxes([("there", "", "fix"), ("are now", "2", "a"), ("about", "1", "a"), ("one million", "5", "a"), ("wild camels", "6", "a"), ("living", "4", "a"), ("in", "3", "a"), ("Australia", "", "fix")]) +
  "<p>3番目 ＝ <span class='r'>one million（5）</span>、5番目 ＝ <span class='r'>living（4）</span> → 5－4。</p>") +
 kotae("④　5－4", ["there are now about one million wild camels living in Australia"]) +
 machi(["about を one million の後ろに置く。→ about（およそ）は数字の<b>前</b>。"]))

q6 = (qhead("大問5 問6", "（㋔）not ～ problems", "") + mondai(s.prob(6)) +
 yaru("「ラクダが少なかったころは、（㋔）問題を起こさなかった」の（㋔）を選ぶ。") +
 dougu("数えられる名前には many・few", dt(["語", "使う名前"], [["<span class='r'>many</span>・few", "<span class='r'>数えられる</span>（problems）"], ["much・little", "数えられない（water）"]]) +
  "<p>not many ＝ あまり～ない。few は not と重ねると意味が反対になる。</p>") +
 first("（㋔）の後ろの problems を見る。", "s がついている → 数えられる → many か few。") +
 step(1, "（㋔）の文", pm(s, 3) + sen(s.S("In the past"), "^1 *2", "昔、ラクダが少なかったころは、（㋔）問題を起こさなかった。")) +
 step(2, "選択肢を消す", oxs(s, 6)) +
 kotae("③　many", note="not many ＝ あまり～ない") +
 machi(["④ much にする。→ problems は数えられる名前。much は数えられない名前用。"]))

q7 = (qhead("大問5 問7", "政府が数をへらしたい理由", "") + mondai(s.prob(7)) +
 yaru("オーストラリア政府がラクダの数を<b>へらしたい</b>理由を選ぶ。") +
 dougu("For these reasons ＝ これらの理由から（すぐ前の2文）", "<p>these reasons（これらの理由）は、<b>すぐ前の2つの文</b>に書いてある。</p>") +
 first("For these reasons の前の2文を読む。", "ラクダが起こしている問題が書いてある。") +
 step(1, "前の2文", pm(s, 3) + sen(s.S("Now, however"), "!2", "でも今は、ラクダは木や草をいためはじめている。") +
  sen(s.S("Also, when they move"), "!1 !2", "また、農地に移ると、牛や羊のための水を飲み、草を食べる。") +
  sen(s.S("For these reasons"), "*0")) +
 step(2, "選択肢を消す", oxs(s, 7)) +
 kotae("②", note="ラクダが環境や家畜に害を与えるのを防止するため") +
 machi(["④ 自動車がふえたため にする。→ 車がふえたのは1920年代の話（ラクダを放した理由）。今の理由ではない。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7]
