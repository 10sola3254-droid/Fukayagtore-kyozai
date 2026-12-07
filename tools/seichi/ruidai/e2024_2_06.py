# -*- coding: utf-8 -*-
# 類題プリント 2024年度 第2回 英語 大問F（長文読解：説明文）
from etool import *

META = EMETA(2024, 2, "F", "長文読解（説明文）")
U = "長文読解"

QA1 = QA(1, "「当てはまらないもの」は1つずつ本文と照らす", "選択肢ごとに○×をつける",
         PSG("", ["Bamboo grows very fast. Some kinds can grow about one meter in a day. People in Japan have used it to make baskets, "
                  "chopsticks, and toys for a long time. Young bamboo, takenoko, is also eaten in spring."]),
         [("", "bamboo の説明として<b>当てはまらないもの</b>を選びなさい。" + CH("1日に約1メートルのびるものがある", "かごやはしに使われてきた",
                                                                       "若い竹は春に食べられる", "冬にだけ大きくなる", cols=2))], space=8)
AA1 = AP(U, "A 型の確認①", "「当てはまらないもの」は1つずつ○×", "bamboo の説明として当てはまらないもの", "④",
  [("1つずつ本文と照らす", TABLE(["選択肢", "本文", "○×"], [["① 1日に約1メートル", "about one meter in a day", "○"], ["② かご・はし", "baskets, chopsticks", "○"],
                                                         ["③ 春に食べる", "is also eaten in spring", "○"], ["④ 冬にだけ大きくなる", "書いていない", "×＝答え"]]))],
  miss=[("「書いていない」を見のがす", "当てはまらないもの＝本文と反対か、本文に書いていないもの")])

QA2 = QA(2, "「理由」は because・so・〜ので を探す", "下線部の前後の文",
         PSG("", ["Many people in the town stopped using plastic bags. <u>The shops were happy.</u> "
                  "This is because they did not have to buy so many bags."]),
         [("", "下線部の理由として最も適切なものを選びなさい。" + CH("袋をたくさん買わなくてよくなったから", "客がふえたから", "袋が高く売れたから", "町がきれいになったから", cols=2))], space=8)
AA2 = AP(U, "A 型の確認②", "理由は because のあとを読む", "The shops were happy. の理由", "①",
  [("理由の目じるし", "すぐあとの **This is because** 〜（これは〜だからだ）に理由がある。"),
   ("訳す", "they did not have to buy so many bags ＝ 袋をそんなにたくさん**買わなくてよくなった**。")],
  miss=[("④「町がきれいになった」を選ぶ", "ありそうでも、本文に書いていない理由は選ばない")])

PASS = PSG("", [
 "Do you finish all the food on your plate? Every day, a lot of food that people can still eat is thrown away. "
 "(ア) <u>This problem</u> is called \"food loss.\" It happens in many places, such as farms, factories, shops, restaurants, and homes.",
 "In 2021, the United Nations made (イ) <u>a report about food waste</u>. It said that about 17% of the food sold to people around the world was wasted. "
 "It also said that more than half of that waste came from homes, not from shops or restaurants. "
 "In Japan, about 4.7 million tons of food was lost in 2022. That is like every person in Japan throwing away a rice ball every day.",
 "Why is so much food thrown away? One reason is (ウ) <u>\"ugly\" vegetables</u>. Some carrots are too short, and some cucumbers are not straight. "
 "They taste as good as other vegetables, but shops often don't sell them because people don't choose them. So farmers throw many of them away.",
 "Some people are trying to change this. In many cities, there are (エ) <u>food banks</u>. They get food from companies and shops when it can still be eaten "
 "but can't be sold, for example, when the box is damaged. Then they give it to families and children who need help. "
 "Some restaurants also let people take home the food they could not finish.",
 "But (オ) <u>it is not easy to stop food loss only by the efforts of companies and shops.</u> "
 "Each of us buys, cooks, and eats food every day, and much of the waste happens in our kitchens. "
 "If we buy only what we need and eat everything we cook, we can make a big difference."],
 note="〔注〕throw away 〜 〜を捨てる／the United Nations 国際連合／waste むだ・捨てられたもの／million 100万／ugly 見た目の悪い／"
      "cucumber キュウリ／straight まっすぐな／damaged いたんだ／effort 努力")
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS
items = [
 RQ(U, "(1)", "下線部(ア)「食品ロス」：当てはまらないもの", "下線部(ア)「食品ロス」の説明として<b>当てはまらないもの</b>を選びなさい。",
    ["まだ食べられる食べ物が捨てられること", "毎日、多くの食べ物が捨てられている", "レストランや家庭でも起きている", "工場では起きていない"], 4,
    "第1段落：It happens in many places, such as farms, **factories**, shops, restaurants, and homes. → 工場でも起きている。④が本文と反対。",
    [("", "food that people can still eat is thrown away"), ("", "Every day, a lot of food 〜"), ("", "restaurants, and homes"), ("", "factories とある → 反対＝答え")], cont=False),
 RQ(U, "(2)", "下線部(イ)「報告書」：当てはまらないもの", "下線部(イ)の内容として<b>当てはまらないもの</b>を選びなさい。",
    ["国際連合が2021年に出した", "世界で売られた食べ物の約17％が捨てられた", "捨てられた食べ物の半分以上は店やレストランから出た", "捨てられた食べ物の半分以上は家庭から出た"], 3,
    "第2段落：more than half of that waste came **from homes, not from shops or restaurants**. → ③は反対。",
    [("", "In 2021, the United Nations made 〜"), ("", "about 17% of the food 〜 was wasted"), ("", "not from shops or restaurants → 反対＝答え"), ("", "came from homes")], pos=2),
 RQ(U, "(3)", "下線部(ウ)「見た目の悪い野菜」の説明", "下線部(ウ)の説明として最も適切なものを選びなさい。",
    ["味がほかの野菜より悪い", "形が悪いため店で売られず、多くが捨てられる", "農家がわざと作っている", "店でいちばん人気がある"], 2,
    "第3段落：味は同じくらいよい（taste as good as）が、選ばれないので店で**売られず**、農家が**捨てる**。",
    [("", "taste as good as other vegetables → 反対"), ("", "○ shops don't sell / farmers throw away"), ("", "書いていない"), ("", "people don't choose them → 反対")], pos=4),
 RQ(U, "(4)", "下線部(エ)「フードバンク」：当てはまらないもの", "下線部(エ)の説明として<b>当てはまらないもの</b>を選びなさい。",
    ["多くの都市にある", "会社や店から、まだ食べられる食べ物をもらう", "もらった食べ物を、助けが必要な家族や子どもにわたす", "食べ残しを持ち帰れるようにする"], 4,
    "④「食べ残しを持ち帰れるようにする」のは **Some restaurants**（一部のレストラン）。フードバンクの説明ではない。",
    [("", "In many cities, there are food banks"), ("", "get food from companies and shops"), ("", "give it to families and children"), ("", "レストランの話 → 答え")], pos=1),
 RQ(U, "(5)", "下線部(オ)　理由", "下線部(オ)「会社や店の努力だけで食品ロスを止めるのは簡単ではない」の理由として最も適切なものを選びなさい。",
    ["会社や店は食品ロスに関心がないから", "私たちが毎日食べ物を買い、料理し、食べていて、多くのむだが家庭の台所で起きているから", "フードバンクの数が少ないから", "野菜の値段が高いから"], 2,
    "すぐあとの文：Each of us buys, cooks, and eats food every day, and **much of the waste happens in our kitchens**. 第2段落の「半分以上は家庭から」とも合う。",
    [("", "書いていない"), ("", "○ すぐあとの文"), ("", "書いていない"), ("", "書いていない")]),
 RQ(U, "(6)", "本文の内容に合うもの", "本文の内容に合うものとして最も適切なものを選びなさい。",
    ["日本の食品ロスは、1人が毎日おにぎりを1つ捨てるくらいの量だ", "見た目の悪い野菜は栄養が少ない", "フードバンクは食べ物を店に売っている", "必要な分だけ買っても食品ロスは減らない"], 1,
    "第2段落：That is like every person in Japan **throwing away a rice ball every day**.",
    [("", "○ 第2段落"), ("", "書いていない"), ("", "give it to families → 売っていない"), ("", "we can make a big difference → 反対")], pos=3),
]
JP = ["あなたはお皿の食べ物をすべて食べきりますか。毎日、まだ食べられるたくさんの食べ物が捨てられています。この問題は「食品ロス」と呼ばれます。それは農場、工場、店、レストラン、家庭など、多くの場所で起きています。",
      "2021年、国際連合は食べ物のむだについての報告書を出しました。それによると、世界中で人々に売られた食べ物の約17％が捨てられていました。また、そのむだの半分以上は、店やレストランではなく家庭から出ていました。日本では2022年に約470万トンの食べ物が失われました。それは日本の1人1人が毎日おにぎりを1つ捨てているようなものです。",
      "なぜそんなに多くの食べ物が捨てられるのでしょうか。1つの理由は「見た目の悪い」野菜です。短すぎるニンジンや、まっすぐでないキュウリがあります。ほかの野菜と同じくらいおいしいのに、人々が選ばないので、店はそれらを売らないことが多いのです。だから農家はその多くを捨ててしまいます。",
      "これを変えようとしている人たちもいます。多くの都市にフードバンクがあります。フードバンクは、たとえば箱がいたんでいるときなど、まだ食べられるのに売れない食べ物を会社や店からもらいます。そして助けが必要な家族や子どもたちにそれをわたします。食べきれなかった料理を持ち帰らせてくれるレストランもあります。",
      "しかし、会社や店の努力だけで食品ロスを止めるのは簡単ではありません。私たち1人1人が毎日食べ物を買い、料理し、食べていて、むだの多くは私たちの台所で起きているのです。必要なものだけを買い、作ったものを全部食べれば、大きなちがいを生むことができます。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（説明文）", LEAD, items, JP, None)
