# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "（㋐）がんばっても何も～ない", "前の文 a free lunch（ただの昼食）"),
    (2, "下線部㋑の並べかえ（3番目と5番目）", "日本文「それは古い上着を着ている若い男の人だった」"),
    (3, "下線部㋒ パン屋がとてもおこった理由", "直前の文 smelled the fresh bread"),
    (4, "（㋓）I've decided（　）to do", "疑問詞 ＋ to ～"),
    (5, "（㋔）お金を～においを取った", "前の段落 didn't pay"),
    (6, "（㋕）お金の～でにおいの代金をはらう", "直前 clinked（ちりんと鳴った）"),
    (7, "本文と合う英文", "第3段落の最初の文"),
])

W = words([
    ("baker", "ベイカァ", "パン屋"), ("smell", "スメル", "におい・においをかぐ"), ("stomach", "スタマック", "胃"),
    ("free", "フリー", "ただの・無料の"), ("hard work", "ハード ワーク", "努力・重労働"), ("say to oneself", "セイ", "心の中で思う"),
    ("look in", "ルック イン", "中をのぞく"), ("shout", "シャウト", "さけぶ"), ("steal", "スティール", "ぬすむ（stole／stolen）"),
    ("in great surprise", "サプライズ", "とてもおどろいて"), ("police", "ポリース", "警察"), ("judge", "ジャッジ", "判事・さいばん官"),
    ("thief", "スィーフ", "どろぼう"), ("coin", "コイン", "硬貨"), ("belong to ～", "ビロング", "～のものである"),
    ("hold out", "ホウルド アウト", "さし出す"), ("at once", "アット ワンス", "すぐに"), ("shake", "シェイク", "ふる（shook）"),
])

P = passage("本文（パンのにおいの代金）",
 para("第1段落：においだけかぐ人がいやなパン屋") +
 sl("There was once a baker / who had a shop / in a small town in America.", "むかしパン屋がいた / 店を持つ / アメリカの小さな町に。") +
 sl("When people walked down the street, / they smelled the baker's wonderful bread, / and they walked right into his shop.", "人々が通りを歩くと / パン屋のすばらしいパンのにおいがして / まっすぐ店に入っていった。") +
 sl("But not everyone came inside.", "しかし全員が中に入ったわけではない。") +
 sl("[[3:Some people just stood outside the shop, / smelling, / and looking in through the windows.]]", "店の外に立っているだけの人もいた / においをかぎ / 窓から中をのぞいて。") +
 sl("[[3:The baker didn't like this.]]", "パン屋はこれが気に入らなかった。") +
 sl("\"Their stomachs are full / of the smell of my bread.", "「彼らの胃はいっぱいだ / 私のパンのにおいで。") +
 sl("[[1:I'm giving them a free lunch!]]", "私は彼らにただで昼食をあげている！") +
 sl("[[1:And I ( ㋐ ) nothing / for my hard work,\"]] / he said to himself.", "そして私は何も（㋐）ない / 自分の努力に対して」と / 彼は心の中で思った。") +
 para("第2段落：においをかぐ若者") +
 sl("One winter morning, / the baker was in his shop, / making bread.", "ある冬の朝 / パン屋は店にいた / パンを作りながら。") +
 sl("He saw someone / looking in through the window.", "彼はだれかを見た / 窓から中をのぞいている。") +
 sl("[[2:<u>( a ／ an ／ it ／ old coat ／ was ／ wearing ／ young man ).</u>]]", "それは古い上着を着ている若い男の人だった。") +
 sl("The man just stood there, / closed his eyes, / and [[3:smelled the fresh bread happily.]]", "男はただそこに立ち / 目を閉じて / 焼きたてのパンのにおいを幸せそうにかいだ。") +
 sl("[[3:<u>The baker was very angry.</u>]]", "パン屋はとてもおこった。") +
 sl("He opened the door / and shouted at the man, / \"Pay me for the smells / that you've stolen.\"", "彼はドアを開け / 男にさけんだ / 「においの代金をはらえ / お前がぬすんだ」") +
 sl("\"I've stolen nothing. / I'm only smelling the air,\" / said the young man in great surprise.", "「何もぬすんでいません。 / 空気のにおいをかいでいるだけです」と / 若者はとてもおどろいて言った。") +
 sl("\"It's not free / when it's full of the smells from my shop,\" / said the baker.", "「ただではない / 私の店のにおいでいっぱいなら」と / パン屋は言った。") +
 sl("\"Pay me now, / or I'll call the police.\"", "「今はらえ / さもないと警察を呼ぶぞ」") +
 para("第3段落：判事の家へ") +
 sl("[[5:When the young man didn't pay,]] / [[7:the baker grabbed him]] / [[7:and took him to the judge's house.]]", "若者がはらわなかったので / パン屋は彼をつかみ / 判事の家に連れていった。") +
 sl("He knocked on the door.", "彼はドアをノックした。") +
 sl("After a long time, / the judge opened the door / in his night clothes.", "長い時間のあと / 判事がドアを開けた / ねまき姿で。") +
 sl("\"This man is a thief. / He stole the smells from my shop,\" / said the baker.", "「この男はどろぼうです。 / 私の店からにおいをぬすみました」と / パン屋は言った。") +
 sl("The judge went on listening.", "判事は聞き続けた。") +
 sl("When they finished telling their stories, / the judge said, / \"[[4:I've decided ( ㋓ ) to do.]]", "2人が話し終えると / 判事は言った / 「（㋓）すべきか決めた。") +
 sl("Young man, / do you have any money?\"", "若者よ / お金はあるか？」") +
 sl("The young man put his hand in his pocket / and took out a few coins.", "若者はポケットに手を入れ / 硬貨を数枚取り出した。") +
 sl("\"Give those coins to me,\" / said the judge.", "「その硬貨をわたしなさい」と / 判事は言った。") +
 sl("The young man put them / into the judge's hand.", "若者はそれを置いた / 判事の手の中に。") +
 para("第4段落：判事の決定") +
 sl("\"I've listened carefully / to both of your stories,\" / said the judge.", "「よく聞いた / 2人の話を」と / 判事は言った。") +
 sl("\"It's true / that the smells were coming out of the baker's shop.", "「本当だ / においがパン屋の店から出ていたのは。") +
 sl("And these smells belonged to the baker.", "そしてこのにおいはパン屋のものだった。") +
 sl("And it's also true / that [[5:this young man took those smells / ( ㋔ ) paying for them.]]", "そしてこれも本当だ / この若者がにおいを取ったのは / その代金を（㋔）はらって。") +
 sl("So I say / that the young man has to pay the baker / for the smells that he took.\"", "だから私は言う / 若者はパン屋にはらわなければならない / 取ったにおいの代金を」") +
 sl("The baker smiled / and held out his hand at once / for the money.", "パン屋はほほえみ / すぐに手をさし出した / お金をもらおうと。") +
 sl("But the judge didn't give him the coins.", "しかし判事は硬貨をわたさなかった。") +
 sl("\"Baker, listen carefully,\" / he said.", "「パン屋よ、よく聞きなさい」と / 彼は言った。") +
 sl("[[6:He shook the coins in his hands]] / [[6:and they clinked together.]]", "彼は手の中で硬貨をふり / 硬貨はちりんと鳴った。") +
 sl("[[6:\"That can pay for the smells,\"]] / he said to the baker.", "「それでにおいの代金がはらえる」と / パン屋に言った。") +
 sl("\"Give me the coins, sir,\" / said the baker, / not smiling anymore.", "「硬貨をください、判事」と / パン屋は言った / もうほほえまずに。") +
 sl("\"No,\" said the judge. / \"I've decided / that [[6:the ( ㋕ ) of money]] / is the best way / to pay for the smell of bread.\"", "「だめだ」と判事は言った。 / 「私は決めた / お金の（㋕）が / いちばんよい方法だと / パンのにおいの代金をはらうのに」") +
 sl("The judge gave the coins back / to the poor young man / and told him to go home.", "判事は硬貨を返し / まずしい若者に / 家に帰るように言った。") +
 note("〔注〕grab ～をつかむ／judge 判事／clink ちりんと鳴る"))

q1 = qcard(1, "問1", "", "（㋐）何も得ていない",
 prob("本文中の空欄（㋐）に入る最も適当なもの。" + ch("① bring", "② cook", "③ find", "④ get")) +
 askline("「ただで昼食をあげている！ そしてがんばっても私は何も（㋐）ない」。パン屋の不満。") +
 link(1, [("I ( ㋐ ) nothing for my hard work", "努力に対して何も（㋐）ない", "I'm giving them a free lunch!", "彼らにただで昼食をあげている！")]) +
 bub("あげている（give）のに、お金を<b>もらえない</b>。もらう・手に入れる ＝ <b>get</b>。") +
 ans("④　get") +
 ox([("①", "bring 持ってくる", "×", "意味が合わない", ""), ("②", "cook 料理する", "×", "意味が合わない", "パンは作っている"),
     ("③", "find 見つける", "×", "意味が合わない", ""), ("④", "get 手に入れる", "○", "○", "free lunch（ただ）→ 何も得ていない")], head=("", "選択肢の意味", "", "理由")) +
 miss("for my hard work ＝「がんばりに対して」。代わりに何かを「もらう」話。"))

q2 = qcard(2, "問2", "", "並べかえ 名詞 ＋ ～ing（3番目と5番目）",
 prob("下線部㋑の（　）内の語（句）を日本語に合うように並べかえるとき、3番目と5番目にくるもの。文頭の語も小文字。<br>「それは古い上着を着ている若い男の人だった。」<br>"
      + en("( 1 a　2 an　3 it　4 old coat　5 was　6 wearing　7 young man ).") + ch("① 1－6", "② 1－7", "③ 5－2", "④ 5－3")) +
 askline("骨組み「それは若い男の人だった」に、「古い上着を<b>着ている</b>」を後ろからつける。") +
 steps([("骨組み「それは若い男の人だった」", chunks([("It", "3 それは", 1), ("was", "5 だった", 1), ("a", "1", 1), ("young man", "7 若い男の人", 1)])),
        ("「古い上着を着ている」＝ wearing an old coat。<b>人の後ろ</b>に置く。old は母音で始まるので <b>an</b>。", chunks([("wearing", "6 着ている", 4), ("an", "2", 2), ("old coat", "4 古い上着を", 2)])),
        ("全部並べてから数える：It(1) was(2) {{a}}(3) young man(4) {{wearing}}(5) an(6) old coat(7)", None)]) +
 ans("①　1－6", "It was a young man wearing an old coat.") +
 miss("a と an の使い分け：old（オ）のように母音で始まる語の前は an。a old にならない。"))

q3 = qcard(3, "問3", "", "おこった理由は直前の文",
 prob("下線部㋒の理由。" + chl("① 若い男の人が店の前でパンを盗んだから", "② 若い男の人がパンの匂いをかいでいたから", "③ 街の通行人が警察官を呼ぶと主張したから", "④ 街の通行人の全員がパンを買ってくれるわけではないから")) +
 askline("パン屋が<b>おこった</b>理由。直前の文と、第1段落のパン屋の気持ちを見る。") +
 link(3, [("おこった理由", "なぜ？", "smelled the fresh bread happily ／ The baker didn't like this.", "焼きたてのパンのにおいを幸せそうにかいだ／パン屋はこれ（外でかぐこと）が気に入らなかった")]) +
 ans("②") +
 ox([("①", "パンをぬすんだ", "×", "本文と逆", "ぬすんだのはパンではない（においをかいだだけ）"), ("②", "パンのにおいをかいでいた", "○", "○", "smelled the fresh bread happily"),
     ("③", "通行人が警察を呼ぶと言った", "×", "人がちがう", "警察を呼ぶと言ったのはパン屋"), ("④", "全員がパンを買うわけではない", "×", "一部だけ合う", "第1段落の話。㋒は若者1人を見ておこった")]) +
 miss("パン屋は「においをぬすんだ」と言うが、本当にぬすんだものはない。①の「パンを盗んだ」は×。"))

q4 = qcard(4, "問4", "", "what to do（何をすべきか）",
 prob("本文中の空欄（㋓）に入る最も適当なもの。" + ch("① how", "② what", "③ when", "④ which")) +
 askline("I've decided（㋓）to do. ＝「（㋓）すべきか決めた」。疑問詞 ＋ to ～ の形。") +
 tbl(["形", "意味"], [[">what to do", "何をすべきか"], ["how to do", "どのようにすべきか（ふつう how to ＋ 動詞）"], ["when to do", "いつすべきか"], ["which to do", "どちらをすべきか（ふつう which ＋ 名詞）"]]) +
 bub("do の後ろに「何を」がない → <b>what</b>（何を）が do の目的語になる。判事はこのあと、するべきことを言い始める。") +
 ans("②　what") +
 ox([("①", "how どのように", "×", "形が合わない", "how to do では「何を」がぬける"), ("②", "what 何を", "○", "○", "what to do ＝ 何をすべきか"),
     ("③", "when いつ", "×", "意味が合わない", "時を決めた話ではない"), ("④", "which どちら", "×", "意味が合わない", "2つからえらぶ話ではない")], head=("", "選択肢", "", "理由")) +
 miss("what to do はセットで覚える。I don't know what to do.（どうしたらいいかわからない）"))

q5 = qcard(5, "問5", "", "（㋔）without ～ing（～しないで）",
 prob("本文中の空欄（㋔）に入る最も適当なもの。" + ch("① by", "② through", "③ to", "④ without")) +
 askline("若者はにおいを取った。代金は（㋔）はらって。若者は<b>はらったか</b>。") +
 link(5, [("took those smells ( ㋔ ) paying for them", "代金を（㋔）はらってにおいを取った", "When the young man didn't pay", "若者がはらわなかったので（第3段落）")]) +
 bub("若者は<b>はらっていない</b> → 「はらわずに」＝ <b>without</b> paying。") +
 ans("④　without") +
 ox([("①", "by ～することで", "×", "逆", "「はらうことで取った」になる"), ("②", "through ～を通って", "×", "意味が合わない", ""),
     ("③", "to ～へ", "×", "形が合わない", "to paying とは言わない"), ("④", "without ～しないで", "○", "○", "didn't pay ＝ without paying")], head=("", "選択肢の意味", "", "理由")) +
 miss("without の後ろも by と同じく ～ing の形（前置詞 ＋ ～ing）。"))

q6 = qcard(6, "問6", "", "（㋕）お金の「音」ではらう",
 prob("本文中の空欄（㋕）に入る最も適当なもの。" + ch("① box", "② kind", "③ smell", "④ sound")) +
 askline("判事は硬貨をふって鳴らし、「<b>それ</b>でにおいの代金がはらえる」と言った。「それ」とは。") +
 link(6, [("the ( ㋕ ) of money", "お金の（㋕）", "He shook the coins … they clinked together. \"That can pay for the smells\"", "硬貨をふるとちりんと鳴った。「それでにおいの代金がはらえる」")]) +
 bub("においは形がないので、代金も形がないもの ＝ お金の<b>音</b>ではらう、というおち。") +
 ans("④　sound") +
 ox([("①", "box 箱", "×", "本文にない", ""), ("②", "kind 種類", "×", "意味が合わない", ""),
     ("③", "smell におい", "×", "意味が合わない", "お金のにおいではない"), ("④", "sound 音", "○", "○", "clinked（ちりんと鳴った）")], head=("", "選択肢の意味", "", "理由")) +
 miss("知らない語 clink は〔注〕にある。注の単語も答えのヒントになる。"))

q7 = qcard(7, "問7", "", "本文と合う英文",
 prob("本文の内容と一致するもの。" + chl("① In this town, a lot of people ate the baker's wonderful bread for free.", "② The young man didn't feel happy because he could not smell the baker's bread.",
      "③ The baker felt angry and took the young man to the judge.", "④ The judge thought the young man had to give the baker money for smelling the bread.")) +
 askline("選択肢のキーワード（ate … for free ／ didn't feel happy ／ took … to the judge ／ give money）を本文でさがす。") +
 link(7, [("took the young man to the judge", "若者を判事のところへ連れていった", "the baker grabbed him and took him to the judge's house", "パン屋は彼をつかみ、判事の家に連れていった")]) +
 ans("③") +
 ox([("①", "多くの人がパンをただで食べた", "×", "本文にない", "ただだったのは<b>におい</b>。パンは食べていない"),
     ("②", "においをかげず、幸せではなかった", "×", "本文と逆", "smelled the fresh bread happily"),
     ("③", "パン屋はおこって若者を判事のところへ連れていった", "○", "○", "took him to the judge's house"),
     ("④", "判事は、若者がお金をわたすべきだと考えた", "×", "本文と逆", "判事は硬貨を若者に返した（お金の音ではらう）")]) +
 miss("④は判事が途中で言った言葉に近いが、最後に判事は硬貨を返している。物語は<b>最後まで</b>読んで決める。"))

D4 = dict(n=4, title="長文読解（物語：パンのにおいの代金）", pt="", head=ASK + W + INTROL + P, qs=[q1, q2, q3, q4, q5, q6, q7])
