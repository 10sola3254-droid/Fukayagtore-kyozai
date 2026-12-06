# -*- coding: utf-8 -*-
from core import *

ASK4 = asklist([
    (1, "①this symbol（このシンボルマーク）はどの絵か", "次の Miku の説明（左側に…右側に…）"),
    (2, "②the same question（同じ疑問）とは何か（日本語で）", "直前の「？」で終わる文"),
    (3, "道の駅が人気の理由は？（文の続きを選ぶ）", "why are they popular? の答え"),
    (4, "会話の空欄［ A ］に入る返事", "直前の Keita の発言に賛成か反対か"),
    (5, "〔 of / has / him / made / proud 〕の並べかえ", "has made 人 proud of ～ の形"),
    (6, "本文4と合う文を1つ選ぶ", "「もっと売る工夫」を説明している文"),
    (7, "後日の会話の（　）に3語以上（作り方を教えて）", "Tom の返事 Sure. → お願いの文"),
])

W4 = words([
    ("roadside station", "ロウドサイド ステイション", "道の駅"), ("facility", "ファスィリティ", "施設"), ("symbol", "スィンボル", "シンボルマーク"),
    ("stand for ～", "スタンド フォー", "～を表す"), ("popular", "パピュラァ", "人気のある"), ("according to ～", "アコーディング トゥ", "～によると"),
    ("cultural experience", "カルチュラル", "文化的な体験"), ("product", "プラダクト", "商品"), ("label", "レイブル", "ラベル"),
    ("thanks to ～", "サンクス トゥ", "～のおかげで"), ("be proud of ～", "プラウド", "～をほこりに思う"), ("repair", "リペア", "修理する"),
    ("decrease", "ディクリース", "減る"), ("necessary", "ネセセリィ", "必要な"), ("work together", "ワーク トゥゲザァ", "協力する"),
    ("how to ～", "ハウ トゥ", "～のしかた"),
])

def S(en, ja, spk):
    return sl(en, ja, spk=spk)

P4 = passage("本文（Miku・Keita・Tom の会話）",
 para("本文1：道の駅とは・シンボルマーク") +
 S("I went to a roadside station / in Nagano / with my family / last week.", "道の駅に行ったよ / 長野の / 家族と / 先週。", "Miku") +
 S("A roadside station? / What is that?", "道の駅？ / それは何？", "Keita") +
 S("It is a place / which has both rest facilities / and regional development facilities.", "それは場所だよ / 休けい施設と / 地域振興施設の両方がある。", "Miku") +
 S("It also offers information / about roads and the local area. / It is built / by local governments and road administrators / in Japan.", "情報も提供しているよ / 道路や地域についての。 / それは作られているよ / 地方自治体と道路管理者によって / 日本で。", "Miku") +
 S("Have you ever seen / ①this symbol?", "見たことある？ / このシンボルマークを。", "Miku") +
 S("No, / I've never seen it before. / What does it stand for?", "いや、 / 一度も見たことがないよ。 / 何を表しているの？", "Keita") +
 S("[[1:On the left side,]] / [[1:there are two trees and a parking space.]] / [[1:On the right side,]] / [[1:there are a building and a human figure.]]", "左側には、 / 2本の木と駐車場があるよ。 / 右側には、 / 建物と人の形があるよ。", "Miku") +
 S("The human figure / looks like the \"i\" / for information.", "人の形は / 「i」のように見えるよ / インフォメーション（案内）の。", "Miku") +
 S("Also, / the trees, parking space, and road / are drawn / to look like \"shinnyo.\" / It is part of the kanji / for \"road.\"", "それに、 / 木と駐車場と道は / かかれているよ / 「しんにょう」に見えるように。 / それは漢字の一部だよ / 「道」の。", "Miku") +
 S("That's interesting. / So, / what did you do / at the roadside station?", "おもしろいね。 / それで、 / 何をしたの？ / 道の駅で。", "Tom") +
 S("I went to the hot spring, / had lunch, / and bought some local fruits and vegetables.", "温泉に行って、 / お昼を食べて、 / 地元の果物と野菜を買ったよ。", "Miku") +
 para("本文2：なぜ人気？") +
 S("I watched the news / about roadside stations / on TV. / It said / roadside stations are very popular now. / But, / [[2:why are they popular?]]", "ニュースを見たよ / 道の駅についての / テレビで。 / それによると / 道の駅は今とても人気だって。 / でも、 / なぜ人気なんだろう？", "Tom") +
 S("Actually, / I had ②the same question. / According to a website I found, / [[3:some roadside stations offer cultural experiences]] / [[3:to people who visit.]]", "実は、 / 私も同じ疑問を持ったの。 / 見つけたウェブサイトによると、 / 文化的な体験を提供している道の駅もあるんだって / 訪れる人に。", "Miku") +
 S("For example, / people can try making soba or Japanese paper / at some roadside stations.", "たとえば、 / そば打ちや和紙作りを体験できるの / いくつかの道の駅で。", "Miku") +
 S("That's really nice. / So, / roadside stations are not just places for rest. / They are like small tourist spots.", "すごくいいね。 / じゃあ、 / 道の駅はただの休けい所ではないんだね。 / 小さな観光地みたいだ。", "Tom") +
 S("Some people like the special products / that they can only buy there.", "特別な商品が好きな人もいるよ / そこでしか買えない。", "Miku") +
 S("You mean / local fruits and vegetables?", "それって / 地元の果物や野菜のこと？", "Keita") +
 S("That's right. / In fact, / my uncle grows vegetables on his farm / and sells them at the roadside station.", "そうだよ。 / 実は、 / おじが農場で野菜を育てていて / 道の駅で売っているの。", "Miku") +
 S("Really? / Please tell me more.", "本当？ / もっと教えて。", "Keita") +
 para("本文3：Miku のおじさん") +
 S("I have bought fruits and vegetables / at roadside stations / a few times. / I like buying them there / because they have a label / with the name and picture of the farmer.", "果物や野菜を買ったことがあるよ / 道の駅で / 何回か。 / そこで買うのが好きなんだ / ラベルがついているから / 農家の名前と写真がのった。", "Tom") +
 S("I've seen those labels. / They tell us / about the people who grew the fruits and vegetables / sold there. / [[4:Thanks to those labels,]] / [[4:we can feel that the products are safe.]]", "そのラベル、見たことがあるよ。 / 教えてくれるね / 果物や野菜を育てた人について / そこで売られている。 / そのラベルのおかげで、 / 商品が安全だと感じられるね。", "Keita") +
 S("[[4:［ A ］]] / My uncle says / he sometimes meets the people who buy his vegetables / and enjoys talking with them, / and some customers have become his fans.", "［ A ］ / おじは言っているよ / 野菜を買う人とときどき会って / 話すのを楽しんでいて、 / ファンになったお客さんもいるって。", "Miku") +
 S("He also says / that [[5:the roadside station〔 of／has／him／made／proud 〕his work.]]", "おじはこうも言っているよ / 道の駅が、自分の仕事をほこりに思わせてくれたと。", "Miku") +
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
 S("[[6:Some roadside stations are working together]] / [[6:to sell more products.]] / [[6:They also try to sell products on the internet]] / and have events / so that more people will come.",
   "協力している道の駅もあるよ / もっと商品を売るために。 / インターネットで商品を売ろうともしているし / イベントも開いているよ / もっと多くの人が来るように。", "Miku") +
 S("The proceeds will help them / repair the facilities. / In addition, / they are also working with universities.", "売り上げは役に立つよ / 施設の修理に。 / さらに、 / 大学とも協力しているの。", "Miku") +
 S("For example, / some university students work at the farms / or help to develop new products. / Through these experiences, / the farmers hope / they will work at the farms / after graduation.",
   "たとえば、 / 農場で働く大学生もいるし / 新しい商品の開発を手伝う学生もいるよ。 / これらの体験を通して、 / 農家の人は願っているの / 学生が農場で働くことを / 卒業後に。", "Miku") +
 S("Oh, I see.", "ああ、なるほど。", "Keita") +
 S("We should visit roadside stations more often / and buy local products. / That would be good / for the roadside stations.", "もっとよく道の駅に行って / 地元の商品を買うべきだね。 / それはいいことだよ / 道の駅にとって。", "Tom") +
 '<div class="note2">〔注〕facility 施設／regional development 地域振興／offer ～ ～を提供する／administrator 管理者／symbol シンボルマーク／stand for ～ ～を表す／figure 像／cultural 文化的な／product 商品／farm 農場／label ラベル／thanks to ～ ～のおかげで／appealing 魅力的な／system 制度／repair ～ ～を修理する／amount 量／so that ～ ～するために／proceeds 売り上げ</div>')

q1 = qcard(4, "問1", "3点", "①this symbol はどの絵か",
 prob("下線部 ①this symbol のさすものとして最も適切なものを、次のア～エの中から一つ選びなさい。" + pic("sym.png", "105mm")) +
 askline("Miku が見せた「このシンボルマーク」は、ア〜エのどれか。") +
 link(1, [("this symbol", "このシンボルマーク", "left：two trees ＋ a parking space ／ right：a building ＋ a human figure", "左：木2本＋駐車場 ／ 右：建物＋人の形", "←説明")]) +
 bub("マークの中身は、Keita の What does it stand for? に答える <b>Miku の次の発言</b>で説明されている。「左側に…、右側に…」を1つずつ絵の上に置いていき、<b>全部そろっている絵</b>を選ぶ。") +
 ans("ア") +
 ox([("ア", "左に木と駐車場、右に建物と i の人", "○", "○", "説明が全部そろう"), ("イ", "i の人だけ", "×", "一部", "木・駐車場・建物がない"),
     ("ウ", "いすにすわった人", "×", "ない", "説明にない"), ("エ", "駐車場（P）だけ", "×", "一部", "木・建物・人がない")], head=("", "絵の中身", "", "理由")) +
 pic("syma.png", "95mm") +
 miss("「i」のマークだけで決めない（イ）。説明の<b>全部</b>に合う絵を選ぶ。"))

q2 = qcard(4, "問2", "4点", "②the same question の中身を日本語で書く",
 prob("下線部 ②the same question のさす質問の具体的な内容を、日本語で書きなさい。") +
 askline("Miku が「私も同じ疑問を持った」と言った、その<b>疑問の中身</b>（日本語で）。") +
 link(2, [("the same question", "（Tom と）同じ疑問", "But, why are they popular?", "でも、なぜそれら（道の駅）は人気なのだろう？", "←直前")]) +
 bub("the same question（同じ質問）＝<b>直前の人（Tom）の「？」で終わる文</b>。they は前の文の roadside stations（道の駅）のこと。答えは「なぜ〜のか（という質問）」の形で書く。") +
 grp(ans("なぜ道の駅は（今）人気があるのか（という質問）"),
     touan("この形で書けば4点", "なぜ道の駅は人気があるのか、という質問。")) +
 gen([("道の駅は人気がある。", "なぜ道の駅は人気があるのか。", "「質問」なので「なぜ～のか」で終える"),
      ("なぜそれらは人気なのか。", "なぜ道の駅は人気なのか。", "they は「道の駅」と書く")]))

q3 = qcard(4, "問3", "4点", "文の続きを選ぶ（人気の理由）",
 prob("本文2の内容と合うように、次の英語に続く最も適切なものを、ア～エの中から一つ選びなさい。<br><span class='en'>Some roadside stations are popular because<br>ア people can buy expensive vegetables there.<br>イ people who visit can have a cultural experience.<br>ウ Miku's uncle teaches tourists how to grow vegetables there.<br>エ tourists can buy local fruits and vegetables there only during special events.</span>") +
 askline("道の駅が人気なのは<b>なぜ</b>か（because のあと）。") +
 link(3, [("people who visit can have a cultural experience", "訪れる人が文化的な体験をできる", "offer cultural experiences to people who visit", "訪れる人に文化的な体験を提供する")]) +
 bub("問2の「なぜ人気？」に Miku が答えている文が根拠。本文の offer（提供する）が、選択肢では have（体験できる）に<b>言いかえ</b>られている。") +
 ans("イ") +
 ox([("ア", "高い野菜が買える", "×", "ない", "expensive は本文にない"), ("イ", "訪れた人が文化体験できる", "○", "○", "offer cultural experiences to people who visit"),
     ("ウ", "おじが観光客に育て方を教える", "×", "ない", "おじは野菜を売るだけ"), ("エ", "特別な行事のときだけ買える", "×", "ない", "only during special events は本文にない")]) +
 miss("vegetables という語があるからとア・エにしない。本文にない条件（expensive／only）がついた選択肢は×。"))

q4 = qcard(4, "問4", "3点", "会話の空欄に入る返事を選ぶ",
 prob("空欄［ A ］にあてはまる最も適切なものを、次のア～エの中から一つ選びなさい。<br><span class='en'><span class='ch'>ア We should be careful.</span><span class='ch'>イ They look too old.</span><span class='ch'>ウ I don't like labels.</span><span class='ch'>エ You're right.</span></span>") +
 askline("Keita の発言に対する、Miku の<b>返事</b>。賛成か反対か。") +
 link(4, [("［ A ］", "Miku の返事", "Keita：Thanks to those labels, we can feel that the products are safe.", "ラベルのおかげで安全だと感じられる（ラベルはよい）", "←直前")]) +
 bub("直前の Keita は<b>ラベルをほめている</b>。［ A ］のあとの Miku も「おじは客と話すのを楽しみ、ファンもできた」と<b>よい話を続けている</b> → 賛成の返事 You're right.（その通り）。") +
 ans("エ　You're right.") +
 ox([("ア", "気をつけるべきだ", "×", "話", "注意の話ではない"), ("イ", "それらは古すぎるように見える", "×", "話", "古さの話ではない"),
     ("ウ", "ラベルは好きじゃない", "×", "逆", "あとに「よい話」が続くので反対はおかしい"), ("エ", "その通りね", "○", "○", "賛成 → よい話が続く")]) +
 miss("labels という語があるからとウにしない。<b>前の発言に賛成か反対か</b>、あとの話とつながるかで決める。"))

q5 = qcard(4, "問5", "4点", "語を並べかえる（make 人 ＋ 形容詞）",
 prob("〔 of / has / him / made / proud 〕内のすべての語を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>He also says that the roadside station〔　　　　　　　　〕his work.</span>") +
 askline("「道の駅が、彼（おじ）に自分の仕事をほこりに思わせた」の文にする。") +
 steps([("主語 the roadside station のすぐあとは動詞。has ＋ made で<b>現在完了（has made）</b>。", chunks([("the roadside station", "道の駅は", 1), ("has made", "① ～させた", 4), ("him", "② 彼を", 2), ("proud", "③ ほこらしく", 3), ("of his work", "④ 仕事を", 1)])),
        "<b>make ＋ 人 ＋ 形容詞</b>（人を～にする）→ made him proud。",
        "残った of は、be proud <b>of</b> ～（～をほこりに思う）の of。うしろの his work につなぐ。"]) +
 grp(ans("has made him proud of"),
     touan("この形で書けば4点", "He also says that the roadside station（ <span class='fill'>has made him proud of</span> ）his work.")) +
 miss("× has made proud him（人が先）　× proud his work of（proud of ＋ 名詞）"))

q6 = qcard(4, "問6", "3点", "本文4の内容と合う文を選ぶ",
 prob("本文4の内容と合うものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア People come to the roadside stations to meet the university students working there.<br>イ Some roadside stations will be closed because they are too old.<br>ウ Miku explains how roadside stations try to sell more products.<br>エ Local areas cannot develop without roadside stations.</span>") +
 askline("ア〜エのうち、本文4に根拠がある文はどれか。") +
 link(6, [("how roadside stations try to sell more products", "道の駅がもっと売ろうとする方法", "working together to sell more products ／ sell products on the internet", "協力して売る／ネットで売る")]) +
 bub("Miku は Keita の「解決する方法はある？」に答えて、<b>もっと売るための工夫</b>（協力・ネット販売・イベント）を説明している。ほかの選択肢は、本文にない語（closed／cannot develop）が入っている。") +
 ans("ウ") +
 ox([("ア", "大学生に会うために人が来る", "×", "ない", "大学生は農場で働く・商品開発を手伝う"), ("イ", "古すぎるので閉まる道の駅もある", "×", "ない", "repair（修理）の話。closed はない"),
     ("ウ", "Miku は、もっと売る工夫を説明している", "○", "○", "working together to sell more products"), ("エ", "道の駅がないと地域は発展できない", "×", "ない", "書いていない")]) +
 miss("old・facilities があるからとイにしない。「閉まる（closed）」は本文にない。"))

q7 = qcard(4, "問7", "4点", "後日の会話の（　）に3語以上を書く",
 prob("次は、後日の Tom と Keita の会話です。自然な会話になるように、（　）に適切な3語以上の英語を書きなさい。<br><span class='en'>Tom: I went to a roadside station last weekend with my family. I took part in an event to learn how to make soup with local vegetables. The soup I had was better than the one I had at home.<br>"
      "Keita: Great!（　　　　　）me how to make the soup?<br>Tom: Sure. How about this Sunday? Do you have time?<br>Keita: Yes, I do.</span>") +
 askline("Keita が Tom に、スープの作り方を「<b>教えて</b>」とたのむ言い方（3語以上）。") +
 link(7, [("（　）me how to make the soup?", "私にスープの作り方を（　）？", "Tom: Sure. How about this Sunday?", "いいよ。今度の日曜はどう？", "→返事", "空欄の文", "次の文")]) +
 kata(["___Can you tell___ me how to make the soup?"],
      [("Can you tell me ～?", "私に～を教えてくれる？"), ("Will you teach me ～?", "私に～を教えてくれる？"), ("Could you show me ～?", "私に～を見せて（教えて）くれますか？")],
      note="Tom が Sure.（いいよ）と答えている → お願いの文。「人に～のしかたを教える」は tell／teach／show ＋ 人 ＋ how to ～。") +
 grp(ans("Can you tell", "Will you teach／Could you show なども可"),
     touan("この形で書けば4点", "（ <span class='fill'>Can you tell</span> ）me how to make the soup?　<span class='wc'>Can(1) you(2) tell(3)＝3語</span>")) +
 gen([("Can you（2語）", "Can you tell", "動詞まで入れて3語以上"), ("Do you tell", "Can you tell", "お願いは Can／Will／Could you"),
      ("Please tell", "Can you tell", "Please tell me … だと ? が合わない（? で終わる文）")]))

D4 = dict(n=4, title="道の駅についての会話", pt="25点", head=ASK4 + W4 + P4, qs=[q1, q2, q3, q4, q5, q6, q7])
