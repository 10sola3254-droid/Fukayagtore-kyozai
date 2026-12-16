# -*- coding: utf-8 -*-
from tk import *

PM = [("水族館", "Tomoko は水族館が好き。去年の夏、大きな灰色の魚と、その頭のまわりを泳ぐ小さな青い魚を見た"),
      ("心配", "小さな魚が食べられないか心配。でも小さな魚は口の中へ<b>泳いで入るのもこわがっていないように見えた</b>（並べかえ）"),
      ("係の人", "「心配いらない。小さな魚は<b>そうじ魚</b>。大きな魚を健康にするので、食べられない」"),
      ("ハゼとエビ", "【①】別の水槽：ハゼとエビがいっしょの穴に住む → インターネットで調べた"),
      ("相利共生", "こういう関係は相利共生【②】。そうじ魚は大きな魚のまわりを泳ぐだけで<b>簡単にえさがとれる</b>"),
      ("ハゼとエビ", "エビは穴掘りが得意だが目が悪い。ハゼは目がよく<b>速く泳げる</b>が遠くへは行けない【③】。危険な動物【A】を見つけて合図 → エビが【B】家に隠れる"),
      ("まとめ", "ちがう種類の動物が<b>助け合っていっしょに生きている</b>ことを知った")]

HEAD = daimon(3, "Tomoko の英文（海の動物の相利共生）", "34点",
    "水族館で、大きな魚の口に平気で入る小さな「そうじ魚」と、いっしょの穴に住むハゼとエビを見た Tomoko が、ちがう種類の動物が助け合う関係（相利共生）について調べた話。",
    [("問1", "語句の並べかえ（look afraid of ～ing）", "3点", 1), ("問2", "空欄 ①〜③ に入る文", "各3点", 2), ("問3", "A・B の動詞の形（～ing・過去分詞）", "各3点", 2),
     ("問4", "this がさす内容を日本語で", "3点", 3), ("問5", "英語の質問に英語で答える", "4点", 2), ("問6", "まとめ文に2語ずつ", "各3点", 1)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問3 問1", "語句を並べかえる（look ＋ ようす）", "3点") +
 mondai("〔 afraid ／ didn't even ／ swimming ／ look ／ into ／ of ／ it 〕を並べかえなさい。<br><span class='en'>Actually,〔　　　　　〕the large fish's mouth.</span>") +
 yaru("「実際、それ（小さな魚）は大きな魚の口に<b>泳いで入るのをこわがっているようにさえ見えなかった</b>」の文にする。") +
 dougu("3つのかたまり", tiles([("it didn't even look", "それは～にさえ見えなかった", 1, "①"), ("afraid of", "～をこわがって", 2, "②"), ("swimming into", "～に泳いで入ること", 4, "③")]) +
  "<p><b>look ＋ ようす</b> ＝ ～に見える。<b>afraid of</b> のあとは <b>～ing</b>。</p>") +
 first("主語 it を先頭に置く。", "主語 → didn't even → look の順。") +
 step(1, "マスに入れる", boxes([("Actually,", "", "fix"), ("it", "それは", "a"), ("didn't even", "～さえしなかった", "a"), ("look", "見える", "a"), ("afraid", "こわがって", "a"), ("of", "", "a"), ("swimming", "泳ぐこと", "a"), ("into", "～の中へ", "a"), ("the large fish's mouth.", "", "fix")])) +
 kotae("it didn't even look afraid of swimming into", ["Actually,〔 <span class='r'>it didn't even look afraid of swimming into</span> 〕the large fish's mouth."]) +
 machi(["look of afraid → look のあとは afraid（ようす）。", "afraid of into swimming → of のあとは swimming、そのあと into。"]))

q2 = (qhead("大問3 問2", "空欄 ①〜③ に入る文を選ぶ", "各3点（9点）") +
 mondai("<span class='en'>ア After watching them, I found another interesting relationship between two sea animals at the aquarium.<br>イ In this relationship, one gets something from the other, but the other gets nothing.<br>"
        "ウ Each of them has both good points and bad points, so they support each other to stay safe.<br>エ Later, another relationship between two fish was found, and this surprised a lot of scientists.<br>"
        "オ In these relationships, one animal always has to follow the stronger one to live in peace.<br>カ In relationships like these, two or more different kinds of animals may give food, safe places, or care to each other.</span>") +
 yaru("それぞれの空欄の<b>前とうしろの話題</b>をつかんで、つなぐ文を選ぶ。") +
 dougu("選択肢の意味", dt(["", "意味"], [["ア", "それらを見たあと、<b>もう1つ</b>の関係を見つけた"], ["イ", "片方だけが得をする"], ["ウ", "<b>長所と短所</b>があるので支え合う"], ["エ", "あとで科学者がおどろいた"], ["オ", "強いほうに従う"], ["カ", "<b>おたがいに</b>えさ・安全な場所・世話をあたえる"]])) +
 first("選択肢を日本語にしてから、空欄の前後を読む。", "イ・エ・オは本文に出てこない内容なので先に消せる。") +
 step(1, "① 新しい話の始まり", pmap(PM, 3) + wg("【 ① 】|There was a yellow fish|in another fish tank.", "|黄色い魚がいた|別の水槽に", "別の水槽に黄色い魚がいた。") + "<p>そうじ魚の話のあと、<b>別の</b>動物の話 → <b>ア</b>（another relationship）。</p>") +
 step(2, "② 相利共生の説明", pmap(PM, 4) + wg("such relationships|are called mutualisms.|【 ② 】|This means|each side benefits", "こうした関係は|相利共生とよばれる||これは意味する|それぞれが利益を得る", "こうした関係は相利共生とよばれる。【②】これは、それぞれが利益を得るということ。") + "<p>「おたがいに」→ <b>カ</b>。</p>") +
 step(3, "③ 得意と苦手のまとめ", pmap(PM, 5) + wg("The shrimp is very good at digging|*but|!doesn't have good eyes.|The goby can see well.|It can swim fast,|*but|!cannot swim very far.|【 ③ 】", "エビは掘るのが得意|でも|目がよくない|ハゼはよく見える|速く泳げる|でも|遠くへは泳げない|", "エビ・ハゼとも、得意なことと苦手なことがある。") + "<p>長所と短所 → 支え合う → <b>ウ</b>。</p>") +
 kotae("① ア　② カ　③ ウ") +
 machi(["② にイ → 相利共生は「どちらも」得をする。片方だけではない。"]))

q3 = (qhead("大問3 問3", "A・B に動詞を選び、形をかえて書く", "各3点（6点）") +
 mondai("空欄 A、B にあてはまる最も適切なものを選び、正しい形にかえて書きなさい。<br><span class='en'>forget　grow　hold　make　sound　stop　send　try</span><br>"
        "<span class='en'>… an animal【 A 】to eat them is coming. ／ … the goby can hide itself in the house【 B 】by the shrimp.</span>") +
 yaru("A・B とも、<b>前の名詞をうしろから説明</b>する形。「～している」か「～された」かを決める。") +
 dougu("名詞をうしろから説明する2つの形", dt(["形", "意味", "例"], [["名詞 ＋ <b>～ing</b>", "～している…", "an animal <b>trying</b> to eat them（食べようとしている動物）"], ["名詞 ＋ <b>過去分詞</b>", "～された…", "the house <b>made</b> by the shrimp（エビに作られた家）"]]) +
  "<p><b>by ～</b>（～によって）があれば過去分詞。</p>") +
 first("A のうしろの <b>to eat</b> と、B のうしろの <b>by</b> に線を引く。", "try to ～（～しようとする）、by（～によって）がヒント。") +
 step(1, "A：食べようとしている動物", wg("an animal|!trying|to eat them|is coming.", "動物が|しようとしている|自分たちを食べることを|来ている", "自分たちを食べようとしている動物が来ている。") + boxes([("an animal", "", "fix"), ("trying", "しようとしている", "a"), ("to eat them", "", "fix")])) +
 step(2, "B：エビによって作られた家", wg("in the house|!made|*by the shrimp", "家の中に|作られた|エビによって", "エビに作られた家の中に。") + boxes([("the house", "", "fix"), ("made", "作られた", "a"), ("by the shrimp", "", "fix")])) +
 kotae("A trying　B made") +
 machi(["A を try / tried → 名詞を説明する「～している」は trying。", "B を make / making → by があるので過去分詞 made。"]))

q4 = (qhead("大問3 問4", "this がさす内容を日本語で書く", "3点") +
 mondai("下線部 <span class='en'>I learned this</span> の this は何をさしていますか。日本語で書きなさい。") +
 yaru("this（これ）は<b>すぐ前の文</b>をさす。その文を日本語にして「～こと。」で終える。") +
 dougu("言葉の意味", dt(["英語", "意味"], [["some different kinds of animals", "いくつかのちがう種類の動物"], ["live together", "いっしょに生きる"], ["by helping each other", "おたがいに助け合って"]])) +
 first("I learned this の<b>1つ前の文</b>に線を引く。", "But（でも）で始まる文。") +
 step(1, "前の文", pmap(PM, 6) + wg("*But|!some different kinds of animals|!live together|!by helping each other.", "でも|いくつかのちがう種類の動物は|いっしょに生きている|おたがいに助け合って", "でも、いくつかのちがう種類の動物は、おたがいに助け合っていっしょに生きている。") +
  wg("I learned|^this", "私は知った|これを", "私はこれを知った。")) +
 kotae("いくつかの異なる種類の動物が、おたがいに助け合って一緒に生きていること。", ["いくつかの異なる種類の動物は、おたがいに助け合うことによって、一緒に生きているということ。"]) +
 machi(["食べる動物と食べられる動物がいること → But の前の話。But のあとをさす。", "「～こと。」で終えない。"]))

q5 = (qhead("大問3 問5", "英語の質問に英語で答える", "4点") +
 mondai("<span class='en'>Why is the relationship with the large fish good for the bluestreak cleaner wrasse?</span>", "大きな魚との関係は、なぜホンソメワケベラ（そうじ魚）にとってよいのですか。") +
 yaru("本文の <b>also good for the cleaner fish</b> の文をさがし、そのあとの理由を Because で答える。") +
 dougu("Why の答え方", dt(["質問", "答え"], [["Why ～?", "<b>Because</b> ～."], ["the cleaner fish（そうじ魚）", "<b>it</b> にかえる"]])) +
 first("本文で <b>good for the cleaner fish</b> に線を引く。", "その次の文に理由（so のあと）がある。") +
 step(1, "so のあと", pmap(PM, 4) +
  wg("This relationship is also good|for the cleaner fish.", "この関係もよい|そうじ魚にとって", "この関係はそうじ魚にとってもよい。") +
  wg("The large fish goes to the cleaner fish|*so|!the cleaner fish can get food easily|!just by swimming around the large fish.", "大きな魚がそうじ魚のところに来る|だから|そうじ魚は簡単にえさがとれる|大きな魚のまわりを泳ぐだけで", "大きな魚が来るので、まわりを泳ぐだけで簡単にえさがとれる。")) +
 kotae("Because it can get food easily just by swimming around the large fish.", ["Because it can get food easily just by swimming around the large fish."]) +
 machi(["Because the large fish is cleaned. → それは大きな魚にとってよいこと。", "it can gets → can のあとは元の形。"]))

q6 = (qhead("大問3 問6", "まとめ文の（1）〜（3）に2語ずつ", "各3点（9点）") +
 mondai("<span class='en'>… It would be dangerous for the small fish to swim near the large fish, but the small fish（ 1 ）because the large fish knew the small fish would help it. … The goby has good eyes. It is a（ 2 ）but isn't able to swim far. It looks around carefully（ 3 ）any dangerous animals. …</span>") +
 yaru("まとめ文は本文の<b>言いかえ</b>。（　）の前後から、入る形（ようす・名詞・目的）を決める。") +
 dougu("入る形", dt(["", "前後", "入る形"], [["(1)", "dangerous（危険）, <b>but</b> the small fish（　）", "危険の反対 → was ＋ ようす"], ["(2)", "It is <b>a</b>（　）", "a のあと → 名詞"], ["(3)", "looks around（　）any dangerous animals", "～するために → to ＋ 元の形"]])) +
 first("(1) の but に線を引く。", "but の前後は反対 → 危険 ↔ 安全。") +
 step(1, "(1) 安全だった", "<p>dangerous（危険）の反対 safe。まとめは過去（knew）→ <b>was safe</b>。</p>" + boxes([("the small fish", "", "fix"), ("was", "", "a"), ("safe", "安全な", "a")])) +
 step(2, "(2) 速く泳ぐもの", wg("It can|!swim fast,|*but|it cannot swim very far.", "できる|速く泳ぐ|でも|遠くへは泳げない", "速く泳げるが、遠くへは泳げない。") + "<p>a のあとは名詞 → swim fast を <b>fast swimmer</b>（速く泳ぐもの）に。</p>" + boxes([("It is a", "", "fix"), ("fast", "速い", "a"), ("swimmer", "泳ぐもの", "a")])) +
 step(3, "(3) 見つけるために", wg("As soon as|the goby|!finds|a dangerous animal", "～するとすぐ|ハゼが|見つける|危険な動物を", "ハゼは危険な動物を見つけるとすぐ…") + boxes([("looks around carefully", "", "fix"), ("to", "～するために", "a"), ("find", "見つける", "a"), ("any dangerous animals.", "", "fix")])) +
 kotae("(1) was safe　(2) fast swimmer　(3) to find") +
 machi(["(1) is safe → まとめ文は過去。", "(2) swim fast → a のあとは名詞。", "(3) find だけ → 2語。目的は to find。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6]
