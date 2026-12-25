# -*- coding: utf-8 -*-
from common import *

def s(en_, ja):
    return sl(en_, ja, label="")

ASK = asklist([
    (1, "Most people … に続くもの", "第1段落：スニーカーのよび名", "(1)"),
    (2, "Tennis players … に続くもの", "第2段落：スニーカーの始まり", "(2)"),
    (3, "本文に<b>書かれていない</b>もの", "第3段落：20世紀の変化", "(3)"),
    (4, "Sneakers … に続くもの", "第4段落：今のスニーカー", "(4)"),
])

W = words([
    ("society", "ソ<b>サ</b>イエティ", "社会"), ("own", "<b>オ</b>ウン", "持っている"),
    ("a pair of ～", "ア <b>ペ</b>ア オヴ", "1足の～"), ("due to ～", "<b>デュ</b>ー トゥ", "～のために"),
    ("popularity", "パピュ<b>ラ</b>リティ", "人気"), ("refer to ～", "リ<b>ファ</b>ー トゥ", "～を表す"),
    ("quiet", "ク<b>ワ</b>イエト", "静かな"), ("compared to ～", "コン<b>ペ</b>アド", "～とくらべて"),
    ("century", "<b>セ</b>ンチュリィ", "世紀"), ("basic", "<b>ベ</b>イスィック", "基本的な・かんたんな"),
    ("rubber", "<b>ラ</b>バァ", "ゴム"), ("army", "<b>ア</b>ーミィ", "軍隊"),
    ("surface", "<b>サ</b>ーフェス", "表面"), ("mainly", "<b>メ</b>インリィ", "主に"),
    ("social", "<b>ソ</b>ウシャル", "社会の"), ("comfortable", "<b>カ</b>ンフォタブル", "はきごこちのよい"),
    ("fashionable", "<b>ファ</b>ショナブル", "おしゃれな"), ("casual wear", "<b>キャ</b>ジュアル <b>ウェ</b>ア", "ふだん着"),
    ("brand", "ブ<b>ラ</b>ンド", "ブランド"), ("billions of ～", "<b>ビ</b>リオンズ オヴ", "何十億もの～"),
])

P = passage("本文（スニーカーの歴史）",
 para("第1段落：スニーカーのよび名") +
 s("[[1:In today's society, / most people own / a pair of sneakers.]]", "今の社会では、 / ほとんどの人が持っている / 1足のスニーカーを。") +
 s("Some people have two or three pairs, / and others have even more.", "2、3足持っている人もいれば、 / もっと多く持っている人もいる。") +
 s("[[1:Due to their popularity, / there are many names / for sneakers.]]", "その人気のために、 / たくさんのよび名がある / スニーカーには。") +
 s("In England, / people call them / trainers or training shoes.", "イングランドでは、 / 人びとはそれをよぶ / トレーナーまたはトレーニングシューズと。") +
 s("In Canada and Australia, / most people call them / running shoes or runners.", "カナダとオーストラリアでは、 / ほとんどの人がそれをよぶ / ランニングシューズまたはランナーと。") +
 s("These names all mean / the same kind of shoes, / but perhaps the word 'sneaker' is best.", "これらの名前はすべて意味する / 同じ種類のくつを、 / でもたぶん「スニーカー」という語がいちばんよい。") +
 s("'Sneak' refers to / how quiet they are when you walk, / compared to other shoes.", "「sneak」は表している / 歩くときにどれほど静かかを、 / ほかのくつとくらべて。") +
 para("第2段落：スニーカーの始まり") +
 s("In the 18th century, / a very basic rubber shoe was made.", "18世紀に、 / とてもかんたんなゴムのくつが作られた。") +
 s("This is believed to be / the start of sneakers' history.", "これが～だと考えられている / スニーカーの歴史の始まり。") +
 s("[[2:Later, / tennis players started wearing them.]]", "その後、 / テニス選手がそれをはき始めた。") +
 s("Then, / the British Army used them / because the rubber shoes had good surface grip.", "それから、 / イギリス軍がそれを使った / ゴムのくつは地面をよくつかむから。") +
 para("第3段落：20世紀の変化") +
 s("[[3:In the first half of the 20th century, / sneakers were used / mainly for sports.]]", "20世紀の前半、 / スニーカーは使われた / 主にスポーツのために。") +
 s("[[3:In the 1950s, however, / many social changes happened.]]", "しかし1950年代に、 / 多くの社会の変化が起きた。") +
 s("[[3:People began to enjoy many different activities, / and they wanted more comfortable shoes.]]", "人びとはいろいろな活動を楽しみ始め、 / もっとはきごこちのよいくつをほしがった。") +
 s("[[3:Sneakers were perfect for this, / and they became fashionable casual wear.]]", "スニーカーはこれにぴったりで、 / おしゃれなふだん着になった。") +
 para("第4段落：今のスニーカー") +
 s("Nowadays, / there are different types of sneakers / for different sports.", "今では、 / いろいろな種類のスニーカーがある / いろいろなスポーツのための。") +
 s("Sportswear makers and fashion brands / make sneakers with their names on them, / and famous people often wear them.", "スポーツウェアのメーカーやファッションブランドが / 名前の入ったスニーカーを作り、 / 有名人がよくそれをはく。") +
 s("[[4:They have become popular / for almost all events.]]", "スニーカーは人気になった / ほとんどすべての場面で。") +
 s("[[4:In fact, / sneakers are a large part / of the world's footwear market, / making billions of dollars every year.]]", "じっさい、 / スニーカーは大きな部分をしめ / 世界のはき物の市場の、 / 毎年何十億ドルも生み出している。"))

q1 = qcard(1, "(1)", "", "スニーカーのよび名",
 prob("本文の内容と一致するように、書き出しに続く最も適切なものを1つ選びなさい。<br>Most people" + chl("ア　have a pair of sneakers, but may call them different names.", "イ　in Canada are very quiet because they wear sneakers.", "ウ　have two names for sneakers, but like calling them runners.", "エ　are too modern to wear sneakers these days, and like all shoes.")) +
 askline("第1段落。<b>だれもが持っている</b>ことと、<b>国によってよび名がちがう</b>ことの2つが書かれている。") +
 tbl(["国", "よび名"], [["イングランド", "trainers ／ training shoes"], ["カナダ・オーストラリア", "running shoes ／ runners"]]) +
 ans("ア　have a pair of sneakers, but may call them different names.") +
 ox([("ア", "スニーカーを1足持っているが、ちがう名前でよぶかもしれない", "○", "○", "most people own a pair of sneakers ／ many names"),
     ("イ", "カナダの人はスニーカーをはくのでとても静かだ", "×", "ない", "静かなのは<b>くつ</b>（歩くとき）"),
     ("ウ", "2つの名前を持ち、runners とよぶのが好きだ", "×", "ない", "runners とよぶのはカナダとオーストラリア"),
     ("エ", "近ごろはスニーカーをはかない", "×", "逆", "most people own a pair of sneakers")]) +
 miss("イ は quiet（静か）という本文の語を使ったひっかけ。<b>何が</b>静かなのかを確かめる。"))

q2 = qcard(2, "(2)", "", "スニーカーの始まり",
 prob("Tennis players" + chl("ア　only played tennis in the British army.", "イ　were some of the first people to wear sneakers.", "ウ　knew only basic history in the 18th century.", "エ　had a good grip, so they were good at tennis.")) +
 askline("第2段落。出てくる<b>順番</b>をならべる。") +
 steps(["18世紀：かんたんなゴムのくつが作られた（スニーカーの歴史の始まり）。", "<b>Later</b>：<b>テニス選手</b>がはき始めた。", "<b>Then</b>：イギリス軍が使った。"], cap="順番") +
 ans("イ　were some of the first people to wear sneakers.") +
 ox([("ア", "イギリス軍の中だけでテニスをした", "×", "ない", "テニス選手と軍隊は別の話"),
     ("イ", "スニーカーをはいた最初の人たちの一部だった", "○", "○", "Later, tennis players started wearing them."),
     ("ウ", "18世紀にかんたんな歴史だけを知っていた", "×", "ない", "basic は「くつ」の説明"),
     ("エ", "にぎる力が強いのでテニスが得意だった", "×", "ない", "grip がよいのは<b>ゴムのくつ</b>")]) +
 miss("some of the first people to ～ ＝「最初に～した人たちの一部」。作られてすぐ（Later）にはき始めたことを言いかえている。"))

q3 = qcard(3, "(3)", "", "本文に書かれていないもの",
 prob("The story did NOT say," + chl("ア　in the 20th century sneakers were worn for sports.", "イ　in the 1950s many changes happened in society.", "ウ　sneakers became popular casual shoes.", "エ　people wanted more uncomfortable shoes.")) +
 askline("<b>NOT</b> に注意。本文に<b>書かれていない</b>ものを選ぶ → 書かれているもの3つを消す。1語ずつていねいに読む。") +
 ans("エ　people wanted more uncomfortable shoes.") +
 ox([("ア", "20世紀にスニーカーはスポーツのためにはかれた", "×", "本文にある", "sneakers were used mainly for sports"),
     ("イ", "1950年代に社会で多くの変化が起きた", "×", "本文にある", "many social changes happened"),
     ("ウ", "スニーカーは人気のふだんばきになった", "×", "本文にある", "they became fashionable casual wear"),
     ("エ", "人びとはもっとはきごこちの<b>悪い</b>くつをほしがった", "○", "答え", "本文は more <b>comfortable</b>（はきごこちのよい）")], head=("", "選択肢の意味", "", "本文")) +
 miss("comfortable と <b>un</b>comfortable は2文字ちがうだけ。un- がつくと<b>反対の意味</b>になる（happy ⇔ unhappy）。"))

q4 = qcard(4, "(4)", "", "今のスニーカー",
 prob("Sneakers" + chl("ア　are more popular now than they were before.", "イ　always have a famous person's name on them.", "ウ　are only used for a few different casual sports.", "エ　are no longer part of the footwear market.")) +
 askline("第4段落。<b>今</b>、スニーカーはどうなっている？　always・only・no longer などの強い語に注意。") +
 link(4, [("more popular now than they were before", "前より今のほうが人気がある", "They have become popular for almost all events.", "ほとんどすべての場面で人気になった", "＝", "選択肢の言葉", "本文の言葉")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("ア　are more popular now than they were before.") +
 ox([("ア", "前より今のほうが人気がある", "○", "○", "have become popular for almost all events"),
     ("イ", "いつも有名人の名前が入っている", "×", "言いすぎ", "入っているのは<b>メーカーやブランド</b>の名前"),
     ("ウ", "2、3の気軽なスポーツだけに使われる", "×", "逆", "almost all events（ほとんどすべての場面）"),
     ("エ", "もうはき物の市場の一部ではない", "×", "逆", "a large part of the world's footwear market")]) +
 miss("have become ～（～になった）は「前はそうではなかったが、今はそうだ」という変化を表す → 前より人気。"))

D2 = {"n": 2, "title": "長文読解（スニーカーの歴史）", "pt": "", "head": INTROL + ASK + W + P, "qs": [q1, q2, q3, q4]}
