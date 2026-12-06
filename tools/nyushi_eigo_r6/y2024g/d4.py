# -*- coding: utf-8 -*-
from core import *

ASK4 = asklist([
    (1, "your question（あなたの質問）の内容を日本語で", "直前の Mandy の質問 Why did ～?"),
    (2, "〔 to / had / way / another / think of 〕の並べかえ", "had to ～（～しなければならなかった）"),
    (3, "1964年の東京オリンピックでピクトグラムが使われた理由", "needed to communicate with visitors"),
    (4, "本文3と合う文を1つ選ぶ", "before 1964 の文"),
    (5, "this pictogram はどれか（絵を選ぶ）", "Mandy の説明 a door … leave the building"),
    (6, "空欄 A に入る返事", "Have you seen ～? への答え"),
    (7, "後日の会話の（　）に3語以上", "Kento の返事 everyone will be interested"),
])

W4 = words([
    ("presentation", "プレゼンテイション", "発表"), ("pictogram", "ピクトグラム", "ピクトグラム"), ("simple", "スィンプル", "簡素な"),
    ("public place", "パブリック", "公共の場所"), ("athlete", "アスリート", "選手"), ("design", "ディザイン", "デザイン"),
    ("communicate", "コミューニケイト", "伝え合う"), ("visitor", "ヴィズィタァ", "訪問者"), ("think of ～", "スィンク オヴ", "～を考え出す"),
    ("designer", "ディザイナァ", "デザイナー"), ("notice", "ノウティス", "掲示"), ("foreign", "フォーリン", "外国の"),
    ("international standard", "インタナショナル", "国際基準"), ("search", "サーチ", "検索"), ("limited", "リミティッド", "限られた"),
    ("Be careful of ～", "ケアフル", "～に注意"),
])

def S(en, ja, spk):
    return sl(en, ja, spk=spk)

P4 = passage("本文（Kento・Mandy・Jiro の会話）",
 para("本文1：発表のテーマを決める") +
 S("We have a presentation in class next week. / What topic do you want to talk about?", "来週、授業で発表があるね。 / どんなテーマについて話したい？", "Kento") +
 S("Hmm, how about the Olympics? / The next one will be held in Paris this summer. / I hope to be there to watch the games.", "うーん、オリンピックはどう？ / 次はこの夏パリで開かれるよ。 / そこで試合を見られたらいいな。", "Mandy") +
 S("That's nice. / Paris showed the next Olympics' pictograms / to the world.", "いいね。 / パリは次のオリンピックのピクトグラムを発表したよ / 世界に。", "Jiro") +
 S("Sorry. / What are pictograms?", "ごめん。 / ピクトグラムって何？", "Mandy") +
 S("Pictograms are simple pictures / that tell people information. / They are used in many public places, / such as stations.", "ピクトグラムは簡素な絵だよ / 人に情報を伝える。 / 多くの公共の場所で使われているよ、 / 駅のような。", "Jiro") +
 S("Ah, I know. / I have seen pictograms for the Paris Olympics / on the Internet. / They look cool.", "ああ、知ってる。 / パリオリンピックのピクトグラムを見たよ / インターネットで。 / かっこいいよね。", "Kento") +
 S("Some people say / the athletes will feel proud of their sports / when they see those pictograms.", "言う人もいるよ / 選手は自分の競技をほこりに思うだろうって / そのピクトグラムを見たら。", "Kento") +
 S("New ones are made for every Olympics. / The designs are different from city to city.", "オリンピックごとに新しく作られるんだ。 / デザインは都市によってちがうよ。", "Jiro") +
 S("What were the pictograms / in the 2020 Tokyo Olympics like?", "ピクトグラムはどんなだった？ / 2020年の東京オリンピックの。", "Mandy") +
 S("Here they are. / They are different from those in Paris, aren't they?", "これだよ。 / パリのとはちがうよね？", "Jiro") +
 S("Yes, / they are simple.", "うん、 / 簡素だね。", "Kento") +
 S("[[1:Why did Japanese people]] / [[1:make {{simple}} pictograms?]]", "なぜ日本の人々は / 簡素なピクトグラムを作ったの？", "Mandy") +
 S("I don't know why. / I'm going to look for some books and websites / [[1:to answer your question.]]", "わからない。 / 本やウェブサイトをさがしてみるよ / きみの質問に答えるために。", "Kento") +
 para("本文2：次の日（1964年の東京オリンピック）") +
 S("Let me tell you / about the 1964 Tokyo Olympics. / Tokyo is the first city / that used pictograms for the Olympics.", "話させて / 1964年の東京オリンピックについて。 / 東京は最初の都市なんだ / オリンピックでピクトグラムを使った。", "Kento") +
 S("Why were pictograms used / in the 1964 Tokyo Olympics?", "なぜピクトグラムが使われたの？ / 1964年の東京オリンピックで。", "Mandy") +
 S("In the 1964 Tokyo Olympics, / [[3:Japanese people {{needed to communicate}}]] / [[3:with visitors from all over the world,]] / but it was difficult / to support visitors in their languages.", "1964年の東京オリンピックでは、 / 日本の人々は伝え合う必要があったんだ / 世界中からの訪問者と、 / でもむずかしかった / 訪問者をその人の言葉で支えるのは。", "Kento") +
 S("So, / [[2:Tokyo〔 to ／ had ／ way ／ another ／ think of 〕]] / [[2:to communicate with everyone.]] / That was the pictogram.", "だから、 / 東京は別の方法を考え出さなければならなかった / みんなと伝え合うための。 / それがピクトグラムだったんだ。", "Kento") +
 S("I think / many visitors from other countries / could not understand Japanese.", "思うよ / 外国からの多くの訪問者は / 日本語がわからなかったって。", "Jiro") +
 S("Right. / For that reason, / Tokyo decided to tell people important information / through pictograms.", "そう。 / その理由で、 / 東京は大切な情報を伝えることにしたんだ / ピクトグラムで。", "Kento") +
 S("I see. / Then, do you know / who created the pictograms / for the 1964 Tokyo Olympics?", "なるほど。 / じゃあ、知ってる？ / だれがピクトグラムを作ったか / 1964年の東京オリンピックの。", "Mandy") +
 S("Yes, / a group of designers / started creating the pictograms. / Katsumi Masaru, an art critic, / was one of them.", "うん、 / デザイナーのグループが / ピクトグラムを作り始めたんだ。 / 美術評論家の勝見勝さんも / その1人だったよ。", "Kento") +
 S("The designers worked in small groups. / One team was working on sports pictograms. / Another was working on pictograms for public places.", "デザイナーは小さなグループで働いた。 / 1つのチームはスポーツのピクトグラムに取り組んだ。 / 別のチームは公共の場所のピクトグラムに取り組んだ。", "Kento") +
 S("Each group worked hard / based on Mr. Katsumi's idea. / He thought / the pictograms would play an important role / in big events such as the Olympics.", "どのグループも一生けんめい働いた / 勝見さんの考えに基づいて。 / 彼は思っていた / ピクトグラムは重要な役割を果たすだろうと / オリンピックのような大きな行事で。", "Kento") +
 para("本文3：公共の場所のピクトグラム") +
 S("What were the pictograms for public places like?", "公共の場所のピクトグラムはどんなだったの？", "Jiro") +
 S("Here is an example. / Have you ever seen this?", "これが例だよ。 / 見たことある？", "Kento") +
 S("Yes, / it means a restaurant.", "うん、 / レストランという意味だね。", "Mandy") +
 S("That's right. / This was used in Haneda Airport in 1964. / Haneda Airport was an entrance to Japan / for visitors from other countries at that time.", "そのとおり。 / これは1964年に羽田空港で使われたんだ。 / 羽田空港は日本の入口だった / 当時、外国からの訪問者にとって。", "Kento") +
 S("Before that, / there were notices on the wall, / but because most of them were written in Japanese, / it was hard for many foreign visitors / to understand what the notices said.", "それより前は、 / 壁に掲示があった、 / でもほとんどが日本語で書かれていたので、 / 多くの外国人訪問者にはむずかしかった / 掲示に何と書いてあるかわかるのは。", "Kento") +
 S("So, / pictograms were useful / for making the information easier / for foreign visitors to understand.", "だから、 / ピクトグラムは役立ったんだ / 情報をもっとわかりやすくするのに / 外国人訪問者にとって。", "Kento") +
 S("We often see such pictograms / at the airports in Japan now.", "今はそんなピクトグラムをよく見るね / 日本の空港で。", "Jiro") +
 S("There were pictograms in public places / before 1964. / [[4:But {{each country had different pictograms}}.]]", "公共の場所のピクトグラムはあったんだ / 1964年より前にも。 / でも国ごとにちがうピクトグラムだった。", "Kento") +
 S("Mr. Katsumi and other designers / tried to make simpler pictograms / that everyone in the world could understand / when they started getting ready / for the 1964 Tokyo Olympics.", "勝見さんとほかのデザイナーは / もっと簡素なピクトグラムを作ろうとした / 世界中のだれもがわかる / 準備を始めたときに / 1964年の東京オリンピックの。", "Kento") +
 S("Simple pictograms / created by Japanese designers many years ago / are still used around the world.", "簡素なピクトグラムは / 何年も前に日本のデザイナーが作った / 今も世界中で使われているよ。", "Kento") +
 para("本文4：ほかのピクトグラム") +
 S("Now, / many kinds of pictograms are used in public places. / [[5:Have you seen this pictogram?]]", "今では、 / いろいろなピクトグラムが公共の場所で使われているよ。 / このピクトグラムを見たことある？", "Kento") +
 S("Yes, I have seen it in school. / [[5:It shows {{a door}}]] / [[5:that is used to {{leave the building}}]] / [[5:when there is a fire or an earthquake.]]", "うん、学校で見たことがある。 / ドアを示しているね / 建物から出るのに使われる / 火事や地震のときに。", "Mandy") +
 S("That's right. / It was created by Japanese designers / and became an international standard in 1987.", "そのとおり。 / 日本のデザイナーが作って / 1987年に国際基準になったんだ。", "Kento") +
 S("There is another example. / Pictograms are often used on websites. / [[6:Have you seen a magnifying glass icon?]]", "別の例もあるよ。 / ピクトグラムはウェブサイトでもよく使われる。 / 虫眼鏡のアイコンを見たことある？", "Kento") +
 S("[[6:【 A 】]] / [[6:It means \"search.\"]]", "【A】 / 「検索」という意味だよね。", "Jiro") +
 S("Right. / Pictograms are often used / to tell people important information / in a limited space.", "そう。 / ピクトグラムはよく使われる / 大切な情報を伝えるのに / 限られた場所で。", "Kento") +
 S("One more example. / Look, here is a small gift / my friend in Australia gave me. / You see it on the roads.", "もう1つ例があるよ。 / 見て、小さなプレゼントなの / オーストラリアの友達がくれた。 / 道路で見かけるものだよ。", "Mandy") +
 S("Oh, / it means \"Be careful of kangaroos.\" / That's easy.", "ああ、 / 「カンガルーに注意」という意味だね。 / かんたんだ。", "Jiro") +
 S("I would like to share it with our classmates. / Why don't we talk about the history of pictograms / and those found in other countries / for the presentation?", "クラスのみんなに伝えたいな。 / ピクトグラムの歴史について話さない？ / それとほかの国で見られるものについて / 発表で。", "Jiro") +
 S("That's a good idea. / In our presentation, / I would like to tell everyone / that there are many pictograms around us. / Let's make the slides and write a script.", "いい考えだね。 / 発表では、 / みんなに伝えたいな / 身のまわりにたくさんのピクトグラムがあることを。 / スライドを作って台本を書こう。", "Mandy") +
 '<div class="note2">〔注〕Paris パリ／pictogram ピクトグラム／simple 簡素な／public place 公共の場所／art critic 美術評論家／work on ～ ～に取り組む／based on ～ ～に基づいて／play an important role 重要な役割を果たす／notice 掲示／say ～ ～と書いてある／building 建物／international standard 国際基準／magnifying glass icon 虫眼鏡のアイコン／search 検索／space 場所／road 道路／slide スライド／script 台本</div>')

q1 = qcard(4, "問1", "4点", "your question の内容を日本語で書く",
 prob("下線部 <span class='en'>your question</span> のさす質問の具体的な内容を、日本語で書きなさい。") +
 askline("Kento が「<b>きみの質問</b>に答えるために」と言った、その質問は何か。") +
 link(1, [("to answer your question", "きみの質問に答えるために", "Why did Japanese people make simple pictograms?", "なぜ日本の人々は簡素なピクトグラムを作ったのか", "←直前", "下線部", "本文")]) +
 bub("your ＝ Kento が話している相手 Mandy。<b>直前の Mandy の質問</b>（Why did ～?）がそのまま答え。simple＝簡素な。") +
 grp(ans("なぜ日本の人々は簡素なピクトグラムを作ったのか。"),
     touan("この形で書けば4点", "<span class='fill'>なぜ日本の人々は簡素なピクトグラムを作ったのか（という質問）。</span>")) +
 gen([("ピクトグラムとは何か", "なぜ…簡素な…作ったのか", "What are pictograms? は前の質問"), ("なぜピクトグラムを作ったのか", "「簡素な」まで書く", "大事な言葉がぬけると減点")]))

q2 = qcard(4, "問2", "4点", "語句を並べかえる（had to）",
 prob("〔 to / had / way / another / think of 〕内のすべての語句を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>So, Tokyo〔　　　　　　〕to communicate with everyone.</span>") +
 askline("「だから、東京はみんなと伝え合うための<b>別の方法を考え出さなければならなかった</b>」の文にする。") +
 steps([("主語 Tokyo のあとは動詞 → <b>had to</b>（～しなければならなかった）。", chunks([("had to", "① しなければならなかった", 4), ("think of", "② 考え出す", 2), ("another way", "③ 別の方法を", 1), ("to communicate", "伝え合うための", 0)])),
        "to のあとは動詞の元の形 → <b>think of</b>（～を考え出す）。",
        "think of のあとに「何を」→ <b>another way</b>（別の方法）。"]) +
 grp(ans("had to think of another way"),
     touan("この形で書けば4点", "So, Tokyo（ <span class='fill'>had to think of another way</span> ）to communicate with everyone.")) +
 miss("× had another way to think of（「考えるための別の方法を持っていた」になり意味が合わない）"))

q3 = qcard(4, "問3", "4点", "本文2と合う文の続きを選ぶ",
 prob("本文2の内容と合うように、次の英語に続く最も適切なものを、ア～エの中から一つ選びなさい。<br><span class='en'>Pictograms were used in the 1964 Tokyo Olympics because<br>ア it was easy for Japanese people to speak foreign languages.<br>イ Tokyo wanted other countries to learn about Japanese culture.<br>ウ there were many designers who were interested in sports.<br>エ Japanese people needed to communicate with many visitors from other countries.</span>") +
 askline("1964年の東京オリンピックでピクトグラムが使われた<b>理由</b>。") +
 link(3, [("needed to communicate with many visitors from other countries", "外国からの多くの訪問者と伝え合う必要があった", "Japanese people needed to communicate with visitors from all over the world", "世界中からの訪問者と伝え合う必要があった", "＝", "選択肢エ", "本文")]) +
 bub("Mandy の質問 Why were pictograms used …? に Kento が答えた文が根拠。all over the world → other countries の言いかえ。") +
 ans("エ") +
 ox([("ア", "日本人には外国語を話すのがかんたんだった", "×", "逆", "it was difficult to support visitors in their languages"),
     ("イ", "日本の文化を学んでほしかった", "×", "ない", "そうは言っていない"),
     ("ウ", "スポーツに興味のあるデザイナーが多かった", "×", "ない", "そうは言っていない"),
     ("エ", "外国からの多くの訪問者と伝え合う必要があった", "○", "○", "needed to communicate with visitors")]) +
 miss("ア：本文は difficult（むずかしい）。easy とは<b>逆</b>。"))

q4 = qcard(4, "問4", "3点", "本文3と合う文を1つ選ぶ",
 prob("本文3の内容と合うものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア Many visitors from other countries understood the notices at Haneda Airport before 1964.<br>イ Different pictograms for public places were made in each country before 1964.<br>ウ The pictograms Mr. Katsumi created were designed based on the Japanese language.<br>エ Many countries like their own pictograms better than the simple pictograms.</span>") +
 askline("ア〜エに1つずつ ○× をつける。") +
 link(4, [("Different pictograms … were made in each country before 1964", "1964年より前は国ごとにちがうピクトグラム", "There were pictograms … before 1964. But each country had different pictograms.", "1964年より前もあった。でも国ごとにちがった", "＝", "選択肢イ", "本文")]) +
 bub("each country had different pictograms（国ごとにちがうピクトグラムを持っていた）＝ different pictograms were made in each country（国ごとにちがうものが作られた）。") +
 ans("イ") +
 ox([("ア", "1964年より前、訪問者は羽田の掲示を理解した", "×", "逆", "it was hard … to understand what the notices said"),
     ("イ", "1964年より前、国ごとにちがうピクトグラムが作られた", "○", "○", "each country had different pictograms"),
     ("ウ", "勝見さんのピクトグラムは日本語をもとにした", "×", "ない", "世界中のだれもがわかるように作った"),
     ("エ", "多くの国は自分の国のピクトグラムのほうが好き", "×", "ない", "簡素なものが世界中で使われている")]) +
 miss("ア：掲示は日本語だったので<b>わかりにくかった</b>。understood は逆。"))

q5 = qcard(4, "問5", "3点", "this pictogram の絵を選ぶ",
 prob("下線部 this pictogram のさすものとして最も適切なものを、次のア～エの中から一つ選びなさい。" + pic("y24g-picto.png", "120mm")) +
 askline("Kento が見せたピクトグラムは<b>どの絵</b>か。") +
 link(5, [("this pictogram", "このピクトグラム", "It shows a door that is used to leave the building when there is a fire or an earthquake.", "火事や地震のとき建物から出るのに使うドア", "→", "下線部", "Mandy の説明")]) +
 bub("下線部の<b>すぐあとの Mandy の説明</b>が答え。a door（ドア）＋ leave the building（建物から出る）→ <b>非常口</b>の絵。") +
 ans("ア") + pic("y24g-pictoa.png", "110mm") +
 miss("イ（レストラン）は本文3、ウ（検索）とエ（カンガルー）は<b>このあと</b>に出てくる例。"))

q6 = qcard(4, "問6", "3点", "空欄に入る返事を選ぶ",
 prob("空欄 A にあてはまる最も適切なものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア Have you?　イ Who is it?　ウ No, thank you.　エ Of course.</span>") +
 askline("「虫眼鏡のアイコンを<b>見たことある？</b>」への Jiro の返事。") +
 link(6, [("Have you seen a magnifying glass icon?", "虫眼鏡のアイコンを見たことある？", "【 A 】 It means \"search.\"", "【A】 「検索」という意味だよね", "→", "Kento", "Jiro")]) +
 bub("Jiro は続けて「検索という意味だよね」と<b>知っている</b>ことを話す → 「<b>もちろん</b>（見たことあるよ）」＝ Of course.") +
 ans("エ") +
 ox([("ア", "Have you?（そうなの？）", "×", "人", "あいづちの形。質問への答えにならない"), ("イ", "Who is it?（だれ？）", "×", "話", "アイコンは人ではない"),
     ("ウ", "No, thank you.（けっこうです）", "×", "話", "すすめられたときの断り方"), ("エ", "Of course.（もちろん）", "○", "○", "後ろで意味を説明している")]) +
 miss("空欄の<b>後ろの文</b>（It means \"search.\"）も読んでから決める。"))

q7 = qcard(4, "問7", "4点", "会話の（　）に3語以上の英語を書く",
 prob("次は、後日の Kento と Mandy の会話です。自然な会話になるように、（　）に適切な3語以上の英語を書きなさい。<br>"
      "<span class='en'>Kento: The slides you made were very good. The pictogram quiz was also interesting.<br>"
      "Mandy: Thank you. I hope that our（　　　）it.<br>"
      "Kento: I'm sure everyone will be interested.<br>"
      "Mandy: That would be nice. Is there anything else I can do for our presentation?</span>") +
 askline("「クラスのみんなが<b>それを楽しんでくれる</b>といいな」の形にする。") +
 link(7, [("I hope that our（　）it.", "私たちの（　）がそれを～といいな", "I'm sure everyone will be interested.", "きっとみんな興味を持つよ", "←返事", "Mandy", "Kento")]) +
 kata(["I hope that our ___classmates___ ___will enjoy___ it."],
      [("classmates will enjoy（it）", "クラスメートが（それを）楽しむ"), ("classmates will like（it）", "クラスメートが（それを）気に入る")],
      note="our のあとは名詞（だれ）→ 次に動詞。it（スライドやクイズ）が目的語になる動詞を使う。") +
 grp(ans("classmates will enjoy", "classmates will like なども可"),
     touan("この形で書けば4点", "I hope that our（ <span class='fill'>classmates will enjoy</span> ）it.　<span class='wc'>classmates(1) will(2) enjoy(3)＝3語</span>")) +
 gen([("classmates will be interested", "classmates will enjoy", "後ろの it につながらない（interested in it なら可）"), ("classmate will enjoy", "classmates", "クラスのみんな → 複数"), ("our will enjoy", "our classmates will enjoy", "our のあとには名詞")]))

D4 = dict(n=4, title="ピクトグラムについての会話", pt="25点", head=ASK4 + W4 + P4, qs=[q1, q2, q3, q4, q5, q6, q7])
