# -*- coding: utf-8 -*-
from common import *

ASK7 = asklist([
    (1, "クレイグはその映画の感動的な結末に心を動かされました。", "受け身 be moved by ～"),
    (2, "健康を維持するためにはどのような運動が最適ですか？", "What kind of ～"),
    (3, "友達にもらった犬をしっかり世話すると約束しました。", "take good care of ～"),
    (4, "音楽を聴くことで、長い一日の後にリラックスできます。", "make ＋ 人 ＋ 動詞の原形"),
])

q1 = qcard(1, "(1)", "", "受け身 be moved by ～（～に感動する）",
 prob("クレイグはその映画の感動的な結末に心を動かされました。<br>" + en("Craig（ ア the emotional ending　イ moved　ウ by　エ was ）of the movie.")) +
 askline("「心を<b>動かされた</b>」＝ 受け身〈be動詞 ＋ 過去分詞〉と、「何に」の by。") +
 steps([("骨組み「クレイグは心を動かされた」＝ Craig was moved。move ＝ 心を動かす。", chunks([("Craig", "クレイグは", 0), ("was", "エ", 1), ("moved", "イ 心を動かされた", 1)])),
        ("「何に」は by のあと。", chunks([("Craig was moved", "心を動かされた", 0), ("by", "ウ ～によって", 4), ("the emotional ending", "ア 感動的な結末", 2), ("of the movie", "その映画の", 0)]))]) +
 grp(ans("エ　イ　ウ　ア"), touan("できあがる文", "Craig was moved by the emotional ending of the movie.")) +
 miss("× Craig moved the emotional ending（クレイグが結末を動かした、になる）"))

q2 = qcard(2, "(2)", "", "What kind of ～?（どんな種類の～）",
 prob("健康を維持するためにはどのような運動が最適ですか？<br>" + en("What（ ア exercise　イ kind　ウ is　エ of ）best for staying healthy?")) +
 askline("「<b>どのような</b>運動」をたずねる語順。") +
 steps([("語群に kind（種類）と of → What kind of ～ ＝「どんな種類の～」。", chunks([("What kind of", "イ エ どんな種類の", 4), ("exercise", "ア 運動", 1)])),
        ("What kind of exercise が主語。そのあとに is。", chunks([("What kind of exercise", "どんな運動が", 1), ("is", "ウ ～ですか", 2), ("best", "最適", 0), ("for staying healthy?", "健康を保つために", 0)]))]) +
 grp(ans("イ　エ　ア　ウ"), touan("できあがる文", "What kind of exercise is best for staying healthy?")) +
 miss("× What is kind of exercise（What kind of ＋ 名詞 はひとまとまり）"))

q3 = qcard(3, "(3)", "", "take good care of ～（～をしっかり世話する）",
 prob("友達にもらった犬をしっかり世話すると約束しました。<br>" + en("I promised to（ ア good　イ the dog　ウ care of　エ take ）that my friend gave me.")) +
 askline("「世話する」＝ take care of ～ と、「しっかり」の good を入れる場所。") +
 steps(["take care of ～ ＝「～を世話する」。",
        ("good は care（世話）の前 → take <b>good</b> care of ～ ＝「しっかり世話する」。", chunks([("take", "エ", 1), ("good", "ア しっかり", 4), ("care of", "ウ 世話する", 1), ("the dog", "イ 犬を", 2), ("that my friend gave me", "友達がくれた", 0)]))]) +
 grp(ans("エ　ア　ウ　イ"), touan("できあがる文", "I promised to take good care of the dog that my friend gave me.")) +
 miss("× take care of good（good は care の前）"))

q4 = qcard(4, "(4)", "", "make ＋ 人 ＋ 動詞の原形（人に～させる）",
 prob("音楽を聴くことで、長い一日の後にリラックスできます。<br>" + en("Listening to music can（ ア relaxed　イ you　ウ make　エ feel ）after a long day.")) +
 askline("「音楽が<b>あなたをリラックスさせる</b>」と読みかえる。") +
 steps(["主語は Listening to music（音楽を聴くこと）。can のあとは動詞の原形。",
        ("make ＋ 人 ＋ 動詞の原形 ＝「人に～させる」。feel relaxed ＝ リラックスした気分になる。",
         chunks([("Listening to music", "音楽を聴くことは", 0), ("can", "できる", 0), ("make", "ウ させる", 4), ("you", "イ あなたを", 1), ("feel relaxed", "エ ア リラックスした気分に", 2)]))]) +
 grp(ans("ウ　イ　エ　ア"), touan("できあがる文", "Listening to music can make you feel relaxed after a long day.")) +
 miss("× make you to feel（make のあとは to をつけない）"))

D7 = dict(n=7, title="並べかえ", pt="", head=ASK7 + INTRO7, qs=[q1, q2, q3, q4])
