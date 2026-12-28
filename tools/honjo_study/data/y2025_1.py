# -*- coding: utf-8 -*-
"""DS＝書く問題のまちがいの選択肢、OS＝並べかえの英文（スラッシュ訳）、W＝大問3〜5で覚える単語、CHK＝覚えるチェッカー（熟語・連語・文法）"""
J, G = "熟語・連語", "文法"
DS = {(1, 3): ["first", "high", "best"], (3, 1): ["taller", "tall", "higher"], (3, 2): ["Both of", "Each", "All"], (3, 3): ["my", "me", "I"], (3, 4): ["an", "every", "both"]}
OS = {(1, 5): ("I felt nervous / while riding the elevator, / but it didn't take long.", "私は不安だった / エレベーターに乗っている間、 / でも長くはかからなかった。"),
      (4, 1): ("I want Ms. Yamamoto / to teach me math.", "私は山本先生に～してほしい / 私に数学を教えることを。"), (4, 2): ("You must take off / your shoes here.", "ぬがなければいけない / ここでくつを。"),
      (4, 3): ("My father is good at / making pizza.", "私の父は～が得意だ / ピザを作ることが。"), (4, 4): ("No one could solve / the problem.", "だれも解決できなかった / その問題を。")}
W = {3: [("belong to ～", "～のものだ・～に属する"), ("both", "両方とも"), ("each other", "おたがい")], 4: [("take off ～", "～をぬぐ"), ("be good at ～ing", "～するのが得意だ"), ("solve", "解決する"), ("no one", "だれも～ない")],
     5: [("volleyball practice", "バレーボールの練習"), ("delicious", "とてもおいしい"), ("faster", "もっと速く"), ("tongue", "舌"), ("forget", "わすれる"), ("be late for ～", "～におくれる"), ("piano lesson", "ピアノのレッスン")]}
CHK = [
 (J, "count down the days の意味は？", "指おり数えて待つ", ["日にちをわすれる", "何日もねむる", "毎日数を習う"], "I was counting down the days.", "私は指おり数えて待っていた。", "日本語の「カウントダウン」と同じ"),
 (J, "at first の意味は？", "はじめは", ["ついに", "一番に", "すぐに"], "The shop owners were disappointed at first.", "店の主人たちは、はじめはがっかりした。", "but now（でも今は）とよくいっしょに出る"),
 (J, "bright and early の意味は？", "朝早く", ["明るい部屋で", "とてもねむく", "夜おそく"], "I woke up bright and early to catch the train.", "電車に乗るために、朝早く起きた。", "決まった言い方"),
 (J, "ten times as large as ～ の意味は？", "～の10倍の大きさ", ["～より10だけ大きい", "～と10回同じ", "～の10分の1の大きさ"], "a population about ten times as large as my hometown", "私の町の約10倍の人口", "times ＝ ～倍"),
 (J, "be afraid of ～ の意味は？", "～がこわい", ["～がほしい", "～に強い", "～を待つ"], "I'm afraid of high places.", "私は高い所がこわい。", ""),
 (J, "take off ～ の意味は？", "～をぬぐ", ["～を着る", "～を持って行く", "～をとりかえる"], "You must take off your shoes here.", "ここではくつをぬがなければいけません。", "反対は put on（着る・はく）"),
 (J, "a cat's tongue の意味は？（この対話で）", "ねこ舌", ["ネコの声", "ネコの手", "ネコのえさ"], "I have a cat's tongue.", "ぼくはねこ舌なんだ。", "tongue ＝ 舌"),
 (J, "Why not? の意味は？", "どうして（だめなの）？", ["いつですか？", "何ですか？", "だれのですか？"], "I can't have it now. — Why not?", "今は飲んでいられない。— どうして？", "「～ない」の文に返す"),
 (G, "I want Ms. Yamamoto (　) me math.", "to teach", ["teach", "teaching", "teaches"], "I want Ms. Yamamoto to teach me math.", "山本先生に数学を教えてもらいたい。", "want ＋ 人 ＋ to ～ ＝ 人に～してほしい"),
 (G, "My father is good at (　) pizza.", "making", ["make", "to make", "makes"], "My father is good at making pizza.", "私の父はピザを作るのが得意だ。", "at のあとは ～ing"),
 (G, "Peter is the (　) of the three.", "tallest", ["taller", "tall", "most tall"], "Peter is the tallest of the three boys.", "ピーターは3人の中でいちばん背が高い。", "the ＋ -est ＋ of the three"),
 (G, "This book is (　).　「私のもの」", "mine", ["my", "me", "I"], "This book is mine.", "この本は私のものだ。", "mine ＝ my book"),
 (G, "We help (　) other.　「おたがい」", "each", ["an", "every", "one"], "We help each other.", "私たちはおたがいを助け合う。", "each other でセット"),
 (G, "It is (　) most famous buildings.　「とても有名な建物の1つ」", "one of the", ["one the", "the one", "a one of"], "one of the most famous buildings in the world", "世界でとても有名な建物の1つ", "one of ＋ 2つ以上の形"),
]
