# -*- coding: utf-8 -*-
# 2024年度 正智深谷 単願・第1回 英語　大問F〜H（長文）
from sg import *

ORD = lambda *o: "<br>" + "　".join(o)

# ---------------- 大問F トラ ----------------
F_PASS = passage("本文（トラ）",
 para("第1段落：しま模様・すむ所") +
 sl("Tigers are some of the most exciting animals / on Earth.", "トラは最もわくわくする動物の1つだ / 地球上で。") +
 sl("They are known for their amazing stripes / [[5:which are different on each tiger.]]", "トラはすばらしいしま模様で知られている / 1頭ずつちがう。") +
 sl("Like human fingerprints, / [[5:no two tigers have the same pattern.]]", "人間の指紋のように、 / 同じ模様のトラは2頭といない。") +
 sl("They belong to the cat family / [[5:and are the largest member of it.]]", "トラはネコ科に属し / その中で一番大きい。") +
 sl("Tigers live in different parts of the world. / They can be found / in Russia, China, India, and other Asian countries.", "トラは世界のいろいろな所にすむ。 / 見られる / ロシア、中国、インド、そのほかのアジアの国で。") +
 para("第2段落：食べもの") +
 sl("Tigers are carnivores. 【A】 / This means that they eat meat. 【B】", "トラは肉食動物だ。【A】 / つまり肉を食べるということだ。【B】") +
 sl("They are amazing hunters / and use their strong bodies and sharp claws / to catch their food. 【C】", "トラはすばらしい狩りの名人で / 強い体と鋭いつめを使う / えものをつかまえるのに。【C】") +
 sl("Their favorite meals / include deer, wild pigs, and other large animals. 【D】", "好きな食べものには / シカ、イノシシ、そのほかの大きな動物がある。【D】") +
 sl("[[1:This is about the weight]] / [[1:of a medium-sized dog.]]", "これはだいたいの重さだ / 中型犬の。") +
 para("第3段落：1頭でくらす") +
 sl("These fantastic animals are solitary, / [[5:meaning that they like to live alone.]]", "このすばらしい動物は単独で生活する、 / つまり1頭でくらすのを好む。") +
 sl("They also have a specific home area, / where they live and hunt.", "また決まった縄張りを持っている、 / そこでくらし狩りをする。") +
 sl("To mark their home area, / they use their scent / or scratches on trees.", "縄張りのしるしをつけるために、 / においを使う / または木のひっかき傷を。") +
 '<div class="lead" style="text-align:center">〔 ア 〕（4つの文が入る）</div>' +
 para("第4段落：絶滅のおそれ") +
 sl("Sadly, tigers are endangered.", "悲しいことに、トラは絶滅のおそれがある。") +
 sl("This means / that there are not many left in the wild.", "つまり / 野生にあまり残っていないということだ。") +
 sl("[[5:People have been hunting tigers]] / [[5:and taking over their homes]] / [[5:and this makes it harder for tigers to survive.]]", "人間はトラを狩り続け / すみかをうばい続けてきた / そしてそれがトラが生きのびるのを難しくしている。") +
 sl("We need to remember / that every animal, including the tiger, / plays an important part in ( イ ).", "覚えておく必要がある / トラをふくむすべての動物が / （イ）で大切な役割を果たしていることを。") +
 sl("[[3:Tigers help control the population of other animals]] / [[3:and help the health of the environment,]] / [[4:so we need to work hard to protect them.]]", "トラはほかの動物の数を調整するのを助け / 環境の健康を助けている、 / だから私たちはトラを守るためにがんばる必要がある。") +
 sl("We can do <u>this</u> / [[4:by making sure their homes are safe]] / [[4:and by teaching others about these amazing animals.]]", "私たちはこれをすることができる / すみかが安全であるようにすることによって / そしてこのすばらしい動物についてほかの人に教えることによって。") +
 sl("Tigers are important to our world, / and it is our job / to help them.", "トラは私たちの世界にとって大切で、 / 私たちの仕事だ / トラを助けることは。") +
 note("〔注〕fingerprint 指紋／carnivore 肉食動物／claw つめ／include 含む／solitary 単独で生活する／specific 特定の／scent におい／endangered 絶滅のおそれがある"))

F = Dai("F", "長文読解（説明文：トラ）",
 asklist([(1, "「一度に50ポンドの肉を食べる」の位置", "直後の This is about the weight"),
          (2, "〔ア〕4つの文の順番", "種類の紹介 → 例"),
          (3, "空所( イ )", "ほかの動物の数・環境の健康"),
          (4, "下線部(ウ) this の内容", "直前の protect them"),
          (5, "本文と一致するもの", "しま模様・大きさ・すみか")]) +
 words([("stripe", "ストライプ", "しま模様"), ("fingerprint", "フィンガプリント", "指紋"), ("pattern", "パタン", "模様"),
        ("belong to ～", "ビロング", "～に属する"), ("carnivore", "カーニヴォー", "肉食動物"), ("hunter", "ハンタ", "狩りをするもの"),
        ("claw", "クロー", "つめ"), ("deer", "ディア", "シカ"), ("weight", "ウェイト", "重さ"),
        ("solitary", "サリテリ", "単独で生活する"), ("endangered", "インデインジャド", "絶滅のおそれがある"), ("in the wild", "ワイルド", "野生で"),
        ("take over ～", "テイク オウヴァ", "～をうばう"), ("survive", "サヴァイヴ", "生きのびる"), ("population", "パピュレイション", "（生き物の）数"),
        ("environment", "インヴァイロンメント", "環境"), ("protect", "プロテクト", "守る"), ("balance", "バランス", "つり合い")]) + F_PASS,
 [
 R(1, "1文を入れる位置",
   "次の文は本文中の【A】〜【D】のどこに補うのが適切か。【A】は①、【B】は②、【C】は③、【D】は④。<br>They can eat up to 50 pounds of meat at once.",
   "「一度に50ポンド（約23kg）までの肉を食べられる」が入る場所。",
   link(1, [("50 pounds of meat", "50ポンドの肉（重さ）", "This is about the weight of a medium-sized dog.", "これはだいたい中型犬の重さだ", "→", "入れる文", "【D】の直後")]) +
   flow("好きな食べもの：シカ・イノシシ", "【D】<b>一度に50ポンド食べる</b>", "<b>これ</b>は中型犬の重さくらい"),
   "④　【D】", [("①", "【A】", "×", "話に合わない", "まだ「肉を食べる」の説明の前"),
                ("②", "【B】", "×", "話に合わない", "このあと狩りの話"),
                ("③", "【C】", "×", "話に合わない", "このあと好きな食べもの"),
                ("④", "【D】", "○", "順", "50ポンド ＝ 中型犬の重さ")],
   bub_="【D】の直後の This is about <b>the weight</b>（これは重さ）。This がさす「重さ」が入る文の50ポンド。"),
 R(2, "〔ア〕4つの文の順番",
   "〔ア〕には次の4つの文が入る。その最も適切な順番を選びなさい。<br>ア For instance, the Siberian tiger has a thick fur to keep warm in cold climates.<br>イ Each type is special and has unique features that help them live in their specific environments.<br>ウ On the other hand, the Bengal tiger has a lighter coat for hot environments.<br>エ There are different types of tigers, such as the Siberian tiger, Bengal tiger, and Sumatran tiger." +
   ORD("① イ→ア→エ→ウ", "② エ→ア→イ→ウ", "③ イ→ウ→エ→ア", "④ エ→イ→ア→ウ", "⑤ ア→ウ→エ→イ", "⑥ ア→イ→ウ→エ"),
   "つなぎの言葉（For instance・On the other hand）に注目して並べる。",
   tbl(["文", "意味", "役わり"], [["エ", "トラにはいろいろな種類がいる", "{{話題を出す}}（最初）"], ["イ", "それぞれの<b>種類</b>（Each type）は特別な特徴がある", "エを受けてまとめる"],
                                ["ア", "<b>たとえば</b>シベリアトラは厚い毛", "イの例（寒い所）"], ["ウ", "<b>一方</b>ベンガルトラは軽い毛", "アと反対の例（暑い所）"]]) +
   flow("エ 種類がいる", "イ 種類ごとの特徴", "ア たとえば寒い所", "ウ 一方、暑い所"),
   "④　エ→イ→ア→ウ", [("①", "イ→ア→エ→ウ", "×", "順", "Each type が先だと何の種類かわからない"),
                         ("②", "エ→ア→イ→ウ", "×", "順", "ア（例）とウ（反対の例）が切れる"),
                         ("④", "エ→イ→ア→ウ", "○", "順", "話題 → まとめ → 例 → 反対の例"),
                         ("⑥", "ア→イ→ウ→エ", "×", "順", "For instance で始められない")],
   "On the other hand（一方）は<b>直前と反対</b>の内容 → ア（寒い）のすぐ後ろにウ（暑い）。"),
 R(3, "空所(イ)",
   "空欄(イ)に入る最も適切な語句を選びなさい。" + CH("① keeping the balance of nature", "② seeing the world as it is", "③ finding a new way to survive", "④ living with humans in peace"),
   "「すべての動物は（イ）で大切な役割を果たす」の（イ）。",
   link(3, [("( イ )", "大切な役割", "Tigers help control the population of other animals and help the health of the environment", "ほかの動物の数を調整し、環境の健康を助ける", "＝", "問題の言葉", "次の文")]),
   "①", [("①", "自然のつり合いを保つこと", "○", "○", "数の調整・環境の健康"),
          ("②", "世界をありのままに見ること", "×", "ない", ""),
          ("③", "生きのびる新しい方法を見つけること", "×", "ない", ""),
          ("④", "人間と平和に暮らすこと", "×", "ない", "")],
   bub_="次の文が（イ）の<b>具体例</b>。動物の数を調整する ＝ 自然の<b>バランス</b>を保つ。"),
 R(4, "下線部(ウ) this の内容",
   "下線部(ウ)を具体的に説明したものとして、最も適切なものを選びなさい。" + CH("① トラを捕まえること", "② トラを保護すること", "③ トラの数を制限すること", "④ トラの生態を知ること"),
   "We can do this（私たちはこれをすることができる）の this。",
   link(4, [("do this", "これをする", "we need to work hard to protect them", "トラを守るためにがんばる", "＝", "問題の言葉", "直前の文")]),
   "②", [("①", "捕まえる", "×", "逆", "狩りは問題として書かれている"),
          ("②", "保護する", "○", "○", "protect them"),
          ("③", "数を制限する", "×", "人", "数を調整するのはトラ"),
          ("④", "生態を知る", "×", "一部", "教えることは「守る方法」の1つ")],
   "this の後ろ by 〜（〜することによって）は<b>方法</b>。方法の中身（教える）ではなく、目的の「守る」を選ぶ。"),
 R(5, "本文と一致するもの",
   "本文の内容と一致するものとして、最も適切なものを選びなさい。" + CH("① All tigers have the same stripe pattern.", "② Tigers are in danger because people hunt them and destroy their homes.", "③ Tigers are the biggest animal in the world.", "④ Tigers like to live in large groups and hunt larger animals."),
   "本文と合うもの。",
   link(5, [("people hunt them and destroy their homes", "人が狩り、すみかをこわす", "People have been hunting tigers and taking over their homes", "人間はトラを狩り、すみかをうばってきた", "＝", "選択肢の言葉", "本文の言葉")]),
   "②", [("①", "すべて同じ模様", "×", "逆", "no two tigers have the same pattern"),
          ("②", "人が狩り、すみかをこわすので危険", "○", "○", "hunting・taking over their homes"),
          ("③", "世界で一番大きい動物", "×", "一部", "ネコ科の中で一番大きい"),
          ("④", "大きな群れでくらす", "×", "逆", "like to live alone")],
   "③は the largest member of it（<b>ネコ科の中で</b>一番大きい）。世界の動物の中ではない。"),
 ])

# ---------------- 大問G 夢 ----------------
G_PASS = passage("本文（夢はどうして見るの？）",
 para("第1段落：夢とは") +
 sl("Dreams are like stories / our brains tell us / while we are sleeping.", "夢は物語のようなものだ / 脳が私たちに話す / 眠っている間に。") +
 sl("Think of your brain / as a movie director, / creating all kinds of shows / when you close your eyes at night.", "脳を考えてみよう / 映画監督として、 / いろいろなショーを作る / 夜に目を閉じると。") +
 sl("But how do dreams happen? / Let's find out!", "でも夢はどうやって起こるのだろう？ / 調べてみよう！") +
 '<div class="lead" style="text-align:center">〔 ア 〕（4つの文が入る）</div>' +
 para("第2段落：レム睡眠") +
 sl("In REM sleep, / our brain is very ( イ ).", "レム睡眠のとき、 / 脳はとても（イ）だ。") +
 sl("[[2:It's almost as busy]] / [[2:as when we're awake!]]", "ほとんど同じくらい忙しい / 起きているときと！") +
 sl("Scientists think / that in this stage, / our brain is sorting and storing memories, / [[5:solving problems,]] / and learning new things.", "科学者は考えている / この段階では、 / 脳は記憶を整理し保存し、 / 問題を解決し、 / 新しいことを学んでいると。") +
 sl("The dreams we see / might be a mix of all this activity.", "私たちが見る夢は / これらすべての活動がまざったものかもしれない。") +
 para("第3段落：夢の登場人物") +
 sl("Now, / what about the characters, places, and things / in our dreams?", "では、 / 登場人物や場所や物はどうだろう / 夢の中の？") +
 sl("These often come from / our memories and imagination.", "これらはよく〜から来る / 記憶と想像から。") +
 sl("Your brain mixes these up / like a cook mixes ingredients / to cook something new.", "脳はこれらをまぜる / 料理人が材料をまぜるように / 新しいものを作るために。") +
 sl("That's why / you might dream about flying to the moon, / but with your best friend and your pet dog.", "だから / 月へ飛んでいく夢を見るかもしれない、 / でも親友とペットの犬と一緒に。") +
 para("第4段落：夢の役わり") +
 sl("Some people think / that dreams might be like ( ウ ).", "考える人もいる / 夢は（ウ）のようなものかもしれないと。") +
 sl("[[3:If you dream about giving a speech,]] / [[3:it could help you feel less nervous]] / [[3:when you actually do it.]]", "スピーチをする夢を見たら、 / 緊張を減らすのに役立つかもしれない / 本当にするときに。") +
 sl("[[4:Others believe]] / [[4:dreams can help us solve problems]] / [[4:or even give us new ideas.]]", "ほかの人は信じている / 夢は問題の解決を助け / 新しいアイデアさえくれると。") +
 sl("( エ ), / [[4:one artist was looking for a special design]] / to use for a piece of jewelry.", "（エ）、 / ある芸術家が特別なデザインをさがしていた / 宝石に使うための。") +
 sl("She spent weeks / trying to create the design, / but nothing worked.", "彼女は何週間もかけた / デザインを作ろうとして、 / でも何もうまくいかなかった。") +
 sl("She went to sleep / and thought about her problem.", "彼女は眠りにつき / 問題について考えた。") +
 sl("[[5:When she woke up,]] / [[5:she remembered dreaming about the design]] / [[5:she was looking for.]]", "目が覚めると、 / デザインの夢を見たことを思い出した / さがしていた。") +
 para("第5段落：気持ちを助ける") +
 sl("Dreams can also help our feelings.", "夢は気持ちも助けてくれる。") +
 sl("If you're sad or scared, / sometimes your brain will make a dream / to help you understand those feelings / and find a way to feel better.", "悲しかったりこわかったりすると、 / 脳が夢を作ることがある / その気持ちを理解し / 気分がよくなる方法を見つけるのを助けるために。") +
 para("第6段落：まとめ") +
 sl("Dreams are a way for your brain / to sort things out, / get ready for another day, / and even have some fun / while you're sleeping.", "夢は脳にとっての方法だ / ものごとを整理し、 / 次の日の準備をし、 / 楽しむことさえする / 眠っている間に。") +
 sl("Isn't it amazing / what our brains can do, / even when we're not awake?", "すばらしくないだろうか / 脳ができることは、 / 起きていないときでさえ？") +
 note("〔注〕REM sleep レム睡眠／sort 整理する／store 保存する／solve 解決する／ingredient 材料／scared 怖がっている／jewelry 宝石"))

G = Dai("G", "長文読解（説明文：夢）",
 asklist([(1, "〔ア〕4つの文の順番", "First・Also・REM の説明・This is the stage"),
          (2, "空所( イ )", "直後の as busy as when we're awake"),
          (3, "空所( ウ )", "次の文：スピーチの夢 → 本番で緊張しない"),
          (4, "空所( エ )", "前が考え、後ろが芸術家の話"),
          (5, "本文と一致するもの", "芸術家の話")]) +
 words([("brain", "ブレイン", "脳"), ("director", "ディレクタ", "監督"), ("happen", "ハプン", "起こる"),
        ("stage", "ステイジ", "段階"), ("awake", "アウェイク", "起きている"), ("memory", "メモリ", "記憶"),
        ("activity", "アクティヴィティ", "活動"), ("imagination", "イマジネイション", "想像"), ("ingredient", "イングリーディエント", "材料"),
        ("nervous", "ナーヴァス", "緊張した"), ("actually", "アクチュアリ", "実際に"), ("design", "ディザイン", "デザイン"),
        ("wake up", "ウェイク アップ", "目が覚める"), ("scared", "スケアド", "こわがって"), ("sort ～ out", "ソート アウト", "～を整理する")]) + G_PASS,
 [
 R(1, "〔ア〕4つの文の順番",
   "〔ア〕には次の4つの文が入る。その最も適切な順番を選びなさい。<br>ア This is the stage when most dreams happen.<br>イ First, when we sleep, our brain doesn't turn off and is still working.<br>ウ Also, we have different stages of sleep, and one of them is called “REM sleep.”<br>エ REM stands for Rapid Eye Movement, and it's the part of sleep when our eyes move quickly under our closed eyelids." +
   ORD("① イ→ア→エ→ウ", "② ウ→エ→イ→ア", "③ イ→ウ→エ→ア", "④ ウ→イ→ア→エ", "⑤ イ→エ→ウ→ア", "⑥ ウ→ア→エ→イ"),
   "First（まず）・Also（また）と、REM の説明の順番を考える。",
   tbl(["文", "意味", "手がかり"], [["イ", "<b>まず</b>、眠っても脳は働いている", "{{First}} → 最初"], ["ウ", "<b>また</b>、睡眠には段階があり、1つは「レム睡眠」", "Also → 2つ目"],
                                ["エ", "REM とは「急速眼球運動」、目が動く段階", "ウの REM を説明"], ["ア", "<b>これが</b>ほとんどの夢が起こる段階", "This ＝ レム睡眠"]]) +
   flow("イ まず", "ウ また：レム睡眠", "エ REM の説明", "ア それが夢の段階") + '<div class="small">ア のあとに本文 In REM sleep, … が続く。</div>',
   "③　イ→ウ→エ→ア", [("①", "イ→ア→エ→ウ", "×", "順", "ア の This が何かわからない"),
                         ("②", "ウ→エ→イ→ア", "×", "順", "First が3番目になる"),
                         ("③", "イ→ウ→エ→ア", "○", "順", "まず → また → 説明 → それが夢の段階"),
                         ("⑤", "イ→エ→ウ→ア", "×", "順", "REM が出る前に説明している")],
   "First は最初、Also は2つ目以降。<b>REM という言葉が出てから</b> REM の説明（エ）。"),
 R(2, "空所(イ)",
   "空欄(イ)に入る最も適切な語を選びなさい。" + CH("① active", "② strong", "③ quiet", "④ free"),
   "「レム睡眠のとき、脳はとても（イ）だ」の（イ）。",
   link(2, [("very ( イ )", "とても（イ）", "It's almost as busy as when we're awake!", "起きているときとほとんど同じくらい忙しい", "＝", "問題の言葉", "次の文")]),
   "①　active", [("①", "active　活発な", "○", "○", "busy（忙しい）＝ 活発"),
                  ("②", "strong　強い", "×", "意味が合わない", ""),
                  ("③", "quiet　静かな", "×", "逆", "忙しく働いている"),
                  ("④", "free　ひまな", "×", "逆", "")],
   bub_="次の文が言いかえ。busy（忙しい）・sorting・storing・solving … ＝ <b>活発</b>に働いている。"),
 R(3, "空所(ウ)",
   "空欄(ウ)に入る最も適切な語句を選びなさい。" + CH("① books for children", "② tests at school", "③ help of others", "④ practice for real life"),
   "「夢は（ウ）のようなものかもしれない」の（ウ）。",
   link(3, [("like ( ウ )", "（ウ）のようなもの", "If you dream about giving a speech, it could help you feel less nervous when you actually do it.", "スピーチの夢を見ると、本番で緊張しにくい", "＝", "問題の言葉", "次の文")]),
   "④", [("①", "子ども向けの本", "×", "ない", ""),
          ("②", "学校のテスト", "×", "ない", ""),
          ("③", "他人の助け", "×", "ない", ""),
          ("④", "現実の生活のための練習", "○", "○", "夢で練習 → 本番で緊張しない")],
   bub_="夢でスピーチ → 本番（actually）で楽になる ＝ 夢は本番の<b>練習</b>。"),
 R(4, "空所(エ)",
   "空欄(エ)に入る最も適切な語(句)を選びなさい。" + CH("① However", "② So", "③ For example", "④ Also"),
   "（エ）の前と後ろの関係。",
   link(4, [("前：考え", "", "dreams can help us solve problems or even give us new ideas", "夢は問題解決を助け、アイデアをくれる", "→", "", ""),
            ("後ろ：具体的な話", "", "one artist was looking for a special design …", "ある芸術家がデザインを夢で見つけた", "＝", "", "")]),
   "③　For example", [("①", "However　しかし", "×", "意味が合わない", "反対の話ではない"),
                       ("②", "So　だから", "×", "意味が合わない", "結果ではない"),
                       ("③", "For example　たとえば", "○", "○", "考え → その例"),
                       ("④", "Also　また", "×", "意味が合わない", "別の考えではない")],
   "後ろに<b>特定の1人（one artist）の話</b>が来たら、前の考えの<b>例</b>。"),
 R(5, "本文と一致するもの",
   "本文の内容と一致するものとして、最も適切なものを選びなさい。" + CH("① 夢の内容は意志の力で変えることができる。", "② 夢の内容は過去の経験にのみ基づいている。", "③ 夢は現実の世界で抱えている問題の解決に役立つことがある。", "④ 夢の世界は現実の世界とは全く関係がない。"),
   "本文と合うもの。",
   link(5, [("問題の解決に役立つ", "選択肢③", "dreams can help us solve problems / she remembered dreaming about the design", "夢は問題解決を助ける／さがしていたデザインを夢で見た", "＝", "選択肢の言葉", "本文の言葉")]),
   "③", [("①", "意志の力で変えられる", "×", "ない", ""),
          ("②", "過去の経験にのみ基づく", "×", "一部", "記憶と<b>想像</b>から来る"),
          ("③", "問題の解決に役立つことがある", "○", "○", "solve problems・芸術家の話"),
          ("④", "現実と全く関係ない", "×", "逆", "記憶・気持ち・スピーチの練習")],
   "②の「<b>のみ</b>」に注意。本文は memories <b>and imagination</b>。"),
 ])

# ---------------- 大問H スーザンとマーク ----------------
H_PASS = passage("本文（スーザンとマーク）",
 para("場面1：バスに乗る女性") +
 sl("A young woman with a white stick / carefully got onto the bus.", "白いつえを持った若い女性が / 注意深くバスに乗った。") +
 sl("She paid the driver / and, while she was using her spare hand / to feel the seats, / walked along the aisle / until she reached the seat / he'd told her was empty.", "彼女は運転手に料金をはらい / あいている手を使って / 座席をさわりながら、 / 通路を歩いた / 座席に着くまで / 運転手があいていると言った。") +
 sl("Then she sat down, / placed her bag on her lap / and put her stick against her leg.", "それから座り、 / かばんをひざに置き / つえを足に立てかけた。") +
 para("場面2：目が見えなくなったスーザン") +
 sl("It was a year ago / that Susan, 34, <u>became blind</u>.", "1年前のことだった / 34歳のスーザンが目が見えなくなったのは。") +
 sl("[[1:Due to a medical error]] / she was suddenly thrown / into a world of darkness and anger.", "医療ミスのために / 彼女は突然投げこまれた / 暗やみと怒りの世界に。") +
 sl("Once a truly independent woman, / Susan now felt weak and helpless, / and disliked having to trouble everyone around her.", "かつては本当に自立した女性だったが、 / 今は弱く無力に感じ、 / まわりのみんなに迷惑をかけるのがいやだった。") +
 sl("“Why did this happen to me?” she would ask, / but she got no answer.", "「どうして私にこんなことが？」とよくたずねた、 / でも答えはなかった。") +
 sl("And even though she cried and complained, / she knew / her sight was never going to return.", "泣いて不満を言っても、 / 彼女はわかっていた / 視力は決して戻らないと。") +
 sl("Just living each day was difficult. / She was happy / she had her husband Mark.", "毎日生活するだけで大変だった。 / 彼女はうれしかった / 夫のマークがいることが。") +
 para("場面3：マークの決意") +
 sl("Mark was an Air Force officer / and he loved Susan / with all of his heart.", "マークは空軍の将校で / スーザンを愛していた / 心から。") +
 sl("When she first lost her sight, / he watched her suffer / and decided to help his wife / get the strength and confidence / she needed to become independent again.", "彼女が最初に視力を失ったとき、 / 彼は彼女が苦しむのを見て / 妻を助けようと決めた / 強さと自信を手に入れるのを / ふたたび自立するのに必要な。") +
 sl("Finally, / Susan thought ( イ ).", "ついに、 / スーザンは（イ）と思った。") +
 sl("[[2:But now she was too scared to take the bus.]] / [[2:Mark offered to drive her to work each day.]]", "でも今はこわくてバスに乗れなかった。 / マークは毎日車で職場まで送ると申し出た。") +
 para("場面4：バスで行ってほしい") +
 sl("At first, / this seemed to be a good idea.", "はじめは、 / これは良い考えに思えた。") +
 sl("Soon, however, / Mark realized / that it was difficult, / and cost a lot of money.", "しかしすぐに、 / マークは気づいた / それは大変で、 / お金がたくさんかかると。") +
 sl("How could he tell Susan / that she had to take the bus again?", "どうやってスーザンに言えるだろう / またバスに乗らなければならないと？") +
 sl("When Mark told her, / Susan said, / “I'm blind! / How should I know where I'm going? / I feel like you're leaving me.”", "マークが伝えると、 / スーザンは言った、 / 「私は目が見えないのよ！ / どこに向かっているかどうしてわかるの？ / あなたに見捨てられる気がする。」") +
 sl("Mark's heart broke / to hear these words, / so he promised Susan / that [[3:each morning and evening / he would ride the bus with her]] / [[3:until she got the hang of <u>it</u>.]]", "マークの心は痛んだ / この言葉を聞いて、 / だからスーザンに約束した / 毎朝毎晩 / 一緒にバスに乗ると / 彼女がそれのこつをつかむまで。") +
 para("場面5：2週間の練習") +
 sl("[[7:Each day, for two weeks,]] / [[7:Mark, dressed in his uniform,]] / [[7:accompanied Susan to and from work.]]", "毎日、2週間、 / マークは制服を着て、 / スーザンの通勤に付きそった。") +
 sl("[[7:He taught her how to rely on her hearing]] / [[7:to decide where she was,]] / and how to get used to her new environment.", "彼は耳にたよる方法を教えた / 自分がどこにいるか判断するために、 / そして新しい環境に慣れる方法を。") +
 sl("He helped her become friends / with the bus drivers / who could watch out for her, / and save her a seat.", "彼は彼女が友だちになるのを手伝った / バスの運転手たちと / 彼女に気を配り、 / 席をとっておいてくれる。") +
 sl("He made her laugh, / even on those not-so-good days.", "彼は彼女を笑わせた / あまり良くない日でさえ。") +
 sl("Each morning / they made the journey together. 【A】", "毎朝 / 2人は一緒に通った。【A】") +
 sl("[[4:After that, / Mark would take a taxi / back to his office.]] 【B】", "そのあと、 / マークはタクシーに乗った / 自分の職場に戻るために。【B】") +
 sl("But Mark knew / Susan would soon be able to ride the bus / on her own. 【C】", "でもマークはわかっていた / スーザンはもうすぐバスに乗れるようになると / 1人で。【C】") +
 sl("He believed / that she would never give up. 【D】", "彼は信じていた / 彼女は決してあきらめないと。【D】") +
 para("場面6：1人で") +
 sl("Finally, / Susan decided / that she was ready to try the trip alone.", "ついに、 / スーザンは決めた / 1人で通う準備ができたと。") +
 sl("Monday morning arrived, / and before she left, / she threw her arms around Mark.", "月曜の朝が来て、 / 出かける前、 / 彼女はマークに抱きついた。") +
 sl("She thought of his loyalty, / his patience, / his love / and her eyes filled with tears.", "彼女は彼の誠実さ、 / 忍耐強さ、 / 愛を思い / 目に涙があふれた。") +
 sl("That morning / for the first time, / they went their separate ways.", "その朝 / 初めて、 / 2人は別々の道を行った。") +
 sl("Each day went perfectly. / She was doing it! / She was going to work / all on her own!", "毎日うまくいった。 / やっている！ / 職場に通っている / すっかり1人で！") +
 para("場面7：運転手の言葉") +
 sl("On Friday morning, / as Susan was paying her fare, / the driver said, / “Oh, you are so lucky.”", "金曜の朝、 / スーザンが料金をはらっていると、 / 運転手が言った、 / 「ああ、あなたはとても幸運だ。」") +
 sl("Susan didn't know / if the driver was speaking to her or not.", "スーザンはわからなかった / 運転手が自分に話しているのかどうか。") +
 sl("So she asked the driver, / “Why do you say that?”", "それで彼女は運転手にたずねた、 / 「どうしてそう言うの？」") +
 sl("The driver answered, / “It must feel so good / to be taken care of and protected / like you are.”", "運転手は答えた、 / 「きっととても気持ちがいいだろうね / 世話をされ守られるのは / あなたのように。」") +
 sl("[[5:Susan didn't know what he was talking about,]] / so she asked again, / ( エ )", "スーザンは彼が何の話をしているのかわからなかった、 / それでまたたずねた、 / （エ）") +
 sl("The driver answered, / “You know, / every morning for the past week, / [[6:that gentleman in the uniform]] / [[6:has been standing across the road]] / [[6:watching you when you leave the bus.]]", "運転手は答えた、 / 「ほら、 / この1週間毎朝、 / 制服のあの紳士が / 道の向こうに立っているんだよ / あなたがバスを降りるのを見ながら。") +
 sl("He makes sure / you cross the street safely / and he watches you ( オ ).", "彼は確かめている / あなたが安全に道をわたるのを / そしてあなたを見守っている（オ）。") +
 sl("Then he blows you a kiss, / and walks away. / You are very lucky.”", "それから投げキスをして、 / 去っていく。 / あなたはとても幸運だ。」") +
 para("場面8：見えなくても") +
 sl("Tears of happiness / ran down Susan's cheeks.", "うれし涙が / スーザンのほおを流れた。") +
 sl("For although she couldn't see him / with her eyes, / [[7:she had always felt Mark's presence.]]", "というのも、彼を見ることはできなかったが / 目で、 / いつもマークの存在を感じていたからだ。") +
 sl("She was so lucky, / for he had given her a gift / more powerful than sight, / a gift she didn't need to see to believe / — the gift of love / that brought light to the darkness.", "彼女はとても幸運だった、 / 彼は贈り物をくれていたから / 視力よりも力強い、 / 見なくても信じられる贈り物を / — 愛という贈り物を / 暗やみに光をもたらした。") +
 note("〔注〕aisle 通路／independent 自立した／complain 不満を言う／suffer 苦しむ／strength 強さ／confidence 自信／accompany 付き添う／rely on 頼る／get used to 慣れる／loyalty 誠実さ／patience 忍耐強さ／separate 別々の／presence 存在／fare 運賃"))

H = Dai("H", "長文読解（物語：スーザンとマーク）",
 asklist([(1, "下線部(ア) 目が見えなくなった理由", "すぐ後ろの Due to 〜"),
          (2, "空所( イ ) スーザンが思ったこと", "But now … too scared to take the bus"),
          (3, "下線部(ウ) it の内容", "マークが一緒に乗ったもの"),
          (4, "「車で送るより高く、つかれた」の位置", "This ＝ タクシー"),
          (5, "空所( エ ) スーザンがまたたずねたこと", "何の話かわからない"),
          (6, "空所( オ ) 見守っているのはいつまで", "バスを降りて道をわたったあと"),
          (7, "本文と「一致しない」もの", "Finally のあとのスーザン")]) +
 words([("stick", "スティック", "つえ"), ("aisle", "アイル", "通路"), ("lap", "ラップ", "ひざ"),
        ("blind", "ブラインド", "目が見えない"), ("due to ～", "デュー トゥ", "～のために"), ("medical error", "メディカル エラ", "医療ミス"),
        ("independent", "インディペンデント", "自立した"), ("sight", "サイト", "視力"), ("suffer", "サファ", "苦しむ"),
        ("confidence", "カンフィデンス", "自信"), ("offer to ～", "オーファ", "～しようと申し出る"), ("get the hang of ～", "ハング", "～のこつをつかむ"),
        ("accompany", "アカンパニ", "付き添う"), ("rely on ～", "リライ", "～にたよる"), ("journey", "ジャーニ", "移動・旅"),
        ("fare", "フェア", "運賃"), ("blow a kiss", "ブロウ", "投げキスをする"), ("presence", "プレズンス", "存在")]) + H_PASS,
 [
 R(1, "下線部(ア)　目が見えなくなった理由",
   "下線部(ア) became blind の理由として、最も適切なものを選びなさい。" + CH("① ストレス", "② 医療ミス", "③ 交通事故", "④ 病気"),
   "スーザンが目が見えなくなった理由。すぐ後ろの文。",
   link(1, [("理由", "", "Due to a medical error", "医療ミスのために", "＝", "問題の言葉", "本文の言葉")]),
   "②", [("①", "ストレス", "×", "ない", ""),
          ("②", "医療ミス", "○", "○", "a medical error"),
          ("③", "交通事故", "×", "ない", ""),
          ("④", "病気", "×", "ない", "")],
   bub_="due to 〜 ＝「〜<b>のために</b>（理由）」。medical ＝ 医療の、error ＝ まちがい。"),
 R(2, "空所(イ)　スーザンが思ったこと",
   "空欄(イ)に入る最も適切な語句を選びなさい。" + CH("① she was happy to ride the bus", "② she wanted to stay home", "③ she wanted him to come with her", "④ she was ready to return to her job"),
   "「ついに、スーザンは（イ）と思った。<b>でも</b>こわくてバスに乗れなかった」の（イ）。",
   link(2, [("Finally … ( イ ). But …", "ついに（イ）。でも…", "she was too scared to take the bus / Mark offered to drive her to work", "こわくてバスに乗れない／職場まで車で送ると申し出た", "→", "問題の言葉", "次の文")]) +
   flow("マークが自立を助ける", "ついに<b>仕事に戻れる</b>と思った", "でもバスがこわい", "職場まで車で送る"),
   "④", [("①", "バスに乗るのがうれしい", "×", "逆", "バスはこわい"),
          ("②", "家にいたい", "×", "逆", "このあと職場に送る"),
          ("③", "一緒に来てほしい", "×", "話に合わない", "But でつながらない"),
          ("④", "仕事に戻る準備ができた", "○", "○", "→ でもバスがこわい → 車で職場へ")],
   "But（でも）の前後は<b>反対の気持ち</b>。「戻れる（前向き）」⇔「こわい」。"),
 R(3, "下線部(ウ) it の内容",
   "下線部(ウ)を具体的に説明したものとして、最も適切なものを選びなさい。" + CH("① バスに乗車すること", "② 仕事に復帰すること", "③ 職場まで車で送ってもらうこと", "④ 新しい職場に慣れること"),
   "until she got the hang of it（彼女がそれのこつをつかむまで）の it。",
   link(3, [("it", "それ", "he would ride the bus with her", "一緒にバスに乗る", "＝", "問題の言葉", "同じ文の前半")]),
   "①", [("①", "バスに乗ること", "○", "○", "ride the bus のこつ"),
          ("②", "仕事に復帰すること", "×", "話に合わない", ""),
          ("③", "車で送ってもらう", "×", "逆", "車をやめてバスにする話"),
          ("④", "新しい職場に慣れる", "×", "ない", "新しい「環境」で、職場ではない")],
   "get the hang of 〜 ＝「〜の<b>こつをつかむ</b>」。何のこつ？ → 1人で<b>バスに乗る</b>こと。"),
 R(4, "1文を入れる位置",
   "次の文は本文中の【A】〜【D】のどこに補うのが適切か。【A】は①、【B】は②、【C】は③、【D】は④。<br>This cost more money and was more tiring than driving her.",
   "「これは彼女を車で送るより<b>お金がかかり、つかれた</b>」が入る場所。This は何？",
   link(4, [("This", "これ（お金・つかれる）", "After that, Mark would take a taxi back to his office.", "そのあと、マークはタクシーで職場に戻った", "＝", "入れる文", "【B】の直前")]) +
   flow("毎朝一緒にバス", "そのあと<b>タクシー</b>で職場へ", "【B】<b>これ</b>は車より高くてつかれる", "でも、もうすぐ1人で乗れると知っていた"),
   "②　【B】", [("①", "【A】", "×", "話に合わない", "タクシーの話がまだ出ていない"),
                ("②", "【B】", "○", "順", "タクシー → 高くてつかれる → でも(But)"),
                ("③", "【C】", "×", "話に合わない", ""),
                ("④", "【D】", "×", "話に合わない", "")],
   "次の But（でも）とつながるのは「大変だった」話。<b>大変 → でも1人で乗れるようになる</b>と信じていた。"),
 R(5, "空所(エ)　またたずねたこと",
   "空欄(エ)に入る最も適切な語句を選びなさい。" + CH("① “What do you do?”", "② “What do you think?”", "③ “What do you mean?”", "④ “What do you want?”"),
   "何の話かわからなかったスーザンが、またたずねた言葉。",
   link(5, [("( エ )", "スーザンの質問", "Susan didn't know what he was talking about", "彼が何の話をしているのかわからなかった", "→", "（　）", "前の文")]),
   "③", [("①", "お仕事は何ですか", "×", "話に合わない", ""),
          ("②", "どう思いますか", "×", "話に合わない", ""),
          ("③", "どういう意味ですか", "○", "○", "わからないので意味をたずねる"),
          ("④", "何がほしいのですか", "×", "話に合わない", "")],
   "What do you mean? ＝「<b>どういう意味？</b>」。相手の話がわからないときの決まった言い方。"),
 R(6, "空所(オ)　いつまで見守る？",
   "空欄(オ)に入る最も適切な語句を選びなさい。" + CH("① until you go back home", "② until you get off the bus", "③ until you get on the bus", "④ until you enter your office building"),
   "「彼はあなたが安全に道をわたるのを確かめ、（オ）まで見守る」の（オ）。",
   link(6, [("watches you ( オ )", "（オ）まで見守る", "watching you when you leave the bus … you cross the street safely", "バスを降りるときから見て、道をわたるのを確かめる", "→", "問題の言葉", "本文の言葉")]) +
   flow("バスを降りる", "道をわたる", "<b>職場の建物に入る</b>まで見守る", "投げキスをして去る"),
   "④", [("①", "家に帰るまで", "×", "時", "朝の話"),
          ("②", "バスを降りるまで", "×", "時", "降りたあとから見ている"),
          ("③", "バスに乗るまで", "×", "時", ""),
          ("④", "職場の建物に入るまで", "○", "順", "降りる → わたる → 職場に入る")],
   "マークは道の向こう（降りる場所）にいる。<b>降りたあと</b>のことを選ぶ。"),
 R(7, "本文と一致しないもの",
   "本文の内容と<b>一致しないもの</b>を選びなさい。" + CH("① Susan could not see Mark, but she knew he was always with her.", "② For two weeks, Mark went with Susan on the bus, wearing his uniform.", "③ The story teaches us that love and support can help us get through hard times.", "④ Finally, Susan got so nervous that she could not take the bus alone to her work.", "⑤ Mark taught Susan how to know where she was on the bus."),
   "本文と<b>合わない</b>もの。",
   link(7, [("1人でバスに乗れなかった", "選択肢④", "Susan decided that she was ready to try the trip alone … She was going to work all on her own!", "1人で通う準備ができた … すっかり1人で通っている！", "⇔", "選択肢の言葉", "本文の言葉")]),
   "④", [("①", "見えないが、いつも一緒だとわかっていた", "○", "○", "always felt Mark's presence"),
          ("②", "2週間、制服でバスに付きそった", "○", "○", "for two weeks … in his uniform"),
          ("③", "愛と支えが困難を乗りこえる助けになる", "○", "全体", "物語全体のテーマ"),
          ("④", "緊張して1人でバスに乗れなかった", "×", "逆", "all on her own（すっかり1人で）"),
          ("⑤", "バスで場所を知る方法を教えた", "○", "○", "rely on her hearing to decide where she was")],
   "「一致しない」問題は<b>本文と逆</b>のものをさがす。④は最後に1人で通えたことと反対。", pick="④"),
 ])
