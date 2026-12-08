# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "（㋐）was（　）what to eat ― 考えていた", "was ＋ ～ing ／ think <b>of</b>"),
    (2, "下線部㋑の並べかえ（3番目と5番目）", "日本文「このサラダは箸のほうが食べやすいと思う」"),
    (3, "下線部㋒ like we do to a child の意味", "like ＝ ～のように、do ＝ talk"),
    (4, "下線部㋓ irritated に近い意味", "そのあと「静かにしろと言おうと立ち上がった」"),
    (5, "下線部㋔ だれが・だれの食事をじゃましたくなかったか", "They ＝ the other people"),
    (6, "（㋕）夫が妻に言ったこと", "He was her eyes! と筆者のことば"),
    (7, "本文と<b>合わない</b>英文", "目が見えないのは<b>だれ</b>か"),
])

W = words([
    ("couple", "カップル", "夫婦"), ("back to back", "バック トゥ バック", "背中合わせに"), ("comfortable", "カンファタブル", "快適な"),
    ("purple", "パープル", "むらさき"), ("tiny", "タイニィ", "とても小さい"), ("candle", "キャンドル", "ろうそく"),
    ("lettuce", "レタス", "レタス"), ("powder snow", "パウダァ スノウ", "粉雪"), ("tasty", "テイスティ", "おいしそうな"),
    ("chopsticks", "チョップスティックス", "はし"), ("irritated", "イリテイティド", "いらいらした"), ("walking stick", "ウォーキング スティック", "つえ"),
    ("interrupt", "インタラプト", "じゃまをする"), ("noisy", "ノイズィ", "さわがしい"), ("restroom", "レストルーム", "トイレ"),
    ("gentle", "ジェントル", "やさしい"), ("exit", "エグズィット", "出口"), ("match", "マッチ", "～に合う"),
])

P = passage("本文（レストランの老夫婦）",
 para("第1段落：大きな声で話す男性") +
 sl("I entered a restaurant / to have dinner.", "私はレストランに入った / 夕食を食べるために。") +
 sl("There were some people, / but it was very quiet.", "何人か客がいたが / とても静かだった。") +
 sl("I took a seat / near an old couple.", "私は席についた / 老夫婦の近くに。") +
 sl("I could not see their faces well / because it was dark there / and I sat back to back with them.", "彼らの顔はよく見えなかった / そこは暗く / 背中合わせにすわったので。") +
 sl("[[1:While I was ( ㋐ ) what to eat,]] / I heard the man's voice.", "何を食べようか（㋐）いると / 男性の声が聞こえた。") +
 sl("It was loud / in the comfortable, quiet restaurant.", "それは大きかった / 快適で静かなレストランの中では。") +
 sl("[[6:\"How beautiful these flowers on the table are! / Purple, yellow, and white.]]", "「テーブルの花はなんてきれいなんだ！ / むらさき、黄色、白。") +
 sl("There is a tiny candle. / It's so cute!", "小さなろうそくがある。 / とてもかわいい！") +
 sl("Oh, here comes the salad. / Lettuce and tomato. / The tomatoes are bright red.", "ああ、サラダが来た。 / レタスとトマト。 / トマトは真っ赤だ。") +
 sl("What's this? / It is something white, / like powder snow on green lettuce.", "これは何だろう？ / 何か白いもの / 緑のレタスにかかった粉雪のような。") +
 sl("Oh, I see, it is cheese! / It looks tasty!\"", "ああ、わかった、チーズだ！ / おいしそうだ！」") +
 sl("He talked a lot / but his wife didn't say anything.", "彼はたくさん話したが / 妻は何も言わなかった。") +
 sl("He continued talking to her / in a loud voice.", "彼は妻に話し続けた / 大きな声で。") +
 sl("\"Which should I use, / chopsticks or a fork?", "「どちらを使えばいいかな / はしかフォークか？") +
 sl("[[2:<u>I think ( easier ／ eat ／ for ／ is ／ it ／ me ／ to ) this salad with chopsticks.</u>\"]]", "このサラダは、はしのほうが食べやすいと思うな」") +
 para("第2段落：いらいらする筆者") +
 sl("[[3:<u>The man talked to his wife / like we do to a child</u>.]]", "男性は妻に話しかけた / 私たちが子どもにするように。") +
 sl("Why was he saying so much / and saying it so loudly?", "なぜ彼はそんなにたくさん / しかも大きな声で言うのだろう。") +
 sl("I felt so [[4:<u>irritated</u>]] / [[4:that I stood up / to tell him to be quiet.]]", "私はとても<u>いらいらした</u>ので / 立ち上がった / 静かにするよう言うために。") +
 para("第3段落：白いつえ") +
 sl("At that moment, / I saw something white / beside the table.", "そのとき / 白いものが見えた / テーブルのそばに。") +
 sl("[[7:It was a walking stick.]]", "それはつえだった。") +
 sl("I soon understood the reason / he talked to her so much.", "私はすぐに理由がわかった / 彼が妻にたくさん話しかけた。") +
 sl("[[6:He was her eyes!]]", "彼は妻の目だったのだ！") +
 sl("[[5:I also understood / why the other people were so quiet.]]", "私はまたわかった / ほかの客がとても静かな理由が。") +
 sl("[[5:<u>They didn't want to interrupt the couple's dinner</u>.]]", "彼らは夫婦の夕食をじゃましたくなかったのだ。") +
 sl("[[5:If other people were noisy, / she couldn't 'see.']]", "ほかの人がさわがしいと / 彼女は「見る」ことができない。") +
 para("第4・5段落：トイレの場所をたずねる") +
 sl("\"What's the matter?\" / the man asked me / because I suddenly stood up behind her.", "「どうかしましたか？」と / 男性は私にたずねた / 私が急に彼女の後ろで立ち上がったので。") +
 sl("\"Oh, excuse me. / [[7:Where is the restroom?\",]] / I asked.", "「ああ、すみません。 / トイレはどこですか？」と / 私はたずねた。") +
 sl("\"Over there.\", / he pointed with a smile.", "「あちらです」と / 彼は笑顔で指さした。") +
 sl("When I walked to the restroom, / I saw many people smiling at them.", "トイレに歩いていくと / 多くの人が2人にほほえんでいるのが見えた。") +
 sl("I went to the restroom just to wash my hands / and came back to my seat.", "私は手を洗うためだけにトイレに行き / 席にもどった。") +
 sl("The man was cutting a steak / into small pieces.", "男性はステーキを切っていた / 小さく。") +
 sl("He said to her, / \"open your mouth… it's so good, isn't it? / This steak is cooked so well and smells good!\"", "彼は妻に言った / 「口を開けて…とてもおいしいね？ / このステーキはよく焼けていていいにおいだ！」") +
 sl("His voice was loud / but sounded very gentle.", "彼の声は大きかったが / とてもやさしく聞こえた。") +
 para("第6段落：青いハンカチ") +
 sl("They finished their dinner.", "2人は夕食を終えた。") +
 sl("He took her hand / and walked to the exit with her.", "彼は妻の手を取り / いっしょに出口へ歩いた。") +
 sl("I saw a ladies' handkerchief on their table. / It was hers.", "テーブルに女性用のハンカチが見えた。 / 彼女のものだった。") +
 sl("So I took it / and ran to them.", "それで私はそれを持って / 2人にかけよった。") +
 sl("\"Excuse me, / is this your handkerchief?", "「すみません / これはあなたのハンカチですか？") +
 sl("[[6:This blue handkerchief is like a beautiful sky]] / [[6:and matches your blue dress!\",]] / I said.", "この青いハンカチはきれいな空のようで / あなたの青いドレスにぴったりです！」と / 私は言った。") +
 sl("She replied \"Thank you so much.\" / with a smile on her face, / and her husband said to her, / [[6:\"( ㋕ )\"]]", "彼女は「どうもありがとう」と答えた / 笑顔で / そして夫は妻に言った / 「（㋕）」"))

q1 = qcard(1, "問1", "", "（㋐）was thinking of（考えていた）",
 prob("本文中の空欄（㋐）に入る最も適当なもの。" + ch("① think", "② thinking of", "③ thought", "④ thought of")) +
 askline("「何を食べようか<b>考えていた</b>」。前に <b>was</b> がある。") +
 steps(["前に was → <b>was ＋ ～ing</b>（～していた）の形。", "「～のことを考える」＝ think <b>of</b> ～ → was <b>thinking of</b> what to eat。"], cap="2つの手がかり") +
 ans("②　thinking of") +
 ox([("①", "think", "×", "形が合わない", "was think とは言わない"), ("②", "thinking of", "○", "○", "was thinking of ＝ 考えていた"),
     ("③", "thought", "×", "形が合わない", "was thought は「考えられた」（受け身）"), ("④", "thought of", "×", "形が合わない", "was thought of も受け身になる")], head=("", "選択肢", "", "理由")) +
 miss("While I was ～ing ＝「～している間に」。while の後ろはよく進行形になる。"))

q2 = qcard(2, "問2", "", "並べかえ It is ～ for 人 to …（3番目と5番目）",
 prob("下線部㋑の（　）内の語を日本語に合うように並べかえるとき、3番目と5番目にくるもの。<br>「このサラダは箸のほうが食べやすいと思う。」<br>" + en("I think ( 1 easier　2 eat　3 for　4 is　5 it　6 me　7 to ) this salad with chopsticks.") + ch("① 1－2", "② 1－6", "③ 5－3", "④ 5－6")) +
 askline("「<b>私にとって</b>このサラダを食べるのは<b>より簡単だ</b>」＝ It is ～ for 人 to …。") +
 steps([("「～するのは…だ」＝ <b>it is</b> ～ to …（it は「それ」と訳さない）", chunks([("it", "5", 1), ("is", "4", 1), ("easier", "1 より簡単", 1)])),
        ("「私にとって」＝ for me、「食べるのは」＝ to eat", chunks([("for", "3", 2), ("me", "6 私にとって", 2), ("to", "7", 4), ("eat", "2 食べる", 4), ("this salad", "このサラダを", 0)])),
        ("全部並べてから数える：it(1) is(2) {{easier}}(3) for(4) {{me}}(5) to(6) eat(7)", None)]) +
 ans("②　1－6", "I think it is easier for me to eat this salad with chopsticks.") +
 miss("for me（だれにとって）は to eat の<b>前</b>に置く。it is easier to eat for me にしない。"))

q3 = qcard(3, "問3", "", "like we do to a child の意味",
 prob("下線部㋒の意味。<br>① 男性は妻に子ども好きだということを話した。　② 男性は妻に子どもに話すような感じで話した。<br>③ 男性は妻に子どものためにやっていることを話した。　④ 男性は妻に好きな子どものことについて話した。") +
 askline("ここの <b>like</b> は「好き」ではなく「<b>～のように</b>」。do は前の talk（話す）のくり返し。") +
 chunks([("The man talked to his wife", "男性は妻に話した", 1), ("like", "～のように", 4), ("we do (＝talk) to a child", "私たちが子どもに話す", 2)]) +
 bub("前の段落で、男性は花の色やサラダの中身を1つずつ大きな声で説明していた。子どもに話しかけるような話し方。") +
 ans("②") +
 ox([("①", "子ども好きだと話した", "×", "意味がちがう", "like を「好き」と読んでいる"), ("②", "子どもに話すような感じで話した", "○", "○", "like ＝ ～のように、do ＝ talk"),
     ("③", "子どものためにしていることを話した", "×", "意味がちがう", ""), ("④", "好きな子どものことを話した", "×", "意味がちがう", "like を「好き」と読んでいる")]) +
 miss("like の後ろに〈主語 ＋ 動詞〉（we do）が来たら「～のように」。"))

q4 = qcard(4, "問4", "", "irritated に近い意味",
 prob("下線部㋓ irritated に最も近い意味のもの。" + ch("① angry", "② happy", "③ sorry", "④ surprised")) +
 askline("知らない語 irritated の気持ちを、<b>そのあとの行動</b>から決める。") +
 link(4, [("I felt so irritated", "とても irritated に感じた", "that I stood up to tell him to be quiet", "だから静かにするよう言おうと立ち上がった")]) +
 bub("so ～ that …（とても～なので…）。「静かにしろと言いに立ち上がる」ほどの気持ち ＝ <b>おこっている</b>。") +
 ans("①　angry") +
 ox([("①", "angry おこった", "○", "○", "静かにしろと言いに立ち上がった"), ("②", "happy 幸せな", "×", "逆", ""),
     ("③", "sorry 申しわけない", "×", "話に合わない", ""), ("④", "surprised おどろいた", "×", "話に合わない", "おどろいただけなら注意しに行かない")], head=("", "選択肢の意味", "", "理由")) +
 miss("知らない語は、前後の<b>行動</b>や<b>理由</b>から気持ちをおしはかる。"))

q5 = qcard(5, "問5", "", "They はだれか",
 prob("下線部㋔の意味。<br>① 二人は周りの人たちの食事を邪魔したくなかった。　② 二人は周りの人たちから食事を見られたくなかった。<br>③ 周りの人たちは二人の食事を邪魔したくなかった。　④ 周りの人たちは二人から食事を見られたくなかった。") +
 askline("They（彼らは）＝ だれか。<b>すぐ前の文</b>の主語を見る。") +
 link(5, [("They didn't want to interrupt the couple's dinner", "彼らは夫婦の夕食をじゃましたくなかった", "why the other people were so quiet", "ほかの客がとても静かな理由（すぐ前の文）")]) +
 bub("They ＝ the other people（ほかの客）。じゃましたくないのは the couple's dinner（<b>夫婦の</b>夕食）。") +
 ans("③") +
 ox([("①", "二人が周りの人の食事をじゃましたくない", "×", "人がちがう", "They は二人ではなく周りの人"), ("②", "二人が見られたくない", "×", "人がちがう", ""),
     ("③", "周りの人が二人の食事をじゃましたくない", "○", "○", "the other people ＋ the couple's dinner"), ("④", "周りの人が見られたくない", "×", "意味がちがう", "interrupt ＝ じゃまする")]) +
 miss("「だれが」と「だれの」を逆にしない。主語は They（周りの人）、目的語は the couple's dinner。"))

q6 = qcard(6, "問6", "", "（㋕）夫が妻に言ったこと",
 prob("本文中の空欄（㋕）に入る最も適当なもの。" + chl("① He is your eyes, too.", "② I am your eyes, too.", "③ It is your eyes, too.", "④ They are your eyes, too.")) +
 askline("筆者がハンカチの<b>色</b>を言葉で説明した。それを聞いて夫が妻に言ったこと。") +
 link(6, [("( ㋕ ) is your eyes, too.", "（㋕）も君の目だね", "He was her eyes! ／ This blue handkerchief is like a beautiful sky", "彼は妻の目だった！／青いハンカチはきれいな空のよう")]) +
 bub("夫は景色を言葉にして妻の「目」になっていた。筆者も同じことをした → 夫から見て「<b>彼</b>（筆者）<b>も</b>君の目だね」。") +
 ans("①　He is your eyes, too.") +
 ox([("①", "彼（筆者）も君の目だね", "○", "○", "筆者も色を言葉で伝えた"), ("②", "ぼくも君の目だね", "×", "人がちがう", "夫はもともと目の役（too に合わない）"),
     ("③", "それも君の目だね", "×", "意味が合わない", "ハンカチが目になるのではない"), ("④", "彼らも君の目だね", "×", "人がちがう", "言葉で説明したのは筆者1人")]) +
 miss("夫が妻に話している場面。夫から見て筆者は He。too（～も）は「夫と同じように」。"))

q7 = qcard(7, "問7", "", "本文と合わない英文",
 prob("本文の内容と<u>一致しないもの</u>。" + chl("① The old couple couldn't see and talked loudly.", "② The old woman couldn't see.", "③ The other people in the restaurant understood they should be quiet for the old woman.", "④ The writer wanted to tell the man to be quiet but he didn't.")) +
 askline("4つのうち<b>本文と合わない</b>ものを1つ選ぶ。目が見えないのは<b>夫婦2人</b>か、<b>妻だけ</b>か。") +
 link(7, [("The old couple couldn't see", "老夫婦（2人とも）は目が見えなかった", "He was her eyes! ／ a walking stick", "彼（夫）は妻の目だった／つえ（妻のもの）", "⇔")], cap="問題の言葉 と 本文の言葉 をくらべる") +
 ans("①") +
 ox([("①", "老夫婦は2人とも目が見えず大声で話した", "○", "本文と逆", "夫は見えている（He was her eyes）"),
     ("②", "老婦人は目が見えなかった", "×", "本文と同じ", "walking stick ／ he was her eyes"),
     ("③", "ほかの客は老婦人のため静かにすべきとわかっていた", "×", "本文と同じ", "They didn't want to interrupt …"),
     ("④", "筆者は静かにと言いたかったが言わなかった", "×", "本文と同じ", "stood up to tell … → Where is the restroom?")], head=("", "選択肢の意味", "答え", "本文と合う？ ／ 本文のどこ")) +
 miss("couple（夫婦＝2人）と woman（妻1人）のちがいに気づくかがポイント。"))

D4 = dict(n=4, title="長文読解（物語：レストランの老夫婦）", pt="", head=ASK + W + INTROL + P, qs=[q1, q2, q3, q4, q5, q6, q7])
