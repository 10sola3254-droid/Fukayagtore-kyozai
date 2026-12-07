# -*- coding: utf-8 -*-
# 類題プリント 2023年度 第2回 英語 大問H（長文読解：物語）
from etool import *

META = EMETA(2023, 2, "H", "長文読解（物語）")
U = "長文読解"

QA1 = QA(1, "出来事の順番は「時の言葉」で並べる", "first・then・the next day・after that に印",
         PSG("", ["On Saturday, Mai went shopping. She bought a red bag. The next day, she found that the bag was broken. "
                  "After that, she took it back to the shop, and they gave her a new one."]),
         [("", "出来事を起こった順に並べなさい。<br>ア Mai got a new bag.　イ Mai bought a red bag.　ウ Mai found the bag was broken.　エ Mai took the bag back to the shop.",
           )], space=8)
AA1 = AP(U, "A 型の確認①", "出来事の順番は時の言葉で", "マイの出来事の順番", "イ → ウ → エ → ア",
  [("時の言葉で区切る", TABLE(["時の言葉", "出来事", "記号"], [["On Saturday", "赤いかばんを買った", "イ"], ["The next day", "こわれているのに気づいた", "ウ"],
                                                         ["After that", "店に持っていった", "エ"], ["（そして）", "新しいのをもらった", "ア"]]))],
  miss=[("選択肢の記号の順（ア→イ→…）で考える", "記号の順と本文の順はちがう。本文の時の言葉で並べる")])

QA2 = QA(2, "「おこった・悲しんだ理由」は直前の出来事", "下線部のすぐ前の文",
         PSG("", ["Tom said he finished his homework. But his mother found it under his bed. It was not finished at all. <u>She got really angry.</u>"]),
         [("", "下線部の理由として最も適切なものを選びなさい。" + CH("トムが宿題をなくしたから", "トムが宿題は終わったとうそをついたから", "ベッドの下がよごれていたから", "トムが宿題を見せなかったから", cols=2))], space=8)
AA2 = AP(U, "A 型の確認②", "理由は直前の出来事", "母がとてもおこった理由", "②",
  [("前の文をつなぐ", "トムは「終わった」と言った → でも全然終わっていなかった → **うそをついた** → 本当におこった。"),
   ("型", "気持ちの理由は、**すぐ前の出来事**をまとめた選択肢を選ぶ。")],
  miss=[("「ベッドの下」から③を選ぶ", "場所ではなく、うそが問題")])

PASS = PSG("", [
 "Leo was a 14-year-old boy who didn't like sports. His favorite place at school was the library on the third floor. "
 "(ア) <u>There</u> he could read comics quietly while the other students played outside.",
 "One day, his teacher, Ms. Hill, said, \"Next Friday, we will have the school marathon. Everyone will run five kilometers.\" "
 "Leo's face turned white. \"I can't run five kilometers!\" he thought. \"I must find a way to stay home that day.\"",
 "On Thursday night, Leo ate a lot of ice cream. He thought, \"If I eat too much, I will get a stomachache.\" "
 "But nothing happened. He felt fine. (イ) <u>Then he felt even worse</u>, because his mother came into the kitchen and shouted, "
 "\"Leo! You ate all the ice cream! That was for your sister's birthday!\"",
 "On Friday morning, Leo went to Ms. Hill and said, \"I have a fever. I can't run today.\" She took him to the school nurse. "
 "The nurse checked his temperature. It was 36.2°C. \"You're fine,\" the nurse said. (ウ) <u>Ms. Hill got really angry.</u> "
 "\"Leo, you told me a lie. That is worse than running slowly.\"",
 "Leo looked down. He decided to be ( エ ). \"I'm sorry,\" he said. \"I just didn't want to run. I'm the slowest in the class.\" "
 "Ms. Hill smiled a little. \"You don't have to be fast. Just do your best.\"",
 "Leo ran. He walked sometimes, and he finished last. But when he came back to the school, his friends were waiting and cheering for him. "
 "\"You did it, Leo!\" Leo was tired, but he felt great. \"Maybe next year,\" he thought, \"I'll try to run a little faster.\""],
 note="〔注〕marathon マラソン大会／turn white 青ざめる／stomachache 腹痛／shout さけぶ／fever 熱／nurse （学校の）保健の先生／temperature 体温／lie うそ／cheer 声えんする")
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS
ORD = "ア Leo said sorry to Ms. Hill.<br>イ Leo ate a lot of ice cream.<br>ウ Leo finished the marathon.<br>エ Leo told Ms. Hill that he had a fever."
items = [
 RQ(U, "(1)", "下線部(ア)　その場所", "下線部(ア)がある場所として最も適切なものを選びなさい。",
    ["In the gym", "On the third floor of the school", "In Leo's house", "In the park"], 2,
    "There ＝ すぐ前の文の場所 → **the library on the third floor**（3階の図書館）。",
    [("", "書いていない"), ("", "○ 3階の図書館"), ("", "学校の話"), ("", "書いていない")], cols=2, cont=False, pos=3),
 RQ(U, "(2)", "下線部(イ)　さらにいやな気分", "下線部(イ)の理由として、最も適切なものを選びなさい。",
    ["アイスクリームを食べすぎておなかが痛くなったから。", "母に、妹の誕生日のためのアイスクリームを全部食べたことをしかられたから。", "マラソン大会が中止になったから。", "妹がアイスクリームを全部食べてしまったから。"], 2,
    "下線部のあと：**because** his mother 〜 shouted, \"You ate all the ice cream! That was for your sister's birthday!\"",
    [("", "nothing happened. He felt fine → 反対"), ("", "○ because のあと"), ("", "書いていない"), ("", "食べたのは Leo")], pos=1),
 RQ(U, "(3)", "下線部(ウ)　本当におこった理由", "下線部(ウ)の理由として、最も適切なものを選びなさい。",
    ["Leo がマラソンをおそく走ったから。", "Leo の体温が高かったから。", "Leo が熱があるとうそをついたから。", "Leo が保健室に行かなかったから。"], 3,
    "前：熱があると言った → 体温は36.2℃で**ふつう**。あとの先生の言葉：**you told me a lie**（うそをついた）。",
    [("", "まだ走っていない"), ("", "36.2℃で問題なし"), ("", "○ you told me a lie"), ("", "保健室に行っている")]),
 RQ(U, "(4)", "空所(エ)", "空欄( エ )に入る最も適切な語を選びなさい。", ["lazy", "honest", "busy", "new"], 2,
    "すぐあと：「ごめんなさい。走りたくなかっただけです」と**本当のこと**を言った → **honest**（正直な）。",
    [("なまけた", "あやまっている場面と合わない"), ("正直な", "○"), ("いそがしい", "意味が合わない"), ("新しい", "意味が合わない")], cols=4, pos=4),
 RQ(U, "(5)", "出来事の順番", "次の英文を本文の内容に合うように並べかえた時、最も適切なものを選びなさい。<br>" + ORD,
    ["イ-エ-ア-ウ", "エ-イ-ア-ウ", "イ-ア-エ-ウ", "エ-ア-イ-ウ"], 1,
    "**Thursday night** アイスクリームを食べた（イ）→ **Friday morning** 熱があると言った（エ）→ うそがばれてあやまった（ア）→ 走って最後にゴール（ウ）。",
    [("", "○"), ("", "アイスは木曜の夜"), ("", "あやまったのは熱のうそのあと"), ("", "アイスは木曜の夜")], cols=4, pos=2),
 RQ(U, "(6)", "本文と一致しないもの", "本文の内容と<b>一致しないもの</b>を選びなさい。",
    ["Leo didn't like sports.", "The school nurse said Leo had a high fever.", "Leo's friends cheered for him after the marathon.", "Ms. Hill told Leo that he didn't have to be fast."], 2,
    "第4段落：体温は **36.2°C**、保健の先生は **You're fine**（大丈夫）と言った → ②は反対。",
    [("スポーツが好きではなかった", "第1段落と合う"), ("保健の先生は高い熱があると言った", "You're fine → 反対＝答え"), ("友だちが声えんした", "最後の段落と合う"), ("速くなくていいと言った", "第5段落と合う")], pos=3),
]
JP = ["レオはスポーツが好きではない14歳の男の子だった。学校で好きな場所は3階の図書館だった。そこなら、ほかの生徒が外で遊んでいる間、静かにまんがを読むことができた。",
      "ある日、担任のヒル先生が言った。「来週の金曜日に校内マラソン大会があります。全員5キロ走ります。」レオは青ざめた。「5キロなんて走れない！」と彼は思った。「その日は家にいられる方法を見つけなくちゃ。」",
      "木曜日の夜、レオはアイスクリームをたくさん食べた。「食べすぎれば、おなかが痛くなるはずだ」と思ったのだ。しかし何も起こらなかった。体調はよかった。それから、さらにいやな気分になった。母が台所に入ってきて「レオ！アイスクリームを全部食べたのね！あれは妹の誕生日のためだったのに！」とさけんだからだ。",
      "金曜日の朝、レオはヒル先生のところへ行き、「熱があります。今日は走れません」と言った。先生は彼を保健の先生のところへ連れていった。保健の先生が体温をはかった。36.2℃だった。「大丈夫ね」と保健の先生は言った。ヒル先生は本当におこった。「レオ、あなたはうそをついたのね。それはゆっくり走るよりもっと悪いことよ。」",
      "レオは下を向いた。彼は正直になろうと決めた。「ごめんなさい」と彼は言った。「ただ走りたくなかったんです。ぼくはクラスでいちばんおそいから。」ヒル先生は少しほほえんだ。「速くなくてもいいのよ。ベストをつくせばいいの。」",
      "レオは走った。ときどき歩き、最後にゴールした。でも学校にもどってくると、友だちが待っていて声えんしてくれた。「やったね、レオ！」レオはつかれていたが、とてもいい気分だった。「来年は、もう少し速く走ってみようかな」と彼は思った。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（物語）", LEAD, items, JP, None)
