# -*- coding: utf-8 -*-
from common import *

def t(spk, en_, ja):
    return sl(en_, ja, spk=spk, label="")

HEAD = howto("この大問の解き方", "（　）の<b>前の発言</b>に対する返事になっているか、<b>後ろの発言</b>につながるかの2つを確かめる。同じ選択肢は2回使えないので、決めやすい所から入れる。")

SEL = tbl(["記号", "選択肢", "意味"], [
    [">ア", "Don't worry", "<b>心配しないで</b>"], ["イ", "Where is it", "それはどこ？"], [">ウ", "That's impossible", "<b>それはありえない</b>"],
    ["エ", "How do you know", "どうして知っているの？"], ["オ", "Let's worry", "心配しよう"], [">カ", "What do you mean", "<b>どういう意味？</b>"],
    [">キ", "What's wrong", "<b>どうしたの？</b>"], ["ク", "That's possible", "それはありえる"]])

P = passage("対話文（マサヤとセイヤ ― スマートフォンがない）",
 t("Masaya", "[[1:Oh no!]]", "しまった！") +
 t("Seiya", "[[1:( 1 )? / Did you lose something?]]", "（ 1 ）？ / 何かなくしたの？") +
 t("Masaya", "Maybe I did. / I can't find my smartphone!", "たぶんそうだ。 / スマートフォンが見つからない！") +
 t("Seiya", "You had it a moment ago, / didn't you? / I saw you writing a message.", "さっきまで持っていたよね、 / そうでしょ？ / メッセージを書いているのを見たよ。") +
 t("Masaya", "Yes. / I'm sure I had it / when I left the classroom.", "うん。 / たしかに持っていた / 教室を出たときは。") +
 t("Seiya", "[[2:Let's go back and look for it. / You probably dropped it / when you changed your shoes.]]", "もどってさがそう。 / たぶん落としたんだよ / くつをはきかえたときに。") +
 t("Masaya", "[[2:( 2 )! / Look, / I'm still wearing my indoor shoes.]]", "（ 2 ）！ / 見て、 / ぼくはまだ上ばきをはいているよ。") +
 t("Seiya", "Why? / We're going home now. / Did you forget to change your shoes, too?", "どうして？ / 今から帰るんだよ。 / くつをはきかえるのも忘れたの？") +
 t("Masaya", "[[3:I was thinking about my homework. / What should I do?]]", "宿題のことを考えていたんだ。 / どうしたらいい？") +
 t("Seiya", "[[3:( 3 ). / Let's check the classroom again. / Maybe someone has seen it.]]", "（ 3 ）。 / もう一度教室を見てみよう。 / だれかが見たかもしれない。") +
 t("Masaya", "Wait a second... / I've found it! / It was in my pocket.", "ちょっと待って… / 見つけた！ / ポケットの中にあった。") +
 t("Seiya", "What? / Then why did you look in your bag?", "えっ？ / じゃあ、どうしてかばんの中を見たの？") +
 t("Masaya", "Well, / I always put it in the same place / in my bag. / When I couldn't see it there, / I panicked.", "ええと、 / いつも同じ場所に入れるんだ / かばんの。 / そこに見えなかったとき、 / あせったんだ。") +
 t("Seiya", "[[4:All's well that ends well.]]", "All's well that ends well.（終わりよければすべてよし。）") +
 t("Masaya", "[[4:( 4 )?]]", "（ 4 ）？") +
 t("Seiya", "[[4:It's an English saying. / It means / everything is okay in the end.]]", "英語のことわざだよ。 / 意味は～だ / 最後にはすべてうまくいく。"))

q1 = qcard(1, "( 1 )", "", "「しまった！」と聞いて",
 askline("直前：マサヤ「Oh no!」。直後：「何か<b>なくしたの</b>？」→ 何があったのかを<b>たずねている</b>。") +
 bub("こまっている相手に声をかける決まった言い方 → <b>What's wrong?</b>（どうしたの？）") +
 ans("キ　What's wrong") +
 miss("イ Where is it?（それはどこ？）は、まだ何の話かわからないので it が指すものがない。"))

q2 = qcard(2, "( 2 )", "", "「くつをはきかえたときに落とした」と言われて",
 askline("直後：「見て、ぼくは<b>まだ上ばき</b>をはいている」→ くつを<b>はきかえていない</b>。") +
 bub("はきかえていないのだから、そのときに落とすはずがない → <b>That's impossible!</b>（それはありえない）") +
 ans("ウ　That's impossible") +
 miss("ク That's possible（ありえる）は反対の意味。im- がつくと「～でない」になる（possible ⇔ <b>im</b>possible）。"))

q3 = qcard(3, "( 3 )", "", "「どうしたらいい？」と聞かれて",
 askline("直前：マサヤ「<b>What should I do?</b>（どうしたらいい？）」。直後：「もう一度教室を見てみよう」と<b>はげましている</b>。") +
 bub("こまっている友だちを落ち着かせる → <b>Don't worry.</b>（心配しないで）") +
 ans("ア　Don't worry") +
 miss("オ Let's worry（心配しよう）とは言わない。worry の前の Don't と Let's を見分ける。"))

q4 = qcard(4, "( 4 )", "", "ことわざを聞いて",
 askline("直後：セイヤ「英語のことわざだよ。<b>It means</b> ～（～という<b>意味</b>だ）」→ マサヤは意味を<b>たずねた</b>。") +
 link(4, [("What do you mean?", "どういう意味？", "It means everything is okay in the end.", "最後にはすべてうまくいくという意味だ", "→", "たずねる", "答える")], cap="たずねる文 と 答える文 をつなぐ") +
 ans("カ　What do you mean") +
 miss("エ How do you know?（どうして知っているの？）なら、答えは「～で知った」になるはず。答えの <b>means</b> と問いの <b>mean</b> が同じ語。"))

D5 = {"n": 5, "title": "対話文（適する表現をえらぶ）", "pt": "", "head": HEAD + prob("次の対話を読み、文中（ 1 ）〜（ 4 ）にあてはまる最も適切なものを選択肢ア〜クの中から1つ選びなさい。同じものを重複して使うことはできません。") + SEL + P, "qs": [q1, q2, q3, q4]}
