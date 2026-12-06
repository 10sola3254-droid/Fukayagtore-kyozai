# -*- coding: utf-8 -*-
# 類題プリント 2024年度 第1回 英語 大問F（長文読解：説明文）
from etool import *

META = EMETA(2024, 1, "F", "長文読解（説明文）")
U = "長文読解"

QA1 = QA(1, "4つの文の順番は「つなぎの言葉」と「代名詞」", "For example・Also・this に印",
         "次の4つの文を、意味が通るように並べかえなさい。<br>ア For example, they can run very fast.　イ Cheetahs are special animals.　"
         "ウ Also, they have good eyes to find food from far away.　エ This helps them catch other animals.",
         [("", "正しい順番：［　］→［　］→［　］→［　］")], space=8)
AA1 = AP(U, "A 型の確認①", "4つの文の順番は「つなぎの言葉」と「代名詞」", "チーターの4つの文", "イ → ア → エ → ウ",
  [("まず話題の文", "イ「チーターは特別な動物だ」→ つなぎの言葉がない、話題を出す文が最初。"),
   ("つなぎの言葉と代名詞", TABLE(["文", "手がかり", "つながり"], [["ア", "**For example**（たとえば）", "イの「特別」の例"], ["エ", "**This**（このこと）", "アの「速く走れる」こと"],
                                                               ["ウ", "**Also**（また）", "2つ目の例をつけたす"]]))],
  miss=[("エ を ア より前にする", "This が指す「速く走れる」がまだ出ていない")])

QA2 = QA(2, "1文を入れる位置は「その文の主語・話題」の段落", "入れる文の主語に印",
         PSG("", ["【A】 Koalas live in Australia. They sleep for about 20 hours a day. 【B】 "
                  "Koalas eat only the leaves of eucalyptus trees. 【C】 Baby koalas stay in their mother's pouch for about six months. 【D】"]),
         [("", "次の文が入る位置を選びなさい。<br>They eat about 500 grams of leaves every day." + CH("【A】", "【B】", "【C】", "【D】", cols=4))], space=8)
AA2 = AP(U, "A 型の確認②", "1文を入れる位置は話題が同じ所", "They eat about 500 grams of leaves every day. の位置", "③　【C】",
  [("入れる文の話題", "「毎日約500グラムの**葉を食べる**」→ 食べ物の話。"),
   ("同じ話題の文のすぐあと", "Koalas eat only the leaves of eucalyptus trees.（ユーカリの葉だけを食べる）のあと → 【C】。")],
  miss=[("【B】に入れる", "【B】の前は「ねむる時間」の話")])

PASS = PSG("", [
 "Polar bears live in the Arctic, one of the coldest places on the earth. They are the largest meat-eating animals that live on land. "
 "A big male polar bear can weigh more than 600 kilograms. 【A】",
 "Polar bears have some special bodies for living in the cold. 〔ア〕",
 "Polar bears mainly eat seals. They wait near holes in the sea ice, and when a seal comes up to breathe, they catch it. 【B】 "
 "So the sea ice is very important for them. They are also good swimmers. Some polar bears can swim for days without stopping. 【C】",
 "However, polar bears are now in danger. Because the earth is getting warmer, the sea ice is melting earlier every year. "
 "Without the ice, polar bears cannot (イ). Some of them become very thin, and some come near towns to look for food. 【D】",
 "To protect polar bears, many countries are working together. Scientists watch how the bears live, and people try to use less energy "
 "to stop the earth from getting warmer. We can help (ウ) <u>this</u>, too, by saving electricity at home."],
 note="〔注〕the Arctic 北極地方／weigh 〜 重さが〜ある／seal アザラシ／breathe 息をする／melt とける／thin やせた／electricity 電気")
LEAD = ("次の英文を読んで、あとの問いに答えなさい。" + PASS
        + '<div class="psg" style="font-size:11pt">〔ア〕に入る4つの文<br>ア For example, their white fur is very thick.<br>'
          'イ Under the fur, their skin is black, so it can take in heat from the sun.<br>ウ Also, they have a thick layer of fat under the skin.<br>'
          'エ This fur keeps them warm and helps them hide in the snow.</div>')
items = [
 RQ(U, "(1)", "1文を入れる位置", "次の文は本文中の【A】〜【D】のどこに補うのが適切か。【A】は①、【B】は②、【C】は③、【D】は④。<br>They need to catch many seals to stay strong through the winter.",
    ["【A】", "【B】", "【C】", "【D】"], 2,
    "入れる文「冬の間じょうぶでいるために、たくさんのアザラシをとる必要がある」→ アザラシをとる話のすぐあと、**So** the sea ice is very important（だから海氷が大切）の前 → 【B】。",
    [("", "大きさの話のあと"), ("", "アザラシの話 → だから海氷が大切、とつながる"), ("", "泳ぐ話のあと"), ("", "町に来る話のあと")], cols=4),
 RQ(U, "(2)", "〔ア〕4つの文の順番", "〔ア〕に入る4つの文の最も適切な順番を選びなさい。",
    ["ア-イ-ウ-エ", "ア-エ-イ-ウ", "イ-ア-エ-ウ", "ウ-ア-イ-エ"], 2,
    "ア **For example**（体の例）白い毛が厚い → エ **This fur**（この毛）が体を温める → イ **Under the fur**（毛の下の）皮ふは黒い → ウ **Also**（また）脂肪の層。",
    [("", "イ の Under the fur の前に エ の This fur が必要"), ("", "例 → この毛 → 毛の下 → また"), ("", "For example が最初でない"), ("", "Also が最初は変")], cols=4),
 RQ(U, "(3)", "空所(イ)", "空欄(イ)に入る最も適切な語句を選びなさい。",
    ["sleep in the snow", "catch seals easily", "swim in the sea", "grow white fur"], 2,
    "前：海氷がとけている。第3段落：アザラシは**海氷の穴**の近くで待ってとる。→ 氷がないと**アザラシをかんたんにとれない** → やせる・町に来る。",
    [("雪の中でねむる", "氷と関係が書いていない"), ("アザラシをかんたんにとる", "後ろの「やせる・食べ物をさがす」と合う"), ("海で泳ぐ", "氷がなくても泳げる"), ("白い毛を生やす", "話に合わない")], cols=2, pos=1),
 RQ(U, "(4)", "下線部(ウ) this の内容", "下線部(ウ)を具体的に説明したものとして、最も適切なものを選びなさい。",
    ["ホッキョクグマを動物園で育てること", "地球があたたかくなるのを止めること", "アザラシの数を増やすこと", "町にえさを置くこと"], 2,
    "すぐ前の文：people try to use less energy **to stop the earth from getting warmer** → 家で電気を節約することで「**これ**（地球温暖化を止めること）」を助けられる。",
    [("", "書いていない"), ("", "すぐ前の to stop 〜"), ("", "書いていない"), ("", "書いていない")], pos=3),
 RQ(U, "(5)", "本文と一致するもの", "本文の内容と一致するものとして、最も適切なものを選びなさい。",
    ["Polar bears live in the Antarctic.", "Polar bears cannot swim for a long time.",
     "The sea ice is melting earlier because the earth is getting warmer.", "Polar bears eat only plants."], 3,
    "第4段落：**Because the earth is getting warmer, the sea ice is melting earlier** every year.",
    [("南極に住む", "the **Arctic**（北極地方）"), ("長く泳げない", "swim for days（何日も泳げる）"), ("地球温暖化で海氷が早くとける", "第4段落と同じ"), ("植物だけを食べる", "mainly eat seals")]),
]
JP = ["ホッキョクグマは地球で最も寒い場所の1つ、北極地方に住んでいる。陸にすむ肉食動物の中でいちばん大きい。大きなオスは600キログラム以上になることもある。",
      "ホッキョクグマには寒さの中でくらすための特別な体のしくみがある。（たとえば、白い毛がとても厚い。この毛が体を温め、雪の中でかくれるのにも役立つ。毛の下の皮ふは黒いので、太陽の熱を吸収できる。また、皮ふの下に厚い脂肪の層がある。）",
      "ホッキョクグマはおもにアザラシを食べる。海氷の穴の近くで待ち、アザラシが息をしに上がってくるとつかまえる。（冬の間じょうぶでいるために、たくさんのアザラシをとる必要がある。）だから海氷はとても大切だ。ホッキョクグマは泳ぎも得意だ。何日も止まらずに泳げるものもいる。",
      "しかし、ホッキョクグマは今、危険な状態にある。地球があたたかくなっているので、海氷が毎年早くとけている。氷がないと、ホッキョクグマはアザラシをかんたんにとれない。とてもやせてしまうものや、食べ物をさがして町の近くに来るものもいる。",
      "ホッキョクグマを守るため、多くの国が協力している。科学者はクマのくらしを観察し、人々は地球があたたかくなるのを止めるためにエネルギーを使う量を減らそうとしている。私たちも、家で電気を節約することでこれを助けることができる。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（説明文）", LEAD, items, JP, None)
