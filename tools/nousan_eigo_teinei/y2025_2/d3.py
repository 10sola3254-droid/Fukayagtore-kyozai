# -*- coding: utf-8 -*-
from nt import *
import nt
s = Src(nt.KEY, 3)

HEAD = daimon2(3, "（　）に入る語を選ぶ（文法）",
    "英文の（　）に入る語を4つから選ぶ。本文を読む問題ではないので、<b>（　）のまわりの2〜3語</b>だけ見ればよい。",
    [("(1)", "「10歳だったとき」の when", 2), ("(2)", "「まだ届いていない」", 2), ("(3)", "Yes, I do の続き", 2), ("(4)", "yesterday → 過去形", 3), ("(5)", "as ～ as", 3)],
    extra=dougu("この大問の解き方（3つのチェック）",
      dt(["チェック", "見る所", "例"], [["① （　）の後ろ", "名前？ 文（主語＋動詞）？", "（　）I was ten"],
                                    ["② 時の言葉", "yesterday・yet など", "yesterday → 過去形"],
                                    ["③ セットの言葉", "いっしょに使う語", "as ～ <b>as</b>"]]) +
      "<p>1つでも合わない選択肢は×。<b>消していって</b>、残ったものが答え。</p>"))

q1 = (qhead("大問3 (1)", "「10歳だったとき」の when", "") + mondai(s.prob(1)) +
 yaru("「<b>私が10歳だったとき</b>、家族はオーストラリアに住んでいた」の「とき」を選ぶ。") +
 dougu("後ろが「文」なら when", dt(["語", "後ろに来るもの", "例"], [["<span class='r'>when</span>", "<b>文</b>（主語＋動詞）", "when <b>I was</b> ten"], ["during", "名前", "during the summer"], ["for", "期間", "for three years"]])) +
 first("（　）の後ろが「名前」か「文」かを見る。", "I was ～ は主語＋動詞 → 文。") +
 step(1, "（　）の後ろ", wg("My family|lived in Australia|( ? )|^I was|ten years old.", "私の家族は|オーストラリアに住んでいた|（？）|私は～だった|10歳", "私が10歳だった（？）、家族はオーストラリアに住んでいた。")) +
 step(2, "選択肢を消す", oxs(s, 1)) +
 kotae("④　when", note="～とき") +
 machi(["③ if にする。→ 過去に本当にあったことなので「もし」ではない。"]))

q2 = (qhead("大問3 (2)", "「まだ届いていない」", "") + mondai(s.prob(2)) +
 yaru("「荷物が<b>まだ届いていない</b>ので、今も待っている」の形を選ぶ。") +
 dougu("yet を見たら現在完了", dt(["形", "意味"], [["<span class='r'>hasn't arrived yet</span>", "<span class='r'>まだ届いていない</span>（今も）"], ["didn't arrive", "届かなかった（昔のこと）"], ["won't arrive", "届かないだろう（これから）"]])) +
 first("文の中の yet（まだ）を見る。", "yet は現在完了（have / has ＋ 過去分詞）とセット。") +
 step(1, "yet と still", wg("The baggage|( ? )|*yet,|so|I'm still waiting|for it.", "荷物は|（？）|まだ|だから|私は今も待っている|それを", "荷物はまだ（？）ので、今も待っている。")) +
 step(2, "選択肢を消す", oxs(s, 2)) +
 kotae("②　hasn't arrived", note="まだ届いていない") +
 machi(["① didn't arrive にする。→ 昔のことだけになり、「今も待っている」とつながらない。yet → 現在完了。"]))

q3 = (qhead("大問3 (3)", "Yes, I do の続き", "") + mondai(s.prob(3)) +
 yaru("「私は好き。でも<b>姉（妹）は好きではない</b>」の「好きではない」を、like をくり返さずに言う形を選ぶ。") +
 dougu("主語で don't と doesn't を分ける", dt(["主語", "形"], [["I・you・2人以上", "don't"], ["<span class='r'>1人（he・she・my sister）</span>", "<span class='r'>doesn't</span>"]]) +
  "<p>like は一般動詞 → be動詞（aren't・isn't）は使わない。</p>") +
 first("（　）の前の主語 my sister を見る。", "my sister は1人（3人称）→ doesn't。") +
 step(1, "主語は my sister", wg("Yes,|I do,|but|^my sister|( ? ).", "はい|私は好き|でも|私の姉（妹）は|（？）", "はい、私は好きです。でも姉（妹）は（好きでは）ない。")) +
 step(2, "選択肢を消す", oxs(s, 3)) +
 kotae("②　doesn't") +
 machi(["I do につられて don't にする。→ 主語は my sister（1人）なので doesn't。"]))

q4 = (qhead("大問3 (4)", "yesterday → 過去形", "") + mondai(s.prob(4)) +
 yaru("「兄（弟）は<b>きのう</b>脚を骨折した」。yesterday なので過去形を選ぶ。") +
 dougu("break の形", dt(["形", "英語"], [["今", "break(s)"], ["<span class='r'>過去</span>", "<span class='r'>broke</span>"], ["過去分詞", "broken（has broken などで使う）"], ["～ing", "breaking（is breaking などで使う）"]])) +
 first("文の最後の yesterday を見る。", "きのうのこと → 過去形。") +
 step(1, "yesterday", wg("My brother|( ? )|his leg|*yesterday.", "私の兄（弟）は|（？）|彼の脚を|きのう", "兄（弟）はきのう脚を骨折した。")) +
 step(2, "選択肢を消す", oxs(s, 4)) +
 kotae("③　broke", note="こわした・骨折した") +
 machi(["④ broken にする。→ broken は has broken のように使う形。1語だけでは過去形にならない。"]))

q5 = (qhead("大問3 (5)", "as ～ as", "") + mondai(s.prob(5)) +
 yaru("「彼の自転車は、私のものと<b>同じくらい</b>高い」。前の as とセットの語を選ぶ。") +
 dougu("as ～ as … ＝ …と同じくらい～", tiles([("as", "同じくらい", 1), ("expensive", "高い", 0), ("as", "～と", 1), ("mine", "私のもの", 2)]) +
  "<p>前に as があれば、後ろも <b>as</b>。than は -er・more とセット。</p>") +
 first("（　）の前に as があるかを見る。", "as expensive の as がある → 後ろも as。") +
 step(1, "as を見つける", wg("His bicycle|is|*as|expensive|( ? )|mine.", "彼の自転車は|～である|同じくらい|高い|（？）|私のもの", "彼の自転車は、私のものと同じくらい高い。")) +
 step(2, "選択肢を消す", oxs(s, 5)) +
 kotae("①　as") +
 machi(["③ than にする。→ than は more expensive than のとき。as があれば as。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5]
