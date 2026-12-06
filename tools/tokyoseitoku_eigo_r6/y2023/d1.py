# -*- coding: utf-8 -*-
from common import *

ASK1 = asklist([
    (1, "Can you help me（ ① ）some school homework?", "help ＋ 人 ＋ ？ ＋ こと"),
    (2, "ケイコがユイに助けを求めていること", "お願いの Can you ～? の文"),
    (3, "ケイコが毎日携帯電話を使う時間", "主語が I（ケイコ）の時間の文"),
    (4, "イギリスの学校と日本の学校の違い", "ユイの返信 In England のあと"),
    (5, "Are you still getting into（ ② ）…?", "すぐあとの文で、よいことか悪いことか"),
    (6, "イギリスの生徒が授業でよく使うもの", "in class（授業で）"),
    (7, "My homestay parents（ ③ ）strict …, but …", "but の前後は反対"),
    (8, "ユイが携帯電話をあまり使わない理由", "use my phone less の前の That"),
])

W1 = words([
    ("debate", "ディベイト", "討論"), ("homestay", "ホウムステイ", "ホームステイ"), ("research", "リサーチ", "調べる"),
    ("teenager", "ティーンエイジャア", "10代の若者"), ("social media", "ソウシャル ミーディア", "SNS"), ("strict", "ストリクト", "厳しい"),
    ("cell phone", "セル フォウン", "携帯電話"), ("app(lication)", "アップ", "アプリ"), ("turn off", "ターン オーフ", "（電源を）切る"),
    ("get into trouble", "トラブル", "面倒なことになる"), ("allow", "アラウ", "許可する"), ("in class", "イン クラス", "授業で"),
    ("on the other hand", "アン ジ アザ ハンド", "その一方で"), ("cram school", "クラム スクール", "塾"), ("be careful", "ケアフル", "気をつける"),
    ("improve", "インプルーヴ", "上達させる"), ("less", "レス", "より少なく"), ("can't wait to ～", "キャント ウェイト", "～が待ちきれない"),
])

def k(n, en_, ja):
    return sl(en_, ja, spk=f"ケイコ{n}")
def y(n, en_, ja):
    return sl(en_, ja, spk=f"ユイ{n}")

P1 = passage("本文（ケイコとイギリスにいるユイのメッセージ）",
 sl("Your teacher asked you / to think about information / for a debate class next week.", "先生があなたに頼みました / 情報について考えるように / 来週の討論の授業のための。") +
 sl("You sent a message / to a Japanese friend / who is on a homestay in the U.K.", "あなたはメッセージを送りました / 日本人の友達に / イギリスでホームステイ中の。") +
 para("ケイコのメッセージ（14:56）") +
 k("❶", "Hey, Yui. / How is school and homestay in England?", "ねえ、ユイ。 / イギリスの学校とホームステイはどう？") +
 sl("I love hearing your stories / about your life there.", "あなたの話を聞くのが大好き / そっちの生活についての。") +
 k("❷", "[[2:Can you help me ( ① ) some school homework?]]", "学校の宿題を手伝ってくれない？") +
 sl("I have to research / about teenagers and social media.", "調べなければいけないの / 10代とSNSについて。") +
 sl("I read online / that 70 % of high school students in Japan / use cell phones for 250 minutes a day.", "ネットで読んだ / 日本の高校生の70％が / 1日250分携帯を使っているって。") +
 sl("My parents are strict, / [[3:and I can only use it for two hours every day.]]", "私の親は厳しくて、 / 毎日2時間しか使えないの。") +
 sl("I was surprised / that some students use cell phones / for more than four hours a day.", "おどろいた / 携帯を使う生徒もいることに / 1日4時間以上も。") +
 sl("I also checked / how Japanese children use their cell phones.", "それに調べた / 日本の子どもが携帯をどう使っているか。") +
 sl("Most students use / messaging apps, games and video apps.", "ほとんどの生徒が使っている / メッセージアプリ、ゲーム、動画アプリを。") +
 sl("At school now, / we use study support applications.", "今、学校では / 勉強サポートのアプリを使っている。") +
 sl("But my parents make me turn off the other apps / when I study!", "でも親は、ほかのアプリを切らせるの / 私が勉強するときは！") +
 k("❸", "What about in England? / Are your English classmates the same / as Japanese high school students?", "イギリスではどう？ / イギリスのクラスメートは同じ？ / 日本の高校生と。") +
 sl("I have to go now / because I have a lot to do! / I'll call you soon! / Keiko", "もう行かなきゃ / やることがたくさんあるから！ / すぐ電話するね！ / ケイコ") +
 para("ユイの返信（18:56）") +
 y("❶", "Keiko! / [[5:Are you still getting into ( ② ) using your cell phone?]]", "ケイコ！ / まだ携帯を使って（②）になっているの？") +
 sl("[[5:I told you to study more and message less!]]", "もっと勉強して、メッセージは減らしてって言ったでしょ！") +
 sl("High school life is great here. / I want to stay for longer than six months.", "こっちの高校生活はすばらしいよ。 / 6か月より長くいたいな。") +
 y("❷", "I like your homework. / It's interesting to think about that.", "その宿題いいね。 / それについて考えるのはおもしろい。") +
 sl("In England, / [[4:many schools allow cell phones]] / [[4:but not in class time.]]", "イギリスでは、 / 多くの学校が携帯を許可している / でも授業時間はだめ。") +
 sl("[[6:We often use tablets and computers in class,]] / and our teachers say / we don't need cell phones.", "授業ではよくタブレットとコンピューターを使う、 / それに先生たちは言う / 携帯はいらないって。") +
 sl("On the other hand, / my homestay brother loves his cell phone.", "その一方で、 / ホームステイ先の兄弟は携帯が大好き。") +
 sl("English students are like Japanese students!", "イギリスの生徒も日本の生徒と同じだね！") +
 sl("Most students use cell phones / for about three hours a day, / but they also play games and watch TV.", "ほとんどの生徒は携帯を使う / 1日約3時間、 / でもゲームをしたりテレビを見たりもする。") +
 sl("[[4:School days are shorter here,]] / [[4:and there is no cram school.]]", "こっちは学校の時間が短くて、 / 塾もない。") +
 sl("[[7:My homestay parents ( ③ ) strict about cell phones,]] / [[7:but I try to be careful.]]", "ホームステイ先の両親は携帯に厳しく（③）、 / でも私は気をつけるようにしている。") +
 sl("[[8:I talk to them every day]] / [[8:because I want to improve my English.]]", "毎日2人と話す / 英語を上達させたいから。") +
 sl("[[8:That has helped me to use my phone less.]]", "そのことが、携帯を使うのを減らすのに役立っているの。") +
 sl("Can't wait to speak to you!! / Yui", "話すのが待ちきれない！！ / ユイ") +
 note("〔注〕debate 討論／strict 厳格な／messaging apps メッセージ用アプリ／allow 許可する／on the other hand その一方で／cram school 塾／improve 上達させる"),
 how="英文はスラッシュ（／）で区切り、下に訳。❶❷…は段落の番号。色のついたところが答えの根拠（問の色と同じ）。")

def Q(n, ttl, jq, chs, body):
    return qcard(n, f"({n})", "", ttl, prob(jq + "次のア～エの中から1つ選び、記号で答えなさい。<br>" + en(chs)) + body)

q1 = Q(1, "help ＋ 人 ＋ with ＋ こと（人の～を手伝う）", "文中の（ ① ）に入る単語を", "Can you help me ( ① ) some school homework?<br>ア by　イ for　ウ to　エ with",
 askline("help me（私を手伝う）と some school homework（学校の宿題）をつなぐ語。") +
 steps([("空所の前後を見る。", chunks([("Can you help", "手伝ってくれない？", 0), ("me", "私を", 3), ("( ① )", "？", 4), ("some school homework", "学校の宿題", 2)])),
        "「人」と「手伝う内容」をつなぐ決まった形 ＝ <b>help ＋ 人 ＋ with ＋ こと</b>（人の～を手伝う）。"]) +
 ans("エ　with") +
 ox([("ア", "by", "×", "形が合わない", ""), ("イ", "for　～のために", "×", "形が合わない", "「宿題のために」と考えやすいが、help のあとは with"),
     ("ウ", "to", "×", "形が合わない", ""), ("エ", "with", "○", "○", "help ＋ 人 ＋ with ～")], head=("", "選択肢の意味", "", "理由")) +
 miss("help のあとは with とセットで覚える。Can you ～? ＝「～してくれない？」（お願い）。"))

q2 = Q(2, "お願いの文 Can you ～? を探す", "ケイコがユイに助けを求めていることは何ですか。",
 "ア a report　イ English vocabulary　ウ some homework　エ her cell phone",
 askline("ケイコが<b>助けてほしい</b>こと。お願いの言い方 <b>Can you help me ～?</b> の文。") +
 link(2, [("some homework", "宿題", "❷ Can you help me ( ① ) some school homework?", "学校の宿題を手伝ってくれない？")]) +
 ans("ウ") +
 ox([("ア", "レポート", "×", "ない", "report は出てこない"),
     ("イ", "英単語", "×", "ない", "本文にない"),
     ("ウ", "宿題", "○", "○", "❷ some school homework"),
     ("エ", "彼女の携帯電話", "×", "ちがう", "携帯は宿題のテーマに出てくるだけ")]) +
 miss("homework（宿題）は数えない名詞。homeworks にしない。"))

q3 = Q(3, "主語が I（ケイコ）の時間を選ぶ", "ケイコは毎日どのくらいの時間、携帯電話を使っていますか。",
 "ア 1日に250分　イ 1日に2時間　ウ 1日に4時間以上　エ 日によって異なる",
 askline("<b>ケイコの</b>使う時間。本文には時間の数字が3つあるので、<b>だれの</b>時間かを区別する。") +
 tbl(("本文", "だれのこと", "時間"), [("70 % of high school students … for 250 minutes a day", "日本の高校生の70％", "250分"),
     (">I can only use it for two hours every day", "ケイコ（I）", "2時間"),
     ("some students use cell phones for more than four hours a day", "一部の生徒", "4時間以上")]) +
 bub("I can <b>only</b> use it for two hours ＝ 私は2時間<b>しか</b>使えない。it ＝ cell phone。") +
 ans("イ") +
 ox([("ア", "1日に250分", "×", "人", "日本の高校生の70％の数字"),
     ("イ", "1日に2時間", "○", "○", "❷ I can only use it for two hours every day"),
     ("ウ", "1日に4時間以上", "×", "人", "一部の生徒（some students）の数字"),
     ("エ", "日によって異なる", "×", "ちがう", "every day（毎日）2時間")]) +
 miss("最初に出てくる250分を選ばない。それはケイコではなく「日本の高校生の70％」。"))

q4 = Q(4, "イギリスの学校の文を集めて、1つずつくらべる", "イギリスの学校と日本の学校の違いについて正しいものを",
 "ア イギリスの生徒は日本の生徒より携帯電話を長時間使います。<br>イ イギリスの学校では、授業中に携帯電話を使用することは許可されていません。<br>ウ イギリスの生徒は放課後、塾に通うので、携帯電話は使いません。<br>エ 学校に滞在する時間の長さは、イギリスと日本でほぼ同じです。",
 askline("イギリスの学校について<b>正しい</b>もの。ユイの返信❷の In England のあとを読む。") +
 link(4, [("授業中に携帯電話を使用することは許可されていない", "", "many schools allow cell phones but not in class time", "多くの学校は携帯を許可している、でも授業時間はだめ")]) +
 bub("allow ＝ 許可する。A <b>but not</b> B ＝「Aはよいが、Bはだめ」。") +
 ans("イ") +
 ox([("ア", "イギリスの生徒は日本の生徒より携帯を長く使う", "×", "逆", "日本は250分、イギリスは約3時間（180分）"),
     ("イ", "イギリスでは授業中に携帯を使えない", "○", "○", "but not in class time"),
     ("ウ", "放課後、塾に通うので携帯を使わない", "×", "逆", "there is no cram school（塾はない）"),
     ("エ", "学校にいる時間は同じくらい", "×", "逆", "School days are shorter here（こちらのほうが短い）")]))

q5 = Q(5, "get into trouble（面倒なことになる）", "文中の（ ② ）に入る単語を", "Are you still getting into ( ② ) using your cell phone?<br>ア fun　イ peace　ウ success　エ trouble",
 askline("（ ② ）が<b>よいこと</b>か<b>悪いこと</b>か。すぐあとの文で決める。") +
 steps([("すぐあとの文を読む。", chunks([("I told you", "言ったでしょ", 0), ("to study more", "もっと勉強して", 1), ("and message less!", "メッセージは減らして", 4)])),
        "ユイはケイコに<b>注意</b>している → 携帯で<b>悪いこと</b>になっている。",
        "決まった形 <b>get into trouble</b> ＝ 面倒なことになる・困ったことになる。"]) +
 ans("エ　trouble") +
 ox([("ア", "fun　楽しみ", "×", "逆", "よいこと"), ("イ", "peace　平和", "×", "逆", "よいこと"),
     ("ウ", "success　成功", "×", "逆", "よいこと"), ("エ", "trouble　面倒なこと", "○", "○", "get into trouble")], head=("", "選択肢の意味", "", "理由")))

q6 = Q(6, "in class（授業で）を探す", "イギリスの生徒が授業でよく使うものは何ですか。その組み合わせを",
 "ア tablets and cell phones　イ cell phones and computers<br>ウ computers and tablets　エ tablets and TVs",
 askline("<b>授業で</b>よく使うもの。「授業で」＝ <b>in class</b>。") +
 link(6, [("computers and tablets", "コンピューターとタブレット", "We often use tablets and computers in class", "授業ではよくタブレットとコンピューターを使う")]) +
 bub("順番は逆だが、同じ組み合わせ。携帯は「いらない」（we don't need cell phones）。") +
 ans("ウ") +
 ox([("ア", "タブレットと携帯電話", "×", "一部", "携帯は授業ではいらない"),
     ("イ", "携帯電話とコンピューター", "×", "一部", "携帯は授業ではいらない"),
     ("ウ", "コンピューターとタブレット", "○", "○", "tablets and computers in class"),
     ("エ", "タブレットとテレビ", "×", "一部", "TV は放課後の話")]))

q7 = Q(7, "but の前後は反対の内容", "文中の（ ③ ）に入る単語を", "My homestay parents ( ③ ) strict about cell phones, but I try to be careful.<br>ア weren't　イ aren't　ウ are　エ were",
 askline("ホームステイ先の両親は携帯に厳しい<b>のか、厳しくないのか</b>。いつの話か。") +
 steps([("but の前後をくらべる。", chunks([("My homestay parents ( ③ ) strict", "両親は厳しく？", 4), ("but", "でも", 0), ("I try to be careful", "私は気をつけている", 1)])),
        "but の前後は<b>反対</b>の内容。「でも<b>私は</b>気をつけている」→ 両親は厳しく<b>ない</b>。",
        "I try（現在形）なので今の話 → 現在の否定 <b>aren't</b>。"]) +
 ans("イ　aren't") +
 ox([("ア", "weren't　厳しくなかった", "×", "時", "今の話（I try）"), ("イ", "aren't　厳しくない", "○", "○", "but の反対 ＋ 現在"),
     ("ウ", "are　厳しい", "×", "逆", "but でつながらない"), ("エ", "were　厳しかった", "×", "逆", "")], head=("", "選択肢の意味", "", "理由")) +
 miss("ケイコの親が strict（厳しい）なので are を選ばない。ここはユイのホームステイ先の親の話。"))

q8 = Q(8, "That（そのこと）が何をさすか", "イギリス滞在中に、ユイが携帯電話をあまり使わない理由は何ですか。",
 "ア Her homestay brother loves his cell phone.<br>イ Her parents are strict about cell phones.<br>ウ She wants to stay in the U.K. for longer than six months.<br>エ She thinks it is important to talk to her homestay parents.",
 askline("携帯を<b>あまり使わない</b>理由。「携帯を使うのが少ない」＝ <b>use my phone less</b>。") +
 steps([("use my phone less の文を見つける。", chunks([("That", "そのことが", 4), ("has helped me", "私の役に立った", 0), ("to use my phone less", "携帯を使うのを減らすのに", 2)])),
        ("That が何をさすか、直前の文を見る。", chunks([("I talk to them every day", "毎日ホストの両親と話す", 4), ("because I want to improve my English", "英語を上達させたいから", 0)]))]) +
 link(8, [("it is important to talk to her homestay parents", "ホストの両親と話すことが大切", "I talk to them every day … That has helped me to use my phone less.", "毎日2人と話す…そのことが携帯を減らすのに役立った")]) +
 ans("エ") +
 ox([("ア", "ホームステイ先の兄弟が携帯が大好き", "×", "人", "兄弟の話で、理由ではない"),
     ("イ", "両親が携帯に厳しい", "×", "逆", "③ aren't（厳しくない）"),
     ("ウ", "6か月より長くいたい", "×", "ちがう", "理由ではない"),
     ("エ", "ホストの両親と話すのが大切だと思っている", "○", "○", "That ＝ 毎日2人と話すこと")]))

D1 = dict(n=1, title="メッセージ（ケイコとイギリスにいるユイ）", pt="", head=ASK1 + W1 + P1, qs=[q1, q2, q3, q4, q5, q6, q7, q8])
