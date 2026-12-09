# -*- coding: utf-8 -*-
from ts import *

PM = [("❶〜❹", "修学旅行（京都・奈良）でどこに行く？ コウヘイ「お寺や神社。試験のお祈り」マサとシンは「2人で決めていい」"),
      ("❺〜❻", "1日目は奈良。奈良公園で鹿を見る → えさをあげて楽しい写真がとれる"),
      ("❼〜❿", "2日目は京都。午前は清水寺（おみやげ）。午後は昼食のあと買い物"),
      ("⓫〜⓬", "メグ「私が言ったこと全部やることになってる！ 全部選ばせたのね！」")]

QW = dt(["疑問詞", "意味", "答えるもの"], [["Why ～?", "なぜ？", "理由（Because ～）"], ["When ～?", "いつ？", "時（On ～・After ～）"], ["What surprised ～?", "何がおどろかせた？", "おどろいたこと"]])

HEAD = head(3, "チャット（メグとコウヘイの修学旅行の計画）",
    "メグとコウヘイが、<b>京都・奈良の修学旅行</b>で行く所をチャットで決めている。1日目は奈良（鹿）、2日目は京都（清水寺 → 昼食 → 買い物）。気づくと、全部メグの案になっていた。",
    [("(1)", "コウヘイがお寺に行きたい理由", 2), ("(2)", "鹿を見るのがいい理由", 3), ("(3)", "いつ買い物に行くか", 2), ("(4)", "メグがおどろいたこと", 2)],
    extra=dougu("質問の最初の言葉（疑問詞）で、答えるものが決まる", QW) + dougu("チャットの地図（日本語で）", pmap(PM, set(), "")))

q1 = card(3, 1, "コウヘイがお寺に行きたい理由",
 en("Why does Kohei want to visit a temple or shrine?<br>ア Because he wants to study about them.　イ Because he wants to do well in his tests.<br>ウ Because he wants to take some photos there.　エ Because he wants to go with their teacher."),
 "<b>コウヘイ</b>が temples and shrines と言った発言の、すぐあとの文を読む。",
 ("言いかえ", tiles([("pray for my exams", "試験のことを祈る", 1), ("＝", "", 0), ("do well in his tests", "試験でよい成績をとる", 4)])),
 ("コウヘイの最初の発言（❷）を読む。", "行きたい場所と、その理由が続けて書いてある。"),
 [("❷ を1語ずつ", pmap(PM, 0) +
   wg("I want to go|^to some temples and shrines.", "行きたい|お寺や神社に", "お寺や神社に行きたい。", spk="❷コウヘイ") +
   wg("I need to|!pray for my exams!", "しないといけない|試験のことを祈る", "試験のお祈りをしないといけないんだ！")),
  ("選択肢を消す", ox([("ア", "それらについて勉強したい", "×", "ない", ""), ("イ", "試験でよい成績をとりたい", "○", "○", "pray for my exams"),
                     ("ウ", "写真をとりたい", "×", "話", "写真は鹿の話"), ("エ", "先生と行きたい", "×", "ない", "")]))],
 "イ", ["exams が tests に言いかえられていて気づかない。→ exam ＝ test（試験）。"])

q2 = card(3, 2, "鹿を見るのがいい理由",
 en("Why does Kohei think that seeing the deer in Nara Park is a good idea?<br>ア Because they can have lunch there.　イ Because they can buy some deer souvenirs there.<br>ウ Because they can take some photos of the deer.　エ Because they can eat Kyoto food with the deer."),
 "メグが鹿の話をした<b>すぐあと</b>の、コウヘイの発言を読む。",
 ("言いかえ", tiles([("get some fun photos", "楽しい写真を手に入れる", 1), ("＝", "", 0), ("take some photos", "写真をとる", 4)])),
 ("❺（メグ：鹿を見ない？）→ ❻（コウヘイ）の順に読む。", "鹿についてのコウヘイの考えは❻にある。"),
 [("❺ と ❻ を1語ずつ", pmap(PM, 1) +
   wg("Why don't we|go to Nara Park|^and see the deer?", "～しない？|奈良公園に行く|そして鹿を見る", "奈良公園に行って鹿を見ない？", spk="❺メグ") +
   wg("We can|feed them|and|!get some fun photos.", "私たちはできる|それらにえさをあげる|そして|楽しい写真をとる", "えさをあげて楽しい写真がとれるね。", spk="❻コウヘイ")),
  ("選択肢を消す", ox([("ア", "昼食がとれる", "×", "ない", ""), ("イ", "鹿のおみやげが買える", "×", "話", "おみやげは清水寺"), ("ウ", "鹿の写真がとれる", "○", "○", "❻"), ("エ", "京都の食べ物を食べる", "×", "話", "2日目の話")]))],
 "ウ", ["souvenirs（おみやげ）が本文にあるのでイにする。→ おみやげは清水寺の話。"])

q3 = card(3, 3, "いつ買い物に行くか",
 en("When are the four members going to go shopping?<br>ア On the first day in Nara.　イ After they visit the deer in Nara Park.<br>ウ Before they go to Kiyomizu Temple.　エ After they have lunch in Kyoto."),
 "<b>When</b> → 答えは「いつ」。go shopping（買い物に行く）の前後を読む。",
 ("2日間の予定を表に", tb(["日", "場所", "予定"], [["1日目", "奈良", "奈良公園で鹿"], ["2日目 午前", "京都", "清水寺"], ["2日目 午後", "京都", "昼食 → <span class='r'>買い物</span>"]], on=[2])),
 ("チャットで go shopping をさがす。", "2回出てくる。決めているのは❿のほう。"),
 [("❿ を1語ずつ", pmap(PM, 2) +
   wg("*Then,|!after lunch,|we can|^go shopping!", "じゃあ|昼食のあと|私たちはできる|買い物に行く", "じゃあ、昼食のあとに買い物に行ける！", spk="❿コウヘイ")),
  ("選択肢を消す", ox([("ア", "1日目の奈良", "×", "時", "2日目"), ("イ", "鹿を見たあと", "×", "時", ""), ("ウ", "清水寺の前", "×", "逆", "清水寺は午前"), ("エ", "京都で昼食のあと", "○", "○", "after lunch")]))],
 "エ", ["before と after を取りちがえる。→ before ＝ 前、after ＝ あと。"])

q4 = card(3, 4, "メグがおどろいたこと",
 en("What surprised Meg about the plan?<br>ア The four members will do all her plans.　イ She thinks the trip is too short.<br>ウ Kohei doesn't like her plans.　エ Masa and Shin want to do different things."),
 "メグが「<b>！</b>」でおどろいている発言（⓫）を読む。",
 ("make ＋ 人 ＋ 動詞 ＝ 人に～させる", tiles([("You", "あなたは", 1), ("made", "させた", 4), ("me", "私に", 2), ("choose everything", "全部選ぶ", 0)])),
 ("最後のほうの「Hey Kohei!」の発言を読む。", "おどろいたときの言葉と「！」が目じるし。"),
 [("⓫ を1語ずつ", pmap(PM, 3) +
   wg("We are doing|!everything I said!", "私たちはやることになっている|私が言ったこと全部を", "私が言ったこと全部をやることになってる！", spk="⓫メグ") +
   wg("You|made me|choose|everything!", "あなたは|私に～させた|選ぶ|全部", "私に全部選ばせたのね！")),
  ("選択肢を消す", ox([("ア", "4人がメグの案を全部やる", "○", "○", "⓫"), ("イ", "旅行が短すぎる", "×", "ない", ""), ("ウ", "コウヘイはメグの案がきらい", "×", "逆", "❽ Nice idea"), ("エ", "マサとシンは別のことがしたい", "×", "逆", "❸ どこでもいい")]))],
 "ア", ["エにする。→ ❸でマサとシンは「どこに行ってもいい」と言っている。"])

CARDS = [HEAD, q1, q2, q3, q4]
