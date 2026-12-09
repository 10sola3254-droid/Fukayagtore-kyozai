# -*- coding: utf-8 -*-
from tk import *

HEAD = daimon(4, "英作文（自分の考えを書く）", "10点",
    "「お金で物を買う人もいるが、最近は多くの人がクレジットカードや電子マネーなどの<b>キャッシュレス決済</b>を使う。<b>人々はその支払い方をもっと使うべきだと思いますか？</b>」に、40語以上50語程度で答える。"
    "<br><b>英作文は、型を覚えていれば毎年同じように書ける。</b>10点のうち、型どおりに書くだけで大きく点がとれる。",
    [("大問4", "自分の考えを40語以上50語程度で書く", "10点", 2)])

q1 = (qhead("大問4", "自分の考えを40語以上50語程度で書く", "10点") +
 mondai("<span class='en'>Some people buy things with money. However, these days, many people use cashless payments, such as credit cards or electronic money. Cashless payments include IC cards and prepaid cards. Do you think people should use that way to pay more often?</span><br>"
        "下線部の質問に対するあなたの考えを、その理由が伝わるように、40語以上50語程度の英語で書きなさい。",
        "（訳）最近は多くの人がクレジットカードや電子マネーなどのキャッシュレス決済を使う。人々はその支払い方をもっと使うべきだと思いますか？") +
 yaru("<b>Yes／No</b> で答える ＋ <b>理由2つ</b>を、型に入れて書く。") +
 dougu("40語をこえる型（5文）",
  dt(["文", "型", "語数のめやす"], [["① 答え", "<b>Yes, I do.</b>（No, I don't.）", "3語"], ["② 意見", "I think people <b>should</b>（should not）use cashless payments more often.", "9語"],
     ["③ 理由1", "<b>First,</b> ～ .", "12語くらい"], ["④ 理由2", "<b>Second,</b> ～ .", "10語くらい"], ["⑤ まとめ", "<b>So,</b> cashless payments are very convenient.", "6語"]]) +
  "<p>Do you think ～? には <b>Yes, I do.</b> ／ <b>No, I don't.</b> で答え始める。問題の英語 <b>cashless payments</b> をそのまま使う。</p>") +
 first("Yes か No か、<b>理由を英語で2つ書けるほう</b>を選ぶ。", "本当の気持ちでなくてよい。書きやすいほうがミスが少ない。") +
 step(1, "理由を日本語でメモする",
  dt(["立場", "理由1", "理由2"], [["Yes（使うべき）", "店ですばやく払える", "硬貨を持ち歩かなくてよい"], ["No（使うべきでない）", "お金を使いすぎるかもしれない", "使えない店もある"]])) +
 step(2, "型に入れる（そのまま使える文）",
  dt(["文", "そのまま使える文", "意味"], [["理由1〔Yes〕", "First, we can pay quickly, so we don't have to wait for a long time at shops.", "すばやく払えるので、店で長く待たなくてよい。"],
     ["理由2〔Yes〕", "Second, we don't have to carry a lot of coins.", "たくさんの硬貨を持ち歩かなくてよい。"],
     ["理由1〔No〕", "First, we may spend too much money.", "お金を使いすぎるかもしれない。"],
     ["理由2〔No〕", "Second, some shops don't accept cashless payments.", "キャッシュレス決済を使えない店もある。"]])) +
 step(3, "語数を数える",
  "<p>文の最後に語数を小さく書いていく。40語に足りなければ「So, ～.」（まとめ）を足す。符号（, .）は数えない。</p>") +
 kotae("下の答案の形（45語）", ["Yes, I do. <span class='small'>(3)</span>　I think people should use cashless payments more often. <span class='small'>(9)</span>",
   "First, we can pay quickly, so we don't have to wait for a long time at shops. <span class='small'>(17)</span>",
   "Second, we don't have to carry a lot of coins. <span class='small'>(10)</span>",
   "So, cashless payments are very convenient. <span class='small'>(6)</span>"]) +
 machi(["Yes. だけで始める。→ Yes, I do. と答える。", "理由が1つで30語。→ First, ～. Second, ～. で2つ書く。",
        "we don't have to carrying と書く。→ have to のあとは元の形。", "people should uses と書く。→ should のあとは元の形。"]))

CARDS = [HEAD, q1]
