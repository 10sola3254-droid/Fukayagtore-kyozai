# -*- coding: utf-8 -*-
# 類題プリント 2024年度 第1回 英語 大問H（長文読解：物語）
from etool import *

META = EMETA(2024, 1, "H", "長文読解（物語）")
U = "長文読解"

QA1 = QA(1, "空所に入る「せりふ」は相手の返事から決める", "次の人の言葉を見る",
         PSG("", ["\"I'm going to study in Canada next year,\" said Mai. \"(　)\" asked her friend. \"Because I want to improve my English.\""]),
         [("", "（　）に入るものを選びなさい。" + CH("“Why?”", "“When?”", "“With whom?”", "“How long?”", cols=4))], space=8)
AA1 = AP(U, "A 型の確認①", "空所のせりふは相手の返事から決める", "次の返事：Because I want to improve my English.", "①　“Why?”",
  [("返事の形", "**Because** 〜（〜だから）→ 理由をたずねる **Why?**")],
  miss=[("「来年」に引っぱられて When? を選ぶ", "時はもう言っている。返事は理由")])

QA2 = QA(2, "it・that が指す「行動」をまとめる", "前の文の動詞のかたまり",
         PSG("", ["Taro's grandfather walks in the park every morning. He says <u>it</u> keeps him healthy."]),
         [("", "下線部 it の内容を選びなさい。" + CH("毎朝公園を歩くこと", "公園", "おじいさん", "健康", cols=4))], space=8)
AA2 = AP(U, "A 型の確認②", "it が指す行動をまとめる", "it の内容", "①",
  [("入れてたしかめる", "「（毎朝公園を歩くこと）が彼を健康にしている」→ 意味が通る。「公園が健康にする」より自然。"),
   ("型", "it が「〜すること」を指すときは、前の文の **動詞のかたまり**（walks in the park every morning）を「〜すること」にする。")],
  miss=[("名詞の the park を選ぶ", "健康にしているのは「歩くこと」")])

PASS = PSG("", [
 "Emi was eleven years old. Last spring, her family moved to a new town, and she started going to a new school. "
 "The school was far from her house, so she had to take a bus by herself. On the first day, Emi was very nervous. "
 "(ア) <u>She didn't want to go.</u> She didn't know anyone in the town, and she was afraid of getting on the wrong bus.",
 "Her older brother, Ken, was a high school student. That night, he said to their mother, \"I'll go with Emi on the bus for a while.\" "
 "But Emi said, \"No, I'm not a baby. I can go alone.\" Ken smiled and said, \"OK.\" Their mother thought that (イ).",
 "The next morning, Emi got on the bus alone. 【A】 She sat near the driver and held her bag tightly. "
 "When she got off at the school, the driver said, \"Have a nice day!\" Emi felt a little better. 【B】",
 "For two weeks, Emi took the bus every day. She began to talk with the driver and made friends at school. "
 "One morning, the driver said, \"You are a lucky girl.\" Emi asked, \"(ウ)\" 【C】 "
 "The driver answered, \"Every morning, a boy on a bike follows this bus to your school. He watches you (エ). Then he goes to his own school.\"",
 "Emi was surprised. That evening, she said to Ken, \"Was it you?\" Ken laughed. \"I just wanted to see (オ) <u>it</u> with my own eyes — "
 "that you were OK.\" 【D】 Emi said, \"Thank you. I wasn't really alone, was I?\" From that day, Emi was not afraid anymore."],
 note="〔注〕by herself 1人で／nervous 不安な／for a while しばらく／tightly しっかりと／follow あとをついていく")
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS
items = [
 RQ(U, "(1)", "下線部(ア)　行きたくなかった理由", "下線部(ア)の理由として、最も適切なものを選びなさい。",
    ["新しい学校の勉強が難しかったから", "町に知り合いがいなく、ちがうバスに乗るのがこわかったから", "兄といっしょに行きたかったから", "バスの運転手がこわかったから"], 2,
    "下線部のすぐ後ろ：She **didn't know anyone** in the town, and she was **afraid of getting on the wrong bus**.",
    [("", "書いていない"), ("", "すぐ後ろの文"), ("", "1人で行けると言った"), ("", "運転手はやさしかった")]),
 RQ(U, "(2)", "空所(イ)　母親が思ったこと", "空欄(イ)に入る最も適切な語句を選びなさい。",
    ["Ken didn't want to help Emi", "Emi was growing up", "Emi should stay home", "Ken should take the bus alone"], 2,
    "エミが「赤ちゃんじゃない。1人で行ける」と言った → 母親は「エミは**成長している**」と思った。",
    [("ケンはエミを助けたくない", "ケンは助けたがっている"), ("エミは成長している", "1人で行けると言ったこと"), ("エミは家にいるべき", "話に合わない"), ("ケンは1人でバスに乗るべき", "話に合わない")], cols=1),
 RQ(U, "(3)", "空所(ウ)　エミがたずねたこと", "空欄(ウ)に入る最も適切な語句を選びなさい。",
    ["“What do you do?”", "“What do you think?”", "“What do you mean?”", "“What do you want?”"], 3,
    "運転手「あなたは運がいい」→ エミ「（どういう意味？）」→ 運転手が理由を説明している → **What do you mean?**",
    [("お仕事は何ですか", "答えが仕事の話ではない"), ("どう思いますか", "答えと合わない"), ("どういう意味ですか", "運転手が説明している"), ("何がほしいですか", "答えと合わない")], cols=2),
 RQ(U, "(4)", "空所(エ)　いつまで見守る？", "空欄(エ)に入る最も適切な語句を選びなさい。",
    ["until you get on the bus", "until you go back home", "until you enter the school", "until you get off the bus"], 3,
    "少年はバスのあとを**学校まで**ついていく → 「あなたが学校に入るまで見守る」→ それから自分の学校へ行く。",
    [("バスに乗るまで", "バスのあとをついていくので×"), ("家に帰るまで", "そのあと自分の学校へ行く"), ("学校に入るまで", "to your school と合う"), ("バスを降りるまで", "降りたあとも見守っている")], cols=2),
 RQ(U, "(5)", "下線部(オ) it の内容", "下線部(オ)を具体的に説明したものとして、最も適切なものを選びなさい。",
    ["バスが時間どおりに来ること", "エミが無事であること", "エミの学校の場所", "運転手の顔"], 2,
    "it のすぐ後ろ — that you were OK（あなたが大丈夫だということ）。it はこの that 以下を指す。",
    [("", "書いていない"), ("", "that you were OK"), ("", "書いていない"), ("", "書いていない")], cols=2, pos=4),
 RQ(U, "(6)", "1文を入れる位置", "次の文は本文中の【A】〜【D】のどこに補うのが適切か。【A】は①、【B】は②、【C】は③、【D】は④。<br>Her heart was beating fast, and she looked out of the window again and again.",
    ["【A】", "【B】", "【C】", "【D】"], 1,
    "入れる文「心臓がどきどきして、何度も窓の外を見た」→ 1人でバスに乗った**直後の不安な様子**。運転手の言葉で「少し気分がよくなった」より前 → 【A】。",
    [("", "乗った直後の不安"), ("", "もう気分がよくなったあと"), ("", "友だちもできたあと"), ("", "ケンと話した場面")], cols=4),
 RQ(U, "(7)", "本文と一致しないもの", "本文の内容と一致しないものを選びなさい。",
    ["Emi's family moved to a new town last spring.", "Ken followed Emi's bus on his bike for two weeks.",
     "The bus driver told Ken to follow the bus.", "Emi was not afraid anymore after she talked with Ken."], 3,
    "運転手は「少年が自転車でついてくる」と**教えただけ**。ケンにたのんだとは書いていない。",
    [("", "Last spring, her family moved"), ("", "For two weeks … a boy on a bike follows"), ("", "書いていない"), ("", "not afraid anymore")], pos=4),
]
JP = ["エミは11歳だった。この前の春、家族は新しい町に引っこし、エミは新しい学校に通い始めた。学校は家から遠かったので、1人でバスに乗らなければならなかった。最初の日、エミはとても不安だった。行きたくなかった。町にはだれも知り合いがいなかったし、ちがうバスに乗ってしまうのがこわかった。",
      "兄のケンは高校生だった。その夜、ケンは母に言った。「しばらくエミといっしょにバスに乗っていくよ。」しかしエミは言った。「いや。私は赤ちゃんじゃないよ。1人で行ける。」ケンはほほえんで「わかった」と言った。母は、エミは成長しているのだと思った。",
      "次の朝、エミは1人でバスに乗った。（心臓がどきどきして、何度も窓の外を見た。）運転手の近くにすわり、かばんをしっかりにぎった。学校で降りるとき、運転手が「よい1日を！」と言った。エミは少し気分がよくなった。",
      "2週間、エミは毎日バスに乗った。運転手と話すようになり、学校で友だちもできた。ある朝、運転手が言った。「きみは運がいい子だね。」エミは「どういう意味ですか」とたずねた。運転手は答えた。「毎朝、自転車に乗った男の子がこのバスのあとをついてきみの学校まで行くんだ。きみが学校に入るまで見守っているよ。それから自分の学校に行くんだ。」",
      "エミはおどろいた。その夕方、エミはケンに「お兄ちゃんだったの？」と言った。ケンは笑った。「それを自分の目で見たかっただけさ。エミが大丈夫だってことをね。」エミは言った。「ありがとう。私、本当は1人じゃなかったんだね。」その日から、エミはもうこわくなくなった。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（物語）", LEAD, items, JP, None)
