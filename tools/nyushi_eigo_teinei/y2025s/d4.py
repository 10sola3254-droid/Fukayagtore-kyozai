# -*- coding: utf-8 -*-
from tk import *

HEAD = daimon(4, "英作文（自分の考えを書く）", "10点",
    "「今、多くの人が本や服などの<b>中古品</b>を買う。新しい物を買うのが好きな人もいる。<b>将来、もっと多くの人が中古品を買うと思いますか？</b>」に、40語以上50語程度で答える。"
    "<br><b>英作文は、型を覚えていれば毎年同じように書ける。</b>10点のうち、型どおりに書くだけで大きく点がとれる。",
    [("大問4", "自分の考えを40語以上50語程度で書く", "10点", 2)])

q1 = (qhead("大問4", "自分の考えを40語以上50語程度で書く", "10点") +
 mondai("<span class='en'>Today, many people buy used things such as books or clothes. You can buy those kinds of goods at some shops or online stores. On the other hand, some people like to buy new things. Do you think more people will buy used things in the future?</span><br>"
        "下線部の質問に対するあなたの考えを、その理由が伝わるように、40語以上50語程度の英語で書きなさい。",
        "（訳）今、多くの人が本や服などの中古品を買う。店やネットで買える。一方、新しい物を買うのが好きな人もいる。将来、もっと多くの人が中古品を買うと思いますか？") +
 yaru("<b>Yes／No</b> で答える ＋ <b>理由2つ</b>を、型に入れて書く。") +
 dougu("40語をこえる型（5文）",
  dt(["文", "型", "語数のめやす"], [["① 答え", "<b>Yes, I do.</b>（No, I don't.）", "3語"], ["② 意見", "I think more people <b>will</b>（will not）buy used things.", "8語"],
     ["③ 理由1", "<b>First,</b> ～ .", "12語くらい"], ["④ 理由2", "<b>Second,</b> ～ .", "12語くらい"], ["⑤ まとめ", "<b>So,</b> I think used things will be more popular.", "9語"]]) +
  "<p>Do you think ～? には <b>Yes, I do.</b> ／ <b>No, I don't.</b> で答え始める。</p>") +
 first("Yes か No か、<b>理由を英語で2つ書けるほう</b>を選ぶ。", "本当の気持ちでなくてよい。書きやすいほうがミスが少ない。") +
 step(1, "理由を日本語でメモする",
  dt(["立場", "理由1", "理由2"], [["Yes（ふえる）", "新品より安い → お金を節約できる", "捨てる物が減る → 環境によい"], ["No（ふえない）", "新品はきれい", "ほかの人が使った物を使いたくない人もいる"]])) +
 step(2, "型に入れる（そのまま使える文）",
  dt(["文", "そのまま使える文", "意味"], [["理由1〔Yes〕", "First, used things are cheaper than new ones, so we can save money.", "中古品は新品より安いので、お金を節約できる。"],
     ["理由2〔Yes〕", "Second, buying used things is good for the environment because we throw away fewer things.", "捨てる物が減るので、中古品を買うのは環境によい。"],
     ["理由1〔No〕", "First, new things are clean and beautiful.", "新品はきれいで美しい。"],
     ["理由2〔No〕", "Second, some people don't want to use things other people used.", "ほかの人が使った物を使いたくない人もいる。"]])) +
 step(3, "語数を数える",
  "<p>文の最後に語数を小さく書いていく。40語に足りなければ「So, ～.」（まとめ）を足す。符号（, .）は数えない。</p>") +
 kotae("下の答案の形（48語）", ["Yes, I do. <span class='small'>(3)</span>　I think more people will buy used things. <span class='small'>(8)</span>",
   "First, used things are cheaper than new ones, so we can save money. <span class='small'>(13)</span>",
   "Second, buying used things is good for the environment because we throw away fewer things. <span class='small'>(15)</span>",
   "So, I think used things will be more popular. <span class='small'>(9)</span>"]) +
 machi(["Yes. だけで始める。→ Yes, I do. と答える。", "理由が1つで30語。→ First, ～. Second, ～. で2つ書く。",
        "use things と書く。→「中古の」は used（d がいる）。", "cheap than と書く。→ くらべるときは cheaper than。"]))

CARDS = [HEAD, q1]
