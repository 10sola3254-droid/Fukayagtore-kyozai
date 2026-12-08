# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "（㋐）に入るつなぎの語", "前後が<b>反対</b>の内容か"),
    (2, "下線部㋑ ケイトが男を助けたかった理由", "下線部のすぐ後ろの because"),
    (3, "（㋒）何かを～しなければ助けない", "前の文 want something"),
    (4, "下線部㋓ to show と同じ使い方の不定詞", "「～すること」かどうか"),
    (5, "下線部㋔の並べかえ（3番目と5番目）", "日本文「私が何も持っていない時に助けてくれた唯一の人」"),
    (6, "（㋕）教訓をいつも～しなさい", "後ろの this important lesson"),
    (7, "本文と<b>合わない</b>英文", "選択肢を1つずつ本文とくらべる"),
])

W = words([
    ("once upon a time", "ワンス アポン ア タイム", "むかしむかし"), ("owner", "オウナァ", "持ち主・店主"), ("be known for ～", "ノウン", "～で知られている"),
    ("kindness", "カインドネス", "親切"), ("poor", "プア", "まずしい"), ("needs", "ニーズ", "必要なもの"),
    ("shake", "シェイク", "ふるえる"), ("ask for ～", "アスク", "～を求める"), ("invite", "インヴァイト", "招く"),
    ("as usual", "ユージュアル", "いつものように"), ("to one's surprise", "サプライズ", "おどろいたことに"), ("be dressed in ～", "ドレスト", "～を着ている"),
    ("actually", "アクチュアリィ", "実は"), ("wallet", "ワレット", "さいふ"), ("test", "テスト", "ためす"),
    ("gold coin", "ゴウルド コイン", "金貨"), ("lesson", "レッスン", "教訓"), ("care for ～", "ケア", "～を思いやる"),
])

P = passage("本文（親切な店主ケイト）",
 para("第1段落：親切なケイト") +
 sl("Once upon a time, / there was a store owner named Kate / who lived in a small town.", "むかしむかし / ケイトという店主がいた / 小さな町に住む。") +
 sl("She sold simple things / in her small shop.", "彼女は質素なものを売っていた / 小さな店で。") +
 sl("[[7:She was known for her kindness.]]", "彼女は親切なことで知られていた。") +
 sl("Every day, / she helped poor people / by giving them food and clothes.", "毎日 / 彼女はまずしい人々を助けた / 食べ物や服をあげて。") +
 sl("[[1:( ㋐ ) Kate did not have a lot of money,]] / [[1:she always thought about the needs of others first.]]", "（㋐）ケイトはお金をあまり持っていなかった / いつも他人に必要なものを先に考えた。") +
 sl("One cold afternoon, / Kate saw a poor man / standing outside of her shop.", "ある寒い午後 / ケイトはまずしい男を見た / 店の外に立っている。") +
 sl("The man looked very hungry and cold, / shaking from the winter wind / and looking for help.", "男はとても空腹で寒そうだった / 冬の風でふるえ / 助けをさがしていた。") +
 para("第2段落：男を助ける") +
 sl("The man was old and tired.", "男は年をとっていて疲れていた。") +
 sl("He came to Kate / and asked for some food to eat.", "彼はケイトのところに来て / 食べ物を求めた。") +
 sl("[[2:<u>Kate wanted to help him</u>]] / [[2:because she thought / it was good to be kind / to people who needed help.]]", "ケイトは彼を助けたかった / なぜなら思っていたから / 親切にするのはよいことだと / 助けを必要とする人に。") +
 sl("She said, / \"I will give you some food and clothes.\"", "彼女は言った / 「食べ物と服をあげますよ」") +
 sl("[[7:She invited him into her shop.]]", "彼女は彼を店に招き入れた。") +
 sl("[[7:She gave him warm food]] / [[7:and a coat to keep him warm.]]", "彼女は温かい食べ物をあげた / そして体を温めるコートを。") +
 sl("He was very happy / and left with a big smile on his face, / feeling warmer and happier / after having received the kind help.", "彼はとても喜び / 満面の笑みで去った / 温かく幸せな気持ちになって / 親切な助けを受けたあと。") +
 para("第3段落：男の言葉") +
 sl("After the man ate, / he told Kate, / \"You are very kind.", "男は食べたあと / ケイトに言った / 「あなたはとても親切ですね。") +
 sl("[[3:Many people want something]] / [[3:when they help someone.]]", "多くの人は何かをほしがります / だれかを助けるときに。") +
 sl("[[3:They don't help people]] / [[3:if they don't ( ㋒ ) something.\"]]", "彼らは人を助けません / 何かを（㋒）なければ。」") +
 para("第4段落：男の正体") +
 sl("The next week, / Kate went to the market as usual.", "次の週 / ケイトはいつものように市場に行った。") +
 sl("To her surprise, / the man came back, / but now he was dressed in fine clothes / and looked very different.", "おどろいたことに / 男がもどってきた / だが今度は立派な服を着て / 全くちがって見えた。") +
 sl("[[7:He explained / that he was actually a rich man]] / [[7:who had lost his coat and wallet]] / for a while.", "彼は説明した / 自分は実は金持ちで / コートとさいふをなくしていたのだと / しばらくの間。") +
 sl("Finally, / he was able to find them.", "ようやく / 彼はそれらを見つけられた。") +
 sl("He wanted [[4:<u>to show</u>]] Kate / his deep thanks for her kindness.", "彼はケイトに示したかった / 親切への深い感謝を。") +
 para("第5段落：金貨のふくろ") +
 sl("The rich man said, / \"I tested many people in the town, / but [[5:you were the only one ( had ／ helped ／ I ／ me ／ when ／ who ) nothing.]]", "金持ちの男は言った / 「町でたくさんの人をためしましたが / あなたは私が何も持っていない時に助けてくれた唯一の人でした。") +
 sl("Now, / I want to give you something / to thank you for your kindness.\"", "今 / 何かをさしあげたい / 親切のお礼に。」") +
 sl("[[7:He then gave Kate a large bag full of gold coins.]]", "そして彼はケイトに金貨でいっぱいの大きなふくろをあげた。") +
 para("第6段落：本当の親切") +
 sl("The rich man said, / \"You showed me / that true kindness is not about having a lot of money / but about having a good heart.", "金持ちの男は言った / 「あなたは教えてくれました / 本当の親切はお金をたくさん持つことではなく / よい心を持つことだと。") +
 sl("[[6:Always ( ㋕ ) this important lesson]] / [[6:you have learned.\"]]", "いつもこの大切な教訓を（㋕）ください / あなたが学んだ。」") +
 sl("Kate was very happy.", "ケイトはとても幸せだった。") +
 sl("She continued to live simply and help others / as she had always done.", "彼女は質素に暮らし人を助け続けた / ずっとしてきたように。") +
 sl("She knew / that kindness was more important than wealth.", "彼女は知っていた / 親切は財産より大切だと。") +
 sl("Kate's actions showed / that a person's worth is not in their things, / but in their ability to care for others.", "ケイトの行動は示した / 人の価値は持ち物にあるのではなく / 他人を思いやる力にあると。") +
 note("〔注〕wealth 財産／worth 価値"))

q1 = qcard(1, "問1", "", "（㋐）～だけれども（Although）",
 prob("本文中の空欄（㋐）に入る最も適当なもの。" + ch("① Although", "② But", "③ However", "④ If")) +
 askline("「お金はあまりない」と「いつも他人を先に考えた」をつなぐ語。空所は<b>文の最初</b>。") +
 link(1, [("Kate did not have a lot of money,", "お金をあまり持っていなかった", "she always thought about the needs of others first", "いつも他人に必要なものを先に考えた", "⇔", "（㋐）のあと", "コンマのあと")]) +
 bub("前と後ろが<b>反対</b>の内容 →「～だけれども」。文の<b>最初</b>に置いて、コンマで2つの文をつなげるのは <b>Although</b>。") +
 ans("①　Although") +
 ox([("①", "Although ～だけれども", "○", "○", "Although ～, … ＝ ～だけれども…"), ("②", "But しかし", "×", "形が合わない", "But は2つ目の文の前に置く（, but she …）"),
     ("③", "However しかし", "×", "形が合わない", "However, のあとに1つの文。2つの文はつなげない"), ("④", "If もし～なら", "×", "つながりが合わない", "反対の内容をつながない")], head=("", "選択肢の意味", "", "理由")) +
 miss("But も However も「しかし」だが、文の最初に置いて〈～, …〉の2つの文をつなげるのは Although（Though）だけ。"))

q2 = qcard(2, "問2", "", "下線部の理由は because のあと",
 prob("下線部㋑の理由。<br>① 困っている人に食べ物と衣服を与えることがケイトの仕事だったから。<br>② 助けを必要としている人に親切にすることが良いことだと考えていたから。<br>③ 男性が昔からの知り合いで、助けたいと思ったから。<br>④ 知らない人であっても困っている人がいたら助けるように親に言われて育ったから。") +
 askline("ケイトが男を助けたかった理由。下線部の<b>すぐ後ろの because</b> から読む。") +
 link(2, [("助けたかった理由", "なぜ？", "because she thought it was good to be kind to people who needed help", "助けを必要とする人に親切にするのはよいことだと思っていたから")]) +
 ans("②") +
 ox([("①", "それが仕事だったから", "×", "本文にない", "仕事は店で品物を売ること"), ("②", "助けが必要な人に親切にするのはよいと考えた", "○", "○", "it was good to be kind to people who needed help"),
     ("③", "昔からの知り合いだったから", "×", "本文にない", "知り合いとは書いていない"), ("④", "親に言われて育ったから", "×", "本文にない", "親の話はない")]) +
 miss("理由をきかれたら、まず because ／ so ／ to ～ をさがす。"))

q3 = qcard(3, "問3", "", "（㋒）何かを得なければ助けない",
 prob("本文中の空欄（㋒）に入る最も適当なもの。" + ch("① get", "② give", "③ lose", "④ take")) +
 askline("多くの人は、何かを（㋒）しなければ人を助けない。<b>1つ前の文</b>と同じ意味になる語。") +
 link(3, [("They don't help people if they don't ( ㋒ ) something.", "何かを（㋒）なければ助けない", "Many people want something when they help someone.", "多くの人は助けるとき何かをほしがる")]) +
 bub("「助けるとき何かがほしい」＝「何かを<b>もらえ</b>なければ助けない」。もらう・手に入れる ＝ <b>get</b>。") +
 ans("①　get") +
 ox([("①", "get 手に入れる", "○", "○", "want something（何かほしい）と同じ"), ("②", "give あげる", "×", "逆", "あげるのではなくもらいたい"),
     ("③", "lose なくす", "×", "話に合わない", ""), ("④", "take 持っていく・取る", "×", "話に合わない", "「お礼をもらう」の意味ではふつう get")]) +
 miss("don't と don't の2つの否定がある文。「～しなければ…しない」＝「～するときだけ…する」と読みかえる。"))

q4 = qcard(4, "問4", "", "不定詞の使い方（～すること）",
 prob("下線部㋓ to show と同じ用法の不定詞を含む文。" + chl("① He is planning <u>to travel</u> around the world.", "② He went to the store <u>to buy</u> some milk.", "③ I want something hot <u>to drink</u>.", "④ She has a lot of homework <u>to do</u>.")) +
 askline("He wanted <b>to show</b> … ＝「示す<b>こと</b>を望んだ（示したかった）」。to show は「～すること」。") +
 tbl(["使い方", "意味", "見分け方"], [[">名詞のように使う", "～すること", "want ／ plan ／ like などの<b>後ろ</b>"], ["形容詞のように使う", "～するための・～すべき", "名詞（something ／ homework）の<b>すぐ後ろ</b>"], ["副詞のように使う", "～するために", "動作（went）の<b>目的</b>"]]) +
 ans("①　He is planning to travel …") +
 ox([("①", "世界一周旅行<b>すること</b>を計画している", "○", "○", "planning ＋ to travel ＝ ～すること"), ("②", "牛乳を買う<b>ために</b>店に行った", "×", "使い方がちがう", "目的（～するために）"),
     ("③", "何か温かい<b>飲む</b>もの", "×", "使い方がちがう", "something を説明（～するための）"), ("④", "<b>やるべき</b>宿題がたくさん", "×", "使い方がちがう", "homework を説明（～すべき）")], head=("", "選択肢の訳", "", "理由")) +
 miss("want to ～ と plan to ～ は同じ形（動詞 ＋ to ～）。どちらも「～すること」。"))

q5 = qcard(5, "問5", "", "並べかえ（3番目と5番目）",
 prob("下線部㋔の（　）内の語を日本語に合うように並べかえるとき、3番目と5番目にくるもの。<br>「あなたは私が何も持っていない時に助けてくれた唯一の人だった。」<br>" + en("you were the only one ( 1 had　2 helped　3 I　4 me　5 when　6 who ) nothing.") + ch("① 1－5", "② 2－5", "③ 4－1", "④ 4－3")) +
 askline("「唯一の人」の後ろに「助けてくれた」をつけ、さらに「何も持っていない時に」をつける。") +
 steps([("「私を助けてくれた唯一の人」＝ the only one の後ろに who ＋ 動詞", chunks([("the only one", "唯一の人", 0), ("who", "6", 3), ("helped", "2 助けた", 2), ("me", "4 私を", 2)])),
        ("「私が何も持っていない時に」＝ when ＋ 主語 ＋ 動詞（最後の nothing はもう外にある）", chunks([("when", "5 ～時に", 1), ("I", "3 私が", 1), ("had", "1 持っていた", 1), ("nothing", "何も～ない", 0)])),
        ("全部並べてから数える：who(1) helped(2) {{me}}(3) when(4) {{I}}(5) had(6)", None)]) +
 ans("④　4－3", "… the only one who helped me when I had nothing.") +
 miss("had nothing ＝「何も持っていなかった」。not がなくても nothing で「ない」の意味になる。"))

q6 = qcard(6, "問6", "", "（㋕）教訓をいつも覚えておいて",
 prob("本文中の空欄（㋕）に入る最も適当なもの。" + ch("① catch", "② forget", "③ lose", "④ remember")) +
 askline("「あなたが学んだこの<b>大切な教訓</b>をいつも（㋕）してください」。") +
 link(6, [("Always ( ㋕ ) this important lesson", "いつもこの大切な教訓を（㋕）", "remember", "覚えている", "→", "問題の言葉", "合う語")]) +
 bub("大切な教訓は「<b>覚えておいて</b>」ほしいもの。Always（いつも）とも合う。") +
 ans("④　remember") +
 ox([("①", "catch つかまえる", "×", "意味が合わない", ""), ("②", "forget 忘れる", "×", "逆", "大切な教訓を忘れてと言うのはおかしい"),
     ("③", "lose なくす", "×", "逆", ""), ("④", "remember 覚えている", "○", "○", "important lesson ＋ Always")], head=("", "選択肢の意味", "", "理由")) +
 miss("forget と remember は反対の意味。大切なもの（important）とどちらが合うか考える。"))

q7 = qcard(7, "問7", "", "本文と合わない英文",
 prob("本文の内容と<u>一致しないもの</u>。" + chl("① Kate was famous for being kind.", "② Kate didn't help the man because he looked poor.", "③ Kate received a big bag filled with gold coins.", "④ The poor man who lost his wallet and coat was actually a rich man.")) +
 askline("4つのうち<b>本文と合わない</b>ものを1つ選ぶ（合うものを3つ消す）。") +
 link(7, [("Kate didn't help the man", "ケイトは男を助けなかった", "She invited him into her shop. She gave him warm food and a coat", "店に招き入れ、温かい食べ物とコートをあげた", "⇔")], cap="問題の言葉 と 本文の言葉 をくらべる") +
 ans("②") +
 ox([("①", "ケイトは親切なことで有名だった", "×", "本文と同じ", "She was known for her kindness."),
     ("②", "まずしそうだったので、男を助けなかった", "○", "本文と逆", "食べ物とコートをあげた（助けた）"),
     ("③", "金貨でいっぱいの大きなふくろを受け取った", "×", "本文と同じ", "gave Kate a large bag full of gold coins"),
     ("④", "さいふとコートをなくした男は実は金持ちだった", "×", "本文と同じ", "he was actually a rich man who had lost his coat and wallet")], head=("", "選択肢の意味", "答え", "本文と合う？ ／ 本文のどこ")) +
 miss("「一致しないもの」を選ぶ問題。① の famous は本文では known（知られている）に言いかえられている。"))

D4 = dict(n=4, title="長文読解（物語：親切な店主ケイト）", pt="", head=ASK + W + INTROL + P, qs=[q1, q2, q3, q4, q5, q6, q7])
