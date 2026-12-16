# -*- coding: utf-8 -*-
"""2026年度 第2回"""
from zu import *

S3 = [
    ("{{May}} is / the fifth month of the year.", "5月は / 1年の5番目の月だ。"),
    ("I made a lot of friends / {{during}} my stay in Australia.", "私はたくさんの友だちができた / オーストラリアにいる間に。"),
    ("{{It rained}} a lot / last night.", "雨がたくさん降った / 昨夜。"),
    ("Your answer is different / from {{mine}}.", "あなたの答えはちがう / 私のものとは。"),
    ("\"How {{often}} do you go / to the movies?\" / \"Once a year.\"", "「どのくらいよく行くの / 映画に？」 / 「1年に1回。」"),
]
W3 = [("month", "マンス", "月（1月・2月の月）"), ("during ～", "デュアリング", "～の間に"), ("stay", "ステイ", "滞在"), ("rain", "レイン", "雨が降る・雨"),
      ("be different from ～", "ディファレント", "～とちがう"), ("mine", "マイン", "私のもの"), ("How often ～?", "オーフン", "どのくらいよく（何回）～？"), ("once a year", "ワンス", "1年に1回")]

ZU = {
 (3, 1): zukai(
    cap("1月から順に数える。<b>5番目</b>の月は？") +
    strip([("Jan.", "1月", "g"), ("Feb.", "2月", "g"), ("Mar.", "3月", "g"), ("Apr.", "4月", "b"), ("May", "5月 ← ここ", "r"), ("June", "6月", "b"), ("July", "7月", "g")]),
    vs(("🌸", "April", "4月（エイプリル）", ""), ("🎏", "May", "5月（メイ）", "○"), ("☔", "June", "6月（ジューン）", ""), ("🎋", "July", "7月（ジュライ）", "")) +
    say("the fifth ＝ 5番目。May はいちばん短い月の名前。")),
 (3, 2): zukai(
    cap("（　）の後ろは my stay（<b>名詞</b>：滞在）。文ではない") +
    blocks([("I made friends", "友だちができた", "w"), ("（　　）", "～の間に", "r"), ("my stay", "名詞", "o")]),
    timeline(spans=[(15, 80, "during my stay（滞在の間）", "r")], left="オーストラリアに来た", right="帰った"),
    vs(("⏳", "during ＋ 名詞", "during my stay<br>during the summer", "○"), ("🗣", "while ＋ 主語 ＋ 動詞", "while I stayed there", ""), ("👥", "among ＋ 3人以上", "among the students（～の間で）", "")) +
    say("名詞が来たら during、文（主語＋動詞）が来たら while", "⏳")),
 (3, 3): zukai(
    cap("天気の文は <b>It</b> で始める。It は「それ」と訳さない") +
    blocks([("It", "天気の主語", "b"), ("rained", "雨が降った", "r"), ("a lot", "たくさん", "g"), ("last night", "昨夜", "g")]),
    vs(("☔", "It rained.", "雨が降った（rain ＝ 雨が降る）", "○"), ("☔", "It was rainy.", "雨だった（rainy ＝ 雨の）", ""), ("❌", "It was rain.", "この言い方はしない", "×")),
    say("last night（昨夜）→ 過去形 rained")),
 (3, 4): zukai(
    cap("「私」の形は4つ。<b>場所</b>で使い分ける") +
    table(["形", "意味", "使う場所"], [["I", "私は", "文のはじめ"], ["my", "私の", "名詞の前（my answer）"], ["me", "私を・私に", "動詞・前置詞の後ろ"], ["{{mine}}", "{{私のもの}}", "1語で「私の～」（＝ my answer）"]]),
    arrow("mine", "my answer", "同じ意味") +
    blocks([("Your answer", "あなたの答え", "b"), ("is different from", "～とちがう", "g"), ("mine", "私の答え", "r")]),
    say("mine ＝ my ＋ 名詞。答えをくらべているので「私の答え」。")),
 (3, 5): zukai(
    cap("答えは Once a year（1年に1回）＝ <b>回数</b>") +
    blocks([("How often", "何回？", "r"), ("do you go to the movies?", "映画に行く", "w")]) + sent("Once a year.", "1年に1回。"),
    table(["How ～", "聞くこと", "答えの例"], [["How {{often}}", "🔁 回数（どのくらいよく）", "once a year ／ twice a week"], ["How long", "⏱ 長さ", "for two hours"], ["How many", "🔢 数", "three books"], ["How much", "💴 量・値段", "500 yen"]]),
    say("答えに once・twice・～times があれば How often", "🔁")),
 (4, 1): zukai(
    cap("（㋐）の<b>前</b>と<b>後ろ</b>を日本語にする") +
    vs(("😢", "前", "二度と歩けないかもしれない", ""), ("🦵✨", "後ろ", "脚を少し動かした", "")) + say("前と後ろが<b>反対</b> → However（しかし）", "↔️"),
    table(["つなぎの語", "前と後ろ"], [["{{However}}", "↔️ 反対（しかし）"], ["Also ／ In addition", "➕ 同じ向きを足す（また・さらに）"], ["For example", "👉 例をあげる（たとえば）"]])),
 (4, 4): zukai(
    cap("骨組み「人々は 始めた」") +
    blocks([("People", "人々は", "b"), ("started", "始めた", "g"), ("their own lemonade stands", "自分たちのスタンドを", "o")]),
    cap("「アレックスのことを聞いた」は people の説明 → <b>who</b> で people のすぐ後ろ") +
    arrow("People", "who heard about Alex", "どんな人々？"),
    slots([("People", "4", "人々は"), ("who", "7", "（説明）"), ("heard", "2", "聞いた"), ("about Alex", "1", "アレックスのことを"), ("started", "5", "始めた"), ("their own", "6", "自分たちの"), ("lemonade stands", "3", "スタンド")]) +
    say("3番目＝heard（2）、5番目＝started（5）→ 2－5", "🎯")),
 (5, 4): zukai(
    cap("骨組み「AIは 物事を 理解しない」") +
    blocks([("AI", "AIは", "b"), ("does not", "～しない", "g"), ("understand", "理解する", "o"), ("things", "物事を", "w")]),
    cap("like には「好き」のほかに「<b>～のように</b>」がある") +
    vs(("❤️", "I like dogs.", "好き", ""), ("🟰", "like humans do", "人間がするように", "○")),
    slots([("AI", "1", "AIは"), ("does", "2", ""), ("not", "5", "～しない"), ("understand", "7", "理解する"), ("things", "6", "物事を"), ("like", "4", "～のように"), ("humans", "3", "人間が")], cap_="最後の do は（　）の外にある") +
    say("3番目＝not（5）、5番目＝things（6）→ 5－6", "🎯")),
}

CHK = [
 ("熟語・連語", "during my stay の意味は？", "滞在の間に", ["滞在のあとに", "滞在の前に", "滞在のために"], "I made a lot of friends during my stay in Australia.", "オーストラリアにいる間にたくさん友だちができた。", "during ＋ 名詞"),
 ("熟語・連語", "be different from ～ の意味は？", "～とちがう", ["～と同じだ", "～から来た", "～が好きだ"], "Your answer is different from mine.", "あなたの答えは私のとちがう。", ""),
 ("熟語・連語", "How often ～? で聞くことは？", "回数（どのくらいよく）", ["長さ", "値段", "場所"], "How often do you go to the movies?", "どのくらいよく映画に行くの？", "答えは once a year など"),
 ("熟語・連語", "once a year の意味は？", "1年に1回", ["1年前", "1年中", "毎年2回"], "\"Once a year.\"", "「1年に1回。」", "twice ＝ 2回"),
 ("熟語・連語", "make friends の意味は？", "友だちができる", ["友だちをつくり直す", "友だちを助ける", "友だちとけんかする"], "I made a lot of friends.", "たくさん友だちができた。", ""),
 ("熟語・連語", "However の意味は？", "しかし", ["たとえば", "さらに", "だから"], "However, Alex moved her leg a little.", "しかし、アレックスは脚を少し動かした。", "前と後ろが反対のとき"),
 ("熟語・連語", "like humans do の like の意味は？", "～のように", ["～が好き", "～のために", "～のあとで"], "AI does not understand things like humans do.", "AIは人間がするようには物事を理解しない。", ""),
 ("文法", "(　) a lot last night.　「昨夜は雨がたくさん降った」", "It rained", ["It was rain", "We rained", "We were rainy"], "It rained a lot last night.", "昨夜は雨がたくさん降った。", "天気の主語は It"),
 ("文法", "Your answer is different from (　).　「私のもの」", "mine", ["my", "me", "I"], "Your answer is different from mine.", "あなたの答えは私のとちがう。", "mine ＝ my answer"),
 ("文法", "I made friends (　) my stay.", "during", ["while", "among", "when"], "I made friends during my stay.", "滞在の間に友だちができた。", "名詞の前は during"),
 ("文法", "People (　) heard about Alex started stands.", "who", ["which", "what", "whose"], "People who heard about Alex started their own lemonade stands.", "アレックスのことを聞いた人々は自分たちのスタンドを始めた。", "人の説明は who ＋ 動詞"),
 ("文法", "(　) is the fifth month of the year.", "May", ["April", "June", "July"], "May is the fifth month of the year.", "5月は1年の5番目の月だ。", ""),
]
