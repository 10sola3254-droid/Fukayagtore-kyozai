# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "（㋐）Plastic is（　）in the stomachs", "プラスチックは「見つける」側か「見つけられる」側か"),
    (2, "（㋑）道にごみを捨てるのは～だ", "前の文 not managed properly"),
    (3, "下線部㋒ decided to stop … imports の意味", "stop ＝ やめる"),
    (4, "下線部㋓ To stop と同じ使い方の不定詞", "「～するために」かどうか"),
    (5, "（A）（B）2050年には海に～", "if … did not work together（協力しなければ）"),
    (6, "下線部㋔の並べかえ（3番目と5番目）", "日本文「私たちが使うプラスチックの量を減らし…」"),
    (7, "本文と合う日本文", "数字（60%・800万トン・90%・10）"),
])

W = words([
    ("plastic waste", "プラスティック ウェイスト", "プラスチックごみ"), ("ocean", "オウシャン", "海"), ("serious", "スィリアス", "深刻な"),
    ("wash up", "ウォッシュ アップ", "（岸に）打ち上げられる"), ("harmful", "ハームフル", "有害な"), ("creature", "クリーチャァ", "生き物"),
    ("stomach", "スタマック", "胃"), ("manage", "マニッジ", "管理する・処理する"), ("end up in ～", "エンド アップ", "最後は～に行きつく"),
    ("import", "インポート", "輸入"), ("flow into ～", "フロウ", "～に流れこむ"), ("source", "ソース", "出どころ"),
    ("route", "ルート", "道すじ"), ("drone", "ドロウン", "ドローン"), ("monitor", "モニタァ", "見張る"),
    ("reduce", "リデュース", "減らす"), ("amount", "アマウント", "量"), ("be aware of ～", "アウェア", "～に気づいている"),
])

P = passage("本文（海のプラスチックごみ）",
 para("第1段落：深刻になる海のプラスチックごみ") +
 sl("The problem of plastic waste in the ocean / has become more serious / in recent years.", "海のプラスチックごみの問題は / より深刻になっている / 近年。") +
 sl("Plastic bottles, food packages, and bags / are some of the waste / that collects in the ocean / and washes up on the beaches / around the world.", "ペットボトル・食品の包装・ふくろは / ごみの一部だ / 海に集まり / 海岸に打ち上げられる / 世界中の。") +
 sl("This waste is harmful / to the fish and other creatures in the sea.", "このごみは有害だ / 魚や海のほかの生き物にとって。") +
 sl("[[1:Plastic is ( ㋐ )]] / [[1:in the stomachs of dead dolphins, whales,]] / and so on.", "プラスチックは（㋐） / 死んだイルカやクジラの胃の中で / など。") +
 para("第2段落：ごみはどこから来るか") +
 sl("The World Wildlife Fund says / that [[7:about 60% of the eight million tons of plastic waste]] / found in oceans each year / [[7:comes from China and six Southeast Asian countries.]]", "世界野生生物基金によると / 800万トンのプラスチックごみの約60%は / 毎年海で見つかる / 中国と東南アジア6か国から来ている。") +
 sl("One reason is / that [[2:waste is not being managed properly]] / in those countries.", "理由の1つは / ごみが適切に処理されていないことだ / それらの国で。") +
 sl("[[2:It is ( ㋑ ) for people]] / [[2:to throw their waste in the streets]] / or to burn it.", "人々にとって（㋑）だ / 道にごみを捨てるのは / または燃やすのは。") +
 sl("This waste ends up in rivers.", "このごみは最後は川に行きつく。") +
 sl("The rivers then carry it / to the ocean.", "そして川がそれを運ぶ / 海へ。") +
 sl("However, / not all of the waste is created / in those countries.", "しかし / ごみのすべてがつくられているわけではない / それらの国で。") +
 sl("For many years, / the U.S., Europe, and Japan / sent its plastic waste to China.", "長い間 / アメリカ・ヨーロッパ・日本は / プラスチックごみを中国に送っていた。") +
 sl("China [[3:<u>decided to stop plastic waste imports</u>]] / in January 2018, / so much of that waste / was then sent to other Asian countries.", "中国はプラスチックごみの輸入をやめることに決めた / 2018年1月に / だからそのごみの多くは / ほかのアジアの国へ送られるようになった。") +
 sl("Environmental organizations have found / that waste is being illegally thrown away / in many of those countries.", "環境団体はわかっている / ごみが違法に捨てられていることが / それらの国の多くで。") +
 para("第3段落：どこから流れてくるかを調べる") +
 sl("[[4:<u>To stop</u> plastic waste]] / [[4:from going into the ocean,]] / we have to know / where it is coming from.", "プラスチックごみを止めるために / 海に入っていくのを / 知らなければならない / それがどこから来ているかを。") +
 sl("A study by a German research center found / that [[7:90% of plastic waste flows into the ocean]] / [[7:from ten major rivers.]]", "ドイツの研究所の調査でわかった / プラスチックごみの90%は海に流れこむと / 10の主要な川から。") +
 sl("It is thought / that the Mekong and Ganges rivers / are the main sources of the waste.", "考えられている / メコン川とガンジス川が / ごみのおもな出どころだと。") +
 sl("The United Nations Environment Programme (UNEP) and other organizations / have started studying the routes / of plastic waste from these rivers.", "国連環境計画（UNEP）やほかの団体は / 道すじを調べはじめた / これらの川からのプラスチックごみの。") +
 sl("They are using satellite photos and drones / to find the parts of the rivers / where waste is collecting, / and how much is there.", "彼らは衛星写真とドローンを使っている / 川の場所を見つけるために / ごみが集まっている / そしてどれだけあるかを。") +
 sl("Areas with large amounts of waste / are called hotspots.", "ごみが大量にある場所は / ホットスポットと呼ばれる。") +
 sl("The UNEP will monitor these hotspots / to stop the waste / from flowing into the ocean.", "UNEPはこれらのホットスポットを見張る / ごみを止めるために / 海に流れこむのを。") +
 sl("They will also see / where the waste is coming from.", "彼らはまた確かめる / ごみがどこから来ているかを。") +
 para("第4段落：2050年の目標") +
 sl("In 2019, / [[5:the G20 set a goal / of reducing plastic ocean waste to zero]] / by 2050.", "2019年 / G20は目標を決めた / 海のプラスチックごみをゼロに減らすという / 2050年までに。") +
 sl("Some research has shown / that [[5:there would be ( A ) in the ocean / than ( B ) by 2050]] / [[5:if all countries did not work together]] / to solve the problem.", "研究によっては示されている / 海には（A）があるだろう / 2050年までに（B）より / もしすべての国が協力しなければ / 問題を解決するために。") +
 sl("[[6:We also ( have ／ reduce ／ the amount of plastic ／ to ／ use ／ we )]] / and be aware of / where our trash goes.", "私たちはまた、使うプラスチックの量を減らさなければならない / そして気づいていなければならない / ごみがどこへ行くのかに。") +
 note("〔注〕World Wildlife Fund 世界野生生物基金／properly 適切に／environmental organizations 環境団体／illegally 違法に／Mekong and Ganges rivers メコン川とガンジス川／United Nations Environment Programme 国連環境計画／satellite 衛星／G20 金融・世界経済に関する首脳会合"))

q1 = qcard(1, "問1", "", "（㋐）受け身 is found",
 prob("本文中の空欄（㋐）に入る最も適当なもの。" + ch("① find", "② finding", "③ found", "④ to find")) +
 askline("Plastic <b>is</b>（㋐）。プラスチックは「見つける」側か「<b>見つけられる</b>」側か。") +
 steps(["前に be動詞 <b>is</b> がある。", "プラスチックは（人に）<b>見つけられる</b> → 受け身 ＝ is ＋ 過去分詞 <b>found</b>（find － found － found）。"], cap="2つの手がかり") +
 ans("③　found") +
 ox([("①", "find（原形）", "×", "形が合わない", "is find とは言わない"), ("②", "finding", "×", "形が合わない", "プラスチックが何かを見つけていることになる"),
     ("③", "found（過去分詞）", "○", "○", "is found ＝ 見つけられる"), ("④", "to find", "×", "形が合わない", "「プラスチックは見つけることだ」になる")], head=("", "選択肢", "", "理由")) +
 miss("主語が「もの」で be動詞のあとに動詞が来たら、まず受け身（be ＋ 過去分詞）を考える。"))

q2 = qcard(2, "問2", "", "（㋑）道にごみを捨てるのは「ふつう」",
 prob("本文中の空欄（㋑）に入る最も適当なもの。" + ch("① common", "② difficult", "③ impossible", "④ necessary")) +
 askline("ごみが適切に処理されていない国では、道にごみを捨てるのは（㋑）だ。") +
 link(2, [("It is ( ㋑ ) for people to throw their waste in the streets", "道にごみを捨てるのは（㋑）だ", "waste is not being managed properly", "ごみが適切に処理されていない（前の文）")]) +
 bub("適切に処理されていない理由として「捨てるのが<b>ふつう</b>（よくあること）」がつながる。") +
 ans("①　common") +
 ox([("①", "common ふつうの・よくある", "○", "○", "not managed properly とつながる"), ("②", "difficult むずかしい", "×", "逆", "むずかしいなら捨てない"),
     ("③", "impossible 不可能な", "×", "逆", "できないなら捨てられない"), ("④", "necessary 必要な", "×", "話に合わない", "捨てる必要があるとは書いていない")], head=("", "選択肢の意味", "", "理由")) +
 miss("It is ～ for 人 to … ＝「人にとって…するのは～だ」の形。"))

q3 = qcard(3, "問3", "", "decided to stop … imports の意味",
 prob("下線部㋒が表す意味。" + ch("① ごみの輸入を受け入れた", "② ごみの輸入を禁じた", "③ ごみの輸入を検討した", "④ ごみの輸入を始めた")) +
 askline("decided to <b>stop</b> plastic waste imports ＝ プラスチックごみの輸入を<b>やめる</b>ことに決めた。") +
 link(3, [("ごみの輸入を禁じた", "", "decided to stop plastic waste imports", "プラスチックごみの輸入をやめることに決めた")]) +
 bub("次の文「だからごみは<b>ほかの</b>アジアの国へ送られた」→ 中国が受け取らなくなったことがわかる。") +
 ans("②") +
 ox([("①", "受け入れた", "×", "逆", "stop ＝ やめる"), ("②", "禁じた", "○", "○", "stop … imports ＋ ほかの国へ送られた"),
     ("③", "検討した", "×", "意味が合わない", "decided ＝ 決めた（考えただけではない）"), ("④", "始めた", "×", "逆", "それまでも送られていた")]) +
 miss("import ＝ 輸入（外から入れる）。反対は export（輸出）。"))

q4 = qcard(4, "問4", "", "不定詞の使い方（～するために）",
 prob("下線部㋓ To stop と同じ用法の不定詞を含む文。" + chl("① I'm very thirsty. Please give me something cold <u>to drink</u>.", "② It is impossible <u>to know</u> what will happen in the future.",
      "③ My brother always gets up early <u>to walk</u> the dog before breakfast.", "④ My father's new job is <u>to teach</u> children English.")) +
 askline("<b>To stop</b> plastic waste …, we have to know … ＝「ごみを止める<b>ために</b>、知らなければならない」。") +
 tbl(["使い方", "意味", "見分け方"], [[">副詞のように使う", "～するために", "動作（gets up など）の<b>目的</b>"], ["形容詞のように使う", "～するための", "名詞（something）の<b>すぐ後ろ</b>"], ["名詞のように使う", "～すること", "It is ～ to … ／ is の後ろ"]]) +
 ans("③　… gets up early to walk the dog …") +
 ox([("①", "何か冷たい<b>飲む</b>もの", "×", "使い方がちがう", "something を説明（～するための）"), ("②", "未来を<b>知ること</b>は不可能だ", "×", "使い方がちがう", "It is ～ to …（～すること）"),
     ("③", "犬を散歩させる<b>ために</b>早起きする", "○", "○", "早起きの目的（～するために）"), ("④", "新しい仕事は英語を<b>教えること</b>", "×", "使い方がちがう", "is ＋ to ～（～すること）")], head=("", "選択肢の訳", "", "理由")) +
 miss("文の最初の To ～, は「～するために」が多い。「なぜ？」と聞いて答えになれば「ために」。"))

q5 = qcard(5, "問5", "", "（A）（B）協力しなければどうなるか",
 prob("本文中の空欄（A）（B）に入る語（句）の組み合わせ。<br>" + en("there would be ( A ) in the ocean than ( B ) by 2050 if all countries did not work together") + chl("① A：bigger fish ― B：trash", "② A：bigger trash ― B：fish", "③ A：more fish ― B：trash", "④ A：more trash ― B：fish")) +
 askline("<b>協力しなければ</b>（did not work together）起こる<b>悪いこと</b>。") +
 link(5, [("if all countries did not work together", "すべての国が協力しなければ", "reducing plastic ocean waste to zero", "海のプラスチックごみをゼロに（目標）", "⇔", "条件", "前の文の目標")]) +
 steps(["協力しない → ごみは減らない → 悪いこと ＝ ごみ（trash）が<b>ふえる</b>。",
        "there would be（ある）は「量・数」の話 → <b>more</b>（より多く）。bigger（より大きい）は大きさの話。",
        "more trash in the ocean than fish ＝ 海には魚より<b>ごみが多い</b>。"], cap="答えの決め方") +
 ans("④　A：more trash ― B：fish") +
 ox([("①", "魚がごみより大きい", "×", "意味が合わない", "大きさの話ではない"), ("②", "ごみが魚より大きい", "×", "意味が合わない", "there would be は量の話"),
     ("③", "魚がごみより多い", "×", "逆", "それならよいこと。協力しない場合の話と合わない"), ("④", "ごみが魚より多い", "○", "○", "協力しない → ごみがふえる")]) +
 miss("if のあとが「協力し<b>ない</b>」なので、前半は<b>悪い結果</b>になる。"))

q6 = qcard(6, "問6", "", "並べかえ（3番目と5番目）",
 prob("下線部㋔を日本語に合うように（　）内の語（句）を並べかえるとき、3番目と5番目にくるもの。<br>「また、私たちが使うプラスチックの量を減らし、…自覚しなければならない」<br>"
      + en("We also ( 1 have　2 reduce　3 the amount of plastic　4 to　5 use　6 we ) and be aware of where our trash goes.") + ch("① 2－5", "② 2－6", "③ 3－4", "④ 5－6")) +
 askline("「～しなければならない」＝ have to。「私たちが使う」は「量」の後ろから説明する。") +
 steps([("「減らさなければならない」＝ have to reduce", chunks([("We also", "私たちはまた", 0), ("have", "1", 2), ("to", "4", 2), ("reduce", "2 減らす", 2)])),
        ("「私たちが使うプラスチックの量」＝ 名詞の後ろに〈主語 ＋ 動詞〉をつなぐ", chunks([("the amount of plastic", "3 プラスチックの量", 1), ("we", "6 私たちが", 4), ("use", "5 使う", 4)])),
        ("全部並べてから数える：have(1) to(2) {{reduce}}(3) the amount of plastic(4) {{we}}(5) use(6)", None)]) +
 ans("②　2－6", "We also have to reduce the amount of plastic we use …") +
 miss("「私たちが使う」は「量」の<b>後ろ</b>（the amount of plastic we use）。we use を前に置かない。"))

q7 = qcard(7, "問7", "", "本文と合う日本文（数字に注意）",
 prob("本文の内容と一致するもの。<br>① 800万トンのプラスチックごみは中国と東南アジア諸国で生み出されている。<br>② 日本は自国のごみのすべてを国内で処理している。<br>③ 東南アジアの環境団体は違法に捨てられるごみの管理を引き受けている。<br>④ ある研究によれば、プラスチックごみの大半は10の主要な川から海に流れ込んでいる。") +
 askline("選択肢の<b>数字</b>や<b>だれが何をした</b>を本文とくらべる。") +
 link(7, [("プラスチックごみの大半は10の主要な川から", "", "90% of plastic waste flows into the ocean from ten major rivers", "プラスチックごみの90%は10の主要な川から海に流れこむ")]) +
 ans("④") +
 ox([("①", "800万トンが中国・東南アジアで生まれる", "×", "一部だけ合う", "800万トンの<b>約60%</b>（about 60% of …）"),
     ("②", "日本はごみを全部国内で処理している", "×", "本文と逆", "日本もごみを中国に送っていた"),
     ("③", "環境団体がごみの管理を引き受けている", "×", "本文にない", "違法に捨てられていることを「把握している」だけ"),
     ("④", "大半は10の主要な川から海に流れこむ", "○", "○", "90% … from ten major rivers")]) +
 miss("①は数字の 800万トン は本文にあるが、60% がぬけている。数字のまわりの言葉まで読む。"))

D5 = dict(n=5, title="長文読解（説明文：海のプラスチックごみ）", pt="", head=ASK + W + P, qs=[q1, q2, q3, q4, q5, q6, q7])
