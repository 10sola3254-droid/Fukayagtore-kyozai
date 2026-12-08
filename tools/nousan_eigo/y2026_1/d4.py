# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "下線部㋐の並べかえ（3番目と5番目）", "日本文「孤独を感じ、何をすべきかわからなかった」"),
    (2, "（㋑）痛みを感じた体の場所", "直前：塩水を<b>飲んだ</b>"),
    (3, "（㋒）先生が言ったこと", "直後：あごから水がたれる・味をたずねる"),
    (4, "下線部㋓ It が指すもの", "直前の文の主語"),
    (5, "下線部㋔ to start と同じ使い方の不定詞", "「～すること」かどうか"),
    (6, "（A）（B）グラスと湖での痛みの強さ", "第1段落（グラス）と第2段落（湖）の味"),
    (7, "本文と合う英文", "先生の言葉 the amount of pain"),
])

W = words([
    ("unhappy", "アンハッピィ", "不幸な"), ("alone", "アロウン", "ひとりで・孤独な"), ("salt", "ソールト", "塩"),
    ("mix", "ミックス", "混ぜる"), ("taste", "テイスト", "味がする・味わう"), ("terrible", "テリブル", "ひどい"),
    ("bitter", "ビタァ", "苦い"), ("pain", "ペイン", "痛み・苦しみ"), ("heart", "ハート", "心"),
    ("lake", "レイク", "湖"), ("in silence", "サイレンス", "だまって"), ("calm", "カーム", "おだやかな"),
    ("disappear", "ディサピア", "消える"), ("refreshing", "リフレッシング", "さわやかな"), ("pure", "ピュア", "混じりけのない"),
    ("amount", "アマウント", "量"), ("remain", "リメイン", "～のままである"), ("depend on ～", "ディペンド", "～しだいだ"),
])

P = passage("本文（塩と湖 ― 先生の教え）",
 para("第1段落：グラスの塩水") +
 sl("Once, / an unhappy man came to an old teacher / and told him / that he had a very sad life / and wanted to know / how he could change it.",
    "昔、 / ある不幸な男が年老いた先生のところに来て / 彼に言った / とても悲しい人生を送っていて / 知りたいと / どうすればそれを変えられるか。") +
 sl("[[1:He ( alone ／ and ／ didn't ／ felt ／ know ／ what ) to do.]]", "彼は孤独を感じ、何をすべきかわからなかった。") +
 sl("Every day seemed hard / and full of problems.", "毎日がつらく / 問題だらけに思えた。") +
 sl("He hoped / the teacher could help him.", "彼は願った / 先生が助けてくれることを。") +
 sl("The old teacher told the unhappy young man / to get some salt.", "年老いた先生はその不幸な若者に言った / 塩を取ってくるように。") +
 sl("He asked the young man / to mix it in a glass of water / [[2:and then drink it.]]", "先生は若者に求めた / それをグラス1杯の水に混ぜ / それから飲むように。") +
 sl("\"How does it taste?\" / the teacher asked.", "「どんな味がする？」と / 先生はたずねた。") +
 sl("\"It's terrible,\" / the young man said, / shaking his head.", "「ひどいです」と / 若者は言った / 首を横にふりながら。") +
 sl("[[6:The salt made the water very bitter]] / [[2:and hard to drink.]]", "塩のせいで水はとても苦くなり / 飲みにくかった。") +
 sl("He felt a pain / [[2:in his ( ㋑ ),]] / just like the pain in his heart.", "彼は痛みを感じた / （㋑）に / ちょうど心の痛みと同じように。") +
 para("第2段落：湖に入れた塩") +
 sl("The teacher laughed / and then asked the young man / to take another little bit of salt / and put it in a lake.", "先生は笑って / それから若者に求めた / もう少し塩を取って / 湖に入れるように。") +
 sl("The two men walked in silence / to the local lake / and then the young man threw the salt / into the lake.", "2人はだまって歩き / 地元の湖まで / そして若者は塩を投げ入れた / 湖に。") +
 sl("The lake was very big and calm.", "湖はとても大きくおだやかだった。") +
 sl("The water looked clean and fresh, / and the salt quickly disappeared.", "水はきれいで新鮮に見え / 塩はすぐに消えた。") +
 sl("The old man said, / \"Now [[3:( ㋒ ).\"]]", "老人は言った / 「さあ（㋒）」") +
 sl("[[3:As drops of water were falling]] / [[3:from the young man's chin,]] / [[3:the teacher asked, / \"How does the water taste now?\"]]", "水のしずくが落ちている間に / 若者のあごから / 先生はたずねた / 「今、水はどんな味がする？」") +
 sl("[[6:\"It's refreshing!\"]] / said the young man.", "「さわやかです！」と / 若者は言った。") +
 sl("Then the teacher asked him, / \"Can you taste the salt?\"", "そこで先生はたずねた / 「塩の味はするかい？」") +
 sl("The young man replied / that he did not taste any salt.", "若者は答えた / 塩の味は全くしないと。") +
 sl("[[4:The water tasted pure and sweet,]] / without any bitterness.", "水は澄んだあまい味がした / 苦みは全くなく。") +
 sl("[[4:<u>It</u>]] made him feel calm inside.", "それは彼の心を落ち着かせた。") +
 para("第3段落：先生の教え") +
 sl("The teacher sat next to the troubled young man, / took his hands, / and said,", "先生は困っている若者のとなりにすわり / 手を取って / 言った") +
 sl("\"The pain of life is pure salt / — no more, no less.", "「人生の苦しみはただの塩だ / ― それ以上でもそれ以下でもない。") +
 sl("You see, / [[7:the amount of pain in life remains the same,]] / [[7:exactly the same.]]", "いいかい、 / 人生の苦しみの量は同じままだ / ぴったり同じだ。") +
 sl("But the amount of the 'pain' we taste / depends on the bowl / we put it into.", "だが、私たちが味わう「苦しみ」の量は / 入れ物しだいだ / それを入れる。") +
 sl("So when you are in pain, / the best thing is [[5:<u>to start</u>]] / taking a large view of things.", "だから苦しいときは / いちばんよいのは始めることだ / 物事を大きな目で見ることを。") +
 sl("Stop being a glass. / Become a lake.\"", "グラスでいるのをやめなさい。 / 湖になりなさい。」") +
 para("第4段落：若者が気づいたこと") +
 sl("The young man thought deeply.", "若者は深く考えた。") +
 sl("He understood / that his problems were not smaller, / but his way of seeing them could change.", "彼はわかった / 問題が小さくなったのではなく / 問題の見方を変えられるのだと。") +
 sl("Life is big / and full of many things.", "人生は大きく / たくさんのことに満ちている。") +
 sl("[[6:If he stayed small like a glass,]] / [[6:the pain would feel ( A ).]]", "もしグラスのように小さいままなら / 苦しみは（A）感じられるだろう。") +
 sl("[[6:But if he thought like a big lake,]] / [[6:the pain would be ( B ).]]", "でも大きな湖のように考えれば / 苦しみは（B）だろう。") +
 note("〔注〕chin あご／exactly 正確に"))

q1 = qcard(1, "問1", "", "並べかえ（3番目と5番目）",
 prob("下線部㋐の（　）内の語を日本語に合うように並べかえるとき、3番目と5番目にくるもの。<br>「彼は孤独を感じ、何をすべきかわからなかった。」<br>" + en("He ( 1 alone　2 and　3 didn't　4 felt　5 know　6 what ) to do.") + ch("① 1－5", "② 2－5", "③ 3－6", "④ 6－4")) +
 askline("日本文の「<b>感じ、</b>」「<b>わからなかった</b>」の2つの動作を and でつなぐ。") +
 steps([("「孤独を感じ」＝ felt alone（feel ＋ 様子 ＝ ～と感じる）", chunks([("He", "彼は", 0), ("felt", "4 感じた", 1), ("alone", "1 孤独に", 1)])),
        ("「わからなかった」＝ didn't know。2つの動作を and でつなぐ。", chunks([("and", "2 そして", 3), ("didn't", "3", 2), ("know", "5 わからなかった", 2)])),
        ("「何をすべきか」＝ what to do（疑問詞 ＋ to ～）", chunks([("what", "6 何を", 4), ("to do", "すべきか", 0)])),
        ("全部並べてから数える：He <b>felt</b>(1) <b>alone</b>(2) {{and}}(3) <b>didn't</b>(4) {{know}}(5) <b>what</b>(6) to do.", None)]) +
 ans("②　2－5", "He felt alone and didn't know what to do.") +
 miss("3番目と5番目は「（　）の中で」数える。He から数えない。"))

q2 = qcard(2, "問2", "", "（㋑）痛みを感じた場所",
 prob("本文中の空欄（㋑）に入る最も適当なもの。" + ch("① ears", "② eyes", "③ heart", "④ mouth")) +
 askline("塩水を<b>飲んだ</b>あと、痛みを感じた体の場所。") +
 link(2, [("He felt a pain in his ( ㋑ )", "（㋑）に痛みを感じた", "drink it ／ very bitter and hard to drink", "飲む／とても苦くて飲みにくい")]) +
 bub("飲んで苦かった → 痛いのは<b>口</b>。後ろの just like the pain in his heart は「心の痛みと<b>同じような</b>」なので、heart そのものではない。") +
 ans("④　mouth") +
 ox([("①", "ears 耳", "×", "話に合わない", "聞いたのではなく飲んだ"), ("②", "eyes 目", "×", "話に合わない", "見たのではなく飲んだ"),
     ("③", "heart 心", "×", "ひっかけ", "後ろの like the pain in his heart は「たとえ」"), ("④", "mouth 口", "○", "○", "drink ／ bitter（苦い）")]) +
 miss("すぐ後ろの heart につられない。just like ～ は「～と同じように」というくらべる言い方。"))

q3 = qcard(3, "問3", "", "（㋒）先生が言ったこと",
 prob("本文中の空欄（㋒）に入る最も適当なもの。" + chl("① catch a fish from the lake", "② drink from the lake", "③ look at your face in the water", "④ throw stones into the lake")) +
 askline("先生が「さあ（㋒）」と言ったあと、若者がしたこと。<b>直後の文</b>がヒント。") +
 link(3, [("Now ( ㋒ ).", "さあ（㋒）", "drops of water were falling from the young man's chin ／ How does the water taste now?", "あごから水のしずくが落ちていた／今、水はどんな味がする？", "→", "問題の言葉", "空所のすぐあと")]) +
 bub("あごから水がたれる ＋ 「<b>味</b>」をたずねる → 若者は湖の水を<b>飲んだ</b>。") +
 ans("②　drink from the lake") +
 ox([("①", "湖から魚をつりなさい", "×", "本文にない", "魚の話はない"), ("②", "湖の水を飲みなさい", "○", "○", "あごから水 ＋ taste（味）"),
     ("③", "水に映る顔を見なさい", "×", "本文にない", "味をたずねる話につながらない"), ("④", "湖に石を投げなさい", "×", "本文にない", "投げたのは塩（threw the salt）")]) +
 miss("第1段落の「グラスの水を飲む」と同じことを、湖でもためしている。話の流れを思い出す。"))

q4 = qcard(4, "問4", "", "It が指すもの",
 prob("下線部㋓の It が表している内容。" + chl("① The old teacher's question", "② The pain in his heart", "③ The salt", "④ The water from the lake")) +
 askline("「<b>それ</b>が彼の心を落ち着かせた」の「それ」。") +
 link(4, [("It made him feel calm inside.", "それが心を落ち着かせた", "The water tasted pure and sweet", "水は澄んだあまい味がした")], cap="代名詞は「すぐ前の文の主語」から考える") +
 bub("It のすぐ前の文の主語は The water（湖の水）。「澄んだあまい水が心を落ち着かせた」で意味も通る。") +
 ans("④　The water from the lake") +
 ox([("①", "先生の質問", "×", "意味が合わない", "質問が心を落ち着かせたとは書いていない"), ("②", "心の痛み", "×", "逆", "痛みは落ち着かせるものではない"),
     ("③", "塩", "×", "逆", "塩の味はしなかった（did not taste any salt）"), ("④", "湖の水", "○", "○", "The water tasted pure and sweet")]) +
 miss("It は「前に出た1つのもの」。いちばん近い文の主語から当てはめて、意味が通るか読んで確かめる。"))

q5 = qcard(5, "問5", "", "不定詞の使い方（～すること）",
 prob("下線部㋔ to start と同じ用法の不定詞を含む文。" + chl("① Ann left Japan yesterday <u>to study</u> abroad.", "② I am very hungry now. Can I have something hot <u>to eat</u>?",
      "③ Kate was very surprised <u>to hear</u> the news.", "④ My brother loves baseball. His dream is <u>to be</u> a professional baseball player.")) +
 askline("the best thing is <b>to start</b> … ＝「いちばんよいのは<b>始めること</b>だ」。to start は「～すること」。") +
 tbl(["使い方", "意味", "見分け方"], [[">名詞のように使う", "～すること", "is ／ like ／ want の後ろ、主語の位置"], ["形容詞のように使う", "～するための・～すべき", "名詞（something など）の<b>すぐ後ろ</b>"], ["副詞のように使う", "～するために／～して（気持ちの原因）", "動作の目的・surprised などの後ろ"]]) +
 ans("④　His dream is to be …") +
 ox([("①", "留学する<b>ために</b>日本を出た", "×", "使い方がちがう", "目的（～するために）"), ("②", "何か温かい<b>食べるための</b>もの", "×", "使い方がちがう", "something を説明（～するための）"),
     ("③", "知らせを<b>聞いて</b>おどろいた", "×", "使い方がちがう", "気持ちの原因（～して）"), ("④", "夢はプロ野球選手に<b>なること</b>", "○", "○", "is ＋ to be ＝ ～すること")], head=("", "選択肢の訳", "", "理由")) +
 miss("「A is to ～」の形は「Aは～すること」。本文も選択肢④も is のすぐ後ろに to がある。"))

q6 = qcard(6, "問6", "", "（A）（B）グラスと湖をくらべる",
 prob("下線部㋕の空欄（A）・（B）に入る語（句）の組み合わせ。<br>" + en("If he stayed small like a glass, the pain would feel ( A ). But if he thought like a big lake, the pain would be ( B ).") +
      chl("①（A）less ／（B）very strong", "②（A）more ／（B）very strong", "③（A）very strong ／（B）less", "④（A）very strong ／（B）more")) +
 askline("<b>グラス</b>のとき（A）と<b>湖</b>のとき（B）で、苦しみは強いか弱いか。") +
 link(6, [("small like a glass ( A )", "グラスのように小さい", "The salt made the water very bitter", "塩で水がとても苦くなった（第1段落）"),
          ("like a big lake ( B )", "大きな湖のように", "It's refreshing!", "さわやか！（第2段落）")]) +
 bub("グラス ＝ とても苦い → 苦しみは<b>とても強い</b>（very strong）。湖 ＝ さわやか → 苦しみは<b>少ない</b>（less）。") +
 ans("③　(A) very strong ／ (B) less") +
 ox([("①", "グラス：少ない／湖：とても強い", "×", "逆", "グラスは苦い、湖はさわやか"), ("②", "グラス：多い／湖：とても強い", "×", "一部だけ合う", "湖で強くなるのは逆"),
     ("③", "グラス：とても強い／湖：少ない", "○", "○", "very bitter ⇔ refreshing"), ("④", "グラス：とても強い／湖：多い", "×", "一部だけ合う", "湖で多くなるのは逆")]) +
 miss("（A）だけで決めない。③と④は（A）が同じなので、（B）の湖のほうまで確かめる。"))

q7 = qcard(7, "問7", "", "本文と合う英文",
 prob("本文の内容と一致するもの。" + chl("① The teacher said the amount of pain in life did not change.", "② The teacher told the young man to walk around the lake.",
      "③ The young man felt he was too busy to have any time to rest in his daily life.", "④ The young man finally understood that it is important to live calmly along a lake.")) +
 askline("選択肢の<b>キーワード</b>（amount of pain ／ walk ／ busy ／ live along a lake）を本文でさがす。") +
 link(7, [("the amount of pain in life did not change", "人生の苦しみの量は変わらない", "the amount of pain in life remains the same", "人生の苦しみの量は同じままだ")]) +
 ans("①") +
 ox([("①", "先生は、人生の苦しみの量は変わらないと言った", "○", "○", "remains the same（同じままだ）＝ did not change"),
     ("②", "先生は若者に湖のまわりを歩くように言った", "×", "本文にない", "湖まで歩いた（walked to the lake）だけ"),
     ("③", "若者は忙しすぎて休む時間がないと感じていた", "×", "本文にない", "忙しいという話はない"),
     ("④", "若者は湖のそばで静かに暮らすのが大切だとわかった", "×", "本文にない", "わかったのは「見方を変えられる」こと")]) +
 miss("②は walk と lake が本文にあるのでつられやすい。around the lake（湖のまわり）までは書いていない。"))

D4 = dict(n=4, title="長文読解（物語：塩と湖）", pt="", head=ASK + W + INTROL + P, qs=[q1, q2, q3, q4, q5, q6, q7])
