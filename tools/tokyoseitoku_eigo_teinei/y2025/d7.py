# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("4問とも同じやり方", dt(["順番", "やること"], [["①", "日本文から「<b>だれが・どうする</b>」の骨組みを作る"], ["②", "残りの語を<b>まとまり</b>にして後ろにつける"], ["③", "答えは<b>記号</b>で書く（英語ではない）"]]))

HEAD = head(7, "並べかえ",
    "日本文の意味になるように、ア～エの語（句）を並べかえて<b>記号</b>で答える。",
    [("(1)", "心を動かされた（受け身）", 2), ("(2)", "どのような運動", 2), ("(3)", "しっかり世話する", 2), ("(4)", "リラックスさせる", 2)], extra=HOW)

q1 = card(7, 1, "心を動かされた（受け身 be moved by）",
 "クレイグはその映画の感動的な結末に心を動かされました。<br>" + en("Craig（ ア the emotional ending　イ moved　ウ by　エ was ）of the movie."),
 "「心を<b>動かされた</b>」＝ 受け身〈was ＋ moved〉。「何に」は <b>by</b> のあと。",
 ("受け身 ＝ be動詞 ＋ 過去分詞 ＋ by ～", tiles([("was", "", 1), ("moved", "動かされた", 1), ("by", "～によって", 4), ("～", "何に", 2)])),
 ("骨組み「クレイグは心を動かされた」を作る。", "Craig のすぐあとに was moved。"),
 [("骨組み", tiles([("Craig", "クレイグは", 0), ("was", "エ", 1, "エ"), ("moved", "イ 動かされた", 1, "イ")])),
  ("何に？", tiles([("by", "ウ ～に", 4, "ウ"), ("the emotional ending", "ア 感動的な結末", 2, "ア"), ("of the movie.", "その映画の", 0)]))],
 "エ　イ　ウ　ア", ["Craig moved the ending … とする。→「クレイグが結末を動かした」になってしまう。"], bun="Craig was moved by the emotional ending of the movie.")

q2 = card(7, 2, "どのような運動（What kind of）",
 "健康を維持するためにはどのような運動が最適ですか？<br>" + en("What（ ア exercise　イ kind　ウ is　エ of ）best for staying healthy?"),
 "「どのような～」＝ <b>What kind of</b> ～。そのあとに名詞、そのあとに is。",
 ("What kind of ～ ＝ どんな種類の～", tiles([("What", "どんな", 4), ("kind", "種類", 4), ("of", "の", 4), ("exercise", "運動", 1)]) + "<p>What kind of exercise で<b>ひとまとまり</b>（主語）。</p>"),
 ("語群の kind と of を見つける。", "What のあとに kind of がつながる。"),
 [("ひとまとまり", tiles([("What", "", 0), ("kind", "イ", 4, "イ"), ("of", "エ", 4, "エ"), ("exercise", "ア 運動", 1, "ア")])),
  ("そのあと", tiles([("What kind of exercise", "どんな運動が", 1), ("is", "ウ", 2, "ウ"), ("best …?", "最適", 0)]))],
 "イ　エ　ア　ウ", ["What is kind of exercise … とする。→ What kind of exercise はくっつけて1つ。"], bun="What kind of exercise is best for staying healthy?")

q3 = card(7, 3, "しっかり世話する（take good care of）",
 "友達にもらった犬をしっかり世話すると約束しました。<br>" + en("I promised to（ ア good　イ the dog　ウ care of　エ take ）that my friend gave me."),
 "「世話する」＝ take care of。「<b>しっかり</b>」の good は <b>care の前</b>に入れる。",
 ("take good care of ～ ＝ ～をしっかり世話する", tiles([("take", "", 1), ("good", "しっかり", 4), ("care of", "世話", 1), ("～", "何を", 2)])),
 ("to のあとは動詞の原形 → take から始める。", "promised to ＋ 動詞。語群の動詞は take。"),
 [("並べる", tiles([("take", "エ", 1, "エ"), ("good", "ア", 4, "ア"), ("care of", "ウ", 1, "ウ"), ("the dog", "イ 犬を", 2, "イ")])),
  ("そのあと", "<p>that my friend gave me（友達がくれた）が the dog を後ろから説明。</p>")],
 "エ　ア　ウ　イ", ["take care of good … とする。→ good は care の前。"], bun="I promised to take good care of the dog that my friend gave me.")

q4 = card(7, 4, "リラックスさせる（make ＋ 人 ＋ 動詞）",
 "音楽を聴くことで、長い一日の後にリラックスできます。<br>" + en("Listening to music can（ ア relaxed　イ you　ウ make　エ feel ）after a long day."),
 "「音楽を聴くことは、<b>あなたを</b>リラックスした気分に<b>させる</b>」と読みかえる。",
 ("make ＋ 人 ＋ 動詞の原形 ＝ 人に～させる", tiles([("make", "させる", 4), ("you", "人", 1), ("feel", "感じる（原形）", 2), ("relaxed", "リラックスした", 2)]) + "<p>make you <b>to</b> feel にはしない。</p>"),
 ("can のあとは動詞の原形 → make か feel。", "「させる」の make を先に置く。"),
 [("並べる", tiles([("make", "ウ", 4, "ウ"), ("you", "イ", 1, "イ"), ("feel", "エ", 2, "エ"), ("relaxed", "ア", 2, "ア")])),
  ("できた文", wg("Listening to music|can|make|you|feel relaxed|after a long day.", "音楽を聴くことは|できる|させる|あなたを|くつろいだ気分に|長い1日のあと"))],
 "ウ　イ　エ　ア", ["can feel you … とする。→「あなたを～させる」は make you。"], bun="Listening to music can make you feel relaxed after a long day.")

CARDS = [HEAD, q1, q2, q3, q4]
