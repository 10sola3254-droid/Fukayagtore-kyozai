# -*- coding: utf-8 -*-
# 類題プリント 2023年度 第1回 英語 大問F（長文読解：説明文）
from etool import *

META = EMETA(2023, 1, "F", "長文読解（説明文）")
U = "長文読解"

QA1 = QA(1, "these・they が指すものは「前の複数の名詞」", "数（複数）と意味の両方で確かめる",
         PSG("", ["Japan has many hot springs. People from all over the world visit them. <u>These</u> are often found near mountains with volcanoes."]),
         [("", "下線部 These が指すものを選びなさい。" + CH("hot springs", "people", "mountains", "volcanoes", cols=4))], space=8)
AA1 = AP(U, "A 型の確認①", "these は前の複数の名詞を入れて確かめる", "These が指すもの", "①　hot springs",
  [("候補を入れてみる", TABLE(["入れる語", "意味", "○×"], [["hot springs", "温泉は火山のある山の近くによくある", "○"], ["people", "人々は山の近くによくある", "×"],
                                                       ["mountains", "山は山の近くにある", "×"]])),
   ("型", "these・they は**前の文の複数の名詞**。入れてみて意味が通るものを選ぶ。")],
  miss=[("すぐ前の people を選ぶ", "近い語ではなく、意味が通る語")])

QA2 = QA(2, "つなぎの言葉の組み合わせ", "前後が「反対」か「例」か",
         PSG("", ["Cats sleep a lot. (イ), they sleep for about 15 hours a day. (ウ), they can move very fast when they need to."]),
         [("", "(イ)・(ウ)に入る語句の組み合わせを選びなさい。" + CH("(イ) For example　(ウ) However", "(イ) However　(ウ) For example",
                                                                 "(イ) So　(ウ) Also", "(イ) But　(ウ) So", cols=2))], space=8)
AA2 = AP(U, "A 型の確認②", "前後の関係でつなぎの言葉を決める", "(イ)(ウ) の組み合わせ", "①",
  [("前後の関係", TABLE(["空所", "前", "後ろ", "関係 → 語"], [["(イ)", "よくねむる", "1日に約15時間", "くわしい例 → **For example**"],
                                                       ["(ウ)", "よくねむる", "とても速く動ける", "反対 → **However**"]])),
   ("組み合わせ問題のコツ", "**わかる方から1つ決める** → 選択肢をしぼる → もう1つを確かめる。")],
  miss=[("(ウ) を Also にする", "「よくねむる」と「速く動ける」は反対の印象")])

PASS = PSG("", [
 "Tropical rainforests are forests in hot places near the equator. It rains almost every day there. "
 "They cover only a small part of the earth's land, but more than half of all the kinds of plants and animals in the world live in them. "
 "(ア) <u>These</u> include colorful birds, large snakes, and many insects that people have never seen. 【A】",
 "〔エ〕",
 "The lowest layer is the forest floor. 【B】 It is dark and wet, so only a few plants can grow there. "
 "(イ), the floor is full of life. Many ants and worms live there, and they break down fallen leaves. "
 "This makes the soil rich and gives food to the trees again. 【C】",
 "Rainforests are important for all of us. They help us in many ways. (ウ), their trees take in a lot of CO<sub>2</sub> and make oxygen. "
 "Many medicines also come from rainforest plants. But rainforests are getting smaller every year. People cut down the trees to make farms and roads. 【D】 "
 "If we lose the rainforests, many animals will lose their homes."],
 note="〔注〕tropical 熱帯の／the equator 赤道／cover おおう／include 〜をふくむ／insect 昆虫／layer 層／floor 地面・床／"
      "worm ミミズなどの虫／break down 分解する／soil 土／oxygen 酸素／medicine 薬")
FOUR = ('<div class="psg" style="font-size:11pt">〔エ〕に入る4つの文<br>ア The top layer is made of the tallest trees.<br>'
        'イ Rainforests have several layers, like a tall building.<br>ウ Below them, there is a layer of smaller trees, where many monkeys and birds live.<br>'
        'エ These trees can be more than 50 meters tall.</div>')
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS + FOUR
items = [
 RQ(U, "(1)", "下線部(ア) These が指すもの", "下線部(ア) These が指すものとして、最も適切な語句を選びなさい。",
    ["places", "days", "plants and animals", "people"], 3,
    "前の文の複数の名詞を入れる →「**植物や動物**には、色あざやかな鳥・大きなヘビ・見たことのない昆虫がふくまれる」で意味が通る。",
    [("", "場所が鳥やヘビをふくむ、では意味が通らない"), ("", "意味が通らない"), ("", "○ 鳥・ヘビ・昆虫の仲間"), ("", "people はあとに出てくる語")], cols=4, cont=False),
 RQ(U, "(2)", "空所(イ)・(ウ)の組み合わせ", "(イ)・(ウ)に入る語句として、最も適切な組み合わせを選びなさい。",
    ["(イ) So　(ウ) For example", "(イ) However　(ウ) For example", "(イ) However　(ウ) So", "(イ) For example　(ウ) But"], 2,
    "(イ) 前「植物は少ししか育たない」⇔ 後ろ「地面は生き物でいっぱい」→ 反対 → **However**。(ウ) 前「いろいろな形で役に立つ」→ 後ろ「CO<sub>2</sub>を取りこみ酸素を作る」→ 例 → **For example**。",
    [("", "(イ) が反対の関係に合わない"), ("", "○"), ("", "(ウ) は例なので So ではない"), ("", "(イ) は例ではない")], cols=2, pos=1),
 RQ(U, "(3)", "〔エ〕4つの文の順番", "〔エ〕に入る4つの文の最も適切な順番を選びなさい。",
    ["イ-ア-エ-ウ", "ア-イ-ウ-エ", "イ-ウ-ア-エ", "ア-エ-イ-ウ"], 1,
    "イ「いくつもの**層**がある」（話題）→ ア「いちばん上の層は最も高い木」→ エ「**These trees**（これらの木）は50m以上」→ ウ「**Below them**（その下に）小さい木の層」。そして第3段落「いちばん下の層は地面」へつながる。",
    [("", "○"), ("", "話題の文（イ）が最初"), ("", "Below them の them がまだない"), ("", "話題の文（イ）が最初")], cols=4, pos=3),
 RQ(U, "(4)", "1文を入れる位置", "次の文は本文中の【A】〜【D】のどこに補うのが適切か。【A】は①、【B】は②、【C】は③、【D】は④。<br>Very little sunlight reaches it because the trees above are so thick.",
    ["【A】", "【B】", "【C】", "【D】"], 2,
    "「上の木がしげっているので、**そこ**（it）にはほとんど日光が届かない」→ it ＝ the forest floor。そのあとの It is **dark** and wet（暗くてしめっている）にもつながる → 【B】。",
    [("", "地面の話がまだない"), ("", "○ the forest floor のすぐあと"), ("", "土の話のあと"), ("", "木を切る話のあと")], cols=4),
 RQ(U, "(5)", "本文と一致しないもの", "本文の内容と<b>一致しないもの</b>を選びなさい。",
    ["Rainforests are found in hot places near the equator.", "It rains almost every day in rainforests.",
     "Many plants grow well on the forest floor because it is wet.", "Some medicines come from plants in rainforests."], 3,
    "第3段落：It is dark and wet, so **only a few plants can grow there**. → ③は反対。",
    [("赤道近くの暑い所にある", "第1段落と合う"), ("ほぼ毎日雨がふる", "第1段落と合う"), ("地面は湿っているので多くの植物がよく育つ", "only a few plants → 反対＝答え"), ("薬の一部は熱帯雨林の植物から", "第4段落と合う")], pos=4),
]
JP = ["熱帯雨林は赤道近くの暑い場所にある森である。そこではほとんど毎日雨がふる。熱帯雨林は地球の陸地のほんの一部をおおっているだけだが、世界の植物と動物の種類の半分以上がそこにすんでいる。これらには、色あざやかな鳥、大きなヘビ、人々がまだ見たことのない多くの昆虫がふくまれる。",
      "（熱帯雨林には、高いビルのようにいくつかの層がある。いちばん上の層は最も高い木でできている。これらの木は50メートル以上になることもある。その下には小さな木の層があり、たくさんのサルや鳥がすんでいる。）",
      "いちばん下の層は地面である。（上の木がとてもしげっているので、そこにはほとんど日光が届かない。）地面は暗くてしめっているので、育つ植物はわずかしかない。しかし、地面は生き物でいっぱいだ。たくさんのアリやミミズがそこにすんでいて、落ち葉を分解する。これが土を豊かにし、ふたたび木に栄養をあたえるのだ。",
      "熱帯雨林は私たち全員にとって大切である。熱帯雨林はいろいろな形で私たちを助けている。たとえば、その木々はたくさんの二酸化炭素を取りこみ、酸素を作る。多くの薬も熱帯雨林の植物から作られている。しかし、熱帯雨林は毎年小さくなっている。人々が農場や道路を作るために木を切るのだ。熱帯雨林を失えば、多くの動物がすみかを失うだろう。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（説明文）", LEAD, items, JP, None)
