# -*- coding: utf-8 -*-
# 2025年度 正智深谷 単願・第1回 英語　大問E〜G（長文）
from sg import *

# ---------------- 大問E 屋久島 ----------------
E_PASS = passage("本文（屋久島）",
 para("第1段落：雨が多く、植物の宝庫") +
 sl("Just south of Kyusyu / is the beautiful island of Yakushima.", "九州のすぐ南に / 美しい島、屋久島がある。") +
 sl("It is covered with many trees / and is full of wildlife.", "そこはたくさんの木におおわれ / 野生生物でいっぱいだ。") +
 sl("[[1:It also receives more rain]] / [[1:than almost any other place]] / on the planet.", "また、より多くの雨が降る / ほとんどどこよりも / 地球上の。") +
 sl("Although it may be dry / in the fall and winter, / local people say / that [[1:on average it rains 35 days a month!]]", "乾燥することもあるが / 秋と冬は、 / 地元の人は言う / 平均すると月に35日雨が降ると！") +
 sl("[[1:The temperature here]] / [[1:is generally higher]] / than in the rest of Japan.", "ここの気温は / ふつうは高い / 日本のほかの地域より。") +
 sl("Thanks to its ( ア ), / Yakushima has been home / [[4:to about 1,900 kinds of plants.]]", "その（ア）のおかげで、 / 屋久島はすみかとなってきた / 約1,900種類の植物の。") +
 sl("And surprisingly, / [[4:40 of those plants]] / [[4:cannot be found anywhere else on Earth.]]", "そしておどろいたことに、 / そのうち40種類は / 地球上のほかのどこにも見つからない。") +
 sl("It is not surprising, therefore, / that the island is sometimes known / as the “Galapagos of Asia.”", "だから、おどろくことではない / その島が時々知られているのは / 「アジアのガラパゴス」として。") +
 para("第2段落：縄文杉") +
 sl("The best example / of Yakushima's natural beauty / is a forest of Japanese cedar trees / located on the highest part of the island.", "いちばん良い例は / 屋久島の自然の美しさの / スギの森だ / 島のいちばん高い所にある。") +
 sl("[[4:The forest became a UNESCO World Heritage site]] / in 1993.", "その森はユネスコ世界遺産になった / 1993年に。") +
 sl("Some of these trees / are more than 1,000 years old / and they are called yakusugi.", "これらの木のいくつかは / 1,000年以上たっていて / 屋久杉と呼ばれる。") +
 sl("The oldest of these, / the Jomon Sugi, / is thought to be over 7,000 years old!", "その中でいちばん古いもの、 / 縄文杉は、 / 7,000年以上たっていると考えられている！") +
 para("第3段落：見学の台と事件") +
 sl("Because of this miracle of nature, / the average number of visitors to the forest / has now reached 300,000 per year.", "この自然の奇跡のために、 / 森を訪れる人の平均の数は / 今では年に30万人に達している。") +
 sl("[[4:They have to walk four or five hours]] / [[4:to see the Jomon Sugi.]]", "4〜5時間歩かなければならない / 縄文杉を見るには。") +
 sl("It is 1,300 meters / above sea level.", "それは1,300メートルだ / 海面から。") +
 sl("There is (イ) a wooden platform / for viewing the tree.", "（イ）木の台がある / その木を見るための。") +
 sl("[[2:It is designed to give them the best view of the tree.]]", "それは見学者に木のいちばん良い眺めを与えるように作られている。") +
 sl("At the same time, / [[2:it protects the tree from damage.]]", "同時に、 / それは木を傷から守る。") +
 sl("Despite this effort, / [[3:in 2005, someone cut a 10-centimeter piece]] / [[3:off the tree.]]", "この努力にもかかわらず、 / 2005年にだれかが10センチの一片を切り取った / その木から。") +
 sl("This shocking act / made many people very angry.", "このショッキングな行いは / 多くの人をとても怒らせた。") +
 para("第4段落：これから") +
 sl("Luckily, / (ウ) such incidents / are very rare.", "幸いなことに、 / （ウ）そのような事件は / とてもまれだ。") +
 sl("If the natural forest of Yakushima / is well protected with care, / [[4:it will continue to inspire]] / [[4:painters, poets and writers.]]", "屋久島の自然の森が / 大切によく守られれば、 / 心を動かし続けるだろう / 画家や詩人や作家の。") +
 sl("And Yakushima will always be known / as the “Galapagos of Asia.”", "そして屋久島はいつも知られるだろう / 「アジアのガラパゴス」として。") +
 note("〔注〕Galapagos ガラパゴス諸島（めずらしい生き物が多い）／cedar スギの仲間／UNESCO ユネスコ／wildlife 野生生物／platform 台／incident 事件／rare まれな／inspire 心を動かす"))

E = Dai("E", "長文読解（説明文：屋久島）",
 asklist([(1, "( ア ) 屋久島の何のおかげ？", "直前の 雨・気温"),
          (2, "(イ) 木の台の目的（2つ）", "It is designed to 〜 ／ it protects 〜"),
          (3, "(ウ) such incidents が指すもの", "直前の段落の事件"),
          (4, "本文と「一致しない」もの", "数字（1,900 と 40）")]) +
 words([("be covered with ～", "カヴァド", "～でおおわれている"), ("wildlife", "ワイルドライフ", "野生生物"), ("receive", "リスィーヴ", "受ける"),
        ("planet", "プラニット", "惑星・地球"), ("on average", "アヴェレッジ", "平均して"), ("temperature", "テンパラチャ", "気温"),
        ("thanks to ～", "サンクス トゥ", "～のおかげで"), ("cedar", "スィーダ", "スギの仲間"), ("World Heritage", "ヘリテッジ", "世界遺産"),
        ("miracle", "ミラクル", "奇跡"), ("visitor", "ヴィズィタ", "訪問者"), ("platform", "プラットフォーム", "台"),
        ("protect", "プロテクト", "守る"), ("damage", "ダメッジ", "傷・被害"), ("despite ～", "ディスパイト", "～にもかかわらず"),
        ("incident", "インスィデント", "事件"), ("rare", "レア", "まれな"), ("inspire", "インスパイア", "心を動かす")]) + E_PASS,
 [
 R(1, "空所(ア)　何のおかげ？",
   "空欄(ア)に入る最も適切な語を選びなさい。" + CH("① discovery", "② luck", "③ space", "④ weather"),
   "「その（ア）のおかげで、屋久島は約1,900種類の植物のすみか」の（ア）。",
   link(1, [("Thanks to its ( ア )", "その（ア）のおかげで", "more rain … rains 35 days a month … temperature is higher", "雨が多い・気温が高い（直前）", "＝", "問題の言葉", "本文の言葉")]),
   "④　weather", [("①", "discovery　発見", "×", "意味が合わない", ""),
                   ("②", "luck　運", "×", "意味が合わない", ""),
                   ("③", "space　空間・宇宙", "×", "意味が合わない", ""),
                   ("④", "weather　天気", "○", "○", "雨・気温 ＝ 天気")],
   bub_="直前の「雨が多い」「気温が高い」を<b>1語でまとめる</b>と weather（天気）。"),
 R(2, "木の台の目的（2つ）",
   "下線部(イ)の設置目的として適切なものを<b>2つ</b>選びなさい。" + CH("① 縄文杉に日当たりの良い場所を提供するため", "② 縄文杉を損傷から保護するため", "③ 観光客がごみを捨てないようにするため", "④ 観光客に縄文杉の最もよい眺めを提供するため", "⑤ 入場料を払った観光客のみが近づけるようにするため", "⑥ 屋久島に住む動物に危害を与えないようにするため"),
   "木の台（platform）が作られた目的。すぐ後ろの2文。",
   link(2, [("目的①", "", "It is designed to give them the best view of the tree.", "いちばん良い眺めを与えるため", "＝", "問題の言葉", "本文の言葉"),
            ("目的②", "", "it protects the tree from damage", "木を傷から守る", "＝", "問題の言葉", "本文の言葉")]),
   "②・④", [("①", "日当たりの良い場所", "×", "ない", ""),
             ("②", "損傷から保護", "○", "○", "protects the tree from damage"),
             ("③", "ごみを捨てさせない", "×", "ない", ""),
             ("④", "最もよい眺め", "○", "○", "the best view of the tree"),
             ("⑤", "入場料を払った人だけ", "×", "ない", ""),
             ("⑥", "動物に危害を与えない", "×", "ない", "")],
   "答えが2つの問題。At the same time（同時に）が「2つ目の目的」の合図。"),
 R(3, "such incidents が指すもの",
   "下線部(ウ)が指すものとして最も適切なものを選びなさい。" + CH("① 縄文杉の見学者が急激に減少するという出来事", "② 観光客が縄文杉の見学中に転倒するという出来事", "③ 観光客が縄文杉を傷つけるという出来事", "④ 大雨の影響で縄文杉を見ることができないという出来事"),
   "such incidents（そのような事件）＝ 前に出た事件。",
   link(3, [("such incidents", "そのような事件", "someone cut a 10-centimeter piece off the tree", "だれかが木を10センチ切り取った", "＝", "問題の言葉", "直前の段落")]),
   "③", [("①", "見学者が急に減る", "×", "逆", "年に30万人に達している"),
          ("②", "見学中に転倒する", "×", "ない", ""),
          ("③", "観光客が縄文杉を傷つける", "○", "○", "cut a piece off the tree"),
          ("④", "大雨で見られない", "×", "ない", "")],
   bub_="such（そのような）は<b>前に出たもの</b>をさす。直前の段落の「木を切り取った事件」。"),
 R(4, "本文と一致しないもの",
   "本文の内容と<b>一致しないもの</b>を選びなさい。" + CH("① 約1,900種、屋久島でしか見られない植物がある。", "② 何時間もかけて高いところに登らなければ、縄文杉を見ることができない。", "③ 世界遺産に登録された杉の森は、屋久島にある。", "④ 屋久島は今後も芸術家たちに影響を与え続けるだろう。"),
   "本文と<b>合わない</b>もの。数字に注意。",
   link(4, [("屋久島でしか見られない植物：約1,900種", "選択肢①", "about 1,900 kinds of plants … 40 of those cannot be found anywhere else", "全部で約1,900種、そのうち屋久島だけは40種", "⇔", "選択肢の言葉", "本文の言葉")]),
   "①", [("①", "屋久島だけの植物が約1,900種", "×", "一部", "1,900種は全部の数。屋久島だけは40種"),
          ("②", "何時間も登らないと見られない", "○", "○", "walk four or five hours・1,300 meters"),
          ("③", "世界遺産の杉の森が屋久島にある", "○", "○", "UNESCO World Heritage site"),
          ("④", "芸術家に影響を与え続ける", "○", "○", "inspire painters, poets and writers")],
   "1,900 と 40 の2つの数字を取りちがえない。", pick="①"),
 ])

# ---------------- 大問F 杉原千畝 ----------------
F_PASS = passage("本文（杉原千畝と「命のビザ」）",
 para("第1段落：生い立ち") +
 sl("Chiune Sugihara was born / on January 1, 1900, / in Yaotsu, Gifu.", "杉原千畝は生まれた / 1900年1月1日に、 / 岐阜県八百津町で。") +
 sl("He did not obey / [[1:his father's ( ア )]] / and chose the Humanities studies.", "彼は従わなかった / 父親の（ア）に / そして人文科学の勉強を選んだ。") +
 sl("Later, / with the support of the Ministry of Foreign Affairs (M.F.A.), / Sugihara studied the Russian language / in Harbin.", "のちに、 / 外務省の支援を受けて、 / 杉原はロシア語を学んだ / ハルビンで。") +
 para("第2段落：1939年、リトアニアへ") +
 sl("[[2:On November 23, 1939,]] / [[2:Sugihara came to Lithuania]] / [[2:to open the Japanese Consulate in Kaunas,]]", "1939年11月23日、 / 杉原はリトアニアに来た / カウナスに日本領事館を開くために、") +
 sl("which became the gateway of new life / for thousands of war refugees.", "そこは新しい人生への入り口になった / 何千人もの戦争難民にとって。") +
 sl("In September 1939, / the Second World War broke out / as Germany and the Soviet Union attacked Poland, / so many Jews could live in Lithuania.", "1939年9月、 / 第二次世界大戦が始まった / ドイツとソ連がポーランドを攻撃して、 / それで多くのユダヤ人がリトアニアに住むことになった。") +
 sl("Lithuania was still an independent country / at that time.", "リトアニアはまだ独立国だった / そのときは。") +
 para("第3段落：ビザを求める難民") +
 sl("Looking for a safer place, / these war refugees in Lithuania / tried to get visas / to foreign countries.", "もっと安全な場所を求めて、 / リトアニアの戦争難民たちは / ビザを得ようとした / 外国への。") +
 sl("In June 1940, / the Soviet Union occupied Lithuania / and Nazi Germany got the major part of Europe.", "1940年6月、 / ソ連がリトアニアを占領し / ナチスドイツがヨーロッパの大部分を手に入れた。") +
 sl("Reaching Japan / via the Soviet Union / was the only way to survive / for these war refugees.", "日本へたどり着くことが / ソ連を通って / 生きのびるただ1つの方法だった / これらの難民にとって。") +
 sl("Jan Zwartendijk, / Dutch Honorary Consul in Lithuania, / issued over 2,300 visas / to the island of Curacao.", "ヤン・ズヴァルテンディクは、 / リトアニアのオランダ名誉領事で、 / 2,300枚以上のビザを出した / キュラソー島への。") +
 sl("Also, / hundreds of refugees requested Sugihara / to get transit visa to Japan.", "また、 / 何百人もの難民が杉原に頼んだ / 日本の通過ビザを出してほしいと。") +
 sl("He responded to their hope.", "彼はその願いにこたえた。") +
 para("第4段落：日本政府の条件") +
 sl("The Japanese government was neutral / towards Jewish problems / at that time. 【A】", "日本政府は中立だった / ユダヤ人の問題に対して / 当時。【A】") +
 sl("[[3:To get a transit visa, / each person had to have enough means / to live in Japan.]] 【B】", "通過ビザを得るには、 / 一人ひとりが十分なお金を持っていなければならなかった / 日本で暮らすための。【B】") +
 sl("Sugihara talked to the Japanese Ministry of Foreign Affairs / several times. 【C】", "杉原は日本の外務省と話し合った / 何度も。【C】") +
 sl("The minister consistently replied / that everyone has to have a visa / for a third country. 【D】", "大臣はいつも答えた / 全員がビザを持っていなければならないと / 第三国への。【D】") +
 para("第5段落：手書きのビザ") +
 sl("[[4:After the occupation of Lithuania, / the Soviet Union ordered]] / [[4:the immediate closing of all foreign offices in Kaunas.]]", "リトアニアを占領したあと、 / ソ連は命じた / カウナスのすべての外国の役所をすぐ閉じるよう。") +
 sl("In (イ) such a situation, / Sugihara was in a hurry / to issue as many visas as possible.", "（イ）そのような状況で、 / 杉原は急いだ / できるだけ多くのビザを出そうと。") +
 sl("During July-August 1940, / he issued 2,193 [[5:hand written visas]] / while working 18 hours per day / in the Japanese consulate.", "1940年7月〜8月の間に、 / 彼は2,193枚の手書きのビザを出した / 1日18時間働きながら / 日本領事館で。") +
 sl("Sugihara filled in visas / just before the Kaunas-Berlin train / left for Germany.", "杉原はビザを書き続けた / カウナス発ベルリン行きの列車が / ドイツへ出発する直前まで。") +
 sl("He threw the signed visas / through the train window.", "彼はサインしたビザを投げた / 列車の窓から。") +
 sl("The exact number of issued visas / is unknown.", "出したビザの正確な数は / わかっていない。") +
 sl("Around 6,000 people, / mostly Polish Jews, / used them.", "約6,000人が、 / ほとんどはポーランドのユダヤ人で、 / それを使った。") +
 sl("Some refugees reached safe countries / during the Second World War, / but many of them lived in Shanghai / until May 1945.", "安全な国にたどり着いた難民もいた / 第二次世界大戦中に、 / でも多くは上海で暮らした / 1945年5月まで。") +
 sl("After WWII, / many settled in USA / and other countries.", "第二次世界大戦のあと、 / 多くはアメリカに住みついた / そしてほかの国に。") +
 para("第6段落：その後") +
 sl("In 1969, / Sugihara visited Israel / with his youngest son Nobuki.", "1969年、 / 杉原はイスラエルを訪れた / 末の息子の伸生と。") +
 sl("They met many Jews / who were saved by Sugihara.", "2人は多くのユダヤ人に会った / 杉原に救われた。") +
 sl("Sugihara died / on July 31, 1986.", "杉原は亡くなった / 1986年7月31日に。") +
 note("〔注〕Humanities 人文科学／the Ministry of Foreign Affairs 外務省／Harbin ハルビン／Lithuania リトアニア／Consulate 領事館／refugee 難民／the Soviet Union ソ連／Jews ユダヤ人／occupy 占領する／Dutch Honorary Consul オランダ名誉領事／Curacao キュラソー島／neutral 中立の"))

F = Dai("F", "長文読解（伝記：杉原千畝）",
 asklist([(1, "( ア ) 父親の何に従わなかった？", "人文科学を選んだ ＝ 父の希望とちがう"),
          (2, "1939年の出来事", "1939 と書いてある文"),
          (3, "「多くの難民はこの条件を満たさなかった」の位置", "this requirement ＝ 条件の文のすぐ後ろ"),
          (4, "(イ) such a situation が指すもの", "直前の文"),
          (5, "杉原について「一致しない」もの", "手書き・列車・イスラエル"),
          (6, "タイトル", "全体で言いたいこと")]) +
 words([("obey", "オベイ", "従う"), ("will", "ウィル", "意志・希望"), ("support", "サポート", "支援"), ("consulate", "カンスレット", "領事館"),
        ("gateway", "ゲイトウェイ", "入り口"), ("refugee", "レフュジー", "難民"), ("break out", "ブレイク アウト", "（戦争が）始まる"),
        ("independent", "インディペンデント", "独立した"), ("visa", "ヴィーザ", "ビザ（入国許可証）"), ("occupy", "アキュパイ", "占領する"),
        ("survive", "サヴァイヴ", "生きのびる"), ("issue", "イシュー", "発行する"), ("request", "リクエスト", "頼む"),
        ("transit", "トランズィット", "通過"), ("requirement", "リクワイアメント", "条件"), ("means", "ミーンズ", "お金・財産"),
        ("situation", "スィチュエイション", "状況"), ("in a hurry", "イン ア ハリー", "急いで"), ("hand written", "ハンド リトゥン", "手書きの"),
        ("settle", "セトル", "住みつく")]) + F_PASS,
 [
 R(1, "空所(ア)　父親の何？",
   "空欄(ア)に入る最も適切な語を選びなさい。" + CH("① brain", "② memory", "③ story", "④ will"),
   "「父親の（ア）に従わず、人文科学の勉強を選んだ」の（ア）。",
   link(1, [("did not obey his father's ( ア )", "父親の（ア）に従わなかった", "chose the Humanities studies", "（自分で）人文科学を選んだ", "→", "問題の言葉", "本文の言葉")]),
   "④　will", [("①", "brain　脳", "×", "意味が合わない", ""),
               ("②", "memory　記憶", "×", "意味が合わない", ""),
               ("③", "story　話", "×", "意味が合わない", ""),
               ("④", "will　意志・希望", "○", "○", "父の希望に従わず自分で選んだ")],
   "will は「〜するだろう」だけではない。名詞で<b>意志・希望</b>。obey（従う）と組むのは will。"),
 R(2, "1939年の出来事",
   "1939年の出来事として最も適切なものを選びなさい。" + CH("① 日本がリトアニア国カウナス市に領事館をつくった。", "② リトアニアがソビエト連邦に侵攻し第二次世界大戦が勃発した。", "③ リトアニアは当時ソビエト連邦の一部であった。", "④ ドイツが武力でリトアニアを含むヨーロッパの大半を侵略した。"),
   "本文で 1939 と書いてある文をさがす。",
   link(2, [("1939年", "", "On November 23, 1939, Sugihara came to Lithuania to open the Japanese Consulate in Kaunas", "1939年11月、カウナスに日本領事館を開くために来た", "＝", "問題の言葉", "本文の言葉")]),
   "①", [("①", "日本がカウナスに領事館をつくった", "○", "○", "to open the Japanese Consulate in Kaunas"),
          ("②", "リトアニアがソ連に侵攻し大戦が始まった", "×", "人", "攻撃したのはドイツとソ連、相手はポーランド"),
          ("③", "リトアニアはソ連の一部", "×", "逆", "still an independent country（まだ独立国）"),
          ("④", "ドイツがヨーロッパの大半を侵略", "×", "時", "1940年6月のこと")],
   "④は1940年の出来事。<b>年号を本文と照らす</b>。"),
 R(3, "文を入れる位置",
   "次の文は本文中の【A】〜【D】のどこに補うのが適切か。【A】は①、【B】は②、【C】は③、【D】は④。<br>However, the majority of refugees did not meet this requirement.",
   "「しかし、難民の大部分は<b>この条件</b>を満たしていなかった」が入る場所。",
   link(3, [("this requirement", "この条件", "each person had to have enough means to live in Japan", "日本で暮らす十分なお金を持っていなければならない（条件）", "＝", "入れる文", "【B】の直前")]) +
   flow("条件：お金が必要", "【B】<b>しかし多くは満たさない</b>", "杉原が外務省と何度も話し合う"),
   "②　【B】", [("①", "【A】", "×", "話に合わない", "まだ条件が出ていない"),
                ("②", "【B】", "○", "順", "条件 → でも満たさない → だから話し合う"),
                ("③", "【C】", "×", "話に合わない", ""),
                ("④", "【D】", "×", "話に合わない", "")],
   "this（この）がさすものが<b>すぐ前</b>にある場所をさがす。"),
 R(4, "such a situation が指すもの",
   "下線部(イ)が指すものとして最も適切なものを選びなさい。" + CH("① ドイツがリトアニアを侵略している状況", "② リトアニアから多くのユダヤ人が脱出し労働力が減っている状況", "③ ソビエト連邦より各国の外務省にカウナスから退去命令が出ている状況", "④ 日本政府より早急にドイツに移動するよう命令が出ている状況"),
   "such a situation（そのような状況）＝ 直前の文の内容。",
   link(4, [("such a situation", "そのような状況", "the Soviet Union ordered the immediate closing of all foreign offices in Kaunas", "ソ連がカウナスの外国の役所をすぐ閉じるよう命じた", "＝", "問題の言葉", "直前の文")]),
   "③", [("①", "ドイツがリトアニアを侵略", "×", "人", "占領したのはソ連"),
          ("②", "労働力が減っている", "×", "ない", ""),
          ("③", "ソ連から退去命令が出ている", "○", "○", "ordered the immediate closing"),
          ("④", "日本政府からドイツへ移動の命令", "×", "ない", "")],
   bub_="役所がすぐ閉じられる → 時間がない → だから「急いで」ビザを出した。"),
 R(5, "杉原について一致しないもの",
   "杉原千畝について<b>一致しないもの</b>を選びなさい。" + CH("① 日本政府からはビザの発給が認められなかったが、ビザを発給し続けた。", "② 寝る間も惜しんでタイピングでビザを書き続けた。", "③ 電車でカウナスを離れる直前までビザを書き続けた。", "④ 第二次世界大戦後にイスラエルに行き、彼が救った人と実際に対面した。"),
   "本文と<b>合わない</b>もの。",
   link(5, [("タイピングでビザを書いた", "選択肢②", "hand written visas", "手書きのビザ", "⇔", "選択肢の言葉", "本文の言葉")]),
   "②", [("①", "政府に認められなくても発給", "○", "○", "大臣は第三国のビザが必要と答え続けた"),
          ("②", "タイピングで書き続けた", "×", "逆", "hand written（手書き）"),
          ("③", "列車が出る直前まで書いた", "○", "○", "just before the … train left"),
          ("④", "戦後イスラエルで救った人に会った", "○", "○", "In 1969 … met many Jews")],
   "「寝る間も惜しんで」（1日18時間）は合っている。ちがうのは「タイピング」の部分だけ。", pick="②"),
 R(6, "本文のタイトル",
   "本文のタイトルとして最も適切なものを選びなさい。" + CH("① The Beginning and End of World War II", "② The History of Jews in Europe", "③ Escaping from Nazi Germany", "④ ‘Visas for Life’ and the Bond for Humanity"),
   "文章<b>全体</b>（杉原千畝がしたこと）に合うタイトル。",
   tbl(["段落", "内容"], [["1", "杉原の生い立ち"], ["2〜4", "難民がビザを求める・条件"], ["5", "{{手書きのビザで多くの命を救う}}"], ["6", "救った人たちとの再会"]]),
   "④", [("①", "第二次世界大戦の始まりと終わり", "×", "一部", "背景として出るだけ"),
          ("②", "ヨーロッパのユダヤ人の歴史", "×", "一部", ""),
          ("③", "ナチスドイツからの脱出", "×", "一部", "杉原の話が入っていない"),
          ("④", "「命のビザ」と人類のきずな", "○", "全体", "杉原の行いと再会")],
   "主人公（杉原）がいないタイトルは×。"),
 ])

# ---------------- 大問G 太陽の木 ----------------
G_PASS = passage("本文（太陽の木）",
 para("場面1：おばあさんと太陽の木") +
 sl("Once upon a time, / there lived an old woman / in a small house near the woods.", "昔むかし、 / おばあさんが住んでいた / 森の近くの小さな家に。") +
 sl("She had a pet bird. / The bird said to the people in the village, / “Good-day.” / The bird was liked by everyone.", "彼女はペットの鳥を飼っていた。 / その鳥は村の人に言った、 / 「こんにちは」と。 / 鳥はみんなに好かれていた。") +
 sl("The house was full / of bright and warm light.", "家は満ちていた / 明るく温かい光で。") +
 sl("But the light didn't come from the sun. / It came from an apple tree.", "でもその光は太陽から来たのではない。 / リンゴの木から来ていた。") +
 sl("(ア) The tree stood / by the door of her house.", "（ア）その木は立っていた / 家の戸口のそばに。") +
 sl("[[1:All the year round,]] / this tree was covered / with white flowers and gold apples.", "一年中、 / この木はおおわれていた / 白い花と金色のリンゴで。") +
 sl("[[1:They always gave out wonderful warmth and sunlight.]]", "それらはいつもすばらしい温かさと日の光を出していた。") +
 sl("So the tree was called / the Sun Tree.", "だからその木は呼ばれた / 太陽の木と。") +
 sl("But the land of the old woman's house / belonged to the king.", "でもおばあさんの家の土地は / 王様のものだった。") +
 sl("When the king heard of her Sun Tree, / he visited her house.", "王様は太陽の木のことを聞くと、 / 彼女の家を訪ねた。") +
 sl("He shouted, / “[[2:How ( イ ) this tree is!]] / [[2:I want this tree.]]", "王様は叫んだ、 / 「この木はなんと（イ）なのだ！ / この木がほしい。") +
 sl("Tomorrow, / this tree will be carried away / by my strong men.”", "明日、 / この木は運び出される / 私の力の強い家来たちによって。」") +
 para("場面2：王様は木を持って行くと言う") +
 sl("“Oh, King,” said the old woman. / “The Sun Tree is mine. / I have taken care of the tree / since I planted it.”", "「ああ、王様」とおばあさんは言った。 / 「太陽の木は私のものです。 / 木の世話をしてきました / 植えたときから。」") +
 sl("“But it is on my land,” said the king. / “So it is my tree. / It isn't yours.”", "「だがそれは私の土地にある」と王様は言った。 / 「だから私の木だ。 / おまえのものではない。」") +
 sl("The old woman said, / “It can't live in another place. / Please take one of the seeds.”", "おばあさんは言った、 / 「ほかの場所では生きられません。 / 種を1つお持ちください。」") +
 sl("The king said, / “All right. / I am going to take a seed / from a gold apple.", "王様は言った、 / 「よろしい。 / 種をもらっていこう / 金のリンゴから。") +
 sl("But when the seed won't grow, / I'll send my men / to get the tree.”", "だが種が育たなかったら、 / 家来を送る / 木を取りに。」") +
 sl("When he came back, / he called the best gardener in the country.", "城に帰ると、 / 王様は国でいちばんの庭師を呼んだ。") +
 sl("The king said to him, / “Plant this seed / and take good care of it.”", "王様は彼に言った、 / 「この種を植えて / よく世話をせよ。」") +
 sl("The best gardener planted the seed / and watered it every day. / But it didn't grow.", "いちばんの庭師は種を植え / 毎日水をやった。 / でも育たなかった。") +
 para("場面3：木は城へ、おばあさんは種を1つ") +
 sl("So early one morning, / some strong men of the king's / came to the old woman / to bring the Sun Tree to the king's palace.", "そこである朝早く、 / 王様の力の強い家来たちが / おばあさんの所に来た / 太陽の木を城へ運ぶために。") +
 sl("The old woman said to them, / “Please give one seed to me.” / They gave only one seed to her.", "おばあさんは彼らに言った、 / 「種を1つください。」 / 彼らは種を1つだけ彼女にあげた。") +
 sl("〔 ウ 〕（4つの文が入る）", "〔ウ〕") +
 sl("But [[4:the Sun Tree in the palace]] / [[4:was soon dead.]]", "でも城の太陽の木は / すぐにかれてしまった。") +
 sl("One morning, / the king knew / that the old woman had a new Sun Tree.", "ある朝、 / 王様は知った / おばあさんが新しい太陽の木を持っていると。") +
 sl("Early that afternoon, / he rode to her house / and saw her new Sun Tree.", "その日の午後早く、 / 王様は馬で彼女の家へ行き / 新しい太陽の木を見た。") +
 sl("He thought, / “[[4:The Sun Tree needs this land to grow on.]]”", "王様は思った、 / 「太陽の木はこの土地でないと育たないのだ。」") +
 sl("So he said to her, / “(エ) I am going to build a big house here / and live in it.", "それで王様は彼女に言った、 / 「（エ）ここに大きな家を建てて / そこに住むことにする。") +
 sl("In a few months, / you must find another home.”", "数か月のうちに、 / おまえはほかの家を見つけなければならない。」") +
 sl("“I have lived here for many years,” / said the old woman. / “I can't leave my Sun Tree.”", "「ここに何年も住んできました」 / とおばあさんは言った。 / 「太陽の木から離れられません。」") +
 sl("“It is my Sun Tree,” / shouted the king.", "「私の太陽の木だ」 / と王様は叫んだ。") +
 para("場面4：おばあさんは引っこす") +
 sl("Then the old woman said, / “May I carry a seed with me?”", "そこでおばあさんは言った、 / 「種を1つ持って行ってもいいですか？」") +
 sl("“Not one seed,” / answered the king.", "「種1つもだめだ」 / と王様は答えた。") +
 sl("The old woman had to move away.", "おばあさんは引っこさなければならなかった。") +
 sl("One of her friends / made a new little house for her / near his own house. / She thanked him very much.", "友達の1人が / 彼女に新しい小さな家を作った / 自分の家の近くに。 / 彼女はとても感謝した。") +
 sl("On that day of her moving to the new house, / the neighbors came to help her.", "新しい家へ引っこす日、 / 近所の人たちが手伝いに来た。") +
 sl("On the way to her new house, / the pet bird came out of the cage / and flew to the king.", "新しい家へ行くとちゅう、 / ペットの鳥がかごから出て / 王様の所へ飛んで行った。") +
 sl("The bird said, / “Just a moment. / You must not build your house here. / ( オ )”", "鳥は言った、 / 「ちょっと待って。 / ここに家を建ててはいけません。 / （オ）」") +
 sl("But the king / didn't take the bird's advice.", "でも王様は / 鳥の忠告を聞かなかった。") +
 para("場面5：太陽の木が飛んでいく") +
 sl("In early spring, / the king's house was built / and he decided to hold a party.", "春の初め、 / 王様の家が建ち / 王様はパーティーを開くことにした。") +
 sl("On that day, / all the noble people in the country / wore their best dresses / and came to his party.", "その日、 / 国中の身分の高い人たちが / いちばん良い服を着て / パーティーに来た。") +
 sl("When they reached the house, / he showed them many large rooms. / The rooms were bright / with the light from the Sun Tree.", "彼らが家に着くと、 / 王様はたくさんの大きな部屋を見せた。 / 部屋は明るかった / 太陽の木の光で。") +
 sl("When the party began, / suddenly a girl shouted, / “What a strange tree! / Look! It can walk and jump!”", "パーティーが始まると、 / 突然、女の子が叫んだ、 / 「なんて不思議な木！ / 見て！歩いて跳ねている！」") +
 sl("Everyone looked and cried, / “The tree is going out of the garden. / It is flying high up in the sky.”", "みんなが見て叫んだ、 / 「木が庭から出て行く。 / 空高く飛んでいる。」") +
 sl("It looked like a big bird. / It flew farther and farther.", "それは大きな鳥のように見えた。 / どんどん遠くへ飛んだ。") +
 sl("At last, / [[5:the tree stopped in front of the old woman's new little house.]] / [[5:The Sun Tree grew there.]]", "ついに、 / 木はおばあさんの新しい小さな家の前で止まった。 / 太陽の木はそこで育った。") +
 sl("This time, / the king didn't send his men / to take the tree away.", "今度は、 / 王様は家来を送らなかった / 木を取りに。") +
 sl("[[6:He knew that everything on his land / wasn't his own.]]", "王様は、自分の土地にあるものがすべて / 自分のものではないとわかったのだ。") +
 note("〔注〕noble 身分の高い／belong to ～ ～のものである／gardener 庭師／palace 宮殿・城"))

G = Dai("G", "長文読解（物語：太陽の木）",
 asklist([(1, "(ア) The tree はどんな木？", "All the year round ／ gave out warmth"),
          (2, "( イ ) How ＿ this tree is!", "このあと I want this tree"),
          (3, "〔ウ〕4つの文の順番", "種を植える → 芽 → 育つ → 新しい木"),
          (4, "(エ) ここに家を建てる理由", "直前の He thought"),
          (5, "( オ ) 鳥の忠告", "最後に木が飛んで行く"),
          (6, "本文と「一致しない」もの", "王様が木を見て思ったこと")]) +
 words([("once upon a time", "ワンス アポン ア タイム", "昔むかし"), ("woods", "ウッズ", "森"), ("all the year round", "オール ザ イア ラウンド", "一年中"),
        ("be covered with ～", "カヴァド", "～でおおわれる"), ("give out ～", "ギヴ アウト", "～を出す"), ("warmth", "ウォームス", "温かさ"),
        ("belong to ～", "ビロング トゥ", "～のものである"), ("carry away", "キャリ アウェイ", "運び去る"), ("take care of ～", "テイク ケア オヴ", "～の世話をする"),
        ("seed", "スィード", "種"), ("gardener", "ガードナ", "庭師"), ("water", "ウォータ", "水をやる"), ("palace", "パレス", "宮殿・城"),
        ("move away", "ムーヴ アウェイ", "引っこす"), ("neighbor", "ネイバ", "近所の人"), ("advice", "アドヴァイス", "忠告"),
        ("noble", "ノウブル", "身分の高い"), ("farther", "ファーザ", "もっと遠くへ")]) + G_PASS,
 [
 R(1, "(ア) The tree はどんな木？",
   "下線部(ア)の説明として正しいものを選びなさい。" + CH("① 一年中不思議な暖かさと光を放つ木", "② 一年中金色の花を咲かせ枯れることがない木", "③ 一年の限られた時期にのみ金色の林檎が成る木", "④ 一年の限られた時期にのみ白い花と赤い林檎が成る木"),
   "その木の説明（すぐ後ろの2文）。",
   link(1, [("一年中・暖かさと光", "選択肢①", "All the year round … They always gave out wonderful warmth and sunlight.", "一年中、いつもすばらしい温かさと日の光を出した", "＝", "選択肢の言葉", "本文の言葉")]),
   "①", [("①", "一年中、暖かさと光を出す", "○", "○", "All the year round … warmth and sunlight"),
          ("②", "一年中、金色の花", "×", "一部", "花は白、金色はリンゴ"),
          ("③", "限られた時期だけ金のリンゴ", "×", "逆", "一年中"),
          ("④", "限られた時期だけ白い花と赤いリンゴ", "×", "逆", "一年中・リンゴは金色")],
   "色の組み合わせに注意：花は<b>白</b>、リンゴは<b>金色</b>。"),
 R(2, "空所(イ)　How ＿ this tree is!",
   "空欄(イ)に入る最も適切な語を選びなさい。" + CH("① dangerous", "② small", "③ terrible", "④ wonderful"),
   "「この木はなんと（イ）なのだ！この木がほしい」の（イ）。",
   link(2, [("How ( イ ) this tree is!", "なんと（イ）な木だ", "I want this tree.", "この木がほしい（すぐ後ろ）", "→", "問題の言葉", "すぐ後ろ")]),
   "④　wonderful", [("①", "dangerous　危険な", "×", "意味が合わない", "危険ならほしがらない"),
                    ("②", "small　小さい", "×", "意味が合わない", ""),
                    ("③", "terrible　ひどい", "×", "意味が合わない", ""),
                    ("④", "wonderful　すばらしい", "○", "○", "ほしくなる → ほめ言葉")],
   bub_="How 〜 S V! ＝「なんと〜だろう！」（感嘆文）。すぐ後ろの「ほしい」がヒント。"),
 R(3, "〔ウ〕4つの文の順番",
   "〔ウ〕には次の4つの文が入る。最も適切な順番を選びなさい。<br>ア After a few days, a little tree came up from the earth.　イ At last, it grew into another fine new Sun Tree.<br>ウ It grew and grew.　エ She planted it and watered it every day." +
   CH("① ア-イ-ウ-エ", "② ア-エ-ウ-イ", "③ ウ-ア-エ-イ", "④ ウ-エ-ア-イ", "⑤ エ-ア-ウ-イ", "⑥ エ-イ-ア-ウ"),
   "種を1つもらったあとの話の順番。",
   flow("エ 種を植えて水やり", "ア 数日後、芽が出る", "ウ どんどん育つ", "イ ついに新しい太陽の木に") +
   '<div class="small">ヒントの言葉：エの <b>it</b> ＝ 直前の one seed／ア <b>After a few days</b>／イ <b>At last</b>（ついに＝最後）</div>',
   "⑤　エ-ア-ウ-イ", [("⑤", "エ → ア → ウ → イ", "○", "順", "植える → 芽 → 育つ → 完成")],
   "At last（ついに）の文は<b>最後</b>。植える前に芽は出ない。"),
 R(4, "(エ) 家を建てる理由",
   "下線部(エ)の理由として最も適切なものを選びなさい。" + CH("① 木はおばあさんの家の土壌でしか育たないと思ったから", "② おばあさんが言うことをきかないため追い出そうと思ったから", "③ 庭師の実力不足により王宮で木を育てることを失敗したから", "④ 木を他人に渡さず自分の身内にあげようと思ったから"),
   "王様が「ここに大きな家を建てて住む」と言った理由。",
   link(4, [("家を建てる理由", "", "He thought, “The Sun Tree needs this land to grow on.”", "太陽の木はこの土地でないと育たない", "＝", "問題の言葉", "直前の文")]),
   "①", [("①", "この土地でしか育たないと思った", "○", "○", "needs this land to grow on"),
          ("②", "言うことをきかないので追い出す", "×", "ない", ""),
          ("③", "庭師の実力不足", "×", "一部", "城の木がかれたのは事実だが、理由は「この土地が必要」"),
          ("④", "身内にあげる", "×", "ない", "自分が住むと言っている")],
   bub_="So（だから）の前に理由がある。He thought の中身を読む。"),
 R(5, "空所(オ)　鳥の忠告",
   "空欄(オ)に入る最も適切なものを選びなさい。" + CH("① The Sun Tree will always need help.", "② The Sun Tree will be brighter than expected.", "③ The Sun Tree won't be bright any more.", "④ The Sun Tree won't live with you."),
   "「ここに家を建ててはいけません。（オ）」の（オ）。",
   link(5, [("( オ )", "鳥の言葉", "the tree stopped in front of the old woman's new little house", "木は飛んで行き、おばあさんの新しい家の前で止まった（結末）", "→", "（　）", "物語の結末")]),
   "④", [("①", "太陽の木はいつも助けが必要", "×", "ない", ""),
          ("②", "思ったより明るくなる", "×", "話に合わない", "建ててはいけない理由にならない"),
          ("③", "もう明るくならない", "×", "一部", "明るさの話ではなく、木が去った"),
          ("④", "太陽の木はあなたとは暮らさない", "○", "○", "木は王様の家から飛んで行った")],
   "忠告の中身は<b>結末</b>で本当になる。木は王様の所から出て行った → ④。"),
 R(6, "本文と一致しないもの",
   "本文の内容と<b>一致しないもの</b>を選びなさい。" + CH("① The old woman lived in a warm and bright house near the forests with the pet.", "② When the king saw the Sun Tree, he thought it would be more expensive.", "③ The king thought the Sun Tree was his because it was on his land.", "④ The king took the Sun Tree and did not give the old woman the Sun Tree's seed.", "⑤ The king finally gave up the Sun Tree to realize that not everything was his own."),
   "本文と<b>合わない</b>もの。",
   link(6, [("he thought it would be more expensive", "選択肢②：もっと高くなると思った", "How wonderful this tree is! I want this tree.", "なんとすばらしい木だ！ほしい", "⇔", "選択肢の言葉", "本文の言葉")]),
   "②", [("①", "ペットと森の近くの明るく温かい家に住んでいた", "○", "○", "near the woods・bright and warm light"),
          ("②", "王様は木がもっと高価になると思った", "×", "ない", "値段の話はどこにもない"),
          ("③", "自分の土地にあるから自分の木だと思った", "○", "○", "it is on my land. So it is my tree."),
          ("④", "木を取り上げ、種をあげなかった", "○", "○", "“Not one seed,” answered the king."),
          ("⑤", "すべてが自分のものではないとわかり、あきらめた", "○", "○", "He knew that everything … wasn't his own.")],
   "④は、家来が1つ種をくれた場面もあるが、引っこしのとき王様は「種1つもだめだ」と言った。値段の話がまったくない②がはっきり×。", pick="②"),
 ])
