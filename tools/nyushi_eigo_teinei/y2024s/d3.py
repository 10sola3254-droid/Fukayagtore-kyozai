# -*- coding: utf-8 -*-
from tk import *

PM = [("第1段落", "先週、おどろくようなニュースを読んだ：近い将来、人間も冬眠できるようになる"),
      ("第2段落", "冬眠する動物は多くなく、まだわからないことが多い。昔はすべての哺乳類が冬眠できたが、環境のせいで能力を失ったのかも（冬眠しないで冬を生きのびる）"),
      ("第3段落", "研究チームがネズミの脳の一部【A：Q 神経と呼ばれる】を刺激 → 冬眠に似た状態に"),
      ("第4段落", "別のスイッチ＝匂い【①】。重い状態の人に匂いを与える → そうすること（doing so）で命を救う【B】"),
      ("第5段落", "砂川さん：任意の冬眠【②】＝いつ冬眠するかを自分で決める。多くの子どもを救ったが【③】救えなかった子を忘れられない"),
      ("第6段落", "宇宙旅行：冬眠すれば水と食べ物を節約できる → 星の向こうまで旅できる"),
      ("第7段落", "まとめ：病気やけがの人を助けられる技術として研究を楽しみにしている（並べかえ）")]

HEAD = daimon(3, "Nana の英文（人間の冬眠）", "34点",
    "Nana が、<b>人間も冬眠（とうみん）できるようになるかもしれない</b>というニュースについて書いた。脳の研究・匂いのスイッチ・医療や宇宙旅行に使う話。"
    "<br><b>むずかしい言葉が多いが、問題ごとに読む段落は1つ。</b>下の地図で場所を決めてから読む。",
    [("問1", "A・B に入る語を選んで形をかえる", "各3点", 2), ("問2", "空らん ①〜③ に入る文を選ぶ", "各3点", 2), ("問3", "doing so の中身を日本語で書く", "3点", 3),
     ("問4", "なぜ星の向こうまで行ける？ 英語で答える", "4点", 2), ("問5", "語句の並べかえ（that can help）", "3点", 2), ("問6", "まとめの文に2語ずつ", "各3点", 1)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問3 問1", "A・B に入る語を選んで形をかえる", "各3点（6点）") +
 mondai("空欄 A、B にあてはまる最も適切なものを選び、必要に応じて正しい形にかえて書きなさい。<br><span class='en'>produce　call　light　health　like　put　stand　life</span>") +
 yaru("① 意味で<b>どの語</b>かを決める　② 前後を見て<b>どの形</b>にするかを決める。") +
 dougu("形を決めるルール",
  dt(["こんなとき", "形", "例"], [["名詞のうしろで「～と呼ばれる」", "<b>過去分詞</b>（called）", "a part of the brain <b>called</b> ～"], ["more のあとの数えられる名詞", "<b>複数形</b>", "life → <b>lives</b>（f を v にして es）"]])) +
 first("A のうしろの <b>the \"Q neuron\"</b>（Q 神経）を見る。", "「脳の一部」と「Q 神経」は同じもの → 名前を言う言葉 call。") +
 step(1, "A", pmap(PM, 2) +
  wg("stimulated|a part of the mouse brain|!【 A 】|^the \"Q neuron.\"", "刺激した|ネズミの脳の一部|？|「Q 神経」", "「Q 神経」と【呼ばれる】ネズミの脳の一部を刺激した。") +
  "<p>脳の一部は「呼ばれる」側 → <span class='r'>called</span>。</p>") +
 step(2, "B", pmap(PM, 3) +
  wg("we may be able to|^save|more|!【 B 】.", "～できるかもしれない|救う|もっと多くの|？", "もっと多くの【命】を救えるかもしれない。") +
  "<p>「救う」のは<b>命</b> → life。more のあとは複数 → <span class='r'>lives</span>。</p>") +
 kotae("A called　B lives", ["a part of the mouse brain（ <span class='r'>called</span> ）the \"Q neuron\"", "save more（ <span class='r'>lives</span> ）"]) +
 machi(["A を calling にする。→ 脳の一部は「呼ばれる」側。", "B を lifes・life にする。→ life の複数は lives。"]))

q2 = (qhead("大問3 問2", "空らん ①〜③ に入る文を選ぶ", "各3点（9点）") +
 mondai("空欄 ①～③ にあてはまる最も適切な文を、ア～カの中から一つずつ選びなさい。<br><span class='small'>"
        "ア 彼はつらい思いもした。　イ 外の気温が下がり、活動できなくなる。　ウ 政府にこの技術を使わせるよう頼んだ人もいた。<br>"
        "エ 人々がいつ冬眠を始めるかをコントロールする。　オ 数人の医師が冬眠を人間に使おうとした。　カ 体温が下がり、代謝が下がる。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("空らんの<b>うしろの文</b>を読んで、意味がつながる文を選ぶ。") +
 dougu("3つとも「うしろの文」がヒント",
  dt(["空らん", "うしろの文", "つながる中身"], [["①", "This condition is similar to hibernation.（この状態は冬眠に似ている）", "冬眠に似た<b>体のようす</b>"],
     ["②", "Each of us will be able to control when to hibernate.（いつ冬眠するか自分で決められる）", "<b>いつ始めるか</b>を決める"], ["③", "He could not forget the children who were not saved.（救えなかった子を忘れられない）", "<b>つらい</b>こと"]])) +
 first("いちばんわかりやすい ③（but のあと）からやる。", "but（でも）のあとは「よくないこと」。選択肢でつらい話は1つだけ。") +
 step(1, "③", pmap(PM, 4) +
  wg("He saved many children,|*but|!【 ③ 】|He could not forget|the children who were not saved.", "多くの子どもを救った|でも|？|忘れられなかった|救えなかった子どもたちを", "多くの子どもを救ったが、【③】救えなかった子を忘れられなかった。") +
  "<p>→ ア（つらい思いもした）。</p>") +
 step(2, "① と ②",
  wg("When mice smell a certain odor,|!【 ① 】|^This condition|is similar to hibernation.", "ネズミが特定の匂いをかぐと|？|この状態は|冬眠に似ている", "匂いをかぐと【①】。この状態は冬眠に似ている。") +
  "<p>① → カ（体温が下がり、代謝が下がる）。イの「外の気温が下がる」は、第2段落の<b>変温動物</b>の話。</p>" +
  wg("In this hibernation,|!【 ② 】|Each of us|will be able to|^control when to hibernate.", "この冬眠では|？|1人1人が|～できる|いつ冬眠するかをコントロールする", "この冬眠では【②】。1人1人がいつ冬眠するかを決められる。") +
  "<p>② → エ（いつ冬眠を始めるかをコントロールする）。</p>") +
 kotae("① カ　② エ　③ ア") +
 machi(["① をイにする。→ イは変温動物（外が寒いと動けない）の話。ネズミの匂いの話はカ。"]))

q3 = (qhead("大問3 問3", "doing so の中身を日本語で書く", "3点") +
 mondai("下線部 <span class='en'>doing so</span> は、どのようなことをさしていますか。日本語で書きなさい。") +
 yaru("By doing so（<b>そうすること</b>で）の「そうすること」を、<b>すぐ前の文</b>から見つけて日本語にする。") +
 dougu("do so ＝ すぐ前の「～する」のくり返し",
  "<p>do so（そうする）は、前の文の<b>動詞のまとまり</b>を2回言わないための言葉。すぐ前の文の「何をするか」を「～こと。」で書く。</p>") +
 first("By doing so の<b>1つ前の文</b>を読む。", "so（そう）はすぐ前をさす。") +
 step(1, "すぐ前の文", pmap(PM, 3) +
  wg("we can|!give|!a certain odor|!that elicits hibernation|!to a person|!in a serious condition.", "私たちは～できる|与える|特定の匂いを|冬眠を引き出す|人に|重い状態の", "冬眠を引き出す特定の匂いを、重い状態の人に与えることができる。")) +
 kotae("冬眠を引き出す特定の匂いを、重い状態の人に与えること。") +
 machi(["「匂いをかぐこと」と書く。→ 文の動詞は give（与える）。", "「人工冬眠を使うこと」と書く。→ それは doing so の<b>あと</b>の文。"]))

q4 = (qhead("大問3 問4", "英語の質問に英語で答える", "4点") +
 mondai("本文の内容に関する次の質問に、英語で答えなさい。<br><span class='en'>According to Mr. Sunagawa, why will space travel beyond the stars become possible if we use artificial hibernation?</span>") +
 yaru("「人工冬眠を使うと、<b>なぜ</b>星の向こうまで旅できるのか」。質問の <b>beyond the stars</b> を本文でさがす。") +
 dougu("by ～ing（～することで）→ Because we can ～",
  tiles([("Because", "なぜなら", 4), ("we", "私たちは", 1, "だれが"), ("can save", "節約できる", 2, "どうする"), ("water and food.", "水と食べ物を", 3)])) +
 first("本文で beyond the stars をさがす（第6段落）。", "質問と同じ言葉の文に理由がある。") +
 step(1, "第6段落", pmap(PM, 5) +
  wg("If you are in hibernation|while you travel in space,|*by|!saving water and food,|it will be possible|^to travel beyond the stars.", "冬眠していれば|宇宙を旅する間|～することで|水と食べ物を節約する|できるだろう|星の向こうまで旅すること", "宇宙を旅する間に冬眠していれば、水と食べ物を節約できるので、星の向こうまで旅できるだろう。")) +
 step(2, "Because の文にする",
  boxes([("Because", "", "fix"), ("we", "私たちは", "a"), ("can", "できる", "a"), ("save", "節約する", "a"), ("water", "水", "a"), ("and", "と", "a"), ("food.", "食べ物", "a")])) +
 kotae("Because we can save water and food.", ["<span class='r'>Because we can save water and food.</span>"]) +
 machi(["By saving water and food. と書く。→ Why には「Because ＋ だれが＋どうする」で。", "save lives と書く。→ 命を救うのは医療の話。"]))

q5 = (qhead("大問3 問5", "語句を並べかえる（that can help）", "3点") +
 mondai("〔 can / help / sick / that / people / or injured / a technology 〕内のすべての語句を、正しい順序に並べかえて書きなさい。<br><span class='en'>I look forward to future research on hibernation as〔　　　　　　〕.</span>") +
 yaru("「冬眠の研究を、<b>病気やけがの人を助けられる技術</b>として楽しみにしている」の文にする。") +
 dougu("名詞 ＋ that ＋ can ～（～できる名詞）",
  tiles([("a technology", "技術", 1, "①"), ("that", "（それは）", 0, "②"), ("can help", "助けられる", 4, "③"), ("sick or injured", "病気やけがの", 2, "④"), ("people", "人々を", 3, "⑤")]) +
  "<p>that のうしろから「どんな技術か」を説明する。</p>") +
 first("as（～として）のすぐあとに a technology を置く。", "as のあとは名詞。") +
 step(1, "that can help", "<p>a technology のあとに <b>that can help</b>（助けられる）。</p>") +
 step(2, "help のあと（だれを）",
  wg("as|!a technology|!that|!can help|!sick or injured|!people.", "～として|技術|（それは）|助けられる|病気やけがの|人々を", "病気やけがの人々を助けられる技術として")) +
 kotae("a technology that can help sick or injured people", ["… as（ <span class='r'>a technology that can help sick or injured people</span> ）."]) +
 machi(["sick people or injured と書く。→ or injured は sick のすぐあと。", "that a technology … と書く。→ that は名詞（a technology）のうしろ。"]))

q6 = (qhead("大問3 問6", "まとめの文に2語ずつ書く", "各3点（9点）") +
 mondai("本文の内容をまとめた英文の（1）～（3）に、適切な英語をそれぞれ2語で書きなさい。<br>"
        "<span class='en'>… She learned what hibernation is and was（ 1 ）know that hibernation might be applied to humans. … Maybe hibernation is（ 2 ）for them now because the environment is not hard. … However, it is still（ 3 ）the researchers to control when and how to start hibernation.</span>") +
 yaru("本文の言葉を、まとめの文の形に合うように<b>言いかえる</b>（2語ずつ）。") +
 dougu("よく出る2語の形",
  dt(["形", "意味"], [["be <b>surprised to</b> ～", "～しておどろく"], ["<b>not necessary</b>", "必要ない"], ["it is <b>hard for</b> 人 to ～", "人が～するのはむずかしい"]])) +
 first("（　）の前後の語（was … know／is … for them／still … the researchers to）を見る。", "前後の語で、入る形がほぼ決まる。") +
 step(1, "（1）おどろいた", pmap(PM, 0) +
  wg("I read|!some surprising news|last week.", "私は読んだ|おどろくようなニュース|先週", "先週、おどろくようなニュースを読んだ。") +
  "<p>人がおどろく → was <span class='r'>surprised to</span> know（知っておどろいた）。</p>") +
 step(2, "（2）冬眠は必要ない", pmap(PM, 1) +
  wg("some mammals|learned to|survive winter|!without hibernating.", "一部の哺乳類は|～できるようになった|冬を生きのびる|冬眠しないで", "冬眠しないで冬を生きのびられるようになった哺乳類もいる。") +
  "<p>冬眠しなくても大丈夫 → 冬眠は <span class='r'>not necessary</span>（必要ない）。</p>") +
 step(3, "（3）まだむずかしい",
  wg("there are|^still|!many things|!that we don't know.", "ある|まだ|たくさんのこと|私たちが知らない", "まだわからないことがたくさんある。") +
  "<p>わからないことが多い → コントロールするのは<b>まだむずかしい</b> → it is still <span class='r'>hard for</span> the researchers to …。</p>") +
 kotae("(1) surprised to　(2) not necessary　(3) hard for", ["was（ <span class='r'>surprised to</span> ）know", "hibernation is（ <span class='r'>not necessary</span> ）for them", "it is still（ <span class='r'>hard for</span> ）the researchers to control"], note="(2) not needed、(3) difficult for も正解") +
 machi(["(1) surprising to と書く。→ 人がおどろくのは surprised。", "(2) necessary だけ書く。→ 2語で「必要ない」。", "(3) easy for と書く。→ まだわからないことが多い → むずかしい。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6]
