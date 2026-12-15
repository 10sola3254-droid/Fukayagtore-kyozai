# -*- coding: utf-8 -*-
from core import *

ASK3 = asklist([
    (1, "なぜ日本の小学生は最初に鉛筆を使うのか（英語で答える）", "because pencils are hard to break"),
    (2, "空欄 ①〜③ に入る文（ア〜カ）", "前後の文とのつながり"),
    (3, "〔 he / protecting / shrine / has / that / been / the pencil 〕の並べかえ", "has been ～ing ＋ that he used"),
    (4, "空欄 A・B に入る語（語群から選び、正しい形に）", "受け身 were shown／仮定法 If there were"),
    (5, "this（それはすごいと思った）がさす内容（日本語）", "直前の It said … 50 km"),
    (6, "まとめの文の（1）〜（3）に2語ずつ", "本文の言葉を言いかえる"),
])

W3 = words([
    ("made of ～", "メイド オブ", "～でできた"), ("mechanical pencil", "メカニカル ペンスル", "シャープペンシル"), ("writing tool", "ライティング トゥール", "筆記用具"),
    ("article", "アーティクル", "記事"), ("amount", "アマウント", "量"), ("decline in ～", "ディクライン", "～の減少"),
    ("discover", "ディスカヴァ", "発見する"), ("graphite", "グラファイト", "黒鉛"), ("dirty", "ダーティ", "よごれた"),
    ("mix", "ミックス", "まぜる"), ("clay", "クレイ", "粘土"), ("heat", "ヒート", "熱する"),
    ("lead", "レッド", "（鉛筆の）芯"), ("process", "プラセス", "過程"), ("protect", "プロテクト", "守る"),
    ("engineer", "エンヂニア", "技術者"), ("exposition", "エクスポズィション", "博覧会"), ("merit", "メリット", "長所"),
    ("environment", "インヴァイロンメント", "環境"), ("break", "ブレイク", "こわれる・折れる"),
])

P3 = passage("本文（Tsuneo の英文：鉛筆の歴史）",
 para("第1段落：小学校の鉛筆と、減っている鉛筆") +
 sl("When I was an elementary school student, / we had to use pencils made of wood.", "小学生のころ、 / 木でできた鉛筆を使わなければなりませんでした。") +
 sl("Some of my friends wanted to use mechanical pencils, / but we didn't use them at our elementary school.", "友だちの中にはシャープペンシルを使いたい人もいましたが、 / 小学校では使いませんでした。") +
 sl("[[1:Why are pencils the first writing tools / used by elementary school students?]]", "なぜ鉛筆が最初の筆記用具なのでしょう / 小学生が使う。") +
 sl("The pencils I used at school were given to me by my mother, / and when the pencils became short, / I asked her to buy me new ones again.", "学校で使った鉛筆は母がくれたもので、 / 鉛筆が短くなると、 / また新しいのを買ってとたのみました。") +
 sl("After we entered junior high school, / almost all of my friends started using mechanical pencils.", "中学校に入ると、 / ほとんどの友だちがシャープペンシルを使い始めました。") +
 sl("[[6:I always used pencils made of wood in elementary school, / but after that, / I only used {{mechanical pencils}}.]]", "小学校ではいつも木の鉛筆を使っていましたが、 / そのあとは、 / シャープペンシルしか使いませんでした。") +
 sl("[[6:One day, / I found an article about pencils / while I was reading the newspaper.]]", "ある日、 / 鉛筆についての記事を見つけました / 新聞を読んでいるときに。") +
 sl("It said / that about 1,400,000,000 pencils were made every year / in the 1960s in Japan, / but in 2019, only 180,000,000 pencils were made.", "記事によると / 毎年約14億本の鉛筆が作られていた / 1960年代の日本では、 / でも2019年には1億8千万本しか作られなかった。") +
 sl("That is about 13% of the amount of pencils / made every year in the 1960s.", "それは鉛筆の量の約13％です / 1960年代に毎年作られた。") +
 sl("One of the reasons is / the decline in the number of children.", "理由の1つは / 子どもの数の減少です。") +
 sl("I became interested in pencils, / so I decided to research them on the Internet.", "私は鉛筆に興味をもったので、 / インターネットで調べることにしました。") +
 para("第2段落：鉛筆のはじまりとイギリス・フランス") +
 sl("In 1564, in Borrowdale, England, / a black material was discovered in the ground.", "1564年、イギリスのボローデールで、 / 黒い物質が地中で発見されました。") +
 sl("This material was graphite. / People found it was useful for writing.", "この物質は黒鉛でした。 / 人々はそれが書くのに役立つとわかりました。") +
 sl("[[2:But, if you hold graphite, / your hands get {{dirty}}.]] / [[2:【 ① 】]] / These were the first pencils.", "でも、黒鉛を持つと、 / 手がよごれます。 / 【①】 / これが最初の鉛筆でした。") +
 sl("After that, pencils spread across Europe, / and soon became popular.", "そのあと、鉛筆はヨーロッパ中に広まり、 / すぐに人気になりました。") +
 sl("After about two hundred years, / people couldn't find any more graphite in Borrowdale / because there was no graphite left there.", "約200年後、 / ボローデールではもう黒鉛が見つからなくなりました / そこに黒鉛が残っていなかったからです。") +
 sl("[[2:People in England couldn't find better graphite / than that in Borrowdale.]] / [[2:【 ② 】]] / [[2:After trying many ways to make pencils,]] / they mixed graphite and sulfur.", "イギリスの人々はもっとよい黒鉛を見つけられませんでした / ボローデールのものより。 / 【②】 / 鉛筆を作るいろいろな方法を試したあと、 / 黒鉛と硫黄をまぜました。") +
 sl("But this graphite mixed with sulfur / was not as good as the graphite in Borrowdale.", "でも硫黄をまぜたこの黒鉛は / ボローデールの黒鉛ほどよくありませんでした。") +
 sl("But in Germany, / people knew a better way to mix graphite and sulfur.", "でもドイツでは、 / 黒鉛と硫黄をまぜるもっとよい方法が知られていました。") +
 sl("People in France bought pencils made in England, / but in the eighteenth century, / people in France couldn't get pencils from England / because of the wars between France and England.", "フランスの人々はイギリス製の鉛筆を買っていましたが、 / 18世紀には、 / イギリスから鉛筆を手に入れられなくなりました / フランスとイギリスの戦争のために。") +
 sl("People say / that Napoleon Bonaparte asked a scientist to make better pencils / because they needed to make their own pencils in France.", "～と言われています / ナポレオンが科学者にもっとよい鉛筆を作るようたのんだ / フランスで自分たちの鉛筆を作る必要があったので。") +
 sl("The scientist mixed graphite and clay, / and the graphite mixed with clay / was heated to around 1,100℃ / to make the lead.", "その科学者は黒鉛と粘土をまぜ、 / 粘土をまぜた黒鉛を / 約1,100℃に熱しました / 芯を作るために。") +
 sl("Then, the scientist was finally able to make the best lead. / [[2:It was almost the same as the lead used today.]]", "こうして、科学者はついに最高の芯を作ることができました。 / それは今使われている芯とほとんど同じでした。") +
 sl("[[2:【 ③ 】]] / [[2:{{The company}} put six pieces of lead / between two boards,]] / and then cut them into six pencils.", "【③】 / その会社は6本の芯を置き / 2枚の板の間に、 / それから6本の鉛筆に切り分けました。") +
 sl("This is almost the same process / used to make many pencils at once today.", "これはほとんど同じ過程です / 今日たくさんの鉛筆を一度に作るのに使われる。") +
 para("第3段落：日本の鉛筆") +
 sl("How about pencils in Japan? / People say / that Tokugawa Ieyasu was the first Japanese person / to use a pencil.", "日本の鉛筆はどうでしょう。 / ～と言われています / 徳川家康が最初の日本人だった / 鉛筆を使った。") +
 sl("[[3:In Shizuoka Prefecture, / a〔 he ／ protecting ／ shrine ／ has ／ that ／ been ／ the pencil 〕used / since 1617.]]", "静岡県では、 / 神社が（家康が使った鉛筆を）守っています / 1617年からずっと。") +
 sl("In the Meiji period, / Japanese people tried to learn many new things / from the U.S. and Europe.", "明治時代に、 / 日本人は多くの新しいことを学ぼうとしました / アメリカやヨーロッパから。") +
 sl("Young people had more chances to learn / than before.", "若い人たちは学ぶ機会が多くなりました / 以前より。") +
 sl("In 1873, about twenty Japanese engineers were sent to Europe / to learn new technologies.", "1873年、約20人の日本人技術者がヨーロッパに送られました / 新しい技術を学ぶために。") +
 sl("After they came back to Japan, / some of them taught a man / how to make pencils.", "彼らが日本に帰ってきたあと、 / そのうちの何人かがある男性に教えました / 鉛筆の作り方を。") +
 sl("People say / that this man, Koike Uhachiro, / made the first pencils in Japan.", "～と言われています / この男性、小池卯八郎が / 日本で最初の鉛筆を作った。") +
 sl("[[4:These pencils made in Japan were【 A 】 / in an exposition / in Ueno, Tokyo in 1877.]]", "日本で作られたこれらの鉛筆は【A】 / 博覧会で / 1877年に東京の上野で。") +
 sl("After this, pencils became more popular in Japan / and many people started using them.", "このあと、鉛筆は日本でもっと人気になり / 多くの人が使い始めました。") +
 sl("About forty pencil companies were made in those days, / and some of them still make pencils today.", "そのころ約40の鉛筆会社ができ、 / 今でも鉛筆を作っている会社もあります。") +
 para("第4段落：鉛筆の長所") +
 sl("There are several merits of pencils. / Do you know / how long you can write with just one pencil?", "鉛筆にはいくつかの長所があります。 / 知っていますか / たった1本の鉛筆でどのくらい書けるか。") +
 sl("I read an article on the Internet. / [[5:It said / you can draw a line about 50 km long!]]", "インターネットで記事を読みました。 / それによると / 約50kmの長さの線が引けるそうです！") +
 sl("[[5:I thought this was amazing!]]", "これはすごいと思いました！") +
 sl("You can write with a pencil longer / than many other writing tools.", "鉛筆はより長く書けます / ほかの多くの筆記用具より。") +
 sl("A pencil can be used in many different environments, too.", "鉛筆はいろいろな環境でも使えます。") +
 sl("For example, / if you use a ball-point pen in a very cold place / like the top of a mountain in winter, / writing will probably be very difficult.", "たとえば、 / とても寒い場所でボールペンを使うと / 冬の山頂のような、 / 書くのはたぶんとても難しいでしょう。") +
 sl("[[1:In Japan, / pencils are the first writing tools / elementary school students use / to learn how to write / because {{pencils are hard to break}}.]]", "日本では、 / 鉛筆は最初の筆記用具です / 小学生が使う / 書き方を学ぶために / 鉛筆はこわれにくいからです。") +
 sl("[[4:If there【 B 】no pencils, / it would be much more difficult / for children in Japan / to practice writing.]]", "もし鉛筆がなかったら、 / ずっと難しいでしょう / 日本の子どもたちが / 書く練習をするのは。") +
 para("第5段落：まとめ") +
 sl("Now I know a lot more about pencils. / Pencils have a very interesting history.", "今では鉛筆についてずっと多くのことを知っています。 / 鉛筆にはとてもおもしろい歴史があります。") +
 sl("[[6:It was very {{surprising}} to learn about.]]", "それを知ってとても驚きました。") +
 sl("How about other writing tools around us? / They may have their own surprising history. / I want to know more about them.", "身のまわりのほかの筆記用具はどうでしょう。 / それぞれに驚くような歴史があるかもしれません。 / もっと知りたいです。") +
 '<div class="note2">〔注〕mechanical pencil シャープペンシル／writing tool 筆記用具／decline in ～ ～の減少／graphite 黒鉛／mix ～ ～をまぜる／sulfur 硫黄／clay 粘土／heat ～ ～を熱する／lead（鉛筆の）芯／process 過程／the Meiji period 明治時代／exposition 博覧会／merit 長所／ball-point pen ボールペン</div>')

q1 = qcard(1, "問1", "4点", "英語の質問に英語で答える",
 prob("本文の内容に関する次の質問に、英語で答えなさい。<br><span class='en'>Why are pencils the first writing tools used by elementary school students in Japan?</span>") +
 askline("「日本で、なぜ鉛筆が小学生の最初の筆記用具なのか」。第1段落で問いかけ、<b>第4段落</b>で答えている。") +
 link(1, [("Why are pencils the first writing tools …?", "なぜ最初の筆記用具？", "pencils are the first writing tools … because pencils are hard to break", "鉛筆はこわれにくいから", "←", "問題", "本文")]) +
 steps(["質問とほぼ同じ文を第4段落にさがす → うしろの <b>because ～</b> が答え。",
        "Why の質問 → <b>Because</b> ＋ 主語 ＋ 動詞 で答える。"]) +
 grp(ans("Because pencils are hard to break."),
     touan("この形で書けば4点", "<span class='fill'>Because pencils are hard to break.</span>")) +
 gen([("Because they are hard to broke.", "break", "to のあとは原形"), ("Because pencils are made of wood.", "hard to break", "本文の理由とちがう")]))

q2 = qcard(2, "問2", "各3点", "空欄 ①〜③ に入る文を選ぶ",
 prob("空欄 ①～③ にあてはまる最も適切な文を、次のア～カの中から一つずつ選びなさい。なお、同じ記号を2度以上使うことはありません。<br><span class='en'>"
      "ア Before they found new graphite, they were making new pencils in the same way for two hundred years.<br>イ After that, those people finally brought pencils to England.<br>"
      "ウ Then, in the nineteenth century, a pencil company in the U.S. found a new way to make pencils.<br>エ Then, those scientists sold the new ones to a pencil company in the U.S. to make more money.<br>"
      "オ So, they had to find another way to make pencils.<br>カ So, they put the graphite between two pieces of wood.</span>") +
 askline("空欄の<b>前</b>（何が起きた？）と<b>後</b>（次に何が出る？）の両方につながる文を選ぶ。") +
 link(2, [("① 手がよごれる → 【①】→ これが最初の鉛筆", "", "カ So, they put the graphite between two pieces of wood.", "だから黒鉛を2枚の木ではさんだ", "→", "本文", "選択肢"),
          ("② よい黒鉛が見つからない → 【②】→ いろいろな方法を試した", "", "オ So, they had to find another way to make pencils.", "だからほかの作り方を見つけなければならなかった", "→", "本文", "選択肢"),
          ("③ 今の芯とほぼ同じ → 【③】→ その会社は6本の芯を2枚の板に", "", "ウ … a pencil company in the U.S. found a new way to make pencils.", "アメリカの鉛筆会社が新しい作り方を見つけた", "→", "本文", "選択肢")]) +
 steps(["①：「手がよごれる」→ だから<b>木ではさんだ</b>（カ）→「これが最初の鉛筆」。",
        "②：「よい黒鉛が見つからない」→ だから<b>ほかの方法</b>をさがす（オ）→「いろいろな方法を試して」。",
        "③：あとの <b>The company</b>（その会社）が指すものが必要 → 会社が出てくるのはウとエ。エは「科学者が売った」で次の文（会社が6本作る方法）とつながらない → <b>ウ</b>。"]) +
 ans("① カ　② オ　③ ウ") +
 miss("<b>The company</b> の The は「前に出てきた」の合図。前の文に company がある選択肢をさがす。"))

q3 = qcard(3, "問3", "3点", "語句を並べかえる",
 prob("〔　〕内のすべての語句を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>In Shizuoka Prefecture, a〔 he / protecting / shrine / has / that / been / the pencil 〕used since 1617.</span>") +
 askline("「静岡県では、<b>ある神社が、家康が使った鉛筆を</b>1617年から<b>ずっと守っている</b>」。") +
 steps([("a のあとは名詞 → a <b>shrine</b>（神社）が主語。", chunks([("a shrine", "① 神社が", 1)])),
        ("since 1617（1617年から）→ 現在完了進行形 has been ～ing「ずっと～している」。", chunks([("has been protecting", "② ずっと守っている", 2)])),
        ("何を？ → the pencil。どんな鉛筆？ → <b>that he used</b>（彼＝家康が使った）。", chunks([("the pencil", "③ 鉛筆を", 3), ("that he used", "④ 家康が使った", 4)]))]) +
 grp(ans("shrine has been protecting the pencil that he"),
     touan("この形で書けば3点", "a〔 <span class='fill'>shrine has been protecting the pencil that he</span> 〕used since 1617.")) +
 gen([("the pencil has been protecting …", "shrine が主語", "鉛筆は守る側ではない"), ("he has been protecting …", "shrine", "家康は1617年からずっと守れない")]))

q4 = qcard(4, "問4", "各3点", "空欄 A・B に入る語を正しい形にする",
 prob("空欄 A 、B にあてはまる最も適切なものを、次の中から一つずつ選び、それぞれ正しい形にかえて書きなさい。<br><span class='en'>ask　be　give　go　have　show　turn　write</span>") +
 askline("A「日本で作られた鉛筆は博覧会で【A】」　B「もし鉛筆が【B】なければ、ずっと難しいだろう」。") +
 link(4, [("These pencils … were【A】in an exposition", "鉛筆は博覧会で【A】", "show → were shown", "展示された（受け身）", "→", "本文", "答え"),
          ("If there【B】no pencils, it would be …", "もし鉛筆がなかったら…だろう", "be → were", "仮定法の If there were", "→", "本文", "答え")]) +
 steps(["A：鉛筆は「見せる」側ではなく「<b>見せられた</b>（展示された）」→ 受け身 <b>were ＋ 過去分詞</b>。show の過去分詞は <b>shown</b>。",
        "B：うしろが <b>it would be</b>（～だろうに）→ 今の事実とちがう「もし～なら」＝ 仮定法。If there <b>were</b> ～（be 動詞は were）。"]) +
 ans("A shown　B were") +
 gen([("A showed", "shown", "were のあとは過去分詞（受け身）"), ("B are", "were", "would があるので仮定法 → 過去形"), ("B was", "were", "仮定法の be 動詞は were がふつう")]))

q5 = qcard(5, "問5", "3点", "this がさす内容を日本語で書く",
 prob("下線部 I thought this was amazing! の this は何をさしていますか。日本語で書きなさい。") +
 askline("this（これ）は<b>直前の文</b>の内容をさすことが多い。") +
 link(5, [("I thought this was amazing!", "これはすごいと思った", "It said you can draw a line about 50 km long!", "約50kmの長さの線が引ける", "←", "問題", "本文")]) +
 steps(["直前の文：It said（記事によると）you can draw a line about 50 km long。",
        "その前の問い「1本の鉛筆でどのくらい書けるか」とつなげて、<b>1本の鉛筆で</b>を入れて書く。文の終わりは「～こと。」"]) +
 grp(ans("1本の鉛筆で、約50kmの長さの線を引くことができること。"),
     touan("この形で書けば3点", "<span class='fill'>（たった）1本の鉛筆で、約50kmの長さの線を引くことができること。</span>")) +
 gen([("鉛筆が長く書けること。", "約50km", "数字（50km）まで書く"), ("インターネットで記事を読んだこと。", "記事の内容", "this は記事に書いてあったこと")]))

q6 = qcard(6, "問6", "各3点", "まとめの文の（1）〜（3）に2語ずつ",
 prob("次の英文は、本文の内容をまとめたものです。次の（1）～（3）に適切な英語を、それぞれ2語で書きなさい。<br><span class='en'>Tsuneo used pencils in elementary school, but he stopped（ 1 ）in junior high school. One day, he became interested in pencils because of an article in the newspaper. "
      "After researching them, he learned a lot of things about pencils. For example, he learned when and where the first pencils were made, and he learned how people（ 2 ）better and how pencils were introduced to Japan. "
      "He also learned many other things about pencils, for example, how long you can write with just one pencil. Tsuneo was（ 3 ）learn about the interesting history of pencils. He wants to know more about the history of other writing tools, too.</span>") +
 askline("本文の言葉を<b>まとめの文の形</b>に言いかえる。2語ずつ。") +
 link(6, [("(1) he stopped（　）in junior high school", "中学校では（　）をやめた", "after that, I only used mechanical pencils", "そのあとはシャープペンシルだけ", "→", "まとめ", "本文"),
          ("(2) how people（　）better", "人々がどうやってよりよい（　）", "Napoleon … asked a scientist to make better pencils", "もっとよい鉛筆を作る", "→", "まとめ", "本文"),
          ("(3) Tsuneo was（　）learn about …", "（　）知った", "It was very surprising to learn about.", "知ってとても驚いた", "→", "まとめ", "本文")]) +
 steps(["(1) stop ～ing ＝「～するのをやめる」。鉛筆を使うのをやめた → stopped <b>using them</b>。",
        "(2) how people ＋ 動詞（過去）＋ 名詞 better → people <b>made pencils</b> better（よりよい鉛筆を作った）。",
        "(3) be surprised to ～＝「～して驚く」。was のあと、learn の前 → <b>surprised to</b>。"]) +
 ans("(1) using them（using pencils）　(2) made pencils　(3) surprised to") +
 gen([("(1) to use", "using them", "stop to ～ は「～するために立ち止まる」。2語にもならない"), ("(2) make pencils", "made", "過去のこと"), ("(3) surprising to", "surprised", "人が驚く → surprised")]))

D3 = dict(n=3, title="鉛筆の歴史（Tsuneo の英文）", pt="34点", head=ASK3 + W3 + P3, qs=[q1, q2, q3, q4, q5, q6])
