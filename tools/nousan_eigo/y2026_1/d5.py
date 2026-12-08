# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "下線部㋐ these problems に<b>入らないもの</b>", "第1段落の犬の行動5つ"),
    (2, "下線部㋑の並べかえ（3番目と5番目）", "日本文「犬は集団で生活する社交的な動物である」"),
    (3, "（㋒）家族を～できないと感じる", "1つ前の文 try to ～ them"),
    (4, "（㋓）えさ・さわる・しかるを「いつ」決めるか", "次の文 control your time"),
    (5, "下線部㋔ it が指すもの", "同じ文の前半の主語"),
    (6, "（㋕）not A （　） B", "not とセットになる語"),
    (7, "本文と合う英文", "第4段落 The best way …"),
])

W = words([
    ("be left alone", "レフト アロウン", "ひとりで残される"), ("bark", "バーク", "ほえる"), ("destroy", "ディストロイ", "こわす"),
    ("skip", "スキップ", "（食事を）ぬく"), ("overeat", "オウヴァイート", "食べすぎる"), ("solve", "ソルヴ", "解決する"),
    ("leader", "リーダァ", "リーダー"), ("owner", "オウナァ", "飼い主"), ("social", "ソウシャル", "社会的な・集団で暮らす"),
    ("role", "ロウル", "役割"), ("follower", "フォロウアァ", "従う者"), ("manners", "マナァズ", "行儀"),
    ("protect", "プロテクト", "守る"), ("stressed", "ストレスト", "ストレスを感じた"), ("train", "トレイン", "しつける・訓練する"),
    ("ignore", "イグノア", "無視する"), ("punish", "パニッシュ", "罰する"), ("control", "コントロウル", "思いどおりにする"),
])

P = passage("本文（犬のしつけ ― だれがリーダーか）",
 para("第1段落：ひとりで残された犬の問題") +
 sl("Dogs can feel sad and uneasy / when they are left alone at home.", "犬は悲しく不安になることがある / 家にひとりで残されると。") +
 sl("They might [[1:bark a lot or make sad sounds]] / in such cases.", "たくさんほえたり悲しげな声を出したりする / そういうときに。") +
 sl("They can even [[1:destroy things]] / like sofas, tables, walls, carpets or doors.", "物をこわすことさえある / ソファ・テーブル・かべ・じゅうたん・ドアなどの。") +
 sl("They can also [[1:skip their meals or overeat.]]", "食事をぬいたり食べすぎたりもする。") +
 sl("Sometimes, / they [[1:pee on the sofas or chairs.]]", "ときには / ソファやいすにおしっこをする。") +
 para("第2段落：だれがリーダーかを教える") +
 sl("But [[1:<u>these problems</u>]] can be solved.", "でも、これらの問題は解決できる。") +
 sl("When a dog thinks / that it is the leader of its family, / it might act in a bad way / towards its human family.", "犬が思うと / 自分が家族のリーダーだと / ひどいふるまいをすることがある / 人間の家族に対して。") +
 sl("So, / owners have to teach their dogs / who the leader is.", "だから / 飼い主は犬に教えなければならない / だれがリーダーかを。") +
 sl("[[2:( are ／ dogs ／ groups ／ live ／ in ／ social animals ／ that ),]] / and they need to clearly understand / who the leader is.", "犬は集団で生活する社交的な動物で、 / はっきり理解する必要がある / だれがリーダーかを。") +
 sl("If dogs understand this very well, / they take their roles seriously.", "犬がこれをよく理解すれば / 自分の役割をしっかり受け止める。") +
 sl("When dogs are followers, / they listen carefully to their leaders / and their manners are good.", "犬が従う側なら / リーダーの言うことをよく聞き / 行儀もよい。") +
 para("第3段落：リーダーだと思う犬はストレスを感じる") +
 sl("When dogs feel / that they are the leaders of their human families, / [[3:they try to protect them.]]", "犬が感じると / 自分が人間の家族のリーダーだと / 家族を守ろうとする。") +
 sl("So, / when their families go out / and the dogs are left alone at home, / the dogs feel stressed / because they feel / [[3:they cannot ( ㋒ ) their families.]]",
    "だから / 家族が出かけて / 犬が家にひとり残されると / 犬はストレスを感じる / なぜなら感じるからだ / 家族を（㋒）できないと。") +
 sl("When dogs feel uneasy, / they sometimes bark a lot / or destroy things in their homes.", "犬は不安になると / ときどきたくさんほえたり / 家の物をこわしたりする。") +
 para("第4段落：しつけのしかた") +
 sl("[[7:The best way to solve this problem]] / [[7:is to train the dogs.]]", "この問題を解決するいちばんよい方法は / 犬をしつけることだ。") +
 sl("For example, / if your dog barks too much / or destroys things in your house, / it is important to ignore it.", "たとえば / 犬がほえすぎたり / 家の物をこわしたりしたら / 無視することが大切だ。") +
 sl("You are the leader, / so you can decide / [[4:( ㋓ ) you give food to your dog,]] / touch your dog, / or punish your dog.", "あなたがリーダーなので / 決めてよい / （㋓）犬にえさをあげるか / 犬にさわるか / 犬をしかるかを。") +
 sl("[[4:Your dog should not control your time.]]", "犬があなたの時間を決めてはいけない。") +
 sl("[[5:Your dog should not make the rules,]] / and [[5:<u>it</u>]] should learn this quickly.", "犬がルールを作ってはいけない / そしてそれ（犬）はこのことをすぐに学ぶべきだ。") +
 sl("When you come home, / you often feel / that you want to touch your dog right away.", "家に帰ると / よく感じる / すぐに犬にさわりたいと。") +
 sl("But, / it is better to wait a few minutes / before you touch it.", "でも / 数分待つほうがよい / 犬にさわる前に。") +
 sl("By doing so, / your dog can understand / [[6:that it is not the leader of your house ( ㋕ ) your follower.]]", "そうすることで / 犬は理解できる / 自分は家のリーダー<b>ではなく</b>、あなたに従う者だ（㋕）と。") +
 para("第5段落：強いリーダーなら犬を幸せにできる") +
 sl("You may feel unhappy / when you ignore your pet.", "いやな気持ちになるかもしれない / ペットを無視すると。") +
 sl("However, in the end, / if you are a strong leader of your dog, / you can make your dog happy.", "でも最後には / あなたが犬の強いリーダーなら / 犬を幸せにできる。") +
 sl("You can play with and hug your dog / as much as you want / if you are a strong leader.", "犬と遊んだりだきしめたりできる / 好きなだけ / 強いリーダーなら。") +
 note("〔注〕uneasy 不安な／bark ほえる／pee おしっこをする／seriously 真剣に／ignore 無視する／punish 罰する"))

q1 = qcard(1, "問1", "", "these problems に入らないもの",
 prob("下線部㋐の内容として<u>適当でないもの</u>。<br>① 犬が悲しそうに吠えること　② 壁紙やソファの生地をはがして食べてしまうこと<br>③ 餌を食べなかったり食べ過ぎたりすること　④ 不適切な場所に排泄をしてしまうこと") +
 askline("these problems（これらの問題）＝ 第1段落の犬の行動。その中に<b>ないもの</b>をさがす（適当でないもの）。") +
 link(1, [("these problems", "これらの問題", "bark ／ destroy things ／ skip their meals or overeat ／ pee", "ほえる／物をこわす／食事をぬく・食べすぎる／おしっこ")]) +
 bub("②の「こわす」は本文にあるが、「<b>はがして食べてしまう</b>」はどこにも書いていない。") +
 ans("②") +
 ox([("①", "悲しそうに吠える", "×", "本文にある", "bark a lot or make sad sounds"),
     ("②", "壁紙・ソファをはがして食べる", "○", "本文にない", "destroy things（こわす）だけ。食べるとは書いていない"),
     ("③", "食べない・食べすぎる", "×", "本文にある", "skip their meals or overeat"),
     ("④", "不適切な場所に排泄", "×", "本文にある", "pee on the sofas or chairs")], head=("", "選択肢", "答え", "本文にある？ ／ 本文のどこ")) +
 miss("「適当でないもの」を選ぶ問題。本文に<b>ある</b>ものを消していき、残ったものが答え。"))

q2 = qcard(2, "問2", "", "並べかえ（3番目と5番目）",
 prob("下線部㋑の（　）内の語（句）を日本語に合うように並べかえるとき、3番目と5番目に来るもの。文頭の語も小文字。<br>「犬は集団で生活する社交的な動物である」<br>" + en("( 1 are　2 dogs　3 groups　4 live　5 in　6 social animals　7 that )") + ch("① 1－5", "② 2－1", "③ 6－4", "④ 6－5")) +
 askline("「犬は社交的な動物である」の骨組みに、「集団で生活する」を that でつなぐ。") +
 steps([("骨組み「犬は社交的な動物である」", chunks([("Dogs", "2 犬は", 1), ("are", "1 である", 1), ("social animals", "6 社交的な動物", 1)])),
        ("「集団で生活する」は動物の説明 → that ＋ 動詞で後ろからつなぐ。", chunks([("that", "7", 3), ("live", "4 生活する", 2), ("in", "5", 2), ("groups", "3 集団で", 2)])),
        ("全部並べてから数える：Dogs(1) are(2) {{social animals}}(3) that(4) {{live}}(5) in(6) groups(7)", None)]) +
 ans("③　6－4", "Dogs are social animals that live in groups") +
 miss("social animals は2語でも<b>1つ</b>と数える（語群の番号で1つ）。"))

q3 = qcard(3, "問3", "", "（㋒）家族を何できないか",
 prob("本文中の（㋒）に入る最も適当なもの。" + ch("① fight", "② grow", "③ leave", "④ protect")) +
 askline("家族が出かけてひとりになると、犬は家族を「（㋒）できない」と感じてストレスを感じる。") +
 link(3, [("they cannot ( ㋒ ) their families", "家族を（㋒）できない", "they try to protect them", "家族を守ろうとする（1つ前の文）")]) +
 bub("守ろうとしている → 家族がいないと<b>守れない</b> → ストレス。同じ段落の1つ前の文に答えがある。") +
 ans("④　protect") +
 ox([("①", "fight 戦う", "×", "話に合わない", "家族と戦う話ではない"), ("②", "grow 育てる", "×", "話に合わない", ""),
     ("③", "leave 置いていく", "×", "逆", "置いていかれるのは犬のほう"), ("④", "protect 守る", "○", "○", "try to protect them")]) +
 miss("③ leave は本文の left（leave の過去分詞）につられやすい。left alone は犬が「残される」こと。"))

q4 = qcard(4, "問4", "", "（㋓）「いつ」を決める",
 prob("本文中の（㋓）に入る最も適当なもの。" + ch("① what", "② when", "③ where", "④ why")) +
 askline("あなたは、（㋓）えさをあげる・さわる・しかるかを決めてよい。")+
 link(4, [("decide ( ㋓ ) you give food …", "（㋓）えさをあげるかを決める", "Your dog should not control your time.", "犬があなたの<b>時間</b>を決めてはいけない")]) +
 bub("次の文が <b>time（時間）</b>の話 → 決めるのは「<b>いつ</b>」。家に帰って「数分待ってから」さわるのも時間の話。") +
 ans("②　when") +
 ox([("①", "what 何を", "×", "形が合わない", "後ろに give food と「何を」がもうある"), ("②", "when いつ", "○", "○", "control your time（時間）"),
     ("③", "where どこで", "×", "話に合わない", "場所の話はない"), ("④", "why なぜ", "×", "話に合わない", "理由を決めるのではない")]) +
 miss("空所の後ろだけで決めにくいときは、<b>次の文</b>を読む。"))

q5 = qcard(5, "問5", "", "it が指すもの",
 prob("下線部㋔が指す内容。" + ch("① food", "② the rule", "③ your dog", "④ your time")) +
 askline("「<b>それ</b>はこのことをすぐに学ぶべきだ」の「それ」＝ 学ぶのはだれか。") +
 link(5, [("it should learn this quickly", "それはこのことを学ぶべき", "Your dog should not make the rules", "犬がルールを作ってはいけない")], cap="同じ文の前半の主語を見る") +
 bub("this（このこと）＝「犬がルールを作ってはいけない」こと。それを<b>学ぶ</b>のは<b>犬</b>。") +
 ans("③　your dog") +
 ox([("①", "food えさ", "×", "意味が合わない", "えさは学ばない"), ("②", "the rule ルール", "×", "意味が合わない", "ルールが学ぶのではない（しかも本文は rules）"),
     ("③", "your dog あなたの犬", "○", "○", "Your dog should not make the rules, and it …"), ("④", "your time あなたの時間", "×", "意味が合わない", "時間は学ばない")]) +
 miss("it のすぐ前の the rules を選ばない。it に入れて「～が学ぶべきだ」と読んで意味が通るか確かめる。"))

q6 = qcard(6, "問6", "", "not A but B（AではなくB）",
 prob("本文中の（㋕）に入る最も適当なもの。" + ch("① and", "② but", "③ for", "④ so")) +
 askline("「リーダー<b>ではなく</b>、あなたに従う者だ」をつなぐ語。") +
 link(6, [("it is not the leader … ( ㋕ ) your follower", "リーダーではなく（㋕）従う者", "not A but B", "AではなくB", "→", "問題の言葉", "使う形")]) +
 bub("前に <b>not</b> がある → not A <b>but</b> B（AではなくB）のセット。") +
 ans("②　but") +
 ox([("①", "and そして", "×", "形が合わない", "not A and B では「AでなくBでもない」に近くなる"), ("②", "but （not A but B）", "○", "○", "AではなくB"),
     ("③", "for ～のために", "×", "形が合わない", ""), ("④", "so だから", "×", "形が合わない", "理由→結果の話ではない")]) +
 miss("not を見たら、後ろに but がないかさがすくせをつける。"))

q7 = qcard(7, "問7", "", "本文と合う英文",
 prob("本文の内容と一致する最も適当なもの。" + chl("① Dogs are always the leaders of their human families.", "② If dogs like their owners, their manners will be bad.",
      "③ By training their dogs, owners can stop their dogs' bad manners.", "④ To train your dog, you should hug them as soon as you come home.")) +
 askline("選択肢のキーワード（always leaders ／ manners ／ training ／ hug）を本文でさがす。") +
 link(7, [("By training their dogs, owners can stop their dogs' bad manners.", "しつけで行儀の悪さを止められる", "The best way to solve this problem is to train the dogs.", "この問題を解決するいちばんの方法は犬をしつけること")]) +
 ans("③") +
 ox([("①", "犬はいつも家族のリーダーだ", "×", "本文にない", "リーダーだと<b>思う</b>ことがあるだけ。飼い主がリーダー"),
     ("②", "犬が飼い主を好きだと、行儀が悪くなる", "×", "本文と逆", "行儀が悪いのは自分がリーダーだと思うとき"),
     ("③", "しつけることで、飼い主は犬の悪い行儀を止められる", "○", "○", "The best way to solve this problem is to train the dogs."),
     ("④", "しつけには、帰ったらすぐだきしめるべきだ", "×", "本文と逆", "it is better to wait a few minutes（数分待つ）")]) +
 miss("④の hug は第5段落にも出るが、それは「強いリーダーになったあと」の話。帰ってすぐではない。"))

D5 = dict(n=5, title="長文読解（説明文：犬のしつけ）", pt="", head=ASK + W + P, qs=[q1, q2, q3, q4, q5, q6, q7])
