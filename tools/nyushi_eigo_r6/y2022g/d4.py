# -*- coding: utf-8 -*-
from core import *

ASK4 = asklist([
    (1, "空欄 A に入る文を選ぶ（色紙にメッセージを書こう、への返事）", "次の Ayako の It's a popular present"),
    (2, "Ayako が自分たちの考えを他の部員に伝えようとする理由（日本語）", "Let's tell … のあとの I think …"),
    (3, "〔 is / he / him / interested / something 〕の並べかえ", "give 人 物、be interested in ～"),
    (4, "自己紹介シートの B（趣味）に入るもの", "Naoto の Based on this sheet, how about … flowers"),
    (5, "Naoto said that に続く文を選ぶ", "花の案と Kimmy の反対"),
    (6, "本文③の内容と合う文を選ぶ", "だれが何をするか（ピアノ）"),
    (7, "3つの案から1つ選び、2文以上で書く", "I think we should ＋ 理由の文"),
    (8, "（　）them to him? に4語以上（いつわたす？）", "答えが How about this Friday afternoon?"),
])

W4 = words([
    ("ALT", "エイエルティー", "外国語指導助手"), ("calligraphy", "カリグラフィ", "書道"), ("advice", "アドヴァイス", "助言"),
    ("work", "ワーク", "作品"), ("present", "プレズント", "プレゼント"), ("right now", "ライト ナウ", "今すぐに"),
    ("wonder ～", "ワンダァ", "～だろうかと思う"), ("discussion", "ディスカッション", "話し合い"), ("self-introduction", "セルフイントロダクション", "自己紹介"),
    ("based on ～", "ベイスト オン", "～に基づけば"), ("rule", "ルール", "規則"), ("have trouble", "トラブル", "こまる"),
    ("instead", "インステッド", "かわりに"), ("album", "アルバム", "アルバム"), ("conclusion", "コンクルージョン", "結論"),
    ("come up with ～", "カム アップ", "～を思いつく"), ("prepare", "プリペア", "準備する"), ("be interested in ～", "インタレスティッド", "～に興味がある"),
])

P41 = passage("本文① 放課後の3人（Naoto・Kimmy・Ayako）",
 sl("Our ALT, Mr. Smith / is going back to Australia.", "ぼくたちの ALT のスミス先生が / オーストラリアに帰ってしまう。", spk="Naoto") +
 sl("He often comes to this calligraphy club. / All the members in our club / like him very much.", "先生はよくこの書道部に来てくれる。 / 部員はみんな / 先生が大好きだ。") +
 sl("He is very nice to us. / He gives us good advice.", "先生はとてもやさしい。 / いい助言をくれるよね。", spk="Kimmy") +
 sl("He helps us a lot. / He loves the calligraphy works we make, too.", "たくさん助けてくれる。 / 私たちが作る書道の作品も大好きだし。", spk="Ayako") +
 sl("Hey, I have an idea. / How about giving him a present?", "ねえ、考えがあるの。 / 先生にプレゼントをあげるのはどう？") +
 sl("That's a good idea! / What should we get for him?", "いい考えだね！ / 何を用意しようか。", spk="Naoto") +
 sl("[[1:Let's write messages for him on shikishi.]] / [[1:I think he'll be glad / to read our messages.]]", "色紙に先生へのメッセージを書こうよ。 / 先生は喜ぶと思うよ / 私たちのメッセージを読んで。", spk="Kimmy") +
 sl("【 A 】 / [[1:It's a popular present / and easy to make.]]", "【A】 / 人気のプレゼントだし / 作るのも簡単だね。", spk="Ayako") +
 sl("Should we make something else for him?", "ほかにも何か作ったほうがいいかな。") +
 sl("We should give him shikishi and one more thing, / but I cannot think of any good ideas / right now.", "色紙ともう1つあげるといいね、 / でもいい考えが思いつかない / 今すぐには。", spk="Naoto") +
 sl("I wonder / what he would like.", "どうだろう / 先生は何が好きかな。", spk="Kimmy") +
 sl("[[2:Let's tell the other members of our club / about our ideas.]] / [[2:I think {{they will help us choose a good present}}.]]", "部のほかの部員に話そう / 私たちの考えを。 / みんながいいプレゼントを選ぶのを手伝ってくれると思う。", spk="Ayako"),
 how="会話文は話す人ごとに。色のついたところが答えの根拠（問の色と同じ）。")

P42 = passage("本文② 次の日の話し合い（自己紹介シート）",
 sl("So, everyone in our club / wants to give Mr. Smith a present, right?", "じゃあ、部員みんなが / スミス先生にプレゼントをあげたいんだよね。", spk="Naoto") +
 sl("Yes, we talked about plans for a present / during the club meeting yesterday, / but we couldn't decide / what to give him / as a present with the shikishi.", "うん、プレゼントの計画について話したよ / きのうの部のミーティングで、 / でも決められなかった / 何をあげるか / 色紙といっしょのプレゼントとして。", spk="Ayako") +
 sl("Then, we need to think of a good plan.", "それなら、いい計画を考えないとね。", spk="Kimmy") +
 sl("After we talked in the club meeting, / one of the club members gave me / Mr. Smith's self-introduction sheet.", "ミーティングで話したあと、 / 部員の1人がくれたんだ / スミス先生の自己紹介シートを。", spk="Naoto") +
 sl("Mr. Smith gave it to all the students / in his first English class.", "先生が全員にくばったものだよ / 最初の英語の授業で。") +
 sl("I think it'll help. / Let's look for ideas on the sheet.", "役に立つと思う。 / シートでアイデアをさがそう。") +
 sl("[[3:It's better to give〔 is ／ he ／ him ／ interested ／ something 〕in.]]", "（先生が興味のあるもの）をあげるほうがいい。") +
 sl("Oh, I remember / I was given this sheet / when I was a first-year student. / That's a good idea.", "ああ、覚えてる / このシートをもらったわ / 1年生のとき。 / いい考えね。", spk="Ayako") +
 sl("[[4:Based on this sheet, / how about giving him {{flowers}}, too?]] / [[5:I'm sure he'll like them.]]", "このシートに基づけば、 / 花もあげるのはどう？ / きっと気に入ってくれるよ。", spk="Naoto") +
 sl("[[5:I don't think that's a good idea.]] / I think there are rules / for taking flowers or plants / out of the country.", "それはいい考えではないと思う。 / 規則があると思う / 花や植物を持ち出すことには / 国の外へ。", spk="Kimmy") +
 sl("Oh, you mean / that he cannot take flowers / from Japan to Australia?", "えっ、つまり / 花を持っていけないってこと？ / 日本からオーストラリアへ。", spk="Naoto") +
 sl("I'm not sure, / but if the flowers we give him / cannot be taken from Japan to Australia, / he may have trouble.", "よくわからないけど、 / もし私たちがあげる花が / 日本からオーストラリアへ持っていけなかったら、 / 先生がこまるかも。", spk="Kimmy") +
 sl("If we give him things / that are too large or heavy, / it'll be hard for him / to carry them to Australia, / so we shouldn't choose things like that.", "もし先生にものをあげて / それが大きすぎたり重すぎたりしたら、 / 先生は大変 / オーストラリアへ運ぶのが、 / だからそういうものは選ばないほうがいい。", spk="Ayako") +
 sl("You're right. / What should we give him instead?", "そうだね。 / かわりに何をあげようか。", spk="Naoto") +
 '<div class="prob" style="background:#fff"><span class="l" style="background:#C07000">Self-Introduction Sheet</span>Timothy Smith<br>出身地：Australia　／　一番好きなもの：<span class="mk" style="background:#FFF2A3">Japanese pop songs</span>　／　趣味：<b>【 B 】</b>　／　やってみたいこと：Calligraphy and <i>kendo</i></div>')

P43 = passage("本文③ 話し合いの続き",
 sl("How about singing some songs for him? / Do you know any good Japanese pop songs, Kimmy?", "先生に歌を歌うのはどう？ / いい日本のポップソングを知ってる、キミー？", spk="Ayako") +
 sl("Yes, I do. / I'll think of some Japanese pop songs / we can sing for him.", "うん、知ってる。 / 日本のポップソングを考えておくね / 先生のために歌えるものを。", spk="Kimmy") +
 sl("Thanks. / I'm sure he'll like listening to Japanese pop songs / because he wrote so / on his self-introduction sheet.", "ありがとう。 / きっと日本のポップソングを聞くのが好きだよ / そう書いていたから / 自己紹介シートに。", spk="Naoto") +
 sl("[[6:Well, I can play the piano, / so {{I will play the piano for the songs}}.]]", "ええと、私はピアノがひけるから、 / 歌のためにピアノをひくね。", spk="Kimmy") +
 sl("I think we can use the music classroom at school / if we ask our music teacher, Ms. Fukuda.", "学校の音楽室が使えると思う / 音楽の福田先生にたのめば。") +
 sl("[[6:If we choose to sing songs for him, / I'll ask her.]]", "先生に歌を歌うことに決めたら、 / 私が福田先生にたのむね。") +
 sl("Great. / Well, how about collecting pictures of us / and making a photo album for him?", "いいね。 / それと、ぼくたちの写真を集めて / 先生にアルバムを作るのはどう？", spk="Naoto") +
 sl("That's also a good idea. / We'll have to find a lot of pictures. / Oh, I have another idea, too.", "それもいい考えだね。 / 写真をたくさん見つけないとね。 / あ、もう1つ考えがあるの。", spk="Kimmy"))

P44 = passage("本文④ 結論",
 sl("[[7:We can also make some calligraphy works / as a present.]] / What do you think?", "書道の作品を作ることもできるよ / プレゼントとして。 / どう思う？", spk="Kimmy") +
 sl("Good idea. / I wonder / what words we should write for the works.", "いい考え。 / どうしようかな / 作品にどんな言葉を書けばいいか。", spk="Naoto") +
 sl("So, we have come up with three ideas for presents. / [[7:Singing songs for him, / a photo album, / and calligraphy works.]]", "これでプレゼントの案を3つ思いついたね。 / 先生に歌を歌う、 / 写真のアルバム、 / 書道の作品。", spk="Kimmy") +
 sl("How about giving him the shikishi / and all three of these presents?", "色紙と / この3つのプレゼント全部をあげるのはどう？") +
 sl("We don't have enough time / to prepare all of them. / [[7:We should give him the shikishi and one more present. / Let's choose one of the three.]]", "時間が足りないよ / 全部準備するには。 / 色紙ともう1つのプレゼントをあげよう。 / 3つの中から1つ選ぼう。", spk="Naoto") +
 sl("OK. / I think we should【 C 】", "わかった。 / 私たちは【C】と思う。", spk="Ayako") +
 sl("I agree with you. / I hope Mr. Smith will like our presents.", "賛成。 / スミス先生がプレゼントを気に入ってくれるといいな。", spk="Kimmy") +
 sl("I hope so, too. / Let's tell the other club members about our plan. / I'm sure they'll like it.", "ぼくもそう願う。 / ほかの部員に計画を話そう。 / きっと気に入ってくれるよ。", spk="Naoto") +
 '<div class="note2">〔注〕advice 助言／work 作品／right now 今すぐに／wonder ～ ～だろうかと思う／discussion 話し合い／self-introduction 自己紹介／based on ～ ～に基づけば／album アルバム／conclusion 結論／come up with ～ ～を思いつく／prepare ～ ～を準備する</div>')

q1 = qcard(4, "問1", "3点", "空欄に入る文を選ぶ",
 prob("空欄 A にあてはまる最も適切なものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア I don't believe it.　イ That sounds good.　ウ Don't worry about it.　エ I'll give it to you.</span>") +
 askline("Kimmy「色紙にメッセージを書こう」→ Ayako「【A】人気のプレゼントだし、作るのも簡単」。") +
 link(1, [("【 A 】", "Ayako の返事", "It's a popular present and easy to make.", "人気で、作るのも簡単（ほめている）", "→後ろ", "空欄", "本文")]) +
 bub("あとに<b>ほめる理由</b>が続く → 賛成の返事「<b>それはいいね</b>」＝ That sounds good.") +
 ans("イ") +
 ox([("ア", "信じられない", "×", "話", "賛成の流れに合わない"), ("イ", "それはいいね", "○", "○", "あとに「人気で簡単」と理由"),
     ("ウ", "心配しないで", "×", "話", "心配している人はいない"), ("エ", "それをあなたにあげる", "×", "話", "プレゼントは先生へ")]) +
 miss("空欄の<b>すぐあとの文</b>が答えの理由になっていることが多い。"))

q2 = qcard(4, "問2", "4点", "理由を日本語で書く",
 prob("本文①で、Ayako は、自分たちの考えを他の部員たちに伝えようとするのはなぜだと述べていますか。日本語で書きなさい。") +
 askline("Let's tell the other members … のあとの <b>I think ～</b>（～と思うから）。") +
 link(2, [("自分たちの考えを他の部員に伝える", "", "Let's tell the other members of our club about our ideas.", "部のほかの部員に考えを話そう", "＝", "問題", "本文"),
          ("なぜ？", "", "I think they will help us choose a good present.", "いいプレゼントを選ぶのを手伝ってくれると思う", "→", "問題", "本文")]) +
 steps([("they（彼らが）＝ほかの部員たち。help us choose ～＝私たちが～を選ぶのを手伝う。", ""),
        ("文の終わりを「～から。」にする。", "")]) +
 grp(ans("（ほかの部員たちが）よいプレゼントを選ぶのを手伝ってくれると思うから。"),
     touan("この形で書けば4点", "<span class='fill'>他の部員たちが、自分たちがよいプレゼントを選ぶのを手伝ってくれると思うから。</span>")) +
 gen([("プレゼントをあげたいから。", "選ぶのを手伝ってくれるから", "理由の文（I think …）を訳す"), ("部員が選んでくれるから。", "手伝ってくれる", "help us choose は「選ぶのを手伝う」")]))

q3 = qcard(4, "問3", "4点", "語を並べかえる",
 prob("〔 is / he / him / interested / something 〕内のすべての語を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>It's better to give〔　　　　　　〕in.</span>") +
 askline("「<b>先生が興味のあるもの</b>をあげるほうがいい」の文にする。") +
 steps([("give ＋ 人 ＋ 物 の順 → give <b>him</b>（先生に）<b>something</b>（もの）。", chunks([("him", "① 先生に", 1), ("something", "② もの", 2), ("he is interested", "③ 先生が興味がある", 3)])),
        "something のうしろに「主語＋動詞」をつないで説明する（which が省略された形）→ something <b>he is interested</b> in。",
        "最後の in は be interested <b>in</b> ～（～に興味がある）の in。"]) +
 grp(ans("him something he is interested"),
     touan("この形で書けば4点", "It's better to give〔 <span class='fill'>him something he is interested</span> 〕in.")) +
 miss("× give something him（人が先）　× he is interested something（something は in の目的語。前に出る）"))

q4 = qcard(4, "問4", "3点", "表の空欄 B に入るものを選ぶ",
 prob("本文②の内容と合うように、Self-Introduction Sheet の空欄 B にあてはまる最も適切なものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア Collecting pens　イ Cooking　ウ Traveling　エ Taking care of flowers</span>") +
 askline("B は<b>趣味</b>。シートを見た Naoto が何を提案したか。") +
 link(4, [("趣味：【 B 】", "", "Based on this sheet, how about giving him flowers, too?", "このシートに基づけば、花もあげるのはどう？", "←", "シート", "本文")]) +
 bub("シートを見て「<b>花</b>をあげよう」と言った → 趣味は花に関係するもの → <b>Taking care of flowers</b>（花の世話）。") +
 ans("エ") +
 ox([("ア", "ペン集め", "×", "話", "ペンの話は出ない"), ("イ", "料理", "×", "話", "料理の話は出ない"),
     ("ウ", "旅行", "×", "話", "旅行の話は出ない"), ("エ", "花の世話", "○", "○", "シートを見て花を提案")]) +
 miss("Based on this sheet（このシートに基づけば）は「シートに書いてあることから考えた」という合図。"))

q5 = qcard(4, "問5", "3点", "Naoto said that に続く文を選ぶ",
 prob("本文②の内容と合うように、次の英語に続く最も適切なものを、ア～エの中から一つ選びなさい。<br><span class='en'>Naoto said that<br>ア flowers were good as a present, but Kimmy didn't agree with that idea.<br>イ something that was too large or heavy was not bad as a present.<br>"
      "ウ he needed Mr. Smith's self-introduction sheet, so he asked Ayako to find it at her house.<br>エ the self-introduction sheet was easy to read, so Ayako thought it was very useful to study English.</span>") +
 askline("Naoto が言ったこと、と合うものを選ぶ。") +
 link(5, [("flowers were good as a present", "花はプレゼントにいい", "how about giving him flowers, too? I'm sure he'll like them.", "花もどう？きっと気に入る", "＝", "選択肢ア", "本文"),
          ("Kimmy didn't agree", "キミーは賛成しなかった", "I don't think that's a good idea.", "いい考えではないと思う", "＝", "選択肢ア", "本文")]) +
 ans("ア") +
 ox([("ア", "花はいいプレゼントだと言ったが、キミーは反対した", "○", "○", "Naoto の提案と Kimmy の反対"),
     ("イ", "大きすぎ・重すぎるものも悪くない", "×", "逆", "Ayako は選ばないほうがいいと言った"),
     ("ウ", "シートが必要でアヤコに家でさがすようたのんだ", "×", "話", "シートは部員の1人がくれた"),
     ("エ", "シートは読みやすく英語の勉強に役立つ", "×", "話", "そんな話はない")]) +
 miss("イは本文の言葉（too large or heavy）を使っているが、<b>言った人も内容も逆</b>。"))

q6 = qcard(4, "問6", "4点", "本文③と合う文を選ぶ",
 prob("本文③の内容と合うものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア Naoto thinks it is difficult to take good pictures.<br>イ Ayako has a lot of pictures she collected with Mr. Smith.<br>ウ Mr. Smith has never listened to Japanese pop songs.<br>エ Kimmy will play the piano if they sing songs for Mr. Smith.</span>") +
 askline("ア〜エに1つずつ ○× をつける。") +
 link(6, [("Kimmy will play the piano if they sing songs", "歌うならキミーがピアノをひく", "I can play the piano, so I will play the piano for the songs.", "ピアノがひけるから歌のためにひく", "＝", "選択肢エ", "本文")]) +
 ans("エ") +
 ox([("ア", "いい写真をとるのは難しいと Naoto は思っている", "×", "話", "写真を「集める」話。とるのが難しいとは言っていない"),
     ("イ", "アヤコはスミス先生と集めた写真をたくさん持っている", "×", "話", "これから見つける（We'll have to find）"),
     ("ウ", "スミス先生は日本のポップソングを聞いたことがない", "×", "逆", "一番好きなもの＝Japanese pop songs"),
     ("エ", "歌を歌うならキミーがピアノをひく", "○", "○", "I will play the piano for the songs")]) +
 miss("ウは「一番好きなもの」が Japanese pop songs なので、聞いたことがないはずがない。シートも根拠になる。"))

q7 = qcard(4, "問7", "4点", "3つの案から1つ選び、2文以上で書く",
 prob("空欄 C について、あなたなら、本文④の3つのプレゼントの案の中からどのプレゼントを選びますか。会話が自然な流れになるように、I think we should に続けて、あなたが選んだプレゼントについて2文以上の英文を書きなさい。1文目は選んだプレゼントを1つあげて、2文目以降はその理由が伝わるように書きなさい。") +
 askline("① 3つ（歌・写真のアルバム・書道の作品）から1つ選ぶ　② 2文目から<b>理由</b>。") +
 kata(["① I think we should ___give him a photo album___ .",
       "② ___He can remember___ ＋（理由）."],
      [("give him calligraphy works. He wants to try calligraphy, so he will be happy.", "書道の作品をあげる。先生は書道をやってみたいので喜ぶ。〔シートが根拠〕"),
       ("sing songs for him. He likes Japanese pop songs the best.", "先生に歌を歌う。日本のポップソングが一番好きだから。〔シートが根拠〕"),
       ("give him a photo album. He can remember his time with us when he sees it.", "アルバムをあげる。見るたびに私たちとの時間を思い出せる。")],
      note="理由は<b>自己紹介シート</b>（一番好きなもの・やってみたいこと）や「思い出に残る」「軽くて持ち運べる」を使うと書きやすい。") +
 touan("答え（例）　この形で書けば4点", "I think we should <span class='fill'>give him calligraphy works.</span><br>"
       "<span class='fill'>He wants to try calligraphy. He will be happy to get our works.</span>") +
 gen([("I think we should singing songs.", "sing songs", "should のあとは原形"),
      ("give him flowers", "3つの案から", "花は本文で反対された。3つの中から選ぶ"),
      ("1文だけ", "2文以上", "選んだもの＋理由の文")]))

q8 = qcard(4, "問8", "4点", "会話の（　）に4語以上の英語を書く",
 prob("次は、後日の Naoto と Kimmy の会話です。自然な会話になるように、（　）に適切な4語以上の英語を書きなさい。<br>"
      "<span class='en'>Naoto: Finally, we are ready. Let's give him our presents.<br>Kimmy: I hope he will like them.（　　　）them to him?<br>Naoto: How about this Friday afternoon? I think he will be at school.<br>Kimmy: OK. I can't wait!</span>") +
 askline("返事が「<b>今週の金曜日の午後</b>はどう？」→ 質問は「<b>いつ</b>それをわたそうか」。") +
 kata(["___When___ ___should___ ___we___ ___give___ them to him?"],
      [("When should we give", "いつわたしたらいい？"), ("When can we give", "いつわたせる？"), ("When will we give", "いつわたす？")],
      note="時をたずねる <b>When</b> で始め、疑問文の語順（助動詞＋主語＋動詞の原形）。うしろの them to him に合う動詞は give。") +
 grp(ans("When should we give", "When can we give なども可"), touan("この形で書けば4点", "（ <span class='fill'>When should we give</span> ）them to him?　<span class='wc'>When(1) should(2) we(3) give(4)＝4語</span>")) +
 gen([("Where should we give", "When", "答えは場所ではなく日時"), ("When we should give", "When should we give", "疑問文の語順"), ("When should we gave", "give", "should のあとは原形")]))

D4 = dict(n=4, title="ALT へのプレゼントを決める話し合い", pt="29点", head=ASK4 + W4 + P41 + P42 + P43 + P44, qs=[q1, q2, q3, q4, q5, q6, q7, q8])
