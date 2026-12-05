# -*- coding: utf-8 -*-
from core import *

def icon(book=False, people=False, cup=False, lab=""):
    s = '<svg width="70" height="70" viewBox="0 0 70 70" xmlns="http://www.w3.org/2000/svg"><rect x="2" y="2" width="66" height="66" rx="8" fill="#555"/>'
    if book:
        y = 10 if people else 22
        s += f'<path d="M14 {y} L34 {y+4} L34 {y+20} L14 {y+16} Z" fill="#fff"/><path d="M56 {y} L36 {y+4} L36 {y+20} L56 {y+16} Z" fill="#fff"/>'
    if people:
        y = 38 if book else 22
        s += f'<circle cx="20" cy="{y}" r="5" fill="#fff"/><rect x="15" y="{y+6}" width="10" height="14" rx="3" fill="#fff"/>'
        s += f'<circle cx="50" cy="{y}" r="5" fill="#fff"/><rect x="45" y="{y+6}" width="10" height="14" rx="3" fill="#fff"/>'
        s += f'<rect x="27" y="{y+10}" width="16" height="4" fill="#fff"/><rect x="33" y="{y+14}" width="4" height="10" fill="#fff"/>'
    if cup:
        s += '<rect x="40" y="38" width="16" height="18" rx="3" fill="#fff"/><path d="M56 42 q8 4 0 10" stroke="#fff" stroke-width="3" fill="none"/>'
    s += '</svg>'
    return f'<span style="display:inline-block;text-align:center;margin:0 3mm"><b>{lab}</b><br>{s}</span>'

ICONS = icon(True, True, False, "ア") + icon(True, False, False, "イ") + icon(False, True, False, "ウ") + icon(True, False, True, "エ")

P1 = ("<div class='en'>〈One day, Miku, Keita, and Tom are talking in the classroom.〉<br>"
 "Miku: I went to a roadside station in Nagano with my family last week.<br>Keita: A roadside station? What is that?<br>"
 "Miku: It is a place which has both rest facilities and regional development facilities. It also offers information about roads and the local area. It is built by local governments and road administrators in Japan. Have you ever seen ①this symbol?<br>"
 "Keita: No, I've never seen it before. What does it stand for?<br>"
 "Miku: On the left side, there are two trees and a parking space. On the right side, there are a building and a human figure. The human figure looks like the \"i\" for information. Also, the trees, parking space, and road are drawn to look like \"shinnyo.\" It is part of the kanji for \"road.\"<br>"
 "Tom: That's interesting. So, what did you do at the roadside station?<br>Miku: I went to the hot spring, had lunch, and bought some local fruits and vegetables.</div>"
 "<div class='note2'>〔注〕facility 施設／regional development 地域振興／offer ～ ～を提供する／road 道路／administrator 管理者／symbol シンボルマーク／stand for ～ ～を表す／figure 像</div>")
P2 = ("<div class='en'>〈The students continue talking.〉<br>Tom: I watched the news about roadside stations on TV. It said roadside stations are very popular now. But, why are they popular?<br>"
 "Miku: Actually, I had ②the same question. According to a website I found, some roadside stations offer cultural experiences to people who visit. For example, people can try making soba or Japanese paper at some roadside stations.<br>"
 "Tom: That's really nice. So, roadside stations are not just places for rest. They are like small tourist spots.<br>"
 "Miku: Some people like the special products that they can only buy there.<br>Keita: You mean local fruits and vegetables?<br>"
 "Miku: That's right. In fact, my uncle grows vegetables on his farm and sells them at the roadside station.<br>Keita: Really? Please tell me more.</div>"
 "<div class='note2'>〔注〕cultural 文化的な／product 商品／farm 農場</div>")
P3 = ("<div class='en'>〈Miku talks about her uncle.〉<br>Tom: I have bought fruits and vegetables at roadside stations a few times. I like buying them there because they have a label with the name and picture of the farmer.<br>"
 "Keita: I've seen those labels. They tell us about the people who grew the fruits and vegetables sold there. Thanks to those labels, we can feel that the products are safe.<br>"
 "Miku: [ A ] My uncle says he sometimes meets the people who buy his vegetables and enjoys talking with them, and some customers have become his fans. He also says that the roadside station〔 of / has / him / made / proud 〕his work.<br>"
 "Tom: I think roadside stations are not just places to buy local products.<br>Keita: There are roadside stations all over Japan, aren't there? That's wonderful.<br>"
 "Miku: The roadside station staff and the local people are working very hard to make their hometowns more appealing.</div>"
 "<div class='note2'>〔注〕label ラベル／thanks to ～ ～のおかげで／appealing 魅力的な</div>")
P4 = ("<div class='en'>〈The students talk about the problems that roadside stations have.〉<br>Keita: Now I understand why roadside stations are good places.<br>Tom: Me, too. But, I heard there are problems with roadside stations.<br>"
 "Miku: Well, it has been about thirty years since the roadside station system started. Some of the facilities have become old, and a lot of money is needed to repair them. Also, the farmers are getting older, and the amount of fruits and vegetables they can grow is decreasing. When there are not many fruits and vegetables, some people don't go to roadside stations. So, younger farmers are necessary.<br>"
 "Keita: Is there any way to solve these problems?<br>"
 "Miku: Some roadside stations are working together to sell more products. They also try to sell products on the internet and have events so that more people will come. The proceeds will help them repair the facilities. In addition, they are also working with universities. For example, some university students work at the farms or help to develop new products. Through these experiences, the farmers hope they will work at the farms after graduation.<br>"
 "Keita: Oh, I see.<br>Tom: We should visit roadside stations more often and buy local products. That would be good for the roadside stations.</div>"
 "<div class='note2'>〔注〕system 制度／repair ～ ～を修理する／amount 量／so that ～ ～するために／proceeds 売り上げ</div>")

intro4 = '<div class="intro"><div class="cap">この大問の重要表現</div>' + table(["表現", "発音", "意味", "例文"], [
    ["stand for ～", "スタンド フォー", "～を表す", "What does it stand for?"],
    ["according to ～", "アコーディング トゥ", "～によると", "According to a website, …"],
    ["not just ～", "ナット ジャスト", "ただの～ではない", "They are not just places for rest."],
    ["make 人 proud of ～", "メイク／プラウド", "人に～をほこりに思わせる", "It has made him proud of his work."],
    ["Can you tell me ～?", "キャニュー テル ミー", "私に～を教えてくれますか", "Can you tell me how to make it?"]]) + \
    '<div style="margin-top:1mm"><b style="color:#1F4E79">単語表</b></div>' + table(["単語", "発音", "意味", "単語", "発音", "意味"], [
    ["roadside station", "ロウドサイド ステイション", "道の駅", "customer", "カスタマァ", "客"],
    ["popular", "パピュラァ", "人気のある", "safe", "セイフ", "安全な"],
    ["experience", "イクスピアリエンス", "体験", "decrease", "ディクリース", "減る"],
    ["tourist spot", "トゥアリスト スパット", "観光地", "necessary", "ネセセリィ", "必要な"]]) + '</div>'

def S(en, ja, spk):
    return sl3(en, ja, spk=spk)

passage4 = ('<div class="passage"><div class="cap">本文（会話・全文スラッシュ訳）</div>' +
 '<div class="para">場面1：道の駅とは・シンボルマーク</div>' +
 S("I went to a roadside station / in Nagano / with my family / last week.", "道の駅に行ったよ / 長野の / 家族と / 先週。", "Miku") +
 S("A roadside station? / What is that?", "道の駅？ / それは何？", "Keita") +
 S("It is a place / which has both rest facilities / and regional development facilities.", "それは場所だよ / 休けい施設と / 地域振興施設の両方がある。", "Miku") +
 S("It also offers information / about roads and the local area.", "情報も提供しているよ / 道路や地域についての。", "Miku") +
 S("It is built / by local governments and road administrators / in Japan.", "それは作られているよ / 地方自治体と道路管理者によって / 日本で。", "Miku") +
 S("Have you ever seen / ①this symbol?", "見たことある？ / このシンボルマークを。", "Miku") +
 S("No, / I've never seen it before. / What does it stand for?", "いや、 / 一度も見たことがないよ。 / 何を表しているの？", "Keita") +
 S("[[On the left side,]] / [[there are two trees and a parking space.]]", "左側には、 / 2本の木と駐車場があるよ。", "Miku") +
 S("[[On the right side,]] / [[there are a building and a human figure.]]", "右側には、 / 建物と人の形があるよ。", "Miku") +
 S("The human figure / looks like the \"i\" / for information.", "人の形は / 「i」のように見えるよ / インフォメーション（案内）の。", "Miku") +
 S("Also, / the trees, parking space, and road / are drawn / to look like \"shinnyo.\"", "それに、 / 木と駐車場と道は / かかれているよ / 「しんにょう」に見えるように。", "Miku") +
 S("It is part of the kanji / for \"road.\"", "それは漢字の一部だよ / 「道」の。", "Miku") +
 S("That's interesting. / So, / what did you do / at the roadside station?", "おもしろいね。 / それで、 / 何をしたの？ / 道の駅で。", "Tom") +
 S("I went to the hot spring, / had lunch, / and bought some local fruits and vegetables.", "温泉に行って、 / お昼を食べて、 / 地元の果物と野菜を買ったよ。", "Miku") +
 '<div class="para">場面2：なぜ人気？</div>' +
 S("I watched the news / about roadside stations / on TV.", "ニュースを見たよ / 道の駅についての / テレビで。", "Tom") +
 S("It said / roadside stations are very popular now. / But, / [[why are they popular?]]", "それによると / 道の駅は今とても人気だって。 / でも、 / なぜ人気なんだろう？", "Tom") +
 S("Actually, / I had ②the same question.", "実は、 / 私も同じ疑問を持ったの。", "Miku") +
 S("According to a website I found, / [[some roadside stations offer cultural experiences]] / [[to people who visit.]]", "見つけたウェブサイトによると、 / 文化的な体験を提供している道の駅もあるんだって / 訪れる人に。", "Miku") +
 S("For example, / people can try making soba or Japanese paper / at some roadside stations.", "たとえば、 / そば打ちや和紙作りを体験できるの / いくつかの道の駅で。", "Miku") +
 S("That's really nice. / So, / roadside stations are not just places for rest. / They are like small tourist spots.", "すごくいいね。 / じゃあ、 / 道の駅はただの休けい所ではないんだね。 / 小さな観光地みたいだ。", "Tom") +
 S("Some people like the special products / that they can only buy there.", "特別な商品が好きな人もいるよ / そこでしか買えない。", "Miku") +
 S("You mean / local fruits and vegetables?", "それって / 地元の果物や野菜のこと？", "Keita") +
 S("That's right. / In fact, / my uncle grows vegetables on his farm / and sells them at the roadside station.", "そうだよ。 / 実は、 / おじが農場で野菜を育てていて / 道の駅で売っているの。", "Miku") +
 S("Really? / Please tell me more.", "本当？ / もっと教えて。", "Keita") +
 '<div class="para">場面3：ミクのおじさん</div>' +
 S("I have bought fruits and vegetables / at roadside stations / a few times.", "果物や野菜を買ったことがあるよ / 道の駅で / 何回か。", "Tom") +
 S("I like buying them there / because they have a label / with the name and picture of the farmer.", "そこで買うのが好きなんだ / ラベルがついているから / 農家の名前と写真がのった。", "Tom") +
 S("I've seen those labels. / They tell us / about the people who grew the fruits and vegetables / sold there.", "そのラベル、見たことがあるよ。 / 教えてくれるね / 果物や野菜を育てた人について / そこで売られている。", "Keita") +
 S("[[Thanks to those labels,]] / [[we can feel that the products are safe.]]", "そのラベルのおかげで、 / 商品が安全だと感じられるね。", "Keita") +
 S("[ A ] / My uncle says / he sometimes meets the people who buy his vegetables / and enjoys talking with them, / and some customers have become his fans.", "［ A ］ / おじは言っているよ / 野菜を買う人とときどき会って / 話すのを楽しんでいて、 / ファンになったお客さんもいるって。", "Miku") +
 S("He also says / that the roadside station〔 of／has／him／made／proud 〕 / his work.", "おじはこうも言っているよ / 道の駅のおかげで、ほこりに思うようになったって / 自分の仕事を。", "Miku") +
 S("I think / roadside stations are not just places / to buy local products.", "思うよ / 道の駅はただの場所ではないって / 地元の商品を買うための。", "Tom") +
 S("There are roadside stations / all over Japan, / aren't there? / That's wonderful.", "道の駅はあるよね / 日本中に、 / そうだよね？ / すばらしいね。", "Keita") +
 S("The roadside station staff and the local people / are working very hard / to make their hometowns more appealing.", "道の駅のスタッフと地元の人たちは / 一生けんめい取り組んでいるよ / ふるさとをもっと魅力的にするために。", "Miku") +
 '<div class="para">場面4：道の駅の問題と解決</div>' +
 S("Now I understand / why roadside stations are good places.", "これでわかったよ / 道の駅がなぜいい場所なのか。", "Keita") +
 S("Me, too. / But, / I heard / there are problems with roadside stations.", "ぼくも。 / でも、 / 聞いたよ / 道の駅には問題があるって。", "Tom") +
 S("Well, / it has been about thirty years / since the roadside station system started.", "そうね、 / 約30年たつの / 道の駅の制度が始まってから。", "Miku") +
 S("Some of the facilities have become old, / and a lot of money is needed / to repair them.", "古くなった施設もあって、 / たくさんのお金が必要なの / 修理するのに。", "Miku") +
 S("Also, / the farmers are getting older, / and the amount of fruits and vegetables they can grow / is decreasing.", "それに、 / 農家の人が年をとってきていて、 / 育てられる果物や野菜の量が / 減っているの。", "Miku") +
 S("When there are not many fruits and vegetables, / some people don't go to roadside stations. / So, / younger farmers are necessary.", "果物や野菜が少ないと、 / 道の駅に行かない人もいる。 / だから、 / 若い農家が必要なの。", "Miku") +
 S("Is there any way / to solve these problems?", "何か方法はあるの？ / これらの問題を解決する。", "Keita") +
 S("[[Some roadside stations are working together]] / [[to sell more products.]]", "協力している道の駅もあるよ / もっと商品を売るために。", "Miku") +
 S("[[They also try to sell products on the internet]] / [[and have events]] / so that more people will come.", "インターネットで商品を売ろうともしているし / イベントも開いているよ / もっと多くの人が来るように。", "Miku") +
 S("The proceeds will help them / repair the facilities.", "売り上げは役に立つよ / 施設の修理に。", "Miku") +
 S("In addition, / they are also working with universities.", "さらに、 / 大学とも協力しているの。", "Miku") +
 S("For example, / some university students work at the farms / or help to develop new products.", "たとえば、 / 農場で働く大学生もいるし / 新しい商品の開発を手伝う学生もいるよ。", "Miku") +
 S("Through these experiences, / the farmers hope / they will work at the farms / after graduation.", "これらの体験を通して、 / 農家の人は願っているの / 学生が農場で働くことを / 卒業後に。", "Miku") +
 S("Oh, I see.", "ああ、なるほど。", "Keita") +
 S("We should visit roadside stations more often / and buy local products. / That would be good / for the roadside stations.", "もっとよく道の駅に行って / 地元の商品を買うべきだね。 / それはいいことだよ / 道の駅にとって。", "Tom") + '</div>')

# ---- 練習用の会話（作成資料） ----
PP1 = ("<div class='en'>Yui: I went to a new community center in my town last Sunday.<br>Ken: What can people do there?<br>"
 "Yui: There is a library and a cafe. You can read books while you drink tea. Have you seen ①this sign in front of the building?<br>Ken: No. What does it show?<br>"
 "Yui: At the top, there is an open book. Under the book, there are two people sitting at a table.</div>")
PP2 = ("<div class='en'>Lisa: The news said the center is very crowded on weekends. Why do so many people go there?<br>"
 "Yui: I had ②the same question, so I asked the staff. They said many people come to join the book club events. Also, children can listen to stories every Saturday.</div>")
PP3 = ("<div class='en'>Ken: I like the idea. Reading together is more fun than reading alone.<br>Lisa: [ A ] When I talk about a book with friends, I understand it better.<br>"
 "Yui: My sister works at the center. She says the center〔 her / made / has / happy 〕because she can meet many people.</div>")
PP4 = ("<div class='en'>Ken: Are there any problems?<br>Yui: Yes. The center needs more volunteers to read stories to children. So, the staff put posters at schools and ask high school students to help. Some students have already started to help.</div>")

q1 = dict(no="問1", pt="3点", ttl="指示語 this symbol の絵を選ぶ",
 ask="①this symbol（このシンボルマーク）がどれか、ア〜エの絵から選ぶ。",
 prob=P1 + "問1 下線部①this symbol のさすものとして最も適切なものを、次のア～エの中から一つ選びなさい。" + pic("sym.png", "100mm"),
 ans="ア", kata=K("指示語のあとの説明（On the left side … On the right side …）を探す", "説明を1つずつ絵の上に置いていく", "全部の説明に合う絵を選ぶ"),
 first="聞かれているのは「シンボルマークの絵」。まず Miku の次の発言の説明（左側・右側）を読む。→ 何がかいてあるかが、そこで具体的に説明されているから。",
 ss=[("説明を左・右に分ける", ["左側：2本の木＋駐車場", "右側：建物＋人の形（i のように見える）"], table(["場所", "かいてある物"], [["[[On the left side]]", "two trees ／ a parking space"], ["[[On the right side]]", "a building ／ a human figure（i）"]])),
     ("絵と照らす", ["ア：左に木、右に建物と i ← 全部合う", "イ i だけ／ウ いすの人／エ 駐車場（P）だけ"], pic("syma.png", "100mm")),
     ("答えを確かめる", ["確かめ：木・駐車場・道は「しんにょう」の形 ← アの左下", "イ・エは説明の一部だけ"], chain("this symbol は？", "[[two trees, a parking space, a building, a human figure]]", "ア"))],
 terms=["symbol（スィンボル）シンボルマーク", "stand for ～ ～を表す"],
 miss=["× i（information）だけでイ → ○ 説明の全部に合う絵"],
 prac=dict(q=PP1 + "問 下線部①this sign のさすものとして最も適切なものを、次のア～エの中から一つ選びなさい。<br>" + ICONS,
  hint="At the top（上）と Under the book（下）の説明を1つずつ絵に重ねる。", a="ア",
  ss=[("説明を上・下に分ける", ["上：開いた本（an open book）", "下：テーブルにすわる2人"], table(["場所", "かいてある物"], [["[[At the top]]", "an open book"], ["[[Under the book]]", "two people sitting at a table"]])),
      ("絵と照らす", ["ア：上に本、下に2人とテーブル ← 合う", "確かめ：イは本だけ、ウは人だけ、エは本とカップ"], chain("this sign は？", "[[an open book ＋ two people at a table]]", "ア"))]))

q2 = dict(no="問2", pt="4点", ttl="指示語 the same question の内容を日本語で書く",
 ask="②the same question（同じ疑問）がさす質問の内容を、日本語で書く。",
 prob=P2 + "問2 下線部②the same question のさす質問の具体的な内容を、日本語で書きなさい。",
 ans="なぜ道の駅は（今）人気があるのか（という質問）", kata=K("指示語（the same ～）のすぐ前の文を見る", "前の人の「疑問文（？）」を見つける", "日本語に直して「～か（という質問）」で終える"),
 first="聞かれているのは「同じ疑問」の中身。まず直前の Tom の発言の疑問文を探す。→ the same question は「さっきの人と同じ質問」だから。",
 ss=[("直前の疑問文を見つける", ["Tom：But, why are they popular?", "← ？で終わる文 ＝ 質問"], chain("the same question は？", "[[why are they popular?]]（Tom）", "なぜ人気？")),
     ("they を具体的にする", ["they ＝ roadside stations（道の駅）", "← 前の文 roadside stations are very popular now"], chunks([("why", "なぜ", 1), ("are they", "道の駅は～か", 2), ("popular?", "人気がある", 4)])),
     ("日本語の答えにする", ["なぜ道の駅は（今）人気があるのか", "確かめ：Miku はこのあと理由（文化体験）を答えている"], chunks([("なぜ道の駅は", "", 1), ("人気があるのか", "", 4), ("（という質問）", "", 2)]))],
 terms=["the same ～ 同じ～", "actually（アクチュアリィ）実は"],
 miss=["× 「道の駅は人気がある」→ ○ 質問なので「なぜ～のか」で書く", "× 「それらはなぜ」→ ○ they を道の駅にする"],
 touan=("この形で書けば4点", "なぜ道の駅は（今）人気があるのか、という質問。<br>答 <span class='r'>なぜ道の駅は人気があるのか</span>"),
 prac=dict(q=PP2 + "問 下線部②the same question のさす質問の具体的な内容を、日本語で書きなさい。",
  hint="直前の Lisa の発言で「？」で終わる文はどれ？ there は何？", a="なぜ（週末に）とても多くの人がそのセンター（コミュニティセンター）に行くのか",
  ss=[("直前の疑問文を見つける", ["Lisa：Why do so many people go there?", "there ＝ the center（コミュニティセンター）"], chain("the same question は？", "[[Why do so many people go there?]]", "なぜ多くの人が行く？")),
      ("日本語にする", ["なぜとても多くの人がそのセンターに行くのか", "確かめ：Yui はこのあと理由を答えている"], chunks([("Why", "なぜ", 1), ("do so many people go", "とても多くの人が行くのか", 4), ("there", "そのセンターに", 2)]))],
  touan=("この形で書けば4点", "なぜ（週末に）とても多くの人がそのセンターに行くのか、という質問。")))

q3 = dict(no="問3", pt="4点", ttl="本文に合うように文を完成する",
 ask="Some roadside stations are popular because に続く内容を、本文2からア〜エで選ぶ。",
 prob=P2 + "問3 本文 2 の内容と合うように、次の英語に続く最も適切なものを、ア～エの中から一つ選びなさい。<br>Some roadside stations are popular because<br>ア people can buy expensive vegetables there.<br>イ people who visit can have a cultural experience.<br>ウ Miku's uncle teaches tourists how to grow vegetables there.<br>エ tourists can buy local fruits and vegetables there only during special events.",
 ans="イ", kata=K("書き出しのキーワード（popular because）に合う本文の場所を探す", "選択肢を1つずつ本文と照らす", "言いかえ（offer cultural experiences → have a cultural experience）に気づく"),
 first="聞かれているのは「人気の理由」。まず why are they popular? の答えになっている Miku の発言を読む。→ 理由はその直後に書いてあるから。",
 ss=[("理由の文を見つける", ["some roadside stations offer cultural experiences to people who visit", "← 訪れる人に文化体験を提供"], chain("なぜ人気？", "[[offer cultural experiences to people who visit]]", "イ")),
     ("選択肢に ○× をつける", ["イ：offer（提供する）＝ have（体験できる）の言いかえ", "確かめ：ア expensive、エ only during special events は本文にない"], oxtable([("ア", "高い野菜が買える", "×", "expensive は出ない"), ("イ", "訪れた人が文化体験できる", "○", "[[offer cultural experiences]]"), ("ウ", "おじが育て方を教える", "×", "おじは野菜を売るだけ"), ("エ", "特別な行事のときだけ買える", "×", "only during events は出ない")]))],
 terms=["cultural experience 文化的な体験", "according to ～ ～によると"],
 miss=["× vegetables が出てくるのでア・エ → ○ 本文にない条件（expensive／only）があれば×"],
 prac=dict(q=PP2 + "問 本文の内容と合うように、次の英語に続く最も適切なものを選びなさい。<br>Many people go to the center because<br>ア the cafe is free.<br>イ they can join book club events.<br>ウ the staff sell books there.<br>エ it is open only on weekends.",
  hint="They said … のあとに理由がある。", a="イ",
  ss=[("理由の文を見つける", ["They said many people come to join the book club events.", "← 読書会のイベントに参加するため"], chain("なぜ多くの人が行く？", "[[come to join the book club events]]", "イ")),
      ("選択肢に ○× をつける", ["ア free（無料）・ウ sell books・エ only on weekends は本文にない"], oxtable([("ア", "カフェが無料", "×", "出てこない"), ("イ", "読書会のイベントに参加できる", "○", "[[join the book club events]]"), ("ウ", "スタッフが本を売る", "×", "出てこない"), ("エ", "週末だけ開いている", "×", "出てこない")]))]))

q4 = dict(no="問4", pt="3点", ttl="会話の空欄に合う文を選ぶ",
 ask="Miku の発言の最初 [ A ] に入る文を、ア〜エから選ぶ。",
 prob=P3 + "問4 空欄 A にあてはまる最も適切なものを、次のア～エの中から一つ選びなさい。<br>ア We should be careful.　イ They look too old.　ウ I don't like labels.　エ You're right.",
 ans="エ You're right.", kata=K("空欄の直前の人の発言を読む", "空欄のあとの内容が「賛成」か「反対」かを見る", "直前と直後の両方につながる文を選ぶ"),
 first="聞かれているのは「会話の返事」。まず空欄の直前の Keita の発言を読む。→ 返事は直前の発言に対するものだから。",
 ss=[("直前の発言を読む", ["Keita：ラベルのおかげで商品が安全だと感じられる", "← ラベルをほめている"], chain("Keita は何と言った？", "[[we can feel that the products are safe]]", "ラベルはよい")),
     ("直後の内容を見る", ["Miku：おじは客と話すのを楽しみ、ファンもできた", "← ラベルのよい話を続けている＝賛成"], chunks([("Keita：ラベルはよい", "", 1), ("[ A ]", "賛成の返事", 4), ("Miku：おじの話（よい点）", "", 2)])),
     ("選択肢を入れて読む", ["エ You're right.（その通り）← 賛成", "確かめ：ウ I don't like labels. は反対で、あとにつながらない"], oxtable([("ア", "気をつけるべき", "×", "注意の話ではない"), ("イ", "古すぎる", "×", "古さの話ではない"), ("ウ", "ラベルは好きじゃない", "×", "あとがよい話"), ("エ", "その通りね", "○", "[[賛成 → よい話が続く]]")]))],
 terms=["You're right. その通り", "thanks to ～ ～のおかげで"],
 miss=["× labels という語があるのでウ → ○ 賛成か反対かで決める"],
 prac=dict(q=PP3 + "問 空欄 A にあてはまる最も適切なものを選びなさい。<br>ア That's a good point.　イ I don't think so.　ウ It's too expensive.　エ See you later.",
  hint="Ken の意見に賛成？反対？ A のあとの文を読もう。", a="ア That's a good point.",
  ss=[("直前と直後を読む", ["Ken：いっしょに読む方が楽しい", "Lisa：友達と話すともっとわかる ← 賛成の理由"], chunks([("Ken：いっしょに読むと楽しい", "", 1), ("[ A ]", "賛成の返事", 4), ("Lisa：友達と話すとよくわかる", "", 2)])),
      ("選択肢を入れる", ["ア That's a good point.（いいところをついてるね）← 賛成", "確かめ：イは反対、ウ・エは話がつながらない"], oxtable([("ア", "いい指摘だね", "○", "[[賛成 → 理由が続く]]"), ("イ", "そう思わない", "×", "あとが賛成"), ("ウ", "高すぎる", "×", "値段の話はない"), ("エ", "またね", "×", "別れのあいさつ")]))]))

q5 = dict(no="問5", pt="4点", ttl="語を並べかえる（make 人 ＋ 形容詞）",
 ask="〔 of / has / him / made / proud 〕を並べかえ、the roadside station〔 〕his work. を正しい文にする。",
 prob=P3 + "問5〔　〕内のすべての語を、本文の流れに合うように、正しい順序に並べかえて書きなさい。",
 ans="(the roadside station) has made him proud of (his work)", kata=K("主語（the roadside station）のあとに来る動詞の形を決める（has ＋ 過去分詞）", "make ＋ 人 ＋ 形容詞 の形を作る", "残った語（of）をうしろの語（his work）につなぐ"),
 first="聞かれているのは「語の順番」。まず has と made で現在完了（has made）を作る。→ 主語 the roadside station のすぐあとには動詞が来るから。",
 ss=[("語群カードを分ける", ["動詞：has／made　人：him　形容詞：proud　前置詞：of", "← make を見たら make 人 ～ を考える"], wcards(["of", "has", "him", "made", "proud"])),
     ("かたまりを作る", ["has made（～させた）", "him proud（彼をほこらしく）＋ of his work（仕事を）"], chunks([("the roadside station", "道の駅は", 1), ("has made", "① ～させた", 4), ("him", "② 彼を", 2), ("proud", "③ ほこらしく", 3), ("of his work", "④ 仕事を", 1)])),
     ("完成文と訳", ["the roadside station has made him proud of his work", "← 道の駅のおかげで、おじは自分の仕事をほこりに思うようになった", "確かめ：be proud of ～（～をほこりに思う）の形"], chunks([("He also says that the roadside station", "道の駅は", 1), ("{{has made him proud of}}", "彼をほこらしくさせた", 4), ("his work.", "仕事を", 2)]))],
 terms=["make 人 ＋ 形容詞 人を～にする", "be proud of ～（プラウド）～をほこりに思う"],
 miss=["× has made proud him → ○ make ＋ 人 ＋ 形容詞 の順", "× proud his work of → ○ proud of ＋ 名詞"],
 touan=("この形で書けば4点", "He also says that the roadside station（ <span class='fill'>has made him proud of</span> ）his work.<br>答 <span class='r'>has made him proud of</span>"),
 prac=dict(q=PP3 + "問〔　〕内のすべての語を、本文の流れに合うように、正しい順序に並べかえて書きなさい。",
  hint="has と made で現在完了。make ＋ 人 ＋ 形容詞。", a="(the center) has made her happy",
  ss=[("語群を分ける", ["動詞：has／made　人：her　形容詞：happy"], wcards(["her", "made", "has", "happy"])),
      ("かたまりを作る", ["the center ＋ has made ＋ her ＋ happy", "← センターは姉を幸せにした（センターのおかげで姉は幸せだ）"], chunks([("the center", "センターは", 1), ("has made", "① ～にした", 4), ("her", "② 彼女を", 2), ("happy", "③ 幸せに", 3)]))],
  touan=("この形で書けば4点", "She says the center（ <span class='fill'>has made her happy</span> ）because she can meet many people.")))

q6 = dict(no="問6", pt="3点", ttl="本文の内容と合う文を選ぶ（内容一致）",
 ask="本文4の内容と合うものを、ア〜エから1つ選ぶ。",
 prob=P4 + "問6 本文 4 の内容と合うものを、次のア～エの中から一つ選びなさい。<br>ア People come to the roadside stations to meet the university students working there.<br>イ Some roadside stations will be closed because they are too old.<br>ウ Miku explains how roadside stations try to sell more products.<br>エ Local areas cannot develop without roadside stations.",
 ans="ウ", kata=K("選択肢を1つずつ訳す", "キーワード（university students／closed／sell more products／develop）を本文で探す", "本文の根拠と合うか ○× をつける"),
 first="聞かれているのは「本文4と合う文」。まず選択肢を訳し、キーワードを本文4で探す。→ 本文にない内容（closed など）がある選択肢をすぐ消せるから。",
 ss=[("選択肢を訳す", ["ア 大学生に会うため／イ 古いので閉まる", "ウ 売り方をミクが説明／エ 道の駅なしでは発展できない"], table(["", "選択肢の訳"], [["ア", "大学生に会いに人が来る"], ["イ", "古すぎるので閉まる道の駅もある"], ["ウ", "ミクは道の駅がもっと売る工夫を説明している"], ["エ", "道の駅がないと地域は発展できない"]])),
     ("本文と照らして ○× をつける", ["ウ：working together to sell more products／sell products on the internet ← ミクの説明", "確かめ：イ closed は本文にない（修理にお金が必要とだけ）"], oxtable([("ア", "大学生に会いに来る", "×", "大学生は農場で働くだけ"), ("イ", "古いので閉まる", "×", "repair（修理）の話"), ("ウ", "売る工夫を説明", "○", "[[working together to sell more products]]"), ("エ", "道の駅なしでは発展できない", "×", "書いていない")]))],
 terms=["work together 協力する", "repair（リペア）修理する"],
 miss=["× old・facilities があるのでイ → ○ closed（閉まる）は本文にない"],
 prac=dict(q=PP4 + "問 本文の内容と合うものを選びなさい。<br>ア The center doesn't need volunteers.<br>イ Yui explains how the center is trying to find more volunteers.<br>ウ Children read stories to high school students.<br>エ The center will close soon.",
  hint="So, the staff put posters … の文が「見つける工夫」。", a="イ",
  ss=[("本文と照らす", ["ポスターをはり、高校生に頼んでいる ← ボランティアを探す工夫", "確かめ：ア needs more volunteers と逆、ウ 読むのは大人→子ども、エ 本文にない"],
       oxtable([("ア", "ボランティアはいらない", "×", "needs more volunteers"), ("イ", "ボランティアを探す工夫を説明", "○", "[[put posters at schools and ask … to help]]"), ("ウ", "子どもが高校生に読む", "×", "read stories to children"), ("エ", "もうすぐ閉まる", "×", "出てこない")]))]))

q7 = dict(no="問7", pt="4点", ttl="会話の空欄に3語以上を書く",
 ask="Keita の（　）me how to make the soup? に3語以上を入れ、「スープの作り方を教えてくれる？」という自然な会話にする。",
 prob=("問7 次は、後日の Tom と Keita の会話です。自然な会話になるように、（　）に適切な3語以上の英語を書きなさい。<br><div class='en'>Tom: I went to a roadside station last weekend with my family. I took part in an event to learn how to make soup with local vegetables. The soup I had was better than the one I had at home.<br>"
       "Keita: Great!（　　　）me how to make the soup?<br>Tom: Sure. How about this Sunday? Do you have time?<br>Keita: Yes, I do.</div>"),
 ans="Can you tell（Will you teach／Could you show なども可）", kata=K("空欄のあとの ? と me how to ～ から「たのむ文」だと決める", "Can you ＋ 動詞 ＋ me ～? の形にする", "相手の返事（Sure.）とつながるか確かめる"),
 first="聞かれているのは「たのむ言い方」。まず文の最後が ? で、Tom が Sure. と答えていることを確かめる。→ Sure.（いいよ）はお願いへの返事だから。",
 ss=[("文の形を決める", ["（　）me how to make the soup?", "← 人に「～の方法」を教える → tell／teach／show ＋ 人"], chunks([("（ ? ）", "お願い＋動詞", 4), ("me", "私に", 2), ("how to make the soup?", "スープの作り方を", 1)])),
     ("お願いの形を入れる", ["Can you ＋ tell → Can you tell me …?", "なぜ？：Tom が Sure. と答えている → お願いの文"], chain("Keita は何をしたい？", "Tom：[[Sure.]] How about this Sunday?", "Can you tell")),
     ("完成文と訳", ["Can you tell me how to make the soup?", "← スープの作り方を教えてくれる？", "確かめ：Can／you／tell で3語"], chunks([("{{Can you tell}}", "教えてくれる？", 4), ("me", "私に", 2), ("how to make the soup?", "スープの作り方を", 1)]))],
 terms=["how to ～ ～のしかた", "take part in ～ ～に参加する"],
 miss=["× Can you（2語）→ ○ 動詞まで入れて3語以上", "× Do you tell → ○ お願いは Can／Will you"],
 touan=("この形で書けば4点", "（ <span class='fill'>Can you tell</span> ）me how to make the soup?<br><span class='wc'>語数：Can(1) you(2) tell(3)＝3語</span><br>答 <span class='r'>Can you tell</span>"),
 prac=dict(q=("自然な会話になるように、（　）に適切な3語以上の英語を書きなさい。<br><div class='en'>Lisa: I want to be a volunteer at the community center. I'm going to read stories to children there this Saturday.<br>"
              "Ken: That sounds fun.（　　　）with you?<br>Lisa: Of course! Let's go together.</div>"),
  hint="Lisa が Of course!（もちろん）と答えている → お願いの文。「いっしょに行ってもいい？」", a="Can I go",
  ss=[("文の形を決める", ["（　）with you? ＋ 返事 Of course! Let's go together.", "← 「いっしょに行ってもいい？」"], chain("Ken は何をしたい？", "Lisa：[[Of course! Let's go together.]]", "Can I go")),
      ("完成文", ["Can I go with you?（いっしょに行ってもいい？）", "確かめ：Can／I／go で3語"], chunks([("{{Can I go}}", "行ってもいい？", 4), ("with you?", "あなたといっしょに", 2)]))],
  touan=("この形で書けば4点", "（ <span class='fill'>Can I go</span> ）with you?")))

D4 = dict(n=4, title="道の駅についての会話", pt="25点", intro=intro4, passage=passage4, qs=[q1, q2, q3, q4, q5, q6, q7])
