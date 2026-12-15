# -*- coding: utf-8 -*-
from core import *

ASK2 = asklist([
    (1, "〔 to / to / you / place / want / visit / choose / which 〕の並べかえ", "want 人 to ～ ＋ which place to ～"),
    (2, "場面1と合う文を1つ選ぶ", "9時に公園に集合、3時までに公園にもどる"),
    (3, "空欄 A（学生がセット券を買うときの値段）", "料金表の下の注意（学生は10％引き）"),
    (4, "「私たちが望むことをすべてすることは難しい」の3語", "everything ＋ 主語 ＋ want"),
    (5, "なぜユイはキャンパスを歩きたいのか（英語で答える）", "Also, I want to walk around … because ～"),
    (6, "話し合いの内容と合うもの（⑴⑵）", "バスで行く場所／エマが心配していること"),
    (7, "（　）place to the other students …? の3語以上", "答えが I did. → Did you ～?"),
])

W2 = words([
    ("field trip", "フィールド トリップ", "校外学習"), ("check point", "チェック ポイント", "チェックポイント"), ("discussion", "ディスカッション", "話し合い"),
    ("on foot", "オン フット", "歩いて"), ("up to ～", "アップ トゥ", "～まで"), ("presentation", "プレゼンテイション", "発表"),
    ("observation deck", "オブザヴェイション デック", "展望デッキ"), ("perform", "パフォーム", "上演する"), ("combo", "カンボウ", "セット"),
    ("discount", "ディスカウント", "割引"), ("expensive", "イクスペンスィヴ", "（値段が）高い"), ("especially", "イスペシャリィ", "とくに"),
    ("serve", "サーヴ", "（料理を）出す"), ("free", "フリー", "無料の"), ("far from ～", "ファー フラム", "～から遠い"),
    ("craft", "クラフト", "工芸"), ("folding fan", "フォウルディング ファン", "扇子"), ("agree with ～", "アグリー", "～に賛成する"),
])

P21 = passage("場面1（伊藤先生が校外学習について話す）",
 sl("We are going on a field trip / to Keyaki City next month.", "校外学習に行きます / 来月けやき市へ。", spk="Mr. Ito") +
 sl("On the day of the field trip, / [[2:we will {{meet at Keyaki West Park}} at 9 a.m.]]", "校外学習の日は、 / 午前9時にけやき西公園に集合します。") +
 sl("Each group will start there / [[2:and {{come back to the park}} by 3 p.m.]] / So, you have six hours of group time.", "各班はそこから出発し、 / 午後3時までに公園にもどります。 / だから、班の時間は6時間です。") +
 sl("Can we decide where to go?", "どこへ行くか決めていいですか。", spk="Ken") +
 sl("Yes, / but you need to go to one of the four places on the list / as a check point, / so the teachers can see how you are doing.", "はい、 / でも表の4つの場所の1つには行く必要があります / チェックポイントとして、 / 先生たちがみんなの様子を確かめられるように。", spk="Mr. Ito") +
 sl("Today, / [[1:I〔 to ／ to ／ you ／ place ／ want ／ visit ／ choose ／ which 〕]] / as a check point in a group discussion.", "今日は、 / 私はみなさんに、どの場所を訪れるか選んでほしいです / 班の話し合いでチェックポイントとして。") +
 sl("You can use books or the Internet / to get information.", "本やインターネットを使っていいですよ / 情報を集めるのに。", spk="Mr. Ito") +
 sl("Can we take a taxi?", "タクシーに乗ってもいいですか。", spk="Emma") +
 sl("No. / You can travel on foot, / by bus or by train.", "いいえ。 / 歩いて、 / バスか電車で移動できます。", spk="Mr. Ito") +
 sl("You can bring up to 3,000 yen / for the fares, admission tickets, and lunch.", "3,000円まで持ってこられます / 運賃・入場券・昼食のために。", spk="Mr. Ito") +
 sl("During the trip, / don't forget to take pictures / and take notes about something you did.", "校外学習の間は、 / 写真をとることと / したことについてメモを取ることを忘れずに。"))

P22 = passage("場面2（Ken の案：さくら草タワー）",
 sl("I am interested in the Sakuraso Tower / because we can walk there / from Keyaki West Park.", "ぼくはさくら草タワーに興味があるよ / 歩いて行けるから / けやき西公園から。", spk="Ken") +
 sl("It is the tallest building in the area, / so we can enjoy the beautiful view / from the observation deck.", "その地域でいちばん高い建物だから、 / きれいなながめを楽しめるよ / 展望デッキから。") +
 sl("In the tower, / we can enjoy a planetarium show.", "タワーの中では、 / プラネタリウムのショーを楽しめるよ。") +
 sl("[[3:How much is a ticket / for {{both}} the observation deck and the planetarium?]]", "チケットはいくら？ / 展望デッキとプラネタリウムの両方の。", spk="Yui") +
 sl("[[3:So, the cheapest ticket for us / for both attractions / costs【 A 】yen.]]", "じゃあ、私たちのいちばん安いチケットは / 両方のアトラクションの / 【A】円ね。", spk="Yui") +
 sl("Umm... / [[4:It's difficult to do（　　　　）.]]", "うーん…。 / （　）をするのは難しいね。") +
 sl("I agree with you, Yui. / [[6:Though we get a student discount, / {{it's still expensive}}.]]", "ユイに賛成。 / 学生割引があっても、 / まだ高いね。", spk="Emma") +
 sl("It's better to choose only one thing / to do at the tower.", "1つだけ選ぶほうがいいね / タワーでやることは。") +
 '<table class="tb" style="width:100%;font-size:10pt;margin:2mm 0"><tr style="background:#E8EEF5"><th>年れい</th><th>展望デッキ または プラネタリウム</th><th>セット（両方）</th></tr>'
 '<tr style="background:#FFF2A3"><td>大人（13才以上）</td><td>1,500円</td><td><b>2,700円</b></td></tr><tr><td>子ども（6〜12才）</td><td>800円</td><td>1,300円</td></tr><tr><td>6才未満</td><td>500円</td><td>700円</td></tr>'
 '<tr><td colspan="3" style="text-align:left">➢60才をこえる人は200円引き。　<span class="mk" style="background:#FFF2A3">➢学生は10パーセント引き。</span></td></tr></table>')

P23 = passage("場面3（Yui の案：科学博物館・動物園）",
 sl("I am especially interested in the science museum.", "とくに科学博物館に興味があるの。", spk="Yui") +
 sl("It's on campus, / and it takes about ten minutes to get there / by bus from Keyaki West Park.", "キャンパスの中にあって、 / そこに行くのに約10分かかるの / けやき西公園からバスで。") +
 sl("[[5:Also, I want to walk around the campus]] / [[5:because {{I have never been to a university campus}}.]]", "それに、キャンパスを歩き回りたいの / 大学のキャンパスに行ったことがないから。") +
 sl("I am interested in the traditional buildings on campus, too. / We can go into them / on a guided campus tour.", "キャンパスの伝統的な建物にも興味がある。 / 中に入れるよ / ガイド付きのキャンパスツアーで。", spk="Emma") +
 sl("Then, what about Keyaki Zoo? / I went there when I was younger. / It is so large / that we can spend all day there.", "じゃあ、けやき動物園は？ / 小さいころ行ったよ。 / とても広いので / 1日中過ごせるよ。", spk="Ken") +
 sl("The admission ticket is 600 yen, / if you buy it online. / However, the zoo is far from the park.", "入場券は600円よ、 / インターネットで買えば。 / でも、動物園は公園から遠いの。", spk="Yui"))

P24 = passage("場面4（Emma の案：白子鳩工芸センター）",
 sl("I like traditional Japanese crafts, / so I want to go to the Shirakobato Craft Center.", "伝統的な日本の工芸が好きだから、 / 白子鳩工芸センターに行きたいな。", spk="Emma") +
 sl("You can join a craft making workshop / and make your own folding fan.", "工芸教室に参加して / 自分の扇子を作れるよ。") +
 sl("The workshop starts at 10 a.m. and 2 p.m. / It takes about two hours.", "教室は午前10時と午後2時に始まるよ。 / 約2時間かかるよ。") +
 sl("That's nice. / Is it near Keyaki West Park?", "いいね。 / けやき西公園から近い？", spk="Yui") +
 sl("[[6:No, / {{we have to take a bus}}.]]", "いいえ、 / バスに乗らないといけないの。", spk="Emma"))

q1 = qcard(2, "問1", "4点", "語を並べかえる",
 prob("〔 to / to / you / place / want / visit / choose / which 〕内のすべての語を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>Today, I〔　　　　　　〕as a check point in a group discussion.</span>") +
 askline("「今日は、みなさんに<b>どの場所を訪れるか選んでほしい</b>」の文にする。") +
 kata(["I want ＋ 人 ＋ to ＋ 動詞（人に～してほしい）", "which ＋ 名詞 ＋ to ＋ 動詞（どの～を…するか）"]) +
 steps([("I のあとは動詞 <b>want</b>。「みなさんに～してほしい」→ want <b>you to choose</b>。", chunks([("want you", "① あなたたちに", 1), ("to choose", "② 選んでほしい", 4), ("which place", "③ どの場所を", 2), ("to visit", "④ 訪れるか", 3)])),
        "choose のあと、「何を選ぶか」→ <b>which place to visit</b>（どの場所を訪れるか）。",
        "to が2つ → want you <b>to</b> choose ／ which place <b>to</b> visit に1つずつ。"]) +
 grp(ans("want you to choose which place to visit"),
     touan("この形で書けば4点", "Today, I〔 <span class='fill'>want you to choose which place to visit</span> 〕as a check point …")) +
 miss("× want to choose you（「あなたを選びたい」になる）　× which to visit place（which のすぐあとに名詞 place）"))

q2 = qcard(2, "問2", "3点", "場面1と合う文を1つ選ぶ",
 prob("本文①の内容と合うものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア Students have to come to the same park twice on the day of their trip.<br>イ Students have to study about the places on the list as their homework.<br>"
      "ウ Students will decide what to buy at Keyaki West Park in the discussion.<br>エ Students will use a one-day bus ticket Mr. Ito gives them in the classroom.</span>") +
 askline("ア〜エに1つずつ ○× をつける。") +
 link(2, [("come to the same park twice", "同じ公園に2回来る", "meet at Keyaki West Park … come back to the park by 3 p.m.", "9時に公園に集合、3時までに公園にもどる", "＝", "選択肢ア", "本文")]) +
 bub("朝9時に<b>集合</b>（1回目）→ 3時までに<b>もどる</b>（2回目）。同じ公園に2回来る。") +
 ans("ア") +
 ox([("ア", "当日、同じ公園に2回来る", "○", "○", "meet at … at 9 a.m. / come back to the park by 3 p.m."), ("イ", "宿題として場所について調べる", "×", "ない", "宿題とは言っていない"),
     ("ウ", "公園で何を買うかを話し合う", "×", "話", "話し合うのはどこへ行くか"), ("エ", "先生がくれる1日バス券を使う", "×", "ない", "バス券の話は出ない")]) +
 miss("twice（2回）の文は本文にない。<b>meet（集合）と come back（もどる）</b>を数えて自分で判断する。"))

q3 = qcard(2, "問3", "3点", "空欄 A の値段を料金表から求める",
 prob("本文②の内容と合うように、空欄 A にあてはまる最も適切なものを、次のア～エの中から一つ選びなさい。<br>ア 1,500　イ 2,430　ウ 2,700　エ 2,970") +
 askline("中学生が<b>両方</b>（セット）に入るいちばん安い値段。") +
 link(3, [("for both attractions", "両方のアトラクション", "Combo（Observation Deck and Planetarium）", "セット券", "→", "本文", "料金表"),
          ("for us（中学生）", "私たち", "If you are a student, you can get a 10 percent discount.", "学生は10％引き", "→", "本文", "料金表")]) +
 steps([("中学生（13才以上）は<b>大人</b>の行 → セットは <b>2,700円</b>。", ""),
        ("学生は10％引き → 2,700円の10％は 270円。", ""),
        ("2,700 − 270 ＝ <b>2,430円</b>。", "")], cap="計算の順") +
 ans("イ") +
 miss("2,700円（大人のセット）のままにしない。Emma の「<b>学生割引があっても</b>まだ高い」もヒント。"))

q4 = qcard(2, "問4", "4点", "下線部の（　）に3語の英語を書く",
 prob("下線部が「私たちが望むことをすべてすることは難しい。」という意味になるように、（　）に適切な3語の英語を書きなさい。<br><span class='en'>It's difficult to do（　　　　）.</span>") +
 askline("「<b>私たちが望むことすべて</b>」を3語で。") +
 kata(["everything ＋ 主語 ＋ 動詞（～が…することすべて）"], [("everything we want", "私たちが望むことすべて"), ("everything you need", "あなたが必要なものすべて")],
      note="everything のあとに「主語＋動詞」を続けると「～が…するすべてのこと」（that が省略された形）。") +
 grp(ans("everything we want"), touan("この形で書けば4点", "It's difficult to do（ <span class='fill'>everything we want</span> ）.　<span class='wc'>everything(1) we(2) want(3)＝3語</span>")) +
 gen([("all we want to", "everything we want", "3語で、意味が通る形に"), ("everything we wants", "want", "we のあとは want"), ("what we want（3語）", "everything we want", "「すべて」が入っていない")]))

q5 = qcard(2, "問5", "4点", "英語の質問に英語で答える",
 prob("本文③の内容に関する次の質問に、英語で答えなさい。<br><span class='en'>Why does Yui want to walk around the campus?</span>") +
 askline("ユイがキャンパスを歩きたい<b>理由</b>。because のあとをさがす。") +
 link(5, [("Why does Yui want to walk around the campus?", "なぜキャンパスを歩きたい？", "because I have never been to a university campus", "大学のキャンパスに行ったことがないから", "→", "質問", "本文")]) +
 bub("Why の質問には <b>Because ～.</b> で答える。本文の I（私）は、答えでは <b>she</b> にかえる。") +
 grp(ans("Because she has never been to a university campus."),
     touan("この形で書けば4点", "<span class='fill'>Because she has never been to a university campus.</span>")) +
 gen([("Because I have never been …", "she has", "ユイのことなので she。she には has"), ("Because she have never …", "she has", "主語が she → has"), ("She likes animals and plants.", "because のあと", "それは動物園・博物館に行きたい理由")]))

q6 = qcard(2, "問6", "各3点", "話し合いの内容と合うものを選ぶ（⑴⑵）",
 prob("本文①～④の内容と合うように、次の⑴、⑵の英語に続く最も適切なものを、ア～エの中から一つずつ選びなさい。<br>"
      "<span class='en'>⑴ According to the students' discussion,　ア Keyaki Zoo shows the history of animals and plants.　イ students have to take a bus to go to the Shirakobato Craft Center.　ウ Yui is worried that she cannot finish making her craft in two hours.　エ Ken does not agree with Emma's idea because a folding fan is expensive.<br>"
      "⑵ In the discussion, Emma is worried that　ア Keyaki Zoo is too far from Keyaki West Park, though the ticket is cheap.　イ students have to wait for two hours if they miss the craft making workshop.　ウ students get a discount for visiting both the observation deck and the planetarium.　エ the combo ticket price for the Sakuraso Tower is still high, even with the student discount.</span>") +
 askline("⑴ 話し合いの内容と合うもの　⑵ <b>エマ</b>が心配していること") +
 '<div class="two">' +
 link(6, [("take a bus to go to the Craft Center", "工芸センターへはバス", "No, we have to take a bus.", "いいえ、バスに乗らないと", "＝", "⑴イ", "本文")], cap="⑴ 場面4") +
 link(6, [("the combo ticket price … still high", "セット券はまだ高い", "Though we get a student discount, it's still expensive.", "学生割引でもまだ高い", "＝", "⑵エ", "本文")], cap="⑵ 場面2のエマの言葉") +
 '</div>' +
 ans("⑴ イ　⑵ エ") +
 ox([("⑴ア", "動物園は動物と植物の歴史を展示", "×", "話", "歴史を展示するのは科学博物館（農業と食べ物）"), ("⑴イ", "工芸センターへはバスで行く", "○", "○", "we have to take a bus"),
     ("⑴ウ", "ユイは2時間で作れないか心配", "×", "ない", "そうは言っていない"), ("⑴エ", "扇子が高いので Ken は反対", "×", "逆", "Ken は家族へのおくり物になると言っている"),
     ("⑵ア", "動物園が遠い", "×", "人", "動物園が遠いと言ったのはユイ"), ("⑵イ", "教室をのがすと2時間待つ", "×", "ない", "そうは言っていない"),
     ("⑵ウ", "両方行くと割引される", "×", "話", "心配ではない。割引は学生だから"), ("⑵エ", "学生割引でもセット券はまだ高い", "○", "○", "it's still expensive")]) +
 miss("⑵ア は本文にある内容だが、言ったのは<b>ユイ</b>。「Emma is worried」なので<b>エマの言葉</b>でさがす。"))

q7 = qcard(2, "問7", "4点", "会話の（　）に3語以上の英語を書く",
 prob("次は、後日の Mr. Ito と Emma の会話です。自然な会話になるように、（　）に適切な3語以上の英語を書きなさい。<br>"
      "<span class='en'>Mr. Ito: Have you decided where to go as a check point yet?<br>Emma: Yes, we have. We are going to visit the Shirakobato Craft Center.<br>"
      "Mr. Ito: Good.（　　　　）place to the other students in your group?<br>Emma: I did. Everyone agreed with my idea.</span>") +
 askline("エマの答えが「<b>I did.</b>（しました）」→ 先生は <b>Did you ～?</b> とたずねた。「みんなにその場所を<b>説明した</b>？」") +
 kata(["Did you ___動詞の原形___ the place to the other students …?"],
      [("Did you explain the", "その場所を説明しましたか"), ("Did you introduce the", "その場所を紹介しましたか"), ("Did you recommend the", "その場所をすすめましたか")],
      note="答えが I did. なので Did you で始める。place の前に the を入れて「その場所」にする。") +
 grp(ans("Did you explain the", "Did you introduce the なども可"), touan("この形で書けば4点", "（ <span class='fill'>Did you explain the</span> ）place to the other students in your group?")) +
 gen([("Did you explained the", "explain", "Did のあとは原形"), ("Do you explain the", "Did you", "答えが I did.（過去）"), ("Did you go the", "explain／introduce", "place to the other students（みんなに場所を～）に合う動詞")]))

D2 = dict(n=2, title="校外学習の行き先を決める話し合い", pt="28点", head=ASK2 + W2 + P21 + P22 + P23 + P24, qs=[q1, q2, q3, q4, q5, q6, q7])
