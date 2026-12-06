# -*- coding: utf-8 -*-
from common import *

ASK7 = asklist([
    (1, "火を使うときには気を付けなければならない。", "have to ＋ be careful"),
    (2, "ピアノを弾くことは私にとってとても楽しい。", "～ing が主語"),
    (3, "マレーシアでは英語を話す多くの人々に会えるでしょう。", "名詞 ＋ ～ing"),
    (4, "私たちは私たちの犬をシロと呼びます。", "call A B"),
])

q1 = qcard(1, "(1)", "", "have to be careful（気をつけなければならない）",
 prob("火を使うときには気を付けなければならない。<br>" + en("You（ ア to　イ be　ウ have　エ careful ）when you use fire.")) +
 askline("「気をつけ<b>なければならない</b>」の語順。") +
 steps(["「～しなければならない」＝ <b>have to ＋ 動詞の原形</b>。",
        ("careful（注意深い）は形容詞なので、動詞 be をつけて be careful（気をつける）。", chunks([("You", "あなたは", 0), ("have to", "ウ ア ～しなければならない", 4), ("be careful", "イ エ 気をつける", 1), ("when you use fire", "火を使うとき", 0)]))]) +
 grp(ans("ウ　ア　イ　エ"), touan("できあがる文", "You have to be careful when you use fire.")) +
 miss("× have to careful（careful は形容詞。be が必要）"))

q2 = qcard(2, "(2)", "", "～ing が主語（～することは）",
 prob("ピアノを弾くことは私にとってとても楽しい。<br>" + en("（ ア the piano　イ a lot of fun　ウ is　エ playing ）for me.")) +
 askline("主語「<b>ピアノを弾くこと</b>は」の作り方。") +
 steps(["「ピアノを弾くこと」＝ playing the piano。<b>～ing</b> で「～すること」になり、主語にできる。",
        ("骨組み「～は…です」。", chunks([("Playing the piano", "エ ア ピアノを弾くことは", 4), ("is", "ウ ～です", 1), ("a lot of fun", "イ とても楽しい", 2), ("for me", "私にとって", 0)]))]) +
 grp(ans("エ　ア　ウ　イ"), touan("できあがる文", "Playing the piano is a lot of fun for me.")) +
 miss("文の最初の語は大文字（Playing）。～ing の主語は1つと数えるので is。"))

q3 = qcard(3, "(3)", "", "名詞 ＋ ～ing ＋ 語句（～している…）",
 prob("マレーシアでは英語を話す多くの人々に会えるでしょう。<br>" + en("In Malaysia, you will（ ア many people　イ meet　ウ speaking　エ English ）.")) +
 askline("「<b>英語を話す</b>多くの人々」の語順。") +
 steps(["骨組み「あなたは会うだろう」→ you will meet（will のあとに イ meet）。",
        ("「だれに」を置き、説明を<b>後ろ</b>につける。", chunks([("you will meet", "イ 会うだろう", 0), ("many people", "ア 多くの人々に", 1), ("speaking English", "ウ エ 英語を話している", 4)]))]) +
 grp(ans("イ　ア　ウ　エ"), touan("できあがる文", "In Malaysia, you will meet many people speaking English.")) +
 miss("日本語は「英語を話す→人々」の順。英語は「人々←英語を話している」と後ろから説明する。"))

q4 = qcard(4, "(4)", "", "call A B（AをBと呼ぶ）",
 prob("私たちは私たちの犬をシロと呼びます。<br>" + en("We（ ア Shiro　イ our　ウ call　エ dog ）.")) +
 askline("「<b>私たちの犬を</b>」「<b>シロと</b>」の順番。") +
 steps(["骨組み「私たちは呼ぶ」→ We call。",
        ("<b>call A B</b> ＝ AをBと呼ぶ。「を」の A が先、「と」の B があと。", chunks([("We", "私たちは", 0), ("call", "ウ 呼ぶ", 1), ("our dog", "イ エ 私たちの犬を（A）", 4), ("Shiro", "ア シロと（B）", 2)]))]) +
 grp(ans("ウ　イ　エ　ア"), touan("できあがる文", "We call our dog Shiro.")) +
 miss("name A B（AをBと名づける）も同じ語順。"))

D7 = dict(n=7, title="並べかえ", pt="", head=ASK7 + INTRO7, qs=[q1, q2, q3, q4])
