# -*- coding: utf-8 -*-
from core import *

ASK3 = asklist([
    (1, "空欄 ①〜③ に入る文をア〜カから選ぶ", "空欄の前後の文とつながるか"),
    (2, "〔 to / and / you / home / take / them / want 〕の並べかえ", "want 人 to ～（人に～してほしい）"),
    (3, "空欄 A・B に入る語を選び、正しい形にかえる", "主語 protecting forests ／ by のあと"),
    (4, "What did some countries and areas do to increase forests after 2021?", "Some countries and areas began efforts …"),
    (5, "Wood from thinning is so small that it cannot（　）to make a large product. の2語", "is not used（使われない）"),
    (6, "本文と合う文をすべて選ぶ", "1つずつ ○× をつける"),
])

W3 = words([
    ("disposable chopsticks", "ディスポウザブル", "割り箸"), ("wood", "ウッド", "木材"), ("forest", "フォーレスト", "森林"),
    ("artificial forest", "アーティフィシャル", "人工林"), ("plant", "プラント", "植える"), ("reduce", "リデュース", "減らす"),
    ("thinning", "スィニング", "間伐（間引き）"), ("sunlight", "サンライト", "日光"), ("furniture", "ファーニチャァ", "家具"),
    ("waste", "ウェイスト", "むだ"), ("wrap", "ラップ", "包む"), ("import", "インポート", "輸入"),
    ("self-sufficiency rate", "セルフサフィシェンスィ", "自給率"), ("decrease", "ディクリース", "減る"), ("effort", "エファト", "努力"),
    ("protect", "プロテクト", "守る"), ("support", "サポート", "支える"), ("fail to ～", "フェイル", "～できない"),
])

P3 = passage("本文（Ryuji が書いた英文：割り箸と森林）",
 para("第1段落：割り箸を調べたきっかけ") +
 sl("Japanese restaurants often have disposable chopsticks.", "日本のレストランにはよく割り箸があります。") +
 sl("While I was eating at a restaurant last week, / I wondered / how disposable chopsticks were made / and where they came from.", "先週レストランで食べているとき、 / 疑問に思いました / 割り箸はどのように作られ、 / どこから来たのか。") +
 sl("So, I did research on them / in books and on the internet.", "だから、それらについて調べました / 本やインターネットで。") +
 sl("By researching how disposable chopsticks are made, / I learned many things.", "割り箸の作り方を調べて、 / たくさんのことを学びました。") +
 sl("For example, / where the wood used to make them comes from / and how the trees grow in the forests.", "たとえば、 / それらを作るのに使う木材がどこから来るのか、 / 木が森でどのように育つのか。") +
 para("第2段落：人工林と間伐") +
 sl("There are two types of disposable chopsticks used in Japan, / those made in Japan / and those made overseas.", "日本で使われる割り箸には2種類あります、 / 日本で作られたものと / 海外で作られたものです。") +
 sl("My research was about disposable chopsticks / made in Japan.", "私の調べたのは割り箸についてです / 日本で作られた。") +
 sl("[[1:To explain how disposable chopsticks are made in Japan,]] / [[1:you need to know【 ① 】]]", "日本で割り箸がどう作られるかを説明するには、 / 【①】を知る必要があります。") +
 sl("[[1:The trees used to make houses and furniture / are grown in artificial forests]] / because they need to be as straight as possible.", "家や家具を作るのに使う木は / 人工林で育てられます / できるだけまっすぐである必要があるので。") +
 sl("In artificial forests, / young trees are planted at narrow intervals, / and the number of trees is reduced / as they grow.", "人工林では、 / 若い木がせまい間隔で植えられ、 / 木の数は減らされます / 育つにつれて。") +
 sl("This way of reducing the number of trees / is called thinning.", "木の数を減らすこの方法は / 間伐と呼ばれます。") +
 sl("You may think / that it is wasteful to thin them / after taking the time to plant and grow young trees.", "思うかもしれません / 間引くのはむだだと / 時間をかけて若い木を植えて育てたあとで。") +
 sl("However, / without thinning, / [[1:the forests become too dense,]] / [[1:and grass cannot grow because【 ② 】]]", "しかし、 / 間伐しないと、 / 森は密集しすぎて、 / 【②】ので草が育ちません。") +
 sl("[[6:Without grass, / good land for growing trees]] / [[6:is easily washed away by rain,]] / and the land becomes barren.", "草がないと、 / 木を育てるのによい土地が / 雨で簡単に流され、 / 土地は不毛になります。") +
 para("第3段落：割り箸は小さな木材から") +
 sl("After the trees are cut, / only the center part is used / to make houses, furniture, and other products.", "木が切られたあと、 / 中心の部分だけが使われます / 家や家具やほかの製品を作るのに。") +
 sl("The other parts of the trees / are not used.", "木のほかの部分は / 使われません。") +
 sl("[[5:Wood from thinning {{is not used}} to make large products]] / [[5:because it is too small.]]", "間伐材は大きな製品を作るのに使われません / 小さすぎるので。") +
 sl("[[1:Japanese disposable chopsticks are made]] / [[6:{{from these small pieces}},]] / so they have both economic and environmental value.", "日本の割り箸は作られます / これらの小さな木材から、 / だから経済的にも環境的にも価値があります。") +
 sl("[[1:We can say that【 ③ 】]]", "【③】と言えます。") +
 para("第4段落：高級な割り箸") +
 sl("These days, / expensive Japanese disposable chopsticks / made from thinned wood / have become popular.", "最近、 / 高級な日本の割り箸が / 間伐材から作られた / 人気になっています。") +
 sl("You don't need to break these chopsticks / because they are already divided.", "この箸は割る必要がありません / もう分かれているので。") +
 sl("They are wrapped in beautiful paper. / Some products also have a special design / for the wrapping paper.", "美しい紙で包まれています。 / 特別なデザインの製品もあります / 包み紙に。") +
 sl("These expensive Japanese disposable chopsticks / are not for one-time use at a restaurant.", "これらの高級な割り箸は / レストランで1回使うためのものではありません。") +
 sl("[[2:The makers〔 to ／ and ／ you ／ home ／ take ／ them ／ want 〕]] / [[2:use them there, too.]]", "作る人は、あなたにそれを家に持ち帰って / そこでも使ってほしいと思っています。") +
 sl("They are seen as small presents / [[6:by tourists from other countries.]]", "それらは小さなおみやげと見られています / 外国からの観光客に。") +
 sl("No one would call such chopsticks / \"disposable chopsticks.\"", "だれもそのような箸を呼ばないでしょう / 「使い捨ての箸」とは。") +
 para("第5段落：日本の人工林の問題") +
 sl("After all this research, / I thought / that Japan's artificial forests were kept in good condition / by thinning and the use of the thinned wood.", "これらを調べて、 / 私は思いました / 日本の人工林はよい状態に保たれていると / 間伐と間伐材の利用で。") +
 sl("But in fact, / they are not kept in good condition.", "でも実際は、 / よい状態に保たれていません。") +
 sl("Imports of cheap wood from other countries / began to increase around 1960, / and Japan's self-sufficiency rate for wood / fell below 50% in 1969.", "外国からの安い木材の輸入が / 1960年ごろに増え始め、 / 日本の木材自給率は / 1969年に50%を下回りました。") +
 sl("The rate was about 40% in 2022.", "その率は2022年に約40%でした。") +
 sl("As a result, / the number of people working in forests has decreased, / and the number of artificial forests / that cannot be thinned or taken care of / has increased.", "その結果、 / 森で働く人の数は減り、 / 人工林の数は / 間伐や手入れができない / 増えました。") +
 sl("So, / the national government and local governments / are making plans.", "そこで、 / 国や地方の政府は / 計画を立てています。") +
 sl("[[6:For example, / they are trying to have more young people]] / [[6:who work in forests.]] / They are also building roads / for carrying wood.", "たとえば、 / 若い人をもっと増やそうとしています / 森で働く。 / また道路も作っています / 木材を運ぶための。") +
 para("第6段落：世界の森林") +
 sl("What about forests in other countries?", "ほかの国の森林はどうでしょうか。") +
 sl("Forests are decreasing around the world / because people cut down trees to create farmland, / and also because of acid rain or forest fires.", "森林は世界中で減っています / 人々が農地を作るために木を切るので、 / また酸性雨や森林火災のせいで。") +
 sl("An effort to stop decreasing forest area / was made at an international meeting / in 2021.", "森林面積の減少を止める努力が / 国際会議でなされました / 2021年に。") +
 sl("[[4:Some countries and areas began efforts]] / [[4:to increase forests]] / [[4:by {{starting to plant trees}}.]]", "いくつかの国や地域は努力を始めました / 森林を増やすための / 木を植え始めることで。") +
 sl("Now, they realize / [[3:that protecting forests【 A 】also important]] / for coping with climate change.", "今、彼らは気づいています / 森林を守ることも大切だと / 気候変動に対処するために。") +
 sl("Some national leaders say / that they will take greater action / to protect forests.", "～と言う国の指導者もいます / もっと大きな行動をとると / 森林を守るために。") +
 para("第7段落：まとめ") +
 sl("Through researching disposable chopsticks, / I found / that wood is effectively used in Japan.", "割り箸を調べて、 / わかりました / 日本では木材が有効に使われていると。") +
 sl("I have learned / not only about Japan's forests / but also about forests around the world.", "学びました / 日本の森林だけでなく / 世界の森林についても。") +
 sl("I have also learned / that an international effort was made / to protect forests.", "また学びました / 国際的な努力がなされたことも / 森林を守るために。") +
 sl("In the past, / some leaders made similar efforts, / and people thought / the decreasing of forests would stop.", "過去に、 / 同じような努力をした指導者もいて、 / 人々は思いました / 森林の減少は止まるだろうと。") +
 sl("[[6:However, / some of them failed]] / [[6:to achieve their goals of protecting forests.]]", "しかし、 / 失敗した人もいました / 森林を守る目標を達成するのに。") +
 sl("[[6:I thought / that not only the national governments,]] / [[6:but also companies and individuals]] / [[6:should understand this problem and take action.]]", "私は思いました / 国の政府だけでなく、 / 会社や個人も / この問題を理解して行動するべきだと。") +
 sl("[[3:I would like to start by【 B 】]] / [[3:efforts to protect forests.]]", "私は【B】ことから始めたいです / 森林を守る努力を。") +
 '<div class="note2">〔注〕disposable chopsticks 割り箸／furniture 家具／as straight as possible できるだけまっすぐな／interval 間隔／as ～ ～するにつれて／thin ～ ～を間引く／wasteful むだな／dense 密集した／barren 不毛の／value 価値／import 輸入／self-sufficiency rate 自給率／decrease 減少する／farmland 農地／acid rain 酸性雨／cope with climate change 気候変動に対処する／effectively 有効に／achieve ～ ～を達成する／individual 個人</div>')

q1 = qcard(3, "問1", "各3点", "空欄に入る文を選ぶ",
 prob("空欄 ①～③ にあてはまる最も適切な文を、次のア～カの中から一つずつ選びなさい。なお、同じ記号を2度以上使うことはありません。<br>"
      "<span class='en'>ア it is used to protect forests around the world.<br>イ wood is used without waste to make Japanese disposable chopsticks.<br>ウ sunlight cannot reach it.<br>エ we are growing trees by using chopsticks.<br>オ we need to create a better environment for people who work for forests.<br>カ how to grow trees for wood products.</span>") +
 askline("①〜③ の<b>前と後ろの文</b>につながる文はどれか。") +
 link(1, [("① you need to know【 ① 】", "【①】を知る必要がある", "The trees used to make houses … are grown in artificial forests", "家や家具の木は人工林で育てられる（育て方の説明）", "→後ろ", "空欄", "本文"),
          ("② grass cannot grow because【 ② 】", "【②】ので草が育たない", "the forests become too dense", "森が密集しすぎる", "←前", "空欄", "本文"),
          ("③ We can say that【 ③ 】", "【③】と言える", "made from these small pieces（使われない小さな木材から）", "小さな木材から作る → むだがない", "←前", "空欄", "本文")]) +
 bub("①：後ろで<b>木の育て方</b>（人工林・間伐）を説明 → カ。<br>②：森が密集しすぎ → <b>日光がとどかない</b> → ウ（it＝grass）。<br>③：使われない小さな木材で割り箸を作る → <b>むだなく使われる</b> → イ。") +
 ans("① カ　② ウ　③ イ") +
 ox([("ア", "世界中の森を守るのに使われる", "×", "ない", "割り箸が世界の森を守るとは書いていない"), ("イ", "木材がむだなく割り箸に使われる", "○", "○", "③：made from these small pieces"),
     ("ウ", "日光がとどかない", "○", "○", "②：too dense → 日光がとどかない"), ("エ", "箸を使って木を育てている", "×", "逆", "木を使って箸を作る"),
     ("オ", "森で働く人によい環境が必要", "×", "話", "使う場所がない（第5段落の話）"), ("カ", "木材製品のための木の育て方", "○", "○", "①：後ろが育て方の説明")]) +
 miss("③で ア（森を守る）にしない。前の文は「<b>小さな木材から作る</b>」→ むだがない、の話。"))

q2 = qcard(3, "問2", "4点", "語を並べかえる（want 人 to ～）",
 prob("〔 to / and / you / home / take / them / want 〕内のすべての語を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>The makers〔　　　　　　〕use them there, too.</span>") +
 askline("「作る人は、<b>あなたにそれを家に持ち帰って</b>そこでも使って<b>ほしい</b>と思っている」の文にする。") +
 steps([("主語 The makers のあとは動詞 → <b>want you to ～</b>（あなたに～してほしい）。", chunks([("want", "① ほしい", 4), ("you", "② あなたに", 1), ("to take them home", "③ それを家に持ち帰って", 2), ("and", "④ そして", 0), ("use them there", "そこで使って", 3)])),
        "to のあとは動詞 take ＋ them（それを）＋ home（家に）。",
        "最後に and → 後ろの use them there とつなぐ。"]) +
 grp(ans("want you to take them home and"),
     touan("この形で書けば4点", "The makers（ <span class='fill'>want you to take them home and</span> ）use them there, too.")) +
 miss("× want to take you …（「あなたを連れて行きたい」になる）　× take home them（them は home の前）"))

q3 = qcard(3, "問3", "各3点", "空欄に入る語を選び、正しい形にかえる",
 prob("空欄 A、B にあてはまる最も適切なものを、次の中から一つずつ選び、必要に応じて、それぞれ正しい形にかえて書きなさい。<br><span class='en'>be　break　cut　go　hold　sit　support　watch</span>") +
 askline("A・B に入る語は<b>どれか</b>、そして<b>どの形</b>にするか。") +
 link(3, [("protecting forests【 A 】also important", "森林を守ることは大切【 】", "be → 主語 protecting forests（～すること）は1つ", "動名詞の主語は単数 → is"),
          ("start by【 B 】efforts to protect forests", "森を守る努力を【 】ことから始める", "support（支える）", "by のあとは ing 形 → supporting")]) +
 bub("A：「森林を守ること<b>は</b>大切<b>だ</b>」→ be 動詞。主語 protecting forests は「～すること」で<b>1つ</b>、今のこと → <b>is</b>。<br>B：「森を守る努力を<b>支える</b>」→ support。前置詞 <b>by のあとは ing 形</b> → supporting。") +
 grp(ans("A is　B supporting"),
     touan("この形で書けば各3点", "protecting forests（ <span class='fill'>is</span> ）also important ／ I would like to start by（ <span class='fill'>supporting</span> ）efforts to protect forests.")) +
 gen([("A are", "is", "forests につられない。主語は protecting（～すること）"), ("B support", "supporting", "by のあとは ing 形"), ("B watching", "supporting", "「努力を見る」では意味が合わない")]))

q4 = qcard(3, "問4", "4点", "英語の質問に英語で答える",
 prob("本文の内容に関する次の質問に、英語で答えなさい。<br><span class='en'>What did some countries and areas do to increase forests after 2021?</span>") +
 askline("2021年のあと、いくつかの国や地域は森林を増やすために<b>何をした</b>か。") +
 link(4, [("What did some countries and areas do to increase forests?", "森林を増やすために何をした？", "Some countries and areas began efforts to increase forests by starting to plant trees.", "木を植え始めることで、森林を増やす努力を始めた", "→", "質問", "本文")]) +
 bub("質問と同じ語 some countries and areas ／ increase forests を本文でさがす。<b>by ～</b>（～することで）のあとが「したこと」→ starting to plant trees。") +
 kata(["They ___過去形___ ～ ."], [("They started to plant trees.", "彼らは木を植え始めました。"), ("They began planting trees.", "彼らは木を植え始めました。")]) +
 grp(ans("They started to plant trees."),
     touan("この形で書けば4点", "<span class='fill'>They started to plant trees.</span>")) +
 gen([("By starting to plant trees.", "They started to plant trees.", "「何をしたか」には主語＋動詞の文で"), ("They start to plant trees.", "started", "did の質問 → 過去形"), ("They made an effort.", "plant trees まで", "何をしたかが伝わらない")]))

q5 = qcard(3, "問5", "3点", "本文に合うように2語を書く（受け身）",
 prob("本文の内容に合うように、次の英文の（　）にあてはまる適切な英語を、2語で書きなさい。<br><span class='en'>Wood from thinning is so small that it cannot（　　　）to make a large product.</span>") +
 askline("「間伐材は小さすぎて、大きな製品を作るのに<b>使われることができない</b>」の「使われる」を2語で。") +
 link(5, [("it cannot（　）to make a large product", "大きな製品を作るのに（　）できない", "Wood from thinning is not used to make large products", "間伐材は大きな製品を作るのに使われない")]) +
 bub("本文の is not used（使われない）を、<b>cannot ＋（　）</b>の形に言いかえる。cannot のあとは元の形 → be、「使われる」は過去分詞 used → <b>be used</b>。") +
 grp(ans("be used"),
     touan("この形で書けば3点", "it cannot（ <span class='fill'>be used</span> ）to make a large product.")) +
 miss("× is used（cannot のあとは元の形 be）　× use（木材は「使われる」側）"))

q6 = qcard(3, "問6", "4点", "本文と合う文をすべて選ぶ",
 prob("本文の内容と合うものを、次のア～カの中からすべて選びなさい。<br>"
      "<span class='en'>ア Disposable chopsticks made in Japan are made from small wood pieces.<br>イ The national government is trying to increase the number of young workers to build roads.<br>ウ Ryuji thought that individual action is enough to solve forest problems.<br>エ Good land for growing trees doesn't need grass.<br>オ International efforts are not always successful in protecting forests.<br>カ Japanese people often buy disposable chopsticks made in other countries to give to friends as a present.</span>") +
 askline("ア〜カに1つずつ ○× をつけ、○を<b>全部</b>書く。") +
 link(6, [("ア made from small wood pieces", "小さな木材から作られる", "Japanese disposable chopsticks are made from these small pieces", "日本の割り箸はこれらの小さな木材から作られる"),
          ("オ not always successful", "いつも成功するとはかぎらない", "some of them failed to achieve their goals", "目標を達成できなかった人もいた")]) +
 bub("「すべて選ぶ」は、○の数が決まっていない。<b>6つ全部</b>に ○× をつけてから答える。not always ＝「いつも～とはかぎらない」。") +
 ans("ア、オ") +
 ox([("ア", "日本製の割り箸は小さな木材から作られる", "○", "○", "made from these small pieces"),
     ("イ", "道路を作る若い働き手を増やそうとしている", "×", "一部", "若い人は「森で働く」人。道路は別の取り組み"),
     ("ウ", "個人の行動だけで十分だと思った", "×", "逆", "not only the governments, but also companies and individuals"),
     ("エ", "木を育てるよい土地に草はいらない", "×", "逆", "草がないと土地が流される"),
     ("オ", "国際的な努力がいつも成功するとはかぎらない", "○", "○", "some of them failed"),
     ("カ", "日本人は外国製の割り箸を友達へのおみやげに買う", "×", "人", "おみやげと見るのは外国からの観光客。しかも日本製")]) +
 miss("イ：本文の2つの取り組み（若い人を増やす／道路を作る）を<b>まぜた文</b>。部分的に合う文に注意。"))

D3 = dict(n=3, title="Ryuji の英文（割り箸と森林）", pt="30点", head=ASK3 + W3 + P3, qs=[q1, q2, q3, q4, q5, q6])
