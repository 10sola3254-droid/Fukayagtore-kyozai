# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "（A）〜（D）に入る語の組み合わせ", "（　）の<b>前後</b>の語"),
    (2, "3か所の〔　〕に共通して入る1語", "朝の空気・車・人をほめる"),
    (3, "下線部(1) おどろいたわけ", "すぐ後ろの文"),
    (4, "( 2 ) に入る語句", "白は半分 ⇔ オレンジは2台"),
    (5, "下線部(3) の理由", "母が言った言葉"),
    (6, "並べかえ（5番目）", "It takes ＋ 人 ＋ 時間 ＋ to ～"),
    (7, "( 5 ) に入るもの", "Well done. に続くほめ言葉"),
    (8, "2024年のグレーの車の割合", "<b>48.5％</b>・<b>16％低い</b>・<b>7％低い</b>"),
    (9, "本文と合うものを2つ", "だれの話か・いつの話か"),
])

W = words([
    ("be surprised at ～", "サプ<b>ラ</b>イズド", "～におどろく"), ("elementary school", "エレ<b>メ</b>ンタリィ", "小学校"),
    ("project", "プ<b>ラ</b>ヂェクト", "（調べ学習の）課題"), ("fifth grade", "<b>フィ</b>フス グ<b>レ</b>イド", "5年生"),
    ("take care of ～", "<b>テ</b>イク <b>ケ</b>ア", "～の世話をする"), ("research", "リ<b>サ</b>ーチ", "調査"),
    ("count", "<b>カ</b>ウント", "数える"), ("shout out", "<b>シャ</b>ウト <b>ア</b>ウト", "大声で言う"),
    ("tally chart", "<b>タ</b>リィ <b>チャ</b>ート", "集計表"), ("amazed", "ア<b>メ</b>イズド", "とてもおどろいた"),
    ("result", "リ<b>ザ</b>ルト", "結果"), ("almost half", "<b>オ</b>ールモウスト <b>ハ</b>ーフ", "ほぼ半分"),
    ("on the other hand", "<b>ア</b>ザァ <b>ハ</b>ンド", "いっぽうで"), ("look up", "<b>ル</b>ック <b>ア</b>ップ", "調べる"),
    ("discover", "ディス<b>カ</b>ヴァ", "発見する"), ("according to ～", "ア<b>コ</b>ーディング", "～によると"),
    ("survey", "<b>サ</b>ーヴェイ", "調査"), ("including ～", "インク<b>ル</b>ーディング", "～をふくめて"),
    ("the least popular", "<b>リ</b>ースト", "最も人気がない"), ("care about ～", "<b>ケ</b>ア アバウト", "～を気にする"),
    ("safe", "<b>セ</b>イフ", "安全な"), ("be connected to ～", "コ<b>ネ</b>クティド", "～と関係がある"),
    ("character", "<b>キャ</b>ラクタァ", "性格"), ("image", "<b>イ</b>ミヂ", "イメージ・見た目の印象"),
    ("match", "<b>マ</b>ッチ", "合う・あてはまる"), ("modern", "<b>マ</b>ダン", "現代的な"),
    ("less expensive", "<b>レ</b>ス イクス<b>ペ</b>ンスィヴ", "より安い"), ("display", "ディスプ<b>レ</b>イ", "見せる・示す"),
    ("be proud of ～", "プ<b>ラ</b>ウド", "～をほこりに思う"), ("definitely", "<b>デ</b>フィニトリィ", "ぜったいに"),
    ("opposite", "<b>ア</b>ポズィット", "反対"), ("percentage", "パ<b>セ</b>ンティヂ", "割合"),
    ("increase", "インク<b>リ</b>ース", "ふえる"), ("common", "<b>カ</b>モン", "ふつうの・よくある"),
    ("option", "<b>ア</b>プション", "選べるもの"), ("guess", "<b>ゲ</b>ス", "～だと思う"),
])

P = passage("本文（車の色の自由研究）",
 para("第1段落：はじめての新車") +
 sl("Last week, / I showed my grandfather / my first new car.", "先週、 / 私は祖父に見せた / はじめての新車を。") +
 sl("I was surprised at his words.", "私は祖父の言葉におどろいた。") +
 sl('He said, / "Did you forget / your elementary school project?"', "祖父は言った、 / 「忘れたのかい / 小学校の課題を。」") +
 sl("[[1:I ( A ) remembered / the summer vacation ten years ago,]] / and we both laughed / for a long time.", "私は（ A ）思い出した / 10年前の夏休みを、 / そして2人で笑った / 長い間。") +
 para("第2段落：車の色を数える") +
 sl("When I was in the fifth grade / of elementary school, / I had to do a free-study project / during the summer vacation.", "私が5年生だったとき / 小学校の、 / 自由研究をしなければならなかった / 夏休みの間に。") +
 sl("Like many other children, / I loved cars.", "ほかの多くの子どもと同じように、 / 私は車が大好きだった。") +
 sl("[[1:My grandparents ( B ) took care of me / at that time,]] / so I asked my grandfather / to help me with my research.", "祖父母が（ B ）私の世話をしてくれていた / そのころ、 / だから祖父にたのんだ / 調査を手伝ってくれるように。") +
 sl("First, / I wanted to know / which was the most popular car color / in my town.", "まず、 / 知りたかった / どれが最も人気のある車の色なのか / 私の町で。") +
 sl("[[2:In the morning, / when it was a little 〔　　〕,]] / we counted the different car colors / that came past us on the road.", "朝、 / 少し〔　　〕ときに、 / 私たちはいろいろな車の色を数えた / 道で前を通りすぎる。") +
 sl("It was hard work, / but we had so much fun.", "大変な作業だった、 / でもとても楽しかった。") +
 sl("We shouted out the different colors / and made a tally chart.", "私たちは色を大声で言い / 集計表を作った。") +
 sl("We did this / for one hour every day / for a week.", "これをした / 毎日1時間 / 1週間。") +
 sl("[[3:<u>(1)I was amazed by the results.</u>]]", "<u>(1)私は結果にとてもおどろいた。</u>") +
 sl("[[3:Almost half of the cars we saw / were white.]]", "私たちが見た車のほぼ半分が / 白だった。") +
 sl("[[4:( 2 ), / only two of the cars / were orange.]]", "（ 2 ）、 / たった2台だけが / オレンジだった。") +
 sl("When we finished counting cars, / I looked up more information / about car colors / on the Internet.", "車を数え終えたとき、 / 私はもっと情報を調べた / 車の色について / インターネットで。") +
 sl("[[1:I discovered / that the results were the ( C ) / all over Japan.]]", "私は発見した / 結果は（ C ）だと / 日本中で。") +
 para("第3段落：2014年の調査") +
 sl("[[8:According to a survey in 2014, / when I did my project, / 48.5% of cars in Japan were white,]] / including business cars.", "2014年の調査によると、 / 私が課題をした年の、 / 日本の車の48.5％が白だった、 / 仕事用の車をふくめて。") +
 sl("[[8:The second most popular color was gray, / which was 16% lower / than the most popular color.]]", "2番目に人気の色はグレーで、 / それは16％低かった / 最も人気の色より。") +
 sl("[[9:Just over 10% of cars were black,]] / and the least popular color was orange, / with only 0.28%.", "10％を少しこえる車が黒で、 / 最も人気がない色はオレンジだった、 / たった0.28％で。") +
 sl("I told my grandmother / about what we had learned / while eating <i>omuraisu</i> for lunch.", "私は祖母に話した / 私たちがわかったことについて / 昼食にオムライスを食べながら。") +
 sl('She asked me, / "Why do you think / white is the most popular color? / You need to write about that / in your project too."', "祖母はたずねた、 / 「どうして～と思う？ / 白がいちばん人気の色だ。 / それについても書かなくちゃね / 課題の中に。」") +
 sl("I thought about the reasons / for a long time.", "私は理由について考えた / 長い間。") +
 para("第4段落：母と父の車") +
 sl("I asked my mother / why she chose a gray car.", "私は母にたずねた / なぜグレーの車をえらんだのか。") +
 sl('[[5:She said, / "I don\'t care about having a 〔　　〕 car. / I bought it / because it is safe and a good price."]]', "母は言った、 / 「〔　　〕車を持つことは気にしないの。 / それを買ったのは / 安全で、ねだんがちょうどいいからよ。」") +
 sl("Then I asked my dad / why he had a red car.", "それから父にたずねた / なぜ赤い車に乗っているのか。") +
 sl('He said, / "I wanted something more exciting / than white or black."', "父は言った、 / 「もっとわくわくするものがほしかったんだ / 白や黒より。」") +
 para("第5段落：色と性格、課題の完成") +
 sl("I decided to look online / to see if there was any more information / about car colors.", "私はネットで調べることにした / もっと情報があるか見るために / 車の色について。") +
 sl("Again, / I was surprised / by the information I found.", "また、 / 私はおどろいた / 見つけた情報に。") +
 sl("On the Internet it said / the color of your car / is connected to your character.", "ネットには書いてあった / 車の色は / 性格と関係があると。") +
 sl("[[5:People who want a safe car / but don't care much about their image / buy gray cars.]]", "安全な車がほしい / でも見た目の印象はあまり気にしない人が / グレーの車を買う。") +
 sl("[[5:<u>(3)That matched my mother.</u>]]", "<u>(3)それは母にあてはまった。</u>") +
 sl("Red cars have a fun and strong image, / like my father.", "赤い車は楽しくて強いイメージがある、 / 父のように。") +
 sl("I also checked the character / of white car drivers, / because there were so many.", "私は性格も調べた / 白い車に乗る人の、 / とても多かったから。") +
 sl("White is popular / because they like clean and modern things.", "白は人気だ / 彼らはきれいで現代的なものが好きだから。") +
 sl("[[9:Also, / white paint is less expensive / than any other color.]]", "また、 / 白の塗料はより安い / ほかのどの色よりも。") +
 sl("That is why / over 40% of drivers / choose it every year.", "そういうわけで / 40％をこえる運転者が / 毎年それをえらぶ。") +
 sl("[[6:<u>(4)( me ／ a ／ finish ／ it ／ long time ／ to ／ took )</u> my project.]]", "<u>(4)（　並べかえ　）</u>私の課題を。") +
 sl("I used pictures and graphs / to display the information.", "私は絵とグラフを使った / 情報を見せるために。") +
 sl("At the end of the summer vacation, / I showed it to my grandfather.", "夏休みの終わりに、 / それを祖父に見せた。") +
 sl('[[7:When he read my finished project, / he said, / "Well done. / 【 (5) 】."]]', "祖父はできあがった課題を読むと、 / 言った、 / 「よくやった。 / 【 (5) 】。」") +
 sl('Then he asked, / "How about you? / What color car will you buy / in the future?"', "それからたずねた、 / 「おまえはどうだい？ / 何色の車を買うんだい / しょうらい。」") +
 sl('"I\'ll definitely get an orange car!" / I answered.', "「ぜったいにオレンジの車を買うよ！」と / 私は答えた。") +
 sl('[[2:"People who drive colorful cars / are so 〔　　〕.]] / I don\'t want a simple color / like white."', "「カラフルな車に乗る人は / とても〔　　〕。 / 地味な色はいやだよ / 白みたいな。」") +
 para("第6段落：10年後の今") +
 sl("[[1:Now, / ten years ( D ) that,]] / I looked at my new white car / with my grandfather / and laughed.", "今、 / それから10年（ D ）、 / 私は新しい白い車を見て / 祖父といっしょに / 笑った。") +
 sl("I had done the opposite / of what I had said.", "私は反対のことをした / 自分が言ったことの。") +
 sl("Using my smartphone, / I checked to see / if orange cars were still unpopular.", "スマートフォンを使って、 / 調べてみた / オレンジの車は今も人気がないのか。") +
 sl("In 2024, / orange is still the least popular color for cars, / but the percentage has increased to 1%.", "2024年、 / オレンジは今も最も人気がない車の色だ、 / でも割合は1％にふえた。") +
 sl("[[9:White cars are less popular / than in the past, / at 37%, / but it is still the most common color.]]", "白い車は人気が下がった / 昔より、 / 37％で、 / でも今もいちばん多い色だ。") +
 sl("[[8:<u>(6)The popularity of gray cars / is 7% lower / than it was ten years ago.</u>]]", "<u>(6)グレーの車の人気は / 7％低い / 10年前より。</u>") +
 sl("There are more options now, / with new colors like gold / becoming popular.", "今はえらべる色がふえ、 / ゴールドのような新しい色が / 人気になってきている。") +
 sl("However, / I am glad / I bought my simple white car.", "しかし、 / 私はうれしい / 地味な白い車を買って。") +
 sl("It looks clean and modern, / and I am happy with it.", "それはきれいで現代的に見え、 / 私は満足している。") +
 sl("I guess / adults think differently / to children.", "私は思う / 大人はちがう考え方をするのだと / 子どもとは。"))

q1 = qcard(1, "問1", "", "（A）〜（D）の語の組み合わせ",
 prob("文中（A）〜（D）に入る語の組み合わせとして最も適切なものを1つ選びなさい。" +
      chl("ア　A. slowly　B. never　C. few　D. before", "イ　A. fast　B. sometimes　C. many　D. after", "ウ　A. quick　B. always　C. similar　D. before", "エ　A. soon　B. often　C. same　D. after")) +
 askline("4つの（　）を1つずつ決める。<b>the（ C ）</b>と <b>ten years（ D ）that</b> から決めると早い。") +
 tbl(["（　）", "前後の語", "入る語", "わけ"], [
     [">（C）", "the results were the（C）all over Japan", "<b>same</b>", "<b>the same</b> ＝「同じ」。the の後ろに置けるのは same だけ"],
     [">（D）", "Now, ten years（D）that", "<b>after</b>", "今は、それから10年<b>後</b>。before なら「前」になる"],
     [">（A）", "I（A）remembered", "<b>soon</b>", "言われて<b>すぐに</b>思い出した"],
     [">（B）", "My grandparents（B）took care of me", "<b>often</b>", "祖父母が<b>よく</b>世話をしてくれた → だから祖父にたのんだ"]]) +
 ans("エ　A. soon　B. often　C. same　D. after") +
 miss("ウ の similar（にている）は the similar とは言わない。ア の never（一度も～ない）では「だから祖父にたのんだ」につながらない。"))

q2 = qcard(2, "問2", "", "3か所に共通して入る1語",
 prob("文中3か所の〔　〕に共通して入る1語を書きなさい。ただし解答は小文字で書きなさい。") +
 askline("3つの文<b>すべて</b>に入れて意味が通る1語。夏の<b>朝</b>の空気と、車や人を<b>ほめる</b>言葉の両方に使える語。") +
 tbl(["本文", "cool の意味", "訳"], [
     ["In the morning, when it was a little 〔<b>cool</b>〕", "<b>すずしい</b>", "朝、少しすずしいときに"],
     ["I don't care about having a 〔<b>cool</b>〕 car", "<b>かっこいい</b>", "かっこいい車を持つことは気にしない"],
     ["People who drive colorful cars are so 〔<b>cool</b>〕", "<b>かっこいい</b>", "カラフルな車に乗る人はとてもかっこいい"]]) +
 steps(["夏休みの朝に外で車を数える → 少し<b>すずしい</b>時間。",
        "母：見た目は気にしない。安全とねだんでえらんだ → <b>かっこいい</b>車でなくてよい。",
        "「すずしい」と「かっこいい」の両方の意味がある語 → <b>cool</b>。"], cap="考え方") +
 ans("cool") +
 miss("cold（寒い）は夏の朝に合わず、車や人にも使えない。nice も入りそうだが、a little nice（少しよい）とは言いにくい。"))

q3 = qcard(3, "問3", "", "下線部(1) おどろいたわけ",
 prob("文中下線部(1)について、次の英文の質問に対する答えとして最も適切なものを1つ選びなさい。<br>Why was the writer amazed?" + chl(
     "ア　Because he didn't realize so many cars were white.", "イ　Because he realized that orange cars were becoming popular.",
     "ウ　Because his father also drove a white car every day.", "エ　Because he had never seen an orange car on the street.")) +
 askline("質問：<b>なぜ筆者はとてもおどろいたのか。</b>　the results（結果）の中身は<b>すぐ後ろ</b>の文。") +
 link(3, [("so many cars were white", "とても多くの車が白だった", "Almost half of the cars we saw were white.", "見た車のほぼ半分が白だった", "＝", "選択肢の言葉", "本文の言葉")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("ア　Because he didn't realize so many cars were white.") +
 ox([("ア", "白い車がそんなに多いとは気づいていなかった", "○", "○", "Almost half … were white."),
     ("イ", "オレンジの車が人気になってきていると気づいた", "×", "逆", "only two（たった2台）"),
     ("ウ", "父も毎日白い車に乗っていた", "×", "ない", "父の車は<b>赤</b>"),
     ("エ", "道でオレンジの車を見たことがなかった", "×", "逆", "2台は見た")]) +
 miss("エ は never（一度も～ない）が言いすぎ。オレンジは「少ない」だけで、2台は通った。"))

q4 = qcard(4, "問4", "", "( 2 )：反対のことをならべる",
 prob("文中（ 2 ）を補うのに最も適切な語句を1つ選びなさい。" + ch("ア　On my hand", "イ　On your hand", "ウ　On one hand", "エ　On the other hand")) +
 askline("（ 2 ）の前：白は<b>ほぼ半分</b>。（ 2 ）の後ろ：オレンジは<b>たった2台</b>。→ 2つの関係は？") +
 chunks([("白 ＝ ほぼ半分", "多い", 1), ("⇔", "", 0), ("On the other hand", "いっぽうで", 4), ("⇔", "", 0), ("オレンジ ＝ 2台", "少ない", 3)]) +
 bub("<b>反対</b>のことをならべるときは <b>On the other hand</b> ＝「<b>いっぽうで・それに対して</b>」。") +
 ans("エ　On the other hand") +
 miss("ウ On one hand は「いっぽうでは」と<b>1つ目</b>を言うときの形。2つ目（反対のほう）は the other。ア・イ は「私の／あなたの手の上に」。"))

q5 = qcard(5, "問5", "", "下線部(3) の理由",
 prob("文中下線部(3)について、その理由を1つ選びなさい。" + chl(
     "ア　お母さんは明るく情熱的な性格でカラフルな色が好きだから。", "イ　お母さんは車の色を気にするより、安全性を重視していたから。",
     "ウ　お母さんはお父さんと同じ安全な色の車を買いたかったから。", "エ　お母さんは白い車より安全性の高い赤い車を買いたかったから。")) +
 askline("That matched my mother.（それは母に<b>あてはまった</b>）。That ＝ すぐ前の文。母が言った言葉とくらべる。") +
 tbl(["ネットの説明（グレーの車を買う人）", "母の言葉"], [
     ["want a <b>safe</b> car（安全な車がほしい）", "because it is <b>safe</b>（安全だから）"],
     ["don't care much about their image（見た目は気にしない）", "I don't care about having a cool car（かっこいい車でなくてよい）"]]) +
 ans("イ　お母さんは車の色を気にするより、安全性を重視していたから。") +
 ox([("ア", "明るくカラフルな色が好き", "×", "人", "楽しく強いイメージの赤は<b>父</b>"), ("イ", "見た目より安全性を重視", "○", "○", "safe ／ don't care"),
     ("ウ", "父と同じ色の車", "×", "ない", "母はグレー、父は赤"), ("エ", "赤い車を買いたかった", "×", "人", "赤い車は<b>父</b>")], head=("", "選択肢の内容", "", "理由")) +
 miss("That や it が出たら、<b>すぐ前の文</b>にもどって中身を確かめる。"))

q6 = qcard(6, "問6", "", "並べかえ：It takes ＋ 人 ＋ 時間 ＋ to ～",
 prob("文中下線部(4)の（　）内の語句を並べかえて文意の通る英文を作り、5番目にくる語句の記号を書きなさい。<br>( ア. me ／ イ. a ／ ウ. finish ／ エ. it ／ オ. long time ／ カ. to ／ キ. took ) my project.") +
 askline("took（take の過去形）と時間（long time）がある →「（人）が～するのに<b>時間がかかる</b>」＝ <b>It takes ＋ 人 ＋ 時間 ＋ to ＋ 動詞の原形</b>。") +
 steps(["主語は <b>It</b>（文のはじめなので大文字にする）。動詞は <b>took</b>。",
        "<b>me</b>（人）→ <b>a long time</b>（時間）の順。",
        "何をするのに？ → <b>to finish</b> my project（課題を終えるのに）。"], cap="並べ方") +
 chunks([("It", "①", 1), ("took", "②", 1), ("me", "③", 2), ("a", "④", 3), ("long time", "⑤", 4), ("to", "⑥", 3), ("finish", "⑦", 3), ("my project.", "", 0)]) +
 note("It took me a long time to finish my project.（課題を終えるのに長い時間がかかった。）") +
 ans("オ　long time（5番目）") +
 miss("long time は2語で<b>1つ</b>と数える。I took ～ ではなく、主語は <b>It</b>。この It は「それ」と訳さない。"))

q7 = qcard(7, "問7", "", "( 5 )：祖父のほめ言葉",
 prob("文中【 (5) 】に入る最も適切なものを1つ選びなさい。" + ch("ア　I'm proud of you", "イ　My car is my pride", "ウ　You'll drive a long way", "エ　I'll drive your car")) +
 askline("直前：できあがった課題を読んで「<b>Well done.</b>（よくやった）」。→ 続く言葉は？") +
 bub("ほめる言葉が続く → <b>I'm proud of you.</b>（おまえをほこりに思うよ）。be proud of ～ ＝「～をほこりに思う」。") +
 ans("ア　I'm proud of you") +
 ox([("ア", "おまえをほこりに思うよ", "○", "○", "Well done. に続くほめ言葉"), ("イ", "私の車は私のほこりだ", "×", "ない", "祖父の車の話はしていない"),
     ("ウ", "おまえは長い道のりを運転するだろう", "×", "ない", "筆者はまだ小学生"), ("エ", "私がおまえの車を運転しよう", "×", "ない", "")]) +
 miss("イ は pride（ほこり）という似た語を使ったひっかけ。課題を<b>ほめている</b>場面であることをおさえる。"))

q8 = qcard(8, "問8", "", "2024年のグレーの車の割合（計算）",
 prob("文中下線部(6)について、2024年のグレーの車の割合はどのくらいですか。1つ選びなさい。" + ch("ア　32.5%", "イ　16%", "ウ　25.5%", "エ　9%")) +
 askline("下線部(6)：グレーは10年前より<b>7％低い</b>。→ まず<b>10年前（2014年）のグレー</b>を出す。数字は第3段落。") +
 tbl(["本文", "わかること"], [
     ["2014 … <b>48.5%</b> of cars in Japan were white", "2014年：白は 48.5％（最も人気）"],
     ["gray, which was <b>16% lower</b> than the most popular color", "2014年：グレーは白より16％低い"],
     ["gray cars is <b>7% lower</b> than it was ten years ago", "2024年：グレーは2014年より7％低い"]]) +
 steps(["2014年のグレー：48.5 − 16 ＝ <b>32.5</b>（％）。", "2024年のグレー：32.5 − 7 ＝ <b>25.5</b>（％）。"], cap="計算") +
 ans("ウ　25.5%") +
 miss("ア 32.5％は<b>2014年</b>のグレー（1回目の引き算で止めたもの）。エ 9％は 16 − 7 で、まちがった数どうしを引いている。<b>2回</b>引き算をする。"))

q9 = qcard(9, "問9", "", "本文の内容と合うものを2つ",
 prob("本文の内容と一致するものを2つ選びなさい。" + chl(
     "ア　The writer spent little time on his homework when he was a child.", "イ　In 2014, the writer's grandfather had a red car that he loved to drive.",
     "ウ　In 2014, there were more white cars than black cars in Japan.", "エ　Of all the car paint colors we see in Japan, the cheapest is white.",
     "オ　The writer's grandmother liked omuraisu so she bought a yellow car.", "カ　The most popular color for cars has changed over the last ten years.",
     "キ　Thanks to this report, orange cars are now the most popular in Japan.")) +
 askline("選択肢を1つずつ、本文の同じ場面とくらべる。<b>だれの</b>話か、<b>いつの</b>話かに注意。") +
 ans("ウ・エ") +
 ox([("ア", "筆者は子どものころ、宿題にほとんど時間をかけなかった", "×", "逆", "It took me a long time（長い時間がかかった）"),
     ("イ", "2014年、祖父は大好きな赤い車を持っていた", "×", "人", "赤い車は<b>父</b>"),
     ("ウ", "2014年、日本では黒い車より白い車が多かった", "○", "○", "白 48.5％ ／ 黒 just over 10％"),
     ("エ", "日本で見る車の塗料の色で、いちばん安いのは白だ", "○", "○", "less expensive than any other color"),
     ("オ", "祖母はオムライスが好きなので黄色い車を買った", "×", "ない", "オムライスは昼食に食べただけ"),
     ("カ", "車の最も人気の色は、この10年で変わった", "×", "逆", "白は still the most common color（今もいちばん）"),
     ("キ", "このレポートのおかげで、オレンジの車が今いちばん人気だ", "×", "逆", "still the least popular（今も最も人気がない）")]) +
 miss("エ：<b>less expensive than any other color</b>（ほかのどの色より安い）＝ <b>the cheapest</b>（いちばん安い）。比較級で最上級の意味を表している。"))

D1 = {"n": 1, "title": "長文読解（車の色の自由研究）", "pt": "", "head": INTROL + ASK + W + P, "qs": [q1, q2, q3, q4, q5, q6, q7, q8, q9]}
