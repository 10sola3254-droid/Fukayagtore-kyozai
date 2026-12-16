# -*- coding: utf-8 -*-
from tk import *

HEAD = daimon(4, "英作文（自分の考えを書く）", "10点",
    "「どんな場所に住みたいかを考えるのは大切。海の近くが好きな人も、山の近くが好きな人もいる。<b>海の近くと山の近く、どちらに住むほうが好きですか？</b>」に、40語以上50語程度で答える。"
    "<br><b>英作文は、型を覚えていれば毎年同じように書ける。</b>10点のうち、型どおりに書くだけで大きく点がとれる。",
    [("大問4", "自分の考えを40語以上50語程度で書く", "10点", 2)])

q1 = (qhead("大問4", "自分の考えを40語以上50語程度で書く", "10点") +
 mondai("<span class='en'>It is important to consider what kind of place you want to live in. Some people prefer living near the sea because they think the sea is better than mountains. "
        "Of course, other people like areas near mountains better than those near the sea. There are many things you have to think about when you decide where to live. "
        "<u>Which do you prefer, living near the sea or mountains?</u></span><br>下線部の質問に対するあなたの考えを、その理由が伝わるように、40語以上50語程度の英語で書きなさい。",
        "（訳）海の近くに住むことと山の近くに住むこと、どちらのほうが好きですか？") +
 yaru("<b>海か山か1つ選ぶ</b> ＋ <b>理由2つ</b>を、型に入れて書く。") +
 dougu("40語をこえる型（4〜5文）",
  dt(["文", "型", "語数のめやす"], [["① 答え", "I prefer living near <b>the sea</b>（mountains）.", "5語"],
     ["② 理由1", "<b>First,</b> ～ , so I can ～ .", "14語くらい"], ["③ 理由2", "<b>Second,</b> I can ～ .", "10語くらい"],
     ["④ まとめ", "<b>So,</b> I want to live near the sea in the future.", "11語"]]) +
  "<p>質問の <b>prefer living near</b> をそのまま使う。prefer のあとは <b>～ing</b>（living）。理由は「<b>I can ～</b>（～できる）」で書くと書きやすい。</p>") +
 first("海か山か、<b>理由を英語で2つ書けるほう</b>を選ぶ。", "本当の気持ちでなくてよい。書きやすいほうがミスが少ない。") +
 step(1, "理由を日本語でメモする",
  dt(["立場", "理由1", "理由2"], [["海", "泳ぐのが好き → 夏に海で泳げる", "新鮮な魚が毎日食べられる"], ["山", "空気がきれいで静か", "週末に家族とハイキングできる"]])) +
 step(2, "型に入れる（そのまま使える文）",
  dt(["文", "そのまま使える文", "意味"], [["理由1〔海〕", "First, I like swimming, so I can swim in the sea every summer.", "泳ぐのが好きなので、毎年夏に海で泳げる。"],
     ["理由2〔海〕", "Second, I can eat fresh fish every day.", "毎日新鮮な魚が食べられる。"],
     ["理由1〔山〕", "First, the air is clean and it is quiet there.", "空気がきれいで、静か。"],
     ["理由2〔山〕", "Second, I can enjoy hiking with my family on weekends.", "週末に家族とハイキングを楽しめる。"]])) +
 step(3, "語数を数える",
  "<p>文の最後に語数を小さく書いていく。40語に足りなければ「So, ～.」（まとめ）や理由のくわしい説明を足す。符号（, .）は数えない。</p>") +
 kotae("下の答案の形（45語）", ["I prefer living near the sea. <span class='small'>(6)</span>",
   "First, I like swimming, so I can swim in the sea every summer. <span class='small'>(12)</span>",
   "Second, I can eat fresh fish and other seafood every day. <span class='small'>(11)</span>　I also like the beautiful view. <span class='small'>(5)</span>",
   "So, I want to live near the sea in the future. <span class='small'>(11)</span>"]) +
 machi(["I prefer live near the sea. と書く。→ prefer のあとは living。", "理由が1つで30語。→ First, ～. Second, ～. で2つ書く。",
        "海と山の両方をほめる。→ 質問は「どちらが好きか」。1つに決める。", "I like sea. → 「海」は the sea。"]))

CARDS = [HEAD, q1]
