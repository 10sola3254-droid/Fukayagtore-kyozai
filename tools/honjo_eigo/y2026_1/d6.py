# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "8〜10文は長く見えるが、<b>型</b>にあてはめれば書ける。むずかしい単語は使わず、<b>自分が正しく書ける文</b>だけで組み立てる。")

q1 = qcard(6, "英作文", "", "意見 → 理由2つ → 自分の例 → まとめ",
 prob("次の英語の質問に対するあなた自身の考えや意見を8文から10文で英作文しなさい。解答欄は10行ありますが、1文ごとに改行する必要はありません。<br><b>Do you think it is important to eat breakfast?</b>") +
 askline("質問：<b>朝食を食べることは大切だと思いますか。</b>　Yes か No かをはじめに決め、理由を2つ書く。") +
 kata(["① 意見（2文）　Yes, I do. ／ I think it is important to eat breakfast.",
       "② 理由がいくつか（1文）　I have two reasons.",
       "③ 理由1 ＋ 説明（2文）　First, ___理由___. ／ ___くわしく___.",
       "④ 理由2 ＋ 説明（2文）　Second, ___理由___. ／ ___くわしく___.",
       "⑤ 自分の例（1文）　I eat ___食べ物___ every morning.",
       "⑥ まとめ（1文）　So, I think we should eat breakfast every day."], cap="この形で書ける（型）― 合計9文") +
 touan("答えの例（9文）", "Yes, I do. I think it is important to eat breakfast. I have two reasons. First, breakfast gives us energy. "
       "If I don't eat breakfast, I feel tired at school. Second, I can study better after breakfast. I can listen to my teachers carefully in the morning. "
       "I eat rice and miso soup every morning. So, I think we should eat breakfast every day.") +
 note("訳：はい、思います。朝食を食べることは大切だと思います。理由は2つあります。1つ目に、朝食は私たちにエネルギーをくれます。朝食を食べないと、学校でつかれを感じます。"
      "2つ目に、朝食のあとはよく勉強できます。午前中、先生の話を注意して聞くことができます。私は毎朝ごはんとみそ汁を食べます。だから、毎日朝食を食べるべきだと思います。") +
 gen([("I think important to eat breakfast.", "I think <b>it is</b> important to eat breakfast.", "it is をぬかさない"),
      ("If I don't eat breakfast, I will tired.", "…, I <b>feel</b> tired. ／ I will <b>be</b> tired.", "tired は形容詞。動詞がいる"),
      ("I eat a breakfast every day.", "I eat breakfast every day.", "breakfast に a はつけない"),
      ("7文で終わる", "8〜10文を数えてから出す", "文の数が足りないと減点")]) +
 miss("No の立場で書いてもよい（例：I don't have time in the morning.）。ただし理由が書きやすいほうをえらぶ。文の終わりのピリオドも忘れない。"))

D6 = {"n": 6, "title": "英作文（自分の意見を8〜10文で）", "pt": "", "head": HEAD, "qs": [q1]}
