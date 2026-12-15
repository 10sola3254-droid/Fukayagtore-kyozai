# -*- coding: utf-8 -*-
from core import *

ASK4 = asklist([
    (1, "海の近くと山の近く、どちらに住みたいか（40語以上50語程度）", "下線部の質問 Which do you prefer, living near the sea or mountains?"),
])

W4 = words([
    ("consider", "コンスィダァ", "よく考える"), ("prefer", "プリファー", "～のほうを好む"), ("near the sea", "ニア ザ スィー", "海の近く"),
    ("mountain", "マウンテン", "山"), ("area", "エアリア", "地域"), ("decide", "ディサイド", "決める"),
    ("fresh air", "フレッシュ エア", "新鮮な空気"), ("swim", "スウィム", "泳ぐ"), ("seafood", "スィーフード", "海産物"),
    ("hiking", "ハイキング", "ハイキング"), ("quiet", "クワイアット", "静かな"), ("view", "ヴュー", "ながめ"),
])

P4 = passage("本文（考えを書くための英文）",
 sl("It is important to consider / what kind of place you want to live in.", "考えることは大切です / どんな場所に住みたいかを。") +
 sl("Some people prefer living near the sea / because they think / the sea is better than mountains.", "海の近くに住むほうが好きな人もいます / 思うからです / 海のほうが山よりよいと。") +
 sl("Of course, / other people like areas near mountains better / than those near the sea.", "もちろん、 / 山の近くの地域のほうが好きな人もいます / 海の近くの地域より。") +
 sl("There are many things you have to think about / when you decide where to live.", "考えなければならないことはたくさんあります / どこに住むか決めるときには。") +
 sl("[[1:Which do you prefer, / living near the sea or mountains?]]", "どちらが好きですか、 / 海の近くに住むことと山の近くに住むことでは。"))

q1 = qcard(4, "英作文", "10点", "海と山、どちらの近くに住みたいか 40〜50語で書く",
 prob("下線部の質問に対するあなたの考えを、その理由が伝わるように、<b>40語以上50語程度</b>の英語で書きなさい。（符号は語数に含めない。英文の数は問わない。）") +
 askline("① どちらが好きか → ② 理由1（くわしく）→ ③ 理由2（くわしく）→ ④ まとめ。この順で書くと40語をこえる。") +
 kata(["① I prefer living near ___the sea／mountains___ .　（意見）",
       "② First, ___理由1___ . For example, ___くわしく___ .",
       "③ Second, ___理由2___ .",
       "④ So, I want to live near ___the sea／mountains___ in the future.　（まとめ）"],
      [("I prefer living near the sea.", "私は海の近くに住むほうが好きです。"),
       ("First, I like swimming, so I can swim in the sea in summer.", "第一に、泳ぐのが好きなので、夏は海で泳げます。"),
       ("Second, I can eat fresh seafood every day.", "第二に、毎日新鮮な海産物を食べられます。"),
       ("I prefer living near mountains.", "私は山の近くに住むほうが好きです。"),
       ("First, the air is fresh and it is quiet there.", "第一に、空気が新鮮で静かです。"),
       ("Second, I can enjoy hiking with my family on weekends.", "第二に、週末に家族とハイキングを楽しめます。")],
      note="本文の prefer living near ～ をそのまま使うと1文目がまちがえにくい。理由は<b>自分ができること（I can ～）</b>で書くと書きやすい。") +
 touan("答え（例）　この形で書けば10点", "<span class='fill'>I prefer living near the sea. First, I like swimming, so I can swim in the sea every summer. Second, I can eat fresh fish and other seafood every day. So, I want to live near the sea in the future.</span>"
       "<br><span class='wc'>（41語。符号は数えない。理由をもう1つ足しても50語程度ならよい）</span>") +
 gen([("I prefer live near the sea.", "living", "prefer のあとの動詞は ～ing"),
      ("理由が1つで30語ほど", "理由を2つ", "40語にとどかない。First／Second で2つ書く"),
      ("I like sea.", "the sea", "「海」は the sea"),
      ("海と山の両方をほめる", "どちらか1つ", "質問は「どちらが好きか」。1つに決めて書く")]))

D4 = dict(n=4, title="英作文（海の近くと山の近く）", pt="10点", head=ASK4 + W4 + P4, qs=[q1])
