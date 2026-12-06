# -*- coding: utf-8 -*-
from core import *

ASK2 = asklist([
    (1, "①が「休けい施設と地域振興施設の両方がある場所」になる3語", "a place（ ）＋名詞 → 関係代名詞"),
    (2, "②this symbol（このシンボルマーク）はどの絵か", "次の Miku の説明（左側に…右側に…）"),
    (3, "③the same question（同じ疑問）とは何か（日本語で）", "直前の「？」で終わる文"),
    (4, "〔 of / has / him / his / made / work / proud 〕の並べかえ", "has made 人 proud of ～ の形"),
    (5, "本文3と合う文を1つ選ぶ", "Tom がラベルについて言ったこと"),
    (6, "Why are some roadside stations working together?（英語で答える）", "working together のすぐあと"),
    (7, "(1) Miku says that ～ ／ (2) According to the three students, ～", "選択肢の言葉を本文でさがす"),
    (8, "後日の会話の（　）に3語以上（The soup（　）my favorite.）", "（　）の前後の形"),
])
W2 = words([
    ("roadside station", "ロウドサイド ステイション", "道の駅"), ("facility", "ファスィリティ", "施設"), ("symbol", "スィンボル", "シンボルマーク"),
    ("stand for ～", "スタンド フォー", "～を表す"), ("popular", "パピュラァ", "人気のある"), ("according to ～", "アコーディング トゥ", "～によると"),
    ("cultural experience", "カルチュラル", "文化的な体験"), ("product", "プラダクト", "商品"), ("label", "レイブル", "ラベル"),
    ("thanks to ～", "サンクス トゥ", "～のおかげで"), ("be proud of ～", "プラウド", "～をほこりに思う"), ("repair", "リペア", "修理する"),
    ("decrease", "ディクリース", "減る"), ("necessary", "ネセセリィ", "必要な"), ("work together", "ワーク トゥゲザァ", "協力する"),
    ("how to ～", "ハウ トゥ", "～のしかた"),
])

def S(en, ja, spk):
    return sl(en, ja, spk=spk)

P2 = passage("本文（Miku・Keita・Tom の会話）",
 para("本文1：道の駅とは・シンボルマーク") +
 S("I went to a roadside station / in Nagano / with my family / last week.", "道の駅に行ったよ / 長野の / 家族と / 先週。", "Miku") +
 S("A roadside station? / What is that?", "道の駅？ / それは何？", "Keita") +
 S("[[1:①It is a place（ {{which has both}} ）rest facilities and regional development facilities.]]", "それは、休けい施設と地域振興施設の両方がある場所だよ。", "Miku") +
 S("It also offers information / about roads and the local area. / It is built / by local governments and road administrators / in Japan.", "情報も提供しているよ / 道路や地域についての。 / それは作られているよ / 地方自治体と道路管理者によって / 日本で。", "Miku") +
 S("Have you ever seen / ②this symbol?", "見たことある？ / このシンボルマークを。", "Miku") +
 S("No, / I've never seen it before. / What does it stand for?", "いや、 / 一度も見たことがないよ。 / 何を表しているの？", "Keita") +
 S("[[2:On the left side,]] / [[2:there are two trees and a parking space.]] / [[2:On the right side,]] / [[2:there are a building and a human figure.]]", "左側には、 / 2本の木と駐車場があるよ。 / 右側には、 / 建物と人の形があるよ。", "Miku") +
 S("The human figure / looks like the \"i\" / for information.", "人の形は / 「i」のように見えるよ / インフォメーション（案内）の。", "Miku") +
 S("Also, / the trees, parking space, and road / are drawn / to look like \"shinnyo.\" / It is part of the kanji / for \"road.\"", "それに、 / 木と駐車場と道は / かかれているよ / 「しんにょう」に見えるように。 / それは漢字の一部だよ / 「道」の。", "Miku") +
 S("That's interesting. / So, / what did you do / at the roadside station?", "おもしろいね。 / それで、 / 何をしたの？ / 道の駅で。", "Tom") +
 S("I went to the hot spring, / had lunch, / and bought some local fruits and vegetables.", "温泉に行って、 / お昼を食べて、 / 地元の果物と野菜を買ったよ。", "Miku") +
 para("本文2：なぜ人気？") +
 S("I watched the news / about roadside stations / on TV. / It said / roadside stations are very popular now. / But, / [[3:why are they popular?]]", "ニュースを見たよ / 道の駅についての / テレビで。 / それによると / 道の駅は今とても人気だって。 / でも、 / なぜ人気なんだろう？", "Tom") +
 S("Actually, / I had ③the same question. / According to a website I found, / some roadside stations offer cultural experiences / to people who visit.", "実は、 / 私も同じ疑問を持ったの。 / 見つけたウェブサイトによると、 / 文化的な体験を提供している道の駅もあるんだって / 訪れる人に。", "Miku") +
 S("For example, / people can try making soba or Japanese paper / at some roadside stations.", "たとえば、 / そば打ちや和紙作りを体験できるの / いくつかの道の駅で。", "Miku") +
 S("That's really nice. / So, / roadside stations are not just places for rest. / They are like small tourist spots.", "すごくいいね。 / じゃあ、 / 道の駅はただの休けい所ではないんだね。 / 小さな観光地みたいだ。", "Tom") +
 S("Some people like the special products / that they can only buy there.", "特別な商品が好きな人もいるよ / そこでしか買えない。", "Miku") +
 S("You mean / local fruits and vegetables?", "それって / 地元の果物や野菜のこと？", "Keita") +
 S("That's right. / In fact, / my uncle grows vegetables on his farm / and sells them at the roadside station.", "そうだよ。 / 実は、 / おじが農場で野菜を育てていて / 道の駅で売っているの。", "Miku") +
 S("Really? / Please tell me more.", "本当？ / もっと教えて。", "Keita") +
 para("本文3：Miku のおじさん") +
 S("I have bought fruits and vegetables / at roadside stations / a few times. / [[5:I like buying them there]] / [[5:because they have a label]] / [[5:with the name and picture of the farmer.]]", "果物や野菜を買ったことがあるよ / 道の駅で / 何回か。 / そこで買うのが好きなんだ / ラベルがついているから / 農家の名前と写真がのった。", "Tom") +
 S("I've seen those labels. / They tell us / about the people who grew the fruits and vegetables / sold there. / Thanks to those labels, / we can feel that the products are safe.", "そのラベル、見たことがあるよ。 / 教えてくれるね / 果物や野菜を育てた人について / そこで売られている。 / そのラベルのおかげで、 / 商品が安全だと感じられるね。", "Keita") +
 S("You're right. / My uncle says / [[7:he sometimes meets the people who buy his vegetables]] / [[7:and enjoys talking with them,]] / and some customers have become his fans.", "その通りね。 / おじは言っているよ / 野菜を買う人とときどき会って / 話すのを楽しんでいて、 / ファンになったお客さんもいるって。", "Miku") +
 S("He also says / that [[4:the roadside station〔 of／has／him／his／made／work／proud 〕.]]", "おじはこうも言っているよ / 道の駅が、自分の仕事をほこりに思わせてくれたと。", "Miku") +
 S("I think / roadside stations are not just places / to buy local products.", "思うよ / 道の駅はただの場所ではないって / 地元の商品を買うための。", "Tom") +
 S("There are roadside stations / all over Japan, / aren't there? / That's wonderful.", "道の駅はあるよね / 日本中に、 / そうだよね？ / すばらしいね。", "Keita") +
 S("The roadside station staff and the local people / are working very hard / to make their hometowns more appealing.", "道の駅のスタッフと地元の人たちは / 一生けんめい取り組んでいるよ / ふるさとをもっと魅力的にするために。", "Miku") +
 para("本文4：道の駅の問題と、その解決") +
 S("Now I understand / why roadside stations are good places.", "これでわかったよ / 道の駅がなぜいい場所なのか。", "Keita") +
 S("Me, too. / But, / I heard / there are problems with roadside stations.", "ぼくも。 / でも、 / 聞いたよ / 道の駅には問題があるって。", "Tom") +
 S("Well, / it has been about thirty years / since the roadside station system started. / Some of the facilities have become old, / and a lot of money is needed / to repair them.", "そうね、 / 約30年たつの / 道の駅の制度が始まってから。 / 古くなった施設もあって、 / たくさんのお金が必要なの / 修理するのに。", "Miku") +
 S("Also, / the farmers are getting older, / and the amount of fruits and vegetables they can grow / is decreasing. / When there are not many fruits and vegetables, / some people don't go to roadside stations. / So, / younger farmers are necessary.",
   "それに、 / 農家の人が年をとってきていて、 / 育てられる果物や野菜の量が / 減っているの。 / 果物や野菜が少ないと、 / 道の駅に行かない人もいる。 / だから、 / 若い農家が必要なの。", "Miku") +
 S("Is there any way / to solve these problems?", "何か方法はあるの？ / これらの問題を解決する。", "Keita") +
 S("[[6:Some roadside stations are working together]] / [[6:{{to sell more products}}.]] / They also try to sell products on the internet / and have events / so that more people will come.",
   "協力している道の駅もあるよ / もっと商品を売るために。 / インターネットで商品を売ろうともしているし / イベントも開いているよ / もっと多くの人が来るように。", "Miku") +
 S("The proceeds will help them / repair the facilities. / In addition, / they are also working with universities.", "売り上げは役に立つよ / 施設の修理に。 / さらに、 / 大学とも協力しているの。", "Miku") +
 S("For example, / [[7:some university students work at the farms]] / or help to develop new products. / Through these experiences, / the farmers hope / they will work at the farms / after graduation.",
   "たとえば、 / 農場で働く大学生もいるし / 新しい商品の開発を手伝う学生もいるよ。 / これらの体験を通して、 / 農家の人は願っているの / 学生が農場で働くことを / 卒業後に。", "Miku") +
 S("Oh, I see.", "ああ、なるほど。", "Keita") +
 S("We should visit roadside stations more often / and buy local products. / That would be good / for the roadside stations.", "もっとよく道の駅に行って / 地元の商品を買うべきだね。 / それはいいことだよ / 道の駅にとって。", "Tom") +
 '<div class="note2">〔注〕facility 施設／regional development 地域振興／offer ～ ～を提供する／administrator 管理者／symbol シンボルマーク／stand for ～ ～を表す／figure 像／cultural 文化的な／product 商品／farm 農場／label ラベル／thanks to ～ ～のおかげで／appealing 魅力的な／system 制度／repair ～ ～を修理する／amount 量／so that ～ ～するために／proceeds 売り上げ</div>')


q1 = qcard(1, "問1", "4点", "日本語に合うように3語を書く",
 prob("下線部①が「それは休憩施設と地域振興施設の両方がある場所です。」という意味になるように、（　）に適切な3語の英語を書きなさい。<br><span class='en'>It is a place（　　　　　）rest facilities and regional development facilities.</span>") +
 askline("「<b>～がある</b>場所」の「がある」と「<b>両方</b>」を、3語の英語にする。") +
 link(1, [("両方がある場所", "（場所）←（両方がある）", "a place（ which has both ）rest facilities and …", "場所 ← どんな？ ← 両方がある", "→", "日本語", "英語")]) +
 steps([("「場所」を後ろから説明する → <b>a place ＋ which ＋ 動詞</b>（関係代名詞）。", chunks([("a place", "場所", 1), ("which has", "～がある", 4), ("both", "両方", 4), ("A and B", "AとB", 2)])),
        "「AとBの両方」→ <b>both A and B</b>。後ろに rest facilities <b>and</b> regional … があるので both が入る。",
        "a place は1つ（3人称単数）→ have ではなく <b>has</b>。"]) +
 grp(ans("which has both", "that has both も可"),
     touan("この形で書けば4点", "It is a place（ <span class='fill'>which has both</span> ）rest facilities and regional development facilities.")) +
 gen([("which have both", "which has both", "a place は1つ → has"), ("has both（2語）", "which has both", "a place のあとに which ／ that がいる"), ("where has both", "which has both", "where のあとは「主語＋動詞」")]))

q2 = qcard(2, "問2", "3点", "②this symbol はどの絵か",
 prob("下線部②this symbol のさすものとして最も適切なものを、次のア～エの中から一つ選びなさい。" + pic("sym.png", "105mm")) +
 askline("Miku が見せた「このシンボルマーク」は、ア〜エのどれか。") +
 link(2, [("this symbol", "このシンボルマーク", "left：two trees ＋ a parking space ／ right：a building ＋ a human figure", "左：木2本＋駐車場 ／ 右：建物＋人の形", "←説明")]) +
 bub("マークの中身は、Keita の What does it stand for? に答える <b>Miku の次の発言</b>で説明されている。「左側に…、右側に…」を1つずつ絵の上に置いていき、<b>全部そろっている絵</b>を選ぶ。") +
 ans("ア") +
 ox([("ア", "左に木と駐車場、右に建物と i の人", "○", "○", "説明が全部そろう"), ("イ", "i の人だけ", "×", "一部", "木・駐車場・建物がない"),
     ("ウ", "いすにすわった人", "×", "ない", "説明にない"), ("エ", "駐車場（P）だけ", "×", "一部", "木・建物・人がない")], head=("", "絵の中身", "", "理由")) +
 pic("syma.png", "95mm") +
 miss("「i」のマークだけで決めない（イ）。説明の<b>全部</b>に合う絵を選ぶ。"))

q3 = qcard(3, "問3", "4点", "③the same question の中身を日本語で書く",
 prob("下線部③the same question のさす質問の具体的な内容を、日本語で書きなさい。") +
 askline("Miku が「私も同じ疑問を持った」と言った、その<b>疑問の中身</b>（日本語で）。") +
 link(3, [("the same question", "（Tom と）同じ疑問", "But, why are they popular?", "でも、なぜそれら（道の駅）は人気なのだろう？", "←直前")]) +
 bub("the same question（同じ質問）＝<b>直前の人（Tom）の「？」で終わる文</b>。they は前の文の roadside stations（道の駅）のこと。答えは「なぜ〜のか（という質問）」の形で書く。") +
 grp(ans("なぜ道の駅は（今とても）人気があるのか（という質問）"),
     touan("この形で書けば4点", "なぜ道の駅は今とても人気があるのか、という質問。")) +
 gen([("道の駅は人気がある。", "なぜ道の駅は人気があるのか。", "「質問」なので「なぜ～のか」で終える"),
      ("なぜそれらは人気なのか。", "なぜ道の駅は人気なのか。", "they は「道の駅」と書く")]))

q4 = qcard(4, "問4", "4点", "7語を並べかえる（make 人 ＋ 形容詞）",
 prob("〔 of / has / him / his / made / work / proud 〕内のすべての語を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>He also says that the roadside station〔　　　　　　　　　〕.</span>") +
 askline("「道の駅が、彼（おじ）に自分の仕事をほこりに思わせた」の文にする。") +
 steps([("主語 the roadside station のすぐあとは動詞。has ＋ made で<b>現在完了（has made）</b>。", chunks([("the roadside station", "道の駅は", 1), ("has made", "① ～させた", 4), ("him", "② 彼を", 2), ("proud", "③ ほこらしく", 3), ("of his work", "④ 自分の仕事を", 1)])),
        "<b>make ＋ 人 ＋ 形容詞</b>（人を～にする）→ made him proud。",
        "残った of・his・work は、be proud <b>of</b> ～（～をほこりに思う）→ proud of <b>his work</b>。"]) +
 grp(ans("has made him proud of his work"),
     touan("この形で書けば4点", "He also says that the roadside station（ <span class='fill'>has made him proud of his work</span> ）.")) +
 miss("× has made proud him（人が先）　× proud his work of（proud of ＋ 名詞）"))

q5 = qcard(5, "問5", "3点", "本文3の内容と合う文を選ぶ",
 prob("本文3の内容と合うものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア Customers can buy local products only at the roadside station.<br>イ Thanks to the labels, Tom likes buying the fruits and vegetables at roadside stations.<br>ウ People want to learn from the farmers how to make their hometowns more appealing.<br>エ Miku said her uncle goes to the roadside station every day to meet and talk with his fans.</span>") +
 askline("ア〜エのうち、本文3に根拠がある文はどれか。") +
 link(5, [("Thanks to the labels, Tom likes buying …", "ラベルのおかげで、Tom は買うのが好き", "I like buying them there because they have a label", "ラベルがあるから、そこで買うのが好き（Tom）")]) +
 bub("Tom の「<b>because</b> they have a label（ラベルがあるから）」が、イでは「<b>Thanks to</b> the labels（ラベルのおかげで）」に言いかえられている。") +
 ans("イ") +
 ox([("ア", "地元の商品は道の駅<b>だけ</b>で買える", "×", "ない", "only at … は本文にない"), ("イ", "ラベルのおかげで、Tom は道の駅で買うのが好き", "○", "○", "I like buying them there because they have a label"),
     ("ウ", "人々は農家からふるさとを魅力的にする方法を学びたい", "×", "人", "魅力的にしようとしているのはスタッフと地元の人"), ("エ", "おじは<b>毎日</b>ファンに会いに行く", "×", "ない", "sometimes meets（ときどき会う）")]) +
 miss("エ：本文は sometimes（ときどき）。every day（毎日）とはちがう。回数を表す語に注意。"))

q6 = qcard(6, "問6", "4点", "英語の質問に英語で答える",
 prob("本文4の内容に関する次の質問に、英語で答えなさい。<br><span class='en'>Why are some roadside stations working together?</span>") +
 askline("いくつかの道の駅は<b>なぜ</b>協力しているのか。") +
 link(6, [("Why … working together?", "なぜ協力している？", "working together to sell more products", "もっと商品を売るために協力している", "→", "質問", "本文")]) +
 bub("質問と同じ語 working together を本文でさがすと、すぐあとに <b>to sell more products</b>（もっと売るために）がある。Why には Because ～ か To ～ で答える。") +
 kata(["Because ___they want to＋動詞___ ～ .", "（または）To ___動詞___ ～ ."], [("Because they want to sell more products.", "もっと商品を売りたいからです。"), ("To sell more products.", "もっと商品を売るためです。")]) +
 grp(ans("Because they want to sell more products.", "To sell more products. も可"),
     touan("この形で書けば4点", "<span class='fill'>Because they want to sell more products.</span>")) +
 gen([("Because to sell …", "Because they want to sell …", "Because のあとは「主語＋動詞」"), ("Because they working together …", "Because they want to sell …", "質問をくり返さず、理由を書く")]))

q7 = qcard(7, "問7", "各3点", "文の続きを選ぶ（本文1〜4）",
 prob("本文1～4の内容と合うように、次の(1)、(2)の英語に続く最も適切なものを、ア～エの中から一つずつ選びなさい。<br>"
      "<span class='en'>(1) Miku says that<br>ア tourists offer local road information to local governments and road administrators.<br>イ her uncle enjoys talking with people who buy his vegetables at the roadside station.<br>ウ roadside stations are so popular that the staff don't have time to think about new events.<br>エ it is difficult for most of the farmers to start something new because they have a lot of work to do.<br>"
      "(2) According to the three students,<br>ア roadside stations have already had enough money to repair the facilities.<br>イ one of them has already been to a roadside station and tried making soba there.<br>ウ letting the university students work at the farms is one of the ways to help farmers.<br>エ people can learn how to grow the fruits and vegetables by looking at the labels on them.</span>") +
 askline("(1) Miku が言ったこと　(2) 3人の会話からわかること。") +
 link(7, [("(1) her uncle enjoys talking with people who buy his vegetables", "おじは野菜を買う人と話すのを楽しむ", "he sometimes meets the people who buy his vegetables and enjoys talking with them", "おじは買う人とときどき会い、話すのを楽しむ"),
          ("(2) letting the university students work at the farms", "大学生を農場で働かせること", "some university students work at the farms", "農場で働く大学生もいる")]) +
 bub("(2) の「農家を助ける方法の1つ」は、Miku が「解決する方法」として大学生の話をしているところ。選択肢の言葉（university students／farms）を本文でさがす。") +
 ans("(1) イ　(2) ウ") +
 ox([("(1) ア", "観光客が自治体に道路情報を提供する", "×", "逆", "情報を提供するのは道の駅"), ("(1) イ", "おじは野菜を買う人と話すのを楽しむ", "○", "○", "enjoys talking with them"),
     ("(1) ウ", "人気すぎて新しい行事を考える時間がない", "×", "逆", "イベントを開いている"), ("(1) エ", "農家は忙しくて新しいことを始められない", "×", "ない", "書いていない"),
     ("(2) ア", "修理するお金はもう十分ある", "×", "逆", "a lot of money is needed（たくさん必要）"), ("(2) イ", "1人はそば打ちをしたことがある", "×", "ない", "そば打ちは「できる」という話だけ"),
     ("(2) ウ", "大学生を農場で働かせるのは農家を助ける方法の1つ", "○", "○", "some university students work at the farms"), ("(2) エ", "ラベルを見て育て方を学べる", "×", "ない", "ラベルでわかるのは育てた人")]) +
 miss("(2) イ：people can try making soba（体験できる）であって、3人のだれかがした話ではない。"))

q8 = qcard(8, "問8", "4点", "会話の（　）に3語以上を書く",
 prob("次は、後日の Tom と Keita の会話です。自然な会話になるように、（　）に適切な3語以上の英語を書きなさい。<br><span class='en'>Tom: I went to a roadside station last weekend with my family. I took part in an event to learn how to make soup with local vegetables. The soup（　　　　　）my favorite.<br>"
      "Keita: Great! Can you tell me how to make the soup?<br>Tom: Sure. How about this Sunday? Do you have time?<br>Keita: Yes, I do.</span>") +
 askline("The soup（　）my favorite. を「（イベントで）<b>ぼくが作ったスープは</b>お気に入りになった」の文にする。") +
 link(8, [("The soup（　）my favorite.", "スープは（　）お気に入り", "I took part in an event to learn how to make soup", "スープの作り方を学ぶイベントに参加した", "←前の文")]) +
 kata(["The soup ___主語＋動詞___ ___was／became___ my favorite."],
      [("The soup I made was my favorite.", "ぼくが作ったスープはお気に入りだった。"), ("The soup we made became my favorite.", "ぼくたちが作ったスープはお気に入りになった。")],
      note="The soup のあとに「主語＋動詞」をつけて「～が作ったスープ」にし、そのあとに動詞 was（became）を入れる。") +
 grp(ans("I made was", "we made became なども可"),
     touan("この形で書けば4点", "The soup（ <span class='fill'>I made was</span> ）my favorite.　<span class='wc'>I(1) made(2) was(3)＝3語</span>")) +
 gen([("is my favorite の is を書き忘れる（I made）", "I made was", "文の動詞（was）がいる"), ("I make was", "I made was", "先週のことなので made（過去形）")]))

D2 = dict(n=2, title="道の駅についての会話", pt="32点", head=ASK2 + W2 + P2, qs=[q1, q2, q3, q4, q5, q6, q7, q8])
