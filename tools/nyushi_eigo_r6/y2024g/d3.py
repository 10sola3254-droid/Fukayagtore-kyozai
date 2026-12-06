# -*- coding: utf-8 -*-
from core import *

ASK3 = asklist([
    (1, "So, Niue needed to look for a way to make money, and found it. を入れる場所", "So（だから）の前に「お金がない原因」"),
    (2, "there is（　）farmland and water（ア〜エ）", "次の文 Actually, there was not much industry"),
    (3, "〔 a / was / called / country 〕の並べかえ", "there was a ～ ＋ called ～（～と呼ばれる）"),
    (4, "ニウエを知ったあと、Ryo は何をするのが好きか（He（　）at maps.）", "I like to look at maps now"),
    (5, "本文と合う文を1つ選ぶ", "1番／2番、数字と年に注意"),
])

W3 = words([
    ("population", "パピュレイション", "人口"), ("the smallest", "スモーレスト", "最も小さい"), ("the second smallest", "セカンド", "2番目に小さい"),
    ("kilometer", "キラミータァ", "キロメートル"), ("island", "アイランド", "島"), ("airport", "エアポート", "空港"),
    ("leave（left）", "リーヴ", "去る"), ("drop", "ドラップ", "下がる"), ("less than ～", "レス", "～より少ない"),
    ("grow", "グロウ", "栽培する"), ("farmland", "ファームランド", "農地"), ("industry", "インダストリィ", "産業"),
    ("make money", "メイク マニィ", "お金をかせぐ"), ("realize", "リーアライズ", "気づく"), ("tourist activity", "トゥアリスト", "観光の活動"),
    ("recently", "リースントリィ", "最近"),
])

P3 = passage("本文（Ryo の発表：ニウエ）",
 para("第1段落：人口が2番目に少ない国") +
 sl("I think / most of you know the country / with the smallest population in the world.", "思います / みなさんのほとんどはその国を知っていると / 世界で人口が最も少ない。") +
 sl("That's right, / it is Vatican City.", "そうです、 / バチカン市国です。") +
 sl("Now, / how about the country / [[5:with the {{second}} smallest population?]] / The answer is Niue.", "では、 / その国はどうでしょう / 人口が2番目に少ない。 / 答えはニウエです。") +
 sl("[[5:The population of Niue was about 1,900 in 2020.]]", "ニウエの人口は2020年に約1,900人でした。") +
 sl("Today, / I would like to tell you about Niue. / 【 A 】", "今日は、 / ニウエについてお話ししたいです。 / 【A】") +
 para("第2段落：ニウエの場所と人口") +
 sl("Niue is about 2,400 kilometers / northeast of New Zealand.", "ニウエは約2,400キロメートルのところにあります / ニュージーランドの北東。") +
 sl("It is one of the largest coral reef islands / in the world.", "それは最も大きいサンゴ礁の島の1つです / 世界で。") +
 sl("It was a part of New Zealand / but gained autonomy in 1974. / 【 B 】", "ニュージーランドの一部でしたが、 / 1974年に自治権を得ました。 / 【B】") +
 sl("Its population was about 5,000 in 1963, / [[5:but after an airport was opened in 1970,]] / [[5:people left Niue.]]", "人口は1963年に約5,000人でした、 / でも1970年に空港が開かれたあと、 / 人々はニウエを去りました。") +
 sl("The population dropped to less than 2,000 / about 20 years ago.", "人口は2,000人より少なくなりました / 約20年前に。") +
 para("第3段落：産業が少ない → 自然を観光に") +
 sl("In Niue, / people grow fruits, / such as bananas.", "ニウエでは、 / 人々は果物を栽培します、 / バナナのような。") +
 sl("[[1:However,]] / [[2:there is（　　）farmland and water]] / [[2:to grow fruits to sell to other countries.]]", "しかし、 / 農地と水が（　）です / 外国に売る果物を育てるための。") +
 sl("[[1:Actually,]] / [[2:there was {{not much}} industry in Niue.]] / [[1:【 C 】]]", "実は、 / ニウエには産業があまりありませんでした。 / 【C】") +
 sl("[[1:The people of Niue realized]] / [[5:that their country has a lot of nature]] / [[5:and it can be used for tourist activities]] / such as hiking in the forest.", "ニウエの人々は気づきました / 自分たちの国には自然がたくさんあり、 / それが観光の活動に使えると / 森のハイキングのような。") +
 para("第4段落：Ryo の気持ち") +
 sl("[[3:I did not know that there〔 a ／ was ／ called ／ country 〕Niue]] / until recently.", "私はニウエと呼ばれる国があることを知りませんでした / 最近まで。") +
 sl("[[4:I {{like to look}} at maps now,]] / [[4:after learning about Niue.]]", "私は今、地図を見るのが好きです、 / ニウエについて学んでから。") +
 sl("When I look at maps, / I realize / that there are still many countries / that I do not know.", "地図を見ると、 / 気づきます / まだたくさんの国があると / 私が知らない。") +
 '<div class="note2">〔注〕population 人口／Vatican City バチカン市国／kilometer キロメートル／northeast 北東／coral reef サンゴ礁／gain autonomy 自治権を得る／grow ～ ～を栽培する／farmland 農地／industry 産業／recently 最近</div>')

q1 = qcard(3, "問1", "3点", "1文を入れる場所を選ぶ",
 prob("本文中の【A】～【C】のいずれかに、<span class='en'>So, Niue needed to look for a way to make money, and found it.</span> という1文を補います。どこに補うのが最も適切ですか。【A】～【C】の中から一つ選びなさい。") +
 askline("「<b>だから</b>、ニウエはお金をかせぐ方法をさがす必要があり、<b>それを見つけた</b>」は、どこに入れるとつながるか。") +
 link(1, [("So, … needed to look for a way to make money", "だから、お金をかせぐ方法が必要", "there is（ ）farmland … / there was not much industry【 C 】", "農地と水が足りない／産業があまりない", "←前", "入れる文", "本文"),
          ("… and found it", "そして見つけた（＝方法）", "The people of Niue realized … tourist activities", "自然を観光に使えると気づいた", "→後ろ", "入れる文", "本文")]) +
 bub("<b>So（だから）</b>の前には「原因」＝<b>お金をかせぐものがない</b>（農地も産業も少ない）。後ろには found it の「it（方法）」＝<b>観光</b>。この2つにはさまれた C に入る。") +
 ans("C") +
 ox([("【A】", "人口2番目の国の紹介のあと", "×", "話", "お金の話がまだ出ていない"), ("【B】", "自治権を得たあと", "×", "話", "次は人口の話。お金の方法が出てこない"), ("【C】", "産業が少ない話のあと", "○", "○", "原因（産業なし）→ So → 方法（観光）")]) +
 miss("入れる文の <b>So</b> と <b>found it</b> の2つを手がかりに、前（原因）と後ろ（見つけた方法）を両方確かめる。"))

q2 = qcard(3, "問2", "3点", "（　）に入る語句を選ぶ",
 prob("下線部について、（　）にあてはまる最も適切なものを、次のア～エの中から一つ選びなさい。<br><span class='en'>However, there is（　）farmland and water to grow fruits to sell to other countries.</span><br>ア not enough　イ full of　ウ a few　エ a lot of") +
 askline("外国に売る果物を育てる農地と水は、<b>足りるか・足りないか</b>。") +
 link(2, [("However, there is（　）farmland and water", "しかし、農地と水が（　）", "Actually, there was not much industry", "実は、産業があまりなかった", "→", "空欄の文", "次の文")]) +
 bub("<b>However（しかし）</b>で「果物を育てる」話をひっくり返す。次の文も「産業が<b>あまりない</b>」→ 農地と水が「<b>十分ではない</b>」＝ not enough。") +
 ans("ア") +
 ox([("ア", "not enough（十分ではない）", "○", "○", "However ＋ not much industry"), ("イ", "full of（～でいっぱい）", "×", "ない", "there is full of とは言わない"),
     ("ウ", "a few（少しある）", "×", "ない", "a few は数えられる名詞用。farmland・water には使えない"), ("エ", "a lot of（たくさんの）", "×", "逆", "However とつながらない")]) +
 miss("However（しかし）を見落として エ にしない。"))

q3 = qcard(3, "問3", "4点", "語を並べかえる（called）",
 prob("〔 a / was / called / country 〕内のすべての語を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>I did not know that there〔　　　　〕Niue until recently.</span>") +
 askline("「最近まで<b>ニウエと呼ばれる国があること</b>を知らなかった」の文にする。") +
 steps([("there のあとは be 動詞 → <b>there was</b>（～があった）。", chunks([("there was", "① あった", 4), ("a country", "② 国が", 1), ("called Niue", "③ ニウエと呼ばれる", 2)])),
        "was のあとに「何が」→ <b>a country</b>。",
        "「ニウエと呼ばれる」は後ろから説明 → <b>called</b> Niue。"]) +
 grp(ans("was a country called"),
     touan("この形で書けば4点", "I did not know that there（ <span class='fill'>was a country called</span> ）Niue until recently.")) +
 miss("× there a country was called（there のすぐあとに was）　× called a country（called は名詞の後ろ）"))

q4 = qcard(3, "問4", "4点", "英語の質問に答える（（　）をうめる）",
 prob("本文の内容に関する次の質問の答えとなるように、（　）に適切な英語を書きなさい。<br><span class='en'>Question: What does Ryo like to do now, after learning about Niue?<br>Answer: He（　　　）at maps.</span>") +
 askline("ニウエについて学んだあと、Ryo は今<b>何をするのが好き</b>か。") +
 link(4, [("What does Ryo like to do now, after learning about Niue?", "今何をするのが好き？", "I like to look at maps now, after learning about Niue.", "ニウエを学んでから、今は地図を見るのが好き", "→", "質問", "本文")]) +
 bub("本文の I を答えの文では <b>He</b> にする → 動詞に <b>s</b> がつく：I like → He <b>likes</b>。at maps は答えの文にあるので、その前まで書く。") +
 grp(ans("likes to look"),
     touan("この形で書けば4点", "He（ <span class='fill'>likes to look</span> ）at maps.")) +
 gen([("like to look", "likes to look", "主語 He → likes（3単現の s）"), ("likes to look at maps", "likes to look", "at maps はもう書いてある"), ("likes look", "likes to look", "like のあとは to ＋ 動詞")]))

q5 = qcard(3, "問5", "4点", "本文と合う文を1つ選ぶ",
 prob("本文の内容と合うものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア Niue is the country with the smallest population in the world.<br>イ Ryo is interested in finding an island that is smaller than Niue on the map.<br>ウ People of Niue realized that they have nature that can be used for tourist activities.<br>エ Niue opened an airport in 1970 and its population was about 1,900 at that time.</span>") +
 askline("ア〜エに1つずつ ○× をつける。") +
 link(5, [("realized that they have nature that can be used for tourist activities", "観光に使える自然があると気づいた", "realized that their country has a lot of nature and it can be used for tourist activities", "自然がたくさんあり、観光の活動に使えると気づいた", "＝", "選択肢ウ", "本文")]) +
 bub("ア・エは<b>数字・年</b>のひっかけ。1番は Vatican City、1,900人は<b>2020年</b>の人口。") +
 ans("ウ") +
 ox([("ア", "ニウエは世界で最も人口が少ない国", "×", "一部", "最も少ないのはバチカン市国。ニウエは2番目"),
     ("イ", "Ryo はニウエより小さい島を地図でさがしたい", "×", "ない", "知らない国がまだあると気づいただけ"),
     ("ウ", "ニウエの人は観光に使える自然があると気づいた", "○", "○", "realized … tourist activities"),
     ("エ", "1970年に空港を開き、そのとき人口は約1,900人", "×", "時", "1,900人は2020年。1970年のあと人は去った")]) +
 miss("エ：1970 と 1,900 は本文にあるが、<b>組み合わせ</b>がちがう。数字は年とセットで確かめる。"))

D3 = dict(n=3, title="Ryo の発表（ニウエ）", pt="18点", head=ASK3 + W3 + P3, qs=[q1, q2, q3, q4, q5])
