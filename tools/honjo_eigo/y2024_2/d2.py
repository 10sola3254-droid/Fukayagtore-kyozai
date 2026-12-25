# -*- coding: utf-8 -*-
from common import *

def s(en_, ja):
    return sl(en_, ja, label="")

ASK = asklist([
    (1, "Miso … に続くもの", "第1段落：みそとは", "(1)"),
    (2, "Soy beans … に続くもの", "第2段落：作り方の順番", "(2)"),
    (3, "The story said … に続くもの", "第3段落：まぜる時期・置く長さ", "(3)"),
    (4, "本文に<b>書かれていない</b>もの", "第4段落：みその歴史", "(4)"),
])

W = words([
    ("traditional", "トラ<b>ディ</b>ショナル", "伝統的な"), ("various", "<b>ヴェ</b>アリアス", "いろいろな"),
    ("dish", "<b>ディ</b>ッシュ", "料理"), ("health", "<b>ヘ</b>ルス", "健康"),
    ("prepare", "プリ<b>ペ</b>ア", "用意する"), ("soy beans", "<b>ソ</b>イ <b>ビ</b>ーンズ", "大豆"),
    ("plastic bag", "プ<b>ラ</b>スティック <b>バ</b>ッグ", "ビニールぶくろ"), ("leave", "<b>リ</b>ーヴ", "残す・置いておく"),
    ("balloon", "バ<b>ル</b>ーン", "風船"), ("shake", "<b>シェ</b>イク", "ふる"),
    ("crush", "ク<b>ラ</b>ッシュ", "つぶす"), ("lastly", "<b>ラ</b>ストリィ", "最後に"),
    ("once a month", "<b>ワ</b>ンス ア <b>マ</b>ンス", "月に1回"), ("ferment", "ファ<b>メ</b>ント", "発酵する"),
    ("otherwise", "<b>ア</b>ザワイズ", "そうしないと"), ("smell bad", "ス<b>メ</b>ル <b>バ</b>ッド", "いやなにおいがする"),
    ("store", "ス<b>ト</b>ー", "保存する"), ("protein", "プ<b>ロ</b>ウティーン", "たんぱく質"),
    ("recommend", "レコ<b>メ</b>ンド", "すすめる"), ("battle", "<b>バ</b>トル", "戦い"),
    ("study", "ス<b>タ</b>ディ", "研究"), ("effect", "イ<b>フェ</b>クト", "効果"),
])

P = passage("本文（みその作り方）",
 para("第1段落：みそとは") +
 s("[[1:In Japan, / <i>miso</i> is a traditional food, / and it is used / in various dishes.]]", "日本で、 / みそは伝統的な食べ物で、 / 使われている / いろいろな料理に。") +
 s("[[4:For over 1,000 years / it has been said / that <i>miso</i> is good for our health.]]", "1,000年以上の間 / 言われてきた / みそは健康によいと。") +
 s("It's easy / to make it at home. / This is how you do it.", "かんたんだ / 家でそれを作るのは。 / これがそのやり方だ。") +
 para("第2段落：作り方") +
 s("First, / prepare soy beans, <i>kouji</i>, and salt.", "まず、 / 大豆、こうじ、塩を用意する。") +
 s("It is best to start in winter / when it's cold.", "冬に始めるのがいちばんよい / 寒いときの。") +
 s("[[2:Put <i>kouji</i> and salt / in a plastic bag.]]", "こうじと塩を入れる / ビニールぶくろに。") +
 s("Then, / leave air in the bag, / so that it looks like a balloon.", "それから、 / ふくろに空気を残す、 / 風船のように見えるように。") +
 s("Shake the bag / and mix everything together.", "ふくろをふって / 全部をまぜ合わせる。") +
 s("[[2:After that, / put soy beans into the bag / and crush them.]]", "そのあと、 / 大豆をふくろに入れ / それをつぶす。") +
 s("It is a little difficult, / but a lot of fun.", "少しむずかしい、 / でもとても楽しい。") +
 s("Lastly, / put it in a plastic box / and leave it in a dark place.", "最後に、 / それをプラスチックの箱に入れ / 暗い場所に置いておく。") +
 para("第3段落：まぜる時期・置く長さ") +
 s("You must check the <i>miso</i> / once a month.", "みそを確かめなければならない / 月に1回。") +
 s("[[3:Before summer, / maybe at the end of May or June, / mix the <i>miso</i>.]]", "夏の前、 / たぶん5月の終わりか6月に、 / みそをまぜる。") +
 s("It is very important / because this makes the <i>miso</i> ferment.", "それはとても大切だ / これがみそを発酵させるから。") +
 s("You can eat it / after six to nine months.", "食べられる / 6〜9か月後に。") +
 s("If you keep it / for more than nine months, / the <i>miso</i> will be darker.", "もしそれを置いておくと / 9か月より長く、 / みその色はこくなる。") +
 s("[[3:However, / don't leave the <i>miso</i> / for more than one year, / otherwise it will smell bad.]]", "しかし、 / みそを置いたままにしてはいけない / 1年より長く、 / そうしないといやなにおいがする。") +
 para("第4段落：みその歴史") +
 s("<i>Miso</i> has a long history.", "みそには長い歴史がある。") +
 s("In fact, / people have been saved by <i>miso</i> / many times.", "じっさい、 / 人びとはみそに助けられてきた / 何度も。") +
 s("[[4:It can be stored for a long time,]] / and it gives us protein and salt.", "それは長い間保存でき、 / たんぱく質と塩分をくれる。") +
 s("[[4:Shingen Takeda, / who was a military commander, / recommended making <i>miso</i> / for long battles.]]", "武田信玄は、 / 武将だったが、 / みそを作ることをすすめた / 長い戦いのために。") +
 s("[[4:Nowadays, / there are some studies / that show <i>miso</i> has a good effect / on our health.]]", "今では、 / いくつかの研究がある / みそがよい効果を持つと示す / 健康に。"))

q1 = qcard(1, "(1)", "", "みそとは",
 prob("本文の内容と一致するように、書き出しに続く最も適切なものを1つ選びなさい。<br><i>Miso</i>" + chl("ア　is very useful when we cook.", "イ　is not famous for being healthy.", "ウ　is traditional in many countries.", "エ　cannot be made in a traditional way.")) +
 askline("第1段落。みそは<b>どこの</b>伝統的な食べ物で、<b>何に</b>使われる？") +
 link(1, [("is very useful when we cook", "料理するときにとても役に立つ", "it is used in various dishes", "いろいろな料理に使われる", "＝", "選択肢の言葉", "本文の言葉")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("ア　is very useful when we cook.") +
 ox([("ア", "料理するときにとても役に立つ", "○", "○", "it is used in various dishes"),
     ("イ", "健康によいことで有名ではない", "×", "逆", "it has been said that miso is good for our health"),
     ("ウ", "多くの国で伝統的だ", "×", "言いすぎ", "<b>In Japan</b>（日本で）"),
     ("エ", "伝統的な方法では作れない", "×", "ない", "家でかんたんに作れる")]) +
 miss("「役に立つ」と本文に書いていなくても、<b>いろいろな料理に使われる</b>＝役に立つ、と言いかえている。"))

q2 = qcard(2, "(2)", "", "作り方の順番",
 prob("Soy beans" + chl("ア　are very delicious when crushed.", "イ　are put into the plastic bag first.", "ウ　are put into the plastic bag and crushed.", "エ　are like balloons in the plastic bag.")) +
 askline("第2段落。<b>First・Then・After that・Lastly</b> の順に作り方をならべ、大豆がどこで出てくるかを見る。") +
 steps(["<b>First</b>：大豆・こうじ・塩を用意する。",
        "<b>こうじと塩</b>をふくろに入れる → 空気を残して風船のようにする → ふってまぜる。",
        "<b>After that</b>：<b>大豆</b>をふくろに入れて、<b>つぶす</b>。",
        "<b>Lastly</b>：箱に入れて暗い場所に置く。"], cap="作り方の順番") +
 ans("ウ　are put into the plastic bag and crushed.") +
 ox([("ア", "つぶすととてもおいしい", "×", "ない", "味の話はしていない"),
     ("イ", "<b>最初に</b>ふくろに入れられる", "×", "時", "最初に入れるのは<b>こうじと塩</b>。大豆はそのあと"),
     ("ウ", "ふくろに入れられて、つぶされる", "○", "○", "put soy beans into the bag and crush them"),
     ("エ", "ふくろの中で風船のようだ", "×", "ない", "風船のように見えるのは<b>ふくろ</b>")]) +
 miss("イ は first（最初に）だけがちがう。<b>順番を表す語</b>（first・then・after that・lastly）に印をつけて読む。are put ＝「入れられる」（受け身）。"))

q3 = qcard(3, "(3)", "", "まぜる時期・置く長さ",
 prob("The story said" + chl("ア　you have to mix the <i>miso</i> once a year in winter.", "イ　you have to mix the <i>miso</i> before the hot season.", "ウ　leaving the <i>miso</i> for over a year makes it taste good.", "エ　the <i>miso</i> will have a bad color if you forget to mix it.")) +
 askline("第3段落の数字と時期を整理する。") +
 tbl(["いつ", "すること・どうなる"], [
     ["月に1回", "みそを確かめる（check）"],
     [">夏の前（5月の終わりか6月）", "みそを<b>まぜる</b>（mix）← 発酵させるため"],
     ["6〜9か月後", "食べられる"],
     ["9か月より長く", "色がこくなる"],
     ["1年より長く", "いやな<b>におい</b>がする → 置いてはいけない"]]) +
 link(3, [("before the hot season", "暑い季節の前に", "Before summer", "夏の前に", "＝", "選択肢の言葉", "本文の言葉")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("イ　you have to mix the <i>miso</i> before the hot season.") +
 ox([("ア", "年に1回、冬にまぜなければならない", "×", "時", "まぜるのは<b>夏の前</b>。冬は作り始める時期"),
     ("イ", "暑い季節の前にまぜなければならない", "○", "○", "Before summer, … mix the miso."),
     ("ウ", "1年より長く置くとおいしくなる", "×", "逆", "it will smell bad（いやなにおいがする）"),
     ("エ", "まぜるのを忘れると悪い色になる", "×", "ない", "色がこくなるのは9か月より長く置いたとき")]) +
 miss("check（確かめる・月1回）と mix（まぜる・夏の前）を取りちがえない。"))

q4 = qcard(4, "(4)", "", "本文に書かれていないもの",
 prob("The story did NOT say" + chl("ア　<i>miso</i> has been made since long ago.", "イ　<i>miso</i> can be stored for a long time.", "ウ　Shingen Takeda liked <i>miso</i> so much.", "エ　some people study the effects of <i>miso</i>.")) +
 askline("<b>NOT</b> に注意。本文に<b>書かれていない</b>ものを選ぶ → 書かれているもの3つを消す。") +
 ans("ウ　Shingen Takeda liked <i>miso</i> so much.") +
 ox([("ア", "みそはずっと昔から作られてきた", "×", "本文にある", "For over 1,000 years ／ Miso has a long history."),
     ("イ", "みそは長い間保存できる", "×", "本文にある", "It can be stored for a long time"),
     ("ウ", "武田信玄はみそがとても好きだった", "○", "答え", "作ることを<b>すすめた</b>（recommended）だけ。好きだったとは書いていない"),
     ("エ", "みその効果を研究している人がいる", "×", "本文にある", "there are some studies")], head=("", "選択肢の意味", "", "本文")) +
 miss("ウ は本文の人名が出てくるのでえらびにくい。<b>recommend（すすめる）</b>と <b>like（好き）</b>は別のこと。"))

D2 = {"n": 2, "title": "長文読解（みその作り方）", "pt": "", "head": INTROL + ASK + W + P, "qs": [q1, q2, q3, q4]}
