# -*- coding: utf-8 -*-
from common import *

ASK2 = asklist([
    (1, "( ① ) members（　）various clubs", "「人」と「クラブ」をつなぐ語"),
    (2, "( ② ) Joining a club（　）students make …", "〈動詞 ＋ 人 ＋ 動詞の原形〉の形"),
    (3, "大学を見学したい生徒にあうクラブ", "クラブの表で university"),
    (4, "2026年4月10日の予定", "日付の表 April 10 の行"),
    (5, "申込書を4月17日までにだれに出す", "Application Deadline の行の to"),
    (6, "部員に初めて会い、活動を始める日", "meet other members / start activities"),
    (7, "文化祭で実演するクラブ（英語の質問）", "クラブの表で perform"),
])

W2 = words([
    ("join", "ジョイン", "入る・参加する"), ("various", "ヴェアリアス", "様々な"), ("focus on ～", "フォウカス", "～に重点をおく"),
    ("tea ceremony", "ティー セレモウニィ", "茶道"), ("calligraphy", "カリグラフィ", "書道"), ("skill", "スキル", "技術"),
    ("application", "アプリケイション", "申し込み"), ("deadline", "デッドライン", "しめ切り"), ("hand in ～", "ハンド イン", "～を提出する"),
    ("home-room teacher", "ホウムルーム", "学級担任"), ("confirm", "コンファーム", "確認する"), ("perform", "パフォーム", "演じる・実演する"),
    ("experiment", "イクスペリメント", "実験"), ("university", "ユーニヴァースィティ", "大学"), ("instrument", "インストゥルメント", "楽器"),
    ("choir", "クワイア", "合唱団"), ("tournament", "トゥアナメント", "大会"), ("foreign guest", "フォーリン ゲスト", "外国からの客"),
])

DATES = mk('<table class="ox" style="margin:0.6mm 0 1mm"><tr><th style="width:30mm">Important Dates</th><th>予定（英語）</th><th style="width:40mm">意味</th></tr>'
 '<tr><td>[[4:April 10, 2026]]</td><td><span class="en">[[4:Club Fair Day – students visit all clubs and ask questions.]]</span></td><td>クラブ紹介フェアの日：全部のクラブを訪れて質問する</td></tr>'
 '<tr><td>[[5:April 17, 2026]]</td><td><span class="en">Application Deadline – students must choose at least one club and [[5:hand in their form to their home-room teacher.]]</span></td><td>申し込みのしめ切り：1つ以上選び、申込書を学級担任に出す</td></tr>'
 '<tr><td>[[6:April 17, 2026]]</td><td><span class="en">[[6:First Club Meeting – students meet other members and start activities.]]</span></td><td>最初のクラブの集まり：部員に会い、活動を始める</td></tr>'
 '<tr><td>June 15, 2026</td><td><span class="en">Mid-Year Check – teachers confirm that students are happy with their clubs.</span></td><td>中間チェック：先生が、生徒がクラブに満足しているか確かめる</td></tr>'
 '<tr><td>September 20, 2026</td><td><span class="en">Cultural Festival – many clubs perform or show their activities.</span></td><td>文化祭：多くのクラブが実演や発表をする</td></tr></table>')

CLUBS = mk('<table class="ox" style="margin:0.6mm 0 1mm"><tr><th>Club Name</th><th>Activity Highlights（主な活動）</th><th>Special Point（特ちょう）</th></tr>'
 '<tr><td>Football Club<br><span class="small">サッカー部</span></td><td><span class="en">Training and practice matches</span><br><span class="small">トレーニングと練習試合</span></td><td><span class="en">Big city tournament in the summer</span><br><span class="small">夏の大きな市の大会</span></td></tr>'
 '<tr><td>[[3:Science Club]]<br><span class="small">科学部</span></td><td><span class="en">Experiments, science fair projects</span><br><span class="small">実験、科学フェアの研究</span></td><td><span class="en">[[3:Chance to visit a university]]</span><br><span class="small">大学を訪れる機会</span></td></tr>'
 '<tr><td>[[7:Tea Ceremony]]<br><span class="small">茶道部</span></td><td><span class="en">Learn traditional Japanese culture</span><br><span class="small">日本の伝統文化を学ぶ</span></td><td><span class="en">[[7:Perform at the school cultural festival]]</span><br><span class="small">学校の文化祭で実演する</span></td></tr>'
 '<tr><td>Music Club<br><span class="small">音楽部</span></td><td><span class="en">Play instruments, sing in a band or choir</span><br><span class="small">楽器、バンドや合唱で歌う</span></td><td><span class="en">End-of-year concert</span><br><span class="small">年末のコンサート</span></td></tr>'
 '<tr><td>English Club<br><span class="small">英会話部</span></td><td><span class="en">Practice speaking and games in English</span><br><span class="small">英語で話す練習とゲーム</span></td><td><span class="en">Chat with foreign guests</span><br><span class="small">外国からの客とおしゃべり</span></td></tr></table>')

P2 = passage("本文（School Club Fair ＝ クラブ紹介フェア）",
 para("本文：来年の春、新入生はクラブに入れる") +
 sl("Next spring, / new high school students / can join school clubs.", "来年の春、 / 高校の新入生は / クラブに入ることができます。") +
 sl("At the School Club Fair, / students can meet / [[1:teachers and members ( ① ) various clubs]].", "クラブ紹介フェアで、 / 生徒は会えます / 様々なクラブ（①）先生や部員に。") +
 sl("Some clubs are for sports, / like football or basketball.", "スポーツのクラブもあります / サッカーやバスケットボールのような。") +
 sl("Others focus on culture, / such as tea ceremony or calligraphy.", "文化に重点をおくクラブもあります / 茶道や書道のような。") +
 sl("There are also clubs / for science, music, / and English conversation.", "クラブもあります / 科学、音楽、 / 英会話の。") +
 sl("[[2:Joining a club ( ② ) students]] / [[2:make new friends,]] / practice teamwork, / and learn skills.", "クラブに入ることは生徒が（②） / 新しい友達を作る / チームワークを練習する / 技術を学ぶ。") +
 sl("Clubs usually meet after school / and sometimes on weekends.", "クラブはふつう放課後に集まり / ときどき週末にも集まります。") +
 para("日付の表：Important Dates（大事な日付）") + DATES +
 para("クラブの表") + CLUBS +
 '<div class="note2">〔注〕various 様々な／Application 申し込み／confirm 確認する</div>')

q1 = qcard(1, "(1)", "", "( ① ) 人とクラブをつなぐ前置詞",
 prob("文中の ( ① ) に最も適する語を次のア～エの中から1つ選び、記号で答えなさい。<br><span class='en'>… students can meet teachers and members ( ① ) various clubs.</span><br><span class='ch'>ア from</span><span class='ch'>イ to</span><span class='ch'>ウ by</span><span class='ch'>エ on</span>") +
 askline("「先生や部員」と「様々なクラブ」をつなぐ語。") +
 link(1, [("members ( ① ) various clubs", "様々なクラブ（　）部員", "人 ＋ from ～", "～から来た人（例 a student from Japan）", "→", "問題の言葉", "使う形")]) +
 bub("フェアには、それぞれのクラブ<b>から来た</b>先生や部員がいる → from。") +
 ans("ア　from") +
 ox([("ア", "from　様々なクラブから来た部員", "○", "○", "人 ＋ from ～"),
     ("イ", "to　様々なクラブへの部員", "×", "意味が通らない", ""),
     ("ウ", "by　様々なクラブによって部員", "×", "意味が通らない", ""),
     ("エ", "on　様々なクラブの上の部員", "×", "意味が通らない", "")], head=("", "入れたときの意味", "", "理由")))

q2 = qcard(2, "(2)", "", "( ② ) help ＋ 人 ＋ 動詞の原形",
 prob("文中の ( ② ) に最も適する語を次のア～エの中から1つ選び、記号で答えなさい。<br><span class='en'>Joining a club ( ② ) students make new friends, practice teamwork, and learn skills.</span><br><span class='ch'>ア lets</span><span class='ch'>イ helps</span><span class='ch'>ウ makes</span><span class='ch'>エ teaches</span>") +
 askline("空所のあとが〈人（students）＋ 動詞の原形（make）〉。この形を作り、意味が合う動詞。") +
 steps([("文の骨組みを見る。", chunks([("Joining a club", "主語：クラブに入ること", 1), ("( ② )", "動詞", 4), ("students", "人", 2), ("make new friends …", "動詞の原形", 3)])),
        "〈動詞 ＋ 人 ＋ 動詞の原形〉を作れるのは lets・helps・makes。teaches は作れない。",
        "意味でしぼる：クラブは友達づくりや練習の「<b>助けになる</b>」→ helps。"], cap="答えの見つけ方") +
 ans("イ　helps") +
 ox([("ア", "lets　友達を作らせてあげる（許す）", "×", "意味が合わない", "「許可」の意味になる"),
     ("イ", "helps　友達を作るのを手伝う", "○", "○", "help ＋ 人 ＋ 動詞の原形"),
     ("ウ", "makes　むりに友達を作らせる", "×", "意味が合わない", "「強制」の意味になる"),
     ("エ", "teaches　教える", "×", "形が合わない", "teach ＋ 人 ＋ 動詞の原形 の形はない")], head=("", "入れたときの意味", "", "理由")) +
 miss("すぐ後ろの make new friends の make につられて makes を選ばない。"))

q3 = qcard(3, "(3)", "", "表：探す英語を決めて行を見つける",
 prob("大学を見学したいと考えている生徒にあうクラブはどこですか。次のア～エの中から1つ選び、記号で答えなさい。<br><span class='ch'>ア サッカー部</span><span class='ch'>イ 吹奏楽部</span><span class='ch'>ウ 英会話部</span><span class='ch'>エ 科学部</span>") +
 askline("「大学」＝ <b>university</b> が書いてあるクラブ。") +
 link(3, [("大学を見学したい", "", "Chance to visit a university", "大学を訪れる機会（Science Club の行）")]) +
 bub("クラブの表の <b>Special Point の列</b>を上から指でたどり、university をさがす。") +
 ans("エ　科学部") +
 ox([("ア", "サッカー部（Football Club）", "×", "ない", "Big city tournament（夏の大会）"),
     ("イ", "吹奏楽部（Music Club）", "×", "ない", "End-of-year concert（年末のコンサート）"),
     ("ウ", "英会話部（English Club）", "×", "ない", "Chat with foreign guests"),
     ("エ", "科学部（Science Club）", "○", "○", "Chance to visit a university")], head=("", "選択肢", "", "×の理由 ／ 表のどこ")))

q4 = qcard(4, "(4)", "", "日付：April 10 の行を読む",
 prob("2026年4月10日に予定されていることは何ですか。次のア～エの中から1つ選び、記号で答えなさい。<br>ア 新入生が顧問の先生に会う。　イ 新入生がチームワークや技術を習得する。<br>ウ 新入生がクラブを訪れて質問する。　エ 先生が新入生の様子を確認する。") +
 askline("日付の表で <b>April 10</b> の行に書いてあること。") +
 link(4, [("2026年4月10日", "", "April 10, 2026: Club Fair Day – students visit all clubs and ask questions.", "生徒は全部のクラブを訪れて質問する")]) +
 ans("ウ") +
 ox([("ア", "顧問の先生に会う", "×", "ない", "April 10 の行に teacher はない"),
     ("イ", "チームワークや技術を習得する", "×", "時", "本文（クラブに入ると身につくこと）"),
     ("ウ", "クラブを訪れて質問する", "○", "○", "visit all clubs and ask questions"),
     ("エ", "先生が新入生の様子を確認", "×", "時", "June 15 の Mid-Year Check")]) +
 miss("エは表にあるが日付がちがう（6月15日）。選択肢の内容だけでなく、日付の行を必ず確かめる。"))

q5 = qcard(5, "(5)", "", "日付：「だれに」出すかは to のあと",
 prob("新入生は申込書を4月17日までに誰に提出する必要がありますか。次のア～エの中から1つ選び、記号で答えなさい。<br><span class='ch'>ア 自分の両親</span><span class='ch'>イ クラブの部長</span><span class='ch'>ウ 学級担任</span><span class='ch'>エ 顧問の先生</span>") +
 askline("申込書（form）を<b>だれに</b>出すか。Application Deadline（しめ切り）の行。") +
 link(5, [("申込書を提出する", "だれに？", "hand in their form to their home-room teacher", "申込書を学級担任に提出する")]) +
 bub("hand in ～ ＝「～を提出する」。だれに出すかは <b>to のあと</b>：their home-room teacher ＝ 学級担任。") +
 ans("ウ　学級担任") +
 ox([("ア", "自分の両親", "×", "人", "parents は出てこない"),
     ("イ", "クラブの部長", "×", "人", "本文にない"),
     ("ウ", "学級担任", "○", "○", "to their home-room teacher"),
     ("エ", "顧問の先生", "×", "人", "クラブの先生ではなく学級担任")]) +
 miss("「クラブの申込書だから顧問の先生」と考えない。本文に書いてある人を選ぶ。"))

q6 = qcard(6, "(6)", "", "日付：同じ日に予定が2つある",
 prob("新入生がクラブの部員に初めて会い、活動を始めるのはいつですか。次のア～エの中から1つ選び、記号で答えなさい。<br><span class='ch'>ア 4月17日</span><span class='ch'>イ 6月15日</span><span class='ch'>ウ 新入生が決められる。</span><span class='ch'>エ 部活により異なる。</span>") +
 askline("「部員に会う」＝ meet other members、「活動を始める」＝ start activities の行の日付。") +
 link(6, [("部員に初めて会い、活動を始める", "", "First Club Meeting – students meet other members and start activities.", "最初の集まり：部員に会い、活動を始める（April 17）")]) +
 bub("April 17 は<b>2行</b>ある。しめ切りの日と、最初の集まりの日が同じ。") +
 ans("ア　4月17日") +
 ox([("ア", "4月17日", "○", "○", "April 17, 2026: First Club Meeting"),
     ("イ", "6月15日", "×", "時", "Mid-Year Check（中間チェック）"),
     ("ウ", "新入生が決められる", "×", "ない", "日付は決まっている"),
     ("エ", "部活により異なる", "×", "ない", "全員同じ日")]))

q7 = qcard(7, "(7)", "", "英問英答：Which club ～?",
 prob("<span class='en'>Which club performs at the school cultural festival?</span><br><span class='en'>ア Football Club.　イ Tea Ceremony Club.　ウ Music Club.　エ English Club.</span>") +
 askline("どのクラブが学校の<b>文化祭で実演する</b>か。探す英語は perform と cultural festival。") +
 link(7, [("performs at the school cultural festival", "文化祭で実演する", "Tea Ceremony … Perform at the school cultural festival", "茶道部の Special Point")]) +
 ans("イ　Tea Ceremony Club.") +
 ox([("ア", "Football Club.　サッカー部", "×", "ない", "夏の大会"),
     ("イ", "Tea Ceremony Club.　茶道部", "○", "○", "Perform at the school cultural festival"),
     ("ウ", "Music Club.　音楽部", "×", "時", "End-of-year concert（年末のコンサート）"),
     ("エ", "English Club.　英会話部", "×", "ない", "Chat with foreign guests")]) +
 miss("「演奏」と考えて音楽部を選ばない。音楽部の発表は年末のコンサート。"))

D2 = dict(n=2, title="案内文（School Club Fair）", pt="", head=ASK2 + W2 + P2, qs=[q1, q2, q3, q4, q5, q6, q7])
