# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "8〜10文は長く見えるが、<b>型</b>にあてはめれば書ける。むずかしい単語は使わず、<b>自分が正しく書ける文</b>だけで組み立てる。")

q1 = qcard(6, "英作文", "", "意見 → 理由2つ → 自分の例 → まとめ",
 prob("次の英語の質問に対するあなた自身の考えや意見を8文から10文で英作文しなさい。解答欄は10行ありますが、1文ごとに改行する必要はありません。<br><b>Do you think it is important to exercise every day?</b>") +
 askline("質問：<b>毎日運動することは大切だと思いますか。</b>　Yes か No かをはじめに決め、理由を2つ書く。exercise（<b>エ</b>クササイズ）＝ 運動する。") +
 kata(["① 意見（2文）　Yes, I do. ／ I think it is important to exercise every day.",
       "② 理由がいくつか（1文）　I have two reasons.",
       "③ 理由1 ＋ 説明（2文）　First, ___理由___. ／ ___くわしく___.",
       "④ 理由2 ＋ 説明（2文）　Second, ___理由___. ／ ___くわしく___.",
       "⑤ 自分の例（1文）　I ___している運動___ every day.",
       "⑥ まとめ（1文）　So, I think we should exercise every day."], cap="この形で書ける（型）― 合計9文") +
 touan("答えの例（9文）", "Yes, I do. I think it is important to exercise every day. I have two reasons. First, exercise is good for our health. "
       "If we exercise every day, we can sleep well at night. Second, we can feel happy when we exercise. When I am tired of studying, I go running and feel better. "
       "I walk to school with my friends every day. So, I think we should exercise every day.") +
 note("訳：はい、思います。毎日運動することは大切だと思います。理由は2つあります。1つ目に、運動は健康によいです。毎日運動すれば、夜よくねむれます。"
      "2つ目に、運動すると楽しい気持ちになれます。勉強につかれたとき、私は走りに行くと気分がよくなります。私は毎日友だちと歩いて学校に行きます。だから、毎日運動するべきだと思います。") +
 gen([("I think important to exercise.", "I think <b>it is</b> important to exercise.", "it is をぬかさない"),
      ("Exercise is good to health.", "Exercise is good <b>for</b> our health.", "be good for ～ ＝ ～によい"),
      ("I exercise everyday.", "I exercise <b>every day</b>.", "「毎日」は2語に分けて書く"),
      ("7文で終わる", "8〜10文を数えてから出す", "文の数が足りないと減点")]) +
 miss("No の立場で書いてもよい（例：We need time to rest. We don't have to exercise every day.）。ただし理由が書きやすいほうをえらぶ。文の終わりのピリオドも忘れない。"))

D6 = {"n": 6, "title": "英作文（自分の意見を8〜10文で）", "pt": "", "head": HEAD, "qs": [q1]}
