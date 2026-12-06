# -*- coding: utf-8 -*-
from common import *

ASK3 = asklist([
    (1, "What are Miki and Aito deciding on?（何を決めている？）", "会話の始まりと全体の話題"),
    (2, "Why does Aito prefer the aquarium to the zoo?（なぜ水族館がいい？）", "アイトが水族館をすすめる発言"),
    (3, "What is one thing Miki plans to bring?（ミキが持っていくもの）", "bring と主語 I（ミキ）"),
    (4, "What time do they plan to meet on Saturday?（何時に会う？）", "時刻が2つ出てくる"),
])

W3 = words([
    ("free time", "フリー タイム", "ひまな時間"), ("aquarium", "アクウェアリアム", "水族館"), ("up close", "アップ クロウス", "近くで"),
    ("relax", "リラックス", "くつろぐ"), ("entrance exam", "エントランス イグザム", "入試"), ("quiet", "クワイエット", "静かな"),
    ("calming", "カーミング", "落ち着かせる"), ("atmosphere", "アトモスフィア", "雰囲気"), ("crowded", "クラウディッド", "混んでいる"),
    ("noisy", "ノイズィ", "うるさい"), ("marine life", "マリーン ライフ", "海の生き物"), ("educational", "エデュケイショナル", "教育的な"),
    ("jellyfish", "ジェリィフィッシュ", "クラゲ"), ("exhibit", "イグズィビット", "展示"), ("glowing", "グロウイング", "輝いている"),
    ("agreed", "アグリード", "賛成"), ("save energy", "セイヴ エナジィ", "体力をとっておく"), ("prefer A to B", "プリファー", "BよりAを好む"),
])

def s(n, who, en_, ja):
    return sl(en_, ja, spk=f"{n} {who}")

P3 = passage("本文（ミキとアイトのチャット）",
 s("❶", "Miki", "Hey Aito, / [[1:we have some free time this weekend.]] / [[1:Any ideas?]]", "ねえアイト、 / 今週末ひまな時間があるね。 / 何かアイデアある？") +
 s("❷", "Aito", "I'm not sure. / [[1:Maybe we could visit the aquarium?]]", "わからないな。 / 水族館に行くのはどう？") +
 s("❸", "Miki", "That sounds fun! / [[1:But I also want to go to the zoo.]]", "楽しそう！ / でも動物園にも行きたいな。") +
 s("❹", "Aito", "The zoo could be interesting. / I love seeing the animals up close.", "動物園もおもしろいかも。 / 動物を近くで見るのが大好きだよ。") +
 s("❺", "Miki", "Me too! / But the aquarium has a cool dolphin show.", "私も！ / でも水族館にはかっこいいイルカショーがあるよ。") +
 s("❻", "Aito", "True. / The dolphin show is always fun to watch.", "そうだね。 / イルカショーは見ていていつも楽しい。") +
 s("❼", "Miki", "Which one do you think is better / for relaxing before our entrance exam?", "どっちがいいと思う？ / 入試の前にくつろぐには。") +
 s("❽", "Aito", "Hmm, maybe the aquarium. / [[2:It's quieter]] / [[2:and has a calming atmosphere.]]", "うーん、水族館かな。 / もっと静かで / 落ち着く雰囲気があるし。") +
 s("❾", "Miki", "That's a good point. / The zoo can be crowded and noisy.", "いいところに気づいたね。 / 動物園は混んでうるさいこともあるし。") +
 s("❿", "Aito", "Exactly. / Plus, we can learn about marine life, / which is educational.", "その通り。 / それに、海の生き物について学べるし、 / それは勉強になる。") +
 s("⓫", "Miki", "Yeah, / and it might help us relax more / before the exam.", "うん、 / それにもっとくつろげるかも / 試験の前に。") +
 s("⓬", "Aito", "Right. / And we can see the jellyfish exhibit, / which is always beautiful.", "そうだね。 / それにクラゲの展示も見られるし、 / いつもきれいなんだ。") +
 s("⓭", "Miki", "I love that exhibit! / The glowing jellyfish / are so calming to watch.", "その展示大好き！ / 光るクラゲは / 見ているととても落ち着く。") +
 s("⓮", "Aito", "Yes, they are. / So, are we going to the aquarium, then?", "そうだね。 / じゃあ、水族館に行く？") +
 s("⓯", "Miki", "I think so! / It seems like a better idea than the zoo.", "そうしよう！ / 動物園よりいい考えみたい。") +
 s("⓰", "Aito", "Agreed. / Plus, we won't get tired / from walking around too much.", "賛成。 / それに、つかれないし / 歩きまわりすぎて。") +
 s("⓱", "Miki", "True! / We need to save our energy / for studying later.", "本当だね！ / 体力をとっておかないと / あとで勉強するために。") +
 s("⓲", "Aito", "Exactly. / What time should we meet on Saturday?", "その通り。 / 土曜日は何時に会う？") +
 s("⓳", "Miki", "[[4:How about 10 a.m.]] / [[4:at the train station?]]", "午前10時はどう？ / 駅で。") +
 s("⓴", "Aito", "Sounds perfect. / I'll call you at 9 a.m. / before I leave home / and bring some snacks for the day!", "完ぺき。 / 午前9時に電話するよ / 家を出る前に / それにその日のおやつを持っていくね！") +
 s("㉑", "Miki", "Great idea! / [[3:I'll bring my camera]] / to take pictures of the fish.", "いい考え！ / 私はカメラを持っていく / 魚の写真をとるために。") +
 s("㉒", "Aito", "Wonderful! / It's going to be a fun, relaxing day / at the aquarium.", "すばらしい！ / 楽しくてくつろげる1日になりそう / 水族館で。") +
 note("〔注〕atmosphere 雰囲気／educational 教育的な／jellyfish クラゲ／exhibit 展示／glowing 輝いている"),
 how="英文はスラッシュ（／）で区切り、下に訳。❶〜㉒は発言の番号。色のついたところが答えの根拠（問の色と同じ）。")

q1 = qcard(1, "(1)", "", "会話全体で何を決めているか",
 prob(en("What are Miki and Aito deciding on?<br>ア Where to study for the entrance exam.　イ Which restaurant to go to.<br>ウ What time to study together.　エ Where to go for a day out.")) +
 askline("2人は<b>何を決めようとしている</b>か → 会話の始まりと、ほとんどの発言の話題。") +
 link(1, [("deciding on", "決めていること", "we have some free time this weekend. Any ideas? → aquarium? → zoo", "週末ひまだね。何かある？ → 水族館？ → 動物園も")]) +
 bub("最初から最後まで「<b>水族館と動物園のどちらに行くか</b>」の話 → 出かける場所を決めている。where to ～ ＝ どこへ～するか、a day out ＝ 1日の外出。") +
 ans("エ") +
 ox([("ア", "入試の勉強をどこでするか", "×", "ちがう", "❼ は「試験の前にくつろぐには」と言っているだけ"),
     ("イ", "どのレストランに行くか", "×", "ない", "restaurant は出てこない"),
     ("ウ", "何時にいっしょに勉強するか", "×", "ない", "時刻は会う時間"),
     ("エ", "1日の外出でどこへ行くか", "○", "○", "aquarium か zoo か")]) +
 miss("entrance exam が出てくるのでアを選びやすい。話の中心は「どこに出かけるか」。"))

q2 = qcard(2, "(2)", "", "prefer A to B（BよりAが好き）",
 prob(en("Why does Aito prefer the aquarium to the zoo?<br>ア The zoo is too expensive.　イ The zoo is far away.<br>ウ The aquarium is quieter and more relaxing.　エ The aquarium is bigger than the zoo.")) +
 askline("<b>アイト</b>が動物園より水族館がいい<b>理由</b>。") +
 link(2, [("quieter and more relaxing", "もっと静かで、くつろげる", "❽ It's quieter and has a calming atmosphere.", "もっと静かで、落ち着く雰囲気がある")]) +
 bub("calming（落ち着かせる）＝ relaxing（くつろげる）の言いかえ。") +
 ans("ウ") +
 ox([("ア", "動物園は高すぎる", "×", "ない", "値段の話はない"),
     ("イ", "動物園は遠い", "×", "ない", "遠さの話はない"),
     ("ウ", "水族館はもっと静かでくつろげる", "○", "○", "❽ quieter … calming atmosphere"),
     ("エ", "水族館は動物園より大きい", "×", "ない", "大きさの話はない")]))

q3 = qcard(3, "(3)", "", "「ミキが」持っていくもの",
 prob(en("What is one thing Miki plans to bring to the aquarium?<br>ア A book.　イ A camera.　ウ A map.　エ A notebook.")) +
 askline("<b>ミキ</b>が持っていくもの。bring（持っていく）が出てくる発言を、<b>だれが</b>言ったかまで見る。") +
 link(3, [("Miki plans to bring", "ミキが持っていく", "㉑ Miki: I'll bring my camera", "ミキ：カメラを持っていく")]) +
 tbl(("発言", "だれ", "持っていくもの"), [("⓴ … bring some snacks", "アイト", "おやつ"), (">㉑ I'll bring my camera", "ミキ", "カメラ")]) +
 ans("イ　A camera.") +
 ox([("ア", "本", "×", "ない", ""), ("イ", "カメラ", "○", "○", "㉑ I'll bring my camera"),
     ("ウ", "地図", "×", "ない", ""), ("エ", "ノート", "×", "ない", "")]) +
 miss("bring は⓴（アイト）にも出てくる。主語 I がだれの発言かを確かめる。"))

q4 = qcard(4, "(4)", "", "What time ～?には時刻で答える",
 prob(en("What time do Miki and Aito plan to meet on Saturday?<br>ア At 9 a.m.　イ At 10 a.m.　ウ At the train station.　エ At the entrance gate of the aquarium.")) +
 askline("土曜日に<b>会う時刻</b>。What time → 答えは時刻（場所のウ・エは×）。") +
 link(4, [("meet on Saturday", "土曜日に会う", "⓳ How about 10 a.m. at the train station?", "午前10時に駅でどう？")]) +
 tbl(("発言", "時刻", "何の時刻？"), [(">⓳ How about 10 a.m. at the train station?", "午前10時", "駅で会う"), ("⓴ I'll call you at 9 a.m.", "午前9時", "アイトが電話する")]) +
 ans("イ　At 10 a.m.") +
 ox([("ア", "午前9時に", "×", "ちがう", "9時は電話する時刻"),
     ("イ", "午前10時に", "○", "○", "⓳ 10 a.m."),
     ("ウ", "駅で", "×", "答えの形がちがう", "場所。What time の答えではない"),
     ("エ", "水族館の入り口で", "×", "答えの形がちがう", "場所")]) +
 miss("9 a.m. も出てくる。何をする時刻なのかまで読む。"))

D3 = dict(n=3, title="チャット（ミキとアイト）", pt="", head=ASK3 + W3 + INTROQ + P3, qs=[q1, q2, q3, q4])
