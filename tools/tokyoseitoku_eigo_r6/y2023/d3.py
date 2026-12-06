# -*- coding: utf-8 -*-
from common import *

ASK3 = asklist([
    (1, "Why does Mari want to go on a homestay?", "マリの I want to ～ の発言"),
    (2, "What did the new teacher say about Brisbane?", "He said ～ の発言"),
    (3, "What do Haruka's parents think about her homestay plans?", "my parents ＋ so（だから）"),
    (4, "What does Mari think about Haruka's plan?", "マリの最後の発言の that"),
])

W3 = words([
    ("decide", "ディサイド", "決める"), ("homestay trip", "ホウムステイ トリップ", "ホームステイの旅"), ("hold", "ホウルド", "だく・持つ"),
    ("koala", "コウアーラ", "コアラ"), ("You mean ～?", "ミーン", "～のこと？"), ("Austria", "オーストリア", "オーストリア"),
    ("Australia", "オーストレイリア", "オーストラリア"), ("weather", "ウェザ", "天気"), ("outdoor", "アウトドー", "屋外の"),
    ("far from ～", "ファー", "～から遠い"), ("each other", "イーチ アザ", "おたがい"), ("thousand", "サウザンド", "千"),
    ("cheap", "チープ", "安い"), ("lamb", "ラム", "子羊の肉"), ("rugby", "ラグビィ", "ラグビー"),
])

def s(n, who, en_, ja):
    return sl(en_, ja, spk=f"{n} {who}")

P3 = passage("本文（マリとハルカのチャット）",
 s("❶", "Mari", "Have you decided / which homestay trip you are going on?", "もう決めた？ / どのホームステイの旅に行くか。") +
 s("❷", "Haruka", "I want to go to America, / but my parents think New Zealand is better. / What about you?", "私はアメリカに行きたい、 / でも両親はニュージーランドのほうがいいと思っている。 / あなたは？") +
 s("❸", "Mari", "Maybe Austria! / [[1:I want to hold a koala.]] / Oh, and study!", "たぶんオーストリア！ / コアラをだっこしたいの。 / あ、それと勉強！") +
 s("❹", "Haruka", "[[1:You mean Australia?]] / It's too cold in Austria for koalas!", "オーストラリアのこと？ / オーストリアはコアラには寒すぎるよ！") +
 s("❺", "Mari", "Oh no! / [[1:Yeah, Australia!]] / I read about Brisbane / and it looks like a great place.", "しまった！ / そう、オーストラリア！ / ブリスベンについて読んだの / すばらしい場所みたい。") +
 s("❻", "Haruka", "I saw that too. / It looks hot there, / [[2:but the new English teacher at school is from there.]]", "私もそれ見た。 / 暑そうだね、 / でも学校の新しい英語の先生はそこの出身だよ。") +
 s("❼", "Mari", "New teacher? / I didn't know. / I should ask him / about the food and weather.", "新しい先生？ / 知らなかった。 / 先生に聞いてみるべきだね / 食べ物と天気について。") +
 s("❽", "Haruka", "[[2:He said they love outdoor sports]] / [[2:and going to the beach.]]", "先生は、彼らは外のスポーツが大好きだと言っていたよ / それにビーチに行くことも。") +
 s("❾", "Mari", "Wow! I want to go. / If you go to New Zealand, / we won't be far from each other.", "わあ！行きたい。 / あなたがニュージーランドに行くなら、 / おたがい遠くないね。") +
 s("❿", "Haruka", "It's over two thousand kilometers! / But closer than America.", "2000キロ以上あるよ！ / でもアメリカよりは近い。") +
 sl("[[3:I think New Zealand is cheaper than America,]] / [[3:so my parents like it more.]]", "ニュージーランドはアメリカより安いと思う、 / だから両親はそっちのほうが好きなの。") +
 s("⓫", "Mari", "[[4:Maybe that's a better idea.]] / And you can eat lots of lamb / and play rugby!", "たぶんそのほうがいい考えだね。 / それにラム肉をたくさん食べられるし / ラグビーもできるよ！") +
 note("〔注〕lamb 子羊の肉／rugby ラグビー"),
 how="英文はスラッシュ（／）で区切り、下に訳。❶〜⓫は発言の番号。色のついたところが答えの根拠（問の色と同じ）。")

q1 = qcard(1, "(1)", "", "Austria と Australia を区別する",
 prob(en("Why does Mari want to go on a homestay?<br>ア She wants to study about koalas in Australia.　イ She wants to go to America or New Zealand.<br>ウ She wants to have a koala in Austria.　エ She wants to hold a koala in Australia.")) +
 askline("マリがホームステイに行きたい<b>理由</b>（したいこと）。") +
 link(1, [("hold a koala", "コアラをだっこする", "❸ I want to hold a koala.", "コアラをだっこしたい"),
          ("in Australia", "オーストラリアで", "❹ You mean Australia? → ❺ Yeah, Australia!", "オーストラリアのこと？ → そう、オーストラリア！")]) +
 bub("❸の Austria（オーストリア）は<b>言いまちがい</b>。❹❺で Australia（オーストラリア）に直している。") +
 ans("エ") +
 ox([("ア", "オーストラリアでコアラについて勉強したい", "×", "ちがう", "study about koalas ではなく hold（だっこする）"),
     ("イ", "アメリカかニュージーランドに行きたい", "×", "人", "ハルカの話"),
     ("ウ", "オーストリアでコアラを飼いたい", "×", "ちがう", "Austria は言いまちがい／have ではなく hold"),
     ("エ", "オーストラリアでコアラをだっこしたい", "○", "○", "❸ hold a koala ＋ ❺ Australia")]) +
 miss("❸の Austria のままウを選ばない。会話はあとで直されることがある。"))

q2 = qcard(2, "(2)", "", "He said ～ の they ＝ ブリスベンの人々",
 prob(en("What did the new teacher say about Brisbane?<br>ア Brisbane is two thousand kilometers from Japan.<br>イ Brisbane people love outdoor sports and going to the beach.<br>ウ It's a great place for outdoor sports and going to the beach.<br>エ It's cheaper than homestay in America.")) +
 askline("新しい先生が言ったこと。「先生が言った」＝ <b>He said</b>。") +
 link(2, [("Brisbane people love outdoor sports", "ブリスベンの人は外のスポーツが大好き", "❽ He said they love outdoor sports and going to the beach.", "先生は、彼らは外のスポーツとビーチに行くことが大好きだと言った")]) +
 bub("❻ the new English teacher … is from there（先生はブリスベン出身）。<b>they</b> ＝ ブリスベンの<b>人々</b>。") +
 ans("イ") +
 ox([("ア", "ブリスベンは日本から2000キロ", "×", "人", "❿ハルカの言葉で、NZまでの話"),
     ("イ", "ブリスベンの人は外のスポーツとビーチが大好き", "○", "○", "❽ He said they love …"),
     ("ウ", "外のスポーツやビーチによい場所だ", "×", "ちがう", "先生が言ったのは「人々が大好き」"),
     ("エ", "アメリカのホームステイより安い", "×", "人", "❿ハルカの言葉（NZの話）")]) +
 miss("ウは内容が似ているが、主語が「場所（It）」になっている。先生の言葉は they（人々）が love。"))

q3 = qcard(3, "(3)", "", "so（だから）の前が理由",
 prob(en("What do Haruka's parents think about her homestay plans?<br>ア It is better to go to Australia or New Zealand.　イ She can eat lots of lamb and play rugby.<br>ウ They don't want her to go on a homestay.　エ They don't want to pay too much money.")) +
 askline("ハルカの<b>両親</b>の考え。my parents の文を探す。") +
 steps([("my parents が出てくる文を読む。", chunks([("New Zealand is cheaper than America,", "NZはアメリカより安い", 4), ("so", "だから", 0), ("my parents like it more", "両親はそっちが好き", 1)])),
        "cheaper ＝ cheap（安い）の比較級。<b>安い</b>ほうがいい ＝ お金をたくさん<b>払いたくない</b>。"]) +
 link(3, [("don't want to pay too much money", "お金を払いすぎたくない", "❿ New Zealand is cheaper than America, so my parents like it more.", "NZのほうが安いから、両親はそっちが好き")]) +
 ans("エ") +
 ox([("ア", "オーストラリアかNZがよい", "×", "ない", "オーストラリアは両親の話に出てこない"),
     ("イ", "ラム肉を食べてラグビーができる", "×", "人", "⓫マリの言葉"),
     ("ウ", "ホームステイに行ってほしくない", "×", "逆", "NZなら行ってよい"),
     ("エ", "お金をたくさん払いたくない", "○", "○", "❿ cheaper … so my parents like it")]))

q4 = qcard(4, "(4)", "", "that（それ）が何をさすか",
 prob(en("What does Mari think about Haruka's plan?<br>ア Going to New Zealand sounds better for her.　イ Her parents shouldn't think about money.<br>ウ It's a better idea to go to America or Australia.　エ She should ask the new teacher about the food and weather.")) +
 askline("ハルカの計画について、<b>マリ</b>がどう思っているか。マリの最後の発言。") +
 steps([("マリの最後の発言を読む。", chunks([("Maybe", "たぶん", 0), ("that", "それ", 4), ("'s a better idea", "のほうがいい考え", 1)])),
        "that ＝ 直前の❿「ニュージーランドに行くこと」。ラム肉やラグビーもニュージーランドの名物。"]) +
 link(4, [("Going to New Zealand sounds better", "NZに行くのがよさそう", "⓫ Maybe that's a better idea.", "たぶんそのほうがいい考えだね")]) +
 ans("ア") +
 ox([("ア", "NZに行くほうがよさそう", "○", "○", "⓫ that's a better idea"),
     ("イ", "両親はお金のことを考えるべきでない", "×", "逆", "マリは両親の考えに賛成"),
     ("ウ", "アメリカかオーストラリアがよい", "×", "ちがう", "that ＝ NZ"),
     ("エ", "新しい先生に食べ物と天気を聞くべき", "×", "人", "❼マリ自身のブリスベンの話")]) +
 miss("エを選ばない。先生に聞くのは、マリが自分のブリスベンのために言ったこと。"))

D3 = dict(n=3, title="チャット（マリとハルカのホームステイ先）", pt="", head=ASK3 + W3 + INTROQ + P3, qs=[q1, q2, q3, q4])
