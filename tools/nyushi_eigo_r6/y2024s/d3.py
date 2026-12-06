# -*- coding: utf-8 -*-
from core import *

ASK3 = asklist([
    (1, "空欄 A・B に入る語を選び、正しい形にかえる", "a part of the brain ＿ the \"Q neuron\" ／ save more ＿"),
    (2, "空欄 ①〜③ に入る文をア〜カから選ぶ", "空欄の前後の文とつながるか"),
    (3, "doing so（そうすること）の内容を日本語で", "直前の文 we can give a certain odor …"),
    (4, "なぜ冬眠を使うと星の向こうまで行けるのか（英語で答える）", "by saving water and food"),
    (5, "〔 can / help / sick / that / people / or injured / a technology 〕の並べかえ", "a technology ＋ that can ～（～できる技術）"),
    (6, "まとめの文の（1）〜（3）に2語ずつ", "本文の言葉を言いかえる"),
])

W3 = words([
    ("hibernate", "ハイバネイト", "冬眠する"), ("hibernation", "ハイバネイション", "冬眠"), ("artificial", "アーティフィシャル", "人工の"),
    ("apply", "アプライ", "適用する"), ("researcher", "リサーチャァ", "研究者"), ("mammal", "ママル", "哺乳類"),
    ("body temperature", "テンペラチャァ", "体温"), ("heat", "ヒート", "熱"), ("ability", "アビリティ", "能力"),
    ("brain", "ブレイン", "脳"), ("decrease", "ディクリース", "低下する"), ("smell", "スメル", "匂い・匂いをかぐ"),
    ("survive", "サヴァイヴ", "生きのびる"), ("serious", "スィリアス", "重い・深刻な"), ("medical care", "メディカル", "医療"),
    ("save", "セイヴ", "救う／節約する"), ("injured", "インヂャァド", "けがをした"), ("look forward to ～", "フォーワァド", "～を楽しみに待つ"),
])

P3 = passage("本文（Nana の英文：人工冬眠）",
 para("第1段落：おどろいたニュース") +
 sl("I read some surprising news last week.", "先週、おどろくようなニュースを読みました。") +
 sl("[[6:According to that news, / humans will be able to hibernate]] / in the near future.", "そのニュースによると、 / 人間は冬眠できるようになるそうです / 近い将来。") +
 sl("It said / that some researchers have been studying / how to apply artificial hibernation to humans.", "それによると / 研究者たちが研究しているそうです / 人工冬眠を人間に適用する方法を。") +
 sl("It also said / that by doing more research on hibernation, / we may be able to use it / in space or in the medical field.", "それはまた～とも言っていました / 冬眠をもっと研究することで、 / それを使えるかもしれないと / 宇宙や医療分野で。") +
 sl("However, / not many animals hibernate, / and there are still many things / that we don't know.", "しかし、 / 冬眠する動物は多くなく、 / まだたくさんのことがあります / 私たちが知らない。") +
 sl("What is hibernation? / How can it be applied to humans? / I read some books and articles / to answer these questions.", "冬眠とは何でしょう。 / どうすれば人間に適用できるでしょう。 / 本や記事を読みました / これらの問いに答えるために。") +
 para("第2段落：冬眠する動物") +
 sl("First of all, / animals that hibernate / are some poikilotherms and some mammals, / such as bears.", "まず、 / 冬眠する動物は / 一部の変温動物と一部の哺乳類です、 / クマのような。") +
 sl("Poikilotherms, such as frogs or turtles, / hibernate during winter / because the outside temperature and their body temperatures / are almost the same, / so they cannot be active.", "カエルやカメのような変温動物は / 冬の間冬眠します / 外の気温と体温が / ほとんど同じなので、 / 活動できないからです。") +
 sl("Mammals, on the other hand, / are able to keep almost the same body temperature / by producing heat inside their bodies.", "一方、哺乳類は / ほとんど同じ体温を保てます / 体の中で熱を作ることで。") +
 sl("Hibernation of mammals / is a mysterious phenomenon.", "哺乳類の冬眠は / 不思議な現象です。") +
 sl("The body temperature drops, / and the body stops the metabolism that produces heat. / Then, the body saves energy.", "体温が下がり、 / 体は熱を作る代謝を止めます。 / そして体はエネルギーを節約します。") +
 sl("Some mammals hibernate, / but others do not.", "冬眠する哺乳類もいますが、 / しないものもいます。") +
 sl("[[6:Some researchers believe / that all mammals had the ability to hibernate,]] / [[6:but maybe they have lost this ability]] / [[6:because of the environment they live in.]]", "～と信じる研究者もいます / すべての哺乳類は冬眠する能力を持っていたが、 / たぶんその能力を失ったのだと / 住んでいる環境のせいで。") +
 sl("[[6:Maybe some mammals learned to survive winter]] / [[6:{{without hibernating}}.]]", "たぶん冬を生きのびられるようになった哺乳類もいるのでしょう / 冬眠しないで。") +
 para("第3段落：Q 神経の研究") +
 sl("In 2020, / the world was surprised / by a study from a Japanese research team.", "2020年、 / 世界はおどろきました / 日本の研究チームの研究に。") +
 sl("It said / that the team put mice into a condition / very similar to hibernation, / though mice do not hibernate.", "それによると / チームはネズミをある状態にしました / 冬眠にとても似た、 / ネズミは冬眠しないのに。") +
 sl("[[1:The team stimulated a part of the mouse brain]] / [[1:【 A 】the \"Q neuron.\"]]", "チームはネズミの脳の一部を刺激しました / 「Q 神経」と【呼ばれる】。") +
 sl("After the Q neurons were stimulated, / the mice's oxygen consumption decreased / and their body temperature dropped, / and this hibernation condition continued / for more than a day.", "Q 神経が刺激されたあと、 / ネズミの酸素消費は低下し / 体温は下がり、 / この冬眠の状態が続きました / 1日以上。") +
 sl("After that, / the mice spontaneously returned to their original condition / without any serious damage.", "そのあと、 / ネズミは自然にもとの状態にもどりました / 大きなダメージもなく。") +
 sl("This may be the way / to apply artificial hibernation to humans.", "これがその方法かもしれません / 人工冬眠を人間に適用する。") +
 para("第4段落：匂いのスイッチ") +
 sl("Another research team / has found a different hibernation switch. / That is \"smell.\"", "別の研究チームは / ちがう冬眠のスイッチを見つけました。 / それは「匂い」です。") +
 sl("[[2:When mice smell a certain odor,【 ① 】]] / [[2:This condition is similar to hibernation.]]", "ネズミが特定の匂いをかぐと、【①】 / この状態は冬眠に似ています。") +
 sl("The team also found / that the hibernation switch elicits the ability / to survive in a difficult situation, / such as in a low-oxygen environment.", "チームはまた見つけました / 冬眠のスイッチは能力を引き出すと / 困難な状況で生きのびる、 / 酸素が少ない環境のような。") +
 sl("One of the team members / who discovered this hibernation switch / says, / [[3:\"For example, / we can {{give a certain odor that elicits hibernation}}]] / [[3:{{to a person in a serious condition}}.]]", "チームのメンバーの1人は / この冬眠のスイッチを見つけた / 言います、 / 「たとえば、 / 冬眠を引き出す特定の匂いを与えることができます / 重い状態の人に。") +
 sl("[[3:By doing so,]] / we can use artificial hibernation / to help someone in a serious situation survive.", "そうすることで、 / 人工冬眠を使えます / 深刻な状況の人が生きのびるのを助けるために。") +
 sl("As a result, / [[1:we may be able to save more【 B 】.\"]]", "その結果、 / もっと多くの【命】を救えるかもしれません。」") +
 para("第5段落：砂川さんの考え") +
 sl("If artificial hibernation becomes possible, / what situations will it be used in?", "人工冬眠ができるようになったら、 / どんな場面で使われるでしょう。") +
 sl("Sunagawa Genshiro, / one of the members of the Q neuron research team, / says, / \"We would like to start / with hibernation for short periods of time / and then increase the hibernation time.", "砂川玄志郎さんは、 / Q 神経の研究チームのメンバーの1人で、 / 言います、 / 「私たちは始めたいです / 短い時間の冬眠から、 / そして冬眠の時間をのばしたい。") +
 sl("We will start with hibernation of only part of the body, / and we would like to continue hibernation / for a few hours or a few days. / This can be used for medical care.", "体の一部だけの冬眠から始め、 / 冬眠を続けたいです / 数時間や数日。 / これは医療に使えます。") +
 sl("We are also thinking about \"voluntary hibernation.\" / [[2:In this hibernation,【 ② 】]]", "「任意の冬眠」も考えています。 / この冬眠では、【②】") +
 sl("[[2:Everyone will be able to put themselves into artificial hibernation]] / when they suddenly become sick. / [[2:Each of us will be able to control when to hibernate.]] / This would help many people.\"", "だれもが自分を人工冬眠に入れられるようになります / 急に病気になったときに。 / 1人1人がいつ冬眠するかをコントロールできます。 / これは多くの人を助けるでしょう。」") +
 sl("Before starting this research, / Mr. Sunagawa was a doctor. / He took care of sick children / at one of the famous children's hospitals in Japan.", "この研究を始める前、 / 砂川さんは医師でした。 / 病気の子どもたちをみていました / 日本の有名な子ども病院の1つで。") +
 sl("[[2:He saved many children, but【 ③ 】]] / [[2:He could not forget the children / who were not saved.]]", "彼は多くの子どもを救いましたが、【③】 / 子どもたちを忘れられませんでした / 救えなかった。") +
 sl("Because of that experience, / he started his hibernation research.", "その経験から、 / 彼は冬眠の研究を始めました。") +
 para("第6段落：宇宙旅行へ") +
 sl("If we can hibernate for longer periods of time, / this technology will be used in other fields.", "もっと長い時間冬眠できれば、 / この技術はほかの分野でも使われるでしょう。") +
 sl("Mr. Sunagawa said, / \"In the future, / hibernation will be used for space travel.", "砂川さんは言いました、 / 「将来、 / 冬眠は宇宙旅行に使われるでしょう。") +
 sl("[[4:If you are in hibernation]] / [[4:while you travel in space,]] / [[4:{{by saving water and food}},]] / [[4:it will be possible to travel beyond the stars.\"]]", "冬眠していれば / 宇宙を旅する間、 / 水と食べ物を節約することで、 / 星の向こうまで旅することができるでしょう。」") +
 sl("Hibernation may be a technology / that gives us more chances for space travel.", "冬眠は技術かもしれません / 宇宙旅行の機会をもっとくれる。") +
 para("第7段落：まとめ") +
 sl("I thought / that hibernation was a mysterious phenomenon / found only in some animals, / [[6:but recent research in science and technology shows]] / [[6:that there is a chance of applying hibernation to humans.]]", "私は思っていました / 冬眠は不思議な現象だと / 一部の動物だけに見られる、 / でも最近の科学技術の研究は示しています / 冬眠を人間に適用できる可能性があると。") +
 sl("After researching hibernation, / I became interested in hibernation / in the medical field.", "冬眠を調べたあと、 / 冬眠に興味を持つようになりました / 医療分野での。") +
 sl("If humans can use artificial hibernation, / more people will be saved in the future.", "人間が人工冬眠を使えれば、 / 将来もっと多くの人が救われるでしょう。") +
 sl("[[5:I look forward to future research on hibernation]] / [[5:as〔 can ／ help ／ sick ／ that ／ people ／ or injured ／ a technology 〕.]]", "冬眠の今後の研究を楽しみにしています / 病気やけがの人を助けられる技術として。") +
 '<div class="note2">〔注〕hibernate 冬眠する／apply ～ ～を適用する／medical field 医療分野／poikilotherm 変温動物／mammal 哺乳類／heat 熱／mysterious phenomenon 不思議な現象／metabolism 代謝／ability 能力／mice ネズミ（複数）／stimulate ～ ～を刺激する／Q neuron Q 神経／oxygen consumption 酸素消費／decrease 低下する／spontaneously 自発的に／switch スイッチ／certain odor 特定の匂い／elicit ～ ～を引き出す／voluntary 任意の</div>')

q1 = qcard(3, "問1", "各3点", "空欄に入る語を選び、正しい形にかえる",
 prob("空欄 A、B にあてはまる最も適切なものを、次の中から一つずつ選び、必要に応じて、それぞれ正しい形にかえて書きなさい。<br><span class='en'>produce　call　light　health　like　put　stand　life</span>") +
 askline("A・B に入る語は<b>どれか</b>、そして<b>どの形</b>にするか。") +
 link(1, [("a part of the mouse brain【 A 】the \"Q neuron\"", "「Q 神経」と【 】脳の一部", "call（呼ぶ）→ 脳の一部は「呼ばれる」", "名詞を後ろから説明 → called（過去分詞）"),
          ("save more【 B 】", "もっと多くの【 】を救う", "life（命）→ more のあとは複数", "f → ves → lives")]) +
 bub("A：「Q 神経と<b>呼ばれる</b>脳の一部」→ call の過去分詞 <b>called</b>（a part of the brain called ～）。<br>B：「もっと多くの<b>命</b>を救う」→ life。more のあとは複数形、life の複数は <b>lives</b>（f を v にかえて es）。") +
 grp(ans("A called　B lives"),
     touan("この形で書けば各3点", "a part of the mouse brain（ <span class='fill'>called</span> ）the \"Q neuron\" ／ we may be able to save more（ <span class='fill'>lives</span> ）.")) +
 gen([("A calling", "called", "脳の一部は「呼ばれる」側"), ("B life ／ lifes", "lives", "more のあとは複数。life → lives"), ("B health", "lives", "save more health では意味が通らない")]))

q2 = qcard(3, "問2", "各3点", "空欄に入る文を選ぶ",
 prob("空欄 ①～③ にあてはまる最も適切な文を、次のア～カの中から一つずつ選びなさい。なお、同じ記号を2度以上使うことはありません。<br>"
      "<span class='en'>ア he also had a hard time.<br>イ the outside temperature drops and they cannot be active.<br>ウ some of them asked the government to let this technology be used.<br>エ people control when to start hibernation.<br>オ a few doctors tried to apply hibernation to humans.<br>カ their body temperature drops and metabolism decreases.</span>") +
 askline("①〜③ の<b>前と後ろの文</b>につながる文はどれか。") +
 link(2, [("① When mice smell a certain odor,【 ① 】", "匂いをかぐと【①】", "This condition is similar to hibernation.", "この状態は冬眠に似ている", "→後ろ", "空欄", "本文"),
          ("② In this hibernation,【 ② 】", "この冬眠では【②】", "Each of us will be able to control when to hibernate.", "いつ冬眠するかを自分でコントロールできる", "→後ろ", "空欄", "本文"),
          ("③ He saved many children, but【 ③ 】", "多くを救ったが【③】", "He could not forget the children who were not saved.", "救えなかった子を忘れられなかった", "→後ろ", "空欄", "本文")]) +
 bub("①：後ろが「この状態は<b>冬眠に似ている</b>」→ 体温が下がり代謝が下がる（カ）。<br>②：voluntary（任意の）冬眠 ＝ <b>自分でいつ始めるか決める</b>（エ）。<br>③：but のあとに「つらいこと」→ <b>つらい思いもした</b>（ア）。") +
 ans("① カ　② エ　③ ア") +
 ox([("ア", "彼はつらい思いもした", "○", "○", "③：救えなかった子を忘れられない"), ("イ", "外の気温が下がり活動できない", "×", "話", "変温動物の話。ネズミの匂いの話ではない"),
     ("ウ", "政府にこの技術を使わせるよう頼んだ", "×", "ない", "使う場所がない"), ("エ", "人々がいつ冬眠を始めるかをコントロールする", "○", "○", "②：control when to hibernate"),
     ("オ", "医師たちが冬眠を人間に適用しようとした", "×", "ない", "使う場所がない"), ("カ", "体温が下がり代謝が下がる", "○", "○", "①：冬眠に似た状態")]) +
 miss("①で イ にしない。イは第2段落の<b>変温動物</b>の話。後ろの「冬眠に似た状態」に合うのはカ。"))

q3 = qcard(3, "問3", "3点", "doing so の内容を日本語で書く",
 prob("下線部 <span class='en'>doing so</span> は、どのようなことをさしていますか。日本語で書きなさい。") +
 askline("By doing so（<b>そうすること</b>で）の「そうすること」は何か。") +
 link(3, [("By doing so", "そうすることで", "we can give a certain odor that elicits hibernation to a person in a serious condition", "冬眠を引き出す特定の匂いを、重い状態の人に与えることができる", "←直前", "下線部", "本文")]) +
 bub("do so は<b>直前の文の動詞のまとまり</b>をくり返さないための言葉。直前の give a certain odor … to a person in a serious condition を日本語にして「～こと」で終える。") +
 grp(ans("冬眠を引き出す特定の匂いを、重い状態の人に与えること。"),
     touan("この形で書けば3点", "<span class='fill'>冬眠を引き出す特定の匂いを、重い状態の人に与えること。</span>")) +
 gen([("匂いをかぐこと", "特定の匂いを…与えること", "give（与える）の文"), ("人工冬眠を使うこと", "匂いを与えること", "use は doing so のあとの文")]))

q4 = qcard(3, "問4", "4点", "英語の質問に英語で答える",
 prob("本文の内容に関する次の質問に、英語で答えなさい。<br><span class='en'>According to Mr. Sunagawa, why will space travel beyond the stars become possible if we use artificial hibernation?</span>") +
 askline("砂川さんによると、人工冬眠を使うと<b>なぜ</b>星の向こうまで旅できるのか。") +
 link(4, [("why will space travel beyond the stars become possible …?", "なぜ星の向こうまで旅できる？", "by saving water and food, it will be possible to travel beyond the stars", "水と食べ物を節約することで、星の向こうまで旅できる", "→", "質問", "本文")]) +
 bub("質問の beyond the stars を本文でさがす。<b>by ～ing</b>（～することで）が理由 → 水と食べ物を<b>節約できる</b>から。答えは Because ＋ 主語 ＋ 動詞 の形にする。") +
 kata(["Because ___we can＋動詞___ ～ ."], [("Because we can save water and food.", "水と食べ物を節約できるからです。")]) +
 grp(ans("Because we can save water and food."),
     touan("この形で書けば4点", "<span class='fill'>Because we can save water and food.</span>")) +
 gen([("By saving water and food.", "Because we can save water and food.", "Why の質問には Because ＋ 文で"), ("Because we can save lives.", "save water and food", "命を救うのは医療の話")]))

q5 = qcard(3, "問5", "3点", "語句を並べかえる（関係代名詞 that）",
 prob("〔 can / help / sick / that / people / or injured / a technology 〕内のすべての語句を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>I look forward to future research on hibernation as〔　　　　　　〕.</span>") +
 askline("「冬眠の研究を、<b>病気やけがの人を助けられる技術</b>として楽しみにしている」の文にする。") +
 steps([("as（～として）のあとは名詞 → <b>a technology</b>。", chunks([("a technology", "① 技術", 1), ("that can help", "② 助けられる", 4), ("sick or injured", "③ 病気やけがの", 2), ("people", "④ 人々を", 3)])),
        "「助けられる」で後ろから説明 → <b>that can help</b>（that は技術をさす）。",
        "help のあとに「だれを」→ sick or injured people（病気やけがの人々）。"]) +
 grp(ans("a technology that can help sick or injured people"),
     touan("この形で書けば3点", "… as（ <span class='fill'>a technology that can help sick or injured people</span> ）.")) +
 miss("× sick people or injured（or injured は sick のすぐあと）　× that a technology can help（that は名詞の後ろ）"))

q6 = qcard(3, "問6", "各3点", "まとめの文に2語ずつ書く",
 prob("次の英文は、本文の内容をまとめたものです。（1）～（3）に適切な英語を、それぞれ2語で書きなさい。<br>"
      "<span class='en'>Nana read the news about hibernation. She learned what hibernation is and was（ 1 ）know that hibernation might be applied to humans. … Some people believe all mammals had the ability to hibernate, but most of them lost it. Maybe hibernation is（ 2 ）for them now because the environment is not hard. … However, it is still（ 3 ）the researchers to control when and how to start hibernation. …</span>") +
 askline("本文の言葉を、まとめの文の形に合うように<b>言いかえる</b>（2語ずつ）。") +
 link(6, [("(1) was（ ）know", "知って（ ）", "I read some surprising news … humans will be able to hibernate", "おどろくようなニュース", "←"),
          ("(2) hibernation is（ ）for them", "冬眠は彼らにとって（ ）", "learned to survive winter without hibernating", "冬眠しないで冬を生きのびられるようになった", "←"),
          ("(3) still（ ）the researchers to control", "研究者がコントロールするのはまだ（ ）", "there are still many things that we don't know", "まだわからないことが多い（研究の途中）", "←")]) +
 bub("(1) surprising news → 「知って<b>おどろいた</b>」＝ was <b>surprised to</b> know。<br>(2) 冬眠しなくても生きのびられる → 冬眠は<b>必要ない</b> ＝ <b>not necessary</b>。<br>(3) 「it is ～ for 人 to …」（人が…するのは～だ）→ まだ<b>むずかしい</b> ＝ <b>hard for</b>。") +
 grp(ans("(1) surprised to　(2) not necessary　(3) hard for", "同じ意味の別の表現も可（(2) not needed、(3) difficult for など）"),
     touan("この形で書けば各3点", "was（ <span class='fill'>surprised to</span> ）know ／ hibernation is（ <span class='fill'>not necessary</span> ）for them ／ it is still（ <span class='fill'>hard for</span> ）the researchers to control")) +
 gen([("(1) surprising to", "surprised to", "人がおどろく → surprised"), ("(2) necessary（1語）", "not necessary", "2語。「いらない」の意味に"), ("(3) easy for", "hard for", "still（まだ）＋ わからないことが多い → むずかしい")]))

D3 = dict(n=3, title="Nana の英文（人工冬眠）", pt="34点", head=ASK3 + W3 + P3, qs=[q1, q2, q3, q4, q5, q6])
