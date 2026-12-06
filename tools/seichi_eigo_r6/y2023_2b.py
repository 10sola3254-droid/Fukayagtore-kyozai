# -*- coding: utf-8 -*-
# 2023年度 正智深谷 第2回 英語　大問F〜H（長文）
from sg import *

ORD = lambda *o: "<br>" + "　".join(o)

# ---------------- 大問F 小笠原諸島 ----------------
F_PASS = passage("本文（小笠原諸島）",
 para("第1段落：行き方と場所") +
 sl("Just a hop, skip and a 24-hour ferry ride / from mainland Tokyo, / you will find the Ogasawara Islands.", "ほんのひとっ飛び、つまりフェリーで24時間 / 東京の本土から、 / 小笠原諸島がある。") +
 sl("[[5:It is the only way / to go to Tokyo's island paradise.]]", "それが唯一の方法だ / 東京の島の楽園へ行く。") +
 sl("The Ogasawara Islands, / also known in English as the Bonin Islands, / are a chain of volcanic islands / in the Pacific Ocean, / about 1000 kilometers south of Tokyo.", "小笠原諸島は、 / 英語ではボニン諸島としても知られ、 / 火山島の連なりだ / 太平洋の、 / 東京の約1000キロ南の。") +
 sl("Only the two largest islands, / Chichijima (Father Island) and Hahajima (Mother Island) / are inhabited.", "一番大きい2つの島だけ、 / 父島と母島に / 人が住んでいる。") +
 para("第2段落：気候と楽しみ") +
 sl("Located on a similar geographical latitude as Okinawa, / the Ogasawara Islands offer a subtropical climate / with warm temperatures year around.", "沖縄と同じくらいの緯度にあり、 / 小笠原諸島は亜熱帯の気候だ / 1年中あたたかい。") +
 sl("[[1:The islands attract visitors / with their remoteness, relaxed hospitality, / beautiful beaches, coral reefs / and jungle covered hills.]]", "島々は訪れる人をひきつける / 遠さ、くつろいだおもてなし、 / 美しい海岸、サンゴ礁、 / ジャングルにおおわれた丘で。") +
 sl("They also offer various outdoor activities / such as ( ア ).", "またいろいろな野外活動もできる / （ア）のような。") +
 sl("The best time to go is early summer (June/July), / just before the tourist season kicks in / and when the weather is superb.", "行くのに一番良い時期は初夏（6・7月）だ、 / 観光シーズンが始まる直前で / 天気がすばらしいとき。") +
 sl("[[1:But even if you make it out as early as late-March / it should be warm enough / to swim in the sea / and relax on the beach.]]", "しかし3月下旬という早い時期に行っても / 十分あたたかいはずだ / 海で泳ぎ / 浜辺でくつろぐのに。") +
 para("第3段落：独特の生き物") +
 sl("[[2:Because the Ogasawara Islands were never connected / to the Japanese mainland or any continent, / they feature many unique plants and animals / that are only found here,]] / including various birds, insects and crabs.", "小笠原諸島は一度もつながったことがないので / 日本の本土やどの大陸とも、 / 多くの独特な植物や動物がいる / ここでしか見られない、 / いろいろな鳥、虫、カニなど。") +
 sl("[[2:In order to maintain the unique environment, / visitors must pay attention / not to import any seeds or alien species to the islands]] / [[2:and refrain from collecting or otherwise harming / the local plants and wildlife.]]", "その独特な環境を守るために、 / 訪れる人は注意しなければならない / 島に種や外来種を持ちこまないように / そして集めたり傷つけたりしないように / 地元の植物や野生生物を。") +
 sl("For this reason, / <u>camping and off-trail hiking / are strictly prohibited / throughout the islands</u>.", "この理由で、 / キャンプや道をはずれたハイキングは / きびしく禁止されている / 島じゅうで。") +
 para("第4段落：名前と歴史") +
 sl("[[5:The name ‘Ogasawara’ comes from Ogasawara Sadato / who falsely claimed in 1727 / that his ancestors discovered the islands,]] / but later his fraud became / the official name of the islands.", "「小笠原」という名前は小笠原貞任から来ている / 1727年に偽って主張した / 祖先が島を発見したと、 / しかしのちに彼の偽りが / 島の正式な名前になった。") +
 sl("In 1876 / <u>the Ogasawara Islands became Japanese territory</u>, / [[3:although they were controlled by the US military / for 23 years / after World War II ended in 1945.]]", "1876年に / 小笠原諸島は日本の領土になった、 / ただしアメリカ軍に支配された / 23年間 / 1945年に第二次世界大戦が終わったあと。") +
 sl("They became a UNESCO World Heritage Site / in 2011.", "ユネスコ世界遺産になった / 2011年に。") +
 para("第5段落：ちょっとした不便") +
 sl("The remoteness of the islands / comes with a few minor inconveniences.", "島が遠いことには / ちょっとした不便がいくつかある。") +
 sl("[[4:Only a small number of hotels and shops accepts credit cards;]] / ( エ ), / [[4:cash withdrawal is possible / through the postal ATMs.]]", "クレジットカードが使えるホテルや店は少ない。 / （エ）、 / 現金の引き出しはできる / 郵便局の ATM で。") +
 sl("[[5:Cell phone coverage is mostly limited / to the populated areas of Chichijima and Hahajima.]]", "携帯電話の電波はほとんど限られる / 父島と母島の人が住む地域に。") +
 sl("Internet access is also available / at the visitor center / and most of the shops and hotels on Chichijima.", "インターネットも使える / ビジターセンターや / 父島のほとんどの店やホテルで。") +
 note("〔注〕inhabited 人が住んでいる／geographical latitude 地理緯度／subtropical 亜熱帯の／remoteness 遠さ／coral reef サンゴ礁／alien species 外来種／refrain from 〜 〜をひかえる／falsely 偽って／fraud 偽り／territory 領土／withdrawal 引き出し"))

F = Dai("F", "長文読解（説明文：小笠原諸島）",
 asklist([(1, "空所( ア ) どんな野外活動？", "あたたかい・海・ジャングル"),
          (2, "下線部(イ) 禁止の理由：適切で「ない」もの", "For this reason ＝ 直前"),
          (3, "下線部(ウ) 日本に復帰した年", "1945年＋23年"),
          (4, "空所( エ )", "カードは使えない ⇔ 現金はおろせる"),
          (5, "本文と一致するもの", "唯一の方法")]) +
 words([("ferry", "フェリ", "フェリー"), ("mainland", "メインランド", "本土"), ("volcanic", "ヴァルキャニック", "火山の"),
        ("inhabited", "インハビティッド", "人が住んでいる"), ("climate", "クライメット", "気候"), ("attract", "アトラクト", "ひきつける"),
        ("activity", "アクティヴィティ", "活動"), ("continent", "カンティネント", "大陸"), ("unique", "ユーニーク", "独特の"),
        ("maintain", "メインテイン", "保つ"), ("import", "インポート", "持ちこむ"), ("prohibit", "プロヒビット", "禁止する"),
        ("ancestor", "アンセスタ", "祖先"), ("discover", "ディスカヴァ", "発見する"), ("territory", "テリトーリ", "領土"),
        ("control", "コントロウル", "支配する"), ("inconvenience", "インコンヴィーニェンス", "不便"), ("accept", "アクセプト", "受けつける")]) + F_PASS,
 [
 R(1, "空所(ア)　どんな野外活動？",
   "空欄(ア)に入る最も適切な語句を選びなさい。" + CH("① snorkeling, swimming with dolphins, and hiking", "② sea kayaking, diving and snowboarding", "③ surfing, skiing, and whale watching", "④ glacial trekking, ice skating, and visiting hot springs"),
   "小笠原でできる野外活動。島は1年中<b>あたたかい</b>。",
   link(1, [("( ア )", "野外活動", "subtropical climate with warm temperatures … beautiful beaches, coral reefs and jungle covered hills", "亜熱帯であたたかい … 海岸・サンゴ礁・ジャングルの丘", "→", "問題の言葉", "本文の言葉")]),
   "①", [("①", "シュノーケル・イルカと泳ぐ・ハイキング", "○", "○", "3つとも暖かい海と丘でできる"),
          ("②", "カヤック・ダイビング・<b>スノーボード</b>", "×", "一部", "雪がない"),
          ("③", "サーフィン・<b>スキー</b>・ホエールウォッチング", "×", "一部", "雪がない"),
          ("④", "<b>氷河</b>トレッキング・<b>アイススケート</b>・温泉", "×", "逆", "寒い所の活動")],
   "3つのうち<b>1つでも合わない</b>ものがあれば×。②③は雪の活動が1つずつまざっている。"),
 R(2, "禁止の理由：適切でないもの",
   "下線部(イ)の理由として、<b>最も適切でないもの</b>を選びなさい。" + CH("① 小笠原諸島独特の生態環境を守るため。", "② 小笠原諸島に島外の外来種を持ち込ませないため。", "③ 小笠原諸島以外の場所に島の固有種を放さないため。", "④ 野生生物が多く危険な環境であるため。"),
   "For this reason（この理由で）→ 理由は<b>直前の文</b>。その理由に<b>合わない</b>ものを選ぶ。",
   link(2, [("For this reason", "この理由", "In order to maintain the unique environment … not to import any seeds or alien species … refrain from collecting …", "独特な環境を守る・外来種を持ちこまない・集めたり傷つけたりしない", "＝", "問題の言葉", "直前の文")]),
   "④", [("①", "独特の環境を守る", "○", "○", "maintain the unique environment"),
          ("②", "外来種を持ちこませない", "○", "○", "not to import … alien species"),
          ("③", "固有種をほかの場所に出さない", "○", "○", "refrain from collecting（集めて持ち出さない）"),
          ("④", "野生生物が多く危険", "×", "逆", "守るのは生き物のほう。人が危険なのではない")],
   "禁止は<b>島の生き物を守るため</b>。人の安全のためではない。", pick="④"),
 R(3, "日本に復帰した年",
   "下線部(ウ)について、小笠原諸島が日本に復帰したのは何年か。" + CH("① 1727年", "② 1899年", "③ 1945年", "④ 1968年"),
   "アメリカ軍に支配されたあと、日本に<b>戻った</b>年。",
   link(3, [("復帰した年", "", "controlled by the US military for 23 years after World War II ended in 1945", "1945年に戦争が終わったあと23年間アメリカ軍が支配", "→", "問題の言葉", "本文の言葉")]) +
   flow("1876年 日本の領土に", "1945年 戦争が終わる", "＋23年 アメリカ軍が支配", "<b>1968年</b> 日本に復帰"),
   "④　1968年", [("①", "1727年", "×", "時", "小笠原貞任が偽って主張した年"),
                 ("②", "1899年", "×", "ない", ""),
                 ("③", "1945年", "×", "時", "戦争が終わった年（支配が始まる）"),
                 ("④", "1968年", "○", "○", "1945＋23＝1968")],
   bub_="本文に1968は書いていない。<b>1945 ＋ 23 ＝ 1968</b> と計算する。"),
 R(4, "空所(エ)",
   "空欄(エ)に入る最も適切な語を選びなさい。" + CH("① thus", "② however", "③ furthermore", "④ moreover"),
   "（エ）の前と後ろの関係。",
   link(4, [("前", "", "Only a small number of hotels and shops accepts credit cards", "カードが使える店は少ない（不便）", "⇔", "", ""),
            ("後ろ", "", "cash withdrawal is possible through the postal ATMs", "現金は郵便局の ATM でおろせる（助かる）", "", "", "")]),
   "②　however", [("①", "thus　だから", "×", "意味が合わない", ""),
                   ("②", "however　しかし", "○", "○", "不便 ⇔ でも大丈夫"),
                   ("③", "furthermore　さらに", "×", "意味が合わない", "不便を足していない"),
                   ("④", "moreover　さらに", "×", "意味が合わない", "")],
   "③④はどちらも「さらに」。<b>同じ意味の選択肢が2つ</b>あれば、どちらも答えではないことが多い。"),
 R(5, "本文と一致するもの",
   "本文の内容と一致するものを選びなさい。" + CH("① 小笠原諸島に行くための唯一の手段は船便である。", "② 小笠原諸島の平均気温は毎月30℃を超えている。", "③ 小笠原貞任(Ogasawara Sadato)の祖先が小笠原諸島を発見した。", "④ 小笠原諸島では電波の都合上、携帯電話等の通信機器は一切使用できない。"),
   "本文と合うもの。",
   link(5, [("唯一の手段は船", "選択肢①", "a 24-hour ferry ride … It is the only way to go", "フェリーで24時間 … それが唯一の方法", "＝", "選択肢の言葉", "本文の言葉")]),
   "①", [("①", "唯一の手段は船", "○", "○", "the only way"),
          ("②", "毎月30℃を超える", "×", "ない", "warm（あたたかい）としか書いていない"),
          ("③", "祖先が発見した", "×", "逆", "falsely claimed（偽って主張した）"),
          ("④", "携帯は一切使えない", "×", "一部", "人が住む地域では使える")],
   "③は falsely（<b>偽って</b>）を見落とすと○に見える。④の「一切」は言いすぎ。"),
 ])

# ---------------- 大問G メール ----------------
G_PASS = passage("本文（3通のメール）",
 para("メール1：Alita → Masa（8月20日 18:45）") +
 sl("Hi Masa, / how have you been?", "こんにちは、マサ、 / 元気にしてた？") +
 sl("[[2:I went to Hawaii to see my relatives last week.]]", "先週、親せきに会いにハワイに行ったよ。") +
 sl("The weather was beautiful / [[2:but I was very surprised / when I saw the price of Japanese Udon noodles.]]", "天気はすばらしかった / でもとてもおどろいた / 日本のうどんの値段を見て。") +
 sl("It was 15 dollars! / Can you imagine that? / They are usually five dollars in Japan.", "15ドルだったの！ / 想像できる？ / 日本ではふつう5ドルなのに。") +
 sl("I got worried about the economy of the future. / I have to save money.", "将来の経済が心配になった。 / お金をためなくちゃ。") +
 sl("By the way, / [[1:our friend, Lisa's birthday is coming next month.]]", "ところで、 / 友だちのリサの誕生日が来月だね。") +
 sl("[[1:I am planning to have a birthday party / and thinking what we can do for her.]]", "誕生日パーティーを計画していて / 彼女のために何ができるか考えてる。") +
 sl("Lisa said / she would also love to spend time with us.", "リサは言ってた / 私たちと過ごしたいって。") +
 sl("I want her to have an amazing time. / [[1:Do you have any ideas?]]", "すてきな時間をすごしてほしい。 / 何かアイデアある？") +
 para("メール2：Masa → Alita（8月20日 21:13）") +
 sl("Hello, Alita. / Good to hear / that you have been enjoying your time.", "こんにちは、アリタ。 / うれしいよ / 楽しくすごしていると聞いて。") +
 sl("I have never been abroad / but I think Udon noodles in Japan are too cheap / considering the labor costs.", "ぼくは外国に行ったことがない / でも日本のうどんは安すぎると思う / 人件費を考えると。") +
 sl("I practice baseball with my teammates every day. / It is hard but fun! / I cannot wait to talk / and hear about our summer vacation.", "毎日チームメートと野球の練習をしてる。 / 大変だけど楽しい！ / 話すのが待ちきれない / 夏休みのことを聞くのが。") +
 sl("I am also happy / to have Lisa's birthday together.", "ぼくもうれしい / リサの誕生日を一緒に祝えて。") +
 sl("[[3:It is ( ア ) Sunday]] / so how about watching baseball games / and doing sushi party at lunch?", "（ア）日曜日だから / 野球の試合を見て / お昼にすしパーティーをするのはどう？") +
 sl("[[6:David has a membership of an event space for rental.]]", "デイビッドがレンタルのイベントスペースの会員なんだ。") +
 sl("It has a big theater, electronic devices and kitchen, / not including kitchen tools though.", "大きなシアター、電子機器、キッチンがある、 / 調理道具はないけど。") +
 sl("[[4:It costs 20 dollars per hour for the space.]]", "スペースは1時間20ドルかかる。") +
 sl("The space has just opened / so we had better book it soon.", "スペースはできたばかりだから / 早く予約したほうがいい。") +
 sl("Only members are accepted to take a room, / so I am going to ask him.", "会員しか部屋を借りられない、 / だから彼に頼んでみる。") +
 sl("Lisa said / she was a big fan of New York Yankees / and she used to play baseball / when she was little.", "リサは言ってた / ニューヨーク・ヤンキースの大ファンで / 野球をしていたって / 小さいころ。") +
 sl("I will bring my favorite DVDs of MLB.", "お気に入りの大リーグの DVD を持っていくね。") +
 para("メール3：Alita → Masa（8月20日 22:54）") +
 sl("Hi, Masa. / Wonderful suggestions!", "こんにちは、マサ。 / すばらしい提案！") +
 sl("[[6:I also remember / she looked enjoying making hand rolled sushi / at my home.]]", "覚えてるよ / 彼女が手巻きずしを作るのを楽しんでいたのを / 私の家で。") +
 sl("Sounds nice option / but my family allowed me / to invite friends to my house on that day.", "いい案だね / でも家族がいいって言ってくれたの / その日、友だちを家によんでも。") +
 sl("[[4:If we spend time here, / we do not need to worry about kitchen tools.]]", "ここですごせば、 / 調理道具の心配もいらない。") +
 sl("[[4:( イ ) the rental fee,]] / [[4:how about getting presents / and preparing more food for her?]]", "レンタル料の（イ）、 / プレゼントを買って / 料理をもっと用意するのはどう？") +
 sl("Let me share the plan / once school starts.", "計画を伝えるね / 学校が始まったら。") +
 sl("[[5:See you in a week.]]", "1週間後に会おうね。") +
 note("〔注〕relative 親せき／economy 経済／labor cost 人件費／membership 会員の資格／rental レンタル（の）／device 機器／book 予約する／used to 〜 以前は〜した／hand rolled sushi 手巻きずし／rental fee レンタル料"))

G = Dai("G", "長文読解（メール：リサの誕生日）",
 asklist([(1, "メールの目的", "By the way のあと"),
          (2, "本文と一致するもの", "ハワイのうどんの値段"),
          (3, "空所( ア ) ＿ Sunday", "曜日の前置詞"),
          (4, "空所( イ ) the rental fee", "レンタル料を使うかわりに"),
          (5, "次に会うのはいつ？", "日付と See you in a week"),
          (6, "本文と一致するもの", "リサは Alita の家に来たことがある？")]) +
 words([("relative", "レラティヴ", "親せき"), ("price", "プライス", "値段"), ("imagine", "イマジン", "想像する"),
        ("economy", "イカノミ", "経済"), ("save", "セイヴ", "ためる"), ("plan to ～", "プラン", "～するつもりだ"),
        ("abroad", "アブロード", "外国に"), ("cost", "コスト", "（お金が）かかる"), ("membership", "メンバシップ", "会員の資格"),
        ("book", "ブック", "予約する"), ("used to ～", "ユースト", "以前は～した"), ("suggestion", "サジェスチョン", "提案"),
        ("allow", "アラウ", "許す"), ("invite", "インヴァイト", "まねく"), ("instead of ～", "インステッド", "～のかわりに"),
        ("prepare", "プリペア", "用意する")]) + G_PASS,
 [
 R(1, "メールの目的",
   "Eメールの目的として最も適切なものを選びなさい。" + CH("① 夏休み中の出来事を共有すること。", "② 物価高騰についての意見を交換すること。", "③ 友人同士でイベントを企画すること。", "④ 長期休業明けの時間割を確認すること。"),
   "3通のメールで<b>一番話し合っていること</b>。",
   link(1, [("目的", "", "Lisa's birthday is coming … planning to have a birthday party … Do you have any ideas?", "リサの誕生日 … パーティーを計画 … アイデアある？", "＝", "問題の言葉", "本文の言葉")]) +
   tbl(["メール", "中心の話"], [["1（Alita）", "ハワイの話 → <b>リサのパーティーのアイデアは？</b>"], ["2（Masa）", "{{野球・すしパーティー・会場}}"], ["3（Alita）", "{{会場は私の家・プレゼント}}"]]),
   "③", [("①", "夏休みの出来事を共有", "×", "一部", "ハワイの話は最初だけ"),
          ("②", "物価高について意見交換", "×", "一部", "うどんの値段は最初の話題だけ"),
          ("③", "友人とイベントを企画", "○", "全体", "3通ともパーティーの相談"),
          ("④", "時間割の確認", "×", "ない", "")],
   "最初の話題だけで決めない。By the way（ところで）のあとが<b>本題</b>。"),
 R(2, "本文と一致するもの",
   "本文の内容と一致するものを選びなさい。" + CH("① Alita は現在ハワイに住んでいる。", "② Alita はハワイの物価に衝撃を受けている。", "③ Masatomo はハワイに行ったことがある。", "④ Masatomo はハワイの物価に驚いている。"),
   "本文と合うもの。",
   link(2, [("ハワイの物価に衝撃", "選択肢②", "I was very surprised when I saw the price of Japanese Udon noodles. It was 15 dollars!", "うどんの値段を見てとてもおどろいた。15ドル！", "＝", "選択肢の言葉", "本文の言葉")]),
   "②", [("①", "Alita はハワイに住んでいる", "×", "ない", "親せきに会いに行っただけ"),
          ("②", "Alita はハワイの物価に衝撃", "○", "○", "very surprised … price"),
          ("③", "Masa はハワイに行ったことがある", "×", "逆", "I have never been abroad"),
          ("④", "Masa はハワイの物価に驚いている", "×", "人", "日本のうどんが安すぎると思っている")],
   "③④は人を入れかえた引っかけ。<b>だれのメールか</b>を確かめる。"),
 R(3, "空所(ア)　曜日の前置詞",
   "空欄(ア)に入る最も適切な語を選びなさい。" + CH("① at", "② in", "③ on", "④ to"),
   "「（ア）日曜日」の前置詞。",
   tbl(["前置詞", "後ろ", "例"], [["at", "時刻", "at 10 o'clock"], ["{{on}}", "<b>日・曜日</b>", "on Sunday・on May 5"], ["in", "月・年・季節", "in August"]]),
   "③　on", [("①", "at", "×", "形が合わない", "時刻"),
              ("②", "in", "×", "形が合わない", "月・年"),
              ("③", "on", "○", "○", "曜日 → on"),
              ("④", "to", "×", "形が合わない", "")],
   "It is on Sunday ＝「（誕生日は）<b>日曜日</b>だ」。"),
 R(4, "空所(イ)　〜のかわりに",
   "空欄(イ)に入る最も適切な語句を選びなさい。" + CH("① Because of", "② Even though", "③ For instance", "④ Instead of"),
   "「レンタル料の（イ）、プレゼントや料理を用意しよう」の（イ）。",
   link(4, [("( イ ) the rental fee", "レンタル料の（イ）", "If we spend time here … / It costs 20 dollars per hour", "私の家なら（会場代がいらない）／会場は1時間20ドル", "→", "問題の言葉", "本文の言葉")]) +
   flow("会場代 1時間20ドル", "Alita の家ならいらない", "<b>そのお金のかわりに</b>プレゼントと料理"),
   "④　Instead of", [("①", "Because of　〜のために", "×", "意味が合わない", ""),
                      ("②", "Even though　〜だけれども", "×", "形が合わない", "後ろに文が必要"),
                      ("③", "For instance　たとえば", "×", "意味が合わない", ""),
                      ("④", "Instead of　〜のかわりに", "○", "○", "レンタル料に使うかわりに")],
   bub_="会場代を<b>はらうかわりに</b>、そのお金でプレゼントを買う。"),
 R(5, "次に会うのはいつ？",
   "次の質問に対する最も適切な解答を選びなさい。<br>When will Alita and Masatomo meet next?" + CH("① On August 23.", "② On August 29.", "③ On September 1.", "④ On September 7."),
   "最後のメールの日付と、最後の一文。",
   link(5, [("meet next", "次に会う", "Date : August 20 … See you in a week.", "8月20日のメール … 1週間後に会おう", "→", "問題の言葉", "本文の言葉")]) +
   flow("8月20日のメール", "See you <b>in a week</b>（約1週間後）", "選択肢で一番近いのは<b>8月29日</b>"),
   "②　On August 29.", [("①", "8月23日", "×", "時", "3日後。1週間たっていない"),
                         ("②", "8月29日", "○", "○", "約1週間後"),
                         ("③", "9月1日", "×", "時", "1週間以上あと"),
                         ("④", "9月7日", "×", "時", "2週間以上あと")],
   "ちょうど7日後の8月27日は選択肢にない。in a week ＝「<b>1週間ほどで</b>」と考え、一番近い日を選ぶ（学校の解答も②）。"),
 R(6, "本文と一致するもの",
   "本文の内容と一致するものを選びなさい。" + CH("① Alita decided everything without any advice.", "② David is good at playing baseball.", "③ Masatomo has a membership of an event space.", "④ Lisa has visited Alita's home before."),
   "本文と合うもの。",
   link(6, [("Lisa は Alita の家に来たことがある", "選択肢④", "I also remember she looked enjoying making hand rolled sushi at my home.", "彼女が私の家で手巻きずしを楽しんでいたのを覚えている", "＝", "選択肢の言葉", "本文の言葉")]),
   "④", [("①", "Alita が助言なしで全部決めた", "×", "逆", "Masa にアイデアを聞いた"),
          ("②", "David は野球が上手", "×", "人", "野球をしているのは Masa"),
          ("③", "Masa が会員", "×", "人", "会員は David"),
          ("④", "Lisa は Alita の家に来たことがある", "○", "○", "at my home")],
   "④は本文に直接は書かれていない。「<b>私の家で</b>すしを楽しんでいた」→ 来たことがある、と<b>言いかえて</b>考える。"),
 ])

# ---------------- 大問H ソーピー ----------------
H_PASS = passage("本文（刑務所に入りたいソーピー）",
 para("場面1：冬が来る") +
 sl("Soapy sat on a seat in Madison Square, New York, / and looked up at the sky.", "ソーピーはニューヨークのマディソン・スクエアのベンチに座り、 / 空を見上げた。") +
 sl("A dead leaf fell onto his arm.", "枯れ葉が腕に落ちた。") +
 sl("Winter was coming, / and Soapy knew / that he must make his plans.", "冬が近づいていて、 / ソーピーはわかっていた / 計画を立てなければならないと。") +
 sl("He moved unhappily on his seat.", "彼はベンチの上で不満そうに体を動かした。") +
 sl("[[6:He wanted three months in a nice, warm prison, / with food and good friends.]]", "彼は3か月、すてきであたたかい刑務所に入りたかった、 / 食べ物と良い仲間のいる。") +
 sl("[[6:This was how he usually spent his winters.]]", "これがいつもの冬のすごし方だった。") +
 sl("And now it was time, / because, at night on his seat in the square, / three newspapers did not keep out the cold.", "そして今がその時だった、 / なぜなら夜、広場のベンチでは / 新聞3枚では寒さを防げなかったから。") +
 para("場面2：1つ目の計画") +
 sl("[[5:So Soapy decided to go to prison,]] / and at once began to try his first plan.", "それでソーピーは刑務所に入ることに決め、 / すぐに1つ目の計画をためし始めた。") +
 sl("It was usually easy.", "それはふだんは簡単だった。") +
 sl("He ate dinner in an expensive restaurant.", "高級レストランで夕食を食べる。") +
 sl("Then he told them he had no money / and they called a policeman.", "それからお金がないと言うと / 店は警官を呼ぶ。") +
 sl("Nice and easy, / with no trouble.", "いい感じで簡単、 / 問題なし。") +
 sl("So Soapy left his seat, / and walked slowly along the street.", "それでソーピーはベンチをはなれ、 / 通りをゆっくり歩いた。") +
 sl("Soon he came to a bright restaurant on Broadway.", "すぐにブロードウェイの明るいレストランに着いた。") +
 sl("Ah! This was all right.", "ああ！ここならいい。") +
 sl("He just had to get to a table in the restaurant / and sit down.", "レストランのテーブルにたどり着いて / 座りさえすればよかった。") +
 sl("That was all, / because, when he sat down, / people could only see his coat and his shirt, / which were not very old.", "それだけだった、 / なぜなら座れば、 / 人にはコートとシャツしか見えないから、 / それらはあまり古くなかった。") +
 sl("Nobody could see his trousers.", "だれもズボンは見られない。") +
 sl("He thought about the meal / — not too expensive, but good.", "彼は食事のことを考えた / — 高すぎず、でもおいしいものを。") +
 sl("[[5:But when Soapy went into the restaurant, / the waiter saw Soapy's dirty old trousers / and terrible shoes.]]", "しかしソーピーがレストランに入ると、 / ウェイターはソーピーの汚い古いズボンと / ひどいくつを見た。") +
 sl("[[5:Strong hands turned him round / and helped him out into the street again.]]", "力強い手が彼の向きを変え / また通りへ出してしまった。") +
 para("場面3：小さなレストラン") +
 sl("But on the opposite side of the road / he saw a little restaurant.", "しかし道の反対側に / 小さなレストランが見えた。") +
 sl("‘Ah, that'll be right,’ he thought, / and he went in.", "「ああ、あそこならいい」と彼は思い、 / 中に入った。") +
 sl("This time nobody looked at his trousers and his shoes.", "今度はだれもズボンやくつを見なかった。") +
 sl("[[5:He enjoyed his huge meal,]] / [[5:and then he looked up at a waiter, smiled and said, / ‘I haven't got any money you know.]] / Now, call the police. / And do it quickly. I'm tired!’", "彼はたっぷりの食事を楽しみ、 / それからウェイターを見上げ、ほほえんで言った、 / 「お金はないんだよ。 / さあ、警察を呼んで。 / 早くね。つかれてるんだ！」") +
 sl("‘No police for you!’ the waiter answered. / ‘Hey! Jo!’", "「おまえに警察なんかいらない！」とウェイターは答えた。 / 「おい！ジョー！」") +
 sl("Another waiter came, / and together they threw Soapy out / into the cold street.", "別のウェイターが来て、 / 2人でソーピーを放り出した / 寒い通りへ。") +
 sl("Soapy lay there, very angry.", "ソーピーはそこにたおれていた、とても怒って。") +
 sl("With difficulty, he stood up.", "やっとのことで、彼は立ち上がった。") +
 sl("His nice warm prison was still far away, / and Soapy was very unhappy.", "すてきであたたかい刑務所はまだ遠く、 / ソーピーはとても不満だった。") +
 sl("<u>He felt worse</u> / [[2:because a policeman, / who was standing near, / laughed and walked away.]]", "彼はさらにいやな気分になった / なぜなら警官が、 / 近くに立っていた、 / 笑って行ってしまったから。") +
 para("場面4：さわいでも") +
 sl("Slowly, he walked on / and came to a street with a lot of theatres.", "ゆっくり歩き続け / 劇場がたくさんある通りに着いた。") +
 sl("There were a lot of people there, / rich people in their best clothes.", "そこには人がたくさんいた、 / 一番良い服を着たお金持ちが。") +
 sl("Soapy had to do something / to get to prison.", "ソーピーは何かしなければならなかった / 刑務所に入るために。") +
 sl("He did not want to spend another night / on his seat in Madison Square.", "もう一晩すごしたくなかった / マディソン・スクエアのベンチで。") +
 sl("[[5:He saw a policeman near him, / so he began to sing and shout / and make a lot of noise.]]", "近くに警官が見えたので、 / 歌ったりさけんだりし始め / 大さわぎした。") +
 sl("This time they must send him to prison.", "今度こそ刑務所に送られるはずだ。") +
 sl("[[3:But the policeman turned his back to Soapy]] / and said to a man who was standing near, / ‘He's had too much to drink, / but he's not dangerous. / We'll leave him alone tonight.’", "しかし警官はソーピーに背を向け / 近くに立っていた男に言った、 / 「飲みすぎただけだ、 / 危険じゃない。 / 今夜はほうっておこう。」") +
 sl("What was the matter with the police?", "警察はどうしたんだ？") +
 sl("Soapy was really unhappy now, / but he stopped making a noise.", "ソーピーは今度こそ本当に不満だった、 / でもさわぐのはやめた。") +
 sl("The wind was cold, / and he pulled his thin coat around him.", "風は冷たく、 / うすいコートを体に引き寄せた。") +
 para("場面5：かさ") +
 sl("But, just then, inside a shop, / he saw a man with an expensive umbrella.", "しかしちょうどそのとき、店の中に / 高そうなかさを持った男が見えた。") +
 sl("The man put his umbrella down near the door, / and took out a cigarette.", "男はかさをドアの近くに置き、 / たばこを取り出した。") +
 sl("[[6:Soapy went into the shop, / picked up the umbrella,]] / and slowly, he began to walk away.", "ソーピーは店に入り、 / かさを手に取り、 / ゆっくり歩き去り始めた。") +
 sl("The man came quickly after him. / ‘That's my umbrella,’ he said.", "男は急いで追いかけてきた。 / 「それはぼくのかさだ」と言った。") +
 sl("‘Oh, is it?’ Soapy replied. / ‘Then why don't you call a policeman? / I took it, / and you say it's your umbrella. / Go on, then. Call a policeman! / Look! There's one on the corner.’", "「へえ、そうかい？」とソーピーは答えた。 / 「じゃあ警官を呼んだらどうだ？ / おれが取って、 / おまえは自分のかさだと言う。 / さあ、ほら。警官を呼べよ！ / 見ろ！角に1人いるぞ。」") +
 sl("The umbrella man looked unhappy. / ‘Well, you know, / perhaps I've made a mistake. / [[6:I took it from a restaurant this morning.]] / If it's yours, / well, I'm very sorry …’", "かさの男はこまった顔をした。 / 「いや、その、 / まちがえたかもしれない。 / けさレストランから持ってきたんだ。 / あなたのなら、 / その、すみません…」") +
 sl("‘Of course it's my umbrella,’ Soapy said.", "「もちろんおれのかさだ」とソーピーは言った。") +
 sl("[[3:The policeman looked at them / — and the umbrella man walked away.]]", "警官は2人を見た / — そしてかさの男は去っていった。") +
 sl("[[3:The policeman went to help a beautiful young girl / to cross the road.]]", "警官は美しい若い女性を助けに行った / 道をわたるのを。") +
 sl("<u>Soapy was really angry now.</u>", "ソーピーは今度こそ本当に怒った。") +
 sl("He threw the umbrella away / and said many bad things about policemen.", "かさを投げすて / 警官の悪口をたくさん言った。") +
 sl("[[3:Just because he wanted to go to prison, / they did not want to send him there.]] / He could do nothing wrong!", "刑務所に入りたいと思っているからこそ、 / 彼らは送ってくれない。 / 何も悪いことができない！") +
 para("場面6：教会の前で") +
 sl("He began to walk back to Madison Square / and <u>home — his seat</u>.", "彼はマディソン・スクエアへ歩いて戻り始めた / 家 — 彼のベンチへ。") +
 sl("But on a quiet corner, / Soapy suddenly stopped.", "しかし静かな角で、 / ソーピーは突然立ち止まった。") +
 sl("Here, in the middle of the city, / was a beautiful old church.", "ここ、町の真ん中に、 / 美しい古い教会があった。") +
 sl("For a few seconds / it was like a country church / and Soapy remembered other, happier days.", "数秒の間 / それはいなかの教会のようで / ソーピーはほかの、もっと幸せだった日々を思い出した。") +
 sl("[[6:He thought of the days / when he had a mother, and friends, / and beautiful things in his life.]]", "彼はあの日々を思った / 母親や友だちがいて、 / 人生に美しいものがあったころを。") +
 sl("Then he thought about his life now / — the empty days, the dead plans.", "それから今の人生を思った / — からっぽの日々、死んだ計画。") +
 sl("And then a wonderful thing happened.", "そしてすばらしいことが起こった。") +
 sl("[[4:Soapy decided to change his life / and be a ( エ ) man.]]", "ソーピーは人生を変えて / （エ）人間になろうと決めた。") +
 sl("[[4:‘Tomorrow,’ he said to himself, / ‘I'll go into town and find work. / My life will be good again.]] / I'll be somebody important. / Everything will be different. / I'll …’", "「明日」と彼は自分に言った、 / 「町に出て仕事を見つけよう。 / 人生はまた良くなる。 / えらい人になるんだ。 / 何もかも変わる。 / おれは…」") +
 para("場面7：結末") +
 sl("Soapy felt a hand on his arm.", "ソーピーは腕に手を感じた。") +
 sl("He jumped and looked round quickly / — into the face of a policeman!", "とびあがってすばやくふり返った / — 警官の顔があった！") +
 sl("‘What are you doing here?’ asked the policeman.", "「ここで何をしている？」と警官はたずねた。") +
 sl("‘Nothing,’ Soapy answered.", "「何も」とソーピーは答えた。") +
 sl("‘Then come with me,’ the policeman answered.", "「なら一緒に来い」と警官は答えた。") +
 sl("‘Three months in prison,’ / they told Soapy the next day.", "「刑務所に3か月」と / 次の日ソーピーは言いわたされた。") +
 note("〔注〕prison 刑務所／keep out 〜 〜を防ぐ／trousers ズボン／huge たっぷりの／leave 〜 alone 〜をほうっておく／cigarette たばこ"))

H = Dai("H", "長文読解（物語：ソーピーの冬）",
 asklist([(1, "下線部(ア) home — his seat がある場所", "マディソン・スクエアのベンチ"),
          (2, "下線部(イ) さらにいやな気分になった理由", "すぐ後ろの because"),
          (3, "下線部(ウ) 本当に怒った理由", "さわいでも・かさを取っても"),
          (4, "空所( エ ) ＿ man", "仕事を見つけ、人生を変える"),
          (5, "出来事の順番", "場面の順に並べる"),
          (6, "本文と「一致しない」もの", "かさは朝レストランで？")]) +
 words([("seat", "スィート", "ベンチ・座席"), ("dead leaf", "デッド リーフ", "枯れ葉"), ("prison", "プリズン", "刑務所"),
        ("at once", "アット ワンス", "すぐに"), ("expensive", "イクスペンスィヴ", "高い"), ("trousers", "トラウザズ", "ズボン"),
        ("waiter", "ウェイタ", "ウェイター"), ("opposite", "アポズィット", "反対側の"), ("huge", "ヒュージ", "とても大きい"),
        ("throw ～ out", "スロウ アウト", "～を放り出す"), ("with difficulty", "ディフィカルティ", "やっとのことで"), ("theatre", "スィアタ", "劇場"),
        ("shout", "シャウト", "さけぶ"), ("leave ～ alone", "リーヴ アロウン", "～をほうっておく"), ("umbrella", "アンブレラ", "かさ"),
        ("mistake", "ミステイク", "まちがい"), ("church", "チャーチ", "教会"), ("somebody important", "インポータント", "えらい人")]) + H_PASS,
 [
 R(1, "下線部(ア)　その場所",
   "下線部(ア)がある場所として最も適切なものを選びなさい。" + CH("① In Madison Square", "② In the sky", "③ In a prison", "④ In his hometown"),
   "home — his seat（家 ＝ 彼のベンチ）はどこにある？",
   link(1, [("home — his seat", "家 ＝ 彼のベンチ", "Soapy sat on a seat in Madison Square / walk back to Madison Square", "マディソン・スクエアのベンチに座っていた／マディソン・スクエアへ戻る", "＝", "問題の言葉", "本文の言葉")]),
   "①", [("①", "マディソン・スクエアに", "○", "○", "a seat in Madison Square"),
          ("②", "空に", "×", "話に合わない", "最初に空を見上げただけ"),
          ("③", "刑務所に", "×", "話に合わない", "入りたい場所"),
          ("④", "ふるさとに", "×", "ない", "")],
   bub_="ソーピーには家がない。<b>公園のベンチ</b>が「家」。"),
 R(2, "下線部(イ)　さらにいやな気分",
   "下線部(イ)の理由として、最も適切なものを選びなさい。" + CH("① Soapy の服装について周囲に不審そうに見られ、かつ笑われたため。", "② Soapy の容姿が原因で食事をさせてもらえなかったため。", "③ Soapy 自身が食べた飲食代を払わなかったため。", "④ Soapy の近くにいた警察官に笑われ去っていかれたため。"),
   "He felt worse（さらにいやな気分になった）理由。すぐ後ろの because。",
   link(2, [("felt worse の理由", "", "because a policeman, who was standing near, laughed and walked away", "近くにいた警官が笑って行ってしまったから", "＝", "問題の言葉", "本文の言葉")]),
   "④", [("①", "服装を不審に見られ笑われた", "×", "一部", "笑ったのは警官。服装の話ではない"),
          ("②", "容姿のせいで食事させてもらえない", "×", "時", "1つ目の店の話"),
          ("③", "飲食代をはらわなかった", "×", "話に合わない", "それは自分でしたこと"),
          ("④", "警官に笑われ去られた", "○", "○", "laughed and walked away")],
   "worse ＝ 「<b>もっと</b>悪い」。放り出された上に、つかまえてほしい警官にまで笑われた。"),
 R(3, "下線部(ウ)　本当に怒った理由",
   "下線部(ウ)の理由として、最も適切なものを選びなさい。" + CH("① 警察官が若い女の子にうつつを抜かして、仕事をしていなかったため。", "② 傘について言及した男性も、その傘が自分のものではないと認め Soapy に渡したため。", "③ 自ら進んで警察官の前で問題を起こしているにも関わらず、逮捕されないため。", "④ 容姿が原因で、多くの人たちにからかわれ自信をなくしてしまったため。"),
   "ソーピーが「今度こそ本当に怒った」理由。",
   link(3, [("本当に怒った", "", "Just because he wanted to go to prison, they did not want to send him there.", "刑務所に入りたいからこそ、送ってくれない", "→", "問題の言葉", "直後の文")]) +
   flow("店で食べてはらわない → 放り出される", "警官の前でさわぐ → ほうっておかれる", "警官のそばでかさを取る → 気にされない", "<b>何をしてもつかまらない！</b>"),
   "③", [("①", "警官が女の子に夢中で仕事をしない", "×", "一部", "女の子を助けたのは仕事。怒った理由の中心ではない"),
          ("②", "男が自分のでないと認めかさを渡した", "×", "一部", "渡されたのではなく立ち去った"),
          ("③", "わざと問題を起こしてもつかまらない", "○", "○", "He could do nothing wrong!"),
          ("④", "からかわれ自信をなくした", "×", "ない", "")],
   "直後の Just because … they did not want to send him there が理由。<b>前の場面全部のまとめ</b>。"),
 R(4, "空所(エ)",
   "空欄(エ)に入る最も適切な語を選びなさい。" + CH("① brave", "② honest", "③ lazy", "④ new"),
   "「人生を変えて（エ）人間になろうと決めた」の（エ）。",
   link(4, [("change his life and be a ( エ ) man", "人生を変えて（エ）人間に", "I'll go into town and find work. My life will be good again. … Everything will be different.", "仕事を見つける・人生がまた良くなる・何もかも変わる", "＝", "問題の言葉", "次の文")]),
   "④　new", [("①", "brave　勇かんな", "×", "意味が合わない", ""),
               ("②", "honest　正直な", "×", "意味が合わない", "うそをついた話ではない"),
               ("③", "lazy　なまけた", "×", "逆", "仕事を見つける"),
               ("④", "new　新しい", "○", "○", "change・different ＝ 新しい自分")],
   bub_="change（変える）・different（ちがう）→ <b>新しい</b>人間に。"),
 R(5, "出来事の順番",
   "次の英文を本文の内容に合うように並べかえた時、最も適切なものを選びなさい。<br>ア Soapy decided that he wants to spend the winter in prison.<br>イ Soapy ate a big meal without paying for his food.<br>ウ Soapy danced and shouted in the street. He pretends that he was drunk.<br>エ Soapy tried to eat at an expensive restaurant but was thrown out because of his clothes.<br>オ Soapy decided to try to find a job and change his life." +
   ORD("① ア→エ→ウ→イ→オ", "② ア→ウ→エ→イ→オ", "③ ア→エ→イ→ウ→オ", "④ ア→ウ→イ→エ→オ"),
   "本文の場面の順に並べる。",
   tbl(["順", "文", "本文の場面"], [["1", "ア 冬は刑務所ですごそうと決める", "場面1・2"], ["2", "エ 高級レストランで服のせいで放り出される", "場面2"],
                                   ["3", "イ たくさん食べて代金をはらわない", "場面3（小さな店）"], ["4", "ウ 通りで歌いさけぶ", "場面4"], ["5", "オ 仕事を見つけて人生を変えようと決める", "場面6"]]),
   "③　ア→エ→イ→ウ→オ", [("①", "ア→エ→ウ→イ→オ", "×", "順", "さわぐのは食事のあと"),
                            ("②", "ア→ウ→エ→イ→オ", "×", "順", "さわぐのが早すぎる"),
                            ("③", "ア→エ→イ→ウ→オ", "○", "順", "本文の順"),
                            ("④", "ア→ウ→イ→エ→オ", "×", "順", "")],
   "レストランは<b>2回</b>出てくる。1回目（高級・放り出される）→ 2回目（小さな店・食べた）の順。"),
 R(6, "本文と一致しないもの",
   "本文の内容と<b>一致しないもの</b>を選びなさい。" + CH("① Soapy had experienced the prison in his life, that's why he wanted to go there again.", "② Some restaurants had dress code, so Soapy was denied to have dinner there.", "③ Soapy had breakfast and left his umbrella at a restaurant before going to the prison.", "④ When Soapy was child, he had a mother and friends but now he didn't."),
   "本文と<b>合わない</b>もの。",
   link(6, [("朝食をとってかさを置いてきた", "選択肢③", "I took it from a restaurant this morning.（かさの男の言葉）", "けさレストランからかさを持ってきた（<b>かさの男</b>）", "⇔", "選択肢の言葉", "本文の言葉")]),
   "③", [("①", "刑務所の経験があり、また行きたい", "○", "○", "This was how he usually spent his winters"),
          ("②", "服装の決まりで食事を断られた", "○", "○", "dirty old trousers … helped him out"),
          ("③", "ソーピーが朝食をとり、かさを置いてきた", "×", "人", "けさレストランにいたのはかさの男"),
          ("④", "子どものころは母と友だちがいたが今はいない", "○", "○", "the days when he had a mother, and friends")],
   "③はかさの男の話を<b>ソーピーの話にすりかえた</b>引っかけ。", pick="③"),
 ])
