# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "（㋐）どの2つの雲も～ではない", "後ろの but（それでもグループに分けられる）"),
    (2, "（㋑）雲が低いと天気は～", "前半 higher → better と反対"),
    (3, "天気を予測するための雲の3つのこと", "three things の後ろ"),
    (4, "下線部㋒の並べかえ（3番目と5番目）", "日本文「綿の玉のように見える膨らんだ雲」"),
    (5, "（㋓）雲は～のしるしにもなる", "For example のあと it will be nice all day"),
    (6, "下線部㋔ them が指すもの", "すぐ前の文の複数のもの"),
    (7, "本文と合う英文", "第3段落 storm の文"),
])

W = words([
    ("weather", "ウェザァ", "天気"), ("cloud", "クラウド", "雲"), ("possible", "パスィブル", "可能な"),
    ("group", "グループ", "グループ・なかま"), ("as a rule", "ルール", "ふつうは"), ("predict", "プリディクト", "予測する"),
    ("movement", "ムーヴメント", "動き"), ("storm", "ストーム", "あらし"), ("on the way", "ウェイ", "近づいている"),
    ("thin", "スィン", "うすい"), ("thick", "スィック", "あつい"), ("puffy", "パフィ", "ふくらんだ"),
    ("cotton", "コトン", "綿"), ("sudden", "サドゥン", "とつぜんの"), ("breeze", "ブリーズ", "そよ風"),
    ("sign", "サイン", "しるし"), ("fair", "フェア", "晴れた"), ("outdoor", "アウトドア", "屋外の"),
])

P = passage("本文（雲を読んで天気を知る）",
 para("第1段落：雲を観察する") +
 sl("There are some ways / of understanding the weather.", "いくつかの方法がある / 天気を理解する。") +
 sl("[[7:To study clouds is one of them.]]", "雲を観察することはその1つだ。") +
 sl("[[1:No two clouds in the sky are the ( ㋐ ),]] / [[1:but it is still possible]] / [[1:to put clouds into groups]] / and give them names.", "空のどの2つの雲も（㋐）ではない / しかしそれでもできる / 雲をグループに分け / 名前をつけることは。") +
 sl("You can learn about the different kinds of clouds / and watch how they move across the sky.", "いろいろな種類の雲について学び / 雲が空をどう動くかを観察できる。") +
 para("第2段落：雲の高さと天気") +
 sl("As a rule, / [[2:when the clouds are higher, / the weather is better,]] / but [[2:when the clouds are lower, / the weather is ( ㋑ ).]]", "ふつうは / 雲が高いと / 天気はよくなる / しかし雲が低いと / 天気は（㋑）なる。") +
 sl("To predict the weather, / you should know [[3:three things about clouds:]] / [[3:their movements, colors, / and how they change.]]", "天気を予測するには / 雲について3つのことを知るべきだ / 動き・色 / そしてどう変わるか。") +
 para("第3段落：あらしや雨のしるし") +
 sl("Clouds can tell you / that a storm is on the way.", "雲は教えてくれる / あらしが近づいていることを。") +
 sl("For example, / cirrus clouds are high, thin, and airy.", "たとえば / 巻雲は高く、うすく、ふわっとしている。") +
 sl("[[7:If they become thick and move lower,]] / [[7:this means rain is on the way.]]", "それがあつくなって低くなると / 雨が近づいているということだ。") +
 sl("[[4:Cumulus clouds ( are ／ balls ／ like ／ look ／ of ／ puffy clouds ／ that ) cotton.]]", "積雲は、綿の玉のように見えるふくらんだ雲だ。") +
 sl("[[7:If they get bigger early in the day,]] / [[7:then you know it will rain.]]", "積雲が朝早くに大きくなれば / 雨が降るとわかる。") +
 sl("[[7:If there's a sudden cool breeze / and a dark thundercloud appears,]] / [[7:then a storm is going to happen.]]", "とつぜん冷たい風がふき / 暗いかみなり雲が出たら / あらしが起きる。") +
 para("第4段落：よい天気のしるし") +
 sl("[[5:Clouds are not only signs of storms and rain.]]", "雲はあらしや雨のしるしだけではない。") +
 sl("They may also be a sign of [[5:( ㋓ ).]]", "（㋓）のしるしにもなる。") +
 sl("For example, / when cirrus clouds stay high in the sky / and move very slowly, / [[5:it means it will be nice all day.]]", "たとえば / 巻雲が空の高いところにとどまり / とてもゆっくり動くときは / 1日中よい天気だということだ。") +
 sl("[[5:Fair-weather cumulus clouds]] / are another sign of [[5:( ㋓ ).]]", "晴天積雲は / （㋓）のもう1つのしるしだ。") +
 para("第5・6段落：雲を読むと役に立つ") +
 sl("[[6:A deeper understanding of the clouds]] / is important / to predict changes in the weather.", "雲をより深く理解することは / 大切だ / 天気の変化を予測するのに。") +
 sl("If you know a little more about [[6:<u>them</u>]], / you will become \"weather-wise.\"", "それらについてもう少し知れば / 「天気をよくあてる」ようになる。") +
 sl("You will be able to make plans / for outdoor activities / such as having a picnic.", "計画が立てられるようになる / 屋外の活動の / ピクニックのような。") +
 sl("Being able to read the clouds in the sky / can be useful / for planning outdoor activities, traveling, / and being prepared for any kind of weather.", "空の雲を読めることは / 役に立つ / 屋外の活動や旅行の計画を立て / どんな天気にもそなえるのに。") +
 sl("So, / the next time you look up at the sky, / take a moment / to look at the clouds.", "だから / 今度空を見上げるときは / 少し時間をとって / 雲を見てみよう。") +
 sl("You may get a better understanding / of the weather for the day.", "よりよくわかるかもしれない / その日の天気が。") +
 note("〔注〕predict ～を予測する／cirrus cloud 巻雲（けんうん）／airy 空気のような／cumulus cloud 積雲（せきうん）／weather-wise 天気をよくあてる"))

q1 = qcard(1, "問1", "", "（㋐）同じ雲は2つとない",
 prob("本文中の空欄（㋐）に入る最も適当なもの。" + ch("① different", "② same", "③ together", "④ wrong")) +
 askline("「どの2つの雲も（㋐）<b>ではない</b>、<b>しかし</b>グループに分けられる」。but の前後が反対になる語。") +
 link(1, [("No two clouds … are the ( ㋐ )", "どの2つの雲も（㋐）ではない", "but it is still possible to put clouds into groups", "しかしそれでもグループに分けられる", "⇔")]) +
 bub("「同じ雲は1つもない、<b>でも</b>（似たものを）グループに分けられる」で意味が通る。the ＋ same の形にも合う。") +
 ans("②　same") +
 ox([("①", "different ちがう", "×", "逆", "「ちがう雲はない（全部同じ）」になる"), ("②", "same 同じ", "○", "○", "the same ＋ but で反対の流れ"),
     ("③", "together いっしょに", "×", "形が合わない", "the together とは言わない"), ("④", "wrong まちがった", "×", "意味が合わない", "")], head=("", "選択肢の意味", "", "理由")) +
 miss("No（どの～も…ない）がついているので、different を入れると逆の意味になる。"))

q2 = qcard(2, "問2", "", "（㋑）低い雲 → 天気は悪くなる",
 prob("本文中の空欄（㋑）に入る最も適当なもの。" + ch("① better", "② less", "③ more", "④ worse")) +
 askline("雲が<b>高い</b>と天気は better、<b>しかし</b>雲が<b>低い</b>と天気は（㋑）。") +
 link(2, [("lower → ( ㋑ )", "低い → ？", "higher → better", "高い → よりよい", "⇔", "後半", "前半")]) +
 bub("higher ⇔ lower と反対なので、better ⇔ <b>worse</b>（より悪い）。worse は bad の比較級。") +
 ans("④　worse") +
 ox([("①", "better よりよい", "×", "逆", "高いときと同じになる"), ("②", "less より少ない", "×", "意味が合わない", "天気は量ではない"),
     ("③", "more より多い", "×", "意味が合わない", ""), ("④", "worse より悪い", "○", "○", "better の反対")], head=("", "選択肢の意味", "", "理由")) +
 miss("bad － worse － worst、good － better － best をセットで覚える。"))

q3 = qcard(3, "問3", "", "3つのことは three things の後ろ",
 prob("天気を予測するために知らなければならない雲の3つの特徴の組み合わせ。" + ch("① 色、動き、大きさ", "② 色、動き、変化", "③ 色、大きさ、変化", "④ 動き、大きさ、変化")) +
 askline("three things about clouds（雲についての3つのこと）。<b>コロン（:）の後ろ</b>に並んでいる。") +
 link(3, [("3つの特徴", "", "their movements, colors, and how they change", "動き・色・どう変わるか")]) +
 ans("②　色、動き、変化") +
 ox([("①", "色・動き・大きさ", "×", "一部だけ合う", "大きさ（size）は3つに入っていない"), ("②", "色・動き・変化", "○", "○", "movements, colors, how they change"),
     ("③", "色・大きさ・変化", "×", "一部だけ合う", "動きがない"), ("④", "動き・大きさ・変化", "×", "一部だけ合う", "色がない")]) +
 miss("第3段落の get bigger（大きくなる）につられて「大きさ」を入れない。3つは第2段落の1か所にまとまっている。"))

q4 = qcard(4, "問4", "", "並べかえ（3番目と5番目）",
 prob("下線部㋒の（　）内の語（句）を日本語に合うように並べかえるとき、3番目と5番目に来るもの。<br>「積雲は、綿の玉のように見える膨らんだ雲です。」<br>" + en("Cumulus clouds ( 1 are　2 balls　3 like　4 look　5 of　6 puffy clouds　7 that ) cotton.") + ch("① 3－2", "② 3－4", "③ 7－3", "④ 7－6")) +
 askline("骨組み「積雲はふくらんだ雲です」に、「綿の玉のように見える」を that でつなぐ。") +
 steps([("骨組み「積雲はふくらんだ雲です」", chunks([("Cumulus clouds", "積雲は", 0), ("are", "1 です", 1), ("puffy clouds", "6 ふくらんだ雲", 1)])),
        ("「～のように見える」＝ look like ～。that ＋ 動詞で雲の後ろにつなぐ。", chunks([("that", "7", 3), ("look", "4 見える", 2), ("like", "3 ～のように", 2), ("balls", "2 玉", 2), ("of", "5", 2), ("cotton", "綿の", 0)])),
        ("全部並べてから数える：are(1) puffy clouds(2) {{that}}(3) look(4) {{like}}(5) balls(6) of(7)", None)]) +
 ans("③　7－3", "Cumulus clouds are puffy clouds that look like balls of cotton.") +
 miss("「綿の玉」＝ balls of cotton（cotton の玉）。日本語と順番が反対になる。"))

q5 = qcard(5, "問5", "", "（㋓）よい天気のしるし",
 prob("本文中の空欄（㋓）に共通して入る最も適当なもの。" + ch("① a hurricane", "② a typhoon", "③ bad weather", "④ good weather")) +
 askline("雲はあらしや雨のしるし<b>だけではない</b>。<b>ほかに</b>何のしるしになるか。") +
 link(5, [("a sign of ( ㋓ )", "（㋓）のしるし", "it will be nice all day ／ Fair-weather cumulus clouds", "1日中よい天気になる／晴天積雲")]) +
 bub("not only（～だけではない）→ あらし・雨<b>とはちがう</b>もの。For example の後ろは「1日中よい天気」。") +
 ans("④　good weather") +
 ox([("①", "a hurricane ハリケーン", "×", "逆", "あらしの仲間"), ("②", "a typhoon 台風", "×", "逆", "あらしの仲間"),
     ("③", "bad weather 悪い天気", "×", "逆", "雨・あらしと同じ"), ("④", "good weather よい天気", "○", "○", "nice all day ／ Fair-weather")], head=("", "選択肢の意味", "", "理由")) +
 miss("「共通して入る」問題は、2つの空所の<b>両方</b>に入れて意味が通るか確かめる。"))

q6 = qcard(6, "問6", "", "them が指すもの",
 prob("下線部㋔が指す内容。" + ch("① changes", "② clouds", "③ plans", "④ storms")) +
 askline("「<b>それら</b>についてもう少し知れば、天気をよくあてられる」の「それら」。") +
 link(6, [("If you know a little more about them", "それらについてもう少し知れば", "A deeper understanding of the clouds", "雲をより深く理解すること（すぐ前の文）")]) +
 ans("②　clouds") +
 ox([("①", "changes 変化", "×", "意味が合わない", "「変化を知る」では文章のテーマとずれる"), ("②", "clouds 雲", "○", "○", "understanding of the clouds"),
     ("③", "plans 計画", "×", "意味が合わない", "計画はこのあとの文に出てくる"), ("④", "storms あらし", "×", "意味が合わない", "")], head=("", "選択肢の意味", "", "理由")) +
 miss("文章全体が「雲を読む」話。代名詞は、入れて意味が通るかで確かめる。"))

q7 = qcard(7, "問7", "", "本文と合う英文",
 prob("本文の内容と一致するもの。" + chl("① To look at the clouds is the only way to understand the weather.", "② If cirrus clouds become thick and move lower, it is going to be fine.",
      "③ If cumulus clouds get smaller, it will soon rain.", "④ A sudden cool breeze and a dark thundercloud tell us that a storm is coming.")) +
 askline("選択肢のキーワード（only way ／ cirrus thick ／ cumulus smaller ／ breeze）を本文でさがす。") +
 link(7, [("a storm is coming", "あらしが来る", "a storm is going to happen", "あらしが起きる")]) +
 ans("④") +
 ox([("①", "雲を見るのが天気を知る<b>ただ1つの</b>方法", "×", "本文と逆", "one of them（方法の1つ）"),
     ("②", "巻雲があつく低くなると晴れる", "×", "本文と逆", "rain is on the way（雨が近い）"),
     ("③", "積雲が<b>小さく</b>なると雨が降る", "×", "本文と逆", "get bigger（大きくなる）と雨"),
     ("④", "冷たい風と暗いかみなり雲 → あらしが来る", "○", "○", "a sudden cool breeze … a storm is going to happen")]) +
 miss("only（ただ1つの）・smaller など、1語だけ本文とちがう選択肢に注意。"))

D5 = dict(n=5, title="長文読解（説明文：雲と天気）", pt="", head=ASK + W + P, qs=[q1, q2, q3, q4, q5, q6, q7])
