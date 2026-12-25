# -*- coding: utf-8 -*-
from common import *

def t(spk, en_, ja):
    return sl(en_, ja, spk=spk, label="")

HEAD = howto("この大問の解き方", "（　）の<b>前の発言</b>に対する返事になっているか、<b>後ろの発言</b>につながるかの2つを確かめる。同じ選択肢は2回使えないので、決めやすい所から入れる。")

SEL = tbl(["記号", "選択肢", "意味"], [
    [">ア", "Yes, so", "<b>うん、それで？（それがどうしたの？）</b>"], [">イ", "Don't be funny", "<b>ふざけないで</b>"], ["ウ", "I'm so funny", "ぼくはとてもおもしろい"],
    ["エ", "You know that", "きみはそれを知っている"], ["オ", "On the way", "とちゅうで"], ["カ", "How so", "どうしてそう言えるの？"],
    [">キ", "I know that", "<b>そんなことは知っている</b>"], [">ク", "By the way", "<b>ところで</b>"]])

P = passage("対話文（ジョージとハルト ― もし5万円あったら）",
 t("George", "What would you do / if I gave you ¥50,000?", "きみならどうする？ / もしぼくが5万円あげたら。") +
 t("Haruto", "[[1:You don't have that much money.]]", "きみはそんなにお金を持っていないよ。") +
 t("George", "[[1:( 1 )! / But what would you buy, / or where would you go?]]", "（ 1 ）！ / でも、何を買う？ / それとも、どこへ行く？") +
 t("Haruto", "Let me see. / I'd buy new sneakers, / and go to the restaurant near the station.", "ええと。 / 新しいスニーカーを買って、 / 駅の近くのレストランに行くかな。") +
 t("Haruto", "It always smells so good / when I walk past it.", "いつもすごくいいにおいがするんだ / そこを通りすぎるとき。") +
 t("George", "[[2:That's a French restaurant.]]", "あれはフランス料理のレストランだよ。") +
 t("Haruto", "[[2:( 2 )?]]", "（ 2 ）？") +
 t("George", "[[2:French restaurants are expensive.]]", "フランス料理のレストランは高いんだ。") +
 t("Haruto", "You just asked me / what I'd do / if I had a lot of money. / What would you do?", "きみは今、ぼくに聞いたじゃないか / 何をするかって / もしたくさんお金があったら。 / きみならどうする？") +
 t("George", "I would travel around the world.", "ぼくは世界中を旅行するよ。") +
 t("Haruto", "Wait. / ¥50,000 is a lot of money, / but it's not enough / to do that.", "待って。 / 5万円は大金だけど、 / 足りないよ / それをするには。") +
 t("George", "You're right. / I would put it in the bank.", "そのとおりだね。 / 銀行に預けるよ。") +
 t("Haruto", "What about buying tickets / to see Snow Man's live concert?", "チケットを買うのはどう？ / Snow Man のライブを見るための。") +
 t("George", "No, / [[3:I can listen to Snow Man / on YouTube.]]", "いや、 / Snow Man は聞けるから / YouTube で。") +
 t("Haruto", "[[3:( 3 ), I'm hungry. / Let's get something to eat.]]", "（ 3 ）、おなかがすいたよ。 / 何か食べに行こう。") +
 t("George", "Good idea. / I want to eat fast food.", "いいね。 / ファストフードが食べたいな。") +
 t("Haruto", "[[4:Let's get some French fries.]]", "フライドポテト（French fries）を食べよう。") +
 t("George", "[[4:But that French restaurant / is too expensive.]]", "でも、あのフランス料理のレストランは / 高すぎるよ。") +
 t("Haruto", "[[4:( 4 ). / I mean fried potatoes.]]", "（ 4 ）。 / フライドポテトのことだよ。"))

q1 = qcard(1, "( 1 )", "", "「お金がないだろ」と言われて",
 askline("直前：ハルト「きみは<b>そんなにお金を持っていない</b>よ」。直後：<b>But</b> ～（でも、何を買う？）") +
 bub("「<b>そんなことは（自分でも）わかってるよ！</b> でも（もしもの話で）何を買う？」とつながる → <b>I know that!</b>") +
 ans("キ　I know that") +
 miss("エ You know that は「<b>きみは</b>知っている」。知っているのは<b>自分</b>なので I。"))

q2 = qcard(2, "( 2 )", "", "「それがどうしたの？」と聞き返す",
 askline("直前：「あれは<b>フランス料理のレストラン</b>だよ」。直後：「フランス料理は<b>高い</b>んだ」（＝言いたかったこと）。") +
 bub("ハルトは「うん（フランス料理の店だね）。<b>それで？</b>」と、ジョージが何を言いたいのかを聞き返している → <b>Yes, so?</b>。だから次にジョージが「高いんだよ」と続ける。") +
 ans("ア　Yes, so") +
 miss("カ How so?（どうしてそう言えるの？）は、相手の<b>意見</b>の理由を聞く言い方。「あれはフランス料理店だ」は見ればわかる<b>事実</b>なので合わない。so? ＝「それで？」と覚える。"))

q3 = qcard(3, "( 3 )", "", "話題を変えるとき",
 askline("直前：Snow Man の話。直後：「<b>おなかがすいた</b>」→ 話が<b>まったく変わった</b>。") +
 bub("話題を変えるときの決まった言い方 → <b>By the way,</b>（ところで）。") +
 ans("ク　By the way") +
 miss("オ <b>On</b> the way は「とちゅうで」。形が似ているので注意。By the way ＝ ところで。"))

q4 = qcard(4, "( 4 )", "", "とんちんかんな返事に",
 askline("ハルト「<b>French fries</b>（フライドポテト）を食べよう」→ ジョージ「フランス料理店は高すぎる」。直後：I mean fried potatoes.（フライドポテトのことだよ）") +
 bub("French fries の French を「フランス料理」と取った返事（じょうだん）→ <b>Don't be funny.</b>（ふざけないで）") +
 ans("イ　Don't be funny") +
 miss("ウ I'm so funny（ぼくはおもしろい）では、おもしろいことを言った人が逆。言ったのは<b>ジョージ</b>。"))

D5 = {"n": 5, "title": "対話文（適する表現をえらぶ）", "pt": "", "head": HEAD + prob("次の対話を読み、文中（ 1 ）〜（ 4 ）にあてはまる最も適切なものを選択肢ア〜クの中から1つ選びなさい。同じものを重複して使うことはできません。") + SEL + P, "qs": [q1, q2, q3, q4]}
