# -*- coding: utf-8 -*-
from core import *

ASK3 = asklist([
    (1, "I was very surprised to learn about that.（それを知ってとてもおどろいた）を入れる場所", "「それ（that）」＝おどろく話 の直後"),
    (2, "〔 us / that / told / staff 〕の並べかえ", "The staff told us that ～ の形"),
    (3, "（　）に入る語：a（　）choice（どんな選択？）", "次の文の「よい点」"),
    (4, "Phase Free 商品とは何か（英語で答える）", "Phase Free を説明している文"),
    (5, "本文と合う文を1つ選ぶ", "選択肢の言葉を本文でさがす"),
])

W3 = words([
    ("disaster", "ディザスタァ", "災害"), ("prepare for ～", "プリペア", "～に備える"), ("earthquake", "アースクウェイク", "地震"),
    ("save lives", "セイヴ ライヴズ", "命を救う"), ("emergency", "イマージェンスィ", "緊急事態"), ("product", "プラダクト", "商品"),
    ("unique", "ユーニーク", "めずらしい"), ("store ～", "ストア", "～を貯める"), ("bucket", "バケット", "バケツ"),
    ("smart", "スマート", "かしこい"), ("choice", "チョイス", "選択"), ("in addition to ～", "イン アディション", "～に加えて"),
])

P3 = passage("本文（Riki の発表）",
 para("第1段落：災害への備えは大切") +
 sl("How can we get ready / for disasters?", "どうすれば準備できるでしょうか / 災害に。") +
 sl("This is an important question / for everyone.", "これは大切な問いです / みんなにとって。") +
 sl("Disasters, / such as earthquakes, / can happen / at any time.", "災害は、 / 地震のような、 / 起こり得ます / いつでも。") +
 sl("Preparing for them / may help to save lives. / 【 A 】", "それらに備えることは / 命を救う助けになるかもしれません。 / 【A】") +
 para("第2段落：フェーズフリーとは") +
 sl("Today, / I would like to tell you / about Phase Free products.", "今日は、 / みなさんにお話ししたいです / フェーズフリー商品について。") +
 sl("Have you ever heard of them?", "それらを聞いたことがありますか。") +
 sl("\"Phase Free\" is the idea / of designing products and services / [[4:so that we can use them]] / [[4:not only in daily life,]] / [[4:but also in emergencies.]]",
    "「フェーズフリー」とは考え方です / 商品やサービスをデザインする / 私たちがそれらを使えるように / ふだんの生活だけでなく、 / 緊急時にも。") +
 para("第3段落：見つけたバッグ") +
 sl("Last weekend, / I went to a store with my family / and found a unique bag.", "先週末、 / 家族と店に行き、 / めずらしいバッグを見つけました。") +
 sl("It was a water-repellent bag / that keeps things in the bag dry / when it rains.", "それははっ水性のバッグでした / 中の物をぬらさない / 雨のときに。") +
 sl("[[2:The〔 us／that／told／staff 〕]] / [[1:the bag can store and carry water]] / [[1:like a bucket]] / when we need water / during disasters. / [[1:【 B 】]]",
    "店員は私たちに～と言いました / そのバッグは水を貯めて運べる / バケツのように / 水が必要なとき / 災害の間に。 / ←ここに入る") +
 para("第4段落：Riki の考え") +
 sl("I think / using Phase Free products / is a（ {{smart}} ）choice.", "私は思います / フェーズフリー商品を使うことは / （かしこい）選択だと。") +
 sl("[[3:They help us prepare for disasters]] / [[3:without buying more emergency items.]]", "それらは災害に備える助けになります / 防災用品をもっと買わずに。") +
 sl("[[5:There are many other interesting Phase Free products]] / [[5:in addition to the bag]] / I introduced today.", "ほかにもおもしろいフェーズフリー商品がたくさんあります / バッグに加えて / 今日しょうかいした。") +
 sl("Why don't you try using these items / in your daily life / to prepare for disasters? / 【 C 】", "これらの品物を使ってみてはどうですか / ふだんの生活で / 災害に備えるために。 / 【C】") +
 '<div class="note2">〔注〕disaster 災害／can happen 起こり得る／prepare for ～ ～に備える／so that ～ ～するために／not only ～ but also … ～だけでなく…も／emergency 緊急事態／water-repellent はっ水性の／store ～ ～を貯める／bucket バケツ</div>')

q1 = qcard(3, "問1", "3点", "1文を入れる場所を選ぶ",
 prob("本文中の【A】～【C】のいずれかに、<b>I was very surprised to learn about that.</b> という1文を補います。どこに補うのが最も適切ですか。") +
 askline("「<b>それ（that）</b>を知ってとてもおどろいた」の「それ」が、直前にある場所。") +
 link(1, [("that（それ）", "おどろくような、新しく知った話", "the bag can store and carry water like a bucket", "バッグが水を貯めて、バケツのように運べる", "→")]) +
 bub("that は「直前の文の内容」を指す。【B】の直前は「店員が、バッグはバケツのように水を運べると教えてくれた」＝新しく知っておどろく話 → ぴったり。") +
 ans("B") +
 ox([("A", "直前：備えることは命を救う", "×", "話", "当たり前の話で、おどろかない"),
     ("B", "直前：バッグが水を貯めてバケツのように運べる", "○", "○", "新しく知った → おどろく"),
     ("C", "直前：使ってみてはどうですか（呼びかけ）", "×", "話", "that が指す「事実」がない")],
    head=("", "入れる場所の直前", "", "理由")) +
 miss("「最後の呼びかけのあと（C）」と考えない。that の指すものが直前にあるかで決める。"))

q2 = qcard(3, "問2", "4点", "語を並べかえる（tell 人 that ～）",
 prob("〔 us / that / told / staff 〕内のすべての語を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>The〔　　　　　　　　〕the bag can store and carry water like a bucket …</span>") +
 askline("The のあとに4語を正しい順で入れ、「店員は私たちに～と言った」の文にする。") +
 steps([("The のあとに来るのは<b>名詞</b> → <b>staff</b>（店員）が主語。", chunks([("The staff", "① 店員は", 1), ("told", "② 言った", 4), ("us", "③ 私たちに", 2), ("that the bag can …", "④ ～ということを", 3)])),
        "<b>tell ＋ 人 ＋ that ＋ 文</b>（人に～と言う）の形。動詞 told のすぐあとに「人（us）」、そのあとに that。",
        "読んで確かめる：The staff told us that the bag can store and carry water …（店員は、そのバッグは水を貯めて運べると私たちに言った）"]) +
 grp(ans("staff told us that", "（The）staff told us that（the bag can …）"), touan("この形で書けば4点", "The（ <span class='fill'>staff told us that</span> ）the bag can store and carry water like a bucket when we need water during disasters.")) +
 miss("× told that us（人が先）　× The us told（The のあとは名詞 staff）"))

q3 = qcard(3, "問3", "3点", "（　）に合う語を選ぶ",
 prob("下線部 <span class='en'>I think using Phase Free products is a（　　）choice.</span> の（　）にあてはまる最も適切なものを、ア～エから一つ選びなさい。<br><span class='ch'>ア poor</span><span class='ch'>イ smart</span><span class='ch'>ウ fast</span><span class='ch'>エ wrong</span>") +
 askline("フェーズフリー商品を使うことは「<b>どんな</b>」選択か。") +
 link(3, [("a（　）choice", "（どんな）選択？", "They help us prepare for disasters without buying more emergency items.", "防災用品をもっと買わずに、災害に備える助けになる", "←理由")]) +
 bub("（　）のすぐ<b>次の文</b>が「なぜそう思うか」の理由。「買い足さずに備えられる」＝<b>よい話</b> → ほめる語（プラスの語）を選ぶ。") +
 ans("イ　smart（かしこい）") +
 ox([("ア", "poor　へたな・まずい", "×", "逆", "マイナスの語"), ("イ", "smart　かしこい", "○", "○", "よい点をほめる語"),
     ("ウ", "fast　速い", "×", "話", "速さの話ではない"), ("エ", "wrong　まちがった", "×", "逆", "マイナスの語")],
    head=("", "選択肢の意味", "", "理由")) +
 miss("プラスの語は smart だけ。「意味がわからない語」があっても、次の文がよい話ならプラスの語を選べばよい。"))

q4 = qcard(3, "問4", "4点", "英語の質問に英語で答える",
 prob("本文の内容に関する次の質問の答えとなるように、（　）に適切な英語を書きなさい。<br><span class='en'>Question: What are Phase Free products?<br>Answer: They are daily items that we（　　　）in emergencies.</span>") +
 askline("Phase Free 商品とは何か → 答えの文の（　）に入る英語（we のあと・in emergencies の前）。") +
 link(4, [("we（　）in emergencies", "私たちが緊急時に（　）日用品", "so that we can use them … in emergencies", "緊急時にも私たちがそれらを使えるように")]) +
 bub("答えの文の（　）の<b>前後の語（we ／ in emergencies）</b>と同じ語が本文にある場所をさがすと、can use が見つかる。them は items のことなので、（　）には入れない。") +
 grp(ans("can use", "can also use も可"), touan("この形で書けば4点", "They are daily items that we（ <span class='fill'>can use</span> ）in emergencies.<br><span class='wc'>緊急時にも使える日用品です</span>")) +
 miss("× can use them（them はいらない。items が前にある）　× use（「使える」なので can を入れる）"))

q5 = qcard(3, "問5", "4点", "本文の内容と合う文を選ぶ",
 prob("本文の内容と合うものを、ア～エから一つ選びなさい。<br><span class='en'>ア People don't need to prepare for disasters.<br>イ Riki gave a Phase Free product to his friend.<br>ウ The bag Riki introduced is one of many Phase Free products.<br>エ Many people know Phase Free products well because they are expensive.</span>") +
 askline("ア〜エのうち、本文に<b>根拠がある</b>文はどれか。") +
 link(5, [("one of many Phase Free products", "多くのフェーズフリー商品の1つ", "many other … products in addition to the bag", "バッグに加えて、ほかにもたくさんの商品")]) +
 bub("選択肢の言葉を本文でさがす。ウの many ／ in addition to の言いかえ（one of many）が第4段落にある。<b>本文にない語（expensive）</b>がある選択肢は×。") +
 ans("ウ") +
 ox([("ア", "人々は災害に備える必要はない", "×", "逆", "Preparing … may help to save lives（備えは命を救う）"),
     ("イ", "Riki は友達に商品をあげた", "×", "ない", "家族と店で見つけただけ"),
     ("ウ", "Riki がしょうかいしたバッグは、多くの商品の1つ", "○", "○", "many other … in addition to the bag"),
     ("エ", "高いので多くの人がよく知っている", "×", "ない", "expensive は本文に出てこない")]) +
 miss("「本文に出てこない語」が入っている選択肢（エ expensive）は、まず×にする。"))

D3 = dict(n=3, title="Riki の発表（フェーズフリー商品）", pt="18点", head=ASK3 + W3 + P3, qs=[q1, q2, q3, q4, q5])
