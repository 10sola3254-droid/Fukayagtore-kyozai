# -*- coding: utf-8 -*-
from common import *

def s(en_, ja):
    return sl(en_, ja, label="")

ASK = asklist([
    (1, "The Statue of Liberty … に続くもの", "第1段落：どこにあるか", "(1)"),
    (2, "本文に<b>書かれていない</b>もの", "第2段落：だれが・どこで作ったか", "(2)"),
    (3, "The statue … に続くもの", "第3段落：色と大きさ", "(3)"),
    (4, "本文によると …", "第4段落：数字（600・four million・料金）", "(4)"),
])

W = words([
    ("statue", "ス<b>タ</b>チュー", "像"), ("liberty", "<b>リ</b>バティ", "自由"),
    ("symbol", "<b>スィ</b>ンボル", "シンボル・象徴"), ("freedom", "フ<b>リー</b>ダム", "自由"),
    ("not only A but also B", "ノット <b>オ</b>ウンリィ", "AだけでなくBも"), ("globally", "グ<b>ロ</b>ウバリィ", "世界中で"),
    ("design", "ディ<b>ザ</b>イン", "デザインする"), ("relationship", "リ<b>レ</b>イションシップ", "関係"),
    ("chain", "<b>チェ</b>イン", "くさり"), ("freely", "フ<b>リー</b>リィ", "自由に"),
    ("light green", "<b>ラ</b>イト グ<b>リー</b>ン", "うすい緑色"), ("floor", "フ<b>ロ</b>ア", "階"),
    ("more than ～", "モア <b>ザ</b>ン", "～より多く"), ("million", "<b>ミ</b>リオン", "100万"),
    ("tourist", "<b>トゥ</b>アリスト", "観光客"), ("surprisingly", "サプ<b>ラ</b>イズィングリィ", "おどろいたことに"),
    ("free", "フ<b>リー</b>", "無料の"), ("pay for ～", "<b>ペ</b>イ", "～の代金をはらう"),
])

P = passage("本文（自由の女神）",
 para("第1段落：どこにあるか") +
 s("The Statue of Liberty is a famous symbol of freedom / [[1:not only in America, / but also globally.]]", "自由の女神は自由の有名なシンボルだ / アメリカだけでなく / 世界中でも。") +
 s("[[1:It is on Liberty Island / in New York City.]]", "それはリバティ島にある / ニューヨーク市の。") +
 s("[[1:The statue is one of the first things / people see / when they come to New York by boat.]]", "その像は最初のものの1つだ / 人々が見る / 船でニューヨークに来るときに。") +
 para("第2段落：歴史") +
 s("The history of the Statue of Liberty / is interesting.", "自由の女神の歴史は / おもしろい。") +
 s("[[2:It was designed and made / in France.]]", "それはデザインされ、作られた / フランスで。") +
 s("[[2:In 1886, / it was given to America / to help the relationship / between the two countries.]]", "1886年に、 / それはアメリカにおくられた / 関係をよくするために / 2つの国の間の。") +
 s("Liberty is a Roman goddess, / and there are broken chains / at her feet.", "リバティはローマの女神で、 / こわれたくさりがある / 足もとに。") +
 s("[[2:This is a strong message / that everyone should live their life freely.]]", "これは強いメッセージだ / だれもが自由に生きるべきだという。") +
 para("第3段落：見やすい2つの理由") +
 s("The statue is easy to see / for two reasons.", "その像は見やすい / 2つの理由で。") +
 s("[[3:One is its color.]]", "1つはその色だ。") +
 s("[[3:It is light green, / which is very different / from New York's dark gray buildings.]]", "それはうすい緑色で、 / それはとてもちがっている / ニューヨークの暗い灰色の建物と。") +
 s("The other reason is / it is very big.", "もう1つの理由は / とても大きいことだ。") +
 s("In fact, / it is 93 meters tall.", "実際、 / 高さは93メートルある。") +
 s("[[3:That is the same / as a building with 30 floors.]]", "それは同じだ / 30階建ての建物と。") +
 para("第4段落：雷・観光客・料金") +
 s("[[4:The Statue of Liberty is hit by lightning / more than 600 times a year.]]", "自由の女神には雷が落ちる / 1年に600回より多く。") +
 s("However, / it is a popular tourist spot.", "しかし、 / 人気の観光地だ。") +
 s("[[4:About four million tourists / visit it every year.]]", "約400万人の観光客が / 毎年そこを訪れる。") +
 s("Surprisingly, / the statue is free to visit.", "おどろいたことに、 / 像の見学は無料だ。") +
 s("[[4:However, / you must pay for the boat ride / to get to the island.]]", "しかし、 / 船の料金をはらわなければならない / 島に行くための。") +
 s("The cost for an adult is ¥3,750, / and for people under 16 years old / it is ¥2,425.", "大人の料金は3,750円で、 / 16歳より下の人は / 2,425円だ。") +
 note("（注）Statue of Liberty 自由の女神　goddess 女神　lightning 雷"))

q1 = qcard(1, "(1)", "", "自由の女神はどこにあるか",
 prob("The Statue of Liberty" + chl("ア　is the first thing all visitors see in New York.", "イ　cannot be seen if you are traveling by boat.",
                                    "ウ　is famous only in New York and in America.", "エ　can be found in New York on Liberty Island.")) +
 askline("第1段落の3つの文と、選択肢を1つずつくらべる。") +
 link(1, [("can be found … on Liberty Island", "リバティ島で見つけられる（＝ある）", "It is on Liberty Island", "リバティ島にある", "＝", "選択肢の言葉", "本文の言葉")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("エ　can be found in New York on Liberty Island.") +
 ox([("ア", "ニューヨークで<b>すべての</b>観光客が最初に見るものだ", "×", "一部", "<b>one of</b> the first things ／ 船で来る人の話"),
     ("イ", "船で旅をしていると見えない", "×", "逆", "船で来ると最初に見える"),
     ("ウ", "ニューヨークとアメリカ<b>だけ</b>で有名だ", "×", "逆", "not only in America, but also globally"),
     ("エ", "ニューヨークのリバティ島にある", "○", "○", "It is on Liberty Island in New York City.")]) +
 miss("all・only のような<b>強い言葉</b>が入った選択肢は、本文とずれていることが多い。"))

q2 = qcard(2, "(2)", "", "本文に書かれて「いない」ものをえらぶ",
 prob("The story did NOT say" + chl("ア　an American made the statue in New York in 1886.", "イ　people everywhere should be allowed to live freely.",
                                    "ウ　America received the statue from France in 1886.", "エ　the statue was a present to make relations better.")) +
 askline("<b>NOT</b> に注意。本文に<b>書いていないもの</b>が答え。書いてある3つを消す。") +
 ans("ア　an American made the statue in New York in 1886.") +
 ox([("ア", "1886年にアメリカ人がニューヨークで像を作った", "○", "書いていない", "designed and made <b>in France</b>（フランスで作られた）"),
     ("イ", "どこの人も自由に生きることがゆるされるべきだ", "×", "書いてある", "everyone should live their life freely"),
     ("ウ", "アメリカは1886年にフランスから像を受け取った", "×", "書いてある", "In 1886, it was given to America"),
     ("エ", "像は関係をよくするためのおくり物だった", "×", "書いてある", "to help the relationship between the two countries")], head=("", "選択肢の意味", "答え", "本文のどこ")) +
 miss("「合うもの」をえらぶ問題だと思いこんで イ・ウ・エ をえらばない。問題文の NOT に○をつける。"))

q3 = qcard(3, "(3)", "", "色と大きさ",
 prob("The statue" + chl("ア　is green like most of New York's buildings.", "イ　is hard to see from the 30th floor of a building.",
                         "ウ　is light green, so people can see it very easily.", "エ　is much taller than a building with 30 floors.")) +
 askline("第3段落：像が<b>見やすい2つの理由</b>（色・大きさ）と選択肢をくらべる。") +
 link(3, [("people can see it very easily", "とてもかんたんに見える", "easy to see … One is its color. It is light green", "見やすい。1つは色。うすい緑色", "＝", "選択肢の言葉", "本文の言葉")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("ウ　is light green, so people can see it very easily.") +
 ox([("ア", "ニューヨークの多くの建物のように緑色だ", "×", "逆", "建物は dark gray（暗い灰色）で、像とちがう"),
     ("イ", "建物の30階からは見えにくい", "×", "ない", "30階は高さのたとえ"),
     ("ウ", "うすい緑色なので、とても見やすい", "○", "○", "easy to see ／ light green"),
     ("エ", "30階建ての建物より<b>ずっと高い</b>", "×", "逆", "the <b>same</b> as a building with 30 floors（同じ）")]) +
 miss("the same as ～（～と同じ）と taller than ～（～より高い）をとりちがえない。"))

q4 = qcard(4, "(4)", "", "数字の読み取り",
 prob("According to the passage," + chl("ア　about 400,000 people visit the statue every year.", "イ　the statue uses more than 600 lights every year.",
                                        "ウ　the boat ride to the island is free for everyone.", "エ　the Statue of Liberty is often hit by lightning.")) +
 askline("第4段落の数字（600・four million・料金）と選択肢をくらべる。") +
 tbl(["本文", "意味"], [["more than <b>600 times</b> a year", "1年に600回より多く（雷が落ちる）"], ["about <b>four million</b> tourists", "約<b>400万</b>人（million ＝ 100万）"],
                         ["the <b>statue</b> is free ／ pay for the <b>boat</b> ride", "無料なのは像の見学。船は有料"]]) +
 ans("エ　the Statue of Liberty is often hit by lightning.") +
 ox([("ア", "毎年約40万人が訪れる", "×", "数がちがう", "four million ＝ 4,000,000（400万）"),
     ("イ", "像は毎年600より多くの明かりを使う", "×", "ない", "600 は lightning（雷）の回数。lights（明かり）ではない"),
     ("ウ", "島への船はだれでも無料だ", "×", "逆", "you must pay for the boat ride"),
     ("エ", "自由の女神にはよく雷が落ちる", "○", "○", "hit by lightning more than 600 times a year")]) +
 miss("lightning（雷）と light（明かり）は別の言葉。（注）を先に読んでおく。"))

D2 = {"n": 2, "title": "長文読解（自由の女神）", "pt": "", "head": INTROL + ASK + W + P, "qs": [q1, q2, q3, q4]}
