# -*- coding: utf-8 -*-
from common import *

ASK1 = asklist([
    (1, "メグが早めに発表の準備をしている理由", "発表の日より前にあること"),
    (2, "メグが発表で扱いたい問題", "My topic is ～ と want to talk about"),
    (3, "メグがジョンに助けを求めていること", "I don't know ～（わからない）"),
    (4, "発表をどのように始めるべきか", "First（まず）のあと"),
    (5, "導入の後、理由をどう話すべきか", "Then（それから）のあと"),
    (6, "最後に何を話すべきか", "In the end（最後に）のあと"),
    (7, "ジョンのメールを受け取ってから発表まで何週間", "ジョンのメールの日付と発表の日"),
    (8, "もっとアイデアが必要なとき、メグはどうする", "If you need more ideas"),
])

W1 = words([
    ("prepare", "プリペア", "準備する"), ("presentation", "プレゼンテイション", "発表"), ("advice", "アドヴァイス", "助言"),
    ("report", "リポート", "レポート"), ("topic", "タピック", "テーマ"), ("climate change", "クライメット チェインジ", "気候変動"),
    ("planet", "プラネット", "惑星・地球"), ("pollution", "ポルーション", "汚染"), ("factory", "ファクトリィ", "工場"),
    ("storm", "ストーム", "嵐"), ("put ～ together", "トゥゲザァ", "～をまとめる"), ("in advance", "アドヴァンス", "前もって"),
    ("introduction", "イントロダクション", "導入（はじめの部分）"), ("reason", "リーズン", "理由・原因"), ("list", "リスト", "ならべる"),
    ("release", "リリース", "放出する"), ("melt", "メルト", "とける"), ("solution", "ソルーション", "解決策"),
])

def m(n, who, en_, ja):
    return sl(en_, ja, spk=f"{who}{n}")

P1 = passage("本文（メグとジョンのEメール）",
 sl("Meg is working on a school project / and needs to prepare a presentation.", "メグは学校の課題に取り組んでいて / 発表の準備をする必要があります。") +
 sl("She feels worried about this, / so she emails her friend John / for advice.", "彼女はそれが心配で / 友達のジョンにメールを送ります / 助言を求めて。") +
 para("メグのメール　Subject: Need Help with My Project（件名：課題を手伝って）　Friday, September 20th（9月20日金曜日）") +
 m("❶", "メグ", "Hi John, / I hope you are good.", "こんにちはジョン、 / 元気だといいな。") +
 sl("I'm writing / because I need help / with my school project.", "メールを書いているのは / 助けが必要だからです / 学校の課題で。") +
 sl("[[1:My presentation is on Friday, November 8th,]] / [[1:and I have to give my report to my teacher]] / [[1:two weeks before that.]]",
    "発表は11月8日金曜日で、 / 先生にレポートを出さないといけません / その2週間前に。") +
 sl("[[2:My topic is climate change,]] / and I want to talk about / how it hurts our planet.", "テーマは気候変動で、 / 話したいです / それがどう地球を傷つけるかを。") +
 sl("I will explain why it happens, / [[2:like pollution from factories and cars.]]", "それがなぜ起こるかを説明します / 工場や車からの汚染のような。") +
 sl("I also want to talk about / what happens because of these things, / [[2:like warmer weather and big storms.]]", "話したいこともあります / それらのせいで何が起こるか / 暖かい天気や大きな嵐のような。") +
 m("❷", "メグ", "I found some information, / [[3:but I don't know how to put it together]] / [[3:in one talk.]]", "情報をいくつか見つけたけど、 / それをどうまとめればいいかわかりません / 1つの話に。") +
 sl("Do you have any ideas / on how I can do it?", "何かアイデアはありますか / どうすればできるかについて。") +
 sl("Also, / if you have more information, / that would be very helpful.", "それと、 / もっと情報があれば / とても助かります。") +
 m("❸", "メグ", "Thank you so much in advance! / Best, Meg", "前もって本当にありがとう！ / メグより") +
 para(mk("ジョンのメール　Subject: Ideas for Your Presentation（件名：発表のアイデア）　[[7:Friday, October 4th]]（10月4日金曜日）")) +
 m("❶", "ジョン", "Hi Meg, / It's good to hear from you!", "こんにちはメグ、 / 連絡をもらえてうれしいよ！") +
 sl("Your project on climate change / sounds great.", "気候変動についての課題は / すばらしいね。") +
 sl("I have some ideas / to help you.", "アイデアがあるよ / 君を助けるための。") +
 m("❷", "ジョン", "[[4:First, start with a short introduction.]]", "まず、短い導入から始めよう。") +
 sl("[[4:You can say what climate change is]] / [[4:and why it is important.]]", "気候変動とは何かを言えばいい / そしてなぜそれが大切かを。") +
 sl("[[5:Then, talk about the reasons.]]", "それから、原因について話そう。") +
 sl("[[5:Don't just list them;]] / [[5:explain how each one makes things worse.]]", "ただならべるだけではだめ。 / それぞれがどう状況を悪くするかを説明しよう。") +
 sl("For example, / \"Pollution from cars and factories / releases bad gases in the air, / and it makes the Earth hotter.\"", "たとえば、 / 「車や工場からの汚染は / 空気中に悪いガスを出し、 / 地球を暑くする」。") +
 m("❸", "ジョン", "Next, / when you talk about what happens, / [[5:connect it to the reasons.]]", "次に、 / 何が起こるかを話すときは / それを原因とつなげよう。") +
 sl("For example, / \"Because of these gases, / the Earth gets warmer.", "たとえば、 / 「これらのガスのせいで / 地球は暖かくなる。") +
 sl("This makes ice melt / and can cause big storms.\"", "これが氷をとかし / 大きな嵐を起こすこともある」。") +
 sl("This way, / people will see / how it is all connected.", "こうすれば、 / 聞く人はわかるよ / 全部がどうつながっているかが。") +
 m("❹", "ジョン", "[[6:In the end,]] / [[6:you can talk about some solutions,]] / such as using clean energy, / planting trees, / and making less trash.", "最後に、 / 解決策について話すといい / クリーンエネルギーを使う、 / 木を植える、 / ごみを減らす、などの。") +
 m("❺", "ジョン", "I hope this helps! / [[8:If you need more ideas,]] / [[8:just let me know.]] / Best regards, John", "役に立つといいな！ / もっとアイデアが必要なら / 知らせてね。 / ジョンより") +
 note("〔注〕release 放出する／melt 溶ける"),
 how="英文はスラッシュ（／）で区切り、下に訳。❶❷…は段落の番号。色のついたところが答えの根拠（問の色と同じ）。")

def P(t):
    return prob(t)

q1 = qcard(1, "(1)", "", "理由は「しなければならないこと」から読む",
 P("メグが早めに発表の準備をしている理由は何ですか。次のア～エの中から1つ選び、記号で答えなさい。<br>" + en("ア Because she has to give a present to her teacher.<br>イ Because she needs to hand in her report to the teacher.<br>ウ Because she wants to change her topic.<br>エ Because she has another project at the same time.")) +
 askline("発表の日（11月8日）<b>より前に</b>、しなければならないことは何か。") +
 link(1, [("hand in her report to the teacher", "先生にレポートを提出する", "I have to give my report to my teacher two weeks before that", "その2週間前に先生にレポートを出さないといけない")]) +
 bub("発表より<b>2週間も前</b>にレポートのしめ切りがある → だから早めに準備している。give my report ＝ hand in her report（提出する）。") +
 ans("イ") +
 ox([("ア", "先生にプレゼントをわたさないといけない", "×", "ない", "give するのは report。present ではない"),
     ("イ", "先生にレポートを提出する必要がある", "○", "○", "give my report to my teacher two weeks before that"),
     ("ウ", "テーマを変えたい", "×", "ない", "テーマは気候変動で決まっている"),
     ("エ", "同時に別の課題がある", "×", "ない", "別の課題の話はない")]) +
 miss("give という語が同じなのでアを選びやすい。本文で give するのは present（プレゼント）ではなく report（レポート）。"))

q2 = qcard(2, "(2)", "", "テーマ（topic）を探す",
 P("メグが発表で扱いたい問題は何ですか。次のア～エの中から1つ選び、記号で答えなさい。<br>" + en("ア The cost of renewable energy　イ How to reduce waste at home<br>ウ The effects of pollution on weather　エ The development of electric cars")) +
 askline("メグの発表のテーマ。My topic is ～ と、話したいこと（want to talk about）を見る。") +
 link(2, [("pollution", "汚染（原因）", "like pollution from factories and cars", "工場や車からの汚染（なぜ起こるか）"),
          ("weather", "天気（起こること）", "like warmer weather and big storms", "暖かい天気や大きな嵐（何が起こるか）")]) +
 steps([("原因と結果をつなげる。", chunks([("pollution", "原因：汚染", 1), ("→", "", 0), ("warmer weather / big storms", "結果：天気が変わる", 4)])),
        "「汚染」が「天気」に影響する話 → ウ。effect ＝ 影響。"], cap="答えの見つけ方") +
 ans("ウ") +
 ox([("ア", "再生可能エネルギーの費用", "×", "ない", "cost（費用）の話はない"),
     ("イ", "家でごみを減らす方法", "×", "一部", "less trash は最後の解決策の1つだけ"),
     ("ウ", "汚染が天気にあたえる影響", "○", "○", "pollution → warmer weather and big storms"),
     ("エ", "電気自動車の開発", "×", "ない", "electric cars は出てこない")]) +
 miss("イの「ごみ」は❹の making less trash にあるが、それは解決策の例の1つで、テーマではない。"))

q3 = qcard(3, "(3)", "", "「助けてほしいこと」は「わからない」の文を探す",
 P("メグがジョンに助けを求めていることは何ですか。次のア～エの中から1つ選び、記号で答えなさい。<br>ア 発表の題材を決めること　イ 集めた情報をまとめること<br>ウ 話すための原稿を書くこと　エ 工場見学を報告すること") +
 askline("メグが「<b>わからない</b>」と言っていること。") +
 link(3, [("集めた情報をまとめる", "", "I found some information, but I don't know how to put it together", "情報を見つけたけど、どうまとめればいいかわからない")]) +
 bub("put ～ together ＝「～をまとめる」。it は some information（見つけた情報）。") +
 ans("イ") +
 ox([("ア", "発表の題材を決める", "×", "逆", "My topic is climate change（もう決まっている）"),
     ("イ", "集めた情報をまとめる", "○", "○", "I don't know how to put it together"),
     ("ウ", "話すための原稿を書く", "×", "ない", "原稿の話はない"),
     ("エ", "工場見学を報告する", "×", "ない", "factories は汚染の原因として出るだけ")]))

q4 = qcard(4, "(4)", "", "First（まず）のあとを読む",
 P("メグは発表をどのように始めるべきですか。次のア～エの中から1つ選び、記号で答えなさい。<br>ア 簡単な自己紹介から始める　イ 解決する方法を説明する<br>ウ 聞き手に問題を投げかける　エ 主題とその重要性を説明する") +
 askline("発表の「<b>始め方</b>」。ジョンのメールの順番の語 First → Then → Next → In the end のうち、<b>First</b> のあと。") +
 link(4, [("主題", "", "what climate change is", "気候変動とは何か"),
          ("その重要性", "", "why it is important", "なぜそれが大切か")]) +
 steps([("ジョンのメールは順番の語で4つに分かれている。", chunks([("First", "まず：導入", 4), ("Then", "それから：原因", 0), ("Next", "次に：起こること", 0), ("In the end", "最後に：解決策", 0)]))], cap="答えの見つけ方") +
 ans("エ") +
 ox([("ア", "簡単な自己紹介から始める", "×", "ちがう", "introduction は発表の「導入」。自己紹介ではない"),
     ("イ", "解決する方法を説明する", "×", "時", "解決策は In the end（最後）"),
     ("ウ", "聞き手に問題を投げかける", "×", "ない", "本文にない"),
     ("エ", "主題とその重要性を説明する", "○", "○", "what climate change is and why it is important")]) +
 miss("introduction を「自己紹介」と考えない。ここでは発表の「導入（はじめの部分）」。"))

q5 = qcard(5, "(5)", "", "Don't just ～（ただ～するだけではだめ）",
 P("メグは導入の後、その理由について述べる時、どのように話すべきですか。次のア～エの中から1つ選び、記号で答えなさい。<br>" + en("ア By showing how each cause leads to an effect<br>イ By listing them separately without explanation<br>ウ By focusing on how to solve this problem<br>エ By discussing the history of each cause in detail")) +
 askline("導入の次（<b>Then</b>）に、原因（reasons）をどう話すか。") +
 link(5, [("how each cause leads to an effect", "それぞれの原因がどう結果につながるか", "explain how each one makes things worse / connect it to the reasons", "それぞれがどう状況を悪くするか説明／原因とつなげる")]) +
 bub("cause ＝ 原因、effect ＝ 結果・影響、lead to ～ ＝ ～につながる。「ただならべるだけ（list）はだめ」と言っている。") +
 ans("ア") +
 ox([("ア", "原因がどう結果につながるかを示す", "○", "○", "explain how each one makes things worse"),
     ("イ", "説明なしで別々にならべる", "×", "逆", "Don't just list them"),
     ("ウ", "解決のしかたに集中する", "×", "時", "解決策は最後（In the end）"),
     ("エ", "原因の歴史をくわしく話す", "×", "ない", "history の話はない")]) +
 miss("list（ならべる）が本文にあるのでイを選びやすい。本文は Don't just list them（ただならべるのはだめ）。"))

q6 = qcard(6, "(6)", "", "In the end（最後に）のあとを読む",
 P("メグは最後に何を話すべきですか。次のア～エの中から1つ選び、記号で答えなさい。<br>ア 気候変動の原因　イ ここ数年のデータ　ウ 気候変動の解決策　エ 参加者への感謝") +
 askline("「最後に」＝ <b>In the end</b> のあと。") +
 link(6, [("最後に", "", "In the end, you can talk about some solutions", "最後に、解決策について話すといい")]) +
 bub("solution ＝「解決策」。such as ～（～など）のあとは解決策の例（クリーンエネルギー・木を植える・ごみを減らす）。") +
 ans("ウ") +
 ox([("ア", "気候変動の原因", "×", "時", "原因は Then（2番目）"),
     ("イ", "ここ数年のデータ", "×", "ない", "data は出てこない"),
     ("ウ", "気候変動の解決策", "○", "○", "In the end … solutions"),
     ("エ", "参加者への感謝", "×", "ない", "本文にない")]))

q7 = qcard(7, "(7)", "", "2つの日付から週の数を数える",
 P("メグがジョンのメールを受け取ってから発表当日まで、あとどれくらいありますか。次のア～エの中から1つ選び、記号で答えなさい。<br>" + en("ア 2 weeks　イ 3 weeks　ウ 4 weeks　エ 5 weeks")) +
 askline("<b>ジョンのメールの日</b>から<b>発表の日</b>まで何週間か。") +
 link(7, [("ジョンのメールを受け取った日", "", "Friday, October 4th", "10月4日（金）"),
          ("発表当日", "", "My presentation is on Friday, November 8th", "11月8日（金）")]) +
 steps([("どちらも<b>金曜日</b> → 7日ずつ数えると、ちょうど何週間かになる。",
         chunks([("10/4", "スタート", 0), ("10/11", "1週", 1), ("10/18", "2週", 1), ("10/25", "3週", 1), ("11/1", "4週", 1), ("11/8", "5週（発表）", 4)])),
        "10月は31日まで → 10月25日の7日後は11月1日。"], cap="数え方") +
 ans("エ　5 weeks") +
 ox([("ア", "2週間", "×", "数えまちがい", ""), ("イ", "3週間", "×", "数えまちがい", ""),
     ("ウ", "4週間", "×", "数えまちがい", "11月1日で止めている"), ("エ", "5週間", "○", "○", "10/4 → 11/8")], head=("", "選択肢の意味", "", "理由")) +
 miss("メグのメールの日付（9月20日）から数えない。聞かれているのは「ジョンのメールを受け取ってから」。"))

q8 = qcard(8, "(8)", "", "let me know（知らせてね）からメグの行動を考える",
 P("さらなるアイデアが必要な場合、メグはどのような行動をとると思いますか。次のア～エの中から1つ選び、記号で答えなさい。<br>" + en("ア Visit the school library　イ Send John another email for more ideas<br>ウ Change her project topic completely　エ Ask another friend to finish it in time")) +
 askline("「もっとアイデアが必要なら」のあとに、ジョンが言っていること。") +
 link(8, [("more ideas", "もっとアイデア", "If you need more ideas, just let me know.", "もっと必要なら、知らせてね")]) +
 bub("let me know ＝「<b>私に</b>知らせて」。2人は<b>メール</b>でやりとりしている → ジョンにもう一度メールを送る。") +
 ans("イ") +
 ox([("ア", "学校の図書館に行く", "×", "ない", "library は出てこない"),
     ("イ", "ジョンにもう一度メールを送る", "○", "○", "just let me know"),
     ("ウ", "テーマを全部変える", "×", "ない", "ジョンはテーマをほめている"),
     ("エ", "別の友達に仕上げてもらう", "×", "ない", "本文にない")]))

D1 = dict(n=1, title="Eメール（メグの発表の準備）", pt="", head=ASK1 + W1 + P1, qs=[q1, q2, q3, q4, q5, q6, q7, q8])
