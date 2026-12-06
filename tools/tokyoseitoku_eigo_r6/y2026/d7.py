# -*- coding: utf-8 -*-
from common import *

ASK7 = asklist([
    (1, "これは昨日壊された窓です。", "名詞 ＋ 過去分詞（～された）"),
    (2, "これは日本で最も高い山の一つです。", "one of the ＋ 最上級 ＋ 複数名詞"),
    (3, "あなたのお兄さんはどの国へ行ったことがありますか。", "What country ＋ 現在完了の疑問文"),
    (4, "彼女はミーという名の猫を飼っている。", "名詞 ＋ which ＋ 動詞"),
])

INTRO7 = ('<div class="lead"><b>この大問の解き方</b>　日本文の意味になるように、（　）内のア～エの語（句）を並べかえて、記号で答える。'
          'いきなり全部を並べない。① 日本文から「<b>だれが・どうする</b>」の骨組みを作る　② 残りの語をまとまりにして後ろにつける。</div>')

q1 = qcard(1, "(1)", "", "名詞 ＋ 過去分詞（～された…）",
 prob("これは昨日壊された窓です。<br><span class='en'>（ア this　イ broken　ウ the window　エ is ）yesterday.</span>") +
 askline("「これは窓です」の骨組みに、「昨日壊された」をつける。") +
 steps([("骨組み「これは窓です」＝ This is the window.（ア → エ → ウ）",
         chunks([("This", "ア これは", 1), ("is", "エ です", 1), ("the window", "ウ 窓", 1)])),
        ("残りの broken（壊された）は the window の説明。yesterday がつくので、名詞の<b>後ろ</b>に置く。",
         chunks([("This is the window", "これは窓です", 0), ("broken yesterday", "イ 昨日壊された", 4)]))]) +
 grp(ans("ア　エ　ウ　イ"), touan("できあがる文", "This is the window broken yesterday.")) +
 miss("broken を the window の前に置かない。過去分詞に語句（yesterday）がつくときは名詞の後ろ。"))

q2 = qcard(2, "(2)", "", "one of the ＋ 最上級 ＋ 複数名詞",
 prob("これは日本で最も高い山の一つです。<br><span class='en'>This is（ ア highest　イ the　ウ of　エ one ）mountains in Japan.</span>") +
 askline("「最も高い山（たち）の<b>1つ</b>」の語順。") +
 steps(["mountains と s がついている（たくさんの山）のがヒント。その中の「1つ」＝ one of ～。",
        ("one → of → the → highest → mountains の順に並べる。",
         chunks([("one", "エ 1つ", 4), ("of", "ウ ～の", 1), ("the", "イ", 1), ("highest", "ア 最も高い", 1), ("mountains", "山（たち）", 0)]))]) +
 grp(ans("エ　ウ　イ　ア"), touan("できあがる文", "This is one of the highest mountains in Japan.")) +
 miss("one of のあとの名詞は複数形（mountains）。the highest mountain（単数）にはならない。"))

q3 = qcard(3, "(3)", "", "疑問詞 ＋ 現在完了の疑問文",
 prob("あなたのお兄さんはどの国へ行ったことがありますか。<br><span class='en'>（ ア your brother　イ has　ウ what country　エ been ）to ?</span>") +
 askline("「<b>どの国</b>へ行ったことがあるか」をたずねる文の語順。") +
 steps([("まず、ふつうの文で考える。「行ったことがある」＝ have been to ～。主語は1人なので has。",
         chunks([("Your brother", "お兄さんは", 1), ("has been to", "行ったことがある", 2), ("France", "フランスに", 3)])),
        ("France の所を what country（どの国）にかえて文の最初へ。残りは疑問文の語順（has を主語の前）。to は最後に残る。",
         chunks([("What country", "ウ どの国", 4), ("has", "イ", 2), ("your brother", "ア お兄さんは", 1), ("been to ?", "エ 行ったことがある", 2)]))]) +
 grp(ans("ウ　イ　ア　エ"), touan("できあがる文", "What country has your brother been to?")) +
 miss("× What country your brother has been to?（疑問文なので has を主語の前に出す）"))

q4 = qcard(4, "(4)", "", "which で名詞に説明をつける",
 prob("彼女はミーという名の猫を飼っている。<br><span class='en'>She has（ ア called　イ a cat　ウ is　エ which ）Mie.</span>") +
 askline("「猫を飼っている」に「ミーと<b>呼ばれている</b>」という説明をつなぐ。") +
 steps(["骨組み「彼女は猫を飼っている」＝ She has a cat. → 最初は イ a cat。",
        "語群に called がある → 「ミーと呼ばれている」＝ <b>is called Mie</b>。",
        ("which で a cat に説明をつなぐ。which は、もの・動物を後ろから説明するつなぎの語。",
         chunks([("She has a cat", "イ 猫を飼っている", 1), ("which", "エ （その猫は）", 4), ("is called", "ウ ア 呼ばれている", 2), ("Mie", "ミーと", 0)]))]) +
 grp(ans("イ　エ　ウ　ア"), touan("できあがる文", "She has a cat which is called Mie.")) +
 miss("which のすぐあとに動詞（is called）が続く。× a cat which called is"))

D7 = dict(n=7, title="並べかえ", pt="", head=ASK7 + INTRO7, qs=[q1, q2, q3, q4])
