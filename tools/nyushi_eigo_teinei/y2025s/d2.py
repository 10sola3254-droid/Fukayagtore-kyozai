# -*- coding: utf-8 -*-
import os
from tk import *

# 学力検査 大問4 と同じ会話（少し長い）。同じ問題は学力のカードを使う。
G = {}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "y2025g", "d4.py"), encoding="utf-8").read(), G)

PM = [("本文1", "Taiga が宇都宮でぎょうざを食べ、LRT（路面電車）に乗った。床が低く段差がない・音が小さく快適。Lisa「新しい公共交通機関について調べない？」→「そうしよう」"),
      ("本文2", "Taiga：LRT は2023年に開業、停留所約20か所。人口は2018年までの3年間ふえた。小学校は開業の2年前に開校"),
      ("本文3", "Chiaki：自動運転バスはもういくつかの地域で使われている。非常時は係の人が動かす。将来は運転手も係の人も（必要なくなる）"),
      ("本文4", "Lisa：リニア中央新幹線。もっと速く安定した輸送。新しい乗り物にはそれぞれ目的がある")]

HEAD = daimon(2, "Taiga・Chiaki・Lisa の会話（新しい乗り物）", "32点",
    "3人が<b>新しい乗り物</b>について話す。本文1：LRT（宇都宮の新しい路面電車）　本文2：LRT の年表　本文3：自動運転バス　本文4：リニア中央新幹線。"
    "<br><b>問題には「本文1」「本文3」と場所が書いてある。</b>その本文だけ読めばよい。",
    [("問1", "語句の並べかえ（different from …）", "4点", 2), ("問2", "do it が何をさすか日本語で書く", "4点", 3), ("問3", "なぜ快適だった？ 英語で答える", "4点", 2),
     ("問4", "年表の年を計算する", "3点", 2), ("問5", "日本語に合うように4語（受け身）", "4点", 2), ("問6", "本文3と合う文を選ぶ", "3点", 3),
     ("問7", "本文と合う文の続きを選ぶ (1)(2)", "各3点", 2), ("問8", "I wish（　）に3語以上", "4点", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問2 問1", "語句を並べかえる（different from ～）", "4点") +
 mondai("〔 I / the / from / make / ones / different 〕内のすべての語を、正しい順序に並べかえて書きなさい。<br><span class='en'>The gyoza I ate there were very〔　　　　〕at home.</span>") +
 yaru("「そこで食べたぎょうざは、ぼくが家で作る<b>もの</b>とはとても<b>ちがっていた</b>」の文にする。") +
 dougu("different from ～（～とちがう）と the ones（そのもの）",
  tiles([("very", "とても", 0), ("different", "ちがう", 4, "①"), ("from", "～と", 3, "②"), ("the ones", "もの（ぎょうざ）", 1, "③"), ("I make", "ぼくが作る", 2, "④"), ("at home.", "家で", 0)]) +
  "<p>ones は gyoza を2回言わないための言葉。「ぼくが作る<b>もの</b>」は <b>the ones ＋ I make</b>（説明はうしろから）。</p>") +
 first("very のすぐあとに different を置く。", "very（とても）のあとは「ようす」の言葉。6語の中でようすの言葉は different だけ。") +
 step(1, "different from をセットに", "<p>「～と<b>ちがう</b>」は different <b>from</b> ～。from のあとに比べる物。</p>") +
 step(2, "比べる物 ＝ the ones I make",
  wg("The gyoza|I ate there|were very|!different from|!the ones|!I make|at home.", "ぎょうざは|そこで食べた|とても～だった|～とちがう|もの|ぼくが作る|家で", "そこで食べたぎょうざは、ぼくが家で作るものとはとてもちがっていた。")) +
 kotae("different from the ones I make", ["The gyoza I ate there were very（ <span class='r'>different from the ones I make</span> ）at home."]) +
 machi(["different the ones from … と書く。→ from は different のすぐあと。", "I make the ones と書く。→「ぼくが作るもの」は the ones I make（説明はうしろ）。"]))

q2 = G["q1"].replace("大問4 問1", "大問2 問2")

q3 = (qhead("大問2 問3", "英語の質問に英語で答える", "4点") +
 mondai("本文1の内容に関する次の質問に、英語で答えなさい。<br><span class='en'>Why was it comfortable for Taiga to ride the LRT?</span>") +
 yaru("「Taiga にとって LRT に乗るのが<b>なぜ快適</b>だったか」。質問の <b>comfortable</b> を本文1でさがす。") +
 dougu("Why ～?（なぜ）には Because ＋ だれが ＋ どうする",
  tiles([("Because", "なぜなら", 4), ("it", "それ（LRT）は", 1, "だれが"), ("made", "出した", 2, "どうする"), ("less noise.", "より少ない音を", 3)]) +
  "<p>thanks to ～ ＝「～の<b>おかげで</b>」。このあとが理由。</p>") +
 first("本文1で comfortable をさがす。", "質問と同じ語のある文に、理由が書いてある。") +
 step(1, "本文1", pmap(PM, 0) +
  wg("Also,|*thanks to|!less noise|from the LRT,|it was|a ^comfortable ride.", "それに|～のおかげで|より少ない音|LRT からの|～だった|快適な乗り心地", "それに、LRT の音が小さいおかげで、快適な乗り心地だった。")) +
 step(2, "Because の文にする",
  boxes([("Because", "", "fix"), ("it", "それは", "a"), ("made", "出した", "a"), ("less", "より少ない", "a"), ("noise.", "音", "a")]) +
  "<p>Because the LRT was quiet.（LRT が静かだったから）でもよい。</p>") +
 kotae("Because it made less noise.", ["<span class='r'>Because it made less noise.</span>"], note="Because the LRT was quiet. なども正解") +
 machi(["Because less noise. と書く。→ Because のあとは「だれが＋どうする」。", "Because there are no steps. と書く。→ 段差がないのは「乗りやすい」理由。快適の理由は音。"]))

q4 = G["q3"].replace("大問4 問3", "大問2 問4").replace('"4点") +\n mondai("本文2の内容と合うように、年表', '"3点") +\n mondai("本文2の内容と合うように、年表')

q5 = (qhead("大問2 問5", "日本語に合うように4語を書く（受け身）", "4点") +
 mondai("下線部が「将来、自動運転技術が完全に発達すると、運転手やスタッフはバスに必要なくなるでしょう。」という意味になるように、（　）に適切な4語の英語を書きなさい。<br><span class='en'>drivers or staff members（　　　　）on the bus.</span>") +
 yaru("「運転手やスタッフは<b>必要とされなくなるでしょう</b>」を4語で書く。") +
 dougu("日本語を1つずつ英語に",
  dt(["日本語", "英語"], [["～でしょう", "<b>will</b>"], ["～ない", "<b>not</b>"], ["必要とされる（人が）", "<b>be needed</b>（受け身＝be＋過去分詞）"]]) +
  "<p>運転手（人）は「必要と<b>される</b>」側。だから need ではなく <b>be needed</b>。</p>") +
 first("「でしょう」→ will を最初に置く。", "will のあとは not、そのあとは元の形 be。") +
 step(1, "マスに入れる",
  boxes([("drivers or staff members", "", "fix"), ("will", "でしょう", "a"), ("not", "ない", "a"), ("be", "", "a"), ("needed", "必要とされる", "a"), ("on the bus.", "", "fix")])) +
 kotae("will not be needed", ["drivers or staff members（ <span class='r'>will not be needed</span> ）on the bus."]) +
 machi(["won't be needed と書く。→ won't は1語と数えるので3語になる。", "will not need と書く。→ 人は「必要とされる」→ be needed。"]))

q6 = (qhead("大問2 問6", "本文3と合う文を選ぶ", "3点") +
 mondai("本文3の内容と合うものを選びなさい。<br><span class='small'>ア いくつかの地域の人々は、係の人が乗るバスを使うのをやめた。　イ 地域が広くないので、自動運転バスが使われている。<br>"
        "ウ 多くのお年寄りの助けで、自動運転バスが開発される。　エ 非常時には、自動運転バスは係の人によって動かされる。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("ア〜エを1つずつ本文3とくらべて、×を消していく。") +
 dougu("「動かす」＝「動かされる」（言いかえ）",
  dt(["本文", "選択肢エ"], [["the staff member will <b>control</b> the bus<br>係の人がバスを<b>動かす</b>", "the bus is <b>controlled by</b> a staff member<br>バスは係の人に<b>動かされる</b>"]])) +
 first("エの emergency（非常時）を本文3でさがす。", "めずらしい単語は、本文で見つけやすい。") +
 step(1, "本文3", pmap(PM, 2) +
  wg("The staff member|is on the bus|^for emergencies.|If something happens,|the staff member|will|!control the bus", "係の人は|バスに乗っている|非常時のために|何かが起きたら|係の人が|～する|バスを動かす", "係の人は非常時のためにバスに乗っている。何かが起きたら、係の人がバスを動かす。")) +
 step(2, "選択肢を消す",
  ox([("ア", "係の人が乗るバスをやめた", "×", "時", "必要なくなるのは<b>将来</b>の話"), ("イ", "地域が広くないから", "×", "ない", "理由は運転手が足りないから"),
      ("ウ", "お年寄りの助けで開発", "×", "ない", "書いていない"), ("エ", "非常時は係の人が動かす", "○", "○", "上の文")])) +
 kotae("エ") +
 machi(["アにする。→「運転手も係の人も必要なくなる」のは将来。今はまだ乗っている。"]))

q7 = (qhead("大問2 問7", "本文と合う文の続きを選ぶ (1)(2)", "各3点（6点）") +
 mondai("本文1～4の内容と合うように、(1)(2)に続く最も適切なものを選びなさい。<br><span class='small'>"
        "(1) 生徒たちが話している間に、ア Lisa はリニアに乗って、いろいろな交通機関の目的を学んだ。　イ Chiaki は自動運転バスに乗り、運転手がいないので気分がよかった。"
        "　ウ Taiga は LRT がほとんどの路面電車とどれほどちがうかを説明した。　エ 新しい交通機関はまだ高いと気づいた。<br>"
        "(2) 生徒たちによると、ア リニアは地震のときに使われる。　イ 日本のいくつかの地域の人々は、もう自動運転バスを使える。"
        "　ウ LRT は新しい小学校の生徒のために作られた。　エ LRT・自動運転バス・リニアは同じ人が作る。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("(1)(2) それぞれ、ア〜エを本文とくらべて×を消す。") +
 dougu("「乗った」か「調べた」か",
  "<p>3人は新しい乗り物について<b>調べた（did research）</b>だけ。<b>乗った</b>のは Taiga の LRT だけ。「乗った」と書いた選択肢はまず疑う。</p>") +
 first("(1) ウの most streetcars（ほとんどの路面電車）を本文1でさがす。", "選択肢と同じ言葉がそのまま本文にある。") +
 step(1, "(1) 本文1", pmap(PM, 0) +
  wg("It has|!a lower floor|^than most streetcars,|and|there are|!no steps.", "それは持っている|より低い床|ほとんどの路面電車より|そして|ある|段差がない", "LRT は、ほとんどの路面電車より床が低く、段差がない。") +
  "<p>ふつうの路面電車との<b>ちがい</b>を説明している → ウ。</p>" +
  ox([("ア", "Lisa はリニアに乗った", "×", "ない", "まだ開業していない。調べただけ"), ("イ", "Chiaki は自動運転バスに乗った", "×", "ない", "調べただけ"),
      ("ウ", "Taiga は LRT のちがいを説明した", "○", "○", "a lower floor than most streetcars"), ("エ", "まだ高いと気づいた", "×", "ない", "値段の話はない")])) +
 step(2, "(2) 本文3",
  wg("They|are|^already|!used|^in some areas.", "それら（自動運転バス）は|～されている|もう|使われ|いくつかの地域で", "自動運転バスは、もういくつかの地域で使われている。") +
  "<p>「使われている」＝「人々は使える」→ イ。</p>" +
  ox([("ア", "地震のときにリニア", "×", "話", "地震はバスの話"), ("イ", "もう自動運転バスを使える", "○", "○", "already used in some areas"),
      ("ウ", "LRT は小学校の生徒のため", "×", "ない", "小学校は開校しただけ"), ("エ", "同じ人が作る", "×", "ない", "書いていない")])) +
 kotae("(1) ウ　(2) イ") +
 machi(["(2) アにする。→ earthquake（地震）は<b>バス</b>の話。どの乗り物の話かを取りちがえない。"]))

q8 = (qhead("大問2 問8", "会話の（　）に3語以上の英語を書く（I wish）", "4点") +
 mondai("後日の Lisa と Taiga の会話です。（　）に適切な3語以上の英語を書きなさい。<br>"
        "<span class='en'>Taiga: Yeah, are there any new kinds of public transportation you want to take?<br>Lisa: I wish（　　　）the Linear Chuo Shinkansen right now.<br>"
        "Taiga: That would be nice. But some people say that we need to wait several years for it to begin operation.</span>") +
 yaru("「今すぐリニアに<b>乗れたらいいのに</b>」（でも、まだ何年も乗れない）を書く。") +
 dougu("I wish ＋ I could ～（～できたらいいのに）",
  tiles([("I wish", "～ならいいのに", 4), ("I", "私が", 1), ("could", "できる（過去の形）", 3), ("take", "乗る", 2), ("the Linear …", "リニアに", 0)]) +
  "<p>I wish のあとは、<b>今できないこと</b>なので過去の形（can → <b>could</b>）。</p>") +
 first("Taiga の返事の <b>we need to wait several years</b>（何年も待つ）を見る。", "今は乗れない → I wish（～ならいいのに）の文。") +
 step(1, "マスに入れる",
  boxes([("I wish", "", "fix"), ("I", "私が", "a"), ("could", "できる", "a"), ("take", "乗る", "a"), ("the Linear Chuo Shinkansen right now.", "", "fix")])) +
 kotae("I could take", ["I wish（ <span class='r'>I could take</span> ）the Linear Chuo Shinkansen right now."], note="I could ride も正解") +
 machi(["I can take と書く。→ I wish のあとは過去の形 could。", "to take と書く。→ I wish のあとは「だれが＋どうする」。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7, q8]
