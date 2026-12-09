# -*- coding: utf-8 -*-
from ts import *

PM = [("ケイコ❷", "宿題を手伝って（①）。10代とSNSを調べる。日本の高校生の70％は1日250分。私は毎日2時間だけ。4時間以上の生徒も"),
      ("ケイコ❸", "イギリスではどう？"),
      ("ユイ❶", "まだ携帯で（②）になってるの？ もっと勉強して、メッセージは減らしてと言ったでしょ"),
      ("ユイ❷前半", "イギリスでは携帯OKの学校が多いが、授業中はだめ。授業はタブレットとコンピューター"),
      ("ユイ❷後半", "生徒は1日約3時間。学校の時間は短く、塾はない。ホストの両親は携帯に厳しく（③）。毎日2人と話す → 携帯が減った")]

HEAD = head(1, "メッセージ（ケイコとイギリスにいるユイ）",
    "日本の<b>ケイコ</b>が、イギリスでホームステイ中の<b>ユイ</b>に、宿題（10代と<b>携帯電話・SNS</b>）を手伝ってとメッセージを送った。ユイはイギリスの学校のようすを返信した。",
    [("(1)", "help me（　）homework", 2), ("(2)", "ケイコが手伝ってほしいこと", 3), ("(3)", "ケイコが携帯を使う時間", 2), ("(4)", "イギリスと日本の学校のちがい", 2),
     ("(5)", "getting into（　）", 2), ("(6)", "イギリスの授業で使うもの", 3), ("(7)", "（　）strict の形", 2), ("(8)", "ユイが携帯をあまり使わない理由", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "") + "<p>(3) は<b>だれの</b>時間か、(4)(6) は<b>イギリス</b>の話かを、地図で確かめる。</p>"))

MON = "次のア～エの中から1つ選び、記号で答えなさい。<br>"

q1 = card(1, 1, "help ＋ 人 ＋ with ＋ こと",
 "文中の（ ① ）に入る単語を" + MON + en("Can you help me ( ① ) some school homework?") + ch("ア by", "イ for", "ウ to", "エ with"),
 "「人」と「手伝う内容」をつなぐ語を入れる。<b>help のセット</b>で決まる。",
 ("help ＋ 人 ＋ with ＋ こと ＝ 人の～を手伝う", tiles([("help", "手伝う", 1), ("me", "人", 2), ("with", "～を", 4, "セット"), ("homework", "こと", 0)])),
 ("（　）の前の help me を見る。", "help のあとの形は決まっている。"),
 [("文を1語ずつ", wg("Can you|^help|me|!( ① )|some school homework?", "～してくれない？|手伝う|私を|？|学校の宿題", "学校の宿題を手伝ってくれない？"))],
 "エ　with", ["「宿題のために」と考えて for にする。→ help のあとは with。"])

q2 = card(1, 2, "ケイコが手伝ってほしいこと",
 "ケイコがユイに助けを求めていることは何ですか。" + MON + en("ア a report　イ English vocabulary　ウ some homework　エ her cell phone"),
 "お願いの文 <b>Can you help me ～?</b>（～を手伝ってくれない？）をさがす。",
 ("お願いの言い方", dt(["英語", "意味"], [["Can you ～?", "～してくれない？"], ["help me with ～", "私の～を手伝う"]])),
 ("ケイコのメッセージ❷の最初の文を読む。", "手伝ってほしいことは、お願いの文にある。"),
 [("❷ を1語ずつ", pmap(PM, 0) + wg("Can you|help me|( ① )|!some school homework?", "～してくれない？|私を手伝う|～を|学校の宿題", "学校の宿題を手伝ってくれない？")),
  ("選択肢を消す", ox([("ア", "レポート", "×", "ない", ""), ("イ", "英単語", "×", "ない", ""), ("ウ", "宿題", "○", "○", "some school homework"), ("エ", "携帯電話", "×", "話", "宿題のテーマに出るだけ")]))],
 "ウ", ["cell phone がたくさん出てくるのでエにする。→ それは宿題の<b>テーマ</b>。手伝ってほしいのは宿題。"])

q3 = card(1, 3, "ケイコが携帯を使う時間",
 "ケイコは毎日どのくらいの時間、携帯電話を使っていますか。" + MON + "ア 1日に250分　イ 1日に2時間　ウ 1日に4時間以上　エ 日によって異なる",
 "時間の数字が3つ出てくる。<b>I（ケイコ）</b>が主語の文を選ぶ。",
 ("only ＝ ～だけ・～しか", "<p>I can only use it for two hours ＝ 2時間<b>しか</b>使えない。</p>"),
 ("時間の数字（250分・2時間・4時間）に全部印をつける。", "それぞれ<b>だれの</b>時間かを分ければ、答えが出る。"),
 [("数字を、だれのことか分ける", pmap(PM, 0) +
   tb(["本文", "だれ", "時間"], [["70 % of high school students …", "日本の高校生の70％", "250分"], ["<b>I</b> can only use it for two hours every day", "<span class='r'>ケイコ</span>", "<span class='r'>2時間</span>"], ["some students use … more than four hours", "一部の生徒", "4時間以上"]], on=[1])),
  ("ケイコの文を1語ずつ", wg("My parents are strict,|and|^I|can only use it|!for two hours|every day.", "親は厳しい|そして|私は|それを～しか使えない|2時間|毎日", "親が厳しくて、毎日2時間しか使えない。"))],
 "イ", ["最初に出てくる250分にする。→ それは日本の高校生の70％。ケイコではない。"])

q4 = card(1, 4, "イギリスと日本の学校のちがい",
 "イギリスの学校と日本の学校の違いについて正しいものを" + MON +
 "ア イギリスの生徒は日本の生徒より携帯電話を長時間使います。<br>イ イギリスの学校では、授業中に携帯電話を使用することは許可されていません。<br>ウ イギリスの生徒は放課後、塾に通うので、携帯電話は使いません。<br>エ イギリスの生徒と日本の生徒は、学校にいる時間は同じくらいです。",
 "ユイの返信の <b>In England（イギリスでは）</b>のあとを読み、選択肢を1つずつくらべる。",
 ("A but not B ＝ Aはよいが、Bはだめ", tiles([("allow cell phones", "携帯はよい", 1), ("but not", "でも～はだめ", 4), ("in class time", "授業時間", 2)])),
 ("ユイの返信❷で In England をさがす。", "イギリスの学校の話はそこから始まる。"),
 [("In England の文", pmap(PM, 3) +
   wg("In England,|many schools|^allow cell phones|*but not|!in class time.", "イギリスでは|多くの学校が|携帯を許可している|でも～はだめ|授業時間", "多くの学校で携帯はよいが、授業時間はだめ。")),
  ("選択肢を消す", ox([("ア", "イギリスの生徒のほうが長く使う", "×", "逆", "日本250分・イギリス約3時間"), ("イ", "授業中は使えない", "○", "○", "but not in class time"),
                     ("ウ", "塾に通う", "×", "逆", "there is no cram school"), ("エ", "学校の時間は同じくらい", "×", "逆", "School days are shorter here")]))],
 "イ", ["アにする。→ 日本は250分（約4時間）、イギリスは約3時間。日本のほうが長い。"])

q5 = card(1, 5, "getting into（　）に入る語",
 "文中の（ ② ）に入る単語を" + MON + en("Are you still getting into ( ② ) using your cell phone?") + ch("ア fun", "イ peace", "ウ success", "エ trouble"),
 "すぐ<b>次の文</b>で、ユイが<b>注意しているか、ほめているか</b>を見る。",
 ("get into trouble ＝ 困ったことになる", dt(["語", "意味", "よい？わるい？"], [["fun", "楽しみ", "よい"], ["peace", "平和", "よい"], ["success", "成功", "よい"], ["<span class='r'>trouble</span>", "<span class='r'>困ったこと</span>", "<span class='r'>わるい</span>"]])),
 ("次の文を読む。", "注意しているなら「わるい」語。"),
 [("次の文を1語ずつ", pmap(PM, 2) +
   wg("I told you|to study more|and|*message less!", "言ったでしょ|もっと勉強するように|そして|メッセージを減らすように", "もっと勉強して、メッセージは減らしてと言ったでしょ！") + "<p>→ 注意している ＝ <b>わるい話</b>。わるい語は trouble だけ。</p>")],
 "エ　trouble", ["意味がわからないまま fun にする。→ 次の文が注意なら、わるい語。"])

q6 = card(1, 6, "イギリスの授業で使うもの",
 "イギリスの生徒が授業でよく使うものは何ですか。その組み合わせを" + MON + en("ア tablets and cell phones　イ cell phones and computers<br>ウ computers and tablets　エ tablets and TVs"),
 "「授業で」＝ <b>in class</b> を本文でさがす。",
 ("さがす英語", dt(["日本語", "英語"], [["授業で", "in class"], ["よく使う", "often use"]])),
 ("ユイの返信で in class をさがす。", "in class は2回。「使う」の文を見る。"),
 [("文を1語ずつ", pmap(PM, 3) +
   wg("We|often use|!tablets and computers|^in class,", "私たちは|よく使う|タブレットとコンピューター|授業で", "授業ではよくタブレットとコンピューターを使う。") +
   wg("we|don't need|cell phones.", "私たちは|いらない|携帯電話", "携帯はいらない。")),
  ("順番がちがっても同じ", "<p>tablets and computers ＝ computers and tablets → <span class='r'>ウ</span>。携帯（ア・イ）・テレビ（エ）は×。</p>")],
 "ウ", ["順番が本文と逆なので、ちがうと思う。→ 2つの物が同じなら正解。"])

q7 = card(1, 7, "（　）strict の形",
 "文中の（ ③ ）に入る単語を" + MON + en("My homestay parents ( ③ ) strict about cell phones, but I try to be careful.") + ch("ア weren't", "イ aren't", "ウ are", "エ were"),
 "<b>but</b> の前後は<b>反対</b>の内容。「でも私は気をつけている」の反対を考える。",
 ("but ＝ でも（前後が反対）", tiles([("両親は厳しく（ない）", "", 1), ("but", "でも", 4), ("私は気をつけている", "", 2)])),
 ("but のあとを日本語にする。", "「でも私は<b>自分で</b>気をつけている」→ 両親は厳しくない。"),
 [("文を1語ずつ", pmap(PM, 4) +
   wg("My homestay parents|!( ③ )|strict about cell phones,|*but|I try|to be careful.", "ホストの両親は|？|携帯に厳しい|でも|私は～しようとする|気をつける", "両親は携帯に厳しく（ない）けど、私は気をつけている。")),
  ("時を決める", "<p>I try（現在）→ 今の話。今の「～ない」→ <span class='r'>aren't</span>。weren't は過去。</p>")],
 "イ　aren't", ["ケイコの親が strict（厳しい）なので are にする。→ ここはユイのホームステイ先の親。"])

q8 = card(1, 8, "ユイが携帯をあまり使わない理由",
 "イギリス滞在中に、ユイが携帯電話をあまり使わない理由は何ですか。" + MON +
 en("ア Her homestay brother loves his cell phone.<br>イ Her parents are strict about cell phones.<br>ウ She wants to stay in the U.K. for longer than six months.<br>エ She thinks it is important to talk to her homestay parents."),
 "<b>use my phone less</b>（携帯を使うのが減った）の文をさがし、<b>That（そのこと）</b>が何かを前の文で見る。",
 ("That ＝ すぐ前の文の内容", "<p>That は「そのこと」。すぐ前に書いてあることをさす。</p>"),
 ("ユイの返信の最後のほうで less をさがす。", "問題の「あまり使わない」＝ use … less。"),
 [("That の文と、その前の文", pmap(PM, 4) +
   wg("!I talk to them|every day|*because|I want to improve my English.", "2人と話す|毎日|なぜなら|英語を上達させたい", "英語を上達させたいので、毎日ホストの両親と話す。") +
   wg("*That|has helped me|to use my phone less.", "そのことが|私を助けた|携帯を使うのを減らすのに", "そのことが、携帯を減らすのに役立った。")),
  ("選択肢を消す", ox([("ア", "兄弟が携帯好き", "×", "人", "理由ではない"), ("イ", "両親が厳しい", "×", "逆", "(7) aren't"), ("ウ", "6か月より長くいたい", "×", "話", "理由ではない"), ("エ", "ホストの両親と話すのが大切", "○", "○", "That ＝ 毎日話すこと")]))],
 "エ", ["イにする。→ (7) で「厳しくない」とわかっている。"])

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7, q8]
