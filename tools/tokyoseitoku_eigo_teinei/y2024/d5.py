# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("3問とも同じやり方", dt(["順番", "やること"], [["①", "2つの文を<b>上下に並べる</b>"], ["②", "<b>同じ所</b>を消して、<b>変わった所</b>だけ見る"], ["③", "変わった所の「<b>意味</b>」と「<b>形</b>」を考えて、1語を入れる"]]))

HEAD = head(5, "書きかえ（ほぼ同じ意味の文）",
    "上の文と下の文が<b>ほぼ同じ意味</b>になるように、（　）に1語を書く。",
    [("(1)", "your backpack → 1語で", 3), ("(2)", "If ～ → 命令文, ～", 2), ("(3)", "2年間 → 2年前", 2)], extra=HOW)

q1 = card(5, 1, "your backpack ＝ yours（あなたのもの）",
 en("I have a new backpack for school; where is your backpack?<br>This is my new backpack for school; where is（　　）?"),
 "「あなたの<b>リュック</b>」の2語を、<b>1語</b>で言いかえる。",
 ("～のもの", dt(["人", "～の", "～のもの"], [["私", "my", "mine"], ["<span class='r'>あなた</span>", "your", "<span class='r'>yours</span>"], ["彼", "his", "his"], ["彼女", "her", "hers"]])),
 ("（　）のあとに名詞がないことを見る。", "名詞がない → 「～の」ではなく「～のもの」。"),
 [("2つの文を上下に", two(wg("where is|^your backpack?", "どこにある？|あなたのリュック"), wg("where is|!(　　)?", "どこにある？|？"))),
  ("1語にする", "<p>your backpack（あなたのリュック）＝ <span class='r'>yours</span>（あなたのもの）。</p>")],
 "yours", ["your と書く。→ your のあとには名詞が必要。名詞がないので yours。"], toan=["This is my new backpack for school; where is（ <span class='r'>yours</span> ）?"])

q2 = card(5, 2, "If ～ ＝ 命令文, and ～",
 en("If you practice speaking English every day, you will get better at it.<br>Practice speaking English every day,（　　）you will get better at it."),
 "「もし～すれば」が「～しなさい。<b>そうすれば</b>」に変わった。",
 ("命令文のあとの and と or", dt(["形", "意味"], [["命令文, <span class='r'>and</span> ～.", "<span class='r'>…しなさい、そうすれば～</span>"], ["命令文, or ～.", "…しなさい、さもないと～"]])),
 ("下の文の最初が Practice（練習しなさい）＝ 命令文なのを見る。", "命令文のあとの「そうすれば」は and。"),
 [("2つの文を上下に", two(wg("*If you|practice … every day,|you will get better at it.", "もしあなたが|毎日練習すれば|上手になるだろう"),
                       wg("*Practice|… every day,|!(　　)|you will get better at it.", "練習しなさい|毎日|？|上手になるだろう"))),
  ("当てはめる", "<p>練習しなさい、<b>そうすれば</b>上手になる → <span class='r'>and</span>。</p>")],
 "and", ["or と書く。→ or は「さもないと」。反対の意味になる。"], toan=["Practice speaking English every day,（ <span class='r'>and</span> ）you will get better at it."])

q3 = card(5, 3, "for two years（2年間）→ two years ago（2年前）",
 en("I have lived in this city for two years since my dad's job brought us here.<br>I moved to this city two years（　　）for my dad's job, and we still live here."),
 "「2年間ずっと住んでいる」を「<b>2年前</b>に引っ越した」に言いかえる。",
 ("ago ＝ （今から）～前に", tiles([("two years", "2年", 1), ("ago", "前に", 4)])),
 ("下の文の moved（引っ越した）を見る。", "引っ越したのはいつ？ → 今から2年前。"),
 [("2つの文を上下に", two(wg("I have lived|in this city|*for two years", "ずっと住んでいる|この町に|2年間"), wg("I moved|to this city|two years|!(　　)", "引っ越した|この町に|2年|？"))),
  ("年表にする", tiles([("2年前", "引っ越した", 2), ("→", "", 0), ("今", "まだ住んでいる", 1)]) + "<p>今から～前 → <span class='r'>ago</span>。</p>")],
 "ago", ["before と書く。→「今から～前」は ago。"], toan=["I moved to this city two years（ <span class='r'>ago</span> ）for my dad's job, …"])

CARDS = [HEAD, q1, q2, q3]
