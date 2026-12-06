# -*- coding: utf-8 -*-
# 類題プリント 2026年度 第1回 英語 大問E（長文読解：説明文）
from etool import *

META = EMETA(2026, 1, "E", "長文読解（説明文）")
U = "長文読解"

QA1 = QA(1, "「当てはまらないもの」は本文とくらべて消す", "問題の「ない」に線",
         PSG("", ["Lake Biwa is the largest lake in Japan. It is in Shiga. About 14 million people use its water every day. "
                  "There are about 60 kinds of fish in the lake. Many people enjoy fishing and camping there."]),
         [("", "琵琶湖の説明として<b>当てはまらない</b>ものを選びなさい。"
               + CH("日本でいちばん大きな湖", "滋賀県にある", "毎日約1400万人が水を使う", "魚は約6種類しかいない", cols=2))], space=8)
AA1 = AP(U, "A 型の確認①", "「当てはまらないもの」は本文とくらべて消す", "琵琶湖の説明として当てはまらないもの", "④",
  [("問題文の「ない」に線を引く", "「当てはまる」ものを選ぶまちがいがいちばん多い。先に **ない** に線を引く。"),
   ("選択肢を1つずつ本文とくらべる",
    TABLE(["選択肢", "本文", ""], [["① いちばん大きな湖", "the largest lake in Japan", "○"], ["② 滋賀県", "It is in Shiga.", "○"],
                                ["③ 1400万人", "About 14 million people", "○"], ["④ 約6種類", "about **60** kinds of fish", "× → 答え"]]))],
  miss=[("数字を読み飛ばす", "数字・人数・年は、本文の数字と1つずつくらべる")])

QA2 = QA(2, "下線部の語が指すものを前から探す", "it・this・they は前を見る",
         PSG("", ["My brother bought a new camera last week. He took <u>it</u> to the zoo and took many pictures of the animals. "
                  "<u>They</u> were very cute, so he showed the pictures to our family."]),
         [("(1)", "下線部 it が指すものを英語2語で書きなさい。"), ("(2)", "下線部 They が指すものを英語2語で書きなさい。")], space=10)
AA2 = AP(U, "A 型の確認②", "下線部の語が指すものを前から探す", "it と They が指すもの", "(1) a camera（new camera）　(2) the animals",
  [("前の文から「1つのもの」「2つ以上のもの」を探す",
    TABLE(["下線部", "数", "前にある名詞", "入れてみる"], [["it", "1つ", "a new camera", "He took **the camera** to the zoo. ○"],
                                                     ["They", "2つ以上", "the animals・many pictures", "**The animals** were very cute. ○"]])),
   ("入れて意味が通るか確かめる", "They に pictures を入れると「写真がかわいかった」で少し変。かわいいのは動物 → **the animals**。")],
  miss=[("すぐ前の名詞を機械的に選ぶ", "入れてみて意味が通るかで決める")])

PASS = PSG("The Great Barrier Reef", [
 "The (ア) <u>Great Barrier Reef</u> is the largest coral reef in the world. It is in the ocean near the coast of Australia. "
 "It is more than 2,000 kilometers long. It is so big that people can see it from space. "
 "Since 1981, it has been a World Heritage Site. About two million people visit it every year.",
 "There are (イ) <u>a lot of things to enjoy</u> at the reef. Many people like to swim with fish in the clear water. "
 "Diving is also very popular, because you can see beautiful corals of many colors. "
 "People who do not like to swim can get on a boat with a glass bottom and look at the sea under them. "
 "Some visitors fly over the reef in small planes and see it from the sky.",
 "Corals look like plants or rocks, but they are really very small animals. It (ウ) <u>takes</u> a long time for corals to grow. "
 "Some corals grow only one centimeter in a year. Many kinds of fish, sea turtles, and other animals live among the corals.",
 "However, the reef is in danger now. The water of the ocean is getting warmer, and some corals are losing their colors and dying. "
 "(エ) <u>Scientists say that about half of the corals have died in the last thirty years.</u>",
 "The Aboriginal people, the first people of Australia, have lived near the reef for a very long time. "
 "They have old stories about it. Today, many people are working hard to protect (オ) <u>this beautiful place</u> for the future."],
 note="〔注〕coral reef サンゴ礁／coast 海岸／World Heritage Site 世界遺産／bottom 底／in danger 危険な状態で／Aboriginal people アボリジニの人々")
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS
items = [
 RQ(U, "(1)", "当てはまらないもの（数字）", "下線部(ア)の説明として<b>当てはまらない</b>ものを選びなさい。",
    ["世界で最も大きなサンゴ礁である", "宇宙から見ることができるほど大きい", "1981年から世界遺産である", "毎年約20万人が訪れる"], 4,
    "第1段落。About **two million** people（約**200万**人）。million ＝ 100万。",
    [("", "the largest coral reef in the world"), ("", "people can see it from space"), ("", "Since 1981 … a World Heritage Site"), ("", "200万人。20万人ではない")],
    miss=[("two million を「2000」や「20万」と読む", "million ＝ 100万 → two million ＝ 200万")]),
 RQ(U, "(2)", "楽しめることに当てはまらないもの", "下線部(イ)の例として<b>当てはまらない</b>ものを選びなさい。",
    ["魚といっしょに泳ぐ", "底がガラスのボートに乗る", "小さな飛行機で上を飛ぶ", "サンゴを持ち帰る"], 4,
    "第2段落の「〜する」を全部さがして、選択肢と線で結ぶ。本文にないものが答え。",
    [("", "swim with fish"), ("", "a boat with a glass bottom"), ("", "fly over the reef in small planes"), ("", "本文に書いていない")]),
 RQ(U, "(3)", "takes の意味", "下線部(ウ) takes の意味として最も適切なものを選びなさい。",
    ["手に取る", "持っていく", "（時間が）かかる", "連れていく"], 3,
    "It takes ＋ **時間** ＋ for 人・もの ＋ to 〜（〜するのに時間がかかる）。後ろに a long time がある。",
    [("", "take の基本の意味だが、ここでは合わない"), ("", "持っていくものがない"), ("", "後ろが a long time（時間）"), ("", "連れていく人がいない")]),
 RQ(U, "(4)", "科学者が言っていること", "下線部(エ)の人々が言っていることとして最も適切なものを選びなさい。",
    ["この30年でサンゴの数が2倍になった", "この30年でサンゴの約半分が死んだ", "海の水が冷たくなっている", "サンゴは植物の仲間である"], 2,
    "say that のあと：about **half** of the corals have **died** in the last thirty years（この30年でサンゴの約**半分**が**死んだ**）。",
    [("", "増えたとは書いていない"), ("", "half ＝ 半分、died ＝ 死んだ"), ("", "getting **warmer**（温かく）なっている"), ("", "really very small **animals**（動物）")]),
 RQ(U, "(5)", "this beautiful place が指すもの", "下線部(オ)が指すものとして最も適切なものを選びなさい。",
    ["オーストラリアの大地", "グレートバリアリーフ", "アボリジニの人々の家", "宇宙"], 2,
    "本文全体が「グレートバリアリーフ」の話。「この美しい場所を未来のために守る」→ 危険な状態にある**サンゴ礁**。",
    [("", "本文の話題ではない"), ("", "本文全体の話題・守る必要がある"), ("", "守る話ではない"), ("", "第1段落で少し出るだけ")]),
]
JP = ["グレートバリアリーフは世界で最も大きなサンゴ礁だ。オーストラリアの海岸近くの海にある。長さは2,000キロメートル以上ある。とても大きいので宇宙から見ることができる。1981年から世界遺産になっている。毎年約200万人が訪れる。",
      "サンゴ礁には楽しめることがたくさんある。多くの人がきれいな水の中で魚といっしょに泳ぐのが好きだ。ダイビングもとても人気がある。いろいろな色の美しいサンゴが見られるからだ。泳ぐのが好きではない人は、底がガラスのボートに乗って、下の海を見ることができる。小さな飛行機でサンゴ礁の上を飛び、空から見る観光客もいる。",
      "サンゴは植物や岩のように見えるが、実はとても小さな動物だ。サンゴが育つには長い時間がかかる。1年に1センチメートルしか育たないサンゴもある。たくさんの種類の魚やウミガメなどの動物が、サンゴの間でくらしている。",
      "しかし、サンゴ礁は今、危険な状態にある。海の水が温かくなってきていて、色を失って死んでいくサンゴがある。科学者たちは、この30年でサンゴの約半分が死んだと言っている。",
      "オーストラリアに最初に住んでいたアボリジニの人々は、とても長い間サンゴ礁の近くでくらしてきた。彼らにはサンゴ礁についての古い話がある。今、多くの人が、この美しい場所を未来のために守ろうと一生けんめい取り組んでいる。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（説明文）", LEAD, items, JP, "(1) ④　(2) ④　(3) ③　(4) ②　(5) ②")
