# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "下線部㋐ more … than any other country と同じ意味の英文", "「ほかのどの国より多い」＝「いちばん多い」"),
    (2, "ラクダがオーストラリア中西部で使われた理由", "第2段落 Because of this の this"),
    (3, "下線部㋑ to carry と同じ使い方の不定詞", "「運ぶ<b>ために</b>」（目的）"),
    (4, "（㋒）車やトラックがふえて、ラクダはもう～されなくなった", "so（だから）の前後は 理由 → 結果"),
    (5, "下線部㋓の並べかえ（3番目と5番目）", "日本文「およそ100万頭の野生のラクダが生息している」"),
    (6, "（㋔）数が少なかったころは～問題を起こさなかった", "problems は数えられる名詞"),
    (7, "政府がラクダの数を管理したい理由", "第4段落 For these reasons の these"),
])

W = words([
    ("wild", "ワイルド", "野生の"), ("camel", "キャメル", "ラクダ"), ("surprising", "サプライズィング", "おどろくべき"),
    ("century", "センチュリィ", "世紀"), ("up to ～", "アップ トゥ", "最大～まで"), ("survive", "サヴァイヴ", "生きのびる"),
    ("desert", "デザァト", "砂漠"), ("goods", "グッズ", "品物"), ("distance", "ディスタンス", "きょり"),
    ("common", "コモン", "ふつうの"), ("no longer ～", "ノウ ロンガァ", "もはや～ない"), ("release", "リリース", "放す"),
    ("expert", "エクスパァト", "専門家"), ("cause", "コーズ", "引き起こす"), ("damage", "ダミッジ", "害をあたえる"),
    ("farmland", "ファームランド", "農地"), ("government", "ガヴァメント", "政府"), ("control", "コントロウル", "管理する"),
])

P = passage("本文（オーストラリアの野生のラクダ）",
 para("第1段落：オーストラリアにラクダ？") +
 sl("When people think of animals in Australia, / they usually think of kangaroos or koala bears.", "オーストラリアの動物を考えるとき / 人はたいていカンガルーやコアラを思いうかべる。") +
 sl("So it is surprising to learn / that there are also a lot of wild camels in the country.", "だから知るとおどろく / この国に野生のラクダもたくさんいると。") +
 sl("In fact, / [[1:<u>there are more wild camels in Australia / than in any other country in the world.</u>]]", "実際 / オーストラリアには野生のラクダが多くいる / 世界のほかのどの国よりも。") +
 para("第2段落：砂漠で働いたラクダ") +
 sl("Camels were first taken to Australia / in the middle of the 19th century.", "ラクダは初めてオーストラリアに連れてこられた / 19世紀の半ばに。") +
 sl("They were brought from places like Africa and India.", "アフリカやインドのような場所から連れてこられた。") +
 sl("[[2:Camels can travel up to 70 kilometers a day]] / [[2:and survive without water for a long time.]]", "ラクダは1日に最大70キロ移動でき / 水なしで長い間生きのびられる。") +
 sl("[[2:Because of this,]] / people often used them / in the deserts of central and western Australia.", "このため / 人々はよくラクダを使った / オーストラリア中西部の砂漠で。") +
 sl("[[2:The weather is very hot and dry there.]]", "そこの天気はとても暑く乾いている。") +
 sl("They rode the camels / and used them [[3:<u>to carry</u>]] goods / over long distances.", "人々はラクダに乗り / 品物を<u>運ぶために</u>使った / 長いきょりを。") +
 para("第3段落：車の時代 → 砂漠に放された") +
 sl("This changed in the 1920s.", "これは1920年代に変わった。") +
 sl("[[4:At that time, / cars and trucks were becoming more common, / so the camels were no longer ( ㋒ ).]]", "そのころ / 車やトラックがふつうになってきていた / だからラクダはもはや（㋒）なかった。") +
 sl("Most of them were *released in the desert / by their owners.", "ほとんどは砂漠に放された / 持ち主によって。") +
 sl("Because there were no local animals / that killed camels for food, / their number grew very quickly.", "地元に動物がいなかったので / ラクダを殺して食べる / 数はとても速くふえた。") +
 sl("Some experts say / that [[5:<u>there ( about ／ are now ／ in ／ living ／ one million ／ wild camels ) Australia</u>]], / and their number is growing each year.", "専門家の中には言う人もいる / 現在オーストラリアにはおよそ100万頭の野生のラクダが生息していると / そしてその数は毎年ふえていると。") +
 para("第4段落：問題と政府の対策") +
 sl("[[6:In the past, / when there were fewer camels, / they did not cause ( ㋔ ) problems.]]", "昔 / ラクダが少なかったころ / それらは（㋔）問題を起こさなかった。") +
 sl("Now, however, / [[7:they have begun to damage trees and plants.]]", "しかし今は / 木や植物に害をあたえはじめている。") +
 sl("Also, when they move to areas of farmland, / [[7:they drink water and eat grass / that is used for cows and sheep.]]", "また農地に移動すると / 水を飲み草を食べる / 牛や羊のための。") +
 sl("[[7:For these reasons,]] / the Australian government wants to control their number.", "これらの理由から / オーストラリア政府は数を管理したいと思っている。") +
 sl("One way to do this is / to catch them and keep them on farms / to be sold for their meat.", "その方法の1つは / つかまえて農場で飼うことだ / 肉として売るために。") +
 sl("However, many of the camels will stay in the desert / and continue to be a part of Australia's interesting wildlife.", "しかし多くのラクダは砂漠にとどまり / オーストラリアのおもしろい野生生物の一部であり続けるだろう。") +
 note("＊release　～を解放する、放す"))

q1 = qcard(1, "問1", "", "more … than any other ＝ いちばん多い",
 prob("下線部㋐に最も近い意味の英文。" + chl("① Any other country in the world has a larger number of wild camels than Australia.", "② Any other country in the world has the same number of wild camels as Australia.", "③ Australia has the largest number of wild camels in the world.", "④ Australia has the smallest number of wild camels in the world.")) +
 askline("「<b>ほかのどの国よりも多い</b>」を、別の言い方にしたものを選ぶ。") +
 link(1, [("Australia has the largest number of wild camels in the world", "オーストラリアは世界でいちばん多くの野生のラクダがいる", "more wild camels in Australia than in any other country in the world", "世界のほかのどの国よりもオーストラリアに多くの野生のラクダがいる")]) +
 bub("比較級 ＋ than any other ～（ほかのどの～よりも…）＝ 最上級（いちばん…）。") +
 ans("③") +
 ox([("①", "ほかのどの国もオーストラリアより多い", "×", "本文と逆", "多いのはオーストラリア"), ("②", "ほかのどの国も同じ数", "×", "本文と逆", "同じではなく「より多い」"),
     ("③", "オーストラリアが世界でいちばん多い", "○", "○", "more … than any other ＝ the largest"), ("④", "オーストラリアが世界でいちばん少ない", "×", "本文と逆", "smallest ＝ いちばん少ない")]) +
 miss("than any other のあとの名詞は<b>単数</b>（country）。最上級と同じ意味になる、と覚えておく。"))

q2 = qcard(2, "問2", "", "中西部でラクダが使われた理由",
 prob("ラクダがオーストラリア中西部で利用されていた理由。<br>① ラクダは、アフリカ人やインド人によって人間の代わりに働くよう調教されていたから。<br>② ラクダは、過酷な環境でも働くことができたから。<br>③ ラクダは、19世紀中頃のオーストラリアには有り余るほど多くいたから。<br>④ ラクダは、水や餌なしでも70日間ほど生きることができたから。") +
 askline("Because of this（このため）の <b>this</b> ＝ すぐ前の文の中身。") +
 link(2, [("過酷な環境でも働くことができた", "", "can travel up to 70 kilometers a day and survive without water ／ very hot and dry", "1日に最大70キロ移動・水なしで生きのびる／とても暑く乾いている")]) +
 bub("「暑くて乾いた砂漠でも、長く歩けて水なしで平気」＝ 過酷な環境でも働ける。") +
 ans("②") +
 ox([("①", "人間の代わりに働くよう調教", "×", "本文に書いていない", "アフリカ・インドから連れてきただけ"), ("②", "過酷な環境でも働けた", "○", "○", "70km／水なし／hot and dry"),
     ("③", "19世紀中ごろに多くいた", "×", "時期がちがう", "多くなったのは1920年代より後"), ("④", "水や餌なしで70日", "×", "数字がちがう", "70は「キロ」で「1日に」。餌の話もない")]) +
 miss("70 kilometers a day（1日に70キロ）を「70日」と読みちがえない。数字は単位までたしかめる。"))

q3 = qcard(3, "問3", "", "to carry と同じ使い方の不定詞",
 prob("下線部㋑ to carry と同じ用法の不定詞を含む文。" + chl("① George told me he had nothing <u>to do</u> in the morning today.", "② When my father was a child, his dream was <u>to be</u> a pilot.", "③ Our teacher always says it is important <u>to study</u> English every day.", "④ The student studied very hard <u>to pass</u> the test.")) +
 askline("used them <b>to carry</b> goods ＝ 品物を<b>運ぶために</b>使った（目的「～するために」）。") +
 tbl(["", "使い方", "訳し方"], [["①", "nothing を説明（形容詞的）", "すること<b>が</b>何もない"], ["②", "dream ＝ to be …（名詞的）", "なること"], ["③", "it is … to ～（名詞的）", "勉強すること"], ["④", "studied hard の目的（副詞的）", "合格する<b>ために</b>"]]) +
 ans("④") +
 ox([("①", "することが何もない", "×", "使い方がちがう", "名詞 nothing を後ろから説明"), ("②", "パイロットになること", "×", "使い方がちがう", "「～すること」"),
     ("③", "毎日英語を勉強すること", "×", "使い方がちがう", "「～すること」"), ("④", "テストに合格するために", "○", "○", "「～するために」（目的）")], head=("", "下線部の訳", "", "理由")) +
 miss("迷ったら「～するために」を入れて訳してみる。自然に意味が通るのが目的の使い方。"))

q4 = qcard(4, "問4", "", "（㋒）no longer needed",
 prob("本文中の空欄（㋒）に入る最も適当なもの。" + ch("① discovered", "② grown", "③ loved", "④ needed")) +
 askline("車やトラックがふつうになった。<b>だから</b>ラクダはもう～されなくなった。") +
 link(4, [("the camels were no longer ( ㋒ )", "ラクダはもはや（㋒）されなかった", "cars and trucks were becoming more common, so", "車やトラックがふつうになってきた、だから")]) +
 bub("運ぶのは車でできる → ラクダは<b>必要とされなく</b>なった → だから砂漠に放された（次の文）。") +
 ans("④　needed") +
 ox([("①", "discovered 発見された", "×", "話に合わない", ""), ("②", "grown 育てられた", "×", "話に合わない", ""),
     ("③", "loved 愛された", "×", "話に合わない", "車がふえたことと関係がない"), ("④", "needed 必要とされた", "○", "○", "車がラクダの代わりになった")], head=("", "選択肢の意味", "", "理由")) +
 miss("so（だから）の前が<b>理由</b>、後ろが<b>結果</b>。両方をつなげて読む。"))

q5 = qcard(5, "問5", "", "並べかえ there are ＋ 名詞 ＋ ～ing（3番目と5番目）",
 prob("下線部㋓の（　）内の語（句）を日本語に合うように並べかえるとき、3番目と5番目にくるもの。<br>「現在オーストラリアにはおよそ100万頭の野生のラクダが生息している。」<br>" + en("there ( 1 about　2 are now　3 in　4 living　5 one million　6 wild camels ) Australia") + ch("① 4－2", "② 4－5", "③ 5－2", "④ 5－4")) +
 askline("「～がいる」＝ there <b>are</b>。「～している〇〇」＝ 名詞 ＋ <b>～ing</b>。") +
 steps([("there のすぐ後は are now（～がいる）", chunks([("there", "", 0), ("are now", "2 今いる", 1)])),
        ("「およそ100万頭の野生のラクダ」", chunks([("about", "1 およそ", 2), ("one million", "5 100万", 2), ("wild camels", "6 野生のラクダ", 2)])),
        ("「生息している」は名詞の後ろ、場所は最後", chunks([("living", "4 生きている", 4), ("in", "3", 4), ("Australia", "", 0)])),
        ("全部並べてから数える：are now(1) about(2) {{one million}}(3) wild camels(4) {{living}}(5) in(6)", None)]) +
 ans("④　5－4", "there are now about one million wild camels living in Australia") +
 miss("about（およそ）は数字の<b>前</b>。living は wild camels の<b>後ろ</b>から説明する。"))

q6 = qcard(6, "問6", "", "（㋔）not many ＝ あまり～ない",
 prob("本文中の空欄（㋔）に入る最も適当なもの。" + ch("① few", "② little", "③ many", "④ much")) +
 askline("did <b>not</b> cause ( ㋔ ) <b>problems</b> ＝ あまり問題を起こさなかった。") +
 tbl(["", "後ろの名詞", "not と使える？"], [["few", "数えられる", "×（それだけで「ほとんどない」）"], ["little", "数えられない", "×（それだけで「ほとんどない」）"], ["many", "数えられる", "○ not many ＝ あまり～ない"], ["much", "数えられない", "△ problems に使えない"]]) +
 ans("③　many") +
 ox([("①", "few", "×", "形が合わない", "not と重ねない（意味が反対になる）"), ("②", "little", "×", "形が合わない", "problems は数えられる名詞"),
     ("③", "many", "○", "○", "not many problems ＝ あまり問題がない"), ("④", "much", "×", "形が合わない", "problems は数えられる名詞")], head=("", "選択肢", "", "理由")) +
 miss("名詞に s がついている（problems）→ 数えられる → many ／ few のどちらか。"))

q7 = qcard(7, "問7", "", "政府が数を管理したい理由",
 prob("オーストラリア政府がラクダの数を制限しようとしている理由。<br>① 食用としてのラクダの肉質を改善しようと考えたため。<br>② ラクダがオーストラリアの環境や家畜に害を与えるのを防止するため。<br>③ ラクダに襲われるコアラやカンガルーを保護するため。<br>④ ラクダの代わりとなる自動車の使用が増えたため。") +
 askline("For these reasons（これらの理由から）の <b>these</b> ＝ すぐ前の2文。") +
 link(7, [("環境や家畜に害を与える", "", "damage trees and plants ／ eat grass that is used for cows and sheep", "木や植物に害をあたえる／牛や羊のための草を食べる")]) +
 ans("②") +
 ox([("①", "肉の質をよくするため", "×", "本文に書いていない", "肉として売る話はあるが「質」の話はない"), ("②", "環境や家畜に害をあたえるのを防ぐ", "○", "○", "trees and plants ／ grass for cows and sheep"),
     ("③", "コアラやカンガルーを守る", "×", "本文に書いていない", "コアラ・カンガルーは第1段落に出るだけ"), ("④", "自動車の使用がふえたため", "×", "時期がちがう", "車がふえたのは1920年代の話（ラクダを放した理由）")]) +
 miss("本文に出てくる言葉（肉・コアラ・車）を使った選択肢でも、<b>理由</b>として書かれているかをたしかめる。"))

D5 = dict(n=5, title="長文読解（説明文：オーストラリアの野生のラクダ）", pt="", head=ASK + W + P, qs=[q1, q2, q3, q4, q5, q6, q7])
