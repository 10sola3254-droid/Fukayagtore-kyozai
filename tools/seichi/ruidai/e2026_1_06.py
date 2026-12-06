# -*- coding: utf-8 -*-
# 類題プリント 2026年度 第1回 英語 大問F（長文読解：説明文）
from etool import *

META = EMETA(2026, 1, "F", "長文読解（説明文）")
U = "長文読解"

QA1 = QA(1, "「理由」は because・so の前後を探す", "because・so に印",
         PSG("", ["Many people in Japan use bicycles. One reason is that bicycles are cheap. Also, people can ride them easily "
                  "because Japanese towns are not so big. Bicycles don't use gasoline, so they are good for the earth."]),
         [("", "自転車が地球によい理由として最も適切なものを選びなさい。"
               + CH("値段が安いから", "町が大きくないから", "ガソリンを使わないから", "かんたんに乗れるから", cols=2))], space=8)
AA1 = AP(U, "A 型の確認①", "「理由」は because・so の前後を探す", "自転車が地球によい理由", "③",
  [("質問のことば（地球によい）を本文で探す", "they are **good for the earth** を見つける。"),
   ("その文の because・so に印をつける",
    ["Bicycles don't use gasoline, **so** they are good for the earth.",
     TABLE(["形", "理由はどこ？"], [["A, **so** B（A だから B）", "**前**の A"], ["B **because** A（A なので B）", "**後ろ**の A"]]),
     "so の前 → 「ガソリンを使わない」が理由。"])],
  miss=[("①②④を選ぶ", "どれも本文にあるが「地球によい」理由ではない。質問のことばの文を見る")])

QA2 = QA(2, "タイトルは「全部の段落に関係すること」", "段落の話題を並べる",
         PSG("", ["(1) Pandas live in the mountains of China. (2) They eat bamboo for about 12 hours a day. "
                  "(3) Baby pandas are very small when they are born. (4) Today, people are working to protect pandas."]),
         [("", "この文章のタイトルとして最も適切なものを選びなさい。"
               + CH("Bamboo in China", "The Life of Pandas", "How to Cook Bamboo", "Mountains in China", cols=2))], space=8)
AA2 = AP(U, "A 型の確認②", "タイトルは「全部の段落に関係すること」", "パンダの文章のタイトル", "②　The Life of Pandas",
  [("1文（1段落）ごとの話題を書き出す",
    TABLE(["", "話題"], [["(1)", "パンダのすむ場所"], ["(2)", "パンダの食べもの"], ["(3)", "パンダの赤ちゃん"], ["(4)", "パンダを守る"]])),
   ("全部に共通することば", "全部「パンダ」の話 → **The Life of Pandas**（パンダの生活）。①④は一部の話題だけ。")],
  miss=[("1回だけ出た言葉（bamboo・mountains）のタイトルを選ぶ", "全部の段落に関係するものを選ぶ")])

PASS = PSG("", [
 "Have you ever seen a small robot that (ア) things to people's houses? In some cities in the world, "
 "delivery robots are now carrying food and other things on the sidewalks. They are about the size of a large box, and they have six wheels.",
 "(イ) <u>These robots</u> are very useful. The biggest good point is that people can get things without going out. "
 "For example, when it is raining or when someone is sick, they can just wait at home. "
 "Also, the robots run on electricity, so they are better for the environment than cars.",
 "How can the robots go to the right house by themselves? (ウ) <u>They can find their way</u> because they have cameras and sensors, "
 "and they also use maps on the Internet. They can stop when a person or a car comes near them.",
 "But there are also (エ) <u>some problems</u>. The robots are slow, so they sometimes get in the way of people walking on the sidewalk. "
 "They cannot go up stairs, and heavy snow can stop them.",
 "In some towns, (オ) <u>the robots are not allowed on the sidewalks</u>. The people there think that sidewalks should be safe places for people, "
 "especially for children and old people. So the robot companies are now trying to make their robots safer and smarter."],
 note="〔注〕delivery 配達／sidewalk 歩道／wheel 車輪／electricity 電気／sensor センサー／get in the way of 〜 〜のじゃまになる／allow 許す")
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS
items = [
 RQ(U, "(1)", "空所(ア)に入る語", "空所(ア)に入る最も適切な語を選びなさい。", ["brings", "eats", "reads", "builds"], 1,
    "(ア)のあと things to people's houses（人々の家へ物を）と、次の文の carrying food and other things（食べものなどを運んでいる）。",
    [("運ぶ・持ってくる", "carrying と同じ内容"), ("食べる", "ロボットは食べない"), ("読む", "家へ読む、は意味が通らない"), ("建てる", "家へ建てる、は意味が通らない")], cols=4),
 RQ(U, "(2)", "ロボットのいちばんの利点", "下線部(イ)の主な利点として最も適切なものを選びなさい。",
    ["車より速く走れる", "料理を作ってくれる", "外に出ないで物を受け取れる", "人と話すことができる"], 3,
    "The **biggest good point** is that people can get things **without going out**.（いちばんの利点は、外に出ないで物を受け取れること）",
    [("", "slow（おそい）と書いてある"), ("", "書いていない"), ("", "without going out ＝ 外に出ないで"), ("", "書いていない")]),
 RQ(U, "(3)", "自分で道がわかる理由", "下線部(ウ)のようにできる理由として最も適切なものを選びなさい。",
    ["人が後ろから押しているから", "カメラやセンサー、インターネットの地図を使うから", "道に線が引いてあるから", "運転手が中に乗っているから"], 2,
    "下線部のすぐ後ろの **because** 〜：they have cameras and sensors, and they also use maps on the Internet.",
    [("", "書いていない"), ("", "because のあとと同じ"), ("", "書いていない"), ("", "by themselves（自分で）と合わない")]),
 RQ(U, "(4)", "「いくつかの問題」の例", "下線部(エ)の例として本文に書かれているものを選びなさい。",
    ["値段が高すぎる", "階段を上ることができない", "音がうるさい", "電気をたくさん使う"], 2,
    "下線部の後ろの文：They **cannot go up stairs**（階段を上れない）、heavy snow can stop them（大雪で止まる）。",
    [("", "書いていない"), ("", "cannot go up stairs"), ("", "書いていない"), ("", "書いていない")]),
 RQ(U, "(5)", "許可されない理由", "下線部(オ)の理由として最も適切なものを選びなさい。",
    ["ロボットが重すぎるから", "ロボットがぬすまれるから", "ロボットの値段が高いから",
     "歩道は人、とくに子どもやお年寄りにとって安全な場所であるべきだと考えているから"], 4,
    "次の文：The people there think that sidewalks should be **safe places for people**, especially for children and old people.",
    [("", "書いていない"), ("", "書いていない"), ("", "書いていない"), ("", "次の文と同じ")]),
 RQ(U, "(6)", "本文のタイトル", "本文のタイトルとして最も適切なものを選びなさい。",
    ["The History of Cars", "How to Make a Robot", "Robots That Carry Things to Our Homes", "Safe Sidewalks for Children"], 3,
    "段落の話題：①配達ロボットとは　②利点　③道がわかるしくみ　④問題点　⑤歩道で使えない町。全部「配達ロボット」の話。",
    [("車の歴史", "車の話ではない"), ("ロボットの作り方", "作り方は書いていない"), ("家に物を運ぶロボット", "全部の段落に関係する"), ("子どものための安全な歩道", "第5段落だけの話題")]),
]
JP = ["人々の家へ物を運ぶ小さなロボットを見たことがあるだろうか。世界のいくつかの都市では、今、配達ロボットが歩道で食べものなどを運んでいる。大きな箱くらいの大きさで、車輪が6つある。",
      "これらのロボットはとても役に立つ。いちばんの利点は、外に出ないで物を受け取れることだ。たとえば、雨のときや病気のとき、家で待っているだけでよい。また、ロボットは電気で走るので、車よりも環境によい。",
      "ロボットはどうやって自分で正しい家に行けるのだろうか。カメラやセンサーを持っていて、インターネットの地図も使うので、道がわかるのだ。人や車が近づくと止まることができる。",
      "しかし、いくつかの問題もある。ロボットはおそいので、歩道を歩く人のじゃまになることがある。階段は上れないし、大雪で止まってしまうこともある。",
      "いくつかの町では、ロボットは歩道を走ることを許されていない。そこの人々は、歩道は人、とくに子どもやお年寄りにとって安全な場所であるべきだと考えている。そこでロボットの会社は今、ロボットをもっと安全でかしこくしようとしている。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（説明文）", LEAD, items, JP, "(1) ①　(2) ③　(3) ②　(4) ②　(5) ④　(6) ③")
