# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "（　）I was ten years old ― 10歳の「とき」", "後ろが<b>主語＋動詞</b>", "1"),
    (2, "（　）yet ― まだ届いていない", "yet ＋ still waiting（今も）", "2"),
    (3, "my sister（　）― 姉は好きではない", "質問の Do you like に合わせる", "3"),
    (4, "My brother（　）his leg yesterday", "yesterday ＝ 過去", "4"),
    (5, "as expensive（　）mine", "as ～ as のセット", "5"),
])

q1 = qcard(1, "1", "", "when ＋ 主語 ＋ 動詞（～するとき）",
 prob("My family lived in Australia (　　) I was ten years old." + ch("① during", "② for", "③ if", "④ when")) +
 askline("「私が10歳だった<b>とき</b>」。（　）の後ろは I was …（<b>主語＋動詞</b>）。") +
 chunks([("My family lived in Australia", "家族はオーストラリアに住んでいた", 1), ("when", "～とき", 4), ("I was ten years old", "私が10歳だった", 2)]) +
 ans("④　when") +
 ox([("①", "during ～の間", "×", "形が合わない", "後ろは名詞（during the summer）"), ("②", "for ～の間", "×", "形が合わない", "後ろは期間（for three years）"),
     ("③", "if もし～なら", "×", "意味が合わない", "過去の事実なので「もし」ではない"), ("④", "when ～とき", "○", "○", "when ＋ I was …")], head=("", "選択肢の意味", "", "理由")) +
 miss("during と for の後ろは<b>名詞</b>。主語＋動詞が続くなら when ／ while など。"))

q2 = qcard(2, "2", "", "現在完了（not ～ yet：まだ～ない）",
 prob("The baggage (　　) yet, so I'm still waiting for it." + ch("① didn't arrive", "② hasn't arrived", "③ isn't arriving", "④ won't arrive")) +
 askline("「荷物が<b>まだ</b>届いていないので、今も待っている」。yet とつながる形。") +
 steps(["yet（まだ）＋ still waiting（<b>今も</b>待っている）→ 過去から<b>今まで</b>続く「まだ～ない」。",
        "今までのことは現在完了 → <b>hasn't arrived</b>（主語 the baggage は1つ → has）。"], cap="2つの手がかり") +
 ans("②　hasn't arrived") +
 ox([("①", "didn't arrive 届かなかった", "×", "時がちがう", "過去だけの話。今も待っていることとつながらない"), ("②", "hasn't arrived まだ届いていない", "○", "○", "現在完了 ＋ yet"),
     ("③", "isn't arriving 到着しているところではない", "×", "形が合わない", "yet（まだ）と使うのは現在完了"), ("④", "won't arrive 届かないだろう", "×", "時がちがう", "未来。待っていることと合わない")], head=("", "選択肢の意味", "", "理由")) +
 miss("yet ／ already ／ just を見たら現在完了（have ／ has ＋ 過去分詞）を考える。"))

q3 = qcard(3, "3", "", "答えの文は質問の動詞に合わせる",
 prob("A：Do you like baseball?<br>B：Yes, I do, but my sister (　　)." + ch("① aren't", "② doesn't", "③ don't", "④ isn't")) +
 askline("「でも姉（妹）は<b>好きではない</b>」。like をくり返さずに言う形。") +
 steps(["質問は <b>Do</b> you like …?（一般動詞の文）→ 答えも do ／ does を使う。be動詞（isn't ／ aren't）は×。",
        "主語 my sister は3人称単数 → <b>doesn't</b>（後ろの like baseball は省略）。"], cap="2つの手がかり") +
 ans("②　doesn't") +
 ox([("①", "aren't", "×", "形が合わない", "be動詞。一般動詞 like の文と合わない"), ("②", "doesn't", "○", "○", "my sister（3人称単数）＋ doesn't (like)"),
     ("③", "don't", "×", "形が合わない", "主語が I ／ you ／ 複数のとき"), ("④", "isn't", "×", "形が合わない", "be動詞")], head=("", "選択肢", "", "理由")) +
 miss("I do の do につられて don't を選ばない。主語が my sister（1人・3人称）なら doesn't。"))

q4 = qcard(4, "4", "", "yesterday → 過去形（不規則動詞）",
 prob("My brother (　　) his leg yesterday." + ch("① breaking", "② breaks", "③ broke", "④ broken")) +
 askline("「兄（弟）は昨日脚を<b>骨折した</b>」。yesterday なので過去の形。") +
 tbl(["原形", "過去形", "過去分詞"], [["break（こわす・折る）", "<b>broke</b>", "broken"]]) +
 ans("③　broke") +
 ox([("①", "breaking", "×", "形が合わない", "be動詞がない"), ("②", "breaks", "×", "時がちがう", "現在の形。yesterday と合わない"),
     ("③", "broke", "○", "○", "過去形"), ("④", "broken", "×", "形が合わない", "過去分詞だけでは動詞にならない（has broken などにする）")], head=("", "選択肢", "", "理由")) +
 miss("break の過去形は broke、過去分詞は broken。breaked とは言わない。"))

q5 = qcard(5, "5", "", "as ～ as …（…と同じくらい～）",
 prob("His bicycle is as expensive (　　) mine." + ch("① as", "② like", "③ than", "④ to")) +
 askline("「彼の自転車は私のもの<b>と同じくらい</b>高い」。前の as とセットの語。") +
 chunks([("His bicycle is", "彼の自転車は", 0), ("as", "同じくらい", 4), ("expensive", "高い", 1), ("as", "～と", 4), ("mine", "私のもの", 0)]) +
 ans("①　as") +
 ox([("①", "as", "○", "○", "as ～ as のセット"), ("②", "like ～のように", "×", "形が合わない", "as ～ like とは言わない"),
     ("③", "than ～より", "×", "形が合わない", "than は more expensive than（比較級）とセット"), ("④", "to ～へ", "×", "形が合わない", "")], head=("", "選択肢", "", "理由")) +
 miss("前に <b>as</b> があれば後ろも as。than は「比較級（-er ／ more）」とセット。"))

D3 = dict(n=3, title="適語（句）選択", pt="", head=ASK + INTRO3, qs=[q1, q2, q3, q4, q5])
