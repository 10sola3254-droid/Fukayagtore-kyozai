# -*- coding: utf-8 -*-
# 類題プリント 2025年度 第2回 英語 大問E（長文読解：説明文）
from etool import *

META = EMETA(2025, 2, "E", "長文読解（説明文）")
U = "長文読解"

QA1 = QA(1, "下線部の「合致するもの」は下線部のまわりの文だけで決める", "下線部の前後2文",
         PSG("", ["Many people drink <u>green tea</u> in Japan. It came from China about 1,200 years ago. "
                  "At first, only rich people drank it. Later, it became popular among ordinary people."]),
         [("", "下線部についての説明として本文の内容に合うものを選びなさい。"
               + CH("日本で生まれ、中国に伝わった", "約1,200年前に中国から来た", "今もお金持ちだけが飲む", "最近日本で作られ始めた", cols=2))], space=8)
AA1 = AP(U, "A 型の確認①", "下線部の説明は前後の文だけで決める", "green tea についての説明", "②",
  [("下線部のあとの文を1文ずつ選択肢とくらべる",
    TABLE(["選択肢", "本文", ""], [["① 日本で生まれた", "came **from China**", "×"], ["② 約1,200年前に中国から", "from China about 1,200 years ago", "○"],
                                ["③ 今もお金持ちだけ", "**At first** only rich people → Later popular", "×"], ["④ 最近作られ始めた", "1,200年前から", "×"]]))],
  miss=[("③ を選ぶ", "「最初は」お金持ちだけ。今は多くの人が飲む")])

QA2 = QA(2, "英文の意味は「主語・動詞」を先に見つける", "主語と動詞に線",
         PSG("", ["<u>The number of children in this town is getting smaller every year.</u>"]),
         [("", "下線部の意味として最も適切なものを選びなさい。"
               + CH("この町の子どもの数は毎年少なくなっている", "この町の子どもは毎年小さくなっている", "この町の子どもは数を数えるのが苦手だ", "この町は毎年大きくなっている", cols=1))], space=8)
AA2 = AP(U, "A 型の確認②", "英文の意味は主語・動詞を先に見つける", "The number of children … is getting smaller", "①",
  [("主語と動詞", ["主語：**The number of children** in this town（この町の**子どもの数**）", "動詞：**is getting smaller**（だんだん小さく＝少なくなっている）"]),
   ("the number of 〜 ＝「〜の数」", "number が主語なので、小さくなっているのは「数」。②は「子ども自身が小さい」になってしまう。")],
  miss=[("children を主語と考えて②", "主語の中心は number（数）")])

PASS = PSG("", [
 "Bees are small insects, but they are very important for us. When bees fly from flower to flower, they carry pollen. "
 "This helps plants make fruits and seeds. About one-third of the food we eat, such as apples, strawberries, and almonds, depends on bees and other insects.",
 "People have also used (1) <u>honey</u> for a long time. In ancient Egypt, people used honey not only as food but also as medicine. "
 "They put it on cuts because it helped them get better. Even today, some doctors use honey for small cuts and burns.",
 "In California in the United States, there are huge farms of (2) <u>almond trees</u>. The farms are so big that the bees there are not enough. "
 "So every spring, beekeepers bring millions of bees to the farms by truck. Without these bees, farmers could not grow almonds.",
 "However, (3) <u>the number of bees is going down around the world</u>. Some chemicals used on farms are bad for bees. "
 "Also, cities are getting bigger, and there are fewer flowers for bees to visit.",
 "What can we do? We can grow flowers in our gardens or on our balconies. We can also buy honey from local beekeepers. "
 "Bees help us every day, so we should help them, too. Our food will be safe only if (4)."],
 note="〔注〕insect 昆虫／pollen 花粉／one-third 3分の1／depend on 〜 〜にたよる／ancient Egypt 古代エジプト／cut 切り傷／beekeeper 養蜂家／chemical 化学薬品")
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS
items = [
 RQ(U, "(1)", "下線部(1)　はちみつについて", "下線部(1)についての説明として本文の内容に合致するものを選びなさい。",
    ["古代エジプトでは食べ物としてだけ使われた", "古代エジプトでは薬としても使われ、今も小さな切り傷に使う医者がいる",
     "はちみつは切り傷を悪くするので使ってはいけない", "はちみつは最近になって初めて薬として使われた"], 2,
    "第2段落：not only as food **but also as medicine**（食べ物としてだけでなく薬としても）／Even today, some doctors use honey for small cuts。",
    [("", "not only 〜 but also … → 薬としても"), ("", "第2段落と合う"), ("", "helped them get better（よくなった）"), ("", "古代エジプトから")]),
 RQ(U, "(2)", "下線部(2)　アーモンドの木について", "下線部(2)についての説明として本文の内容に合致するものを選びなさい。",
    ["カリフォルニアのアーモンド畑には、ハチが十分にいる", "アーモンドはハチがいなくても育てられる",
     "毎年春、養蜂家がトラックで何百万匹ものハチを畑に運ぶ", "アーモンドの木はハチにとって危険である"], 3,
    "第3段落：every spring, beekeepers bring **millions of bees** to the farms **by truck**.",
    [("", "the bees there are **not enough**"), ("", "Without these bees, farmers could not grow almonds"), ("", "第3段落と合う"), ("", "書いていない")]),
 RQ(U, "(3)", "下線部(3)の意味", "下線部(3)の意味として最も適切なものを選びなさい。",
    ["世界中でハチの数が減っている", "ハチは世界中を飛び回っている", "ハチの番号は世界中で決まっている", "世界中の人がハチを数えている"], 1,
    "主語：**the number of bees**（ハチの**数**）　動詞：**is going down**（減っている）　around the world（世界中で）。",
    [("", "主語と動詞の意味どおり"), ("", "going down を「飛ぶ」と読んだ形"), ("", "number を「番号」と読んだ形"), ("", "意味が合わない")], pos=2),
 RQ(U, "(4)", "空所(4)", "空所(4)に入るものとして最も適切なものを選びなさい。",
    ["we build more big cities", "we use more chemicals on farms", "bees can live safely", "we stop eating fruit"], 3,
    "「ハチが私たちを助けているから、私たちもハチを助けるべきだ」→「**ハチが安全にくらせる**ときだけ、食べ物は安全だ」。",
    [("もっと大きな都市を作る", "都市が大きくなるとハチが減る（第4段落）"), ("農場でもっと化学薬品を使う", "ハチに悪い（第4段落）"),
     ("ハチが安全にくらせる", "本文の主張と合う"), ("果物を食べるのをやめる", "話に合わない")], cols=1, pos=4),
 RQ(U, "(5)", "本文と合致するもの", "本文の内容と合致するものを選びなさい。",
    ["私たちの食べ物の約半分はハチにたよっている", "ハチは花から花へ花粉を運び、植物が実や種を作るのを助ける",
     "都市が大きくなって、ハチが訪れる花が増えている", "地元の養蜂家からはちみつを買うのはよくない"], 2,
    "第1段落：When bees fly from flower to flower, they carry **pollen**. This helps plants make **fruits and seeds**.",
    [("", "**one-third**（3分の1）"), ("", "第1段落と合う"), ("", "**fewer** flowers（花が減る）"), ("", "We can also buy honey from local beekeepers（できることの1つ）")]),
]
JP = ["ハチは小さな昆虫だが、私たちにとってとても大切だ。ハチは花から花へ飛ぶとき、花粉を運ぶ。これは植物が実や種を作るのを助ける。リンゴ、イチゴ、アーモンドなど、私たちが食べるものの約3分の1は、ハチなどの昆虫にたよっている。",
      "人々は長い間はちみつも使ってきた。古代エジプトでは、はちみつを食べ物としてだけでなく、薬としても使った。はちみつは傷がよくなるのを助けたので、切り傷にぬった。今でも、小さな切り傷ややけどにはちみつを使う医者もいる。",
      "アメリカのカリフォルニアには、アーモンドの木の巨大な畑がある。畑があまりに大きいので、そこにいるハチだけでは足りない。そこで毎年春、養蜂家たちが何百万匹ものハチをトラックで畑に運ぶ。これらのハチがいなければ、農家の人はアーモンドを育てられないだろう。",
      "しかし、世界中でハチの数が減っている。農場で使われる化学薬品の中にはハチに悪いものがある。また、都市が大きくなり、ハチが訪れる花が少なくなっている。",
      "私たちに何ができるだろうか。庭やベランダで花を育てることができる。地元の養蜂家からはちみつを買うこともできる。ハチは毎日私たちを助けているのだから、私たちもハチを助けるべきだ。ハチが安全にくらせるときにだけ、私たちの食べ物は安全なのだ。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（説明文）", LEAD, items, JP, None)
