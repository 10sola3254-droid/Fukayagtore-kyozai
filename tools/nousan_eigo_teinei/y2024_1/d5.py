# -*- coding: utf-8 -*-
from nt import *
import nt
s = Src(nt.KEY, 5)

HEAD = daimon2(5, "長文（説明文：雲と天気）",
    "雲を見ると天気がわかる。雲が<b>高い</b>と天気がよく、<b>低い</b>と悪くなる。巻雲が厚く低くなると雨、積雲が朝から大きくなると雨、冷たい風と暗い雲はあらしのしるし。"
    "雲を読めるとピクニックなどの計画に役立つ、という説明文。",
    [("問1", "（㋐）同じ雲は2つとない", 2), ("問2", "（㋑）雲が低いと天気は？", 3), ("問3", "雲の3つの特徴", 3), ("問4", "並べかえ（3番目と5番目）", 1),
     ("問5", "（㋓）雲は何のしるし", 2), ("問6", "them が指すもの", 3), ("問7", "本文と合う英文", 2)],
    extra=dougu("本文の地図（日本語で）", pm(s) + "<p>雲の名前（cirrus 巻雲・cumulus 積雲）と、そのとき天気がどうなるかをセットで読む。</p>"))

q1 = (qhead("大問5 問1", "（㋐）同じ雲は2つとない", "") + mondai(s.prob(1)) +
 yaru("「空のどの2つの雲も（㋐）ではない。<b>でも</b>グループに分けられる」の（㋐）を選ぶ。") +
 dougu("No ～ ＝ どの～も…ない ／ but の前後は反対", "<p>No two clouds are the same ＝「<b>同じ</b>雲は2つとない」。but のあと「でもグループに分けられる」と反対の話が続く。</p>") +
 first("（㋐）の前の the と、後ろの but を見る。", "the ＋（㋐）の形と、but の反対の流れで決まる。") +
 step(1, "（㋐）の文", pm(s, 0) + sen(s.S("No two clouds"), "!0 *1", "空のどの2つの雲も（㋐）ではないが、それでも雲をグループに分けて名前をつけることはできる。")) +
 step(2, "選択肢を消す", oxs(s, 1)) +
 kotae("②　same", note="同じ") +
 machi(["① different にする。→ No（どの～も…ない）があるので「ちがう雲はない（全部同じ）」と逆の意味になる。"]))

q2 = (qhead("大問5 問2", "（㋑）雲が低いと天気は？", "") + mondai(s.prob(2)) +
 yaru("「雲が<b>高い</b>と天気は<b>よくなる</b>。でも雲が<b>低い</b>と天気は（㋑）」の（㋑）を選ぶ。") +
 dougu("反対の組み合わせ", dt(["", "反対"], [["higher（より高い）", "lower（より低い）"], ["better（よりよい）", "<span class='r'>worse（より悪い）</span>"]]) +
  "<p>bad － <b>worse</b> － worst、good － better － best。</p>") +
 first("文の前半と後半をくらべる。", "higher ⇔ lower と反対なら、better ⇔ worse も反対。") +
 step(1, "（㋑）の文", pm(s, 1) + sen(s.S("As a rule"), "^1 ^2 *3 ^3 !4", "ふつう、雲が高いと天気はよりよく、雲が低いと天気は（㋑）。")) +
 step(2, "選択肢を消す", oxs(s, 2)) +
 kotae("④　worse", note="より悪い") +
 machi(["① better にする。→ 高いときと同じになってしまう。低いときは反対の worse。"]))

q3 = (qhead("大問5 問3", "雲の3つの特徴", "") + mondai(s.prob(3)) +
 yaru("天気を予測するために知るべき、雲の<b>3つのこと</b>を選ぶ。") +
 dougu("コロン（:）の後ろに並ぶ", "<p>three things about clouds<b>:</b>（雲について3つのこと：）のあとに、3つが並んでいる。</p>") +
 first("three things を本文でさがし、コロンの後ろを読む。", "3つがまとめて書いてある。") +
 step(1, "3つのこと", pm(s, 1) + sen(s.S("To predict the weather"), "^1 !2 !3", "天気を予測するには、雲について3つのこと（動き・色・どう変わるか）を知るべきだ。") +
  tiles([("movements", "動き", 1, "1"), ("colors", "色", 2, "2"), ("how they change", "どう変わるか", 3, "3")])) +
 step(2, "選択肢を消す", oxs(s, 3)) +
 kotae("②　色、動き、変化") +
 machi(["①「大きさ」を入れる。→ 第3段落の get bigger（大きくなる）につられない。3つはコロンの後ろだけ。"]))

q4 = (qhead("大問5 問4", "並べかえ（3番目と5番目）", "") + mondai(s.prob(4)) +
 yaru("日本文「積雲は、<b>綿の玉のように見える</b><b>ふくらんだ雲</b>です」に合わせて7つを並べ、3番目と5番目を答える。") +
 dougu("名前 ＋ that ＋ 動詞 ／ look like ～", tiles([("puffy clouds", "ふくらんだ雲", 1, "名前"), ("that look like", "～のように見える", 3, "説明"), ("balls of cotton", "綿の玉", 2)]) +
  "<p>look like ～ ＝ ～のように見える。「綿の玉」＝ balls <b>of</b> cotton（日本語と順番が反対）。</p>") +
 first("骨組み「積雲はふくらんだ雲です」＝ are puffy clouds を作る。", "文の中心を先に作れば、残りは説明だけ。") +
 step(1, "かたまりを作る", tiles([("are", "1 です", 4), ("puffy clouds", "6 ふくらんだ雲", 1), ("that", "7", 3), ("look like", "4・3 のように見える", 3), ("balls of", "2・5 ～の玉", 2)])) +
 step(2, "全部並べてから数える",
  boxes([("Cumulus clouds", "", "fix"), ("are", "1", "a"), ("puffy clouds", "6", "a"), ("that", "7", "a"), ("look", "4", "a"), ("like", "3", "a"), ("balls", "2", "a"), ("of", "5", "a"), ("cotton.", "", "fix")]) +
  "<p>3番目 ＝ <span class='r'>that（7）</span>、5番目 ＝ <span class='r'>like（3）</span> → 7－3。</p>") +
 kotae("③　7－3", ["Cumulus clouds are puffy clouds that look like balls of cotton."]) +
 machi(["cotton balls と考えて of を最後にする。→ 「綿の玉」＝ balls of cotton。"]))

q5 = (qhead("大問5 問5", "（㋓）雲は何のしるし", "") + mondai(s.prob(5)) +
 yaru("「雲はあらしや雨のしるし<b>だけではない</b>。（㋓）のしるしにもなる」の（㋓）を選ぶ。2か所に<b>同じ語</b>が入る。") +
 dougu("not only ～ ＝ ～だけではない", "<p>あらし・雨<b>とはちがう</b>もの → よい天気。For example（たとえば）のあとに「1日中よい天気」とある。</p>") +
 first("（㋓）の次の For example の文を読む。", "例を見れば、何のしるしかがわかる。") +
 step(1, "（㋓）とその例", pm(s, 3) + sen(s.S("Clouds are not only signs"), "*0") + sen(s.S("They may also be a sign"), "!0") +
  sen(s.S("For example, / when cirrus clouds stay high"), "!3", "たとえば、巻雲が空の高いところにあってゆっくり動くときは、1日中よい天気になる。")) +
 step(2, "選択肢を消す", oxs(s, 5)) +
 kotae("④　good weather", note="よい天気") +
 machi(["③ bad weather にする。→ あらし・雨と同じ。not only（～だけではない）のあとは<b>ちがう</b>もの。"]))

q6 = (qhead("大問5 問6", "them が指すもの", "") + mondai(s.prob(6)) +
 yaru("「<b>それら</b>についてもう少し知れば、天気にくわしくなれる」の「それら」を選ぶ。") +
 dougu("them ＝ すぐ前の文の2つ以上のもの", "<p>すぐ前の文に the clouds（雲）がある。入れて読み、意味が通るか確かめる。</p>") +
 first("下線部のすぐ前の文を読む。", "A deeper understanding of the clouds（雲をよく知ること）とある。") +
 step(1, "すぐ前の文と下線部", pm(s, 4) + sen(s.S("A deeper understanding"), "!0") +
  sen(s.S("If you know a little more about them"), "*0", "それら（雲）についてもう少し知れば、天気にくわしくなれる。")) +
 step(2, "them に入れて読む", oxs(s, 6)) +
 kotae("②　clouds", note="雲") +
 machi(["① changes にする。→ 文章全体が「雲を読む」話。them ＝ 雲。"]))

q7 = (qhead("大問5 問7", "本文と合う英文", "") + mondai(s.prob(7)) +
 yaru("①〜④を日本語にして、本文とくらべて<b>×を消していく</b>。") +
 dougu("1語だけちがう選択肢に注意", dt(["選択肢の言葉", "本文"], [["only way（ただ1つの方法）", "one of them（方法の1つ）"], ["fine（晴れる）", "rain（雨）"], ["smaller（小さくなる）", "bigger（大きくなる）"]])) +
 first("④の breeze（風）を本文でさがす。", "めずらしい言葉なので、すぐ見つかる。") +
 step(1, "④の言葉を本文でさがす", pm(s, 2) + sen(s.S("If there's a sudden cool breeze"), "^0 ^1 !2", "急に冷たい風がふいて、暗いかみなり雲が出たら、あらしが来る。")) +
 step(2, "全部の選択肢を消す", oxs(s, 7)) +
 kotae("④") +
 machi(["③にする。→ 本文は get <b>bigger</b>（大きくなる）と雨。smaller は逆。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7]
