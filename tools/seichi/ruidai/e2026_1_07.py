# -*- coding: utf-8 -*-
# 類題プリント 2026年度 第1回 英語 大問G（長文読解：物語）
from etool import *

META = EMETA(2026, 1, "G", "長文読解（物語）")
U = "長文読解"

QA1 = QA(1, "he・him・it が指すものを、入れてたしかめる", "前の名詞を入れてみる",
         PSG("", ["Mika has a cat named Kuro. One day, Kuro did not come home. Mika and her father looked for <u>him</u> "
                  "all night. The next morning, a neighbor found Kuro in his garden and brought him to Mika."]),
         [("", "下線部 him が指すものを選びなさい。" + CH("Mika's father", "Kuro", "the neighbor", "Mika", cols=4))], space=8)
AA1 = AP(U, "A 型の確認①", "he・him・it が指すものを、入れてたしかめる", "him が指すもの", "②　Kuro",
  [("him ＝「男の人・オスの動物 1つ」。前の名詞を候補にする", "候補：Kuro（ねこ）、her father（父）。"),
   ("入れて意味が通るか",
    TABLE(["入れる語", "文の意味", ""], [["her father", "ミカと父は**父**を一晩中さがした", "×"], ["Kuro", "ミカと父は**クロ**を一晩中さがした", "○（前の文で帰ってこなかった）"]]))],
  miss=[("すぐ前の her father を選ぶ", "入れてみると「父が父をさがす」になり変")])

QA2 = QA(2, "「内容に合うもの」は選択肢のキーワードで本文を探す", "人・時・数をくらべる",
         PSG("", ["Ken went to the park with his sister on Sunday. They played tennis for two hours. "
                  "After that, they bought ice cream at a shop near the station and went home by bus."]),
         [("", "本文の内容に合うものを選びなさい。"
               + CH("Ken went to the park with his brother.", "Ken and his sister played tennis for three hours.",
                    "They bought ice cream near the station.", "They went home on foot.", cols=1))], space=8)
AA2 = AP(U, "A 型の確認②", "「内容に合うもの」は選択肢のキーワードで本文を探す", "本文の内容に合うもの", "③",
  [("選択肢のキーワードを本文で探し、ちがう所に×",
    TABLE(["選択肢", "本文", ""], [["with his **brother**", "with his **sister**", "×"], ["for **three** hours", "for **two** hours", "×"],
                                ["ice cream near the station", "at a shop near the station", "○"], ["**on foot**（歩いて）", "**by bus**", "×"]]))],
  miss=[("1か所だけ見て○にする", "人・時間・数・乗りものを全部くらべる")])

PASS = PSG("", [
 "Ben was a twelve-year-old boy. On Saturdays, he helped his grandfather at his small bakery. "
 "One Saturday morning, his grandfather said, \"Ben, Mrs. Green ordered a birthday cake. Can you take it to her house? "
 "It's on the other side of the river.\" Ben's bike was broken, and there were no buses on Saturday mornings, so he decided to go (ア).",
 "Ben walked carefully with the big cake box. When he was crossing the bridge, he saw a small white dog in the river. "
 "It was trying to swim, but the water was too fast. Ben put the box down and ran down to the river. "
 "He caught the dog and carried it out of the water. His clothes got wet, but the dog was safe.",
 "Some people on the bridge saw this and came down to him. (イ) <u>\"Are you all right?\" one woman asked.</u> "
 "\"Yes, I'm fine,\" Ben said. Then a man said, \"That's Mr. Hill's dog, Max. Mr. Hill has been looking for (ウ) <u>him</u> since yesterday.\"",
 "Ben remembered the cake. He ran back up to the bridge. The box was still there, and the cake was not broken. "
 "He carried the cake and walked with Max to Mr. Hill's house first. Mr. Hill was very happy. \"Thank you so much. Max is part of my family,\" he said. "
 "Then Ben went to Mrs. Green's house. He was an hour late. \"I'm very sorry,\" he said, and he told her the story.",
 "A week later, a picture of Ben and Max was in the town newspaper. (エ) <u>The story</u> said, "
 "\"A boy saved a dog from the river on his way to deliver a cake.\" Many people came to the bakery to see Ben. "
 "Mrs. Green came, too, and said, \"Your cake was delicious, and your story was even better!\"",
 "Ben's grandfather had (オ) <u>an idea</u>. He made a new cookie in the shape of a small dog and named it \"Max Cookie.\" "
 "It soon became the most popular item in the bakery. Every Saturday, Ben told the story of Max to the children who bought the cookies."],
 note="〔注〕bakery パン屋／order 注文する／cross 渡る／deliver 届ける／in the shape of 〜 〜の形の／item 品物")
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS
items = [
 RQ(U, "(1)", "空所(ア)　何で行く？", "空所(ア)に入る最も適切なものを選びなさい。", ["by bike", "by bus", "by car", "on foot"], 4,
    "(ア)の前：自転車はこわれていて（bike was broken）、土曜の朝はバスがない（no buses）。次の段落で Ben **walked**（歩いた）。",
    [("自転車で", "こわれている"), ("バスで", "土曜の朝はバスがない"), ("車で", "12歳で運転できない・書いていない"), ("歩いて", "次の段落 Ben walked")], cols=4),
 RQ(U, "(2)", "女の人がたずねた理由", "下線部(イ)のように女の人がたずねた理由として最も適切なものを選びなさい。",
    ["ベンがケーキを落としたから", "ベンが川に入って犬を助け、服がぬれていたから", "ベンが道に迷っていたから", "ベンが泣いていたから"], 2,
    "前の段落：ベンは川に下りて犬を助け、His clothes **got wet**（服がぬれた）。人々は this（それ）を見て下りてきた。",
    [("", "ケーキの箱は橋の上に置いた"), ("", "前の段落の内容"), ("", "書いていない"), ("", "書いていない")]),
 RQ(U, "(3)", "him が指すもの", "下線部(ウ) him が指すものを選びなさい。", ["Ben", "Mr. Hill", "the man", "the dog"], 4,
    "「ヒルさんは昨日から him をさがしている」。前の文 That's Mr. Hill's dog, Max. → him ＝ **犬（マックス）**。",
    [("ベン", "ベンはここにいる"), ("ヒルさん", "ヒルさんが自分をさがすことになる"), ("男の人", "話している本人"), ("犬（マックス）", "入れると意味が通る")], cols=4),
 RQ(U, "(4)", "新聞にのった話", "下線部(エ)の内容として最も適切なものを選びなさい。",
    ["犬が男の子を川から助けた", "男の子が新しいケーキを考えた", "男の子がケーキを届ける途中で、犬を川から助けた", "パン屋が新しく開店した"], 3,
    "The story said, \"A boy **saved a dog** from the river **on his way to deliver a cake**.\"（ケーキを届ける途中で犬を川から助けた）",
    [("", "助けたのは男の子"), ("", "書いていない"), ("", "下線部の後ろと同じ"), ("", "書いていない")]),
 RQ(U, "(5)", "おじいさんのアイデア", "下線部(オ)の内容として最も適切なものを選びなさい。",
    ["ベンに新しい自転車を買うこと", "犬をパン屋で飼うこと", "新聞社に手紙を書くこと", "犬の形のクッキーを作り、「マックス・クッキー」と名づけること"], 4,
    "次の文：He made a new cookie **in the shape of a small dog** and **named it \"Max Cookie.\"**",
    [("", "書いていない"), ("", "マックスはヒルさんの犬"), ("", "書いていない"), ("", "次の文と同じ")]),
 RQ(U, "(6)", "本文の内容に合うもの", "本文の内容に合うものを選びなさい。",
    ["Ben went to Mrs. Green's house by bus.", "Ben went to Mr. Hill's house before he went to Mrs. Green's house.",
     "The cake was broken when Ben came back to the bridge.", "Mrs. Green was angry and didn't eat the cake."], 2,
    "第4段落：to Mr. Hill's house **first** … **Then** Ben went to Mrs. Green's house.（先にヒルさんの家、それからグリーンさんの家）",
    [("バスで行った", "歩いて行った"), ("グリーンさんの家の前にヒルさんの家に行った", "first … Then … と合う"),
     ("ケーキはこわれていた", "the cake was **not** broken"), ("グリーンさんはおこって食べなかった", "Your cake was delicious と言っている")]),
]
JP = ["ベンは12歳の男の子だった。毎週土曜日、おじいさんの小さなパン屋を手伝っていた。ある土曜日の朝、おじいさんが言った。「ベン、グリーンさんが誕生日ケーキを注文したんだ。家まで持っていってくれるかい？川の向こう側だよ。」ベンの自転車はこわれていて、土曜の朝はバスがなかったので、歩いて行くことにした。",
      "ベンは大きなケーキの箱を持って気をつけて歩いた。橋を渡っているとき、川の中に小さな白い犬が見えた。泳ごうとしていたが、流れが速すぎた。ベンは箱を置いて、川へかけ下りた。犬をつかまえて水から運び出した。服はぬれたが、犬は無事だった。",
      "橋の上の何人かがこれを見て、ベンのところへ下りてきた。「だいじょうぶ？」と1人の女の人がたずねた。「はい、だいじょうぶです」とベンは言った。すると男の人が言った。「それはヒルさんの犬のマックスだよ。ヒルさんは昨日からずっとその犬をさがしているんだ。」",
      "ベンはケーキのことを思い出した。走って橋へもどった。箱はまだそこにあり、ケーキはこわれていなかった。ベンはケーキを持ち、マックスといっしょにまずヒルさんの家へ歩いて行った。ヒルさんはとても喜んだ。「本当にありがとう。マックスは家族の一員なんだ」と言った。それからベンはグリーンさんの家へ行った。1時間おくれていた。「本当にすみません」と言って、ベンはその話をした。",
      "1週間後、ベンとマックスの写真が町の新聞にのった。記事には「ケーキを届ける途中で、男の子が犬を川から助けた」と書いてあった。たくさんの人がベンに会いにパン屋へ来た。グリーンさんも来て、「あなたのケーキはおいしかったけれど、あなたの話はもっとよかったわ！」と言った。",
      "ベンのおじいさんはあることを思いついた。小さな犬の形の新しいクッキーを作り、「マックス・クッキー」と名づけたのだ。それはすぐにパン屋でいちばん人気の品物になった。毎週土曜日、ベンはクッキーを買う子どもたちにマックスの話をした。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（物語）", LEAD, items, JP, None)
