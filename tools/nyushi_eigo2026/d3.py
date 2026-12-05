# -*- coding: utf-8 -*-
from core import *

TXT = ("<div class='en'>How can we get ready for disasters? This is an important question for everyone. Disasters, such as earthquakes, can happen at any time. Preparing for them may help to save lives. 【 A 】<br>"
 "　Today, I would like to tell you about Phase Free products. Have you ever heard of them? \"Phase Free\" is the idea of designing products and services so that we can use them not only in daily life, but also in emergencies.<br>"
 "　Last weekend, I went to a store with my family and found a unique bag. It was a water-repellent bag that keeps things in the bag dry when it rains. The〔 us / that / told / staff 〕the bag can store and carry water like a bucket when we need water during disasters. 【 B 】<br>"
 "　I think using Phase Free products is a（　　）choice. They help us prepare for disasters without buying more emergency items. There are many other interesting Phase Free products in addition to the bag I introduced today. Why don't you try using these items in your daily life to prepare for disasters? 【 C 】</div>"
 "<div class='note2'>〔注〕disaster 災害／can happen 起こり得る／prepare for ～ ～に備える／so that ～ ～するために／not only ～ but also … ～だけでなく…も／emergency 緊急事態／water-repellent はっ水性の／store ～ ～を貯める／bucket バケツ</div>")

intro3 = '<div class="intro"><div class="cap">この大問の重要表現</div>' + table(["表現", "発音", "意味", "例文"], [
    ["get ready for ～", "ゲット レディ フォー", "～の準備をする", "How can we get ready for disasters?"],
    ["prepare for ～", "プリペア フォー", "～に備える", "Preparing for them may help to save lives."],
    ["not only A but also B", "ナット オウンリィ／バット オールソウ", "AだけでなくBも", "not only in daily life, but also in emergencies"],
    ["tell 人 that ～", "テル", "人に～と言う", "The staff told us that the bag can store water."],
    ["Why don't you ～?", "ワイ ドウンチュー", "～してはどうですか", "Why don't you try using these items?"]]) + \
    '<div style="margin-top:1mm"><b style="color:#1F4E79">単語表</b></div>' + table(["単語", "発音", "意味", "単語", "発音", "意味"], [
    ["disaster", "ディザスタァ", "災害", "product", "プラダクト", "商品"],
    ["earthquake", "アースクウェイク", "地震", "unique", "ユーニーク", "めずらしい"],
    ["emergency", "イマージェンスィ", "緊急事態", "smart", "スマート", "かしこい"],
    ["save lives", "セイヴ ライヴズ", "命を救う", "item", "アイテム", "品物"]]) + '</div>'

passage3 = ('<div class="passage"><div class="cap">本文（Riki の発表・全文スラッシュ訳）</div>' +
 '<div class="para">第1段落：災害への備えは大切</div>' +
 sl3("How can we get ready / for disasters?", "どうすれば準備できるでしょうか / 災害に。") +
 sl3("This is an important question / for everyone.", "これは大切な問いです / みんなにとって。") +
 sl3("Disasters, / such as earthquakes, / can happen / at any time.", "災害は、 / 地震のような、 / 起こり得ます / いつでも。") +
 sl3("Preparing for them / may help to save lives. / 【 A 】", "それらに備えることは / 命を救う助けになるかもしれません。 / 【A】") +
 '<div class="para">第2段落：フェーズフリーとは</div>' +
 sl3("Today, / I would like to tell you / about Phase Free products.", "今日は、 / みなさんにお話ししたいです / フェーズフリー商品について。") +
 sl3("Have you ever heard of them?", "それらを聞いたことがありますか。") +
 sl3("\"Phase Free\" is the idea / of designing products and services / so that we can use them / [[not only in daily life,]] / [[but also in emergencies.]]", "「フェーズフリー」とは考え方です / 商品やサービスをデザインする / 使えるように / ふだんの生活だけでなく、 / 緊急時にも。") +
 '<div class="para">第3段落：見つけたバッグ</div>' +
 sl3("Last weekend, / I went to a store with my family / and found a unique bag.", "先週末、 / 家族と店に行き、 / めずらしいバッグを見つけました。") +
 sl3("It was a water-repellent bag / that keeps things in the bag dry / when it rains.", "それははっ水性のバッグでした / 中の物をぬらさない / 雨のときに。") +
 sl3("The〔 us／that／told／staff 〕 / the bag can store and carry water / like a bucket / when we need water / during disasters. / 【 B 】", "店員は私たちに～と言いました / そのバッグは水を貯めて運べる / バケツのように / 水が必要なとき / 災害の間に。 / 【B】") +
 '<div class="para">第4段落：Riki の考え</div>' +
 sl3("I think / using Phase Free products / is a（　）choice.", "私は思います / フェーズフリー商品を使うことは / （かしこい）選択だと。") +
 sl3("They help us prepare for disasters / without buying more emergency items.", "それらは災害に備える助けになります / 防災用品をもっと買わずに。") +
 sl3("There are many other interesting Phase Free products / in addition to the bag / I introduced today.", "ほかにもおもしろいフェーズフリー商品がたくさんあります / バッグに加えて / 今日しょうかいした。") +
 sl3("Why don't you try using these items / in your daily life / to prepare for disasters? / 【 C 】", "これらの品物を使ってみてはどうですか / ふだんの生活で / 災害に備えるために。 / 【C】") + '</div>')

PTXT = ("<div class='en'>　Have you ever touched the side of a shampoo bottle? Some shampoo bottles have small lines on the side. These lines help people who cannot see well. They can tell shampoo from conditioner by touching the bottle. 【 A 】<br>"
 "　This is an example of universal design. Universal design is the idea of making things so that many people can use them easily. Last month, I visited my grandmother. She showed me her new phone. It had big buttons and big letters. 〔 me / showed / she / how 〕to use it. 【 B 】<br>"
 "　I think universal design is a（　　）idea. It is good not only for people who need help but also for everyone. Why don't you look for universal design around you? 【 C 】</div>"
 "<div class='note2'>〔注〕shampoo シャンプー／conditioner リンス／tell A from B AとBを見分ける／universal design ユニバーサルデザイン（多くの人が使いやすいデザイン）／letter 文字</div>")

q1 = dict(no="問1", pt="3点", ttl="1文を補う場所を選ぶ（文の挿入）",
 ask="I was very surprised to learn about that.（それを知ってとてもおどろいた）を【A】〜【C】のどこに入れるか。",
 prob=TXT + "問1 本文中の【A】～【C】のいずれかに、I was very surprised to learn about that. という1文を補います。どこに補うのが最も適切ですか。",
 ans="B", kata=K("入れる文の中の「指す語（that／it）」に印をつける", "【 】の直前の文に、その that が指すものがあるか確かめる", "前後の流れ（おどろく → 新しく知ったこと）で決める"),
 first="聞かれているのは「入れる場所」。まず入れる文の that が何を指すかを考える。→ that は直前の文の内容を指すので、「おどろくような新しい情報」の直後に入るから。",
 ss=[("入れる文を分ける", ["I was very surprised ← おどろいた", "to learn about that ← that を知って"], chunks([("I was very surprised", "とてもおどろいた", 1), ("to learn about", "～を知って", 2), ("that", "直前の内容", 4)])),
     ("【 】の直前を1つずつ見る", ["【A】の前：備えは命を救う ← 当たり前の話", "【B】の前：バッグが水を貯めて運べる ← 新しい発見", "【C】の前：使ってみてはどうですか ← 呼びかけ"], table(["場所", "直前の文", "おどろく？"], [["A", "備えることは命を救う", "×"], ["{{B}}", "[[バッグが水を貯めてバケツのように運べる]]", "{{○}}"], ["C", "使ってみませんか（呼びかけ）", "×"]])),
     ("つないで読む", ["店員が言った → 水を運べる → それを知っておどろいた", "確かめ：that ＝ the bag can store and carry water"], chain("that は何？", "the bag can [[store and carry water like a bucket]]", "【B】"))],
 terms=["be surprised to ～（サプライズド）～しておどろく", "learn about ～ ～について知る"],
 miss=["× 呼びかけの最後（C）→ ○ that の指すものが直前にある所"],
 prac=dict(q=PTXT + "問 本文中の【A】～【C】のいずれかに、I checked the bottles in my house, and they had the lines, too. という1文を補います。最も適切な場所を選びなさい。",
  hint="the bottles（ボトル）や the lines（線）の話をしているのはどこ？", a="A",
  ss=[("入れる文の語に印をつける", ["the bottles（ボトル）／the lines（線）", "← ボトルの線の話のすぐあと"], chunks([("I checked the bottles", "ボトルを調べた", 1), ("they had the lines, too", "線があった", 4)])),
      ("【 】の直前を見る", ["【A】の前：触って見分けられる線 ← ボトルと線の話", "確かめ：【B】は電話、【C】は呼びかけ"], table(["場所", "直前の話", "合う？"], [["{{A}}", "[[シャンプーのボトルの線]]", "{{○}}"], ["B", "祖母の電話", "×"], ["C", "探してみませんか", "×"]]))]))

q2 = dict(no="問2", pt="4点", ttl="語を並べかえる（tell 人 that ～）",
 ask="〔 us / that / told / staff 〕を並べかえ、The〔 〕the bag can store … に続く正しい文にする。",
 prob=TXT + "問2〔　〕内のすべての語を、本文の流れに合うように、正しい順序に並べかえて書きなさい。",
 ans="(The) staff told us that (the bag can store …)", kata=K("The のあとに来る名詞（主語）を探す", "動詞を見つけ、「動詞＋人＋that ＋文」の形を作る", "完成文を訳して、意味が通るか確かめる"),
 first="聞かれているのは「語の順番」。まず The の直後に来る名詞を探す。→ The のあとには名詞が来て、それが文の主語になるから。",
 ss=[("語群カードを並べる", ["us／that／told／staff", "名詞：staff　動詞：told　人：us　つなぎ：that"], wcards(["us", "that", "told", "staff"])),
     ("かたまりを作る", ["The ＋ staff（主語）", "told ＋ us（だれに）＋ that ＋ 文（何を）"], chunks([("The staff", "① 店員は", 1), ("told", "② 言った", 4), ("us", "③ 私たちに", 2), ("that the bag can …", "④ ～ということを", 3)])),
     ("完成文と訳", ["The staff told us that the bag can store and carry water like a bucket.", "← 店員は、そのバッグはバケツのように水を貯めて運べると私たちに言った"], chunks([("The {{staff told us that}}", "店員は私たちに言った", 4), ("the bag can store and carry water", "バッグは水を貯めて運べると", 1)]))],
 terms=["tell 人 that ～ 人に～と言う", "staff（スタッフ）店員・職員"],
 miss=["× The us told … → ○ The のあとは名詞 staff", "× told that us → ○ told ＋ 人 ＋ that"],
 touan=("この形で書けば4点", "The（ <span class='fill'>staff told us that</span> ）the bag can store and carry water like a bucket when we need water during disasters.<br>答 <span class='r'>staff told us that</span>"),
 prac=dict(q=PTXT + "問〔 me / showed / she / how 〕を並べかえて、本文の流れに合う文にしなさい（文の最初の文字は大文字にする）。",
  hint="主語は she。「show ＋ 人 ＋ how to ～」で「人に～のしかたを見せる」。", a="She showed me how (to use it.)",
  ss=[("語群カードを分ける", ["主語：she　動詞：showed　人：me　how", "あとに to use it が続く"], wcards(["me", "showed", "she", "how"])),
      ("かたまりを作る", ["She ＋ showed ＋ me ＋ how to use it", "← 彼女は私に使い方を見せてくれた"], chunks([("She", "① 彼女は", 1), ("showed", "② 見せた", 4), ("me", "③ 私に", 2), ("how to use it", "④ 使い方を", 3)]))],
  touan=("この形で書けば4点", "<span class='fill'>She showed me how</span> to use it.（文の最初の She は大文字）")))

q3 = dict(no="問3", pt="3点", ttl="空欄に合う形容詞を選ぶ",
 ask="I think using Phase Free products is a（　）choice. の（　）に入る語を、ア poor／イ smart／ウ fast／エ wrong から選ぶ。",
 prob=TXT + "問3 下線部について、（　）にあてはまる最も適切なものを、次のア～エの中から一つ選びなさい。<br>ア poor　イ smart　ウ fast　エ wrong",
 ans="イ smart", kata=K("空欄の文が「ほめている」か「けなしている」かを決める", "空欄の次の文（理由）を読む", "理由に合うプラス／マイナスの語を選ぶ"),
 first="聞かれているのは「どんな選択か」。まず空欄のすぐあとの文を読む。→ 次の文が「なぜそう思うか」の理由になっているから。",
 ss=[("次の文で理由を見る", ["They help us prepare for disasters", "without buying more emergency items ← よい点"], chain("どんな choice？", "[[help us prepare … without buying more items]]", "プラスの語")),
     ("4つの語をプラス・マイナスに分ける", ["poor・wrong はマイナス", "fast は「速い」で意味が合わない"], table(["語", "意味", "合う？"], [["ア poor", "へたな・まずい", "×"], ["{{イ smart}}", "{{かしこい}}", "{{○}}"], ["ウ fast", "速い", "×"], ["エ wrong", "まちがった", "×"]]))],
 terms=["smart（スマート）かしこい", "choice（チョイス）選択"],
 miss=["× fast（速い）→ ○ choice（選択）をほめる語は smart"],
 prac=dict(q=PTXT + "問 本文の（　）にあてはまる最も適切なものを選びなさい。<br>ア kind　イ bad　ウ late　エ difficult",
  hint="空欄の次の文に「よい点」が書いてある。", a="ア kind",
  ss=[("次の文を読む", ["It is good not only for people who need help but also for everyone.", "← よい点 → プラスの語"], chain("どんな idea？", "[[good … for everyone]]", "プラスの語")),
      ("語を分ける", ["kind（親切な・やさしい）だけがプラス", "確かめ：bad・late・difficult はマイナスか意味が合わない"], table(["語", "意味", "合う？"], [["{{ア kind}}", "{{親切な}}", "{{○}}"], ["イ bad", "悪い", "×"], ["ウ late", "おそい", "×"], ["エ difficult", "難しい", "×"]]))]))

q4 = dict(no="問4", pt="4点", ttl="質問に英語で答える（英問英答）",
 ask="What are Phase Free products? の答え They are daily items that we（　）in emergencies. の（　）を書く。",
 prob=TXT + "問4 本文の内容に関する次の質問の答えとなるように、（　）に適切な英語を書きなさい。<br>Question: What are Phase Free products?<br>Answer: They are daily items that we（　　　）in emergencies.",
 ans="can use（can also use も可）", kata=K("質問のキーワード（Phase Free）が本文で説明されている文を探す", "答えの文の（　）の前後（we／in emergencies）を本文と重ねる", "時制・主語を答えの文に合わせて書く"),
 first="聞かれているのは「フェーズフリー商品とは何か」。まず本文で Phase Free を説明している文を探す。→ is the idea of … と定義している文が答えの材料だから。",
 ss=[("説明している文を見つける", ["\"Phase Free\" is the idea of designing products … so that we can use them … in emergencies.", "← 第2段落"], chain("What are Phase Free products?", "so that [[we can use them]] … in emergencies", "can use")),
     ("答えの文と重ねる", ["本文：we can use them … in emergencies", "答え：we（　）in emergencies ← them は items と同じなので書かない"], table(["", "前", "（　）", "後"], [["本文", "we", "[[can use them]]", "in emergencies"], ["答え", "daily items that we", "{{can use}}", "in emergencies"]])),
     ("完成文と訳", ["They are daily items that we can use in emergencies.", "← 緊急時に使える日用品です", "確かめ：items が目的語なので them は入れない"], chunks([("They are daily items", "日用品です", 1), ("that we {{can use}}", "私たちが使える", 4), ("in emergencies.", "緊急時に", 2)]))],
 terms=["daily（デイリィ）毎日の", "emergency（イマージェンスィ）緊急事態"],
 miss=["× can use them → ○ that のあとに items をくり返さない", "× use（can がない）→ ○ 「使える」は can use"],
 touan=("この形で書けば4点", "They are daily items that we（ <span class='fill'>can use</span> ）in emergencies.<br>答 <span class='r'>can use</span>"),
 prac=dict(q=PTXT + "問 本文の内容に関する次の質問の答えとなるように、（　）に適切な英語を2語で書きなさい。<br>Question: Why do some shampoo bottles have small lines on the side?<br>Answer: Because the lines help people who cannot（　　　）.",
  hint="本文の These lines help people who … の文を探す。", a="see well",
  ss=[("説明している文を見つける", ["These lines help people who cannot see well.", "← 第1段落"], chain("Why … small lines?", "help people who [[cannot see well]]", "see well")),
      ("答えの文と重ねる", ["本文：who cannot see well", "答え：who cannot（　）← see well が入る"], table(["", "前", "（　）"], [["本文", "people who cannot", "[[see well]]"], ["答え", "people who cannot", "{{see well}}"]]))]))

q5 = dict(no="問5", pt="4点", ttl="本文の内容と合う文を選ぶ（内容一致）",
 ask="本文の内容と合うものを、ア〜エから1つ選ぶ。",
 prob=TXT + "問5 本文の内容と合うものを、次のア～エの中から一つ選びなさい。<br>ア People don't need to prepare for disasters.<br>イ Riki gave a Phase Free product to his friend.<br>ウ The bag Riki introduced is one of many Phase Free products.<br>エ Many people know Phase Free products well because they are expensive.",
 ans="ウ", kata=K("選択肢を1つずつ訳す", "選択肢のキーワードを本文で探す", "本文の根拠に合うか ○× をつける"),
 first="聞かれているのは「本文と合う文」。まず選択肢を1つずつ訳して、キーワードに印をつける。→ キーワードで本文の場所が見つかるから。",
 ss=[("選択肢を訳してキーワードを決める", ["ア prepare／イ gave … friend／ウ one of many／エ expensive", "← キーワードで本文を探す"], table(["", "選択肢の訳"], [["ア", "人々は災害に備える必要はない"], ["イ", "Riki は友達に商品をあげた"], ["ウ", "Riki がしょうかいしたバッグは多くの商品の1つ"], ["エ", "高いので多くの人がよく知っている"]])),
     ("本文と照らして ○× をつける", ["ウ：many other … products in addition to the bag ← 合う", "確かめ：エ expensive は本文に出てこない"], oxtable([("ア", "備える必要はない", "×", "Preparing … may help to save lives"), ("イ", "友達にあげた", "×", "家族と店で見つけただけ"), ("ウ", "多くの商品の1つ", "○", "[[many other … products in addition to the bag]]"), ("エ", "高いので有名", "×", "expensive は出てこない")]))],
 terms=["in addition to ～ ～に加えて", "introduce（イントロデュース）しょうかいする"],
 miss=["× 本文にない語（expensive）がある選択肢を選ぶ → ○ 本文に根拠がある文だけ"],
 prac=dict(q=PTXT + "問 本文の内容と合うものを、次のア～エの中から一つ選びなさい。<br>ア The grandmother's new phone has small buttons.<br>イ Universal design is only for old people.<br>ウ Some shampoo bottles have small lines on the side.<br>エ The student gave a new phone to the grandmother.",
  hint="選択肢を1つずつ訳し、本文の同じ語（buttons／only／lines／gave）を探す。", a="ウ",
  ss=[("本文と照らして ○× をつける", ["ア big buttons と書いてある ← small は×", "イ for everyone ← only for old people は×", "エ 祖母が見せてくれた ← あげたのではない"],
       oxtable([("ア", "電話のボタンが小さい", "×", "big buttons"), ("イ", "お年寄りだけのもの", "×", "good … for everyone"), ("ウ", "横に小さな線があるボトルもある", "○", "[[Some shampoo bottles have small lines]]"), ("エ", "生徒が祖母に電話をあげた", "×", "She showed me her new phone")]))]))

D3 = dict(n=3, title="Riki の発表（フェーズフリー商品）", pt="18点", intro=intro3, passage=passage3, qs=[q1, q2, q3, q4, q5])
