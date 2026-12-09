# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("3問とも同じやり方", dt(["順番", "やること"], [["①", "2つの文を<b>上下に並べる</b>"], ["②", "<b>同じ所</b>を消して、<b>変わった所</b>だけ見る"], ["③", "変わった所の「<b>意味</b>」と「<b>形</b>」を考えて、1語を入れる"]]))

HEAD = head(5, "書きかえ（ほぼ同じ意味の文）",
    "上の文と下の文が<b>ほぼ同じ意味</b>になるように、（　）に1語を書く。",
    [("(1)", "didn't have any → had（　）", 2), ("(2)", "Do you know when the class（　）?", 3), ("(3)", "the（　）to ～（行き方）", 2)], extra=HOW)

q1 = card(5, 1, "not any ＝ no（1つも～ない）",
 en("He didn't have any money when he wanted to buy something to drink.<br>He had（　　）money when he wanted to buy something to drink."),
 "<b>didn't</b>（～ない）が消えても「お金が<b>なかった</b>」にする語を入れる。",
 ("not any ＝ no", tiles([("didn't have any", "少しも持っていなかった", 2), ("＝", "", 0), ("had no", "1つも持っていなかった", 4)])),
 ("上の文の didn't が、下の文で消えたことに気づく。", "消えた「ない」を money の前の1語で表す。"),
 [("2つの文を上下に", two(wg("He|*didn't have any|money", "彼は|少しも持っていなかった|お金を"), wg("He|had|!(　　)|money", "彼は|持っていた|？|お金を")))],
 "no", ["not と書く。→ had not money とは言わない。名詞の前で「0」は no。"], toan=["He had（ <span class='r'>no</span> ）money when he wanted to buy something to drink."])

q2 = card(5, 2, "Do you know when ＋ 主語 ＋ 動詞?",
 en("When does the class start? Do you know?<br>Do you know when the class（　　）?"),
 "2つの文が1つになって <b>does が消えた</b>。動詞の形を主語に合わせる。",
 ("文の中に入った疑問文", dt(["文", "語順"], [["When does the class start?", "疑問詞 ＋ does ＋ 主語 ＋ 動詞"], ["Do you know when the class <span class='r'>starts</span>?", "疑問詞 ＋ 主語 ＋ 動詞（ふつうの順）"]])),
 ("上の文の does が、下の文で消えたことに気づく。", "does が消えたぶん、動詞に s をつける。"),
 [("2つの文を上下に", two(wg("When|*does|the class|start?", "いつ|（する）|授業は|始まる？"), wg("Do you know|when|the class|!(　　)?", "知っていますか|いつ|授業が|始まるか"))),
  ("形", "<p>主語 the class は1つ（3人称）→ start に s → <span class='r'>starts</span>。</p>")],
 "starts", ["start と書く。→ does が消えたので s が必要。"], toan=["Do you know when the class（ <span class='r'>starts</span> ）?"])

q3 = card(5, 3, "the way to ～（～への行き方）",
 en("How can I get to Fukaya Station?<br>Can you tell me the（　　）to Fukaya Station?"),
 "「どうすれば行けるか」を「～への<b>行き方</b>」と<b>1語</b>で言う。",
 ("the way to ＋ 場所", tiles([("the way", "道・行き方", 4), ("to", "～への", 1), ("Fukaya Station", "深谷駅", 2)])),
 ("上の文の How can I get to（どうすれば行ける？）に印をつける。", "「どうやって行くか」＝ 行き方 ＝ way。"),
 [("2つの文を上下に", two(wg("*How can I get to|Fukaya Station?", "どうすれば行けますか|深谷駅に"), wg("Can you tell me|!the (　　)|to|Fukaya Station?", "教えてくれますか|～の行き方|～への|深谷駅")))],
 "way", ["road と書く。→ 道をたずねる決まった言い方は the way to ～。"], toan=["Can you tell me the（ <span class='r'>way</span> ）to Fukaya Station?"])

CARDS = [HEAD, q1, q2, q3]
