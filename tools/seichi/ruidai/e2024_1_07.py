# -*- coding: utf-8 -*-
# 類題プリント 2024年度 第1回 英語 大問G（長文読解：説明文）
from etool import *

META = EMETA(2024, 1, "G", "長文読解（説明文）")
U = "長文読解"

QA1 = QA(1, "空所のつなぎの言葉は前後の関係で決める", "反対・例・結果・追加",
         "（　）に入る語句を〔　〕から選びなさい。",
         [("(1)", "I was very tired. (　), I finished my homework.　〔However・For example〕"),
          ("(2)", "Some fruits are good for your health. (　), apples have a lot of fiber.　〔For example・So〕"),
          ("(3)", "It rained hard. (　), the game was canceled.　〔So・Also〕")], space=8)
AA1 = AP(U, "A 型の確認①", "つなぎの言葉は前後の関係で決める", "(1) 反対　(2) 例　(3) 結果", "(1) However　(2) For example　(3) So",
  [("関係と言葉", TABLE(["前後の関係", "言葉"], [["反対（〜。しかし…）", "**However** / But"], ["例（〜。たとえば…）", "**For example**"],
                                              ["結果（〜。だから…）", "**So**"], ["つけたし（〜。また…）", "**Also**"]]))],
  miss=[("(1) で For example を選ぶ", "「疲れていた」と「宿題を終えた」は反対の内容")])

QA2 = QA(2, "空所の語は「すぐ後ろの説明」から決める", "後ろの文が答えのヒント",
         PSG("", ["Sleep is very (　) for students. When you sleep well, you can remember what you studied, and you can feel better the next day."]),
         [("", "（　）に入る語を選びなさい。" + CH("important", "boring", "difficult", "short", cols=4))], space=8)
AA2 = AP(U, "A 型の確認②", "空所の語は後ろの説明から決める", "Sleep is very (　) for students.", "①　important",
  [("後ろの説明を読む", "よくねむると、勉強したことを覚えられる・次の日気分がよい → ねむりは**大切**。")],
  miss=[("(　) の前だけ見て選ぶ", "後ろの文が空所の理由になっている")])

PASS = PSG("", [
 "Do you often feel sleepy in class? Many junior high school students do. Scientists say that teenagers need about 8 to 10 hours of sleep every night. "
 "But many of them sleep less than 7 hours.",
 "Why is sleep so important? 〔ア〕",
 "Teenagers often find it hard to go to bed early. This is not because they are lazy. During the teenage years, the body clock changes, "
 "and people naturally feel sleepy later at night. So it is (イ) for many teenagers to fall asleep at 9 p.m.",
 "Smartphones also make the problem bigger. The light from the screen tells your brain that it is still daytime. "
 "If you use your phone in bed, your brain stays awake, and you cannot sleep well. Sleep is like (ウ): it gets you ready for the next day.",
 "What can you do? First, try to go to bed and get up at the same time every day, even on weekends. (エ), stop using your phone "
 "one hour before bed. Small changes like these can help you feel better, learn more, and enjoy your school life."],
 note="〔注〕teenager 10代の若者／lazy なまけている／body clock 体内時計／naturally 自然に／screen 画面／brain 脳／awake 起きている")
LEAD = ("次の英文を読んで、あとの問いに答えなさい。" + PASS
        + '<div class="psg" style="font-size:11pt">〔ア〕に入る4つの文<br>ア Then your brain keeps the important information and throws away the rest.<br>'
          'イ First, when you sleep, your brain looks at all the things you learned during the day.<br>'
          'ウ This is why you can remember things better after a good night\'s sleep.<br>エ Also, your body grows and gets stronger while you are sleeping.</div>')
items = [
 RQ(U, "(1)", "〔ア〕4つの文の順番", "〔ア〕に入る4つの文の最も適切な順番を選びなさい。",
    ["イ-ア-ウ-エ", "ア-イ-ウ-エ", "イ-ウ-ア-エ", "エ-イ-ア-ウ"], 1,
    "イ **First**（まず）脳がその日学んだことを見直す → ア **Then**（それから）大切な情報を残す → ウ **This is why**（だから）よく覚えられる → エ **Also**（また）体も成長する。",
    [("", "First → Then → This is why → Also"), ("", "Then が最初は変"), ("", "This is why の「これ」がまだない"), ("", "Also が最初は変")], cols=4),
 RQ(U, "(2)", "空所(イ)", "空欄(イ)に入る最も適切な語を選びなさい。", ["easy", "hard", "fun", "necessary"], 2,
    "前：10代は体内時計が変わり、夜おそくに眠くなる → **So**（だから）夜9時にねむるのは**難しい**。",
    [("かんたんな", "So の前と反対"), ("難しい", "おそくまで眠くならない → 早くねむるのは難しい"), ("楽しい", "意味が合わない"), ("必要な", "意味が合わない")], cols=4),
 RQ(U, "(3)", "空所(ウ)", "空欄(ウ)に入る最も適切な語句を選びなさい。",
    ["a game for children", "charging a battery", "a bad dream", "a long test"], 2,
    "すぐ後ろ：it **gets you ready for the next day**（次の日の準備をしてくれる）→ ねむりは「**電池の充電**」のようなもの。",
    [("子どもの遊び", "次の日の準備にならない"), ("電池の充電", "次の日に使えるように準備する"), ("悪い夢", "意味が合わない"), ("長いテスト", "意味が合わない")], cols=2),
 RQ(U, "(4)", "空所(エ)", "空欄(エ)に入る最も適切な語（句）を選びなさい。", ["However", "So", "For example", "Also"], 4,
    "**First**（まず）同じ時間にねて起きる → (エ) ねる1時間前にスマホをやめる。2つ目の方法を**つけたす** → Also。",
    [("しかし", "反対の内容ではない"), ("だから", "結果ではない"), ("たとえば", "例ではない"), ("また", "2つ目の方法")], cols=4),
 RQ(U, "(5)", "本文と一致するもの", "本文の内容と一致するものとして、最も適切なものを選びなさい。",
    ["10代の若者は6時間ねむれば十分である。", "10代の若者が早くねられないのは、なまけているからだ。",
     "ねる前にスマートフォンを使うと、脳が起きたままになり、よくねむれない。", "週末はおそくまでねていたほうがよい。"], 3,
    "第4段落：If you use your phone in bed, your brain **stays awake**, and you **cannot sleep well**.",
    [("", "8 to 10 hours 必要"), ("", "not because they are lazy"), ("", "第4段落と合う"), ("", "even on weekends 同じ時間に")]),
]
JP = ["授業中によく眠くなりますか。多くの中学生がそうです。科学者によると、10代の若者は毎晩約8〜10時間のねむりが必要だ。しかし多くの若者は7時間未満しかねていない。",
      "なぜねむりはそんなに大切なのだろうか。（まず、ねむっている間、脳はその日に学んだことをすべて見直す。それから脳は大切な情報を残し、残りを捨てる。だから、よくねむったあとは物事をよく覚えていられるのだ。また、ねむっている間に体は成長し、じょうぶになる。）",
      "10代の若者は早くねるのが難しいと感じることが多い。これはなまけているからではない。10代の間は体内時計が変わり、自然と夜おそくに眠くなるのだ。だから、多くの10代にとって夜9時にねむるのは難しい。",
      "スマートフォンも問題を大きくしている。画面の光は、まだ昼間だと脳に伝える。ベッドでスマートフォンを使うと脳が起きたままになり、よくねむれない。ねむりは電池の充電のようなもので、次の日の準備をしてくれる。",
      "何ができるだろうか。まず、週末も含めて毎日同じ時間にねて、同じ時間に起きるようにしよう。また、ねる1時間前にはスマートフォンを使うのをやめよう。こうした小さな変化で、気分がよくなり、もっと学べて、学校生活を楽しめるようになる。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（説明文）", LEAD, items, JP, None)
