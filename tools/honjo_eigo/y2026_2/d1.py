# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "（A）〜（D）に入る語の組み合わせ", "（　）の<b>前後</b>の語"),
    (2, "3か所の〔　〕に共通して入る1語", "3つの文すべてに合う語"),
    (3, "下線部(1) 父の言葉の意味", "leave the area the same"),
    (4, "下線部(2) many hands make light work の意味", "make A B（AをBにする）"),
    (5, "(3) に入るもの", "前後：I'm sorry. ／ Don't worry."),
    (6, "並べかえ（4番目）", "make ＋ 人・もの ＋ 動詞の原形"),
    (7, "1人が使ったお金", "<b>食べ物の値段</b>と<b>キャンプ場の料金</b>を全部ひろう"),
    (8, "下線部(6) で言いたいこと", "コウキが<b>忘れたもの</b>"),
    (9, "本文と合うものを2つ", "選択肢を1つずつ本文とくらべる"),
])

W = words([
    ("reply", "リプ<b>ラ</b>イ", "返事をする"), ("be worried about ～", "<b>ワ</b>ーリド", "～を心配する"),
    ("by themselves", "ゼム<b>セ</b>ルヴズ", "自分たちだけで"), ("experience", "イクス<b>ピ</b>アリエンス", "経験"),
    ("on our own", "オン アウア <b>オ</b>ウン", "自分たちだけで"), ("equipment", "イク<b>ウィ</b>ップメント", "道具"),
    ("advice", "アド<b>ヴァ</b>イス", "助言・アドバイス"), ("campsite", "<b>キャ</b>ンプサイト", "キャンプ場"),
    ("nervous", "<b>ナ</b>ーヴァス", "緊張して・不安な"), ("trust", "ト<b>ラ</b>スト", "信じる・信用する"),
    ("make sure to ～", "メイク <b>シュ</b>ア", "必ず～する"), ("share", "<b>シェ</b>ア", "分担・分け前／分け合う"),
    ("set up ～ ／ put up ～", "<b>セ</b>ット <b>ア</b>ップ", "（テントを）はる"), ("missing", "<b>ミ</b>スィング", "足りない・見当たらない"),
    ("stressful", "スト<b>レ</b>スフル", "ストレスのたまる"), ("collect", "コ<b>レ</b>クト", "集める"),
    ("dangerous", "<b>デ</b>インヂャラス", "危ない"), ("heat", "<b>ヒ</b>ート", "熱くなる"),
    ("sigh", "<b>サ</b>イ", "ため息をつく"), ("normal", "<b>ノ</b>ーマル", "ふつうの"),
    ("cost", "<b>コ</b>ースト", "（お金が）かかる／費用"), ("fair", "<b>フェ</b>ア", "公平な"),
    ("wonder if ～", "<b>ワ</b>ンダァ イフ", "～かなと思う"),
])

P = passage("本文（高校生のときのキャンプ）",
 para("第1段落：今日、息子がキャンプに出かけた") +
 sl("\"Bye, Mom and Dad!\" / said my son / when he left the house / to walk to the train station.", "「行ってきます、お母さん、お父さん！」と / 息子が言った / 家を出るときに / 駅まで歩いて行くために。") +
 sl("\"Take care. / Have a great time,\" / I replied.", "「気をつけて。 / 楽しんでおいで」と / 私は返事をした。") +
 sl("He and his high school friends / are going camping.", "息子と高校の友だちは / キャンプに行くところだ。") +
 sl("[[1:This is their first time / going away ( A ) any parents.]]", "これは彼らにとって初めてだ / 親（A）出かけるのは。") +
 sl("I was worried about them / going by themselves, / [[2:but I remembered my camping 〔　　〕.]]", "私は彼らを心配していた / 自分たちだけで行くのを、 / でも私は自分のキャンプの〔　　〕を思い出した。") +
 sl("I went with my friends / when I was 15 years old. / It was a great experience.", "私は友だちと行った / 15歳のときに。 / それはすばらしい経験だった。") +
 para("第2段落：キャンプ場を決める") +
 sl("During my first summer vacation in high school, / my two friends; Koki and Kosei, and I / went camping on our own.", "高校で最初の夏休みに、 / 2人の友だちコウキとコウセイ、そして私は / 自分たちだけでキャンプに行った。") +
 sl("[[9:My family had a large tent, / and other equipment / that we could use.]]", "私の家族は大きなテントを持っていた / それにほかの道具も / 私たちが使える。") +
 sl("We asked my dad for advice / and he said, / [[1:\"You can't drive a car, / so ( B ) about this campsite in Chichibu?]] / [[9:It's near a train station.\"]]", "私たちは父に助言を求めた / すると父は言った、 / 「きみたちは車を運転できない、 / だから秩父のこのキャンプ場（B）？ / 駅の近くだよ」と。") +
 sl("The campsite wasn't expensive, / so we decided to stay there.", "そのキャンプ場は高くなかった、 / だからそこに泊まることに決めた。") +
 para("第3段落：買い物と父の言葉") +
 sl("We wanted to make curry and rice for dinner, / and have rice balls for breakfast the next morning, / so we went shopping to buy food.", "私たちは夕食にカレーライスを作りたかった、 / そして次の日の朝食におにぎりを食べたかった、 / だから食べ物を買いに行った。") +
 sl("[[7:We bought 2kg of rice for ¥2,000, / two carrots for ¥240, / three potatoes for ¥290, / 300g of pork for ¥400,]]", "私たちは米2kgを2,000円で買った、 / にんじん2本を240円、 / じゃがいも3個を290円、 / ぶた肉300gを400円、") +
 sl("[[7:two onions for ¥150, / 1 box of curry roux for ¥310, / and six liters of water for ¥180.]]", "たまねぎ2個を150円、 / カレールー1箱を310円、 / そして水6リットルを180円で。") +
 sl("We were a little nervous, / but my dad said, / \"I trust you.", "私たちは少し不安だった、 / でも父は言った、 / 「きみたちを信じているよ。") +
 sl("[[3:(1) Make sure to leave the area / the same as when you arrive.\"]]", "(1) 必ずその場所を残しなさい / 着いたときと同じように」と。") +
 sl("I packed my share / of the food, water and equipment / in my bag.", "私は自分の分をつめた / 食べ物、水、道具の / かばんに。") +
 sl("\"Bye, Mom and Dad!\" / I said as I left, / just like my son did today.", "「行ってきます、お母さん、お父さん！」と / 私は出かけるときに言った、 / ちょうど今日、息子がしたように。") +
 para("第4段落：キャンプ場に着く") +
 sl("We took the train to Chichibu, / and got off at Urayamaguchi Station.", "私たちは秩父まで電車に乗り、 / 浦山口駅で降りた。") +
 sl("[[9:After a short walk, / we saw a small river / and a large campsite.]]", "少し歩くと、 / 小さな川が見えた / そして広いキャンプ場が。") +
 sl("There were many tall trees / and beautiful flowers of many colors.", "高い木がたくさんあった / そしていろいろな色の美しい花も。") +
 sl("[[7:We paid ¥1,200 / for all three of us / to stay there.]]", "私たちは1,200円をはらった / 3人全員の分として / そこに泊まるために。") +
 para("第5段落：テントをはる") +
 sl("When we were setting up our tent, / Koki and Kosei started fighting.", "テントをはっているとき、 / コウキとコウセイがけんかを始めた。") +
 sl("\"Wait, there's a part missing,\" / said Koki.", "「待って、部品が1つ足りない」と / コウキが言った。") +
 sl("\"No, there isn't. / I put it next to you,\" / answered Kosei.", "「いや、足りなくないよ。 / きみのとなりに置いたよ」と / コウセイが答えた。") +
 sl("\"No, you didn't! / I can't see it,\" / Koki replied.", "「いや、置いてない！ / 見えないよ」と / コウキが言い返した。") +
 sl("They started fighting / like elementary school children.", "2人はけんかを始めた / 小学生のように。") +
 sl("[[9:I laughed at them / and said, / \"You're just like my younger brothers!\"]]", "私は2人を見て笑い、 / 言った、 / 「きみたちは、まるでぼくの弟たちみたいだ！」と。") +
 sl("[[4:Camping can be stressful, / but (2) many hands make light work / when you're putting up a large tent.]]", "キャンプはストレスがたまることもある、 / でも (2) 多くの手は仕事を軽くする / 大きなテントをはるときには。") +
 para("第6段落：森でたき木を集める") +
 sl("After playing in the river, / we decided to go for a walk / in the forest.", "川で遊んだあと、 / 私たちは散歩に行くことにした / 森の中へ。") +
 sl("We needed to collect wood / to make a fire.", "私たちは木を集める必要があった / 火をおこすために。") +
 sl("\"I'm getting hungry,\" / said Koki. / [[1:Kosei and I ( C ) agreed.]]", "「おなかがすいてきた」と / コウキが言った。 / コウセイと私は（C）賛成した。") +
 sl("\"I can't wait to eat dinner. / [[9:I love the taste of carrots in curry,\"]] / said Kosei.", "「夕食が待ちきれないよ。 / カレーのにんじんの味が大好きなんだ」と / コウセイが言った。") +
 sl("[[9:We picked up some wood on the way,]] / but the forest path had many small stones.", "私たちはとちゅうで木をひろった、 / でも森の道には小さな石がたくさんあった。") +
 sl("[[2:\"It's a little dangerous. / Don't 〔　　〕 over,\"]] / I said to the others.", "「少し危ないよ。 / 〔　　〕ないように」と / 私はほかの2人に言った。") +
 para("第7段落：にんじんを忘れた！") +
 sl("The water was heating on the fire, / and we were cutting up the vegetables / for our curry.", "水は火の上で熱くなってきていて、 / 私たちは野菜を切っていた / カレーのために。") +
 sl("[[1:Koki ( D ) said in a loud voice, / \"Oh no!]] / [[8:I forgot the carrots!\"]]", "コウキが（D）大きな声で言った、 / 「しまった！ / にんじんを忘れた！」と。") +
 sl("\"What do you mean?\" / asked Kosei angrily.", "「どういうこと？」と / コウセイがおこってたずねた。") +
 sl("I thought / they were going to start fighting again, / [[5:but Koki said, \"I'm sorry.\"]]", "私は思った / 2人がまたけんかを始めると、 / でもコウキは「ごめん」と言った。") +
 sl("[[5:Kosei just sighed and said, / \"〔 (3) 〕. / Don't worry.\"]]", "コウセイはただため息をついて言った、 / 「〔 (3) 〕。 / 気にするなよ」と。") +
 para("第8段落：カレーを食べる") +
 sl("\"This curry tastes amazing,\" / Kosei said with a big smile. / I agreed.", "「このカレー、すごくおいしい」と / コウセイが満面の笑みで言った。 / 私も同じ意見だった。") +
 sl("It was just normal curry / from the supermarket.", "それはただのふつうのカレーだった / スーパーで買った。") +
 sl("[[6:However, / making it outdoors on a fire / (4) ( made the curry taste more delicious ).]]", "しかし、 / 外で、火の上で作ることが / (4)（カレーをもっとおいしくした）。") +
 sl("\"Is it OK with no carrots?\" / asked Koki. / \"Yes. I love it!\" / said Kosei with a smile.", "「にんじんがなくてもだいじょうぶ？」と / コウキがたずねた。 / 「うん。とても気に入ったよ！」と / コウセイが笑顔で言った。") +
 sl("Koki relaxed / and we had fun eating together.", "コウキはほっとして、 / 私たちはいっしょに楽しく食べた。") +
 sl("At about 10 p.m., / we got ready for bed.", "午後10時ごろ、 / 私たちはねるしたくをした。") +
 para("第9段落：来年も") +
 sl("[[2:\"Next year, / let's take a 〔　　〕 together again,\"]] / said Kosei.", "「来年、 / またいっしょに〔　　〕しよう」と / コウセイが言った。") +
 sl("[[7:\"I agree. / It's fun, / and (5) doesn't cost much money,\"]] / said Koki.", "「賛成。 / 楽しいし、 / (5) あまりお金がかからないしね」と / コウキが言った。") +
 sl("[[7:We shared the cost / of the food and camping area / between us.]]", "私たちは費用を分け合った / 食べ物とキャンプ場の / 3人で。") +
 sl("[[9:In the morning, / I woke up Koki and Kosei for breakfast. / After that, / we got dressed and walked back to the station.]]", "朝、 / 私はコウキとコウセイを朝食のために起こした。 / そのあと、 / 着がえて、歩いて駅にもどった。") +
 sl("[[8:\"Next year, / (6) Koki can just bring water,\"]] / said Kosei.", "「来年は、 / (6) コウキは水だけ持ってくればいいよ」と / コウセイが言った。") +
 sl("\"That's not fair! / The water is so heavy,\" / said Koki / and they started fighting again.", "「それは不公平だ！ / 水はすごく重いんだぞ」と / コウキが言い / 2人はまたけんかを始めた。") +
 sl("I wonder / if my son and his friends are fighting. / I'm sure / they will have a good time.", "どうだろう / 息子と友だちもけんかをしているだろうか。 / きっと / 楽しい時間をすごすだろう。") +
 note("（注）equipment 道具　sigh ため息をつく"))

q1 = qcard(1, "問1", "", "（A）〜（D）の語の組み合わせ",
 prob("文中（A）〜（D）に入る語の組み合わせとして最も適切なものを1つ選びなさい。" +
      chl("ア　A. with　B. where　C. and　D. happily", "イ　A. without　B. there　C. only　D. slowly", "ウ　A. with　B. what　C. all　D. quickly", "エ　A. without　B. how　C. both　D. suddenly")) +
 askline("4つの（　）を1つずつ決める。<b>セットで使う語</b>（how about など）から決めると早い。") +
 tbl(["（　）", "前後の語", "入る語", "わけ"], [
     [">（B）", "so（B）about this campsite ～?", "<b>how</b>", "How about ～? ＝「～<b>はどう？</b>」。おすすめを言う形。what about ～? も同じ意味なので、ウ と エ が残る"],
     [">（A）", "going away（A）any parents", "<b>without</b>", "次の文に「自分たちだけで」（by themselves）→ 親<b>なしで</b>"],
     [">（C）", "Kosei and I（C）agreed", "<b>both</b>", "コウセイと私の<b>2人とも</b>。all は3人以上"],
     [">（D）", "Koki（D）said in a loud voice, \"Oh no!", "<b>suddenly</b>", "野菜を切っているとき、<b>とつぜん</b>大声を出した"]]) +
 ans("エ　A. without　B. how　C. both　D. suddenly") +
 ox([("ア", "with ／ where ／ and ／ happily", "×", "形が合わない", "where about とは言わない"),
     ("イ", "without ／ there ／ only ／ slowly", "×", "形が合わない", "there about ～? とは言わない"),
     ("ウ", "with ／ what ／ all ／ quickly", "×", "本文と逆", "with any parents では「親といっしょに」。all も2人には使わない"),
     ("エ", "without ／ how ／ both ／ suddenly", "○", "○", "4つとも合う")], head=("", "選択肢", "", "×の理由")) +
 miss("What about ～? と How about ～? は同じ意味なので、（B）だけでは ウ と エ が残る。<b>（A）without</b> で決める。"))

q2 = qcard(2, "問2", "", "3か所に共通して入る1語",
 prob("文中3か所の〔　〕に共通して入る1語を書きなさい。ただし解答は小文字で書きなさい。") +
 askline("3つの文<b>すべて</b>に入れて意味が通る1語。<b>take a ～</b> がいちばんのヒント。") +
 tbl(["本文", "trip の意味", "訳"], [
     ["my camping 〔<b>trip</b>〕", "<b>旅行</b>（名詞）", "私のキャンプ旅行を思い出した。"],
     ["Don't 〔<b>trip</b>〕 over.", "<b>つまずく</b>（動詞）", "（石に）つまずいてころばないで。"],
     ["let's take a 〔<b>trip</b>〕", "take a trip ＝ <b>旅行をする</b>", "またいっしょに旅行をしよう。"]]) +
 steps(["take a ～ together の「～」に入る名詞は <b>trip</b>（旅行）。",
        "「キャンプの～」にも trip が合う。",
        "残りの Don't ～ over は「小さな石が多くて危ない」の後ろ → 「<b>つまずくな</b>」。trip にはこの意味もある。"], cap="考え方") +
 ans("trip") +
 miss("Don't <b>fall</b> over（ころぶな）も言えるが、take a fall together では意味が合わない。3つとも合うかを必ず確かめる。"))

q3 = qcard(3, "問3", "", "下線部(1) 父の言葉",
 prob("文中下線部(1)について、次の英文の質問に対する答えとして最も適切なものを1つ選びなさい。<br>What does the writer's father mean?" +
      chl("ア　They must change their camping area next time.", "イ　They should not camp in the same area every night.", "ウ　They must not leave any trash in the camping area.", "エ　They should always go camping in the same place.")) +
 askline("質問：筆者の父は<b>何を言いたい</b>のか。") +
 chunks([("Make sure to leave", "必ず～のままにしなさい", 1), ("the area", "その場所を", 2), ("the same as", "～と同じに", 4), ("when you arrive", "着いたとき", 3)]) +
 bub("着いたときと同じ ＝ 来たときのきれいなまま ＝ <b>ごみを残さない</b>。") +
 ans("ウ　They must not leave any trash in the camping area.") +
 ox([("ア", "次はキャンプの場所を変えなければならない", "×", "ない", ""),
     ("イ", "毎晩同じ場所でキャンプをするべきではない", "×", "ない", ""),
     ("ウ", "キャンプ場にごみを残してはいけない", "○", "○", "leave the area the same as when you arrive"),
     ("エ", "いつも同じ場所にキャンプに行くべきだ", "×", "ない", "same は「場所のようすが同じ」という意味")]) +
 miss("leave には「<b>去る</b>」のほかに「<b>～を…のままにしておく・残す</b>」の意味がある。the same にだけ反応して イ・エ を選ばない。"))

q4 = qcard(4, "問4", "", "下線部(2) many hands make light work",
 prob("文中下線部(2)の表す意味として最も適切なものを1つ選びなさい。" +
      chl("ア　多くの人が携わると仕事が大変になる。", "イ　多くの人が携わると仕事が楽になる。", "ウ　楽な仕事をすることで人は明るくなる。", "エ　楽な仕事は多くの人を深く悩ませる。")) +
 askline("hands（手）は、ここでは「<b>働く人・手伝う人</b>」。light は「軽い」。") +
 chunks([("many hands", "多くの手（＝人）は", 1), ("make", "作る・～にする", 2), ("light work", "軽い（楽な）仕事を", 4)]) +
 bub("前の文「キャンプはストレスがたまることもある、<b>でも</b>（but）」→ 後ろには<b>よいこと</b>がくる。大きなテントも、人数がいれば楽。") +
 ans("イ　多くの人が携わると仕事が楽になる。") +
 ox([("ア", "多くの人が携わると仕事が大変になる", "×", "逆", "light ＝ 軽い・楽な"),
     ("イ", "多くの人が携わると仕事が楽になる", "○", "○", ""),
     ("ウ", "楽な仕事をすることで人は明るくなる", "×", "ない", "light を「明るい」と取ったまちがい"),
     ("エ", "楽な仕事は多くの人を深く悩ませる", "×", "ない", "主語は many hands（多くの人）")]) +
 miss("light には「明るい・光」と「<b>軽い</b>」がある。後ろの work（仕事）に合うのは「軽い」。"))

q5 = qcard(5, "問5", "", "(3)：あやまられたときの返事",
 prob("文中 (3) に入る最も適切なものを1つ選びなさい。" + ch("ア　It can't be helped", "イ　I wanted your help", "ウ　I don't need your help", "エ　You can't help me")) +
 askline("前：コウキ「<b>ごめん</b>」。コウセイはため息をついた。後ろ：<b>Don't worry.</b>（気にするな）") +
 bub("にんじんは今さらどうにもならない → <b>It can't be helped.</b>（<b>しかたがない</b>）→ 気にするな、と許している。") +
 ans("ア　It can't be helped") +
 ox([("ア", "しかたがない", "○", "○", "後ろの Don't worry. とつながる"), ("イ", "きみの助けがほしかった", "×", "ない", "せめる言い方。Don't worry. と合わない"),
     ("ウ", "きみの助けはいらない", "×", "ない", ""), ("エ", "きみはぼくを助けられない", "×", "ない", "")], head=("", "選択肢の意味", "", "理由")) +
 miss("It can't be helped. は決まった言い方。「それは助けられない」と訳さない。"))

q6 = qcard(6, "問6", "", "並べかえ：make ＋ もの ＋ 動詞の原形",
 prob("文中下線部(4)の（　）内の語を並べかえて文意の通る英文を作り、4番目にくる語の記号を書きなさい。<br>However, making it outdoors on a fire ( ア. delicious ／ イ. more ／ ウ. made ／ エ. the ／ オ. taste ／ カ. curry ).") +
 askline("主語は making it outdoors on a fire（外で、火の上で作る<b>こと</b>）。後ろに動詞が必要。") +
 steps(["動詞になれる過去形は <b>made</b>（～に…させた）。",
        "<b>make ＋ もの ＋ 動詞の原形</b> ＝「ものに～させる」→ made <b>the curry taste</b>（カレーを～な味にさせた）。",
        "taste の後ろに「どんな味」→ <b>more delicious</b>（もっとおいしい）。"], cap="並べ方") +
 chunks([("making it outdoors on a fire", "主語", 0), ("made", "①", 1), ("the", "②", 2), ("curry", "③", 2), ("taste", "④", 4), ("more", "⑤", 3), ("delicious.", "⑥", 3)]) +
 note("However, making it outdoors on a fire made the curry taste more delicious.（しかし、外で、火の上で作ったことが、カレーをもっとおいしくした。）") +
 ans("オ　taste（4番目）") +
 miss("taste は「味」（名詞）と「～な味がする」（動詞）がある。make の文では<b>原形</b>なので tastes・tasted にしない。the curry の2語も1つずつ数える。"))

q7 = qcard(7, "問7", "", "1人が使ったお金（計算）",
 prob("文中下線部(5)について、筆者、コウキ、コウセイがそれぞれ使ったお金はいくらですか。1つ選びなさい。" + ch("ア　1,190円", "イ　1,590円", "ウ　1,890円", "エ　2,090円")) +
 askline("We shared the cost of <b>the food</b> and <b>camping area</b> → 食べ物とキャンプ場の<b>両方</b>をたして、3人で分ける。") +
 tbl(["買ったもの", "値段"], [
     ["米（rice）2kg", "2,000円"], ["にんじん（carrots）2本", "240円"], ["じゃがいも（potatoes）3個", "290円"], ["ぶた肉（pork）300g", "400円"],
     ["たまねぎ（onions）2個", "150円"], ["カレールー（curry roux）1箱", "310円"], ["水（water）6リットル", "180円"], [">キャンプ場（for all three of us）", "<b>1,200円</b>（3人分）"]]) +
 steps(["食べ物と水：2000＋240＋290＋400＋150＋310＋180 ＝ <b>3,570円</b>",
        "キャンプ場をたす：3570＋1200 ＝ <b>4,770円</b>",
        "3人で分ける：4,770円の3分の1 ＝ <b>1,590円</b>（1590×3＝4770）"], cap="計算") +
 ans("イ　1,590円") +
 miss("① キャンプ場の1,200円をたし忘れると 1,190円（ア）。② 1,200円は<b>3人全員で</b>の値段（for all three of us）。1人分だと思って3倍しない。"))

q8 = qcard(8, "問8", "", "下線部(6) Koki can just bring water",
 prob("文中下線部(6)について何を言いたいのか、最も適切なものを1つ選びなさい。" +
      chl("ア　Koki is the strongest, so he should carry heavy things.", "イ　Koki is forgetful, so they can't trust him to bring food.", "ウ　Koki doesn't know how to cook well, so he should learn.", "エ　Koki likes to drink water instead of soda when camping.")) +
 askline("「コウキは<b>水だけ</b>持ってくればいい」。なぜ食べ物をまかせないのか。") +
 link(8, [("I forgot the carrots!", "にんじんを忘れた！", "forgetful", "忘れっぽい", "→", "本文の言葉", "選択肢の言葉"),
          ("just bring water", "水だけ持ってくる", "can't trust him to bring food", "食べ物を持ってくるのをまかせられない", "＝", "本文の言葉", "選択肢の言葉")], cap="本文の言葉 と 選択肢の言葉 をつなぐ") +
 ans("イ　Koki is forgetful, so they can't trust him to bring food.") +
 ox([("ア", "コウキはいちばん力が強いので、重い物を運ぶべきだ", "×", "ない", "「重い」はコウキの文句。強いとは書いていない"),
     ("イ", "コウキは忘れっぽいので、食べ物をまかせられない", "○", "○", "I forgot the carrots!"),
     ("ウ", "コウキは料理のしかたをよく知らないので、習うべきだ", "×", "ない", ""),
     ("エ", "コウキはキャンプのとき、ソーダより水を飲むのが好きだ", "×", "ない", "")]) +
 miss("すぐ後ろの The water is so heavy につられて ア を選ばない。コウセイの<b>からかい</b>（じょうだん）だと気づく。"))

q9 = qcard(9, "問9", "", "本文の内容と合うものを2つ",
 prob("本文の内容と一致するものを2つ選びなさい。" + chl(
     "ア　The writer's father lent the boys some camping equipment.", "イ　The camping area was not far away from a train station.",
     "ウ　The writer's younger brothers were fighting during the day.", "エ　The camping area was next to a large river with some trees.",
     "オ　They bought wood from a store to make a fire at the river.", "カ　Kosei does not like carrots in curry, but he loves potatoes.",
     "キ　Koki and Kosei walked back to the station before breakfast.")) +
 askline("選択肢を1つずつ、本文の同じ場面とくらべる。<b>large／small・before／after</b> のちがいに注意。") +
 ans("ア・イ") +
 ox([("ア", "筆者の父は少年たちにキャンプの道具を貸した", "○", "○", "My family had a large tent, and other equipment that we could use.（家の道具を使わせてもらった）"),
     ("イ", "キャンプ場は駅から遠くなかった", "○", "○", "It's near a train station. ／ After a short walk"),
     ("ウ", "筆者の弟たちが昼間にけんかをしていた", "×", "人", "けんかしたのは<b>コウキとコウセイ</b>。「弟たちみたい」と言っただけ"),
     ("エ", "キャンプ場は大きな川のとなりにあった", "×", "逆", "a <b>small</b> river and a <b>large</b> campsite"),
     ("オ", "火をおこすため、店で木を買った", "×", "一部", "森でひろった（picked up some wood）"),
     ("カ", "コウセイはカレーのにんじんが好きではない", "×", "逆", "I love the taste of carrots in curry"),
     ("キ", "コウキとコウセイは朝食の前に駅へ歩いてもどった", "×", "時", "朝食の<b>あと</b>（After that）")]) +
 miss("エ は large と small を入れかえたひっかけ。形容詞が<b>どの名詞</b>についているかまで見る。"))

D1 = {"n": 1, "title": "長文読解（高校生のときのキャンプ）", "pt": "", "head": INTROL + ASK + W + P, "qs": [q1, q2, q3, q4, q5, q6, q7, q8, q9]}
