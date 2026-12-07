# -*- coding: utf-8 -*-
# 類題プリント 2023年度 第1回 英語 大問G（長文読解：説明文）
from etool import *

META = EMETA(2023, 1, "G", "長文読解（説明文）")
U = "長文読解"

QA1 = QA(1, "2つの空所に共通の語は「決まったかたまり」で考える", "前後の語とセットで読む",
         PSG("", ["My sister is good ( 1 ) drawing pictures. She often looks ( 1 ) the birds in the park and draws them."]),
         [("", "( 1 ) に共通して入る語を選びなさい。" + CH("in", "at", "on", "for", cols=4))], space=8)
AA1 = AP(U, "A 型の確認①", "共通の語は決まったかたまりで", "good ( 1 ) drawing ／ looks ( 1 ) the birds", "②　at",
  [("かたまりで考える", TABLE(["空所", "かたまり", "意味"], [["1つ目", "be good **at** 〜", "〜が得意だ"], ["2つ目", "look **at** 〜", "〜を見る"]])),
   ("型", "共通の語は、**わかりやすい方**で決めて、もう一方に入れて確かめる。")],
  miss=[("look for にする", "look for 〜 は「さがす」。good for では「得意」にならない")])

QA2 = QA(2, "「この期間」「その間」は前の文の時間を指す", "時を表す語句に印",
         PSG("", ["In spring, swallows come to Japan from the south. They build nests and raise their babies. "
                  "<u>During this time</u>, the parents bring food to the nest hundreds of times a day."]),
         [("", "下線部の説明として最も適切なものを選びなさい。" + CH("ツバメが南へ帰る間", "ツバメが巣を作りひなを育てている間", "ツバメが日本に向かって飛んでいる間", "冬の間", cols=2))], space=8)
AA2 = AP(U, "A 型の確認②", "この期間は前の文の時間", "During this time の内容", "②",
  [("前の文を見る", "They **build nests and raise their babies**.（巣を作り、ひなを育てる）"),
   ("入れてたしかめる", "「巣を作りひなを育てる**間**、親は1日に何百回も巣に食べ物を運ぶ」→ 意味が通る。")],
  miss=[("「春」だけで①③を選ぶ", "this は**すぐ前の文**の内容を指す")])

PASS = PSG("", [
 "Sea turtles spend almost all their lives in the ocean. They swim thousands of kilometers to find food. "
 "But female sea turtles have to come back to land at one important time: when they lay eggs. "
 "Many of them return to the same beach where they were born. Scientists say that their long ( ア ) across the ocean may be guided by the earth's magnetic field.",
 "A mother turtle comes up on the beach ( イ ) night. She is very good ( ウ ) digging. She makes a hole in the sand with her back legs and lays about 100 eggs. "
 "Then she covers them with sand and goes back to the sea. She never sees her babies.",
 "The eggs stay under the warm sand for about two months. (エ) <u>During this period</u>, the temperature of the sand is very important. "
 "If the sand is warm, more of the babies will be female. If it is cool, more will be male.",
 "When the babies come out of their eggs, they dig up to the top of the sand, usually at night. Then they run to the sea. "
 "They can find the sea easily because the sky over the sea is brighter than the land. "
 "( オ ), their trip is very dangerous. Birds, crabs, and fish eat many of them. Only about one in a thousand babies grows up to be an adult.",
 "Today, bright lights from hotels and roads near beaches make the babies go the wrong way. "
 "In some towns, people turn off the lights at night in summer to help the young turtles."],
 note="〔注〕sea turtle ウミガメ／female メス／lay （卵を）産む／guide 導く／magnetic field 磁場／dig 掘る／cover おおう／"
      "temperature 温度／male オス／bright 明るい／crab カニ／adult おとな")
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS
Q5 = ["ウミガメは一生のほとんどを海で過ごす。", "メスのウミガメは、生まれた浜とはちがう浜でしか卵を産まない。", "母ガメは卵がかえるまで浜で待っている。",
      "砂の温度によって、生まれる子ガメのオスとメスの数が変わる。", "子ガメはふつう昼間に海へ向かう。", "子ガメのほとんどはおとなになれる。"]
q5 = ("(5)", "本文の内容と一致するものとして、最も適切なものを<b>2つ</b>選びなさい。〈順不同〉" + CH(*Q5, cols=1))
a5 = AP(U, "B 類題(5)", "本文と一致するもの（2つ）", "本文の内容と一致するものを2つ選びなさい。" + "　".join(f"{NUM[i]} {o}" for i, o in enumerate(Q5)),
        "①と④",
        [("本文のどこを見るか", "第1段落 1文目：Sea turtles spend **almost all their lives in the ocean**.（①）／第3段落：If the sand is **warm**, more 〜 **female**. If it is **cool**, more 〜 **male**.（④）"),
         ("1つずつ○×", "「2つ選ぶ」問題は、6つ全部に○×をつけてから、○の2つを答える。")],
        rows=[("①", Q5[0], True, "第1段落 1文目"), ("②", Q5[1], False, "Many of them return to the same beach → 反対"),
              ("③", Q5[2], False, "goes back to the sea. She never sees her babies → 反対"), ("④", Q5[3], True, "第3段落"),
              ("⑤", Q5[4], False, "usually at night（ふつう夜）"), ("⑥", Q5[5], False, "Only about one in a thousand → 反対")], cont=True)
items = [
 RQ(U, "(1)", "空所(ア)　長い何？", "空欄( ア )に入る最も適切な語を選びなさい。", ["eggs", "beaches", "journeys", "lives"], 3,
    "前の文：何千キロも泳ぐ・生まれた浜に**もどってくる** →「海をわたる長い**旅**」→ **journeys**。",
    [("卵", "海をわたらない"), ("浜", "海をわたらない"), ("旅", "○"), ("一生", "「導かれる」と合わない")], cols=4, cont=False, pos=2),
 RQ(U, "(2)", "空所(イ)・(ウ)の共通語", "( イ )・( ウ )に共通して入る最も適切な語を選びなさい。", ["in", "on", "for", "at"], 4,
    "(イ) **at** night（夜に）。(ウ) be good **at** 〜ing（〜するのが得意）→ 穴を掘るのが得意。どちらも at。",
    [("", "in the night とは言うが in night とは言わない／good in でもない"), ("", "on night とは言わない"), ("", "good for は「〜に良い」"), ("", "○ at night・good at")], cols=4),
 RQ(U, "(3)", "下線部(エ)　この期間", "下線部(エ) During this period を具体的に説明したものとして、最も適切なものを選びなさい。",
    ["母ガメが浜にあがって穴を掘っている期間中", "卵があたたかい砂の下にある約2か月の期間中", "子ガメが海で食べ物をさがす期間中", "母ガメが海をわたって浜にもどる期間中"], 2,
    "すぐ前の文：The eggs **stay under the warm sand for about two months**. → この「約2か月」の間、砂の温度が大切。",
    [("", "第2段落の話"), ("", "○ すぐ前の文"), ("", "書いていない"), ("", "第1段落の話")], pos=3),
 RQ(U, "(4)", "空所(オ)", "空欄( オ )に入る最も適切な語(句)を選びなさい。", ["So", "However", "For example", "Also"], 2,
    "前：子ガメは**かんたんに海を見つけ**て海へ走る。後ろ：その旅は**とても危険**、多くが食べられる → 反対の流れ → **However**（しかし）。",
    [("だから", "得意だから危険、はつながらない"), ("しかし", "○"), ("たとえば", "例ではない"), ("また", "つけたしではない")], cols=4, pos=1),
 (q5, a5),
]
JP = ["ウミガメは一生のほとんどを海で過ごす。食べ物を見つけるために何千キロも泳ぐ。しかしメスのウミガメは、ある大切なときに陸にもどってこなければならない。卵を産むときだ。その多くは自分が生まれたのと同じ浜にもどってくる。科学者は、海をわたるその長い旅は地球の磁場に導かれているのかもしれないと言う。",
      "母ガメは夜に浜にあがってくる。母ガメは穴を掘るのがとても得意だ。後ろ足で砂に穴を掘り、約100個の卵を産む。それから卵に砂をかけて、海へ帰っていく。母ガメが自分の子どもを見ることはない。",
      "卵はあたたかい砂の下に約2か月とどまる。この期間中、砂の温度がとても大切だ。砂があたたかいと、メスの子ガメが多くなる。すずしいと、オスが多くなる。",
      "子ガメは卵から出ると、ふつう夜に砂の上まで掘って出てくる。それから海へ走っていく。海の上の空は陸より明るいので、子ガメはかんたんに海を見つけられる。しかし、その旅はとても危険だ。鳥やカニや魚がその多くを食べてしまう。おとなになれるのは子ガメ約1,000匹のうち1匹ほどしかいない。",
      "今日では、浜の近くのホテルや道路の明るい光のせいで、子ガメがまちがった方向へ行ってしまう。夏の夜に明かりを消して、子ガメを助けている町もある。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（説明文）", LEAD, items, JP, None)
