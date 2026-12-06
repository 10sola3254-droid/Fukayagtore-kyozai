# -*- coding: utf-8 -*-
from common import *

ASK3 = asklist([
    (1, "Why does Mick want to go hiking?", "ミックが hiking と言った発言"),
    (2, "Who is Rodney?", "Rodney が出てくる発言を集める"),
    (3, "What will Linda do before they meet on Sunday?", "リンダの最後の発言"),
    (4, "What kind of movie is Mick interested in?", "ミックが映画を説明した発言"),
])

W3 = words([
    ("free", "フリー", "ひまな"), ("It's been a long time!", "ロング タイム", "ひさしぶり！"), ("go hiking", "ハイキング", "ハイキングに行く"),
    ("lose weight", "ルーズ ウェイト", "体重を減らす"), ("indoors", "インドーズ", "室内で"), ("see if ～", "スィー イフ", "～かどうか確かめる"),
    ("invite", "インヴァイト", "さそう"), ("get back", "ゲット バック", "帰ってくる"), ("travel story", "トラヴェル ストーリィ", "旅の話"),
    ("café", "キャフェイ", "カフェ"), ("have a bad time", "バッド タイム", "ひどい目にあう"), ("fishing trip", "フィシング トリップ", "つり旅行"),
    ("exciting", "イクサイティング", "わくわくする"), ("adventure", "アドヴェンチャア", "冒険"), ("in danger", "デインジャ", "危険な状態で"),
])

def s(n, who, en_, ja):
    return sl(en_, ja, spk=f"{n} {who}")

P3 = passage("本文（ミックとリンダのチャット）",
 s("❶", "Mick", "Hey, how are you? / Are you free next Sunday?", "やあ、元気？ / 次の日曜日ひま？") +
 s("❷", "Linda", "It's been a long time! / What do you want to do?", "ひさしぶり！ / 何をしたいの？") +
 s("❸", "Mick", "If the weather is good, / let's go hiking again. / [[1:I need to lose some weight!]]", "天気がよければ、 / またハイキングに行こう。 / 少し体重を減らさないと！") +
 s("❹", "Linda", "I think it's going to rain next weekend. / How about something indoors?", "次の週末は雨だと思う。 / 何か室内でするのはどう？") +
 s("❺", "Mick", "No problem. / Want to see if there are any good movies playing?", "いいよ。 / 何かいい映画をやっているか見てみる？") +
 s("❻", "Linda", "Great idea! / Can I invite my friend Rodney along? / [[2:He just got back from traveling in U.S.A.]]", "いい考え！ / 友達のロドニーもさそっていい？ / アメリカの旅行から帰ってきたばかりなの。") +
 s("❼", "Mick", "[[2:Rodney!]] / [[2:He always has great travel stories.]] / Let's meet in the café before the movie and talk. / I love his stories.", "ロドニー！ / 彼はいつもすごい旅の話をしてくれるよね。 / 映画の前にカフェで会って話そう。 / 彼の話大好き。") +
 s("❽", "Linda", "He had a bad time on his fishing trip. / He'll tell you! / What kind of movies are there out now?", "つり旅行でひどい目にあったんだって。 / 話してくれるよ！ / 今どんな映画をやってる？") +
 s("❾", "Mick", "An exciting new one is called 'Modern-day Robinson Crusoe'. / [[4:It's an adventure story about a man who is in danger.]]", "わくわくする新しい映画が『現代のロビンソン・クルーソー』っていうんだ。 / 危険な目にあう男の人の冒険の話だよ。") +
 s("❿", "Linda", "That sounds like Rodney! / He'll like that. / Okay, let's meet on Sunday afternoon / [[3:and I'll call Rodney.]]", "ロドニーみたい！ / 彼は気に入るよ。 / じゃあ、日曜日の午後に会おう / それと私がロドニーに電話するね。") +
 note("〔注〕lose weight 体重を減らす／indoors 室内で"),
 how="英文はスラッシュ（／）で区切り、下に訳。❶〜❿は発言の番号。色のついたところが答えの根拠（問の色と同じ）。")

q1 = qcard(1, "(1)", "", "Why ～? には理由の文を探す",
 prob(en("Why does Mick want to go hiking?<br>ア Because he doesn't like indoors.　イ Because he needs some exercise.<br>ウ Because Linda doesn't like movies.　エ Because the weather is good.")) +
 askline("ミックがハイキングに行きたい<b>理由</b>。") +
 link(1, [("he needs some exercise", "運動が必要", "❸ I need to lose some weight!", "少し体重を減らさないと！")]) +
 bub("体重を減らしたい ＝ <b>運動が必要</b>（exercise ＝ 運動）と言いかえている。") +
 ans("イ") +
 ox([("ア", "室内がきらい", "×", "逆", "❺ No problem.（室内でもいい）"),
     ("イ", "運動が必要", "○", "○", "❸ I need to lose some weight!"),
     ("ウ", "リンダが映画をきらい", "×", "逆", "❻ Great idea!"),
     ("エ", "天気がよい", "×", "ちがう", "If（もし～なら）の条件で、理由ではない")]) +
 miss("weather is good が本文にあるのでエを選びやすい。If（もし～なら）がついていて、しかも❹で雨の予報。"))

q2 = qcard(2, "(2)", "", "Rodney が出てくる発言を集める",
 prob(en("Who is Rodney?<br>ア Their friend who just returned.　イ Linda's friend who loves movies too.<br>ウ Their friend from Australia.　エ Mick's friend who tells great stories.")) +
 askline("ロドニーが<b>だれか</b>。Rodney が出てくる発言を全部集める。") +
 tbl(("発言", "わかること"), [("❻ my friend Rodney … He just got back from traveling in U.S.A.", "リンダの友達。アメリカから帰ったばかり"),
     ("❼ Rodney! He always has great travel stories.", "ミックもロドニーを知っている")]) +
 link(2, [("Their friend who just returned", "帰ってきたばかりの2人の友達", "❻ He just got back from traveling in U.S.A.", "アメリカの旅行から帰ってきたばかり")]) +
 bub("get back ＝ return ＝ 帰ってくる。<b>2人とも</b>知っている友達 → Their friend。") +
 ans("ア") +
 ox([("ア", "帰ってきたばかりの2人の友達", "○", "○", "❻ just got back ＋ ❼"),
     ("イ", "映画好きのリンダの友達", "×", "ない", "映画好きとは書いていない"),
     ("ウ", "オーストラリア出身の2人の友達", "×", "ない", "アメリカ旅行から帰った"),
     ("エ", "すごい話をするミックの友達", "×", "一部", "my friend Rodney はリンダの言葉。2人の友達")]))

q3 = qcard(3, "(3)", "", "会う前にリンダがすること",
 prob(en("What will Linda do before they meet on Sunday?<br>ア Call their friend.　イ Choose a movie.　ウ Go to the café.　エ Go traveling.")) +
 askline("日曜日に<b>会う前に</b>、リンダが<b>これから</b>すること（I'll ～）。") +
 link(3, [("Call their friend", "友達に電話する", "❿ let's meet on Sunday afternoon and I'll call Rodney.", "日曜日の午後に会おう。私がロドニーに電話するね")]) +
 bub("Rodney ＝ 2人の友達（their friend）。I'll ～ ＝（これから）～するね。") +
 ans("ア") +
 ox([("ア", "友達に電話する", "○", "○", "❿ I'll call Rodney"),
     ("イ", "映画を選ぶ", "×", "人", "映画を説明したのはミック"),
     ("ウ", "カフェに行く", "×", "時", "カフェは会ってから3人で行く"),
     ("エ", "旅行に行く", "×", "人", "旅行したのはロドニー")]))

q4 = qcard(4, "(4)", "", "映画の説明の文を読む",
 prob(en("What kind of movie is Mick interested in?<br>ア A film about men in danger.　イ A film about traveling.<br>ウ A movie about two people in love.　エ A movie about Robinson Crusoe.")) +
 askline("ミックが興味のある映画の<b>種類</b>（どんな話か）。") +
 steps([("ミックが映画を説明した発言を読む。", chunks([("It's an adventure story", "それは冒険の話", 0), ("about", "～についての", 0), ("a man who is in danger", "危険な目にあう男の人", 4)]))]) +
 link(4, [("A film about men in danger", "危険な目にあう男の人の映画", "❾ It's an adventure story about a man who is in danger.", "危険な目にあう男の人の冒険の話")]) +
 ans("ア") +
 ox([("ア", "危険な目にあう男の人の映画", "○", "○", "❾ a man who is in danger"),
     ("イ", "旅行の映画", "×", "ちがう", "旅行はロドニーの話"),
     ("ウ", "恋をする2人の映画", "×", "ない", "本文にない"),
     ("エ", "ロビンソン・クルーソーの映画", "×", "ちがう", "題名は『現代の』ロビンソン・クルーソー。本人の話ではない")]) +
 note("※本文は a man（1人の男の人）、選択肢アは men（複数）ですが、学校の解答はアです。"))

D3 = dict(n=3, title="チャット（ミックとリンダの日曜日の予定）", pt="", head=ASK3 + W3 + INTROQ + P3, qs=[q1, q2, q3, q4])
