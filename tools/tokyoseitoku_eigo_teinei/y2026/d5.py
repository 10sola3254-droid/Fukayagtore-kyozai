# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("3問とも同じやり方", dt(["順番", "やること"], [["①", "2つの文を<b>上下に並べる</b>"], ["②", "<b>同じ所</b>を消して、<b>変わった所</b>だけ見る"], ["③", "変わった所の「<b>意味</b>」と「<b>形</b>」を考えて、1語を入れる"]]))

HEAD = head(5, "書きかえ（ほぼ同じ意味の文）",
    "上の文と下の文が<b>ほぼ同じ意味</b>になるように、（　）に1語を書く。答えは<b>決まった言いかえ</b>なので、型を覚えれば毎年使える。",
    [("(1)", "上手に → 上手な", 3), ("(2)", "like ＝ be fond of", 2), ("(3)", "so ⇔ because", 3)], extra=HOW)

q1 = card(5, 1, "上手に（well）→ 上手な（good）",
 en("They play baseball well.<br>They are（　　）baseball players."),
 "「上手に野球をする」を「<b>上手な</b>野球選手だ」に言いかえる。",
 ("well と good", dt(["語", "意味", "説明するもの"], [["well", "上手に", "動作（play など）"], ["<span class='r'>good</span>", "<span class='r'>上手な</span>", "人・物（players など）"]])),
 ("（　）のすぐ後ろの語を見る → baseball players（人）。", "人の前に置いて「上手な」と言う語を入れる。"),
 [("2つの文を上下に", two(wg("They|play|baseball|*well.", "彼らは|する|野球を|上手に"), wg("They|are|!(　　)|^baseball players.", "彼らは|～だ|？|野球選手"))),
  ("当てはめる", wg("They|are|!good|baseball players.", "彼らは|～だ|上手な|野球選手", "彼らは上手な野球選手だ。"))],
 "good", ["well をそのまま入れる。→（　）の後ろが players（人）なので good。"], toan=["They are（ <span class='r'>good</span> ）baseball players."])

q2 = card(5, 2, "like ＝ be fond of",
 en("I like to fish in the sea.<br>I am（　　）of fishing in the sea."),
 "「～が好きだ」を〈am ＋（　）＋ of〉の形で言う語を入れる。",
 ("「好き」の言いかえ", tiles([("like ～", "～が好き", 1), ("＝", "", 0), ("be fond of ～", "～が好き", 4, "セットで覚える")]) + "<p>fond ＝ フォンド。つづりに注意。</p>"),
 ("（　）の後ろの of を見る。", "be ○ of で「好き」になる語は fond だけ。"),
 [("2つの文を上下に", two(wg("I|*like to fish|in the sea.", "私は|釣りをするのが好き|海で"), wg("I|*am|!(　　)|*of fishing|in the sea.", "私は|～だ|？|釣りをすること|海で"))),
  ("当てはめる", wg("I|am|!fond|of|fishing|in the sea.", "私は|～だ|好きな|～が|釣りをすること|海で", "私は海で釣りをするのが好きだ。") + "<p>of のあとなので fish は fishing（ing の形）になっている。</p>")],
 "fond", ["fun や found と書く。→ f・o・n・d の4文字。"], toan=["I am（ <span class='r'>fond</span> ）of fishing in the sea."])

q3 = card(5, 3, "so ⇔ because（順番が入れかわる）",
 en("I didn't have a dictionary, so I didn't understand this word.<br>I didn't understand this word（　　）I didn't have a dictionary."),
 "文の順番が入れかわったことに気づき、<b>理由</b>の前に置く語を入れる。",
 ("so と because", dt(["語", "意味", "あとに来るもの"], [["so", "だから", "結果"], ["<span class='r'>because</span>", "<span class='r'>なぜなら</span>", "理由"]]) + "<p>理由, <b>so</b> 結果 ＝ 結果 <b>because</b> 理由</p>"),
 ("2つの文を「理由」と「結果」に分ける。", "（　）のあとが理由なら because。"),
 [("2つの文を上下に", two(wg("I didn't have a dictionary,|*so|I didn't understand this word.", "理由：辞書がなかった|だから|結果：わからなかった"),
                       wg("I didn't understand this word|!(　　)|I didn't have a dictionary.", "結果：わからなかった|？|理由：辞書がなかった"))),
  ("当てはめる", "<p>（　）のあとは<b>理由</b> → <span class='r'>because</span>（なぜなら）。</p>")],
 "because", ["so をそのまま入れる。→ 順番が入れかわったので because。"], toan=["I didn't understand this word（ <span class='r'>because</span> ）I didn't have a dictionary."], note="since・as・for も正解")

CARDS = [HEAD, q1, q2, q3]
