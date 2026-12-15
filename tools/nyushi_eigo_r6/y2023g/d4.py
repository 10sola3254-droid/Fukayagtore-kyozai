# -*- coding: utf-8 -*-
from core import *

ASK4 = asklist([
    (1, "下線部 These がさすもの2つ（日本語）", "These の前の文 don't forget to ～ and ～"),
    (2, "さくら草タワーで生徒ができること（ア〜エ）", "場面2の Ken の説明"),
    (3, "料金表の空欄 A（学生の1つだけの料金）", "10 percent discount from the adult price"),
    (4, "〔 about / to / there / takes / get / it / ten minutes 〕の並べかえ", "It takes ＋時間＋ to ～"),
    (5, "場面3と合う文を1つ選ぶ", "free（無料）と tickets"),
    (6, "空欄 B に入るせりふ（ア〜エ）", "前の Ken の言葉にさんせいしているか"),
    (7, "I will ask（　）his pictures to us. の3語以上", "ask 人 to ～（人に～するようたのむ）"),
])

W4 = words([
    ("field trip", "フィールド トリップ", "校外学習"), ("check point", "チェック ポイント", "チェックポイント"), ("discussion", "ディスカッション", "話し合い"),
    ("on foot", "オン フット", "歩いて"), ("up to ～", "アップ トゥ", "～まで"), ("take notes", "テイク ノウツ", "メモを取る"),
    ("presentation", "プレゼンテイション", "発表"), ("view", "ヴュー", "ながめ"), ("perform", "パフォーム", "上演する"),
    ("discount", "ディスカウント", "割引"), ("adult", "アダルト", "大人"), ("expensive", "イクスペンスィヴ", "（値段が）高い"),
    ("especially", "イスペシャリィ", "とくに"), ("agriculture", "アグリカルチャァ", "農業"), ("free", "フリー", "無料の"),
    ("far from ～", "ファー フラム", "～から遠い"), ("craft", "クラフト", "工芸"), ("folding fan", "フォウルディング ファン", "扇子"),
])

P41 = passage("場面1（伊藤先生が校外学習について話す）",
 sl("We are going on a field trip / to Keyaki City next month.", "校外学習に行きます / 来月けやき市へ。", spk="Mr. Ito") +
 sl("On the day of the field trip, / we will meet at Keyaki West Park at 9 a.m.", "校外学習の日は、 / 午前9時にけやき西公園に集合します。") +
 sl("Each group will start there / and come back to the park by 3 p.m. / So, you have six hours of group time.", "各班はそこから出発し、 / 午後3時までに公園にもどります。 / だから、班の時間は6時間です。") +
 sl("Can we decide where to go?", "どこへ行くか決めていいですか。", spk="Ken") +
 sl("Yes, / but you need to go to one of the four places on the list / as a check point, / so the teachers can see how you are doing.", "はい、 / でも表の4つの場所の1つには行く必要があります / チェックポイントとして、 / 先生たちがみんなの様子を確かめられるように。", spk="Mr. Ito") +
 sl("Can we take a taxi?", "タクシーに乗ってもいいですか。", spk="Emma") +
 sl("No. / You can travel on foot, / by bus or by train.", "いいえ。 / 歩いて、 / バスか電車で移動できます。", spk="Mr. Ito") +
 sl("You can bring up to 3,000 yen / for the fares, admission tickets, and lunch.", "3,000円まで持ってこられます / 運賃・入場券・昼食のために。", spk="Mr. Ito") +
 sl("[[1:During the trip, / don't forget {{to take pictures}}]] / [[1:and {{take notes about something you did}}.]]", "校外学習の間は、 / 写真をとることと / したことについてメモを取ることを忘れずに。", spk="Mr. Ito") +
 sl("[[1:These]] will help you with your presentation / after the trip.", "これらは発表の役に立ちます / 校外学習のあとの。"),
 how="下線部 These の前の文に、答えの2つがあります。")

P42 = passage("場面2（Ken の案：さくら草タワー）",
 sl("I am interested in the Sakuraso Tower / because we can walk there / from Keyaki West Park.", "ぼくはさくら草タワーに興味があるよ / 歩いて行けるから / けやき西公園から。", spk="Ken") +
 sl("It is the tallest building in the area, / so we can enjoy the beautiful view / from the observation deck.", "その地域でいちばん高い建物だから、 / きれいなながめを楽しめるよ / 展望デッキから。") +
 sl("[[2:If it's sunny, / we will see {{the beautiful mountains}}.]]", "晴れていたら、 / きれいな山が見えるよ。") +
 sl("In the tower, / we can enjoy a planetarium show.", "タワーの中では、 / プラネタリウムのショーを楽しめるよ。") +
 sl("[[2:The show is about thirty minutes long]] / and performed once every ninety minutes.", "ショーは約30分の長さで、 / 90分ごとに1回上演されるよ。") +
 sl("Here is the admission ticket price list. / [[3:We are students, / so we can get {{a 10 percent discount}} / from the adult price.]]", "これが入場料金表だよ。 / ぼくたちは学生だから、 / 10パーセント割引してもらえるよ / 大人の料金から。", spk="Ken") +
 sl("So, the cheapest ticket for us / for both attractions / costs 2,430 yen.", "じゃあ、私たちのいちばん安いチケットは / 両方のアトラクションの / 2,430円ね。", spk="Yui") +
 '<table class="tb" style="width:100%;font-size:10.5pt;margin:2mm 0"><tr style="background:#E8EEF5"><th>年れい</th><th>展望デッキ または プラネタリウム</th><th>セット（両方）</th></tr>'
 '<tr><td>大人（13才以上）</td><td>1,500円</td><td>2,700円</td></tr><tr style="background:#FFF2A3"><td>学生（13〜18才）</td><td><b>A</b></td><td>2,430円</td></tr><tr><td>子ども（13才未満）</td><td>500円</td><td>900円</td></tr></table>')

P43 = passage("場面3（Yui の案：けやき大学科学博物館・けやき動物園）",
 sl("I am especially interested in the science museum.", "とくに科学博物館に興味があるの。", spk="Yui") +
 sl("It's on campus, / and〔 about ／ to ／ there ／ takes ／ get ／ it ／ ten minutes 〕 / by bus from Keyaki West Park.", "キャンパスの中にあって、 / そこに行くのに約10分かかる / けやき西公園からバスで。") +
 sl("I am interested in the traditional buildings on campus, too. / We can go into them / on a guided campus tour.", "キャンパスの伝統的な建物にも興味がある。 / 中に入れるよ / ガイド付きのキャンパスツアーで。", spk="Emma") +
 sl("That's great! / Do we need to buy tickets for the tour?", "すてき！ / ツアーのチケットを買う必要はある？", spk="Yui") +
 sl("[[5:If you want to join it, yes.]] / [[5:Just walking around the campus is {{free}}.]]", "参加したいなら、必要だよ。 / キャンパスを歩き回るだけなら無料。", spk="Emma") +
 sl("Then, what about Keyaki Zoo? / I went there when I was younger.", "じゃあ、けやき動物園は？ / 小さいころ行ったことがあるよ。", spk="Ken") +
 sl("The admission ticket is 600 yen, / if you buy it online. / However, the zoo is far from the park.", "入場券は600円よ、 / インターネットで買えば。 / でも、動物園は公園から遠いの。", spk="Yui"))

P44 = passage("場面4（Emma の案：白子鳩工芸センター）",
 sl("You can join a craft making workshop / and make your own folding fan / with traditional Japanese paper.", "工芸教室に参加して / 自分の扇子を作れるよ / 伝統的な和紙で。", spk="Emma") +
 sl("It costs about 1,000 yen, / including the materials.", "約1,000円かかるよ、 / 材料をふくめて。") +
 sl("[[6:The fan can be a gift for my family.]]", "扇子は家族へのおくり物になるね。", spk="Ken") +
 sl("[[6:【 B 】]] / [[6:My mother will be happy to have one.]]", "【B】 / 私の母も1本もらったら喜ぶと思う。", spk="Emma"))

q1 = qcard(4, "問1", "4点", "下線部 These がさすものを日本語で2つ書く",
 prob("下線部 These は、どのようなことをさしていますか。日本語で二つ書きなさい。") +
 askline("These（これら）は、<b>前の文</b>の「忘れないで」と言った2つのこと。") +
 link(1, [("These（これら）", "", "don't forget to take pictures and take notes about something you did", "写真をとること・したことのメモを取ること", "←", "下線部", "前の文")]) +
 bub("don't forget <b>to ～ and ～</b> の2つの動作を、それぞれ日本語にする。") +
 grp(ans("・写真をとること　・したことについてメモを取ること"), touan("この形で書けば4点", "① <span class='fill'>（校外学習の間に）写真をとること。</span><br>② <span class='fill'>自分たちがしたことについてメモを取ること。</span>")) +
 gen([("発表すること", "写真・メモ", "These がさす文の前の内容。発表はこのあと"), ("メモを取ること（だけ）", "したことについて", "何についてのメモかまで書く")]))

q2 = qcard(4, "問2", "4点", "さくら草タワーでできることを選ぶ",
 prob("本文②の内容と合うように、次の英語に続く最も適切なものを、ア～エの中から一つ選びなさい。<br><span class='en'>At the Sakuraso Tower, the students will<br>ア have a special lunch in the planetarium restaurant.　イ see the beautiful mountains if the weather is nice.<br>ウ get a prize if they go up to the observation deck.　エ watch a star show for ninety minutes in the theater.</span>") +
 askline("タワーで生徒たちが<b>すること</b>。Ken の説明と同じものをさがす。") +
 link(2, [("see the beautiful mountains if the weather is nice", "天気がよければきれいな山を見る", "If it's sunny, we will see the beautiful mountains.", "晴れていたら、きれいな山が見える", "＝", "選択肢イ", "本文")]) +
 bub("if it's sunny（晴れなら）＝ if the weather is nice（天気がよければ）の<b>言いかえ</b>。") +
 ans("イ") +
 ox([("ア", "プラネタリウムのレストランで特別な昼食", "×", "ない", "レストランはあるが、そうは言っていない"), ("イ", "天気がよければ山を見る", "○", "○", "If it's sunny, we will see the beautiful mountains"),
     ("ウ", "展望デッキに上ると賞品がもらえる", "×", "ない", "賞品の話は出ない"), ("エ", "90分間星のショーを見る", "×", "数", "ショーは約30分。90分ごとに1回")]) +
 miss("エの ninety minutes は「<b>90分ごとに1回</b>」の数。ショーの長さは thirty minutes。"))

q3 = qcard(4, "問3", "3点", "料金表の空欄 A を計算する",
 prob("本文②の内容と合うように、Admission Ticket Price List の空欄 A にあてはまるものを、次のア～エの中から一つ選びなさい。<br>ア 1,350 yen　イ 1,500 yen　ウ 1,650 yen　エ 1,800 yen") +
 askline("学生が、展望デッキ<b>または</b>プラネタリウムの<b>1つだけ</b>に入る料金。") +
 link(3, [("学生の料金 A", "", "we can get a 10 percent discount from the adult price", "大人の料金から10％割引", "←", "料金表", "本文")]) +
 steps([("大人の1つだけの料金は <b>1,500円</b>。", ""),
        ("10％割引 → 1,500円の10％は 150円。", ""),
        ("1,500 − 150 ＝ <b>1,350円</b>（セットも 2,700 − 270 ＝ 2,430円で合う）。", "")], cap="計算の順") +
 ans("ア") +
 miss("1,500円（大人の料金）のままにしない。学生は<b>10％引き</b>。セットの 2,430円で計算が正しいか確かめられる。"))

q4 = qcard(4, "問4", "4点", "語句を並べかえる",
 prob("〔 about / to / there / takes / get / it / ten minutes 〕内のすべての語句を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>It's on campus, and〔　　　　　　〕by bus from Keyaki West Park.</span>") +
 askline("「そこへ行くのに<b>約10分かかる</b>」の文にする。") +
 kata(["It takes ＋（時間）＋ to ＋ 動詞 …", "（～するのに＿＿かかる）"], [("It takes about ten minutes to get there.", "そこに着くのに約10分かかる。")]) +
 steps([("「（時間が）かかる」は <b>It takes</b> ＋ 時間。", chunks([("it takes", "① かかる", 4), ("about ten minutes", "② 約10分", 1), ("to get there", "③ そこへ着くのに", 2)])),
        "about は ten minutes の前（約10分）。",
        "「そこへ着くのに」は <b>to get there</b>（there の前に to はつけない）。"]) +
 grp(ans("it takes about ten minutes to get there"),
     touan("この形で書けば4点", "and〔 <span class='fill'>it takes about ten minutes to get there</span> 〕by bus …")) +
 miss("× to get to there（there の前に to はいらない）　× it takes ten minutes about（about は数の前）"))

q5 = qcard(4, "問5", "3点", "場面3と合う文を1つ選ぶ",
 prob("本文③の内容と合うものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア Yui went to Keyaki Zoo and spent all day there.　イ Students have to buy tickets to walk around the campus.<br>ウ Emma is interested in the large animals at Keyaki Zoo.　エ Students need tickets if they join a guided campus tour.</span>") +
 askline("ア〜エに1つずつ ○× をつける。") +
 link(5, [("need tickets if they join a guided campus tour", "ツアーに参加するならチケットが必要", "If you want to join it, yes.", "参加したいなら、必要", "＝", "選択肢エ", "本文")]) +
 bub("Yui「ツアーのチケットは必要？」→ Emma「<b>参加したいなら、はい</b>（必要）」。歩くだけなら free（無料）。") +
 ans("エ") +
 ox([("ア", "ユイが動物園に行き1日過ごした", "×", "人", "動物園に行ったのは Ken"), ("イ", "キャンパスを歩くのにチケットが必要", "×", "逆", "walking around the campus is free"),
     ("ウ", "エマは動物園の大きな動物に興味がある", "×", "人", "エマが興味があるのは伝統的な建物"), ("エ", "ツアーに参加するならチケットが必要", "○", "○", "If you want to join it, yes.")]) +
 miss("アの「動物園で1日過ごせる」は Ken の言葉。<b>だれが言ったか・だれがしたか</b>を確かめる。"))

q6 = qcard(4, "問6", "3点", "空欄 B に入るせりふを選ぶ",
 prob("空欄 B にあてはまる最も適切なものを、次のア～エの中から一つ選びなさい。<br>ア It's not true.　イ I'm coming.　ウ You can't believe it.　エ I think so, too.") +
 askline("Ken「扇子は家族へのおくり物になる」に、Emma は<b>さんせい</b>か<b>反対</b>か。") +
 link(6, [("【 B 】", "", "My mother will be happy to have one.", "母も1本もらったら喜ぶ", "→後ろ", "空欄", "本文")]) +
 bub("B のあとで「<b>母も喜ぶ</b>」と言っている → Ken に<b>さんせい</b> →「私もそう思う」。") +
 ans("エ") +
 ox([("ア", "それは本当じゃない", "×", "逆", "次の文で母が喜ぶと言っている"), ("イ", "今行きます", "×", "話", "よばれていない"), ("ウ", "信じられないでしょう", "×", "話", "話がつながらない"), ("エ", "私もそう思う", "○", "○", "おくり物になる → 母も喜ぶ")]) +
 miss("空欄の<b>前と後ろ</b>の両方を読む。後ろの文が「さんせい」のヒント。"))

q7 = qcard(4, "問7", "4点", "会話の（　）に3語以上の英語を書く",
 prob("次は、field trip の後の Emma と Yui の会話です。自然な会話になるように、（　）に適切な3語以上の英語を書きなさい。<br>"
      "<span class='en'>Emma: Are you ready for the presentation? I've started making videos on the computer.<br>Yui: I've started writing the speech for the presentation. I need more pictures to make our presentation better.<br>"
      "Emma: Oh, I remember Ken took a lot during the trip.<br>Yui: Thank you. I will ask（　　　）his pictures to us.</span>") +
 askline("「もっと写真がいる」「Ken がたくさんとった」→「Ken に写真を<b>送ってくれるようたのむ</b>」。") +
 kata(["I will ask ___人___ to ___動詞___ his pictures to us."],
      [("ask Ken to send", "Ken に送るようたのむ"), ("ask him to show", "彼に見せるようたのむ"), ("ask Ken to give", "Ken にくれるようたのむ")],
      note="「人に～するようたのむ」は ask ＋ 人 ＋ to ＋ 動詞。うしろの his pictures to us に合う動詞（send／show／give）を選ぶ。") +
 grp(ans("Ken to send", "him to show なども可"), touan("この形で書けば4点", "I will ask（ <span class='fill'>Ken to send</span> ）his pictures to us.　<span class='wc'>Ken(1) to(2) send(3)＝3語</span>")) +
 gen([("Ken send", "Ken to send", "ask 人 のあとは to ＋ 動詞"), ("Ken to take", "send／show／give", "写真はもうとってある。to us（私たちに）に合う動詞"), ("him to sends", "him to send", "to のあとは原形")]))

D4 = dict(n=4, title="校外学習の行き先を決める話し合い", pt="25点", head=ASK4 + W4 + P41 + P42 + P43 + P44, qs=[q1, q2, q3, q4, q5, q6, q7])
