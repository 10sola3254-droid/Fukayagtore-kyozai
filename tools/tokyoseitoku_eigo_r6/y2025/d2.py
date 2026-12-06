# -*- coding: utf-8 -*-
from common import *

ASK2 = asklist([
    (1, "( ① ) trip offers …", "trip と offers の形（単数か複数か）"),
    (2, "The trips ( ② ) 2 to 4 weeks", "主語のあとに動詞がない"),
    (3, "大型動物の世話をするプログラムはどこ", "表の Program Highlights で large animals"),
    (4, "フランスへの留学期間", "表の France の行 × Length の列"),
    (5, "いつまでに留学先を選ぶか", "☆ Choose Your Trip の行"),
    (6, "How many payments ～?（何回支払う？）", "支払いの☆の行"),
    (7, "What is the last date ～ pack ～?（荷物の最終日）", "☆ Pack Your Bags の行"),
])

W2 = words([
    ("study abroad", "スタディ アブロード", "留学"), ("offer", "オーファ", "提供する"), ("each", "イーチ", "それぞれの"),
    ("farm", "ファーム", "農場"), ("last", "ラスト", "続く"), ("cost", "コスト", "費用"),
    ("depend on ～", "ディペンド", "～による"), ("budget", "バジェット", "予算"), ("length", "レングス", "長さ・期間"),
    ("highlight", "ハイライト", "見どころ"), ("deadline", "デッドライン", "しめ切り"), ("payment", "ペイメント", "支払い"),
    ("confirm", "コンファーム", "確定する"), ("pack", "パック", "荷物をつめる"), ("luggage", "ラギッジ", "荷物"),
    ("flight", "フライト", "飛行機の便"), ("rhino", "ライノウ", "サイ"), ("half", "ハーフ", "半分"),
])

TRIPS = mk('<table class="ox" style="margin:0.6mm 0 1mm"><tr><th>No.</th><th>Country</th><th>Length (Weeks)<br>期間（週）</th><th>Program Highlights（見どころ）</th><th>Cost (Yen)</th></tr>'
 '<tr><td>1</td><td>China 中国</td><td>2</td><td><span class="en">Visit Beijing and the Great Wall of China</span><br><span class="small">北京と万里の長城を訪れる</span></td><td>300,000</td></tr>'
 '<tr><td>2</td><td>[[4:France]] フランス</td><td>[[4:2.5]]</td><td><span class="en">See famous art and climb the Eiffel Tower</span><br><span class="small">有名な美術を見て、エッフェル塔にのぼる</span></td><td>375,000</td></tr>'
 '<tr><td>3</td><td>Australia オーストラリア</td><td>3</td><td><span class="en">Stay on a sheep farm, and go to Ayers Rock.</span><br><span class="small">羊の農場に泊まり、エアーズロックに行く</span></td><td>450,000</td></tr>'
 '<tr><td>4</td><td>Brazil ブラジル</td><td>3.5</td><td><span class="en">Spend 3 weeks in the Amazon Jungle</span><br><span class="small">アマゾンのジャングルで3週間過ごす</span></td><td>525,000</td></tr>'
 '<tr><td>5</td><td>[[3:South Africa]] 南アフリカ</td><td>4</td><td><span class="en">[[3:Help at a safari park with large animals]] like elephants and rhinos</span><br><span class="small">ゾウやサイのような大型動物がいるサファリパークで手伝う</span></td><td>600,000</td></tr></table>')

DATES = mk('<table class="ox" style="margin:0.6mm 0 1mm"><tr><th style="width:36mm">☆の項目</th><th>英語</th><th style="width:48mm">意味</th></tr>'
 '<tr><td>Start Thinking About a Trip<br>By January 15, 2025</td><td><span class="en">Students should start thinking about which trip they want to go on by this date.</span></td><td>1月15日までに、どの旅行に行きたいか考え始めるとよい</td></tr>'
 '<tr><td>[[5:Choose Your Trip]]<br>[[5:By February 1, 2025]]</td><td><span class="en">Students [[5:must choose their trip]] and tell the school by this deadline.</span></td><td>2月1日のしめ切りまでに旅行を選び、学校に伝えなければならない</td></tr>'
 '<tr><td>[[6:Payment Dates]]<br>First Payment (50%) … March 1, 2025<br>Final Payment (50%) … April 1, 2025</td><td><span class="en">Students need to [[6:pay in two parts]] to confirm their spot on the trip.</span></td><td>旅行の席を確定するために、2回に分けて支払う必要がある（3月1日に半分、4月1日に残り半分）</td></tr>'
 '<tr><td>[[7:Pack Your Bags]]<br>[[7:By May 15, 2025]]</td><td><span class="en">Students should have everything packed, like clothes, shoes, passports, and personal items, by this date.</span></td><td>この日までに、服・くつ・パスポート・身の回りの物などを全部つめておく</td></tr>'
 '<tr><td>Flights and Leaving<br>Between June 1 and June 5, 2025</td><td><span class="en">Students will leave for their trips during the first week of June. The exact flight dates will be shared later.</span></td><td>6月の第1週に出発。くわしい便の日はあとで知らされる</td></tr></table>')

P2 = passage("本文（2025 High School Study Abroad Trip ＝ 2025年 高校の海外研修旅行）",
 sl("In 2025, / students can go on fun study abroad trips / to different countries.", "2025年、 / 生徒は楽しい海外研修旅行に行けます / いろいろな国へ。") +
 sl("[[1:( ① ) trip offers]] / something special / to see and do.", "（①）旅行は提供します / 特別なものを / 見たりしたりする。") +
 sl("Students can visit places / like the Great Wall of China, / the Eiffel Tower in France, / or the Amazon Jungle in Brazil.", "生徒は場所を訪れることができます / 中国の万里の長城、 / フランスのエッフェル塔、 / ブラジルのアマゾンのジャングルのような。") +
 sl("They can also stay on a farm in Australia / or [[3:help with animals in South Africa.]]", "オーストラリアの農場に泊まったり / 南アフリカで動物の世話を手伝ったりもできます。") +
 sl("[[2:The trips ( ② ) 2 to 4 weeks,]] / and the cost depends on the trip.", "旅行は2〜4週間（②）、 / 費用は旅行によります。") +
 sl("This way, / students can choose the trip / that is right for their interests and budget.", "こうして、 / 生徒は旅行を選べます / 自分の興味と予算に合う。") +
 para("旅行の表") + TRIPS + para("☆大事な日付") + DATES +
 note("〔注〕budget 予算／confirm 確定する"))

q1 = qcard(1, "(1)", "", "( ① ) Each ＋ 単数の名詞",
 prob("文中の（ ① ）に入る語（句）を次のア～エの中から1つ選び、記号で答えなさい。<br>" + en("( ① ) trip offers something special to see and do.") + cho("ア All", "イ A lot of", "ウ Each", "エ Many")) +
 askline("空所のあとの trip（s がない）と offers（s がある）に合う語。") +
 steps([("後ろの名詞と動詞の形を見る。", chunks([("( ① )", "？", 4), ("trip", "s がない＝1つ", 1), ("offers", "s がつく", 1), ("something special", "特別なもの", 0)])),
        "trip も offers も「1つ」のあつかい → 単数の名詞の前に置ける語は <b>Each</b>（それぞれの）。"]) +
 ans("ウ　Each") +
 ox([("ア", "All　全部の（あとは複数 trips）", "×", "形が合わない", "all trips offer"),
     ("イ", "A lot of　たくさんの（あとは複数）", "×", "形が合わない", "a lot of trips"),
     ("ウ", "Each　それぞれの（あとは単数）", "○", "○", "each trip offers"),
     ("エ", "Many　たくさんの（あとは複数）", "×", "形が合わない", "many trips")], head=("", "選択肢の意味", "", "理由")) +
 miss("意味だけで All や Many を選ばない。trip に s がないことを見る。"))

q2 = qcard(2, "(2)", "", "( ② ) 動詞 last（続く）",
 prob("文中の（ ② ）に入る語を次のア～エの中から1つ選び、記号で答えなさい。<br>" + en("The trips ( ② ) 2 to 4 weeks, and the cost depends on the trip.") + cho("ア last", "イ begin", "ウ from", "エ until")) +
 askline("主語 The trips のあとに動詞がない → 空所には<b>動詞</b>が入る。") +
 steps([("文の骨組みを見る。", chunks([("The trips", "主語：旅行は", 1), ("( ② )", "動詞", 4), ("2 to 4 weeks", "2〜4週間", 0)])),
        "from・until は動詞ではない。動詞の last ＝「<b>続く</b>」→「旅行は2〜4週間続く」。"]) +
 ans("ア　last") +
 ox([("ア", "last　続く", "○", "○", "旅行は2〜4週間続く"),
     ("イ", "begin　始まる", "×", "意味が通らない", "「2〜4週間が始まる」にならない"),
     ("ウ", "from　～から", "×", "動詞でない", ""),
     ("エ", "until　～まで", "×", "動詞でない", "")], head=("", "選択肢の意味", "", "理由")) +
 miss("last は「最後の」だけではない。動詞で「（期間）続く」。"))

q3 = qcard(3, "(3)", "", "表：探す英語を決めて行を見つける",
 prob("大型動物の世話をするプログラムを提供しているのはどこですか。次のア～エの中から1つ選び、記号で答えなさい。" + cho("ア Australia", "イ China", "ウ South Africa", "エ Amazon Jungle")) +
 askline("「大型動物」＝ <b>large animals</b> が書いてある行。") +
 link(3, [("大型動物の世話", "", "Help at a safari park with large animals like elephants and rhinos", "ゾウやサイのような大型動物がいるサファリパークで手伝う")]) +
 bub("表の Program Highlights の列を指でたどる。説明文にも help with animals in South Africa とある。") +
 ans("ウ　South Africa") +
 ox([("ア", "Australia", "×", "ない", "羊の農場（sheep farm）"),
     ("イ", "China", "×", "ない", "万里の長城"),
     ("ウ", "South Africa", "○", "○", "large animals like elephants and rhinos"),
     ("エ", "Amazon Jungle", "×", "ない", "ジャングルで過ごすだけ。国の名前でもない")], head=("", "選択肢", "", "×の理由 ／ 表のどこ")) +
 miss("アマゾンには動物がいそう、と想像で選ばない。表に書いてあることで決める。"))

q4 = qcard(4, "(4)", "", "表：2.5 weeks ＝ 2週間と半分",
 prob("フランスへの留学期間はどれくらいですか。次のア～エの中から1つ選び、記号で答えなさい。<br>" + en("ア Less than two weeks　イ More than three weeks　ウ Four weeks　エ Two and a half weeks")) +
 askline("表の <b>France の行</b>と <b>Length の列</b>が交わる所。") +
 link(4, [("フランスへの留学期間", "", "France … 2.5", "2.5週間")]) +
 bub("2.5 ＝ 2 と半分 ＝ <b>two and a half</b>。") +
 ans("エ") +
 ox([("ア", "2週間より少ない", "×", "逆", "2.5 は2より多い"),
     ("イ", "3週間より多い", "×", "逆", "2.5 は3より少ない"),
     ("ウ", "4週間", "×", "ちがう", "4週間は南アフリカ"),
     ("エ", "2週間と半分", "○", "○", "2.5")]) +
 miss("less than ～ ＝ ～より少ない、more than ～ ＝ ～より多い。"))

q5 = qcard(5, "(5)", "", "日付：「選ぶ」＝ Choose の行",
 prob("生徒たちはいつまでに留学先を選ばなくてはなりませんか。次のア～エの中から1つ選び、記号で答えなさい。<br>ア 2025年1月15日　イ 2025年2月1日　ウ 2025年3月1日　エ 2025年5月15日") +
 askline("「選ぶ」＝ <b>choose</b> の☆の行の日付。") +
 link(5, [("選ばなくてはならない", "", "Choose Your Trip: By February 1, 2025 … must choose", "2月1日までに選ばなければならない")]) +
 ans("イ") +
 ox([("ア", "1月15日", "×", "時", "Start Thinking（考え始める）の日"),
     ("イ", "2月1日", "○", "○", "Choose Your Trip: By February 1"),
     ("ウ", "3月1日", "×", "時", "1回目の支払い"),
     ("エ", "5月15日", "×", "時", "荷物をまとめる日")]) +
 miss("1月15日は「考え始める」日。選ぶしめ切りではない。by ＋ 日付 ＝ ～までに。"))

q6 = qcard(6, "(6)", "", "英問英答：How many ～?には「数」で答える",
 prob("次の質問に対する正しい答えを、ア～エの中から1つ選び、記号で答えなさい。<br>" + en("Question: How many payments do students need to make?<br>ア Two payments.　イ March 1, 2025 and April 1, 2025.<br>ウ To confirm their spot on the trip.　エ Each payment is 50%.")) +
 askline("How many ～? ＝「<b>いくつ</b>？」→ 答えは<b>数</b>。支払いは何回か。") +
 link(6, [("How many payments", "何回の支払い？", "pay in two parts", "2回に分けて支払う")]) +
 bub("質問の最初の語で答えの形が決まる。日付（イ）・目的（ウ）・割合（エ）は「いくつ？」の答えにならない。") +
 ans("ア　Two payments.") +
 ox([("ア", "2回の支払い", "○", "○", "in two parts"),
     ("イ", "3月1日と4月1日", "×", "答えの形がちがう", "日付は When の答え"),
     ("ウ", "旅行の席を確定するため", "×", "答えの形がちがう", "目的は Why の答え"),
     ("エ", "1回は50％", "×", "答えの形がちがう", "割合で、回数ではない")]))

q7 = qcard(7, "(7)", "", "英問英答：the last date には「日付」で答える",
 prob("次の質問に対する正しい答えを、ア～エの中から1つ選び、記号で答えなさい。<br>" + en("Question: What is the last date students should pack their luggage and be ready for the trip?<br>ア Clothes, shoes, passports, and personal items.　イ May 15, 2025.<br>ウ Between June 1 and June 5, 2025.　エ After the exact flight dates are shared.")) +
 askline("荷物をまとめる（<b>pack</b>）<b>最後の日</b>（the last date）→ 答えは日付。") +
 link(7, [("pack their luggage", "荷物をまとめる", "Pack Your Bags: By May 15, 2025", "5月15日までに荷物をまとめる")]) +
 ans("イ　May 15, 2025.") +
 ox([("ア", "服、くつ、パスポート、身の回りの物", "×", "答えの形がちがう", "つめる物で、日付ではない"),
     ("イ", "2025年5月15日", "○", "○", "Pack Your Bags: By May 15"),
     ("ウ", "6月1日〜5日", "×", "時", "Flights and Leaving（出発）の日"),
     ("エ", "便の日がわかったあと", "×", "時", "The exact flight dates will be shared later（出発の行）")]) +
 miss("ウの6月は出発の日。「荷物をまとめる」は Pack の行で決める。"))

D2 = dict(n=2, title="案内文（2025年 高校の海外研修旅行）", pt="", head=ASK2 + W2 + P2, qs=[q1, q2, q3, q4, q5, q6, q7])
