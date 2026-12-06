# -*- coding: utf-8 -*-
from common import *

ASK2 = asklist([
    (1, "the special excursion for students（ ① ）Japanese history", "students を後ろから説明する形"),
    (2, "奈良の旅行に参加できるのはだれ", "can apply for the trip"),
    (3, "30人より多く応募があったときの選び方", "If there are more than 30 …"),
    (4, "the end of this month（ ② ）の日にち", "案内の右上の日付"),
    (5, "8 p.m.（ ③ ）Kumagaya Station", "4 p.m. Leave Nara Station のあと"),
    (6, "おみやげを買える日", "Free time と Shopping time"),
    (7, "How is Thursday different from the other days?", "4日間を同じ項目でくらべる"),
])

W2 = words([
    ("excursion", "イクスカージョン", "修学旅行"), ("be interested in ～", "インタレスティド", "～に興味がある"), ("grade", "グレイド", "学年"),
    ("apply for ～", "アプライ", "～に申しこむ"), ("homeroom teacher", "ホウムルーム", "担任の先生"), ("maximum", "マクシマム", "最大の"),
    ("available", "アヴェイラブル", "利用できる"), ("by ～", "バイ", "～までに"), ("application", "アプリケイション", "申しこみ"),
    ("lottery", "ラタリィ", "抽選"), ("leave", "リーヴ", "出発する"), ("arrive at ～", "アライヴ", "～に着く"),
    ("feed", "フィード", "えさをやる"), ("free time", "フリー タイム", "自由時間"), ("treasure hunt", "トレジャ ハント", "宝さがし"),
    ("reach", "リーチ", "～に着く"), ("cost", "コースト", "費用"), ("share", "シェア", "いっしょに使う"),
])

def cell(*xs):
    return "<br>".join(xs)

TABLE = mk('<table class="ox" style="margin:0.6mm 0 1mm"><tr><th>Monday, Sep 26（月）</th><th>Tuesday, Sep 27（火）</th><th>Wednesday, Sep 28（水）</th><th>Thursday, Sep 29（木）</th></tr><tr>'
 '<td>' + cell("8 a.m. Leave Kumagaya Station (Shinkansen)", "12 p.m. Arrive at Nara Station", "1 p.m. Lunch", "2 p.m. Nara Park and feed deer", "4 p.m. Go to the hotel") + '</td>'
 '<td>' + cell("10 a.m. Nara National Museum", "12 p.m. Class photos", "1 p.m. Lunch", "2 p.m. Visit Tōdai-ji Temple", "4 p.m. Crawl through Buddha's Nostril") + '</td>'
 '<td>' + cell("10 a.m. Kasuga Taisha Shrine", "[[6:11 a.m. Free time]]", "1 p.m. Lunch", "2 p.m. Treasure Hunt around Nara Park", "4 p.m. Green Tea party") + '</td>'
 '<td>' + cell("[[7:9 a.m.]] Hōryū-ji Temple", "[[7:2 p.m. Lunch]]", "[[6:3 p.m. Shopping time]]", "[[5:4 p.m. Leave Nara Station]]", "[[5:8 p.m. ( ③ ) Kumagaya Station]]") + '</td>'
 '</tr></table><div class="small" style="color:#555">表の訳：Leave 出発／Arrive at 到着／feed deer 鹿にえさをやる／Class photos クラス写真／Crawl through Buddha\'s Nostril 大仏殿の柱のくぐり抜け／Free time 自由時間／Treasure Hunt 宝さがし／Green Tea party お茶会／Shopping time 買い物の時間</div>')

P2 = passage("本文（Seitoku Excursion to Nara ＝ 成徳 奈良への修学旅行のお知らせ）",
 sl("[[4:May 6 (Fri)]] / Seitoku Excursion to Nara", "5月6日（金） / 成徳 奈良への修学旅行") +
 sl("This year, / [[1:the special excursion for students ( ① ) Japanese history]] / will go to Nara.", "今年、 / 日本史に（①）生徒のための特別な旅行は / 奈良に行きます。") +
 sl("[[2:Any student from Grades 1-3]] / [[2:can apply for the trip.]]", "1〜3年のどの生徒でも / この旅行に申しこめます。") +
 sl("Please write your name and class number below / if you are interested.", "下に名前とクラス番号を書いてください / 興味があれば。") +
 sl("Give it to your homeroom teacher first.", "まず担任の先生にわたしてください。") +
 para("Date and Time: September 26 (Mon) to September 29 (Thu)（日時：9月26日（月）〜9月29日（木））") +
 sl("❖ There is a maximum number of spaces available. / Only 30 students can go.", "❖ 参加できる人数には上限があります。 / 30人しか行けません。") +
 sl("❖ You will need to apply / [[4:by the end of this month ( ② ).]]", "❖ 申しこむ必要があります / 今月の終わり（②）までに。") +
 sl("❖ [[3:If there are more than 30 student applications,]] / [[3:a lottery will be used to choose names.]]", "❖ 生徒の申しこみが30より多ければ、 / 名前を選ぶのに抽選を使います。") +
 para("Schedule（スケジュール表）") + TABLE +
 sl("❖ The final cost of the excursion / will be announced on May 30.", "❖ 旅行の最終的な費用は / 5月30日に発表されます。") +
 sl("❖ 4-5 students will share a bedroom.", "❖ 4〜5人で1つの寝室を使います。") +
 sl("❖ There will be special homework for the trip.", "❖ 旅行のための特別な宿題があります。") +
 note("〔注〕excursion 修学旅行／apply for ～に申し込む／maximum 最大の／available 利用できる／application 申込み／lottery 抽選／share 一緒に使う"))

def Q(n, ttl, jq, chs, body):
    return qcard(n, f"({n})", "", ttl, prob(jq + "次のア～エの中から1つ選び、記号で答えなさい。<br>" + en(chs)) + body)

q1 = Q(1, "名詞 ＋ interested in ～（～に興味がある名詞）", "文中の（ ① ）に入る語（句）を",
 "This year, the special excursion for students ( ① ) Japanese history will go to Nara.<br>ア interested　イ interesting　ウ are interesting　エ interested in",
 askline("students（生徒）と Japanese history（日本史）をつなぐ形。") +
 steps([("文の骨組みを見る。動詞は will go。", chunks([("the special excursion", "特別な旅行は", 0), ("for students", "生徒のための", 1), ("( ① ) Japanese history", "日本史に？", 4), ("will go to Nara", "奈良に行く", 0)])),
        "空所から history までは students を<b>後ろから説明</b>するまとまり。「日本史に興味がある生徒」にする。",
        ("be interested in ～ の be がなくなった形。", chunks([("students", "生徒", 1), ("interested in", "～に興味がある", 4), ("Japanese history", "日本史", 2)]))]) +
 ans("エ　interested in") +
 ox([("ア", "interested", "×", "形が合わない", "in がないと history につながらない"),
     ("イ", "interesting　おもしろい", "×", "意味が合わない", "生徒が「おもしろい」になる"),
     ("ウ", "are interesting", "×", "形が合わない", "動詞が2つになる（will go がある）"),
     ("エ", "interested in", "○", "○", "名詞 ＋ interested in ～")], head=("", "選択肢", "", "理由")) +
 miss("「人が興味をもつ」は interested、「ものがおもしろい」は interesting。"))

q2 = Q(2, "説明文：Any student（どの生徒でも）", "奈良の旅行に参加できるのは誰ですか。",
 "ア 1年生から3年生までのすべての生徒　イ 1年生から3年生までの奈良へ行ったことのない生徒<br>ウ 日本史の授業を選択している生徒　エ 4〜5人のグループで応募する生徒",
 askline("旅行に<b>申しこめる</b>人。「申しこむ」＝ <b>apply for</b>。") +
 link(2, [("1年生から3年生までのすべての生徒", "", "Any student from Grades 1-3 can apply for the trip.", "1〜3年のどの生徒でも申しこめる")]) +
 bub("any ＝「どの～でも」。grade ＝ 学年。条件は何もついていない。") +
 ans("ア") +
 ox([("ア", "1〜3年のすべての生徒", "○", "○", "Any student from Grades 1-3"),
     ("イ", "奈良へ行ったことのない生徒", "×", "ない", "そんな条件はない"),
     ("ウ", "日本史の授業を選んでいる生徒", "×", "ない", "授業の話は出てこない"),
     ("エ", "4〜5人のグループで応募する生徒", "×", "ちがう", "4〜5人は寝室を使う人数")]))

q3 = Q(3, "❖の注意：If（もし～なら）の文", "30人以上の応募があった場合、参加する生徒はどのように選びますか。",
 "ア 担任の先生が生徒を選ぶ　イ 抽選で30名の生徒を選ぶ<br>ウ 日本史に詳しい知識を持つ生徒を選ぶ　エ 特別な宿題を提出した生徒を選ぶ",
 askline("30人より<b>多く</b>申しこみがあったときの<b>選び方</b>。") +
 link(3, [("抽選で選ぶ", "", "If there are more than 30 student applications, a lottery will be used to choose names.", "申しこみが30より多ければ、名前を選ぶのに抽選を使う")]) +
 bub("lottery ＝ 抽選（くじ引き）。注を見る。more than 30 ＝ 30より多い。") +
 ans("イ") +
 ox([("ア", "担任の先生が選ぶ", "×", "ちがう", "担任にはまず用紙をわたすだけ"),
     ("イ", "抽選で30名を選ぶ", "○", "○", "a lottery will be used"),
     ("ウ", "日本史に詳しい生徒を選ぶ", "×", "ない", "本文にない"),
     ("エ", "特別な宿題を出した生徒を選ぶ", "×", "時", "宿題は旅行のためのもの")]))

q4 = Q(4, "「今月」は何月か ＝ 案内を出した日", "文中の（ ② ）に入る最も適切な日にちを",
 "ア May 6　イ May 31　ウ Sep 1　エ Sep 30",
 askline("the end of this month（<b>今月の終わり</b>）の日にち。") +
 steps([("「今月」が何月かを決める。", chunks([("May 6 (Fri)", "案内を出した日 ＝ 5月6日", 4)])),
        "今月 ＝ <b>5月</b>。5月は31日まで → 今月の終わり ＝ <b>May 31</b>。"]) +
 ans("イ　May 31") +
 ox([("ア", "5月6日", "×", "ちがう", "案内を出した日（月の終わりではない）"),
     ("イ", "5月31日", "○", "○", "this month ＝ 5月の終わり"),
     ("ウ", "9月1日", "×", "時", "9月は旅行の月"),
     ("エ", "9月30日", "×", "時", "9月は旅行の月")]) +
 miss("旅行がある9月の日付を選ばない。this month（今月）は案内を出した月。"))

q5 = Q(5, "reach ＋ 場所（～に着く）", "文中の（ ③ ）に入る語（句）を",
 "4 p.m. Leave Nara Station　8 p.m. ( ③ ) Kumagaya Station<br>ア Reach　イ Finish　ウ Change　エ Get on",
 askline("奈良駅を出発した4時間後に、熊谷駅で<b>何をするか</b>。") +
 steps([("前の予定から考える。", chunks([("4 p.m. Leave Nara Station", "奈良駅を出発", 0), ("→", "", 0), ("8 p.m. ( ③ ) Kumagaya Station", "熊谷駅に？", 4)])),
        "初日は 8 a.m. Leave Kumagaya Station（熊谷駅を出発）。最後は熊谷駅に<b>もどって着く</b>。",
        "「着く」＝ <b>reach</b>。後ろにすぐ場所を置く（reach to にしない）。"]) +
 ans("ア　Reach") +
 ox([("ア", "Reach　～に着く", "○", "○", "reach ＝ arrive at ＝ get to"),
     ("イ", "Finish　～を終える", "×", "意味が合わない", ""),
     ("ウ", "Change　～を変える", "×", "意味が合わない", ""),
     ("エ", "Get on　（乗り物に）乗る", "×", "意味が合わない", "帰ってきてから乗るのはおかしい")], head=("", "選択肢の意味", "", "理由")))

q6 = Q(6, "表：買い物ができる時間を探す", "生徒は、いつお土産を買うことができますか。",
 "ア 火曜日と水曜日　イ 水曜日と木曜日　ウ 月曜日と火曜日　エ 4日間いつでも買える",
 askline("おみやげを<b>買える</b>時間がある日。表から Free time（自由時間）と Shopping time（買い物の時間）を探す。") +
 tbl(("日", "時間", "予定"), [("月", "－", "自由時間・買い物なし"), ("火", "－", "自由時間・買い物なし"),
     (">水", "11 a.m.", "Free time（自由時間）"), (">木", "3 p.m.", "Shopping time（買い物の時間）")]) +
 ans("イ") +
 ox([("ア", "火曜日と水曜日", "×", "一部", "火曜日は買い物の時間がない"),
     ("イ", "水曜日と木曜日", "○", "○", "Free time ＋ Shopping time"),
     ("ウ", "月曜日と火曜日", "×", "ちがう", "どちらも自由時間がない"),
     ("エ", "4日間いつでも", "×", "ちがう", "月・火はない")]))

q7 = qcard(7, "(7)", "", "4日間を同じ項目でくらべる",
 prob("次の質問に対する正しい答えをア～エの中から1つ選び、記号で答えなさい。<br>" + en("How is Thursday different from the other days?<br>ア They will catch a train.　イ They will go to a temple.<br>ウ Lunch is an hour later.　エ It starts earlier than the other days.")) +
 askline("木曜日が<b>ほかの日とちがう</b>ところ。be different from ～ ＝ ～とちがう。") +
 tbl(("日", "最初の予定", "Lunch", "電車", "お寺（Temple）"), [("月", "8 a.m.", "1 p.m.", "○ 新幹線", "－"), ("火", "10 a.m.", "1 p.m.", "－", "○ 東大寺"),
     ("水", "10 a.m.", "1 p.m.", "－", "－（春日大社は神社）"), (">木", "9 a.m.", "2 p.m.", "○", "○ 法隆寺")]) +
 bub("木曜日<b>だけ</b>ちがうのは昼食。ほかの日は 1 p.m.、木曜日は 2 p.m. → <b>1時間おそい</b>。") +
 ans("ウ") +
 ox([("ア", "電車に乗る", "×", "一部", "月曜日も電車（新幹線）"),
     ("イ", "お寺に行く", "×", "一部", "火曜日も東大寺"),
     ("ウ", "昼食が1時間おそい", "○", "○", "2 p.m. Lunch（ほかは 1 p.m.）"),
     ("エ", "ほかの日より早く始まる", "×", "ちがう", "月曜日の 8 a.m. のほうが早い")], head=("", "選択肢の意味", "", "×の理由 ／ 表のどこ")) +
 miss("木曜日にもあるだけでは「ちがい」にならない。ほかの日にないことを選ぶ。"))

D2 = dict(n=2, title="案内文（成徳 奈良への修学旅行）", pt="", head=ASK2 + W2 + P2, qs=[q1, q2, q3, q4, q5, q6, q7])
