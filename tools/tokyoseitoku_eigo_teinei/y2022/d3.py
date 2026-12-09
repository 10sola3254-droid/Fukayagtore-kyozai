# -*- coding: utf-8 -*-
from ts import *

PM = [("❶〜❷", "ミック：次の日曜ひま？ リンダ：ひさしぶり！何したい？"),
      ("❸〜❹", "ミック：天気がよければハイキング。体重を減らさないと！ リンダ：雨みたい。室内は？"),
      ("❺〜❼", "ミック：映画は？ リンダ：友達のロドニーも呼んでいい？アメリカ旅行から帰ったばかり。ミック：ロドニー！いつも旅の話がおもしろい。映画の前にカフェで"),
      ("❽〜❾", "リンダ：つり旅行でひどい目に。どんな映画がある？ ミック：『現代のロビンソン・クルーソー』。危険な目にあう男の冒険"),
      ("❿", "リンダ：ロドニーみたい！日曜の午後に会おう。私がロドニーに電話する")]

QW = dt(["質問の最初", "意味", "答えるもの"], [["Why ～?", "なぜ？", "理由"], ["Who is ～?", "～はだれ？", "その人の説明"], ["What will ～ do?", "何をする？", "これからすること（I'll ～）"], ["What kind of ～?", "どんな種類の？", "説明の文"]])

HEAD = head(3, "チャット（ミックとリンダの日曜日の予定）",
    "<b>ミック</b>と<b>リンダ</b>が日曜日の予定をチャットで決めている。雨なので<b>映画</b>に変え、友達の<b>ロドニー</b>もさそうことになった。",
    [("(1)", "ミックがハイキングしたい理由", 2), ("(2)", "ロドニーはだれ？", 3), ("(3)", "会う前にリンダがすること", 2), ("(4)", "ミックが興味のある映画", 2)],
    extra=dougu("質問の最初の言葉で、答えるものが決まる", QW) + dougu("チャットの地図（日本語で）", pmap(PM, set(), "")))

q1 = card(3, 1, "ミックがハイキングしたい理由",
 en("Why does Mick want to go hiking?<br>ア Because he doesn't like indoors.　イ Because he needs some exercise.<br>ウ Because Linda doesn't like movies.　エ Because the weather is good."),
 "<b>Why</b> ＝ 理由。ミックが hiking と言った発言の<b>すぐあと</b>を見る。",
 ("言いかえ", dt(["本文", "選択肢"], [["lose some weight（体重を減らす）", "<span class='r'>need some exercise</span>（運動が必要）"]])),
 ("❸の hiking に印をつける。", "理由は同じ発言の中にある。"),
 [("❸ を1語ずつ", pmap(PM, 1) + wg("~If the weather is good,|let's go hiking again.|!I need to lose some weight!", "天気がよければ|またハイキングに行こう|体重を少し減らさないと！", "天気がよければハイキングに行こう。体重を減らさないと！", spk="❸ミック")),
  ("選択肢を消す", ox([("ア", "室内がきらい", "×", "逆", "❺ No problem."), ("イ", "運動が必要", "○", "○", "lose some weight"), ("ウ", "リンダが映画ぎらい", "×", "逆", "❻ Great idea!"), ("エ", "天気がよい", "×", "ちがう", "If（もし）の条件。理由ではない")]))],
 "イ", ["If the weather is good から エ にする。→ If は「もし～なら」。天気がよいとは言っていない（❹ 雨）。"])

q2 = card(3, 2, "ロドニーはだれ？",
 en("Who is Rodney?<br>ア Their friend who just returned.　イ Linda's friend who loves movies too.<br>ウ Their friend from Australia.　エ Mick's friend who tells great stories."),
 "<b>Rodney</b> が出てくる発言を全部集めて、わかることを表にする。",
 ("言いかえ", dt(["本文", "選択肢"], [["get back（帰ってくる）", "<span class='r'>return</span>"], ["2人とも知っている友達", "<span class='r'>Their friend</span>（2人の友達）"]])),
 ("❻❼で Rodney に印をつける。", "リンダの友達で、ミックも知っている。"),
 [("Rodney の発言", pmap(PM, 2) + wg("Can I invite|^my friend Rodney|along?", "さそっていい？|友達のロドニーを|いっしょに", "友達のロドニーもさそっていい？", spk="❻リンダ") +
   wg("He|!just got back|from traveling in U.S.A.", "彼は|帰ってきたばかり|アメリカの旅行から", "アメリカの旅行から帰ってきたばかり。", spk="❻リンダ") +
   wg("^Rodney!|He always has|great travel stories.", "ロドニー！|彼はいつも持っている|すごい旅の話を", "ロドニー！いつも旅の話がおもしろいよね。", spk="❼ミック")),
  ("選択肢を消す", ox([("ア", "帰ってきたばかりの2人の友達", "○", "○", "just got back"), ("イ", "映画好きのリンダの友達", "×", "ない", ""), ("ウ", "オーストラリア出身", "×", "ない", "アメリカ旅行"), ("エ", "ミックの友達", "×", "一部", "my friend はリンダの言葉")]))],
 "ア", ["great travel stories からエにする。→ my friend Rodney と言ったのはリンダ。2人の友達。"])

q3 = card(3, 3, "会う前にリンダがすること",
 en("What will Linda do before they meet on Sunday?<br>ア Call their friend.　イ Choose a movie.　ウ Go to the café.　エ Go traveling."),
 "リンダの<b>最後の発言</b>で、<b>I'll ～</b>（これから～するね）をさがす。",
 ("I'll ＝ I will（これから～する）", tiles([("I'll", "私は～するね", 4), ("call", "電話する", 1), ("Rodney", "＝ 2人の友達", 2)])),
 ("❿の I'll に印をつける。", "これからすることは will のあとにある。"),
 [("❿ を1語ずつ", pmap(PM, 4) + wg("let's meet|on Sunday afternoon|!and I'll call|^Rodney.", "会おう|日曜日の午後に|そして電話するね|ロドニーに", "日曜の午後に会おう。私がロドニーに電話するね。", spk="❿リンダ")),
  ("選択肢を消す", ox([("ア", "友達に電話する", "○", "○", "I'll call Rodney"), ("イ", "映画を選ぶ", "×", "人", "映画を言ったのはミック"), ("ウ", "カフェに行く", "×", "時", "会ってから3人で"), ("エ", "旅行に行く", "×", "人", "旅行したのはロドニー")]))],
 "ア", ["カフェ（ウ）にする。→ カフェは会ったあと。会う<b>前</b>にするのは電話。"])

q4 = card(3, 4, "ミックが興味のある映画",
 en("What kind of movie is Mick interested in?<br>ア A film about men in danger.　イ A film about traveling.<br>ウ A movie about two people in love.　エ A movie about Robinson Crusoe."),
 "ミックが映画を<b>説明した文</b>（It's ～ about …）を読む。",
 ("in danger ＝ 危険な状態で", tiles([("an adventure story", "冒険の話", 1), ("about", "～についての", 0), ("a man who is in danger", "危険な目にあう男の人", 4)])),
 ("❾の It's に印をつける。", "It's のあとが映画の中身の説明。"),
 [("❾ を1語ずつ", pmap(PM, 3) + wg("It's|an adventure story|about|!a man who is in danger.", "それは～だ|冒険の話|～についての|危険な目にあう男の人", "危険な目にあう男の人の冒険の話だよ。", spk="❾ミック")),
  ("選択肢を消す", ox([("ア", "危険な目にあう男の人の映画", "○", "○", "a man who is in danger"), ("イ", "旅行の映画", "×", "ちがう", "旅行はロドニー"), ("ウ", "恋の映画", "×", "ない", ""), ("エ", "ロビンソン・クルーソー本人の映画", "×", "ちがう", "『現代の』ロビンソン")]))],
 "ア", ["題名からエにする。→ 題名は『<b>現代の</b>ロビンソン・クルーソー』。本人の話ではない。"],
 note="本文は a man（1人）、アは men ですが、学校の答えはアです。")

CARDS = [HEAD, q1, q2, q3, q4]
