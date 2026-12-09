# -*- coding: utf-8 -*-
from tk import *

PM = [("第1段落", "2023年、国連のグテーレス事務総長「地球温暖化の時代は終わり、地球沸騰化の時代が来た」"),
      ("第2段落", "小さな気温の上昇が大きな問題に。もし平均気温が2℃【A】と…"),
      ("第3・4段落", "世界の目標（1.5℃）。原因は温室効果ガス（いちばん多いのは二酸化炭素）"),
      ("第5・6段落", "実質ゼロとは。だから【①】→ 方法1：化石燃料をやめて太陽光・風力"),
      ("第7・8段落", "ほかのガス（メタン）もある。方法2：CDR（植林など）。でも【②】ので どこでも使えない"),
      ("第9段落", "新しい技術 DAC（機械で二酸化炭素をとらえる）。研究者「費用が高くて開発がむずかしい」"),
      ("第10・11段落", "【B】調査：日本は14.6%が【③】。考え方を変えることが大切")]

HEAD = daimon(3, "Yuzuki の英文（地球沸騰化）", "30点",
    "Yuzuki が「<b>地球沸騰化</b>（global boiling）」について書いた長い英文。原因は温室効果ガス。減らす方法は ①化石燃料をやめる ②CDR（植林など）、新しい技術 DAC、そして日本人の気持ち（調査）。"
    "<br><b>長いので、全部は読まない。</b>問題に出てくる言葉（if・survey・instead of・due to など）がある所だけ読む。",
    [("問1", "A・B に入る語を選び、形をかえる", "各3点", 2), ("問2", "①〜③に入る文を選ぶ", "各3点", 2), ("問3", "語句の並べかえ（受け身）", "4点", 2),
     ("問4", "（　）に2語（～の代わりに）", "3点", 2), ("問5", "英語の質問に英語で答える", "4点", 2), ("問6", "本文と合う文の組み合わせ", "4点", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問3 問1", "空らんに入る語を選び、正しい形にかえる", "各3点（6点）") +
 mondai("空欄 A、B にあてはまる最も適切なものを、次の中から一つずつ選び、必要に応じて、それぞれ正しい形にかえて書きなさい。<br><span class='en'>arrive　do　rise　spend　be　lose　stand　tell</span>") +
 yaru("① 意味が合う語を選ぶ → ② 前後の語を見て<b>形</b>を決める（s をつける・過去分詞にする など）。") +
 dougu("形を決める2つのルール",
  dt(["ルール", "例"], [["<b>if</b> のあとは、これからのことでも<b>現在形</b>。主語が1つなら s", "if the temperature <b>rises</b>"], ["名前を「～された」でうしろから説明 → <b>過去分詞</b>", "the survey <b>done</b> in ten countries（10か国で行われた調査）"]]) +
  dt(["語", "意味", "過去分詞"], [["rise", "上がる", "risen"], ["do", "する・行う", "done"], ["arrive", "着く", "arrived"]])) +
 first("A・B の前後だけを読む。", "全部読まなくても、前後の語で意味と形が決まる。") +
 step(1, "A：気温が2℃ ＿", pmap(PM, 1) +
  wg("*if|^the average temperature|!【 A 】|by 2℃,", "もし|平均気温が|？|2℃だけ", "もし平均気温が2℃【上がる】と、") +
  "<p>気温が「上がる」→ <b>rise</b>。if のあとは現在形、主語（気温）は1つ → <span class='r'>rises</span>。</p>") +
 step(2, "B：10か国で ＿ 調査", pmap(PM, 6) +
  wg("According to|^the survey|!【 B 】|in ten countries,", "～によると|調査|？|10か国で", "10か国で【行われた】調査によると、") +
  "<p>調査は「行われた」→ do の過去分詞 <span class='r'>done</span>。</p>") +
 kotae("A rises　B done", ["if the average temperature（ <span class='r'>rises</span> ）by 2℃ ／ the survey（ <span class='r'>done</span> ）in ten countries"]) +
 machi(["A を rise・will rise と書く。→ if のあとは現在形、主語が1つなので rises。", "B を did・doing と書く。→ 調査は「行われた」＝ done。"]))

q2 = (qhead("大問3 問2", "空らん①〜③に入る文を選ぶ", "各3点（9点）") +
 mondai("空欄 ①～③ にあてはまる最も適切な文を、ア～カの中から一つずつ選びなさい。<br>"
        "<span class='small'>ア 多くの会社が世界中でこの機械を作ろうとしている。　イ 彼らは長い間、気候変動の解決方法を考えてきた。　ウ 二酸化炭素の排出を減らすために、私たちは何ができるだろう？<br>"
        "エ 彼らは気候変動を心配していない。　オ なぜそれを解決するべきかを知る必要がある。　カ 広い土地が必要だ。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("空らんの<b>前の文とうしろの文</b>の両方につながる選択肢を選ぶ。") +
 dougu("つなぎの言葉がヒント",
  dt(["空らんの前", "意味", "入る文は"], [["So,", "だから", "前の話の結果"], ["because", "なぜなら", "<b>理由</b>"], ["answered that", "～と答えた", "<b>答えの中身</b>"]])) +
 first("選択肢を日本語にしてから、空らんの前後を1文ずつ読む。", "空らんの前後だけ読めば決まる。") +
 step(1, "① うしろの文とつなぐ", pmap(PM, 3) +
  wg("So,|!【 ① 】|I found|^some articles|explaining|^how we can help.", "だから|？|私は見つけた|いくつかの記事|説明する|私たちがどう役立てるか", "だから、【①】私たちがどう役立てるかを説明する記事を見つけた。") +
  "<p>「どう役立てるか」の記事を見つけた → その前は問いかけ「<b>何ができるだろう？</b>」→ <span class='r'>ウ</span>。</p>") +
 step(2, "② because のあと（理由）", pmap(PM, 4) +
  wg("CDR by planting trees|cannot be used|^everywhere|*because|!【 ② 】", "植林による CDR は|使えない|どこでも|なぜなら|？", "植林による CDR は、【②】ので、どこでも使えるわけではない。") +
  "<p>どこでも使えない理由 → 「<b>広い土地が必要</b>」→ <span class='r'>カ</span>。</p>") +
 step(3, "③ 何と答えた？", pmap(PM, 6) +
  wg("^\"not worried about climate change\"", "「気候変動を心配していない」", "（ほかの国では）「気候変動を心配していない」と答えた人は1.4%…") +
  wg("In Japan,|14.6% of people|answered that|!【 ③ 】", "日本では|14.6%の人が|～と答えた|？", "日本では、14.6%の人が【③】と答えた。") +
  "<p>同じ質問の答え → 「<b>心配していない</b>」→ <span class='r'>エ</span>。</p>") +
 kotae("① ウ　② カ　③ エ") +
 machi(["①を前の文だけで選ぶ。→ うしろの「どう役立てるか」とつながるかを見る。"]))

q3 = (qhead("大問3 問3", "語句を並べかえる（受け身）", "4点") +
 mondai("〔 first time / sold for / product / was / the / as / a 〕内のすべての語句を、正しい順序に並べかえて書きなさい。<br><span class='en'>This technology〔　　　　〕in Europe in 2017.</span>") +
 yaru("「この技術は2017年にヨーロッパで<b>初めて商品として売られた</b>」の文にする。") +
 dougu("受け身：be動詞 ＋ 過去分詞（～された）",
  tiles([("was sold", "売られた", 4, "① 受け身"), ("for the first time", "初めて", 2, "②"), ("as a product", "商品として", 3, "③")]) +
  dt(["かたまり", "意味"], [["for the first time", "初めて"], ["as ～", "～として"]])) +
 first("was と sold をくっつける（was sold）。", "技術は「売った」のではなく「売られた」。主語のすぐあとは was sold。") +
 step(1, "was sold for the first time",
  "<p>sold for のうしろに the ＋ first time → <b>for the first time</b>（初めて）。</p>") +
 step(2, "残りは as・a・product → as a product",
  wg("This technology|was sold|for the first time|as a product|in Europe in 2017.", "この技術は|売られた|初めて|商品として|2017年にヨーロッパで", "この技術は2017年にヨーロッパで初めて商品として売られた。")) +
 kotae("was sold for the first time as a product", ["This technology（ <span class='r'>was sold for the first time as a product</span> ）in Europe in 2017."]) +
 machi(["sold for was … と書く。→ was が先（was sold）。", "the と a を入れかえる。→ for <b>the</b> first time、as <b>a</b> product。"]))

q4 = (qhead("大問3 問4", "（　）に2語を書く", "3点") +
 mondai("本文の内容に合うように、（　）にあてはまる適切な英語を、2語で書きなさい。<br><span class='en'>The articles Yuzuki found said that solar or wind power should be used（　　）using fossil fuels.</span>") +
 yaru("「化石燃料を使う<b>代わりに</b>、太陽光や風力が使われるべき」の「代わりに」を2語で書く。") +
 dougu("instead of ～（～の代わりに）",
  "<p>「Aをやめて、Bを使う」＝「Aの<b>代わりに</b>Bを使う」＝ use B <b>instead of</b> A。of のあとは ing 形（using）。</p>") +
 first("本文で solar or wind power をさがす（第6段落）。", "同じ言葉の近くに「化石燃料をやめる」話がある。") +
 step(1, "第6段落を1語ずつ", pmap(PM, 3) +
  wg("The first way|is|*to stop using|^fossil fuels|and|use|other kinds of energy,|such as|^solar or wind power.", "1つ目の方法は|～である|使うのをやめること|化石燃料を|そして|使う|ほかのエネルギー|たとえば|太陽光や風力", "1つ目の方法は、化石燃料をやめて、太陽光や風力などほかのエネルギーを使うこと。") +
  "<p>化石燃料を<b>やめて</b>太陽光を使う ＝ 化石燃料の<b>代わりに</b>太陽光を使う。</p>") +
 kotae("instead of", ["solar or wind power should be used（ <span class='r'>instead of</span> ）using fossil fuels."]) +
 machi(["not・stop と書く。→ 2語で「～の代わりに」＝ instead of。"]))

q5 = (qhead("大問3 問5", "英語の質問に英語で答える", "4点") +
 mondai("本文の内容に関する次の質問に、英語で答えなさい。<br><span class='en'>Why is it difficult to develop technologies for reducing greenhouse gases?</span>") +
 yaru("質問と同じ言葉 <b>it is difficult to develop</b> を本文でさがし、理由を Because ～ で書く。") +
 dougu("due to ～（～のために）＝ 理由",
  dt(["英語", "意味"], [["due to ～", "～のために（理由）"], ["because of ～", "～のために（理由）"], ["high cost", "高い費用"]]) +
  "<p>答えは <b>Because ＋ 主語 ＋ 動詞</b> の文にする。</p>") +
 first("第9段落の研究者の言葉で it is difficult をさがす。", "質問と同じ言葉のすぐあとに理由がある。") +
 step(1, "研究者の言葉", pmap(PM, 5) +
  wg("However,|^it is difficult|^to develop those technologies|*due to|!high cost.", "しかし|むずかしい|それらの技術を開発するのは|～のために|高い費用", "しかし、費用が高いために、それらの技術を開発するのはむずかしい。")) +
 step(2, "Because の文にする",
  boxes([("Because", "なぜなら", "a"), ("it", "それは", "a"), ("costs", "（お金が）かかる", "a"), ("a lot.", "たくさん", "a")]) +
  "<p>Because the cost is high.（費用が高いからです）でもよい。</p>") +
 kotae("Because it costs a lot.", ["<span class='r'>Because it costs a lot.</span>"], note="Because the cost is high. も正解") +
 machi(["Because high cost. と書く。→ Because のあとは「主語＋動詞」。"]))

q6 = (qhead("大問3 問6", "本文と合う文の組み合わせを選ぶ", "4点") +
 mondai("(a)～(d) のうち、本文の内容と合う文の組み合わせとして正しいものを、ア～カの中から一つ選びなさい。<br>"
        "<span class='small'>(a) 温室効果ガスは二酸化炭素だけではない。　(b) Yuzuki は、植林による CDR は自然に悪いかもしれないと考えている。<br>"
        "(c) 世界は18世紀から平均気温を下げようとしてきた。　(d) 光合成で二酸化炭素を取り除けるので、植林は DAC の例の1つだ。</span><br>"
        "ア (a)(b)　イ (a)(c)　ウ (a)(d)　エ (b)(c)　オ (b)(d)　カ (c)(d)", "(a)〜(d) は英語で書いてあります。上は日本語にしたものです。") +
 yaru("(a)〜(d) に<b>1つずつ ○×</b> をつけ、○が2つの組み合わせを選ぶ。") +
 dougu("組み合わせ問題のやり方",
  "<p>(a) から順に ○× → ○が2つ見つかったら、そこで答えが決まる。<b>DAC と CDR</b> のような、にた言葉の取りちがえに注意。</p>" +
  dt(["言葉", "何？"], [["CDR", "二酸化炭素を取り除くこと（<b>植林</b>など）"], ["DAC", "<b>機械</b>で空気から二酸化炭素をとらえる技術"]])) +
 first("(a) の「二酸化炭素だけではない」を本文でさがす（第7段落 other greenhouse gases）。", "(a) と (b) は本文の言葉がほぼそのまま出てくる。") +
 step(1, "(a) と (b)", pmap(PM, 4) +
  wg("there are|^other greenhouse gases,|such as|methane", "ある|ほかの温室効果ガスが|たとえば|メタン", "メタンのような、ほかの温室効果ガスもある。→ (a) ○") +
  wg("we need to think about|^the bad effect|CDR may have|^on nature.", "考える必要がある|悪い影響について|CDR があたえるかもしれない|自然に", "CDR が自然にあたえるかもしれない悪い影響について考える必要がある。→ (b) ○")) +
 step(2, "(c) と (d) を確かめる",
  ox([("(a)", "温室効果ガスは二酸化炭素だけではない", "○", "○", "other greenhouse gases"), ("(b)", "植林の CDR は自然に悪いかもしれない", "○", "○", "the bad effect … on nature"),
      ("(c)", "18世紀から気温を下げようとしてきた", "×", "ない", "18世紀は「くらべる基準」"), ("(d)", "植林は DAC の例", "×", "逆", "植林は CDR の例")])) +
 kotae("ア　(a)(b)") +
 machi(["(d) を○にする。→ planting trees is a type of <b>CDR</b>。DAC は機械。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6]
