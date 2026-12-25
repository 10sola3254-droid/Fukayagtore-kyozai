# -*- coding: utf-8 -*-
from common import *

def t(spk, en_, ja):
    return sl(en_, ja, spk=spk, label="")

HEAD = howto("この大問の解き方", "（　）の<b>前の発言</b>に対する返事になっているか、<b>後ろの発言</b>につながるかの2つを確かめる。同じ選択肢は2回使えないので、決めやすい所から入れる。")

SEL = tbl(["記号", "選択肢", "意味"], [
    [">ア", "It's pretty good", "<b>なかなかいいよ</b>"], [">イ", "Cool", "<b>かっこいいね・すごいね</b>"], ["ウ", "You see", "ほらね・ねえ"],
    ["エ", "Yes, I have to", "うん、ぼくはしなければならない"], ["オ", "Cold", "寒い・冷たい"], [">カ", "I see", "<b>なるほど</b>"],
    [">キ", "You don't have to", "<b>しなくてもいいよ</b>"], ["ク", "I'm so pretty", "ぼくはとてもかわいい"]])

P = passage("対話文（ケイタとハリー ― 年賀状）",
 t("Keita", "[[1:Hi, Harry. / Are you enjoying your stay / in Japan?]]", "やあ、ハリー。 / 滞在を楽しんでいる？ / 日本での。") +
 t("Harry", "[[1:( 1 ), / but everyone seems busy.]] / Where are you going?", "（ 1 ）、 / でもみんないそがしそうだね。 / どこへ行くの？") +
 t("Keita", "I'm going to the post office / to send these <i>nengajo</i>.", "郵便局に行くところだよ / この年賀状を出すために。") +
 t("Harry", "What's that? / I've never heard of <i>nengajo</i> before.", "それは何？ / 年賀状って今まで聞いたことがないよ。") +
 t("Keita", "Oh really? / They are New Year's greeting cards / for my relatives. / Look.", "えっ本当？ / 新年のあいさつのカードだよ / 親戚への。 / 見て。") +
 t("Harry", "Wow! / Did you draw the snake picture?", "わあ！ / このヘビの絵はきみがかいたの？") +
 t("Keita", "[[2:No, / I used my computer.]]", "いや、 / コンピューターを使ったんだ。") +
 t("Harry", "[[2:( 2 ). / But why did you choose a snake?]]", "（ 2 ）。 / でもどうしてヘビをえらんだの？") +
 t("Keita", "Because it's the 2025 zodiac animal, / of course.", "2025年の十二支の動物だからだよ、 / もちろん。") +
 t("Harry", "Do you send them / to your friends, too?", "それを送るの？ / 友だちにも。") +
 t("Keita", "Yes, / but I always send them to my friends / online.", "うん、 / でも友だちにはいつも送るんだ / オンラインで。") +
 t("Harry", "So why are you going / to the post office?", "じゃあ、どうして行くの？ / 郵便局に。") +
 t("Keita", "[[3:I have to send the postcards today / or they won't arrive / on January 1st.]]", "今日はがきを出さないといけないんだ / そうしないと届かない / 1月1日に。") +
 t("Harry", "[[3:( 3 ).]] / I want to send one / to my host mother. / Can you show me how?", "（ 3 ）。 / ぼくも1枚送りたいな / ホストマザーに。 / やり方を教えてくれる？") +
 t("Keita", "Why don't you do it online? / You can send it / on New Year's Day.", "オンラインでやったらどう？ / 送れるよ / 元日に。") +
 t("Harry", "[[4:Should I draw a snake, too?]]", "ぼくもヘビをかくべきかな？") +
 t("Keita", "[[4:( 4 ). / Some people draw Mt. Fuji / or other lucky things.]]", "（ 4 ）。 / 富士山をかく人もいるよ / ほかの縁起のいいものとか。") +
 t("Harry", "OK, / I'm going to draw a dragon.", "わかった、 / ぼくは竜をかくよ。") +
 t("Keita", "Wait! / That's 2024's animal.", "待って！ / それは2024年の動物だよ。") +
 t("Harry", "Japanese culture is so difficult.", "日本の文化はとてもむずかしいね。"))

q1 = qcard(1, "( 1 )", "", "「楽しんでいる？」と聞かれて",
 askline("直前：ケイタ「日本での滞在を楽しんでいる？」。直後：<b>but</b> ～（でも、みんないそがしそう）。") +
 bub("まず「いいよ」と答えてから but でつなぐ → <b>It's pretty good</b>, but ～。It は my stay（滞在）。") +
 ans("ア　It's pretty good") +
 miss("ここの pretty は「かわいい」ではなく「<b>かなり・なかなか</b>」。ク は pretty の字を使ったひっかけ。"))

q2 = qcard(2, "( 2 )", "", "コンピューターで作ったと聞いて",
 askline("直前：ケイタ「コンピューターを使った」。直後：<b>But</b> why ～?（でも、どうしてヘビ？）") +
 bub("作り方を聞いて「<b>すごいね</b>」と短くほめる → <b>Cool.</b>") +
 ans("イ　Cool") +
 miss("オ Cold（寒い）とまちがえない。cool には「<b>かっこいい・すごい</b>」の意味がある。"))

q3 = qcard(3, "( 3 )", "", "郵便局に行くわけを聞いて",
 askline("直前：ハリーの「どうして郵便局へ？」にケイタが<b>理由を説明</b>した。") +
 bub("説明を聞いて「<b>なるほど</b>（わかった）」→ <b>I see.</b>") +
 ans("カ　I see") +
 miss("ウ <b>You</b> see は「ほらね・ねえ」と相手に話しかける言い方。わかったのは自分なので <b>I</b> see。"))

q4 = qcard(4, "( 4 )", "", "「ヘビをかくべき？」と聞かれて",
 askline("直前：ハリー「ぼくも<b>ヘビをかくべき</b>？（Should I ～?）」。直後：富士山などをかく人<b>もいる</b>。") +
 bub("ヘビ<b>でなくてもよい</b> → <b>You don't have to.</b>（そうしなくてもいいよ）。後ろの draw a snake は省かれている。") +
 ans("キ　You don't have to") +
 miss("エ は主語が I なので返事にならない。don't have to ＝「～しなくてもよい」（must not とはちがう）。"))

D5 = {"n": 5, "title": "対話文（適する表現をえらぶ）", "pt": "", "head": HEAD + prob("次の対話を読み、文中（ 1 ）〜（ 4 ）にあてはまる最も適切なものを選択肢ア〜クの中から1つ選びなさい。同じものを重複して使うことはできません。") + SEL + P, "qs": [q1, q2, q3, q4]}
