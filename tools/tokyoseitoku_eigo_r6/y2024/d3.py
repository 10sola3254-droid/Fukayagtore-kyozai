# -*- coding: utf-8 -*-
from common import *

ASK3 = asklist([
    (1, "Why does Kohei want to visit a temple or shrine?", "コウヘイが temples and shrines と言った発言"),
    (2, "Why does Kohei think seeing the deer … is a good idea?", "鹿の話のすぐあと"),
    (3, "When are the four members going to go shopping?", "go shopping の前後"),
    (4, "What surprised Meg about the plan?", "メグの「！」の発言"),
])

W3 = words([
    ("school trip", "スクール トリップ", "修学旅行"), ("temple", "テンプル", "寺"), ("shrine", "シュライン", "神社"),
    ("pray for ～", "プレイ", "～を祈る"), ("exam", "イグザム", "試験"), ("decide", "ディサイド", "決める"),
    ("without ～", "ウィザウト", "～なしで"), ("anywhere", "エニウェア", "どこでも"), ("Why don't we ～?", "ワイ ドウント", "～しない？"),
    ("deer", "ディア", "鹿"), ("feed", "フィード", "えさを与える"), ("souvenir", "スーヴェニア", "おみやげ"),
    ("go shopping", "ゴウ シャピング", "買い物に行く"), ("make 人 ～", "メイク", "人に～させる"), ("do well", "ドゥー ウェル", "よい成績をとる"),
])

def s(n, who, en_, ja):
    return sl(en_, ja, spk=f"{n} {who}")

P3 = passage("本文（メグとコウヘイのチャット）",
 s("❶", "Meg", "Have you chosen / where you want to go / on our school trip to Kyoto and Nara?", "もう選んだ？ / どこに行きたいか / 京都・奈良の修学旅行で。") +
 s("❷", "Kohei", "[[1:I want to go to some temples and shrines.]] / [[1:I need to pray for my exams!]]", "お寺や神社に行きたいな。 / 試験のお祈りをしないといけないんだ！") +
 s("❸", "Meg", "Oh! Me too! / Our teacher says / we must choose by tomorrow, / and Masa and Shin said / [[4:the two of us can decide without them.]] / [[4:They are happy to go anywhere.]]",
   "わあ！ 私も！ / 先生が言ってたよ / 明日までに選ばないといけないって、 / それにマサとシンが言ってた / 私たち2人で決めていいって。 / 2人はどこに行ってもいいって。") +
 s("❹", "Kohei", "That's okay. / What do you want to do?", "それでいいよ。 / 何をしたい？") +
 s("❺", "Meg", "The first day is in Nara. / [[2:Why don't we go to Nara Park and see the deer?]]", "1日目は奈良だよ。 / 奈良公園に行って鹿を見ない？") +
 s("❻", "Kohei", "[[2:We can feed them and get some fun photos.]] / How about in Kyoto / on the second day?", "えさをあげて楽しい写真がとれるね。 / 京都ではどう？ / 2日目は。") +
 s("❼", "Meg", "We should go to some famous temples and shrines. / I think Kiyomizu is the best.", "有名なお寺や神社に行くべきだね。 / 清水寺がいちばんだと思う。") +
 s("❽", "Kohei", "Nice idea, Meg. / Let's go to Kiyomizu temple / in the morning.", "いい考えだね、メグ。 / 清水寺に行こう / 午前中に。") +
 s("❾", "Meg", "We can buy some nice souvenirs there too. / How about in the afternoon? / We could go shopping. / I also want to eat some Kyoto food.", "そこですてきなおみやげも買えるね。 / 午後はどう？ / 買い物に行けるかも。 / 京都の食べ物も食べたいな。") +
 s("❿", "Kohei", "Masa and Shin love eating. / [[3:Then, after lunch,]] / [[3:we can go shopping!]]", "マサとシンは食べるのが大好きだよ。 / じゃあ、昼食のあとに / 買い物に行けるね！") +
 s("⓫", "Meg", "Hey Kohei! / [[4:We are doing everything I said!]] / [[4:You made me choose everything!]]", "ちょっと、コウヘイ！ / 私が言ったこと全部をやることになってる！ / 私に全部選ばせたのね！") +
 s("⓬", "Kohei", "If you are happy, / we will be happy!", "君が楽しければ / ぼくたちも楽しいよ！") +
 note("〔注〕pray 祈願する／feed えさを与える／souvenir おみやげ"),
 how="英文はスラッシュ（／）で区切り、下に訳。❶〜⓬は発言の番号。色のついたところが答えの根拠（問の色と同じ）。")

q1 = qcard(1, "(1)", "", "Why ～? には「理由」の発言を探す",
 prob(en("Why does Kohei want to visit a temple or shrine?<br>ア Because he wants to study about them.　イ Because he wants to do well in his tests.<br>ウ Because he wants to take some photos there.　エ Because he wants to go with their teacher.")) +
 askline("コウヘイがお寺や神社に行きたい<b>理由</b>。") +
 link(1, [("do well in his tests", "試験でよい成績をとる", "❷ I need to pray for my exams!", "試験のお祈りをしないといけない")]) +
 bub("pray for my exams（試験のことを祈る）＝ 試験でうまくいきたい ＝ <b>do well</b> in his tests と言いかえている。") +
 ans("イ") +
 ox([("ア", "お寺や神社について勉強したい", "×", "ない", "study about them とは言っていない"),
     ("イ", "試験でよい成績をとりたい", "○", "○", "❷ pray for my exams"),
     ("ウ", "そこで写真をとりたい", "×", "ちがう", "写真は鹿の話（❻）"),
     ("エ", "先生といっしょに行きたい", "×", "ない", "teacher は「明日までに選ぶ」の話")]))

q2 = qcard(2, "(2)", "", "鹿のあとのコウヘイの発言",
 prob(en("Why does Kohei think that seeing the deer in Nara Park is a good idea?<br>ア Because they can have lunch there.　イ Because they can buy some deer souvenirs there.<br>ウ Because they can take some photos of the deer.　エ Because they can eat Kyoto food with the deer.")) +
 askline("鹿を見るのがよい考えだと思う<b>理由</b>。鹿の話のすぐあとのコウヘイの発言。") +
 link(2, [("take some photos of the deer", "鹿の写真をとる", "❻ We can feed them and get some fun photos.", "鹿にえさをあげて、楽しい写真がとれる")]) +
 bub("them ＝ the deer（鹿）。get some fun photos ＝ take some photos。") +
 ans("ウ") +
 ox([("ア", "そこで昼食がとれる", "×", "ない", "昼食は2日目の京都"),
     ("イ", "鹿のおみやげが買える", "×", "ちがう", "おみやげは清水寺（❾）"),
     ("ウ", "鹿の写真がとれる", "○", "○", "❻ get some fun photos"),
     ("エ", "鹿と京都の食べ物を食べる", "×", "ちがう", "京都の食べ物は2日目")]))

q3 = qcard(3, "(3)", "", "When ～? には「いつ」の言葉を探す",
 prob(en("When are the four members going to go shopping?<br>ア On the first day in Nara.　イ After they visit the deer in Nara Park.<br>ウ Before they go to Kiyomizu Temple.　エ After they have lunch in Kyoto.")) +
 askline("4人が<b>いつ</b>買い物に行くか。") +
 link(3, [("go shopping", "買い物に行く", "❿ Then, after lunch, we can go shopping!", "じゃあ、昼食のあとに買い物に行ける")]) +
 tbl(("日", "場所", "予定"), [("1日目", "奈良", "奈良公園で鹿を見る"), ("2日目 午前", "京都", "清水寺"), (">2日目 午後", "京都", "昼食 → 買い物")]) +
 ans("エ") +
 ox([("ア", "1日目の奈良で", "×", "時", "1日目は鹿"),
     ("イ", "奈良公園で鹿を見たあと", "×", "時", "鹿のあとではない"),
     ("ウ", "清水寺に行く前", "×", "逆", "清水寺は午前、買い物は午後"),
     ("エ", "京都で昼食をとったあと", "○", "○", "❿ after lunch")]))

q4 = qcard(4, "(4)", "", "メグがおどろいた発言を探す",
 prob(en("What surprised Meg about the plan?<br>ア The four members will do all her plans.　イ She thinks the trip is too short.<br>ウ Kohei doesn't like her plans.　エ Masa and Shin want to do different things.")) +
 askline("計画について、メグを<b>おどろかせた</b>こと。") +
 link(4, [("will do all her plans", "メグの案を全部やる", "⓫ We are doing everything I said! You made me choose everything!", "私が言ったことを全部やる！ 私に全部選ばせたのね！")]) +
 bub("❸でマサとシンは「2人で決めていい・どこでもいい」と言っている。だから<b>4人</b>がメグの案を全部やる。made me choose ＝ 私に選ばせた（make ＋ 人 ＋ 動詞の原形）。") +
 ans("ア") +
 ox([("ア", "4人がメグの案を全部やる", "○", "○", "⓫ everything I said"),
     ("イ", "旅行が短すぎる", "×", "ない", "本文にない"),
     ("ウ", "コウヘイはメグの案がきらい", "×", "逆", "❽ Nice idea, Meg."),
     ("エ", "マサとシンは別のことをしたい", "×", "逆", "❸ They are happy to go anywhere.")]) +
 miss("エを選ばない。マサとシンは「どこでもいい」と言っている。"))

D3 = dict(n=3, title="チャット（メグとコウヘイの修学旅行の計画）", pt="", head=ASK3 + W3 + INTROQ + P3, qs=[q1, q2, q3, q4])
