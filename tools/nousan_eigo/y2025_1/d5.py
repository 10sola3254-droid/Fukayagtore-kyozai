# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "下線部㋐ them が指すもの", "すぐ前の文の複数のもの"),
    (2, "1960年代〜1970年代で<b>正しくないもの</b>", "第2段落（1960s）・第3段落（1970s）"),
    (3, "（㋑）開発が進むと森は～になった", "次の文 loses 17,000 km²"),
    (4, "下線部㋒ this way（あ）（い）", "2つ前の文 breathe in ／ breathe out"),
    (5, "下線部㋓ lungs（地球の肺）が表すもの", "第1段落の最初の文"),
    (6, "本文と合う英文", "数字（1/3・17,000・762）をくらべる"),
    (7, "本文のタイトル", "最初と最後の段落でくり返す言葉"),
])

W = words([
    ("breathe", "ブリーズ", "呼吸する"), ("lung", "ラング", "肺"), ("forest", "フォレスト", "森"),
    ("continent", "コンティネント", "大陸"), ("rainforest", "レインフォレスト", "熱帯雨林"), ("oxygen", "オキシジェン", "酸素"),
    ("develop", "ディヴェロップ", "開発する"), ("cut down", "カット ダウン", "切りたおす"), ("product", "プロダクト", "製品"),
    ("factory", "ファクトリィ", "工場"), ("highway", "ハイウェイ", "幹線道路"), ("destroy", "ディストロイ", "破壊する"),
    ("increase", "インクリース", "増える"), ("carbon dioxide", "カーボン ダイオキサイド", "二酸化炭素"), ("every second", "セカンド", "1秒ごとに"),
    ("be connected to ～", "コネクティッド", "～とつながっている"), ("global warming", "グロウバル ウォーミング", "地球温暖化"), ("heat", "ヒート", "熱"),
])

P = passage("本文（地球の肺 ― アマゾン）",
 para("第1段落：アマゾンは「地球の肺」") +
 sl("We breathe with our lungs, / but [[5:the Earth breathes with its forests.]]", "私たちは肺で呼吸する / だが地球は森で呼吸する。") +
 sl("The Amazon is a very large area / in South America.", "アマゾンはとても広い地域だ / 南アメリカの。") +
 sl("[[6:It is larger than the European continent.]]", "それはヨーロッパ大陸よりも広い。") +
 sl("There are [[1:many kinds of animals and plants]] / in the Amazon.", "多くの種類の動物や植物がいる / アマゾンには。") +
 sl("Many of [[1:<u>them</u>]] / do not yet have names.", "それらの多くは / まだ名前がない。") +
 sl("The Amazon also has / [[6:more than half of the world's rainforests.]]", "アマゾンにはまた / 世界の熱帯雨林の半分以上がある。") +
 sl("[[6:Together, / they make 1/3 of the world's oxygen.]]", "合わせると / それらは世界の酸素の3分の1をつくる。") +
 sl("That is why / people call the Amazon [[7:\"the Earth's Lungs.\"]]", "だから / 人々はアマゾンを「地球の肺」と呼ぶ。") +
 para("第2段落：1960年代の開発") +
 sl("[[2:In the 1960s,]] / people began to develop the Amazon area.", "1960年代 / 人々はアマゾンの開発を始めた。") +
 sl("There were many trees, / so [[2:people cut them down]] / [[2:and made wood products / like chopsticks and paper.]]", "木がたくさんあったので / 人々はそれを切りたおし / 木の製品をつくった / はしや紙のような。") +
 sl("Also, / people knew about the iron / under the rainforests, / so [[2:they cut the trees / and made factories for mining.]]", "また / 人々は鉄鉱があると知っていた / 熱帯雨林の下に / だから木を切り / 採掘の工場をつくった。") +
 para("第3段落：1970年代のアマゾン横断道路") +
 sl("[[2:In the 1970s, / people made the Trans-Amazonian Highway.]]", "1970年代 / 人々はアマゾン横断道路をつくった。") +
 sl("[[2:It is 4,800km long.]]", "それは長さ4,800kmだ。") +
 sl("You can imagine / how much rainforest was destroyed / to make the highway.", "想像できるだろう / どれだけの熱帯雨林が破壊されたか / 道路をつくるために。") +
 sl("[[2:Also, / the highway made development easier.]]", "また / 道路は開発を楽にした。") +
 sl("As the speed of development increased, / [[3:the forest became ( ㋑ ).]]", "開発のスピードが上がるにつれて / 森は（㋑）なった。") +
 sl("[[3:Every year, / the Amazon loses 17,000 km² of rainforest.]]", "毎年 / アマゾンは1万7,000km²の熱帯雨林を失っている。") +
 sl("[[6:This is an area / as large as Shikoku Island in Japan.]]", "これは面積だ / 日本の四国と同じくらいの。") +
 para("第4段落：なぜ森が大切か") +
 sl("Why are the forests important?", "なぜ森は大切なのか。") +
 sl("[[4:Trees and plants use sunlight]] / [[4:to \"breathe in\" carbon dioxide (CO₂)]] / [[4:and \"breathe out\" oxygen.]]", "木や草は日光を使って / 二酸化炭素を「吸いこみ」 / 酸素を「はき出す」。") +
 sl("This is called photosynthesis.", "これは光合成と呼ばれる。") +
 sl("Only plants can make oxygen / in the natural world / [[4:<u>this way</u>]].", "植物だけが酸素をつくれる / 自然界で / この方法で。") +
 sl("It is said / that 710 tons of oxygen is used, / and [[6:762 tons of CO₂ is made / throughout the world every second.]]", "言われている / 710トンの酸素が使われ / 762トンのCO₂がつくられると / 世界中で毎秒。") +
 sl("If people keep cutting down trees, / what will happen?", "人々が木を切りたおし続けたら / どうなるだろう。") +
 para("第5段落：地球にも肺が必要") +
 sl("Animals cannot live without oxygen.", "動物は酸素なしでは生きられない。") +
 sl("So, / without plants, / we would not be able to breathe.", "だから / 植物がなければ / 私たちは呼吸できないだろう。") +
 sl("Of course, / this problem is connected to global warming.", "もちろん / この問題は地球温暖化とつながっている。") +
 sl("More carbon dioxide means / the air will hold heat / and make the Earth warmer.", "二酸化炭素が増えることは～を意味する / 空気が熱をためて / 地球を温かくすることを。") +
 sl("Thinking about both oxygen and carbon dioxide / is very important.", "酸素と二酸化炭素の両方を考えることは / とても大切だ。") +
 sl("Our lungs need oxygen, / and [[5:the Earth needs its <u>lungs</u>.]]", "私たちの肺は酸素を必要とし / 地球はその肺を必要とする。") +
 note("〔注〕breathe 呼吸する／lung 肺／oxygen 酸素／iron 鉄鉱／mining 採掘／the Trans-Amazonian Highway アマゾン横断道路／development 開発／photosynthesis 光合成"))

q1 = qcard(1, "問1", "", "them が指すもの",
 prob("下線部㋐が示しているもの。" + ch("① アマゾン", "② 大陸", "③ 動植物", "④ 熱帯雨林")) +
 askline("「<b>それら</b>の多くはまだ名前がない」の「それら」。them は<b>2つ以上</b>のもの。") +
 link(1, [("Many of them do not yet have names", "それらの多くはまだ名前がない", "many kinds of animals and plants", "多くの種類の動物や植物（すぐ前の文）")]) +
 bub("「名前がまだない」ものは、新しく見つかる<b>動物や植物</b>。アマゾンや大陸には名前がある。") +
 ans("③　動植物") +
 ox([("①", "アマゾン", "×", "意味が合わない", "1つのもの（them にならない）／名前がある"), ("②", "大陸", "×", "意味が合わない", "the European continent ＝ 名前がある"),
     ("③", "動植物", "○", "○", "many kinds of animals and plants"), ("④", "熱帯雨林", "×", "意味が合わない", "rainforests は them のあとの文に出てくる")]) +
 miss("them に答えを当てはめて「動植物の多くはまだ名前がない」と読むと意味が通る。"))

q2 = qcard(2, "問2", "", "1960年代・1970年代で正しくないもの",
 prob("1960年代から1970年代についての記述として<u>正しくないもの</u>。<br>① 1960年代、木を切り倒し、箸や紙などの木材製品を作った。<br>② 1960年代、人々は木を育て、採掘のための工場を建設した。<br>③ 1970年代、アマゾンに4,800kmの道路が建設された。<br>④ 1970年代、道路ができて開発のスピードが上がった。") +
 askline("年代の言葉（In the 1960s ／ In the 1970s）で段落を見つけ、1つずつくらべる。") +
 link(2, [("木を育て、工場を建設した", "", "they cut the trees and made factories for mining", "木を切って、採掘の工場をつくった", "⇔")], cap="問題の言葉 と 本文の言葉 をくらべる") +
 ans("②") +
 ox([("①", "1960年代、木を切り、はしや紙をつくった", "×", "本文と同じ", "cut them down and made wood products like chopsticks and paper"),
     ("②", "1960年代、木を<b>育て</b>、工場を建てた", "○", "本文と逆", "木は育てたのではなく<b>切った</b>（cut the trees）"),
     ("③", "1970年代、4,800kmの道路ができた", "×", "本文と同じ", "the Trans-Amazonian Highway … 4,800km long"),
     ("④", "1970年代、道路で開発のスピードが上がった", "×", "本文と同じ", "made development easier ／ the speed of development increased")], head=("", "選択肢", "答え", "本文と合う？ ／ 本文のどこ")) +
 miss("「正しくないもの」を選ぶ問題。②は「工場を建てた」は合っているが「木を育て」が逆。選択肢は<b>全部の部分</b>を確かめる。"))

q3 = qcard(3, "問3", "", "（㋑）森は小さくなった",
 prob("本文中の空欄（㋑）に入る最も適当なもの。" + ch("① bigger", "② shorter", "③ smaller", "④ taller")) +
 askline("開発のスピードが上がると、森はどうなったか。<b>次の文</b>がヒント。") +
 link(3, [("the forest became ( ㋑ )", "森は（㋑）なった", "the Amazon loses 17,000 km² of rainforest", "アマゾンは毎年1万7,000km²の熱帯雨林を失う")]) +
 bub("森が毎年<b>失われる</b>（loses）→ 森の広さは<b>小さく</b>なる。") +
 ans("③　smaller") +
 ox([("①", "bigger より大きく", "×", "逆", "失われている"), ("②", "shorter より短く", "×", "意味が合わない", "森の「広さ」の話。短い・長いではない"),
     ("③", "smaller より小さく", "○", "○", "loses 17,000 km²（広さが減る）"), ("④", "taller より高く", "×", "意味が合わない", "木の高さの話ではない")], head=("", "選択肢の意味", "", "理由")) +
 miss("km²（平方キロメートル）は<b>広さ</b>の単位。広さが減る ＝ smaller。"))

q4 = qcard(4, "問4", "", "this way の中身（あ）（い）",
 prob("下線部㋒の具体的な内容「木や草が、太陽の光を利用して（あ）を吸収し、（い）を吐き出すやり方」の（あ）（い）。" + ch("① 二酸化炭素", "② 水素", "③ 酸素", "④ 炭素")) +
 askline("this way（この方法）＝ 植物が酸素をつくる方法。<b>2つ前の文</b>に書いてある。") +
 link(4, [("（あ）を吸収し", "吸いこむもの", "\"breathe in\" carbon dioxide (CO₂)", "二酸化炭素を「吸いこむ」"),
          ("（い）を吐き出す", "はき出すもの", "\"breathe out\" oxygen", "酸素を「はき出す」")]) +
 bub("breathe <b>in</b> ＝ 吸いこむ、breathe <b>out</b> ＝ はき出す。in（中へ）と out（外へ）で区別する。") +
 grp(ans("①　（あ）二酸化炭素"), ans("③　（い）酸素")) +
 ox([("①", "二酸化炭素 carbon dioxide", "○", "○", "（あ）breathe in carbon dioxide"), ("②", "水素", "×", "本文にない", "hydrogen は出てこない"),
     ("③", "酸素 oxygen", "○", "○", "（い）breathe out oxygen"), ("④", "炭素", "×", "ひっかけ", "carbon だけでは「炭素」。carbon dioxide ＝ 二酸化炭素")], head=("", "選択肢", "", "理由")) +
 miss("人は酸素を吸って二酸化炭素をはくが、<b>植物は反対</b>。本文の in ／ out で確かめる。"))

q5 = qcard(5, "問5", "", "地球の lungs（肺）とは",
 prob("下線部㋓が表しているもの。" + ch("① forests", "② highways", "③ names", "④ problems")) +
 askline("「地球は<b>その肺</b>を必要とする」の「肺」は何のことか。") +
 link(5, [("the Earth needs its lungs", "地球はその肺を必要とする", "the Earth breathes with its forests", "地球は森で呼吸する（第1段落の最初の文）")]) +
 bub("人は肺で呼吸し、地球は<b>森</b>で呼吸する → 地球の肺 ＝ 森。アマゾンが「地球の肺」と呼ばれるのも熱帯雨林があるから。") +
 ans("①　forests") +
 ox([("①", "forests 森", "○", "○", "the Earth breathes with its forests"), ("②", "highways 道路", "×", "逆", "道路は森をこわしたもの"),
     ("③", "names 名前", "×", "意味が合わない", ""), ("④", "problems 問題", "×", "意味が合わない", "")], head=("", "選択肢の意味", "", "理由")) +
 miss("最後の文が最初の文とつながっている（We breathe with our lungs ⇔ the Earth breathes with its forests）。"))

q6 = qcard(6, "問6", "", "本文と合う英文（数字に注意）",
 prob("本文の内容と一致するもの。" + chl("① The European continent is larger than the Amazon.", "② The Amazon makes 1/3 of the world's oxygen by itself.", "③ Shikoku Island is around 17,000km² in size.", "④ 762 tons of CO₂ is made throughout the world every minute.")) +
 askline("選択肢の<b>数字・くらべる言葉</b>を、本文の同じ数字の文とくらべる。") +
 link(6, [("Shikoku Island is around 17,000km² in size.", "四国は約1万7,000km²", "17,000 km² … as large as Shikoku Island", "1万7,000km²は四国と同じくらいの広さ")]) +
 ans("③") +
 ox([("①", "ヨーロッパ大陸はアマゾンより広い", "×", "本文と逆", "It（the Amazon）is larger than the European continent."),
     ("②", "アマゾンだけで世界の酸素の3分の1をつくる", "×", "一部だけ合う", "1/3 をつくるのは世界の熱帯雨林を<b>合わせて</b>（Together）"),
     ("③", "四国は約1万7,000km²", "○", "○", "as large as Shikoku Island"),
     ("④", "世界で<b>毎分</b>762トンのCO₂", "×", "時がちがう", "every <b>second</b>（毎秒）")]) +
 miss("④の minute（分）と本文の second（秒）のような、数字のまわりの小さな言葉までくらべる。"))

q7 = qcard(7, "問7", "", "本文のタイトル",
 prob("本文のタイトルとして最も適当なもの。" + chl("① Plant Photosynthesis", "② The Earth's Lungs", "③ The Speed of Development", "④ The Trans-Amazonian Highway")) +
 askline("文章<b>全体</b>で言いたいこと。<b>最初と最後の段落</b>でくり返している言葉をさがす。") +
 link(7, [("The Earth's Lungs", "地球の肺", "people call the Amazon \"the Earth's Lungs\" ／ the Earth needs its lungs", "アマゾンは「地球の肺」と呼ばれる／地球はその肺を必要とする")]) +
 ans("②　The Earth's Lungs") +
 ox([("①", "植物の光合成", "×", "一部だけ", "第4段落だけの話"), ("②", "地球の肺", "○", "○", "最初と最後の段落でくり返す"),
     ("③", "開発のスピード", "×", "一部だけ", "第3段落だけの話"), ("④", "アマゾン横断道路", "×", "一部だけ", "第3段落だけの話")], head=("", "選択肢の意味", "", "理由")) +
 miss("タイトルは1つの段落だけの話ではなく、文章全体をまとめる言葉を選ぶ。"))

D5 = dict(n=5, title="長文読解（説明文：地球の肺アマゾン）", pt="", head=ASK + W + P, qs=[q1, q2, q3, q4, q5, q6, q7])
