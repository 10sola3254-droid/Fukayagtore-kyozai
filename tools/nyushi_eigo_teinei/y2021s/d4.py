# -*- coding: utf-8 -*-
from tk import *

HEAD = daimon(4, "英作文（自分の考えを書く）", "10点",
    "「自然の中で活動するのはよいことだと多くの人が思っている。学校も野外行事をしている。<b>小学生はもっと自然の中で過ごすべきだと言う人もいます。あなたはどう思いますか？</b>」に、40語以上50語程度で答える。"
    "<br><b>英作文は、型を覚えていれば毎年同じように書ける。</b>",
    [("大問4", "自分の考えを40語以上50語程度で書く", "10点", 2)])

q1 = (qhead("大問4", "自分の考えを40語以上50語程度で書く", "10点") +
 mondai("<span class='en'>… Some people say that elementary school children should spend more time in nature. <u>What do you think about this?</u></span><br>下線部の質問に対するあなたの考えを、その理由が伝わるように、40語以上50語程度の英語で書きなさい。",
        "（訳）小学生はもっと自然の中で過ごすべきだと言う人もいます。あなたはこれについてどう思いますか？") +
 yaru("<b>賛成か反対か</b> ＋ <b>理由</b> ＋ <b>例（自分の体験）</b> を、型に入れて書く。") +
 dougu("40語をこえる型（5文）", dt(["文", "型", "語数のめやす"], [["① 意見", "<b>I agree with this idea.</b>", "5語"],
     ["② 理由", "Children can learn many things in nature.", "7語"], ["③ 例", "<b>For example, when I was</b> an elementary school student, I went camping with my friends.", "15語"],
     ["④ くわしく", "We cooked dinner together and looked at many stars.", "9語"], ["⑤ まとめ", "<b>I learned that</b> working together is important.", "7語"]]) +
  "<p>自分の体験（When I was ～）を入れると、語数がかせげて理由も伝わる。反対なら「勉強や家族との時間も大切」を理由にする。</p>") +
 first("賛成にして、小学生のときの自然の体験を1つ思い出す。", "キャンプ・遠足・川遊びなど、したことを書けば英語にしやすい。") +
 step(1, "日本語でメモ", dt(["", "内容"], [["意見", "賛成"], ["理由", "自然の中で多くのことを学べる"], ["例", "小学生のとき友達とキャンプ → いっしょに夕食を作り、星を見た"], ["学んだこと", "協力することが大切"]])) +
 step(2, "語数を数える", "<p>文の最後に語数を小さく書く。5＋7＋15＋9＋7＝<b>43語</b>。符号は数えない。</p>") +
 kotae("下の答案の形（43語）", ["I agree with this idea. <span class='small'>(5)</span>", "Children can learn many things in nature. <span class='small'>(7)</span>",
   "For example, when I was an elementary school student, I went camping with my friends. <span class='small'>(15)</span>",
   "We cooked dinner together and looked at many stars. <span class='small'>(9)</span>", "I learned that working together is important. <span class='small'>(7)</span>"]) +
 machi(["I am agree. → agree は動詞。am はいらない。", "Children can learns → can のあとは元の形。", "理由がない → なぜそう思うかを書く。", "30語で終わる → 体験の文を1つ足す。"]))

CARDS = [HEAD, q1]
