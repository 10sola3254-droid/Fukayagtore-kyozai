# -*- coding: utf-8 -*-
from tk import *

PM = [("第1段落", "傘を使うたび、<b>なぜ形が変わらないのか</b>不思議。歴史と文化を調べた"),
      ("第2段落", "初期の傘は閉じられない。持ち主（王など）の権威を【A 示す】ために使われた"),
      ("第3段落", "日本：<b>江戸時代の中ごろ以降に傘を使い始めた</b>。和傘は高く、重く、こわれやすい【B】。ふつうの人はみの・すげがさ"),
      ("第4段落", "明治以降、洋傘が<b>軽さとかっこいいデザイン</b>で人気に"),
      ("第5段落", "日本の職人が折りたたみ傘・ビニール傘を作った【①】"),
      ("第6段落", "雨季に急に降ってすぐやむ国 → 傘を使わない【②】"),
      ("第7段落", "日本は1人3.3本。ニュージーランドはあまり使わない【③】。意見：<b>湿度が高い → かわくのに時間がかかる</b>。考え方は国の天気による"),
      ("第8段落", "実は形は変わってきた。未来の傘を想像する（並べかえ）。歴史から<b>ヒント</b>")]

HEAD = daimon(3, "Mayumi の英文（傘の歴史と文化）", "34点",
    "Mayumi が<b>傘</b>について調べた英文。昔の傘 → 日本の和傘 → 明治の洋傘 → 日本の職人の発明 → 国によって傘の使い方がちがう（湿度）→ 未来の傘、の順に進む。"
    "<br>長い文章だが、<b>問題ごとに読む段落は1つ</b>。下の地図で場所を決めてから読む。",
    [("問1", "なぜ洋傘が人気？ 英語で答える", "4点", 3), ("問2", "Mayumi の意見を日本語で", "3点", 3), ("問3", "A・B に語群の語（形をかえる）", "各3点", 2),
     ("問4", "①〜③ に入る文を選ぶ", "各3点", 2), ("問5", "語の並べかえ（what ～ will be like）", "3点", 1), ("問6", "まとめの文に2語ずつ", "各3点", 1)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問3 問1", "なぜ洋傘が人気になった？ 英語で答える", "4点") +
 mondai("<span class='en'>Why did Western umbrellas become popular in Japan after the Meiji period?</span>") +
 yaru("洋傘が人気になった<b>理由</b>を、<b>because of</b> のあとから写す。") +
 dougu("答え方", dt(["本文", "答え"], [["because of ＋ 名詞（～のために）", "Because of ＋ 名詞. か、Because ＋ だれが ＋ どうする."]])) +
 first("第4段落で <b>popular</b> をさがす。", "質問と同じ言葉の文に理由がある。") +
 step(1, "第4段落", pmap(PM, 3) +
  wg("They|became|^popular|*because of|!their light weight|!and cool design,", "それら（洋傘）は|なった|人気に|～のために|軽さ|とかっこいいデザイン", "軽さとかっこいいデザインのために人気になった。")) +
 step(2, "Because の文にする", boxes([("Because", "", "a"), ("of", "", "a"), ("their", "それらの", "a"), ("light", "軽い", "a"), ("weight", "重さ", "a"), ("and", "と", "a"), ("cool", "かっこいい", "a"), ("design.", "デザイン", "a")])) +
 kotae("Because of their light weight and cool design.", ["<span class='r'>Because of their light weight and cool design.</span>"], note="Because they were light and had a cool design. も正解") +
 machi(["Because their light weight … と書く。→ 名詞だけなら Because <b>of</b>。", "light weight だけ。→ 理由は2つとも書く。"]))

q2 = (qhead("大問3 問2", "Mayumi の意見を日本語で書く", "3点") +
 mondai("Mayumi は、自身の意見として、日本人が、他国の人々と比べて傘を使う頻度が高いのはなぜだと述べていますか。日本語で書きなさい。") +
 yaru("<b>In my opinion</b>（私の意見では）のあとを日本語にする。") +
 dougu("意見の目じるし", dt(["英語", "意味"], [["In my opinion,", "私の意見では"], ["because of the high humidity", "湿度が高いために"], ["it takes longer to dry off", "かわくのにより長くかかる"]])) +
 first("第7段落で In my opinion をさがす。", "「自身の意見として」とあるので、この言葉のあとに答えがある。") +
 step(1, "第7段落", pmap(PM, 6) +
  wg("*In my opinion,|because of|!the high humidity,|!it takes longer to dry off|if they get wet,", "私の意見では|～のために|高い湿度|かわくのにより時間がかかる|ぬれると",
     "私の意見では、湿度が高いので、ぬれるとかわくのに時間がかかる。")) +
 kotae("（日本は）湿度が高いので、ぬれるとかわくのに時間がかかるから。", ["<span class='r'>日本は湿度が高く、ぬれるとかわくまでに時間がかかるから。</span>"]) +
 machi(["「雨が多いから」と書く。→ Mayumi の意見は<b>湿度</b>。", "「湿度が高いから」だけ。→「かわくのに時間がかかる」までつなげる。"]))

q3 = (qhead("大問3 問3", "A・B に語群の語を入れ、形をかえる", "各3点（6点）") +
 mondai("空欄 A、B にあてはまるものを語群から選び、必要に応じて正しい形にかえて書きなさい。<br>break　surprise　show　sell　worry　buy　learn　know<br>"
        "<span class='en'>A：they were used to【 A 】the authority of the owner　B：but were heavy and easily【 B 】.</span>") +
 yaru("まず<b>意味</b>で語を選び、次に<b>前の言葉</b>を見て形を決める。") +
 dougu("形のきまり", dt(["前の言葉", "形"], [["to ＋（　）", "元の形（show）"], ["were ＋（　）", "受け身 → 過去分詞（broken）"]])) +
 first("A の前の <b>to</b>、B の前の <b>were</b> に丸をつける。", "形を決める手がかりは、すぐ前の言葉。") +
 step(1, "A：権威を示す", wg("they were used|to !【 show 】|the authority|of the owner", "それらは使われた|示すために|権威を|持ち主の", "持ち主の権威を示すために使われた。") +
  "<p>to のあとは元の形 → <b>show</b>。</p>") +
 step(2, "B：こわれやすい", wg("but were|heavy|and easily|!【 broken 】", "でも～だった|重い|そしてかんたんに|こわされる", "でも重くて、こわれやすかった。") +
  "<p>were ＋ 過去分詞（受け身）→ break → <b>broken</b>。</p>") +
 kotae("A show　B broken") +
 machi(["A を showed と書く。→ to のあとは元の形。", "B を broke と書く。→ were のあとは broken。"]))

q4 = (qhead("大問3 問4", "①〜③ に入る文を選ぶ", "各3点（9点）") +
 mondai("空欄 ①～③ にあてはまる文を選びなさい（同じ記号は使わない）。<br><span class='small'>ア 多くの職人が新しい傘を作るのをやめた。　イ より高い値段で売られる。　ウ いくつかの種類の傘が日本の職人によって作られた。<br>"
        "エ 日本と同じくらい雨が降る。　オ 雨が降るとみんな傘を使う。　カ すぐに雨がやむだろう。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("空欄の<b>前の言葉</b>（In this way・because・though）を見て、つながる文を選ぶ。") +
 dougu("つなぎの言葉", dt(["言葉", "意味", "うしろに来るもの"], [["In this way,", "このようにして", "前の段落の<b>まとめ</b>"], ["because", "なぜなら", "<b>理由</b>"], ["though", "～だけれど", "前と<b>反対向き</b>の内容"]])) +
 first("①〜③の前のつなぎの言葉に印をつける。", "つなぎの言葉で、入る文の種類が決まる。") +
 step(1, "① まとめ", pmap(PM, 4) + "<p>折りたたみ傘・ビニール傘を<b>日本の職人が作った</b> → まとめは <b>ウ</b>。</p>") +
 step(2, "② 傘を使わない理由", pmap(PM, 5) +
  wg("it rains suddenly|!and stops after a short time.|… We don't use umbrellas|*because【 ② 】", "急に雨が降り|短い時間でやむ|傘は使わない|なぜなら", "急に降ってすぐやむ。だから傘を使わない。") + "<p>→ <b>カ</b>（すぐやむだろう）</p>") +
 step(3, "③ though の反対", pmap(PM, 6) +
  wg("people don't use umbrellas very often|when it rains,|*though【 ③ 】", "人々はあまり傘を使わない|雨が降っても|～だけれど", "雨が降ってもあまり傘を使わない、～だけれど。") +
  "<p>「あまり使わない」の反対向き → 「<b>日本と同じくらい雨が降る</b>けれど」→ <b>エ</b>。</p>") +
 kotae("① ウ　② カ　③ エ") +
 machi(["③ をオにする。→ though のうしろは「反対向き」。オ（みんな使う）は本文と合わない。"]))

q5 = (qhead("大問3 問5", "語を並べかえる（what ～ will be like）", "3点") +
 mondai("〔 I / in / be / like / will / what / imagine / umbrellas 〕を並べかえなさい。<br><span class='en'>Sometimes〔　　　　　　〕the future.</span>") +
 yaru("「ときどき、<b>未来の傘はどんなものになるか想像する</b>」の文にする。") +
 dougu("文の中の疑問文（間接疑問）", dt(["ふつうの疑問文", "文の中に入れると"], [["What <b>will umbrellas</b> be like?", "I imagine what <b>umbrellas will</b> be like."]]) +
  "<p>文の中の what のあとは「<b>だれが ＋ どうする</b>」の順にもどる。</p>" +
  tiles([("I imagine", "私は想像する", 1, "①"), ("what", "何に", 2, "②"), ("umbrellas will be like", "傘がどのようになるか", 4, "③"), ("in", "", 0, "④"), ("the future", "未来", 0)])) +
 first("I imagine を最初に置く。", "Sometimes のあとは「だれが＋どうする」。") +
 step(1, "マスに入れる", boxes([("Sometimes", "", "fix"), ("I", "", "a"), ("imagine", "想像する", "a"), ("what", "何", "a"), ("umbrellas", "傘が", "a"), ("will", "", "a"), ("be", "", "a"), ("like", "のような", "a"), ("in", "", "a"), ("the future.", "", "fix")])) +
 kotae("I imagine what umbrellas will be like in", ["Sometimes〔 <span class='r'>I imagine what umbrellas will be like in</span> 〕the future."]) +
 machi(["what will umbrellas be like と書く。→ 文の中では umbrellas will の順。"]))

q6 = (qhead("大問3 問6", "まとめの文の（1）〜（3）に2語ずつ書く", "各3点（9点）") +
 mondai("本文の内容をまとめた英文の（1）～（3）に、それぞれ<b>2語</b>の英語を書きなさい。<br><span class='en'>… people in Japan started（ 1 ）after the middle of the Edo period. … "
        "Japanese people have（ 2 ）from people in other countries about using umbrellas. … learning the history of umbrellas would（ 3 ）a hint for creating a new umbrella.</span>") +
 yaru("本文の同じ場所をさがして、まとめの文の<b>形に合わせて言いかえる</b>。") +
 dougu("言いかえの形", dt(["まとめの文", "入る形"], [["started（　）", "started ＋ <b>～ing</b>"], ["have（　）from ～", "<b>different ＋ 名詞</b>（～とちがう…）"], ["would（　）a hint", "<b>give ＋ 人</b>（人に～を与える）"]])) +
 first("(1) は第3段落、(2) は第7段落、(3) は第8段落をさがす。", "まとめの文は本文の順にならんでいる。") +
 step(1, "(1) 傘を使い始めた", pmap(PM, 2) +
  wg("people began|!to use umbrellas|after the middle of the Edo period.", "人々は始めた|傘を使うこと|江戸時代の中ごろよりあと", "江戸時代の中ごろ以降、人々は傘を使い始めた。") +
  boxes([("started", "", "fix"), ("using", "使うこと", "a"), ("umbrellas", "傘を", "a")])) +
 step(2, "(2) 考え方がちがう", pmap(PM, 6) +
  wg("the way of thinking about umbrellas|!depends on|the weather of the country", "傘についての考え方は|～による（によって変わる）|その国の天気", "傘についての考え方は、その国の天気によって変わる。") +
  boxes([("have", "", "fix"), ("different", "ちがう", "a"), ("ideas", "考え", "a"), ("from …", "", "fix")])) +
 step(3, "(3) ヒントをくれる", pmap(PM, 7) +
  wg("We may|!get a hint|by learning about its history.", "～かもしれない|ヒントを得る|歴史を学ぶことで", "歴史を学ぶことでヒントを得られるかもしれない。") +
  "<p>まとめの文の主語は learning（学ぶこと）→ 学ぶことが彼女に<b>ヒントを与える</b>。</p>" +
  boxes([("would", "", "fix"), ("give", "与える", "a"), ("her", "彼女に", "a"), ("a hint", "", "fix")])) +
 kotae("(1) using umbrellas　(2) different ideas　(3) give her", note="(2) は different opinions なども正解") +
 machi(["(1) use umbrellas と書く。→ started のあとは using。", "(3) get a と書く。→ 主語は learning。学ぶことが「くれる」→ give her。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6]
