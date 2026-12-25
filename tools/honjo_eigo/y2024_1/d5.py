# -*- coding: utf-8 -*-
from common import *

def t(spk, en_, ja):
    return sl(en_, ja, spk=spk, label="")

HEAD = howto("この大問の解き方", "（　）の<b>前の発言</b>に対する返事になっているか、<b>後ろの発言</b>につながるかの2つを確かめる。同じ選択肢は2回使えないので、決めやすい所から入れる。")

SEL = tbl(["記号", "選択肢", "意味"], [
    ["ア", "Oh, back then", "ああ、あのころは"], ["イ", "When will you", "いつするの"], [">ウ", "Yes and no", "<b>そうでもあり、そうでもない</b>"],
    [">エ", "There is still time", "<b>まだ時間はある</b>"], ["オ", "There's not time", "時間がない"], [">カ", "Oh no, my back", "<b>ああ、背中（腰）が</b>"],
    [">キ", "Why not", "<b>どうして（しなかったの）</b>"], ["ク", "Maybe yes", "たぶんそう"]])

P = passage("対話文（リリアンとコウスケ ― ボランティアと宿題）",
 t("Liliane", "[[1:Hi Kosuke. / It was fun / doing volunteer work yesterday, / wasn't it?]]", "こんにちは、コウスケ。 / 楽しかったね / きのうのボランティア活動は、 / そうでしょ？") +
 t("Kosuke", "[[1:( 1 ). / I liked cleaning the park, / but my back hurt, / and I didn't finish my homework.]]", "（ 1 ）。 / 公園のそうじは好きだった、 / でも背中が痛くなって、 / 宿題が終わらなかった。") +
 t("Liliane", "What? / We agreed to do that on Saturday, / when we signed up / for the 'Let's Keep Our City Clean' campaign.", "えっ？ / それは土曜日にすると決めたよね、 / 申しこんだときに / 「街をきれいにしよう」運動に。") +
 t("Kosuke", "I know, / but I played soccer with my friends.", "わかってる、 / でも友だちとサッカーをしたんだ。") +
 t("Kosuke", "[[2:I thought / I would do it / after our volunteer work on Sunday, / but I didn't.]]", "思ったんだ / やろうと / 日曜日のボランティア活動のあとに、 / でもやらなかった。") +
 t("Liliane", "[[2:( 2 )?]]", "（ 2 ）？") +
 t("Kosuke", "[[2:I was too tired / after picking up garbage for hours, / and my back hurt.]]", "つかれすぎていたんだ / 何時間もごみを拾ったあとで、 / それに背中が痛かった。") +
 t("Liliane", "[[3:Mr. Brown won't be happy with you. / He said / everyone must hand in their homework / this morning.]]", "ブラウン先生はよく思わないよ。 / 先生は言った / 全員が宿題を出さなければならないと / 今朝。") +
 t("Kosuke", "[[3:( 3 ). / I'll do it / when I get to school. / Let's run.]]", "（ 3 ）。 / やるよ / 学校に着いたら。 / 走ろう。") +
 t("Liliane", "What about your back?", "背中はどうなの？") +
 t("Kosuke", "My homework is more important.", "宿題のほうが大事だよ。") +
 t("Liliane", "Oh no, look over there! / There are some cans / on the road.", "あら、あそこを見て！ / かんがいくつかある / 道に。") +
 t("Kosuke", "We can come back after school / and pick them up. / Please hurry.", "放課後にもどってきて / 拾えばいい。 / 急いで。") +
 t("Liliane", "What about the 'Let's Keep Our City Clean' campaign?", "「街をきれいにしよう」運動はどうするの？") +
 t("Kosuke", "[[4:( 4 )!]]", "（ 4 ）！") +
 t("Liliane", "[[4:Okay, / we can come back then.]]", "わかった、 / じゃあ、あとでもどってこよう。") +
 t("Kosuke", "[[4:No, / I mean my back hurts. / I can't move!]]", "ちがう、 / 背中が痛いって言ってるんだ。 / 動けない！"))

q1 = qcard(1, "( 1 )", "", "「楽しかったよね？」と聞かれて",
 askline("直後：そうじは<b>好きだった</b>（よい点）、<b>でも</b>背中が痛く、宿題も終わらなかった（悪い点）。") +
 bub("よい点と悪い点の<b>両方</b>がある → <b>Yes and no.</b>（そうでもあり、そうでもない）") +
 ans("ウ　Yes and no"))

q2 = qcard(2, "( 2 )", "", "「でもやらなかった」と聞いて",
 askline("直前：コウスケ「やろうと思った、でも<b>やらなかった</b>（I didn't）」。直後：コウスケが<b>理由</b>を答えている。") +
 bub("否定の文（～しなかった）を受けて理由を聞く → <b>Why not?</b>（どうしてしなかったの？）") +
 ans("キ　Why not") +
 miss("イ When will you?（いつするの？）なら答えは「時」。コウスケは<b>理由</b>を答えている。"))

q3 = qcard(3, "( 3 )", "", "「今朝、宿題を出さないといけない」と言われて",
 askline("直後：「学校に着いたら<b>やる</b>よ。走ろう。」→ コウスケはまだ<b>あきらめていない</b>。") +
 bub("今から急げば間に合う → <b>There is still time.</b>（まだ時間はある）。still ＝「まだ」。") +
 ans("エ　There is still time") +
 miss("オ There's not time（時間がない）は反対の意味。"))

q4 = qcard(4, "( 4 )", "", "走っている途中で",
 askline("直後：リリアン「じゃあ、あとで<b>もどってこよう</b>（come <b>back</b>）」→ コウスケ「ちがう、<b>背中</b>（my <b>back</b>）が痛いんだ」") +
 bub("コウスケは「<b>背中</b>（back）が！」とさけんだ → <b>Oh no, my back!</b>　リリアンは come <b>back</b>（もどる）と聞きまちがえた。最後の I mean my back hurts がヒント。") +
 ans("カ　Oh no, my back"))

D5 = {"n": 5, "title": "対話文（適する表現をえらぶ）", "pt": "", "head": HEAD + prob("次の対話を読み、文中（ 1 ）〜（ 4 ）にあてはまる最も適切なものを選択肢ア〜クの中から1つ選びなさい。同じものを重複して使うことはできません。") + SEL + P, "qs": [q1, q2, q3, q4]}
