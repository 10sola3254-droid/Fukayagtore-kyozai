# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "（㋐）looking（　）food ― 食べ物をさがす", "look とセットの語"),
    (2, "下線部㋑ ジャッカルが喜んだ理由", "前後の文（ライオンが去った／全部残った）"),
    (3, "（㋒）トラが来てジャッカルは～になった", "次の文 might eat the whole elephant"),
    (4, "下線部㋓の並べかえ（3番目と5番目）", "日本文「彼らに象を食べさせたくなかった」"),
    (5, "（㋔）some animals（　）would cut …", "前の名詞が<b>動物</b>／後ろに動詞"),
    (6, "下線部㋕ that が表すこと", "同じ文の前半 When I see them coming"),
    (7, "本文と合う英文", "動物ごとについたうそ"),
])

W = words([
    ("jackal", "ジャカル", "ジャッカル"), ("dense", "デンス", "木がしげった"), ("clever", "クレヴァ", "かしこい"),
    ("tough", "タフ", "かたい"), ("skin", "スキン", "皮"), ("guard", "ガード", "守る・見はる"),
    ("fresh", "フレッシュ", "新鮮な"), ("whole", "ホウル", "まるごとの・全部の"), ("hunter", "ハンタァ", "かりをする人"),
    ("poisoned arrow", "ポイズンド アロウ", "毒矢"), ("poison", "ポイズン", "毒"), ("get scared", "スケアド", "こわくなる"),
    ("vulture", "ヴァルチャァ", "ハゲタカ"), ("in order to ～", "オーダァ", "～するために"), ("leopard", "レパァド", "ヒョウ"),
    ("sharp", "シャープ", "するどい"), ("take a bite", "バイト", "ひと口食べる"), ("be about to ～", "アバウト", "まさに～しようとする"),
])

P = passage("本文（かしこいジャッカルと象）",
 para("第1段落：死んだ象を見つける") +
 sl("Once upon a time, / there lived a jackal / in a dense forest.", "むかしむかし / ジャッカルが住んでいた / 木がしげった森に。") +
 sl("He was very clever.", "彼はとてもかしこかった。") +
 sl("One day, / [[1:while he was looking ( ㋐ ) food,]] / he found a dead elephant.", "ある日 / 食べ物を（㋐）いるとき / 死んだ象を見つけた。") +
 sl("He wanted to eat the meat, / but he couldn't cut through the tough skin of the elephant / because his teeth were not strong.", "彼は肉を食べたかった / しかし象のかたい皮を切りさけなかった / 歯が強くなかったので。") +
 sl("So, / he waited for someone to come.", "そこで / だれかが来るのを待った。") +
 para("第2段落：ライオン") +
 sl("After a while, / a lion came.", "しばらくして / ライオンが来た。") +
 sl("The jackal said to him, / \"Please have a taste of the elephant. / I have been guarding it for you.\"", "ジャッカルは言った / 「象を味わってください。 / あなたのために見はっていたのです」") +
 sl("[[2:\"I only eat fresh animals.\" / said the lion / and went on his way.]]", "「わしは新鮮な動物しか食べない」と / ライオンは言い / 行ってしまった。") +
 sl("[[2:<u>The jackal became happy.</u>]]", "ジャッカルは喜んだ。") +
 sl("[[2:He still had the whole body of the elephant.]]", "まだ象がまるごと残っていたからだ。") +
 para("第3段落：トラ") +
 sl("Next, / a tiger came by.", "次に / トラが通りかかった。") +
 sl("[[3:The jackal became ( ㋒ ).]]", "ジャッカルは（㋒）なった。") +
 sl("[[3:He thought / that the tiger might eat the whole elephant.]]", "彼は思った / トラが象を全部食べてしまうかもしれないと。") +
 sl("So, / he said to the tiger, / [[7:\"A hunter has killed this elephant / with a poisoned arrow.]]", "そこで / トラに言った / 「かりうどがこの象を殺したんです / 毒矢で。") +
 sl("[[7:If you eat its meat, / you will die / because of the poison.]]", "その肉を食べたら / あなたは死にますよ / 毒のせいで。") +
 sl("I'm guarding it / to save the lives of others.\"", "私は見はっているんです / ほかのものの命を守るために」") +
 sl("The tiger got scared / and soon ran into the dense forest.", "トラはこわくなって / すぐに森へにげこんだ。") +
 para("第4段落：ハゲタカ") +
 sl("As soon as the tiger went away, / two vultures came.", "トラが去るとすぐ / 2羽のハゲタカが来た。") +
 sl("They sat over the dead body of the elephant.", "彼らは象の死体の上にとまった。") +
 sl("[[4:<u>The jackal ( did ／ eat ／ not ／ the elephant ／ them ／ to ／ want ).</u>]]", "ジャッカルは彼らに象を食べさせたくなかった。") +
 sl("So he said to them, / \"I've hunted this elephant / and have sold its skin to two hunters.", "そこで彼らに言った / 「私がこの象をかって / 皮を2人のかりうどに売ったんだ。") +
 sl("If they ever see you eating the elephant, / they'll kill both of you.\"", "もし彼らが、お前たちが象を食べているのを見たら / 2羽とも殺すだろう」") +
 sl("The vultures became scared / and flew away.", "ハゲタカはこわくなって / 飛んでいった。") +
 sl("But in order to eat the meat, / the jackal still needed [[5:some animals ( ㋔ ) would cut]] / [[5:the tough skin of the elephant.]]", "しかし肉を食べるために / ジャッカルにはまだ動物が必要だった / 象のかたい皮を切ってくれる。") +
 para("第5段落：ヒョウ") +
 sl("At last, / a leopard came by.", "最後に / ヒョウが通りかかった。") +
 sl("The jackal knew / that the leopard had sharp teeth.", "ジャッカルは知っていた / ヒョウがするどい歯を持っていることを。") +
 sl("He could cut through the elephant's skin.", "ヒョウなら象の皮を切りさける。") +
 sl("The jackal said to him, / \"Friend, you seem to be hungry. / Please take a bite of the elephant.", "ジャッカルは言った / 「友よ、おなかがすいているようだね。 / 象をひと口食べなよ。") +
 sl("It has been killed by a lion.", "それはライオンに殺されたんだ。") +
 sl("[[6:He has gone home / to bring his family.]]", "ライオンは家に帰った / 家族を連れてくるために。") +
 sl("[[6:When I see them coming,]] / I'll tell you about [[6:<u>that</u>]] / so you can run away.\"", "彼らが来るのが見えたら / そのことを教えるよ / 君がにげられるように」") +
 para("第6・7段落：ジャッカルのさいごのうそ") +
 sl("The leopard agreed.", "ヒョウは賛成した。") +
 sl("He began to cut open the elephant's skin.", "ヒョウは象の皮を切りはじめた。") +
 sl("As soon as the jackal saw / that the leopard had cut through the elephant's skin / and [[7:was about to eat its meat,]] / he shouted, / \"Here comes the lion!\"", "ジャッカルは見るとすぐ / ヒョウが象の皮を切りさき / まさに肉を食べようとしているのを / さけんだ / 「ライオンが来たぞ！」") +
 sl("[[7:The leopard quickly ran into the forest.]]", "ヒョウはすぐに森へにげこんだ。") +
 sl("The jackal happily enjoyed the meat of the elephant / for many days.", "ジャッカルは喜んで象の肉を楽しんだ / 何日も。") +
 note("〔注〕dense 密集した／vulture ハゲタカ／leopard ヒョウ"))

q1 = qcard(1, "問1", "", "look for ～（～をさがす）",
 prob("本文中の空欄（㋐）に入る最も適当なもの。" + ch("① after", "② at", "③ for", "④ over")) +
 askline("食べ物を「<b>さがしている</b>」とき。look とセットの語。") +
 tbl(["形", "意味"], [[">look for ～", "～をさがす"], ["look after ～", "～の世話をする"], ["look at ～", "～を見る"], ["look over ～", "～にざっと目を通す"]]) +
 ans("③　for") +
 ox([("①", "look after 世話をする", "×", "意味が合わない", "食べ物の世話はしない"), ("②", "look at 見る", "×", "意味が合わない", "まだ見つけていない"),
     ("③", "look for さがす", "○", "○", "このあと象を見つけた（found）"), ("④", "look over 目を通す", "×", "意味が合わない", "")], head=("", "選択肢の意味", "", "理由")) +
 miss("あとの文「象を<b>見つけた</b>（found）」から、その前は「さがしていた」とわかる。"))

q2 = qcard(2, "問2", "", "喜んだ理由は前後の文",
 prob("下線部㋑の理由。" + ch("① ライオンが象を食べずに去ったから", "② ライオンが象の一部分しか食べなかったから", "③ ライオンに襲われずに済んだから", "④ ライオンが手伝ってくれたから")) +
 askline("ジャッカルが<b>喜んだ</b>理由。下線部の前の文と後ろの文を見る。") +
 link(2, [("喜んだ理由", "なぜ？", "said the lion and went on his way ／ He still had the whole body of the elephant.", "ライオンは行ってしまった／まだ象がまるごと残っていた")]) +
 ans("①") +
 ox([("①", "ライオンが食べずに去った", "○", "○", "went on his way ＋ the whole body"), ("②", "一部分しか食べなかった", "×", "本文と逆", "whole（まるごと）残っている"),
     ("③", "おそわれずに済んだ", "×", "本文にない", "おそわれそうになった話はない"), ("④", "ライオンが手伝ってくれた", "×", "本文と逆", "ライオンは何もせず去った")]) +
 miss("理由は下線部の<b>後ろ</b>にあることも多い。He still had the whole body ＝ まだ全部ある。"))

q3 = qcard(3, "問3", "", "（㋒）トラを見て心配になった",
 prob("本文中の空欄（㋒）に入る最も適当なもの。" + ch("① angry", "② excited", "③ happy", "④ worried")) +
 askline("トラが来たとき、ジャッカルはどんな気持ちになったか。<b>次の文</b>が理由。") +
 link(3, [("The jackal became ( ㋒ ).", "ジャッカルは（㋒）なった", "the tiger might eat the whole elephant", "トラが象を全部食べてしまうかもしれない")]) +
 bub("「全部食べられてしまう<b>かもしれない</b>」と思った → <b>心配</b>になった。") +
 ans("④　worried") +
 ox([("①", "angry おこった", "×", "話に合わない", "まだ何もされていない"), ("②", "excited わくわくした", "×", "逆", ""),
     ("③", "happy 喜んだ", "×", "逆", "ライオンのときとは反対"), ("④", "worried 心配した", "○", "○", "might eat the whole elephant")], head=("", "選択肢の意味", "", "理由")) +
 miss("直前のライオンの場面の happy につられない。トラは「食べるかもしれない」相手。"))

q4 = qcard(4, "問4", "", "並べかえ want ＋ 人 ＋ to ～（3番目と5番目）",
 prob("下線部㋓の（　）内の語（句）を日本語に合うように並べかえるとき、3番目と5番目にくるもの。<br>「ジャッカルは彼らに象を食べさせたくなかった。」<br>" + en("The jackal ( 1 did　2 eat　3 not　4 the elephant　5 them　6 to　7 want ).") + ch("① 2－4", "② 2－7", "③ 7－4", "④ 7－6")) +
 askline("「彼らに～してほしい」＝ <b>want ＋ 人 ＋ to ～</b> を、過去の否定文（did not）にする。") +
 steps([("「～してほしくなかった」＝ did not want", chunks([("did", "1", 2), ("not", "3", 2), ("want", "7 ほしい", 2)])),
        ("want ＋ <b>人</b>（them）＋ <b>to</b> ～（eat the elephant）", chunks([("them", "5 彼らに", 1), ("to", "6", 4), ("eat", "2 食べる", 4), ("the elephant", "4 象を", 0)])),
        ("全部並べてから数える：did(1) not(2) {{want}}(3) them(4) {{to}}(5) eat(6) the elephant(7)", None)]) +
 ans("④　7－6", "The jackal did not want them to eat the elephant.") +
 miss("「食べさせる」を make にしない。語群に want と to があるので「食べて<b>ほしい</b>」の形にする。"))

q5 = qcard(5, "問5", "", "（㋔）もの・動物 ＋ which ＋ 動詞",
 prob("本文中の空欄（㋔）に入る最も適当なもの。" + ch("① what", "② which", "③ whom", "④ whose")) +
 askline("some animals（<b>動物</b>）を、後ろの would cut … で説明するつなぎの語。") +
 chunks([("some animals", "動物（人ではない）", 1), ("which", "それが", 4), ("would cut the tough skin", "かたい皮を切ってくれる", 2)]) +
 ans("②　which") +
 ox([("①", "what", "×", "形が合わない", "前に名詞があるときは使わない"), ("②", "which（もの・動物）", "○", "○", "animals ＋ which ＋ 動詞"),
     ("③", "whom（人を）", "×", "人ではない", "動物には使わない"), ("④", "whose（だれの）", "×", "形が合わない", "後ろに名詞が必要")], head=("", "選択肢", "", "理由")) +
 miss("動物は「人」ではないので which（that）。後ろがすぐ動詞（would cut）なら主語の役目。"))

q6 = qcard(6, "問6", "", "that が表すこと",
 prob("下線部㋕ that が表している内容。" + ch("① ジャッカルと交代すること", "② 象の肉を食べてよいこと", "③ ヒョウが鋭い牙を持っていること", "④ ライオンが家族を連れて戻ってくること")) +
 askline("「彼らが来るのが見えたら、<b>そのこと</b>を教える。君がにげられるように」の「そのこと」。") +
 link(6, [("I'll tell you about that so you can run away", "にげられるようにそのことを教える", "He has gone home to bring his family. ／ When I see them coming", "ライオンは家族を連れてくるため家に帰った／彼らが来るのが見えたら")]) +
 bub("ヒョウが<b>にげる</b>必要があること ＝ ライオンが家族を連れて<b>もどってくる</b>こと。") +
 ans("④") +
 ox([("①", "ジャッカルと交代すること", "×", "本文にない", ""), ("②", "象の肉を食べてよいこと", "×", "話に合わない", "にげる理由にならない"),
     ("③", "ヒョウが鋭い牙を持っていること", "×", "話に合わない", "ジャッカルが知っていたこと"), ("④", "ライオンが家族を連れてもどってくること", "○", "○", "bring his family ／ see them coming")]) +
 miss("so you can run away（にげられるように）がヒント。にげる理由になるものを選ぶ。"))

q7 = qcard(7, "問7", "", "本文と合う英文",
 prob("本文の内容と一致するもの。" + chl("① The jackal found that the elephant was killed by the lion.", "② The jackal told the tiger that the elephant's body had poison in it.", "③ The vultures were hunted by the hunter.", "④ The leopard was able to eat all of the elephant.")) +
 askline("ジャッカルが<b>どの動物に何を言ったか</b>を整理してくらべる。") +
 tbl(["相手", "ジャッカルのうそ"], [["ライオン", "あなたのために見はっていた"], [">トラ", "かりうどの<b>毒矢</b>で殺された。食べたら死ぬ"], ["ハゲタカ", "かりうどに皮を売った。見つかったら殺される"], ["ヒョウ", "ライオンが殺した。家族を連れてくる"]]) +
 ans("②") +
 ox([("①", "象はライオンに殺されたと気づいた", "×", "本文と逆", "ライオンに殺されたはヒョウへの<b>うそ</b>"),
     ("②", "トラに、象の体には毒があると話した", "○", "○", "with a poisoned arrow ／ because of the poison"),
     ("③", "ハゲタカはかりうどにかられた", "×", "本文にない", "おどされて飛んでいっただけ"),
     ("④", "ヒョウは象を全部食べられた", "×", "本文と逆", "食べようとした時ににげた（was about to eat）")]) +
 miss("物語のうそ（ジャッカルの言葉）と、本当に起きたことを分けて読む。"))

D4 = dict(n=4, title="長文読解（物語：かしこいジャッカル）", pt="", head=ASK + W + INTROL + P, qs=[q1, q2, q3, q4, q5, q6, q7])
