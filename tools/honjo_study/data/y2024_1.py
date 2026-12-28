# -*- coding: utf-8 -*-
"""DS＝書く問題のまちがいの選択肢、OS＝並べかえの英文（スラッシュ訳）、W＝大問3〜5で覚える単語、CHK＝覚えるチェッカー（熟語・連語・文法）"""
J, G = "熟語・連語", "文法"
DS = {(1, 3): ["good", "sunny", "thin"], (3, 1): ["your", "you", "mine"], (3, 2): ["popular", "young", "know"], (3, 3): ["with", "no", "if"], (3, 4): ["easy", "easiest", "difficult"]}
OS = {(1, 2): ("On these days / my family has bread / for breakfast.", "この2つの日には / 私の家族はパンを食べる / 朝食に。"),
      (4, 1): ("What do you do / after school?", "あなたは何をしますか / 放課後に。"), (4, 2): ("Have you ever been / to Hawaii?", "今までに行ったことがありますか / ハワイに。"),
      (4, 3): ("In the week / Tuesday comes / between Monday and Wednesday.", "週の中で / 火曜日は来る / 月曜日と水曜日の間に。"), (4, 4): ("The classroom is large enough / to hold the meeting.", "その教室は十分に広い / 会議を開くのに。")}
W = {3: [("yours", "あなたのもの"), ("famous", "有名な"), ("without ～", "～なしで"), ("not as ～ as …", "…ほど～ない"), ("easier", "もっとかんたんな")], 4: [("after school", "放課後に"), ("between A and B", "AとBの間に"), ("hold a meeting", "会議を開く")],
     5: [("volunteer work", "ボランティア活動"), ("hurt", "痛む"), ("sign up", "申しこむ"), ("pick up ～", "～を拾う"), ("garbage", "ごみ"), ("hand in ～", "～を提出する"), ("more important", "もっと大切な"), ("hurry", "急ぐ")]}
CHK = [
 (J, "rely on ～ の意味は？", "～にたよる", ["～をうたがう", "～に乗る", "～をさがす"], "not to rely on one source of information", "1つの情報にたよらないこと", "on とセット"),
 (J, "since then の意味は？", "それ以来ずっと", ["その前に", "そのとき急に", "だから"], "Since then he makes breakfast every Friday and Sunday.", "それ以来、父は毎週金曜と日曜に朝食を作っている。", ""),
 (J, "every other day の意味は？", "1日おきに", ["毎日", "ほかの日に", "1日中"], "My mom cooks rice every other day.", "母は1日おきにご飯を作る。", ""),
 (J, "a quarter after six は何時？", "6時15分", ["6時4分", "6時30分", "5時45分"], "It's exactly a quarter after six.", "ちょうど6時15分です。", "quarter ＝ 4分の1。1時間の4分の1は15分"),
 (J, "What's more の意味は？", "さらに・その上", ["もういらない", "それはいくら", "しかし"], "What's more, just over 10% of people don't eat breakfast.", "さらに、10％を少しこえる人が朝食を食べない。", ""),
 (J, "should have ～ の意味は？", "～するべきだったのに", ["～したかもしれない", "～したことがある", "～してもよい"], "Sou should have listened to the whole story.", "ソウは話を全部聞くべきだったのに。", "しなかったことをせめる言い方"),
 (J, "Yes and no. の意味は？", "そうでもあり、そうでもない", ["はい、そのとおり", "いいえ、ちがう", "どちらでもいいよ"], "Yes and no. I liked cleaning the park, but my back hurt.", "どちらとも言えない。そうじは好きだったけど、背中が痛かった。", ""),
 (J, "There is still time. の意味は？", "まだ時間はある", ["もう時間がない", "時間を止めて", "いま何時？"], "There is still time. I'll do it when I get to school.", "まだ時間はある。学校に着いたらやるよ。", "still ＝ まだ"),
 (J, "It is free. の意味は？（入場料の話で）", "無料だ", ["自由だ", "ひまだ", "高い"], "On some special holidays, it is free.", "特別な祝日には無料だ。", "free には「自由な・ひまな・無料の」がある"),
 (G, "Which notebook is (　)?　「あなたのもの」", "yours", ["your", "you", "you're"], "Which notebook is yours?", "どのノートがあなたのものですか。", "yours ＝ your notebook"),
 (G, "We cannot live (　) water.　「水なしでは」", "without", ["with", "no", "if"], "We cannot live without water.", "私たちは水なしでは生きられない。", ""),
 (G, "This problem is (　) than that one.", "easier", ["easy", "easiest", "more easy"], "This problem is easier than that one.", "この問題はあの問題よりかんたんだ。", "than があれば -er の形。y は i にかえる"),
 (G, "Have you ever (　) to Hawaii?", "been", ["go", "went", "be"], "Have you ever been to Hawaii?", "ハワイに行ったことがありますか。", "Have you ever been to ～?"),
 (G, "The classroom is (　) to hold the meeting.", "large enough", ["enough large", "large too", "so large"], "The classroom is large enough to hold the meeting.", "その教室は会議を開けるほど広い。", "enough は、ようすの言葉のうしろ"),
]
