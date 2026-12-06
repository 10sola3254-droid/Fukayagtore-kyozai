# -*- coding: utf-8 -*-
from common import *

ASK3 = asklist([
    (1, "What are Fumi and Shunta planning to do?（何をする予定？）", "We should ～（～しよう）の発言"),
    (2, "Why do they prefer Meg's Mega Cakes?（なぜその店がいい？）", "店のよい点を言っている発言"),
    (3, "Who else do they want to invite?（ほかにだれを誘う？）", "invite（誘う）"),
    (4, "What time will they meet at Fukaya Station?（何時に会う？）", "時刻の数字"),
])

W3 = words([
    ("cake shop", "ケイク シャップ", "ケーキ屋"), ("open", "オウプン", "開店する"), ("online", "オンライン", "ネットで"),
    ("huge", "ヒュージ", "巨大な"), ("colorful", "カラフル", "色あざやかな"), ("cousin", "カズン", "いとこ"),
    ("amazing", "アメイズィング", "すばらしい"), ("favorite", "フェイヴァリット", "いちばん好きなもの"), ("crowded", "クラウディッド", "混んでいる"),
    ("plus", "プラス", "それに"), ("entrance exam", "エントランス イグザム", "入試"), ("invite", "インヴァイト", "誘う"),
    ("definitely", "デフィニットリィ", "もちろん"), ("save", "セイヴ", "とっておく・貯める"), ("slice", "スライス", "（うすい）1切れ"),
    ("prefer", "プリファー", "～のほうを好む"), ("check out ～", "チェック アウト", "～を見てみる"), ("half past ～", "ハーフ パスト", "～時半"),
])

def s(n, who, en, ja):
    return sl(en, ja, spk=f"{n} {who}")

P3 = passage("本文（フミとシュンタの会話）",
 s("①", "Fumi", "Hey, Shunta, / have you heard about [[1:the new cake shop]] / near Fukaya Station?", "ねえ、シュンタ、 / 新しいケーキ屋のことを聞いた？ / 深谷駅の近くの") +
 s("②", "Shunta", "Yeah! / Meg's Mega Cakes. / It just opened last week, right? / I saw some pictures online.", "うん！ / メグズ・メガ・ケイクスだね。 / 先週開店したばかりだよね？ / ネットで写真を見たよ。") +
 s("③", "Fumi", "Same here! / The cakes look huge / and really colorful.", "私も！ / ケーキがすごく大きく見えて / 本当に色あざやか。") +
 s("④", "Shunta", "I know! / [[3:My cousin went there]] / and said the strawberry shortcake / was amazing.", "そうなんだ！ / いとこがそこに行って / いちごのショートケーキが / すばらしかったって。") +
 s("⑤", "Fumi", "That's my favorite. / [[1:We should go and try it]] / [[1:after school.]]", "それ、私の大好物。 / 行って食べてみようよ / 放課後に。") +
 s("⑥", "Shunta", "Good idea. / [[2:It's also close to the station,]] / [[2:so it's easy to get there.]]", "いい考えだね。 / 駅にも近いし、 / 行きやすいね。") +
 s("⑦", "Fumi", "True. / [[2:And it's not as crowded]] / [[2:as the coffee shops near the mall.]]", "そうだね。 / それに混んでいない / モールの近くのコーヒー店ほど。") +
 s("⑧", "Shunta", "Right. / Plus, we can relax and talk / before studying for the entrance exam.", "そうだね。 / それに、くつろいで話せる / 入試の勉強をする前に。") +
 s("⑨", "Fumi", "Exactly. / [[3:Should we invite Yuna, too?]] / She loves sweets.", "その通り。 / ユナも誘う？ / 甘いものが大好きだから。") +
 s("⑩", "Shunta", "[[3:Definitely.]] / Let's ask her / to come with us.", "もちろん。 / たのもう / いっしょに来てって。") +
 s("⑪", "Fumi", "Okay, / what time should we meet?", "わかった。 / 何時に会う？") +
 s("⑫", "Shunta", "[[4:How about 4:30 p.m.]] / [[4:at Fukaya Station?]]", "午後4時30分はどう？ / 深谷駅で。") +
 s("⑬", "Fumi", "Sounds good. / I'll bring my phone / so we can take pictures.", "いいね。 / スマホを持っていく / 写真がとれるように。") +
 s("⑭", "Shunta", "Great! / I'll save some money / for a big slice of cake.", "いいね！ / お金をとっておくよ / 大きな1切れのケーキのために。") +
 s("⑮", "Fumi", "Perfect. / It's going to be fun / to check out the new shop!", "完ぺき。 / 楽しくなりそう / 新しいお店を見てみるのが！") +
 '<div class="note2">〔注〕huge 巨大な／amazing すばらしい／Definitely もちろん／crowded 混んでいる／cousin いとこ</div>',
 how="英文はスラッシュ（／）で区切り、下に訳。①〜⑮は発言の番号。色のついたところが答えの根拠（問の色と同じ）。")

INTRO = ('<div class="lead"><b>この大問の解き方</b>　質問は英語。① 質問の<b>疑問詞</b>（What／Why／Who／What time）で「何を答えるか」を決める　'
         '② その答えが書いてある発言をさがす　③ 選択肢を全部、本文とくらべる。</div>')

q1 = qcard(1, "(1)", "", "予定は「～しよう」の発言をさがす",
 prob("<span class='en'>What are Fumi and Shunta planning to do?</span><br><span class='en'>ア They are planning to go shopping at the mall.<br>イ They are planning to visit the new cake shop.<br>ウ They are planning to go to the coffee shop near the mall.<br>エ They are planning to study at the library near the mall.</span>") +
 askline("フミとシュンタは<b>何をする予定</b>か。") +
 link(1, [("planning to do", "する予定", "⑤ We should go and try it after school.", "放課後に行って、それを食べてみよう")]) +
 bub("it は④の strawberry shortcake。話題は①の <b>the new cake shop</b>（新しいケーキ屋）→ ケーキ屋に行く予定。") +
 ans("イ") +
 ox([("ア", "モールで買い物をする", "×", "ない", "モールは⑦で比べているだけ"),
     ("イ", "新しいケーキ屋に行く", "○", "○", "① the new cake shop ＋ ⑤ We should go and try it"),
     ("ウ", "モールの近くのコーヒー店に行く", "×", "逆", "⑦ コーヒー店ほど混んでいない（比べただけ）"),
     ("エ", "図書館で勉強する", "×", "ない", "library は出てこない")]) +
 miss("mall や coffee shop が本文にあるのでウを選びやすい。⑦は「コーヒー店ほど混んでいない」と比べているだけ。"))

q2 = qcard(2, "(2)", "", "Why ～? 店のよい点を集める",
 prob("<span class='en'>Why do they prefer Meg's Mega Cakes?</span><br><span class='en'>ア Because it is cheaper than the mall and popular among students.<br>イ Because it has coffee and tea only, and they can relax and talk.<br>ウ Because it is bigger than the station and opened last week.<br>エ Because it is close to Fukaya Station and not too crowded.</span>") +
 askline("なぜその店の<b>ほうがいい</b>（prefer）のか → 店の<b>よい点</b>。") +
 link(2, [("close to Fukaya Station", "深谷駅に近い", "⑥ It's also close to the station", "駅にも近い"),
          ("not too crowded", "混みすぎていない", "⑦ it's not as crowded as the coffee shops", "コーヒー店ほど混んでいない")]) +
 bub("not as ～ as … ＝「…ほど～ではない」。⑥と⑦の2つのよい点が、エに両方入っている。") +
 ans("エ") +
 ox([("ア", "モールより安く、生徒に人気", "×", "ない", "cheaper（より安い）は出てこない"),
     ("イ", "コーヒーと紅茶だけ", "×", "ない", "本文にない"),
     ("ウ", "駅より大きく、先週開店", "×", "一部", "開店は合うが、huge（大きい）のはケーキ"),
     ("エ", "深谷駅に近く、混みすぎていない", "○", "○", "⑥ close to the station ＋ ⑦ not as crowded")]) +
 miss("ウは「先週開店」だけ合う。選択肢の<b>全部</b>が本文と合うかを確かめる。"))

q3 = qcard(3, "(3)", "", "Who else ～?（ほかにだれ？）",
 prob("<span class='en'>Who else do they want to invite?</span><br><span class='en'>ア They want to invite Fumi.　イ They want to invite Megu.<br>ウ They want to invite Shunta's cousin.　エ They want to invite Yuna.</span>") +
 askline("<b>ほかにだれを</b>誘いたいか。探す英語は invite（誘う）。") +
 link(3, [("invite", "誘う", "⑨ Should we invite Yuna, too?　⑩ Definitely.", "ユナも誘う？ ― もちろん")]) +
 ans("エ") +
 ox([("ア", "フミを誘う", "×", "人", "フミは話している本人"),
     ("イ", "メグを誘う", "×", "人", "Meg's は店の名前。Megu は出てこない"),
     ("ウ", "シュンタのいとこを誘う", "×", "人", "④ いとこはもう店に行った人"),
     ("エ", "ユナを誘う", "○", "○", "⑨ invite Yuna ⑩ Definitely")]) +
 miss("店の名前 Meg's Mega Cakes の Meg につられてイを選ばない。"))

q4 = qcard(4, "(4)", "", "時刻：half past ～ ＝ ～時30分",
 prob("<span class='en'>What time will they meet at Fukaya Station?</span><br><span class='en'>ア They will meet at ten to four.　イ They will meet at around five.<br>ウ They will meet at half past four.　エ They will meet at four thirteen.</span>") +
 askline("<b>何時に</b>深谷駅で会うか。本文の数字の時刻を、選択肢の英語の時刻とくらべる。") +
 link(4, [("What time … meet at Fukaya Station", "何時に会う？", "⑫ How about 4:30 p.m. at Fukaya Station?", "午後4時30分はどう？")]) +
 steps([("選択肢の時刻を数字に直す。past ＝「～を過ぎて」、half ＝「半分（30分）」、to ＝「～の前」。",
         chunks([("half past four", "4:30", 4), ("ten to four", "3:50", 0), ("around five", "5:00ごろ", 0), ("four thirteen", "4:13", 0)]))], cap="答えの見つけ方") +
 ans("ウ") +
 ox([("ア", "ten to four　4時10分前（3:50）", "×", "時", "4:30 ではない"),
     ("イ", "around five　5時ごろ", "×", "時", "4:30 ではない"),
     ("ウ", "half past four　4時30分", "○", "○", "⑫ 4:30 p.m."),
     ("エ", "four thirteen　4時13分", "×", "時", "thirteen（13）と thirty（30）はちがう")], head=("", "選択肢の時刻", "", "理由")) +
 miss("four thirteen（4:13）と four thirty（4:30）を取りちがえない。") +
 '<div class="note2">※学校の解説には「4時30分過ぎ」とありますが、half past four は「4時30分ちょうど」です。</div>')

D3 = dict(n=3, title="会話文（フミとシュンタ）", pt="", head=ASK3 + W3 + INTRO + P3, qs=[q1, q2, q3, q4])
