# -*- coding: utf-8 -*-
# 類題プリント 2025年度 第2回 英語 大問G（長文読解：物語）
from etool import *

META = EMETA(2025, 2, "G", "長文読解（物語）")
U = "長文読解"

QA1 = QA(1, "人物の「言ったこと・思ったこと」の理由は前後の because・so", "下線部の前後3文",
         PSG("", ["Kenta's grandmother lives alone. She can't walk well these days, so Kenta visits her every Sunday. "
                  "<u>He always brings her some vegetables.</u> She can't go shopping by herself."]),
         [("", "下線部のようにする理由として最も適切なものを選びなさい。"
               + CH("祖母が野菜をきらいだから", "祖母が1人で買い物に行けないから", "ケンタが野菜を育てているから", "祖母が料理を習いたいから", cols=2))], space=8)
AA1 = AP(U, "A 型の確認①", "理由は下線部の前後を読む", "野菜を持っていく理由", "②",
  [("下線部のすぐ後ろ", "She **can't go shopping by herself**.（1人で買い物に行けない）→ だから野菜を持っていく。"),
   ("前の文も見る", "She can't walk well（よく歩けない）**so** Kenta visits her → 歩けない → 買い物に行けない、とつながる。")],
  miss=[("③ を想像で選ぶ", "本文にない。書いてあることだけで選ぶ")])

QA2 = QA(2, "手紙の中に1文を入れる位置", "「あいさつ → 自己紹介 → 用件」の順",
         PSG("", ["Dear Ms. Green, (A) How are you? (B) I'm Yuki, and I was in your English class five years ago. (C) I'm writing to tell you some good news. (D)"]),
         [("", "次の文が入る位置を選びなさい。<br>I passed the test to become an English teacher!" + CH("(A)", "(B)", "(C)", "(D)", cols=4))], space=8)
AA2 = AP(U, "A 型の確認②", "手紙の中に1文を入れる位置", "I passed the test to become an English teacher! の位置", "④　(D)",
  [("手紙の順番", "あいさつ（How are you?）→ 自己紹介（I'm Yuki …）→ 用件（I'm writing to tell you some good news.）"),
   ("入れる文は「よい知らせ」の中身", "some good news（よい知らせ）と言ったすぐあと → (D)。")],
  miss=[("(B)に入れる", "自分がだれかを言う前に知らせを書くと流れが変")])

PASS = PSG("", [
 "Mr. Kato had a small bakery in a quiet town. One cold winter morning, he saw a thin boy in front of his shop. "
 "The boy was looking at the bread in the window. His clothes were old and dirty. (1) <u>Mr. Kato thought that the boy was hungry</u>, "
 "because the boy was holding his stomach and had no money in his hands.",
 "Mr. Kato opened the door and said, \"Come in. It's cold outside.\" He gave the boy a warm roll and some hot milk. "
 "The boy said his name was Leo. He lived with his sick mother, and they did not have much money. "
 "Mr. Kato said, \"(2) <u>Come here every morning. I'll give you some bread.</u> I can't sell yesterday's bread, and I don't want to throw it away.\"",
 "From the next day, Leo came every morning. He always helped Mr. Kato clean the shop before he went to school. "
 "One day, Mr. Kato's wife said, \"Why do you give bread to that boy every day? We are not rich, either.\" "
 "(3) <u>She could not understand her husband.</u> Mr. Kato smiled and said, \"When I was young, a baker helped me, too. Now it's my turn.\"",
 "Years passed. Leo moved to Tokyo to study cooking. Mr. Kato got old, and his bakery became quiet. One spring day, a letter came to the bakery. "
 "\"Dear Mr. Kato, Do you remember me? (A) I am a chef now, and I have my own restaurant in Tokyo. (B) "
 "I want to thank you for the bread you gave me every morning. (C) I would like to sell your bread at my restaurant. (D) Leo\"",
 "Mr. Kato read the letter again and again with tears in his eyes. He finally understood ( 4 )."],
 note="〔注〕bakery パン屋／thin やせた／stomach おなか／roll ロールパン／throw away 捨てる／turn 番／chef 料理長・シェフ／tear なみだ")
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS
items = [
 RQ(U, "(1)", "下線部(1)　そう思った理由", "下線部(1)のように加藤さんが考えた理由として最も適切なものを選びなさい。",
    ["男の子がパンを買いたいと言ったから", "男の子がおなかをおさえていて、手にお金を持っていなかったから", "男の子が服を売っていたから", "男の子がパン屋で働きたいと言ったから"], 2,
    "下線部のすぐ後ろの **because** 〜：the boy was **holding his stomach** and had **no money** in his hands.",
    [("", "男の子は何も言っていない"), ("", "because のあと"), ("", "書いていない"), ("", "書いていない")]),
 RQ(U, "(2)", "下線部(2)　パンをあげると言った理由", "下線部(2)のように加藤さんが述べた理由として最も適切なものを選びなさい。",
    ["レオに店の手伝いをさせたかったから", "前の日のパンは売れないし、捨てたくなかったから", "妻にそうするように言われたから", "レオの母親がパン屋で働いていたから"], 2,
    "下線部のすぐ後ろ：I **can't sell yesterday's bread**, and I **don't want to throw it away**.",
    [("", "手伝いはレオが自分から始めた"), ("", "下線部のすぐ後ろの文"), ("", "妻は反対していた"), ("", "書いていない")]),
 RQ(U, "(3)", "下線部(3)　理解できなかった理由", "下線部(3)のように妻が考えた理由として最も適切なものを選びなさい。",
    ["自分たちもお金持ちではないのに、毎日パンをあげていたから", "レオがパンを食べなかったから", "加藤さんがパン屋をやめようとしていたから", "レオが店のそうじをしなかったから"], 1,
    "下線部の前：Why do you give bread to that boy every day? **We are not rich, either.**（私たちだってお金持ちじゃない）",
    [("", "下線部の前の妻の言葉"), ("", "書いていない"), ("", "書いていない"), ("", "毎朝そうじを手伝った")], pos=3),
 RQ(U, "(4)", "初めて会った日のこと", "加藤さんとレオが出会った日について述べたものとして最も適切なものを選びなさい。",
    ["寒い冬の朝で、レオは店の窓のパンを見ていた", "レオは母親といっしょに店に来た", "レオはお金を持っていてパンを買った", "加藤さんはレオに冷たいミルクをあげた"], 1,
    "第1段落：One **cold winter morning** … The boy was **looking at the bread in the window**.",
    [("", "第1段落と合う"), ("", "母親は家で病気"), ("", "no money"), ("", "**hot** milk")], pos=4),
 RQ(U, "(5)", "1文を入れる位置", "次の一文が入る位置として最も適切なものを選びなさい。<br>I was the boy who stood in front of your shop on a cold morning.",
    ["(A)", "(B)", "(C)", "(D)"], 1,
    "Do you remember me?（ぼくを覚えていますか）のすぐあとに「寒い朝、店の前に立っていた男の子です」と**自己紹介**する → (A)。そのあと今のこと（シェフになった）→ お礼 → 用件。",
    [("", "覚えている？→ ぼくはあの男の子、とつながる"), ("", "今の話のあとに昔の自己紹介は変"), ("", "お礼のあと"), ("", "手紙の最後・名前の前")], cols=4),
 RQ(U, "(6)", "空所(4)　加藤さんがわかったこと", "空欄( 4 )に入るものとして最も適切なものを選びなさい。",
    ["that he should close his bakery soon", "that a small kindness can change someone's life", "that Leo didn't like his bread", "that he had to move to Tokyo"], 2,
    "毎朝あげたパン（小さな親切）→ レオはシェフになり、お礼と「パンを店で売りたい」という手紙をくれた → 小さな親切が人の人生を変える。",
    [("もうすぐ店を閉めるべきだ", "手紙の内容と合わない"), ("小さな親切が人の人生を変えることがある", "話全体と合う"), ("レオはパンが好きではなかった", "店で売りたいと言っている"), ("東京へ引っこさなければならない", "書いていない")], pos=3),
]
JP = ["加藤さんは静かな町で小さなパン屋をしていた。ある寒い冬の朝、店の前にやせた男の子がいるのが見えた。男の子は窓のパンを見ていた。服は古くてよごれていた。男の子がおなかをおさえていて、手にお金を持っていなかったので、加藤さんはその子がおなかをすかせていると思った。",
      "加藤さんはドアを開けて「入りなさい。外は寒いよ」と言った。男の子に温かいロールパンと熱いミルクをあげた。男の子は名前をレオだと言った。病気の母親と住んでいて、お金があまりなかった。加藤さんは言った。「毎朝ここへおいで。パンをあげよう。前の日のパンは売れないし、捨てたくないんだ。」",
      "次の日から、レオは毎朝来た。学校に行く前に、いつも加藤さんの店のそうじを手伝った。ある日、加藤さんの妻が言った。「どうしてあの子に毎日パンをあげるの？私たちだってお金持ちじゃないのよ。」妻は夫のことが理解できなかった。加藤さんはほほえんで言った。「若いころ、私もあるパン屋さんに助けてもらったんだ。今度は私の番なんだよ。」",
      "何年もたった。レオは料理を学ぶために東京へ引っこした。加藤さんは年をとり、パン屋は静かになった。ある春の日、パン屋に1通の手紙が届いた。「加藤さんへ。ぼくを覚えていますか。（寒い朝、お店の前に立っていた男の子です。）今はシェフになり、東京に自分のレストランを持っています。毎朝くださったパンのお礼が言いたいです。あなたのパンをぼくのレストランで売りたいのです。レオより」",
      "加藤さんは目になみだをうかべて、その手紙を何度も読んだ。そして、小さな親切が人の人生を変えることがあるのだと、ついにわかった。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（物語）", LEAD, items, JP, None)
