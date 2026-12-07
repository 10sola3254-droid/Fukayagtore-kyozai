# -*- coding: utf-8 -*-
# 類題プリント 2024年度 第2回 英語 大問H（長文読解：物語）
from etool import *

META = EMETA(2024, 2, "H", "長文読解（物語）")
U = "長文読解"

QA1 = QA(1, "「目的」は to 〜・so that・for を探す", "下線部の行動のすぐあと",
         PSG("", ["Ken got up at five this morning. <u>He went to the station early</u> to get a good seat on the first train."]),
         [("", "下線部の目的として最も適切なものを選びなさい。" + CH("友だちに会うため", "始発電車でよい席をとるため", "駅で働くため", "朝ごはんを食べるため", cols=2))], space=8)
AA1 = AP(U, "A 型の確認①", "目的は to 〜（〜するために）", "早く駅に行った目的", "②",
  [("目的の目じるし", "下線部のすぐあとの **to get** a good seat（よい席を**とるために**）。"),
   ("ほかの目じるし", TABLE(["形", "意味"], [["to 〜", "〜するために"], ["so that 〜 can …", "〜が…できるように"], ["for 〜", "〜のために"]]))],
  miss=[("「早起き」から④を想像する", "目的は本文の to 〜 にある")])

QA2 = QA(2, "「あとで知ったこと」は 時の言葉 のあとを読む", "later・the next day・two days later",
         PSG("", ["Mika found a small bird under a tree and took it home. Two days later, <u>she learned something.</u> "
                  "The bird had a family living in the same tree."]),
         [("", "下線部で Mika が知ったこととして最も適切なものを選びなさい。" + CH("鳥の家族が同じ木に住んでいた", "鳥はけがをしていなかった", "鳥は大きくなった", "木が切られた", cols=2))], space=8)
AA2 = AP(U, "A 型の確認②", "知ったことは下線部のあとの文", "2日後に知ったこと", "①",
  [("下線部のすぐあとを読む", "The bird **had a family living in the same tree**.（その鳥には同じ木に住む家族がいた）"),
   ("型", "learned something（あることを知った）→ その「あること」は**次の文**に書いてある。")],
  miss=[("ありそうな②を選ぶ", "書いていないことは選ばない")])

PASS = PSG("", [
 "It was the day before Grandpa's seventieth birthday. (ア) <u>It was a cold Saturday, and snow was falling in the town.</u> "
 "Nine-year-old Hana walked to the old clock shop on Main Street with her money box. She wanted to buy a present for Grandpa.",
 "Grandpa had a pocket watch, but it stopped two years ago. He often took it out and looked at it. "
 "\"Why don't you buy a new one?\" Hana once asked. Grandpa smiled and said, \"(イ) <u>I can't buy a new one.</u> "
 "This watch was a present from my best friend. When I was young, he moved to a faraway town, and I never saw him again.\"",
 "In the shop, an old man with white hair was working at a small desk. Hana showed him Grandpa's watch and asked, "
 "\"Can you fix this?\" The man looked at the watch for a long time. Then he turned it over and read the name on the back. "
 "\"Where did you get this?\" he asked. His voice was shaking.",
 "\"It's my grandpa's,\" Hana said. \"How much will it cost?\" The man said, \"Five thousand yen.\" "
 "(ウ) <u>Hana's heart almost stopped.</u> She had only one thousand two hundred yen in her money box. "
 "She began to cry. The man was quiet for a moment. Then (エ) <u>he took out his wallet</u> and took a small piece of paper out of it. "
 "\"I'll fix it for one thousand yen,\" he said. \"Please come back on Monday. And please give this paper to your grandpa.\"",
 "(オ) <u>Two days later, Hana learned the truth.</u> When she came back with Grandpa, the old man was waiting at the door. "
 "Grandpa looked at him and said, \"Taro? Is that really you?\" The man was Grandpa's best friend. "
 "He had come back to the town ten years ago and opened the shop. The paper from his wallet was an old photo of the two boys. "
 "The two old men hugged each other and cried. The watch began to tick again."],
 note="〔注〕seventieth 70番目の／money box 貯金箱／pocket watch 懐中時計／faraway 遠い／fix 直す／turn 〜 over 〜を裏返す／"
      "shake ふるえる／cost （お金が）かかる／wallet さいふ／truth 本当のこと／tick （時計が）カチカチ動く")
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS
items = [
 RQ(U, "(1)", "下線部(ア)　この日の説明", "下線部(ア)について、この日の説明として最も適切なものを選びなさい。",
    ["おじいさんの70歳の誕生日で、晴れていた", "おじいさんの誕生日の前日で、寒い土曜日に雪がふっていた", "おじいさんの誕生日の次の日で、雨がふっていた", "月曜日で、店が休みだった"], 2,
    "第1段落：It was **the day before** Grandpa's seventieth birthday.（誕生日の**前日**）＋ It was a **cold Saturday**, and **snow** was falling.",
    [("", "the day before（前日）"), ("", "○ 前日・寒い土曜日・雪"), ("", "the day before"), ("", "Saturday")], cont=False, pos=3),
 RQ(U, "(2)", "下線部(イ)　新しい時計を買えない理由", "下線部(イ)について、その理由として最も適切なものを選びなさい。",
    ["お金がなかったから", "その時計は親友からのプレゼントだったから", "新しい時計が気に入らなかったから", "時計屋が遠かったから"], 2,
    "すぐあとの文：This watch was **a present from my best friend**. → 大切な親友からの贈り物なので、ほかの時計にはかえられない。",
    [("", "書いていない"), ("", "○ すぐあとの文"), ("", "書いていない"), ("", "書いていない")], pos=1),
 RQ(U, "(3)", "下線部(ウ)　心臓が止まりそうだった理由", "下線部(ウ)について、その理由として最も適切なものを選びなさい。",
    ["店の人の声がふるえていたから", "修理代が5,000円で、貯金箱には1,200円しかなかったから", "時計がこわれて直らないと言われたから", "雪がひどくなったから"], 2,
    "直前：修理代は **Five thousand yen**。直後：She had **only one thousand two hundred yen**. → お金が足りないとわかっておどろいた。",
    [("", "理由ではない"), ("", "○ 前後の金額"), ("", "直せる話をしている"), ("", "書いていない")], pos=4),
 RQ(U, "(4)", "下線部(エ)　さいふを出した目的", "下線部(エ)について、その目的として最も適切なものを選びなさい。",
    ["ハナにお金をあげるため", "ハナにおつりをわたすため", "中の紙を出して、ハナからおじいさんにわたしてもらうため", "時計をさいふに入れるため"], 3,
    "直後：took a small piece of paper **out of it**（中から小さな紙を出した）→「**この紙をおじいさんにわたしてね**」。紙はあとで2人の古い写真だとわかる。",
    [("", "お金はわたしていない"), ("", "まだお金を受け取っていない"), ("", "○ give this paper to your grandpa"), ("", "書いていない")], pos=4),
 RQ(U, "(5)", "下線部(オ)　2日後に知ったこと", "下線部(オ)について、2日後に知ったこととして最も適切なものを選びなさい。",
    ["店の人は時計を直せなかった", "店の人はおじいさんの親友のタロウだった", "おじいさんは時計屋で働いていた", "時計は新しく買ったものだった"], 2,
    "第5段落：The man was **Grandpa's best friend**.（Taro? Is that really you?）",
    [("", "The watch began to tick again → 直った"), ("", "○ 第5段落"), ("", "書いていない"), ("", "書いていない")], pos=1),
 RQ(U, "(6)", "本文の内容に合うもの", "本文の内容に合うものとして最も適切なものを選びなさい。",
    ["ハナは貯金箱を持って、時計屋まで歩いて行った", "おじいさんの時計は5年前に止まった", "店の人は20年前にこの町にもどってきた", "おじいさんはハナに新しい時計を買ってもらった"], 1,
    "第1段落：Hana **walked to the old clock shop** on Main Street **with her money box**.",
    [("", "○"), ("", "two years ago（2年前）"), ("", "ten years ago（10年前）"), ("", "直してもらった")], pos=2),
]
JP = ["おじいちゃんの70歳の誕生日の前の日だった。寒い土曜日で、町には雪がふっていた。9歳のハナは貯金箱を持って、メイン通りの古い時計屋まで歩いた。おじいちゃんにプレゼントを買いたかったのだ。",
      "おじいちゃんは懐中時計を持っていたが、それは2年前に止まっていた。おじいちゃんはよくそれを取り出してながめていた。「新しいのを買ったら？」とハナは一度聞いたことがある。おじいちゃんはほほえんで言った。「新しいのは買えないんだよ。この時計はいちばんの親友からのプレゼントなんだ。若いころ、彼は遠くの町に引っこして、それきり一度も会えなかったんだ。」",
      "店では、白髪の老人が小さな机で仕事をしていた。ハナはおじいちゃんの時計を見せて「これ、直せますか」と聞いた。その人は長い間時計を見ていた。それから裏返して、裏の名前を読んだ。「これをどこで手に入れたの？」と彼はたずねた。声がふるえていた。",
      "「おじいちゃんのです」とハナは言った。「いくらかかりますか。」その人は「5,000円だよ」と言った。ハナの心臓は止まりそうになった。貯金箱には1,200円しかなかった。ハナは泣き出した。その人はしばらくだまっていた。それからさいふを取り出し、中から小さな紙を1枚出した。「1,000円で直してあげよう」と彼は言った。「月曜日にまた来てね。それからこの紙をおじいさんにわたしてくれるかな。」",
      "2日後、ハナは本当のことを知った。おじいちゃんといっしょにもどると、老人は戸口で待っていた。おじいちゃんは彼を見て言った。「タロウ？本当にきみなのか？」その人はおじいちゃんの親友だったのだ。彼は10年前にこの町にもどり、店を開いていた。さいふから出した紙は、2人の少年の古い写真だった。2人の老人はだき合って泣いた。時計はまたカチカチと動き出した。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（物語）", LEAD, items, JP, None)
