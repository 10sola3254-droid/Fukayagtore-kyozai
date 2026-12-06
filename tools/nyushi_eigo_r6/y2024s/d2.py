# -*- coding: utf-8 -*-
from core import *

ASK2 = asklist([
    (1, "本文1と合う文を1つ選ぶ", "We have a presentation … What topic do you want ～?"),
    (2, "「別の方法について考えなければなりませんでした」の3語", "had to ＋ think（of another way）"),
    (3, "〔 to / for / making / useful / easier for / the information / foreign visitors 〕の並べかえ", "useful for ～ing ＋ make A easier for 人 to ～"),
    (4, "this pictogram はどれか（絵を選ぶ）", "Mandy の説明 a door … leave the building"),
    (5, "Why is it often difficult to read the text on websites?（英語で答える）", "because of too much information"),
    (6, "本文1〜4と合う文の続き (1)(2)", "選択肢のキーワードを本文でさがす"),
    (7, "後日の会話の（　）に3語以上", "Is there anything ～?（何か～ある？）"),
])

W2 = words([
    ("presentation", "プレゼンテイション", "発表"), ("pictogram", "ピクトグラム", "ピクトグラム"), ("simple", "スィンプル", "簡素な"),
    ("public place", "パブリック", "公共の場所"), ("athlete", "アスリート", "選手"), ("design", "ディザイン", "デザイン"),
    ("communicate", "コミューニケイト", "伝え合う"), ("visitor", "ヴィズィタァ", "訪問者"), ("think of ～", "スィンク オヴ", "～を考え出す"),
    ("designer", "ディザイナァ", "デザイナー"), ("notice", "ノウティス", "掲示"), ("foreign", "フォーリン", "外国の"),
    ("text", "テクスト", "文字（だけのデータ）"), ("search", "サーチ", "検索"), ("limited", "リミティッド", "限られた"),
    ("Be careful of ～", "ケアフル", "～に注意"),
])

def S(en, ja, spk):
    return sl(en, ja, spk=spk)

P2 = passage("本文（Kento・Mandy・Jiro の会話）",
 para("本文1：発表のテーマを決める") +
 S("[[1:We have a presentation in class next week.]] / [[1:What topic do you want to talk about?]]", "来週、授業で発表があるね。 / どんなテーマについて話したい？", "Kento") +
 S("Hmm, how about the Olympics? / The next one will be held in Paris this summer. / I hope to be there to watch the games.", "うーん、オリンピックはどう？ / 次はこの夏パリで開かれるよ。 / そこで試合を見られたらいいな。", "Mandy") +
 S("That's nice. / Paris showed the next Olympics' pictograms / to the world.", "いいね。 / パリは次のオリンピックのピクトグラムを発表したよ / 世界に。", "Jiro") +
 S("Sorry. / What are pictograms?", "ごめん。 / ピクトグラムって何？", "Mandy") +
 S("Pictograms are simple pictures / that tell people information. / They are used in many public places, / such as stations.", "ピクトグラムは簡素な絵だよ / 人に情報を伝える。 / 多くの公共の場所で使われているよ、 / 駅のような。", "Jiro") +
 S("Ah, I know. / I have seen pictograms for the Paris Olympics / on the Internet. / They look cool.", "ああ、知ってる。 / パリオリンピックのピクトグラムを見たよ / インターネットで。 / かっこいいよね。", "Kento") +
 S("Some people say / the athletes will feel proud of their sports / when they see those pictograms.", "言う人もいるよ / 選手は自分の競技をほこりに思うだろうって / そのピクトグラムを見たら。", "Kento") +
 S("[[6:New ones are made for every Olympics.]] / [[6:The designs are different from city to city.]]", "オリンピックごとに新しく作られるんだ。 / デザインは都市によってちがうよ。", "Jiro") +
 S("What were the pictograms / in the 2020 Tokyo Olympics like?", "ピクトグラムはどんなだった？ / 2020年の東京オリンピックの。", "Mandy") +
 S("Here they are. / They are different from those in Paris, aren't they?", "これだよ。 / パリのとはちがうよね？", "Jiro") +
 S("Yes, / they are simple.", "うん、 / 簡素だね。", "Kento") +
 S("Why did Japanese people / make simple pictograms?", "なぜ日本の人々は / 簡素なピクトグラムを作ったの？", "Mandy") +
 S("I don't know why. / I'm going to look for some books and websites / to answer your question.", "わからない。 / 本やウェブサイトをさがしてみるよ / きみの質問に答えるために。", "Kento") +
 para("本文2：次の日（1964年の東京オリンピック）") +
 S("Let me tell you / about the 1964 Tokyo Olympics. / Tokyo is the first city / that used pictograms for the Olympics.", "話させて / 1964年の東京オリンピックについて。 / 東京は最初の都市なんだ / オリンピックでピクトグラムを使った。", "Kento") +
 S("Why were pictograms used / in the 1964 Tokyo Olympics?", "なぜピクトグラムが使われたの？ / 1964年の東京オリンピックで。", "Mandy") +
 S("In the 1964 Tokyo Olympics, / Japanese people needed to communicate / with visitors from all over the world, / but it was difficult / to support visitors in their languages.", "1964年の東京オリンピックでは、 / 日本の人々は伝え合う必要があったんだ / 世界中からの訪問者と、 / でもむずかしかった / 訪問者をその人の言葉で支えるのは。", "Kento") +
 S("[[2:So, / Tokyo（　　　　）of another way]] / [[2:to communicate with everyone.]] / That was the pictogram.", "それで、 / 東京は別の方法について（考えなければなりませんでした） / 全ての人と意思疎通をするための。 / それがピクトグラムだったんだ。", "Kento") +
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
 S("So, / [[3:pictograms were〔 to ／ for ／ making ／ useful ／ easier for ／ the information ／ foreign visitors 〕]] / [[3:understand.]]", "だから、 / ピクトグラムは役立ったんだ、外国人訪問者にとって情報をもっとわかりやすくするのに / （理解する）。", "Kento") +
 S("We often see such pictograms / at the airports in Japan now.", "今はそんなピクトグラムをよく見るね / 日本の空港で。", "Jiro") +
 S("There were pictograms in public places / before 1964. / But each country had different pictograms.", "公共の場所のピクトグラムはあったんだ / 1964年より前にも。 / でも国ごとにちがうピクトグラムだった。", "Kento") +
 S("Mr. Katsumi and other designers / tried to make simpler pictograms / that everyone in the world could understand / when they started getting ready / for the 1964 Tokyo Olympics.", "勝見さんとほかのデザイナーは / もっと簡素なピクトグラムを作ろうとした / 世界中のだれもがわかる / 準備を始めたときに / 1964年の東京オリンピックの。", "Kento") +
 S("[[6:Simple pictograms]] / [[6:created by Japanese designers many years ago]] / [[6:are {{still used around the world}}.]]", "簡素なピクトグラムは / 何年も前に日本のデザイナーが作った / 今も世界中で使われているよ。", "Kento") +
 para("本文4：ほかのピクトグラム") +
 S("Now, / many kinds of pictograms are used in public places. / [[4:Have you seen this pictogram?]]", "今では、 / いろいろなピクトグラムが公共の場所で使われているよ。 / このピクトグラムを見たことある？", "Kento") +
 S("Yes, I have seen it in school. / [[4:It shows {{a door}}]] / [[4:that is used to {{leave the building}}]] / [[4:when there is a fire or an earthquake.]]", "うん、学校で見たことがある。 / ドアを示しているね / 建物から出るのに使われる / 火事や地震のときに。", "Mandy") +
 S("That's right. / It was created by Japanese designers / and became an international standard in 1987.", "そのとおり。 / 日本のデザイナーが作って / 1987年に国際基準になったんだ。", "Kento") +
 S("There is another example. / Have you seen a magnifying glass icon / on websites?", "別の例もあるよ。 / 虫眼鏡のアイコンを見たことある？ / ウェブサイトで。", "Kento") +
 S("Of course. / It means \"search.\"", "もちろん。 / 「検索」という意味だよね。", "Jiro") +
 S("Right. / [[5:It is often difficult to read the text]] / [[5:{{because of too much information}}]] / [[5:in a limited space on websites.]]", "そう。 / 文字を読むのはむずかしいことが多いんだ / 情報が多すぎるせいで / ウェブサイトの限られた場所に。", "Kento") +
 S("That's why pictograms are used on websites / instead of text.", "だからピクトグラムがウェブサイトで使われるんだ / 文字の代わりに。", "Kento") +
 S("One more example. / Look, here is a small gift / my friend in Australia gave me. / You see it on the roads.", "もう1つ例があるよ。 / 見て、小さなプレゼントなの / オーストラリアの友達がくれた。 / 道路で見かけるものだよ。", "Mandy") +
 S("Oh, / it means \"Be careful of kangaroos.\" / That's easy.", "ああ、 / 「カンガルーに注意」という意味だね。 / かんたんだ。", "Jiro") +
 S("I would like to share it with our classmates. / Why don't we talk about the history of pictograms / and those found in other countries / for the presentation?", "クラスのみんなに伝えたいな。 / ピクトグラムの歴史について話さない？ / それとほかの国で見られるものについて / 発表で。", "Jiro") +
 S("That's a good idea. / In our presentation, / I would like to tell everyone / that there are many pictograms around us. / Let's make the slides and write a script.", "いい考えだね。 / 発表では、 / みんなに伝えたいな / 身のまわりにたくさんのピクトグラムがあることを。 / スライドを作って台本を書こう。", "Mandy") +
 '<div class="note2">〔注〕Paris パリ／pictogram ピクトグラム／simple 簡素な／public place 公共の場所／art critic 美術評論家／work on ～ ～に取り組む／based on ～ ～に基づいて／play an important role 重要な役割を果たす／notice 掲示／say ～ ～と書いてある／building 建物／international standard 国際基準／magnifying glass icon 虫眼鏡のアイコン／search 検索／space 場所／road 道路／slide スライド／script 台本</div>')


q1 = qcard(2, "問1", "3点", "本文1と合う文を1つ選ぶ",
 prob("本文1の内容と合うものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア Pictograms were created for the first time in the Paris Olympics.<br>イ The students are going to give a presentation on the topic they choose.<br>ウ Tokyo created pictograms that look like those for the Paris Olympics in 2020.<br>エ The students are going to take part in the pictogram contest for the Olympics.</span>") +
 askline("ア〜エに1つずつ ○× をつける。") +
 link(1, [("give a presentation on the topic they choose", "選んだテーマで発表をする", "We have a presentation in class next week. What topic do you want to talk about?", "来週発表がある。どんなテーマについて話したい？", "＝", "選択肢イ", "本文")]) +
 bub("本文1は、生徒たちが<b>発表のテーマを決めている</b>場面（〈The students are trying to decide the topic …〉）。") +
 ans("イ") +
 ox([("ア", "ピクトグラムはパリ大会で初めて作られた", "×", "ない", "初めて使ったのは1964年の東京（本文2）"),
     ("イ", "自分たちで選んだテーマで発表をする", "○", "○", "We have a presentation … What topic …?"),
     ("ウ", "東京はパリのものに似たピクトグラムを作った", "×", "逆", "They are different from those in Paris"),
     ("エ", "ピクトグラムのコンテストに参加する", "×", "ない", "コンテストの話はない")]) +
 miss("ウ：本文は <b>different from</b>（ちがう）。look like（似ている）は逆。"))

q2 = qcard(2, "問2", "4点", "日本語に合うように3語を書く",
 prob("下線部が「それで、東京は全ての人と意思疎通をするための別の方法について考えなければなりませんでした。」という意味になるように、（　）に適切な3語の英語を書きなさい。<br><span class='en'>So, Tokyo（　　　）of another way to communicate with everyone.</span>") +
 askline("「～について<b>考えなければなりませんでした</b>」を3語で（後ろに of がある）。") +
 steps([("「～しなければならなかった」→ <b>had to</b>（must の過去は had to）。", chunks([("had to", "① しなければならなかった", 4), ("think", "② 考える", 2), ("of another way", "別の方法について", 1)])),
        "to のあとは動詞の元の形 → <b>think</b>。",
        "think of ～（～について考える）の of は、もう後ろにある。"]) +
 grp(ans("had to think"),
     touan("この形で書けば4点", "So, Tokyo（ <span class='fill'>had to think</span> ）of another way to communicate with everyone.　<span class='wc'>had(1) to(2) think(3)＝3語</span>")) +
 gen([("must think", "had to think", "過去のこと → had to。must は2語"), ("had to thought", "had to think", "to のあとは元の形"), ("had to think of", "had to think", "of は後ろにある（4語になる）")]))

q3 = qcard(2, "問3", "4点", "語句を並べかえる（make A easier for 人 to ～）",
 prob("〔 to / for / making / useful / easier for / the information / foreign visitors 〕内のすべての語句を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>So, pictograms were〔　　　　　　〕understand.</span>") +
 askline("「ピクトグラムは、<b>外国人訪問者にとって情報を理解しやすくするのに役立った</b>」の文にする。") +
 steps([("were のあとは形容詞 → <b>useful for</b>（～に役立つ）。for のあとは ing 形 → <b>making</b>。", chunks([("useful for", "① 役立つ", 4), ("making", "② ～にすること", 2), ("the information", "③ 情報を", 1), ("easier for foreign visitors", "④ 外国人にとってより～", 3), ("to understand", "理解し（やすく）", 0)])),
        "make ＋ A ＋ 形容詞（A を～にする）→ making <b>the information easier</b>。",
        "easier for 人 to ～（人が～するのに、より楽な）→ easier for <b>foreign visitors to</b> understand。"]) +
 grp(ans("useful for making the information easier for foreign visitors to"),
     touan("この形で書けば4点", "So, pictograms were（ <span class='fill'>useful for making the information easier for foreign visitors to</span> ）understand.")) +
 miss("× making easier the information（make のすぐあとは「何を」）　× to foreign visitors（easier for のあとが人、そのあと to）"))

q4 = qcard(2, "問4", "3点", "this pictogram の絵を選ぶ",
 prob("下線部 this pictogram のさすものとして最も適切なものを、次のア～エの中から一つ選びなさい。" + pic("y24g-picto.png", "120mm")) +
 askline("Kento が見せたピクトグラムは<b>どの絵</b>か。") +
 link(4, [("this pictogram", "このピクトグラム", "It shows a door that is used to leave the building when there is a fire or an earthquake.", "火事や地震のとき建物から出るのに使うドア", "→", "下線部", "Mandy の説明")]) +
 bub("下線部の<b>すぐあとの Mandy の説明</b>が答え。a door（ドア）＋ leave the building（建物から出る）→ <b>非常口</b>の絵。") +
 ans("ア") + pic("y24g-pictoa.png", "110mm") +
 miss("イ（レストラン）は本文3、ウ（検索）とエ（カンガルー）は<b>このあと</b>に出てくる例。"))

q5 = qcard(2, "問5", "4点", "英語の質問に英語で答える",
 prob("本文4の内容に関する次の質問に、英語で答えなさい。<br><span class='en'>Why is it often difficult to read the text on websites?</span>") +
 askline("ウェブサイトの文字を読むのは<b>なぜ</b>むずかしいことが多いのか。") +
 link(5, [("Why is it often difficult to read the text on websites?", "なぜ文字が読みにくい？", "It is often difficult to read the text because of too much information in a limited space on websites.", "限られた場所に情報が多すぎるせいで読みにくい", "→", "質問", "本文")]) +
 bub("質問とほぼ同じ文が本文にある。<b>because of ～</b>（～のせいで）のあとが理由。because of のあとは名詞なので、答えは <b>Because ＋ 主語 ＋ 動詞</b> の形に直す。") +
 kata(["Because ___there is___ too much information in a limited space."], [("Because there is too much information in a limited space.", "限られた場所に情報が多すぎるからです。")]) +
 grp(ans("Because there is too much information in a limited space."),
     touan("この形で書けば4点", "<span class='fill'>Because there is too much information in a limited space.</span>")) +
 gen([("Because of too much information.", "Because there is too much information …", "文の形（主語＋動詞）で答える"), ("Because there are too much information", "there is", "information は数えられない → is")]))

q6 = qcard(2, "問6", "各3点", "本文1〜4と合う文の続きを選ぶ",
 prob("本文1～4の内容と合うように、次の(1)、(2)の英語に続く最も適切なものを、ア～エの中から一つずつ選びなさい。<br>"
      "<span class='en'>(1) In the students' discussion,<br>ア Mandy showed the pictogram which means \"restaurant.\"<br>イ Kento said that foreign languages helped people find the information they need.<br>ウ Jiro said that pictograms with different designs are made for each Olympics.<br>エ they learned that Japanese designers tried to become an international standard for pictograms.<br>"
      "(2) According to the discussion, Kento explained<br>ア pictograms for the Paris Olympics were created based on those for the 2020 Tokyo Olympics.<br>イ pictograms created by Japanese designers spread around the world after the 1964 Tokyo Olympics.<br>ウ pictograms were created in 1964 for Japanese people who didn't use English.<br>エ pictograms were created to increase the number of words on websites.</span>") +
 askline("(1)(2) それぞれ、ア〜エに1つずつ ○× をつける。<b>だれが</b>言ったかにも注意。") +
 link(6, [("(1)ウ different designs are made for each Olympics", "オリンピックごとにちがうデザインが作られる", "New ones are made for every Olympics. The designs are different from city to city.", "オリンピックごとに新しく作られ、デザインは都市ごとにちがう（Jiro）"),
          ("(2)イ spread around the world after 1964", "1964年のあと世界に広がった", "Simple pictograms created by Japanese designers … are still used around the world.", "日本のデザイナーが作った簡素なピクトグラムは今も世界中で使われている（Kento）")]) +
 bub("(1) every Olympics → each Olympics、different from city to city → different designs の言いかえ。(2) still used around the world ＝ 世界に<b>広がった</b>。") +
 ans("(1) ウ　(2) イ") +
 ox([("(1) ア", "Mandy がレストランのピクトグラムを見せた", "×", "人", "見せたのは Kento"), ("(1) イ", "外国語が情報を見つけるのに役立った", "×", "逆", "役立ったのはピクトグラム"),
     ("(1) ウ", "Jiro は大会ごとにちがうデザインが作られると言った", "○", "○", "New ones are made for every Olympics"), ("(1) エ", "日本のデザイナーが国際基準になろうとした", "×", "ない", "国際基準になったのは非常口のピクトグラム"),
     ("(2) ア", "パリのものは2020年東京をもとにした", "×", "ない", "パリと東京はちがう"), ("(2) イ", "日本のピクトグラムは1964年のあと世界に広がった", "○", "○", "still used around the world"),
     ("(2) ウ", "英語を使わない日本人のために作った", "×", "人", "日本語がわからない外国人のため"), ("(2) エ", "ウェブサイトの文字をふやすために作った", "×", "逆", "文字の代わりに使う（instead of text）")]) +
 miss("(1) ア：レストランの絵で答えたのは Mandy だが、<b>見せたのは Kento</b>。だれの発言かを確かめる。"))

q7 = qcard(2, "問7", "4点", "会話の（　）に3語以上の英語を書く",
 prob("次は、後日の Kento と Mandy の会話です。自然な会話になるように、（　）に適切な3語以上の英語を書きなさい。<br>"
      "<span class='en'>Kento: The slides you made were very good. The pictogram quiz was also interesting.<br>"
      "Mandy: Thank you. I hope that our classmates will enjoy it. Is there（　　　）do for our presentation?<br>"
      "Kento: Well, I'm writing a script. So, can you check my English?<br>"
      "Mandy: Sure. I'm happy to help.</span>") +
 askline("「発表のために、<b>私にできることが何かある？</b>」の形にする。") +
 link(7, [("Is there（　）do for our presentation?", "発表のために（　）する？", "So, can you check my English?", "じゃあ、ぼくの英語を確認してくれる？", "←返事", "Mandy", "Kento")]) +
 kata(["Is there ___anything I can___ do for our presentation?"],
      [("anything I can（do）", "私に（できる）ことが何か"), ("anything else I can（do）", "ほかに私に（できる）ことが何か")],
      note="Is there anything ～?（何か～ある？）。anything のあとに「私ができる」I can を続け、後ろの do につなぐ。") +
 grp(ans("anything I can", "anything else I can なども可"),
     touan("この形で書けば4点", "Is there（ <span class='fill'>anything I can</span> ）do for our presentation?　<span class='wc'>anything(1) I(2) can(3)＝3語</span>")) +
 gen([("anything can I", "anything I can", "文の途中では I can の順"), ("something I can do", "anything I can", "後ろに do がもうある"), ("any I can", "anything I can", "「何か」は anything")]))

D2 = dict(n=2, title="ピクトグラムについての会話", pt="28点", head=ASK2 + W2 + P2, qs=[q1, q2, q3, q4, q5, q6, q7])
