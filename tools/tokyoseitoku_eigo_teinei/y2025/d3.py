# -*- coding: utf-8 -*-
from ts import *

PM = [("❶〜❸", "週末ひまだね。何かある？ → 水族館は？ → 動物園にも行きたい"),
      ("❹〜❼", "動物園もいい・水族館にはイルカショー。入試の前にくつろぐにはどっち？"),
      ("❽〜⓰", "アイト「水族館。静かで落ち着く」動物園は混んでうるさい。クラゲの展示 → 水族館に決定"),
      ("⓲〜⓴", "土曜日は何時？ ミキ「午前10時に駅で」アイト「9時に電話する・おやつを持っていく」"),
      ("㉑〜㉒", "ミキ「カメラを持っていく」")]

QW = dt(["疑問詞", "意味", "答えるもの"], [["What ～ deciding on?", "何を決めている？", "決めていること"], ["Why ～?", "なぜ？", "理由"], ["What ～ bring?", "何を持っていく？", "物"], ["What time ～?", "何時？", "時刻"]])

HEAD = head(3, "チャット（ミキとアイト）",
    "ミキとアイトが、週末に<b>水族館</b>と<b>動物園</b>のどちらに行くか相談している。入試の前なので、静かで落ち着く<b>水族館</b>に決まる。最後に会う時間と持ち物を決める。",
    [("(1)", "2人が何を決めているか", 2), ("(2)", "なぜ水族館がいいのか", 3), ("(3)", "ミキが持っていくもの", 2), ("(4)", "何時に会うか", 2)],
    extra=dougu("質問の最初の言葉（疑問詞）で、答えるものが決まる", QW) + dougu("会話の地図（日本語で）", pmap(PM, set(), "")))

q1 = card(3, 1, "2人が何を決めているかを選ぶ",
 en("What are Miki and Aito deciding on?<br>ア Where to study for the entrance exam.　イ Which restaurant to go to.<br>ウ What time to study together.　エ Where to go for a day out."),
 "会話の<b>最初</b>と、<b>ほとんどの発言</b>で話していることを見る。",
 ("選択肢の言葉", dt(["英語", "意味"], [["where to ～", "どこへ～するか"], ["a day out", "1日の外出"], ["decide on ～", "～を決める"]])),
 ("❶〜❸ を読む。", "会話の始まりに、何の相談かが書いてある。"),
 [("❶〜❸ を1語ずつ", pmap(PM, 0) +
   wg("we have|some free time|this weekend.|Any ideas?", "私たちはある|ひまな時間が|今週末|何かアイデアある？", "今週末ひまだね。何かある？", spk="❶ミキ") +
   wg("Maybe|we could visit|^the aquarium?", "たぶん|訪れてもいい|水族館", "水族館はどう？", spk="❷アイト") +
   wg("*But|I also want to go|^to the zoo.", "でも|～にも行きたい|動物園に", "でも動物園にも行きたい。", spk="❸ミキ")),
  ("選択肢を消す", ox([("ア", "入試の勉強をどこでするか", "×", "話", "❼ は「試験の前にくつろぐ」"), ("イ", "どのレストランか", "×", "ない", "restaurant はない"),
                     ("ウ", "何時に勉強するか", "×", "ない", "時刻は会う時間"), ("エ", "1日の外出でどこへ行くか", "○", "○", "水族館か動物園か")]))],
 "エ", ["entrance exam（入試）が出てくるのでアにする。→ 話の中心は「どこに出かけるか」。"])

q2 = card(3, 2, "なぜ水族館がいいのかを選ぶ",
 en("Why does Aito prefer the aquarium to the zoo?<br>ア The zoo is too expensive.　イ The zoo is far away.<br>ウ The aquarium is quieter and more relaxing.　エ The aquarium is bigger than the zoo."),
 "<b>アイト</b>が「水族館がいい」と言っている発言の<b>理由</b>を読む。",
 ("prefer A to B ＝ BよりAが好き", tiles([("prefer", "～のほうが好き", 1), ("the aquarium", "A 水族館", 4), ("to", "～より", 0), ("the zoo", "B 動物園", 2)])),
 ("アイトの「maybe the aquarium（水族館かな）」の発言をさがす。", "そのすぐあとに理由がある。"),
 [("❽ を1語ずつ", pmap(PM, 2) +
   wg("maybe|^the aquarium.|It's|!quieter|and has|!a calming atmosphere.", "たぶん|水族館|それは～だ|もっと静か|そして持っている|落ち着く雰囲気を", "水族館かな。もっと静かで、落ち着く雰囲気がある。", spk="❽アイト")),
  ("言いかえ", tiles([("calming", "落ち着かせる", 1), ("＝", "", 0), ("relaxing", "くつろげる", 1)]) +
   ox([("ア", "動物園は高い", "×", "ない", "値段の話はない"), ("イ", "動物園は遠い", "×", "ない", "遠さの話はない"),
       ("ウ", "水族館は静かでくつろげる", "○", "○", "❽"), ("エ", "水族館のほうが大きい", "×", "ない", "大きさの話はない")]))],
 "ウ", ["本文にない理由（値段・遠さ）を「ありそう」で選ぶ。→ 本文の言葉で決める。"])

q3 = card(3, 3, "ミキが持っていくものを選ぶ",
 en("What is one thing Miki plans to bring to the aquarium?<br>ア A book.　イ A camera.　ウ A map.　エ A notebook."),
 "bring（持っていく）が出てくる発言をさがし、<b>だれが言ったか</b>を確かめる。",
 ("I はだれ？", "<p>会話の I は「<b>話している人</b>」。発言の名前（ミキ・アイト）を必ず見る。</p>"),
 ("会話の後ろのほうで bring をさがす。", "bring は2回出てくる。ミキの発言はどちらか。"),
 [("bring の発言", pmap(PM, [3, 4]) +
   wg("I'll|^bring|some snacks", "私は～する|持っていく|おやつを", "おやつを持っていく。", spk="⓴アイト") +
   wg("I'll|^bring|!my camera|to take pictures of the fish.", "私は～する|持っていく|私のカメラを|魚の写真をとるために", "カメラを持っていく。", spk="㉑ミキ")),
  ("ミキのほう", "<p>ミキが持っていくのは <span class='r'>my camera（カメラ）</span>。</p>")],
 "イ　A camera.", ["⓴ のおやつ（アイト）とまちがえる。→ 発言の名前を確かめる。"])

q4 = card(3, 4, "何時に会うかを選ぶ",
 en("What time do Miki and Aito plan to meet on Saturday?<br>ア At 9 a.m.　イ At 10 a.m.　ウ At the train station.　エ At the entrance gate of the aquarium."),
 "<b>What time</b> → 答えは<b>時刻</b>。時刻が2つ出てくるので、<b>何の時刻か</b>まで読む。",
 ("時刻の答え方", dt(["質問", "答え"], [["What time ～?", "At 10 a.m.（時刻）"], ["Where ～?", "At the station.（場所）"]]) + "<p>ウ・エは場所なので、この時点で×。</p>"),
 ("会話の数字（9 a.m.・10 a.m.）に印をつける。", "時刻は2つ。どちらが「会う」時刻かを見る。"),
 [("2つの時刻", pmap(PM, 3) +
   wg("How about|!10 a.m.|at the train station?", "～はどう？|午前10時|駅で", "午前10時に駅でどう？", spk="⓳ミキ") +
   wg("I'll call you|*at 9 a.m.", "電話するよ|午前9時に", "9時に電話するね。", spk="⓴アイト")),
  ("何の時刻？", dt(["時刻", "何をする？"], [["<span class='r'>10 a.m.</span>", "<span class='r'>駅で会う</span>"], ["9 a.m.", "アイトが電話する"]]))],
 "イ　At 10 a.m.", ["9 a.m. にする。→ 9時は電話する時刻。会うのは10時。"])

CARDS = [HEAD, q1, q2, q3, q4]
