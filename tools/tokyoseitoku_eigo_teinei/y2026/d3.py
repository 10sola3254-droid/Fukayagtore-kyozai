# -*- coding: utf-8 -*-
from ts import *

PM = [("①〜④", "駅の近くの新しいケーキ屋（Meg's Mega Cakes）。シュンタのいとこが行った"),
      ("⑤", "フミ「放課後に行って食べてみよう」"),
      ("⑥〜⑧", "駅に近い。モールのコーヒー店ほど混んでいない。入試の勉強の前にくつろげる"),
      ("⑨〜⑩", "フミ「ユナも誘う？」シュンタ「もちろん」"),
      ("⑪〜⑮", "何時に会う？「午後4時30分に深谷駅は？」写真・お金の話")]

QW = dt(["疑問詞", "意味", "答えるもの"], [["What ～ do?", "何をする？", "すること"], ["Why ～?", "なぜ？", "理由（Because ～）"], ["Who ～?", "だれ？", "人"], ["What time ～?", "何時？", "時刻"]])

HEAD = head(3, "会話文（フミとシュンタ）",
    "フミとシュンタが、深谷駅の近くに先週できた<b>ケーキ屋</b>に放課後行こうと相談している。ユナも誘い、<b>4時30分</b>に駅で会うことにする。",
    [("(1)", "2人が何をする予定か", 3), ("(2)", "なぜその店がいいのか", 2), ("(3)", "ほかにだれを誘うか", 3), ("(4)", "何時に会うか", 2)],
    extra=dougu("質問の最初の言葉（疑問詞）で、答えるものが決まる", QW) + dougu("会話の地図（日本語で）", pmap(PM, set(), "")))

q1 = card(3, 1, "2人が何をする予定かを選ぶ",
 en("What are Fumi and Shunta planning to do?") + "<br>" + en("ア They are planning to go shopping at the mall.<br>イ They are planning to visit the new cake shop.<br>ウ They are planning to go to the coffee shop near the mall.<br>エ They are planning to study at the library near the mall."),
 "2人が<b>これからすること</b>を、「～しよう」（We should ～）の発言でさがす。",
 ("予定をさがす目じるし", dt(["英語", "意味"], [["We should ～.", "～しよう"], ["Let's ～.", "～しよう"]])),
 ("質問を日本語にする：フミとシュンタは何をする予定？", "予定は「～しよう」の発言に出てくる。"),
 [("⑤ の発言を1語ずつ", pmap(PM, [0, 1]) +
   wg("*We should|!go|and|!try|it|after school.", "～しよう|行く|そして|食べてみる|それを|放課後に", "放課後に行って食べてみよう。") +
   "<p>どこへ？ → ① の <b>the new cake shop</b>（新しいケーキ屋）。</p>"),
  ("選択肢を消す", ox([("ア", "モールで買い物", "×", "ない", "買い物の話はない"), ("イ", "新しいケーキ屋に行く", "○", "○", "① と ⑤"),
                     ("ウ", "モールのコーヒー店に行く", "×", "話", "⑦ でくらべただけ"), ("エ", "図書館で勉強", "×", "ない", "library はない")]))],
 "イ", ["mall や coffee shop が本文にあるのでウにする。→ ⑦ は「コーヒー店ほど混んでいない」とくらべているだけ。"])

q2 = card(3, 2, "なぜその店がいいのかを選ぶ",
 en("Why do they prefer Meg's Mega Cakes?") + "<br>" + en("ア Because it is cheaper than the mall and popular among students.<br>イ Because it has coffee and tea only, and they can relax and talk.<br>ウ Because it is bigger than the station and opened last week.<br>エ Because it is close to Fukaya Station and not too crowded."),
 "店の<b>よい点</b>を言っている発言を集める。選択肢は<b>2つの点が両方</b>合うものを選ぶ。",
 ("not as ～ as … ＝ …ほど～ではない", tiles([("not as crowded", "混んでいない", 4), ("as", "～ほど", 1), ("the coffee shops", "コーヒー店", 2)])),
 ("⑥ と ⑦ の発言を読む。", "店のよい点は、2人が「行こう」と決めたあとに続けて言っている。"),
 [("よい点を1語ずつ", pmap(PM, 2) +
   wg("It's also|^close to the station,|*so|it's easy|to get there.", "それは～でもある|駅に近い|だから|かんたんだ|そこに行くのが", "駅に近いので、行きやすい。") +
   wg("*And|it's|^not as crowded|as the coffee shops|near the mall.", "それに|それは|混んでいない|コーヒー店ほど|モールの近くの", "モールの近くのコーヒー店ほど混んでいない。")),
  ("2つとも合う選択肢", ox([("ア", "モールより安く、人気", "×", "ない", "cheaper（より安い）はない"), ("イ", "コーヒーと紅茶だけ", "×", "ない", "本文にない"),
                         ("ウ", "駅より大きく、先週開店", "×", "一部", "開店は合うが、大きいのはケーキ"), ("エ", "駅に近く、混みすぎていない", "○", "○", "⑥ と ⑦")]))],
 "エ", ["ウの「先週開店」だけ見て選ぶ。→ 選択肢の<b>全部</b>が本文と合うかを確かめる。"])

q3 = card(3, 3, "ほかにだれを誘うかを選ぶ",
 en("Who else do they want to invite?") + "<br>" + en("ア They want to invite Fumi.　イ They want to invite Megu.<br>ウ They want to invite Shunta's cousin.　エ They want to invite Yuna."),
 "「誘う」＝ <b>invite</b> を本文でさがす。",
 ("Who else ～? ＝ ほかにだれが（を）～？", "<p>else ＝ ほかに。話している2人（フミ・シュンタ）<b>以外</b>の人が答え。</p>"),
 ("質問の invite を本文でさがす。", "質問と同じ言葉が本文に1回だけ出てくる。"),
 [("⑨ と ⑩ を1語ずつ", pmap(PM, 3) +
   wg("Should we|^invite|!Yuna,|too?", "～しようか|誘う|ユナを|～も", "ユナも誘う？", spk="⑨フミ") +
   wg("Definitely.", "もちろん", "もちろん。", spk="⑩シュンタ")),
  ("ほかの名前は？", dt(["名前", "だれ？"], [["Fumi", "話している本人"], ["Meg's", "店の名前（Meg's Mega Cakes）"], ["Shunta's cousin", "もう店に行った人"], ["<span class='r'>Yuna</span>", "<span class='r'>誘う人</span>"]]))],
 "エ", ["店の名前の Meg につられてイにする。→ Megu という人は出てこない。"])

q4 = card(3, 4, "何時に会うかを選ぶ",
 en("What time will they meet at Fukaya Station?") + "<br>" + en("ア They will meet at ten to four.　イ They will meet at around five.<br>ウ They will meet at half past four.　エ They will meet at four thirteen."),
 "本文の時刻（数字）を見つけ、選択肢の英語の時刻を<b>数字に直して</b>くらべる。",
 ("時刻の英語", dt(["英語", "意味", "数字"], [["half past four", "4時を30分すぎ", "<span class='r'>4:30</span>"], ["ten to four", "4時の10分前", "3:50"], ["around five", "5時ごろ", "5:00ごろ"], ["four thirteen", "4時13分", "4:13"]]) +
  "<p>half ＝ 半分（30分）、past ＝ すぎ、to ＝ 前。thirteen（13）と thirty（30）はちがう。</p>"),
 ("本文で数字の時刻をさがす。", "時刻は数字で書いてあるので、すぐ見つかる。"),
 [("⑫ の発言", pmap(PM, 4) + wg("How about|!4:30 p.m.|^at Fukaya Station?", "～はどう？|午後4時30分|深谷駅で", "午後4時30分に深谷駅はどう？", spk="⑫シュンタ")),
  ("数字に直した表とくらべる", "<p>4:30 ＝ <span class='r'>half past four</span>（ウ）。</p>")],
 "ウ", ["four thirteen（4:13）を4:30だと思う。→ thirteen は13。30は thirty。"])

CARDS = [HEAD, q1, q2, q3, q4]
