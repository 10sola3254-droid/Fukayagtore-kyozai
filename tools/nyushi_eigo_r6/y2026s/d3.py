# -*- coding: utf-8 -*-
from core import *

ASK3 = asklist([
    (1, "空欄 A・B に入る語を選び、正しい形にかえる", "前後の語（if ＋ 主語 ／ the survey ＿ in ten countries）"),
    (2, "空欄 ①〜③ に入る文をア〜カから選ぶ", "空欄の前後の文とつながるか"),
    (3, "〔 first time / sold for / product / was / the / as / a 〕の並べかえ", "was sold（受け身）＋for the first time"),
    (4, "solar or wind power should be used（　）using fossil fuels の2語", "第6段落「化石燃料をやめてほかのエネルギー」"),
    (5, "Why is it difficult to develop technologies …?（英語で答える）", "研究者の言葉 due to high cost"),
    (6, "(a)〜(d) のうち本文と合う組み合わせ", "1つずつ ○× をつける"),
])

W3 = words([
    ("global warming", "グロウバル ウォーミング", "地球温暖化"), ("average", "アヴェレッヂ", "平均の"), ("temperature", "テンペラチャァ", "気温"),
    ("rise", "ライズ", "上がる"), ("greenhouse gas", "グリーンハウス ギャス", "温室効果ガス"), ("carbon dioxide", "カーボン ダイアクサイド", "二酸化炭素"),
    ("emission", "イミッション", "排出"), ("fossil fuel", "ファスィル フューエル", "化石燃料"), ("reduce", "リデュース", "減らす"),
    ("instead of ～", "インステッド", "～の代わりに"), ("remove", "リムーヴ", "取り除く"), ("technology", "テクナロヂィ", "技術"),
    ("cost", "コスト", "費用"), ("survey", "サーヴェイ", "調査"), ("be worried about ～", "ワーリィド", "～を心配する"),
    ("issue", "イシュー", "問題"),
])

P3 = passage("本文（Yuzuki が書いた英文：global boiling 地球沸騰化）",
 para("第1段落：グテーレス事務総長の言葉") +
 sl("In 2023, / UN Secretary-General Guterres said / that the era of global warming has ended, / and the era of global boiling has arrived.", "2023年、 / グテーレス国連事務総長は言いました / 地球温暖化の時代は終わり、 / 地球沸騰化の時代が来たと。") +
 sl("People were surprised / by his words.", "人々はおどろきました / 彼の言葉に。") +
 sl("He used the word \"global boiling\" / because global warming is becoming more serious.", "彼は「地球沸騰化」という言葉を使いました / 地球温暖化がもっと深刻になっているので。") +
 sl("He said / that the world's average temperature in July of that year / was the highest ever.", "彼は言いました / その年の7月の世界の平均気温は / これまでで最も高かったと。") +
 sl("It was about 17℃, / about 0.3℃ higher than in 2022.", "それは約17℃で、 / 2022年より約0.3℃高かったのです。") +
 para("第2段落：小さな上昇が大きな問題に") +
 sl("You may think / that is not a big issue.", "あなたは思うかもしれません / それは大きな問題ではないと。") +
 sl("However, / this small increase in average temperature / will cause climate change and natural disasters.", "しかし、 / 平均気温のこの小さな上昇が / 気候変動や自然災害を引き起こします。") +
 sl("For example, / [[1:if the average temperature【 A 】by 2℃,]] / the risk of water damage from rain / will increase.", "たとえば、 / もし平均気温が2℃【上がる】と、 / 雨による水の被害の危険が / 増えます。") +
 para("第3段落：世界の目標") +
 sl("The world has set a goal / of limiting the world's average temperature / from rising more than 1.5℃ / above the average temperature in the 18th century.", "世界は目標を立てました / 世界の平均気温を～におさえるという / 1.5℃より上がらないように / 18世紀の平均気温から。") +
 sl("However, / some people say / that it will rise more than 1.5℃ / in a few years.", "しかし、 / ～と言う人もいます / 1.5℃より上がるだろうと / 数年のうちに。") +
 para("第4段落：原因は温室効果ガス") +
 sl("Global boiling happens / because of greenhouse gas emissions.", "地球沸騰化は起こります / 温室効果ガスの排出のせいで。") +
 sl("The news says / [[6:carbon dioxide is the most common greenhouse gas.]]", "ニュースによると / 二酸化炭素は最もよくある温室効果ガスです。") +
 sl("Of course, / many countries around the world know that, / but they continue to burn fossil fuels / to get the large amount of energy / needed for economic growth.", "もちろん、 / 世界の多くの国はそれを知っていますが、 / 化石燃料を燃やし続けています / 大量のエネルギーを得るために / 経済成長に必要な。") +
 para("第5段落：実質ゼロとは") +
 sl("Many countries are trying / to reduce their greenhouse gas emissions, / especially carbon dioxide emissions, / and offset them in several ways / to achieve \"virtually zero carbon dioxide emissions.\"", "多くの国が努力しています / 温室効果ガスの排出を減らそうと、 / 特に二酸化炭素の排出を、 / そしていくつかの方法で相殺しようと / 「二酸化炭素排出の実質ゼロ」を達成するために。") +
 sl("\"Virtually zero carbon dioxide emissions\" means / that there are still carbon dioxide emissions, / but they are offset in some ways.", "「二酸化炭素排出の実質ゼロ」とは～という意味です / まだ二酸化炭素の排出はあるが、 / 何らかの方法で相殺されている。") +
 sl("[[2:So,【 ① 】]] / [[2:I found some articles / explaining how we can help.]]", "だから、【①】 / 私は記事をいくつか見つけました / 私たちがどう役立てるかを説明する。") +
 sl("Here are two main ways.", "おもな方法が2つあります。") +
 para("第6段落：1つ目の方法") +
 sl("[[4:The first way is to stop using fossil fuels]] / [[4:and use other kinds of energy,]] / such as solar or wind power.", "1つ目の方法は化石燃料を使うのをやめ / ほかの種類のエネルギーを使うことです、 / 太陽光や風力のような。") +
 sl("These kinds of energy are clean / and cause almost no carbon dioxide emissions.", "これらのエネルギーはきれいで / 二酸化炭素をほとんど出しません。") +
 para("第7段落：ほかのガスもある") +
 sl("However, / [[6:there are other greenhouse gases,]] / such as methane / from rice paddies and cattle burps.", "しかし、 / ほかの温室効果ガスもあります、 / メタンのような / 水田や牛のげっぷから出る。") +
 sl("Because of these other gases, / it is difficult / to achieve \"virtually zero greenhouse gas emissions\" / just by reducing carbon dioxide emissions.", "これらのほかのガスのせいで、 / むずかしいのです / 「温室効果ガス排出の実質ゼロ」を達成するのは / 二酸化炭素の排出を減らすだけでは。") +
 para("第8段落：2つ目の方法（CDR）") +
 sl("The second way is carbon dioxide removal. / It is called CDR.", "2つ目の方法は二酸化炭素の除去です。 / それは CDR と呼ばれます。") +
 sl("For example, / planting trees is a type of CDR.", "たとえば、 / 木を植えることは CDR の1つです。") +
 sl("It increases photosynthesis / and removes carbon dioxide.", "それは光合成を増やし / 二酸化炭素を取り除きます。") +
 sl("The amount of carbon dioxide emissions in the world / was about 35.5 billion tons / in 2024.", "世界の二酸化炭素の排出量は / 約355億トンでした / 2024年に。") +
 sl("About 2 to 10 billion tons of it / is expected to be removed / by all types of CDR / including planting trees.", "そのうち約20億～100億トンが / 取り除かれると予想されています / すべての種類の CDR によって / 植林をふくむ。") +
 sl("However, / [[2:CDR by planting trees cannot be used everywhere]] / [[2:because【 ② 】]] / It can damage the land.", "しかし、 / 植林による CDR はどこでも使えるわけではありません / 【②】ので。 / それは土地を傷めることがあります。") +
 sl("So, / [[6:we need to think about the bad effect]] / [[6:CDR may have on nature.]]", "だから、 / 悪い影響について考える必要があります / CDR が自然にあたえるかもしれない。") +
 para("第9段落：新しい技術 DAC") +
 sl("These days, / a new technology called Direct Air Capture (DAC) / is becoming popular.", "最近、 / 直接空気回収（DAC）という新しい技術が / 人気になってきています。") +
 sl("[[3:This technology〔 first time ／ sold for ／ product ／ was ／ the ／ as ／ a 〕]] / [[3:in Europe in 2017.]]", "この技術は（初めて商品として売られました） / 2017年にヨーロッパで。") +
 sl("A huge machine captures carbon dioxide / directly from the air.", "巨大な機械が二酸化炭素をとらえます / 空気から直接。") +
 sl("A large fan collects air, / and carbon dioxide is captured / in other parts of that machine.", "大きなファンが空気を集め、 / 二酸化炭素はとらえられます / その機械のほかの部分で。") +
 sl("The captured carbon dioxide is used / for plane fuel or farms.", "とらえた二酸化炭素は使われます / 飛行機の燃料や農場に。") +
 sl("DAC can keep capturing large amounts of carbon dioxide / over a large area.", "DAC は大量の二酸化炭素をとらえ続けられます / 広い範囲で。") +
 sl("For example, / there is a company / building a DAC machine / which can capture 0.5 million tons of carbon dioxide a year.", "たとえば、 / 会社があります / DAC の機械を作っている / 1年に50万トンの二酸化炭素をとらえられる。") +
 sl("There is an international group / that wants to capture 2 billion tons of carbon dioxide a year / by using DAC / by 2050.", "国際的なグループがあります / 1年に20億トンの二酸化炭素をとらえたいと考える / DAC を使って / 2050年までに。") +
 sl("However, / to achieve this, / many DAC machines will be needed / around the world.", "しかし、 / これを達成するには、 / たくさんの DAC の機械が必要になります / 世界中で。") +
 sl("One researcher says, / \"It is important / to develop technologies for reducing greenhouse gases.", "ある研究者は言います、 / 「大切です / 温室効果ガスを減らす技術を開発することは。") +
 sl("However, / [[5:it is difficult to develop those technologies]] / [[5:due to {{high cost}}.]]", "しかし、 / それらの技術を開発するのはむずかしいです / 費用が高いために。") +
 sl("So, / the government should support / the companies and groups / developing those technologies.\"", "だから、 / 政府は支援するべきです / 会社やグループを / それらの技術を開発している。」") +
 para("第10段落：人々の気持ち（調査）") +
 sl("How do people feel / about the effect of global boiling?", "人々はどう感じているでしょうか / 地球沸騰化の影響について。") +
 sl("There is a survey / asking how they feel / about global climate change.", "調査があります / どう感じるかをたずねる / 地球の気候変動について。") +
 sl("[[1:According to the survey【 B 】in ten countries,]] / the number of people in each country / who said they were \"not worried about climate change\" / was 1.4% in the Philippines, / 2.9% in Brazil, / and 3.9% in India.", "10か国で【行われた】調査によると、 / 各国の人の割合は / 「気候変動を心配していない」と答えた / フィリピンで1.4%、 / ブラジルで2.9%、 / インドで3.9%でした。") +
 sl("In Japan, / when people were asked the same questions, / [[2:14.6% of people answered that【 ③ 】]]", "日本では、 / 人々が同じ質問をされたとき、 / 14.6%の人が【③】と答えました。") +
 sl("This was higher / than the ten countries in the survey.", "これは高かったのです / 調査の10か国より。") +
 sl("It shows / that Japanese people don't think / climate change is a very serious issue.", "それは示しています / 日本人は思っていないことを / 気候変動がとても深刻な問題だと。") +
 sl("I think / it is important to change / how Japanese people think about climate change.", "私は思います / 変えることが大切だと / 日本人の気候変動についての考え方を。") +
 para("第11段落：まとめ") +
 sl("There are new technologies / to reduce greenhouse gases, / but global boiling has not stopped yet.", "新しい技術があります / 温室効果ガスを減らすための、 / でも地球沸騰化はまだ止まっていません。") +
 sl("It is time for us / to think more carefully / about this issue.", "私たちにとって時です / もっとよく考える / この問題について。") +
 '<div class="note2">〔注〕era 時代／average 平均の／climate change 気候変動／natural disaster 自然災害／greenhouse gas 温室効果ガス／emission 排出／carbon dioxide 二酸化炭素／fossil fuel 化石燃料／amount 量／economic growth 経済成長／offset ～ ～を相殺する／achieve ～ ～を達成する／virtually 実質的に／solar 太陽光線を利用した／methane from rice paddy and cattle burp 水田や牛のげっぷから出るメタン／removal 除去／photosynthesis 光合成／billion 10億／capture ～ ～を捕える／survey 調査</div>')

q1 = qcard(1, "問1", "各3点", "空欄に入る語を選び、正しい形にかえる",
 prob("空欄 A、B にあてはまる最も適切なものを、次の中から一つずつ選び、必要に応じて、それぞれ正しい形にかえて書きなさい。<br><span class='en'>arrive　do　rise　spend　be　lose　stand　tell</span>") +
 askline("A・B に入る語は<b>どれか</b>、そして<b>どの形</b>にするか。") +
 link(1, [("if the average temperature【 A 】by 2℃", "もし平均気温が2℃【 】と", "rise（上がる）→ 主語は temperature（1つ）", "if の文は現在形 → rises"),
          ("the survey【 B 】in ten countries", "10か国で【 】調査", "do（行う）→ 調査は「行われた」", "名詞を後ろから説明 → done（過去分詞）")]) +
 bub("A：「気温が2℃ ＿」→ 意味が合うのは rise。if のあとは未来のことでも<b>現在形</b>、主語 the average temperature は1つ → <b>rises</b>。<br>B：「10か国で＿調査」→ 調査は「<b>行われた</b>」＝ do の過去分詞 <b>done</b>（the survey done in ten countries）。") +
 grp(ans("A rises　B done"),
     touan("この形で書けば各3点", "if the average temperature（ <span class='fill'>rises</span> ）by 2℃ ／ According to the survey（ <span class='fill'>done</span> ）in ten countries")) +
 gen([("A rise ／ will rise", "rises", "if のあとは現在形。主語が1つなので s"), ("A rose", "rises", "これからのことを言う文（will increase）"), ("B did ／ doing", "done", "調査は「行われた」→ 過去分詞")]))

q2 = qcard(2, "問2", "各3点", "空欄に入る文を選ぶ",
 prob("空欄 ①～③ にあてはまる最も適切な文を、次のア～カの中から一つずつ選びなさい。なお、同じ記号を2度以上使うことはありません。<br>"
      "<span class='en'>ア many companies are trying to make these machines all over the world.<br>イ they have been thinking how to solve climate change for a long time.<br>ウ what can we do to reduce carbon dioxide emissions?<br>エ they are not worried about climate change.<br>オ we need to know why we should solve it.<br>カ large areas are needed.</span>") +
 askline("①〜③ の<b>前と後ろの文</b>につながる文はどれか。") +
 link(2, [("① So,【 ① 】", "だから、【①】", "I found some articles explaining how we can help.", "私たちがどう役立てるかを説明する記事を見つけた", "→後ろ", "空欄", "本文"),
          ("② because【 ② 】", "【②】なので", "CDR by planting trees cannot be used everywhere", "植林はどこでも使えるわけではない", "←前", "空欄", "本文"),
          ("③ answered that【 ③ 】", "【③】と答えた", "\"not worried about climate change\"", "「気候変動を心配していない」（ほかの国の数字）", "←前", "空欄", "本文")]) +
 bub("①：後ろに「<b>どう役立てるか</b>を説明する記事を見つけた」→ 問いかけの ウ（何ができるだろう？）。<br>②：「どこでも使えるわけではない」理由 → カ（<b>広い土地が必要</b>）。<br>③：ほかの国と同じ質問の答え → エ（<b>心配していない</b>）。") +
 ans("① ウ　② カ　③ エ") +
 ox([("ア", "多くの会社が世界中でこの機械を作ろうとしている", "×", "ない", "使う場所がない"), ("イ", "彼らは長い間解決方法を考えてきた", "×", "ない", "使う場所がない"),
     ("ウ", "二酸化炭素を減らすために何ができるだろう？", "○", "○", "①：後ろが「どう役立てるか」の記事"), ("エ", "気候変動を心配していない", "○", "○", "③：not worried about climate change"),
     ("オ", "なぜ解決するべきか知る必要がある", "×", "ない", "使う場所がない"), ("カ", "広い土地が必要だ", "○", "○", "②：どこでも使えない理由")]) +
 miss("①は後ろの文（how we can help）とつなぐ。前の文だけ見ると選べない。"))

q3 = qcard(3, "問3", "4点", "語句を並べかえる（受け身）",
 prob("〔 first time / sold for / product / was / the / as / a 〕内のすべての語句を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>This technology〔　　　　　　　　〕in Europe in 2017.</span>") +
 askline("「この技術は2017年にヨーロッパで<b>初めて商品として売られた</b>」の文にする。") +
 steps([("主語 This technology（技術）は「売られた」側 → <b>was sold</b>（受け身）。", chunks([("This technology", "この技術は", 1), ("was sold", "① 売られた", 4), ("for the first time", "② 初めて", 2), ("as a product", "③ 商品として", 3)])),
        "sold for ＋ the ＋ first time → <b>for the first time</b>（初めて）。",
        "残った as・a・product → <b>as a product</b>（商品として）。"]) +
 grp(ans("was sold for the first time as a product"),
     touan("この形で書けば4点", "This technology（ <span class='fill'>was sold for the first time as a product</span> ）in Europe in 2017.")) +
 miss("× sold for was …（be 動詞が先）　× as the product … for a first time（a と the の位置）"))

q4 = qcard(4, "問4", "3点", "本文に合うように2語を書く",
 prob("本文の内容に合うように、次の英文の（　）にあてはまる適切な英語を、2語で書きなさい。<br><span class='en'>The articles Yuzuki found said that solar or wind power should be used（　　　）using fossil fuels.</span>") +
 askline("「化石燃料を使う<b>代わりに</b>、太陽光や風力を使うべき」の「代わりに」を2語で。") +
 link(4, [("should be used（　）using fossil fuels", "化石燃料を使う（　）使われるべき", "stop using fossil fuels and use other kinds of energy", "化石燃料をやめて、ほかのエネルギーを使う")]) +
 bub("「Aをやめて、Bを使う」＝「Aの<b>代わりに</b>Bを使う」。2語で「～の代わりに」は <b>instead of</b>。of のあとなので using（ing 形）になっている。") +
 grp(ans("instead of"),
     touan("この形で書けば3点", "solar or wind power should be used（ <span class='fill'>instead of</span> ）using fossil fuels.")) +
 miss("× in place（1語足りない）　× not（2語にならない）。「～の代わりに」＝ instead of。"))

q5 = qcard(5, "問5", "4点", "英語の質問に英語で答える",
 prob("本文の内容に関する次の質問に、英語で答えなさい。<br><span class='en'>Why is it difficult to develop technologies for reducing greenhouse gases?</span>") +
 askline("温室効果ガスを減らす技術の開発は、<b>なぜ</b>むずかしいのか。") +
 link(5, [("Why is it difficult to develop technologies …?", "なぜ開発はむずかしい？", "it is difficult to develop those technologies due to high cost", "費用が高いために、開発はむずかしい", "→", "質問", "本文")]) +
 bub("質問と同じ語 it is difficult to develop を本文でさがすと、研究者の言葉にある。<b>due to ～</b>（～のために）のあとが理由 → high cost（費用が高い）。") +
 kata(["Because ___主語＋動詞___ ～ ."], [("Because it costs a lot.", "たくさんお金がかかるからです。"), ("Because the cost is high.", "費用が高いからです。")]) +
 grp(ans("Because it costs a lot.", "Because the cost is high. も可"),
     touan("この形で書けば4点", "<span class='fill'>Because it costs a lot.</span>")) +
 gen([("Because high cost.", "Because the cost is high.", "Because のあとは「主語＋動詞」"), ("Due to high cost.", "Because it costs a lot.", "文の形で答える")]))

q6 = qcard(6, "問6", "4点", "本文と合う文の組み合わせを選ぶ",
 prob("次の(a)～(d)のうち、本文の内容と合う文の組み合わせとして正しいものを、下のア～カの中から一つ選びなさい。<br>"
      "<span class='en'>(a) Carbon dioxide is not the only greenhouse gas.<br>(b) Yuzuki thinks that CDR by planting trees may be bad for nature.<br>(c) The world has been trying to decrease the average temperature since the 18th century.<br>(d) Planting trees is one example of DAC because carbon dioxide can be removed by photosynthesis.</span><br>"
      "ア (a)(b)　イ (a)(c)　ウ (a)(d)　エ (b)(c)　オ (b)(d)　カ (c)(d)") +
 askline("(a)〜(d) に1つずつ ○× をつけ、○が2つの組み合わせを選ぶ。") +
 link(6, [("(a) not the only greenhouse gas", "温室効果ガスは二酸化炭素だけではない", "there are other greenhouse gases, such as methane", "メタンのようなほかの温室効果ガスもある"),
          ("(b) may be bad for nature", "自然に悪いかもしれない", "the bad effect CDR may have on nature", "CDR が自然にあたえるかもしれない悪い影響")]) +
 bub("組み合わせ問題は、<b>(a)〜(d) を1つずつ</b>本文と照らす。○が2つ決まれば答えが決まる。") +
 ans("ア　(a)(b)") +
 ox([("(a)", "温室効果ガスは二酸化炭素だけではない", "○", "○", "there are other greenhouse gases, such as methane"),
     ("(b)", "Yuzuki は植林の CDR は自然に悪いかもしれないと思っている", "○", "○", "It can damage the land. / the bad effect CDR may have on nature"),
     ("(c)", "18世紀から気温を下げようとしてきた", "×", "ない", "18世紀は「くらべる基準」。下げようとしてきたとは書いていない"),
     ("(d)", "植林は DAC の例だ", "×", "逆", "植林は CDR の例。DAC は機械")]) +
 miss("(d)：本文は planting trees is a type of <b>CDR</b>。DAC（機械）と取りちがえない。"))

D3 = dict(n=3, title="Yuzuki の英文（地球沸騰化）", pt="30点", head=ASK3 + W3 + P3, qs=[q1, q2, q3, q4, q5, q6])
