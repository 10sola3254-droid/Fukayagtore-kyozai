# -*- coding: utf-8 -*-
from tk import *

HEAD = daimon(4, "英作文（自分の考えを書く）", "10点",
    "「スピーチや発表をすると、もっと知りたいことが見つかる。学校の図書館やタブレットも調べるのに役立つ。<b>調べるとき、図書館やコンピュータなどをどのように使いますか？</b>」に、40語以上50語程度で答える。"
    "<br><b>英作文は、型を覚えていれば毎年同じように書ける。</b>",
    [("大問4", "自分の考えを40語以上50語程度で書く", "10点", 2)])

q1 = (qhead("大問4", "自分の考えを40語以上50語程度で書く", "10点") +
 mondai("<span class='en'>… The school library and the tablet computers can also help you. <u>How will you use things, such as the library or computers for your research?</u></span><br>下線部の質問に対するあなたの考えを、その理由が伝わるように、40語以上50語程度の英語で書きなさい。",
        "（訳）調べるとき、図書館やコンピュータなどを、あなたはどのように使いますか？") +
 yaru("<b>何を使うか</b>（図書館／インターネット）＋ <b>どう使うか・なぜか</b>を、型に入れて書く。") +
 dougu("40語をこえる型（4〜5文）", dt(["文", "型", "語数のめやす"], [["① 何を使う", "<b>First, I will</b> collect information on the Internet.", "8語"],
     ["② 理由", "There is a lot of information on the Internet.", "9語"], ["③ もう1つ", "<b>But</b> some information may be wrong, <b>so</b> I will check it in books at the library.", "16語"],
     ["④ まとめ", "<b>It is important to</b> collect correct information.", "7語"]]) +
  "<p>「使う順番」（First → But / Then）で書くと、図書館とコンピュータの両方を使えて語数がふえる。</p>") +
 first("「ネットで集める → 本で確かめる」の流れを決める。", "2つの使い方を順番に書けば、理由も自然に入る。") +
 step(1, "日本語でメモ", dt(["順番", "すること", "なぜ"], [["まず", "タブレットでネットで調べる", "情報がたくさん・速い"], ["次に", "図書館の本で確かめる", "ネットにはまちがいもある"]])) +
 step(2, "語数を数える", "<p>文の最後に語数を小さく書く。40語に足りなければ「I can also ask the librarian.（6語）」などを足す。符号は数えない。</p>") +
 kotae("下の答案の形（40語）", ["First, I will collect information on the Internet. <span class='small'>(8)</span>",
   "There is a lot of information on the Internet. <span class='small'>(9)</span>",
   "But some information may be wrong, so I will check it in books at the library. <span class='small'>(16)</span>",
   "It is important to collect correct information. <span class='small'>(7)</span>　語数が心配なら I can also ask the librarian. (6) を足す"]) +
 machi(["I will use library. → the library。", "There is many books. → books は複数 → There are。", "理由がない → 「なぜ」その使い方かを書く。", "30語で終わる → もう1文足す。"]))

CARDS = [HEAD, q1]
