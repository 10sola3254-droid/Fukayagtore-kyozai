# -*- coding: utf-8 -*-
# 類題プリント 2023年度 第2回 英語 大問F（長文読解：説明文）
from etool import *

META = EMETA(2023, 2, "F", "長文読解（説明文）")
U = "長文読解"

QA1 = QA(1, "「何年か」は本文の数字を計算する", "年・〜 years later に印",
         PSG("", ["Tokyo Tower was built in 1958. Fifty-four years later, a taller tower, Tokyo Skytree, was opened."]),
         [("", "東京スカイツリーが開業したのは何年か。" + CH("1958年", "2004年", "2012年", "2054年", cols=4))], space=8)
AA1 = AP(U, "A 型の確認①", "年は「〜 years later」で計算する", "東京スカイツリーが開業した年", "③　2012年",
  [("数字を集める", TABLE(["本文", "意味"], [["in **1958**", "東京タワーができた年"], ["**Fifty-four** years later", "その54年後"]])),
   ("計算", "1958 ＋ 54 ＝ **2012**。")],
  miss=[("1958年を選ぶ", "それは東京タワーの年。〜 years later を見落とさない")])

QA2 = QA(2, "「適切でないもの」は本文にない・反対のものを探す", "選択肢ごとに○×",
         PSG("", ["In this park, you must not feed the birds. Food from people can make them sick, and they may stop finding food by themselves."]),
         [("", "鳥にえさをやってはいけない理由として<b>最も適切でないもの</b>を選びなさい。"
               + CH("人の食べ物で鳥が病気になることがあるから", "鳥が自分でえさをさがさなくなるから", "公園がよごれるから", cols=1))], space=8)
AA2 = AP(U, "A 型の確認②", "適切でないもの＝本文に書いていないもの", "えさをやってはいけない理由", "③",
  [("1つずつ○×", TABLE(["選択肢", "本文", "○×"], [["① 病気になる", "can make them sick", "○"], ["② 自分でさがさなくなる", "stop finding food by themselves", "○"],
                                                  ["③ 公園がよごれる", "書いていない", "×＝答え"]])),
   ("型", "「適切でないもの」は、ありそうでも**本文に書いていない**ものが答えになる。")],
  miss=[("ありそうな③を○にする", "本文にある理由だけが○")])

PASS = PSG("", [
 "Yakushima is an island about 60 kilometers south of Kagoshima. You can get there by plane or by ship. "
 "The island is famous for its beautiful nature, and many visitors enjoy outdoor activities there, such as ( ア ).",
 "It rains a lot on the island. People say, \"It rains 35 days a month in Yakushima.\" The rain makes the forests green and the rivers clear. "
 "Many kinds of plants and animals live there, like Yakushima monkeys and deer. In summer, sea turtles come to the beaches to lay their eggs.",
 "To protect this nature, (イ) <u>visitors are asked to follow some rules.</u> For example, you should not take plants or stones home, "
 "and you should not give food to the monkeys or deer. Also, you should stay on the trails, because walking on the roots can hurt the old trees.",
 "Yakushima has many very old cedar trees. The most famous one is Jomon Sugi. It was found in 1966, and it may be more than 2,000 years old. "
 "(ウ) <u>Twenty-seven years later, Yakushima became one of the first World Heritage Sites in Japan.</u>",
 "Many people want to see Jomon Sugi. ( エ ), it is not easy. It takes about ten hours to walk there and back. "
 "So you need to start early in the morning and bring enough water and food."],
 note="〔注〕outdoor activity 野外活動／deer シカ／lay （卵を）産む／protect 守る／trail 山道／root 根／cedar スギ／"
      "Jomon Sugi 縄文杉／World Heritage Site 世界遺産")
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS
items = [
 RQ(U, "(1)", "空所(ア)　どんな野外活動？", "空欄( ア )に入る最も適切な語句を選びなさい。",
    ["skiing, snowboarding, and ice skating", "hiking in the forest, kayaking on the river, and watching sea turtles",
     "surfing on big waves, camel riding, and desert tours", "visiting big shopping malls and amusement parks"], 2,
    "本文に出てくる自然：**forests**（第2段落）・**rivers**（第2段落）・**sea turtles** come to the beaches（第2段落）。これと合う活動 → ②。",
    [("", "雪の話は出てこない"), ("", "○ 森・川・ウミガメ"), ("", "砂漠もラクダも出てこない"), ("", "野外活動ではない")], cont=False, pos=3),
 RQ(U, "(2)", "ルールの理由：適切でないもの", "下線部(イ)の理由として、<b>最も適切でないもの</b>を選びなさい。",
    ["島の自然を守るため。", "古い木の根をいためないため。", "島に来る人をもっと増やすため。", "サルやシカに人の食べ物をあたえないため。"], 3,
    "下線部の前：**To protect this nature**（自然を守るため）。あとの例：植物・石を持ち帰らない／サル・シカにえさをやらない／根をいためないよう山道を歩く。③は**書いていない**。",
    [("", "To protect this nature"), ("", "walking on the roots can hurt the old trees"), ("", "書いていない＝答え"), ("", "should not give food to the monkeys or deer")], pos=4),
 RQ(U, "(3)", "世界遺産になった年", "下線部(ウ)について、屋久島が世界遺産になったのは何年か。", ["1966年", "1993年", "2000年", "2027年"], 2,
    "縄文杉が見つかったのは **1966** 年。その **27 年後**（Twenty-seven years later）→ 1966 ＋ 27 ＝ **1993** 年。",
    [("", "縄文杉が見つかった年"), ("", "○ 1966＋27"), ("", "2,000 という数字にひっかからない"), ("", "2000＋27 は計算ちがい")], cols=4),
 RQ(U, "(4)", "空所(エ)", "空欄( エ )に入る最も適切な語を選びなさい。", ["So", "Also", "For example", "However"], 4,
    "前：多くの人が縄文杉を**見たい**。後ろ：それは**かんたんではない**（往復10時間）→ 反対の流れ → **However**。",
    [("だから", "見たいから簡単ではない、はつながらない"), ("また", "つけたしではない"), ("たとえば", "例ではない"), ("しかし", "○")], cols=4, pos=1),
 RQ(U, "(5)", "本文と一致するもの", "本文の内容と一致するものを選びなさい。",
    ["屋久島へは船でしか行けない。", "屋久島ではほとんど雨がふらない。", "縄文杉まで歩いて往復すると約10時間かかる。", "屋久島にはサルやシカはいない。"], 3,
    "第5段落：It takes **about ten hours to walk there and back**.",
    [("", "by plane or by ship"), ("", "It rains a lot"), ("", "○ 第5段落"), ("", "Yakushima monkeys and deer")]),
]
JP = ["屋久島は鹿児島の南約60キロメートルにある島である。飛行機か船でそこへ行ける。島は美しい自然で有名で、多くの観光客が、森でのハイキング、川でのカヤック、ウミガメの観察などの野外活動を楽しんでいる。",
      "島ではたくさん雨がふる。「屋久島ではひと月に35日雨がふる」と言われるほどだ。雨のおかげで森は緑になり、川はすんでいる。ヤクシマザルやシカのように、たくさんの種類の植物や動物がそこにすんでいる。夏には、ウミガメが卵を産みに浜にやってくる。",
      "この自然を守るため、観光客はいくつかのルールを守るよう求められている。たとえば、植物や石を持ち帰ってはいけないし、サルやシカに食べ物をあたえてはいけない。また、根の上を歩くと古い木をいためることがあるので、山道からはずれないようにするべきだ。",
      "屋久島にはとても古いスギの木がたくさんある。いちばん有名なのは縄文杉だ。1966年に見つかり、2,000歳以上かもしれない。その27年後、屋久島は日本で最初の世界遺産の1つになった。",
      "多くの人が縄文杉を見たいと思っている。しかし、それはかんたんではない。歩いて往復すると約10時間かかる。だから朝早く出発し、十分な水と食べ物を持っていく必要がある。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（説明文）", LEAD, items, JP, None)
