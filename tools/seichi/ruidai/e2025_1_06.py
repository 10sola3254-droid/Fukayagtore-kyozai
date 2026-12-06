# -*- coding: utf-8 -*-
# 類題プリント 2025年度 第1回 英語 大問F（長文読解：伝記）
from etool import *

META = EMETA(2025, 1, "F", "長文読解（伝記）")
U = "長文読解"

QA1 = QA(1, "伝記は「年・年れい」と出来事を表にする", "数字に印",
         PSG("", ["Ichiro was born in 1950. When he was ten, he moved to Osaka. In 1975, he opened a small restaurant. "
                  "Ten years later, he wrote a cookbook, and it became very popular."]),
         [("", "1985年の出来事として最も適切なものを選びなさい。"
               + CH("イチローが生まれた", "大阪に引っこした", "レストランを開いた", "料理の本を書いた", cols=2))], space=8)
AA1 = AP(U, "A 型の確認①", "伝記は「年・年れい」と出来事を表にする", "1985年の出来事", "④",
  [("年と出来事を表にする", TABLE(["年", "出来事"], [["1950", "生まれた"], ["1960（10歳）", "大阪に引っこした"], ["1975", "レストランを開いた"],
                                                ["1985（その10年後）", "料理の本を書いた"]])),
   ("「〜年後」は計算する", "**Ten years later**（10年後）→ 1975 ＋ 10 ＝ **1985**。")],
  miss=[("1985 という数字が本文にないので迷う", "later・after・when he was 〜 で年を計算する")])

QA2 = QA(2, "一文を入れる位置は「つなぎの言葉」と前後の内容", "However・But・So に印",
         PSG("", ["【A】 Ken wanted to be a pilot. 【B】 He studied English and science very hard. 【C】 Finally, he became a pilot at the age of 25. 【D】"]),
         [("", "次の文が入る位置を選びなさい。<br>However, he failed the test two times."
               + CH("【A】", "【B】", "【C】", "【D】", cols=4))], space=8)
AA2 = AP(U, "A 型の確認②", "一文を入れる位置は「つなぎの言葉」と前後の内容", "However, he failed the test two times. の位置", "③　【C】",
  [("つなぎの言葉に印", "**However**（しかし）→ 前と反対の内容が来る。「一生けんめい勉強した。**しかし**2回不合格になった」。"),
   ("後ろとのつながり", "そのあと **Finally**（最後には）パイロットになった、と自然につながる。")],
  miss=[("【D】に入れる", "パイロットになったあとに「不合格」は流れが合わない")])

PASS = PSG("", [
 "Noguchi Hideyo was born in 1876 in a small village in Fukushima. When he was a baby, he fell into a fireplace and burned his left hand badly. "
 "His family was poor, so they could not take him to a doctor. 【A】 His mother was very sad, but she always told him, \"You can't work in the fields with that hand. "
 "So study hard.\" Hideyo never forgot his mother's (ア).",
 "【B】 When Hideyo was fifteen, a doctor did an operation on his hand. After that, he could move his fingers a little. "
 "Hideyo was very happy and decided to become a doctor to help sick people. He studied hard and passed a difficult test for doctors at the age of twenty. 【C】",
 "In 1900, Hideyo went to the United States. He worked at a famous research center in New York and studied many diseases. "
 "He became famous around the world. His mother sent him a letter, and it said, \"Please come back. I want to see you.\" "
 "In 1915, he went back to Japan and met his mother again. 【D】",
 "Later, Hideyo studied yellow fever in South America and Africa. In Africa, many people were dying of the disease. "
 "Hideyo could not leave (イ) <u>such a situation</u>, and he worked day and night. But he got yellow fever himself and died in 1928. "
 "Today, people still remember him as a doctor who worked hard for others. From 2004 to 2024, his picture was on the 1,000-yen bill."],
 note="〔注〕fireplace いろり／burn やけどする／field 畑／operation 手術／research center 研究所／disease 病気／yellow fever 黄熱病／bill 紙幣")
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS
items = [
 RQ(U, "(1)", "空所(ア)　母親の何？", "空所(ア)に入る最も適切な語を選びなさい。", ["money", "words", "house", "name"], 2,
    "前の文：母はいつも「その手では畑仕事ができない。だから勉強しなさい」と**言った**（told him）→ 母の**言葉**を忘れなかった。",
    [("お金", "家は貧しかった"), ("言葉", "told him 〜 の内容"), ("家", "話に合わない"), ("名前", "話に合わない")], cols=4),
 RQ(U, "(2)", "1900年の出来事", "1900年の出来事として最も適切なものを選びなさい。",
    ["英世が生まれた", "英世が手の手術を受けた", "英世がアメリカに行った", "英世が日本にもどって母に会った"], 3,
    "第3段落：**In 1900**, Hideyo went to the United States.",
    [("", "1876年"), ("", "15歳のとき"), ("", "In 1900 の文"), ("", "1915年")]),
 RQ(U, "(3)", "文を入れる位置", "次の文は本文中の【A】〜【D】のどこに補うのが適切か。<br>Some children in the village laughed at him because of his hand.",
    ["【A】", "【B】", "【C】", "【D】"], 1,
    "入れる文「村の子どもの中には、手のことで彼を笑う子もいた」→ やけどの話のすぐあと、母が悲しんだ話の前の【A】。",
    [("", "やけど → 笑われた → 母が悲しむ、とつながる"), ("", "手術の話の前。母の言葉のあとで流れが切れる"), ("", "医者になったあと"), ("", "母と再会したあと")], cols=4),
 RQ(U, "(4)", "such a situation が指すもの", "下線部(イ)が指すものとして最も適切なものを選びなさい。",
    ["アフリカで多くの人が黄熱病で死にかけている状況", "英世の家が貧しい状況", "母が英世に会いたがっている状況", "英世が世界で有名になった状況"], 1,
    "such ＝「そのような」→ すぐ前の文：In Africa, **many people were dying of the disease**.",
    [("", "すぐ前の文"), ("", "第1段落の話"), ("", "第3段落の話"), ("", "第3段落の話")], pos=2),
 RQ(U, "(5)", "英世について一致しないもの", "野口英世について本文と<b>一致しない</b>ものを選びなさい。",
    ["赤ちゃんのとき、左手にひどいやけどをした。", "20歳で医者の試験に合格した。", "アメリカで研究をしたあと、一度も日本にもどらなかった。", "自分も黄熱病にかかって亡くなった。"], 3,
    "第3段落：In 1915, he **went back to Japan** and met his mother again.（日本にもどった）",
    [("", "burned his left hand badly"), ("", "at the age of twenty"), ("", "1915年に日本にもどっている"), ("", "he got yellow fever himself and died")]),
 RQ(U, "(6)", "本文のタイトル", "本文のタイトルとして最も適切なものを選びなさい。",
    ["The History of Yellow Fever", "A Doctor Who Worked Hard for Others", "How to Become Rich", "Life in Fukushima"], 2,
    "子ども時代 → 医者になる → 世界で研究 → 人のために働き亡くなった。全部「人のためにがんばった医者・野口英世」の話。最後の文 a doctor who worked hard for others。",
    [("黄熱病の歴史", "第4段落だけ"), ("人のために懸命に働いた医者", "全体の内容・最後の文"), ("お金持ちになる方法", "話に合わない"), ("福島のくらし", "第1段落だけ")], cols=1, pos=4),
]
JP = ["野口英世は1876年、福島の小さな村で生まれた。赤ちゃんのとき、いろりに落ちて左手にひどいやけどをした。家が貧しかったので、医者に連れて行くことができなかった。（村の子どもの中には、手のことで彼を笑う子もいた。）母はとても悲しんだが、いつも彼に「その手では畑仕事はできない。だから一生けんめい勉強しなさい」と言った。英世は母の言葉を決して忘れなかった。",
      "英世が15歳のとき、ある医者が彼の手の手術をした。そのあと、少し指を動かせるようになった。英世はとても喜び、病気の人を助けるために医者になろうと決めた。一生けんめい勉強し、20歳で医者になるための難しい試験に合格した。",
      "1900年、英世はアメリカへ行った。ニューヨークの有名な研究所で働き、たくさんの病気を研究した。彼は世界中で有名になった。母は手紙を送り、そこには「帰ってきてください。会いたいです」と書いてあった。1915年、英世は日本に帰り、母と再会した。",
      "その後、英世は南アメリカとアフリカで黄熱病を研究した。アフリカでは多くの人がその病気で死にかけていた。英世はそのような状況を放っておけず、昼も夜も働いた。しかし自分も黄熱病にかかり、1928年に亡くなった。今でも人々は、彼を人のために懸命に働いた医者として覚えている。2004年から2024年まで、彼の肖像は1,000円札にのっていた。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（伝記）", LEAD, items, JP, None)
