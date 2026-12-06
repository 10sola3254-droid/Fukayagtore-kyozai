# -*- coding: utf-8 -*-
from common import *

ASK2 = asklist([
    (1, "choose（ ① ）sports events", "choose のあと、名詞の前"),
    (2, "大会に参加するのは何チーム", "There will be ～ teams"),
    (3, "種目を選んだあと、何をする", "説明文の手順の順番"),
    (4, "Color one circle black in each（ ② ）", "すぐ前の文 each box"),
    (5, "（ ③ ）用紙を出すしめ切りの日", "this Friday と案内の日付"),
    (6, "1チームの人数が一番多い種目", "種目名の横の数字"),
    (7, "What do you have to bring to Sports Day?", "Don't forget to bring it"),
])

W2 = words([
    ("take place", "テイク プレイス", "行われる"), ("choose", "チューズ", "選ぶ"), ("take part in ～", "テイク パート", "～に参加する"),
    ("event", "イヴェント", "種目"), ("grade", "グレイド", "学年"), ("be made of ～", "メイド アヴ", "～で作られている"),
    ("table", "テイブル", "表"), ("box", "バックス", "枠"), ("circle", "サークル", "丸"),
    ("homeroom teacher", "ホウムルーム", "担任の先生"), ("form", "フォーム", "用紙"), ("application", "アプリケイション", "申し込み"),
    ("lottery", "ラタリィ", "くじ引き"), ("announce", "アナウンス", "発表する"), ("final", "ファイナル", "最終の"),
    ("place", "プレイス", "（チームに）入れる"), ("forget", "フォゲット", "忘れる"), ("bring", "ブリング", "持ってくる"),
])

TABLE = mk('<table class="ox" style="margin:0.6mm 0 1mm"><tr><th>Event（種目）</th><th>1<br>(8:55~10:45)</th><th>2<br>(10:55~12:45)</th><th>Lunch<br>(12:45~1:25)</th><th>3<br>(1:30~3:20)</th></tr>'
 '<tr><td>Softball <b>(10)</b></td><td>◎</td><td>◎</td><td></td><td>◎</td></tr>'
 '<tr><td>[[6:Football (11)]]</td><td>◎</td><td>◎</td><td></td><td>◎</td></tr>'
 '<tr><td>Basketball <b>(5)</b></td><td>◎</td><td>◎</td><td></td><td>◎</td></tr>'
 '<tr><td>Dodgeball <b>(10)</b></td><td>◎</td><td>◎</td><td></td><td>◎</td></tr></table>'
 '<div class="small" style="color:#555">（　）の数字＝1チームの人数。問題用紙では◎の位置がわかりにくいため、ここでは各種目の行に◎を3つならべています。</div>')

P2 = passage("本文（Seitoku Sports Day ＝ 成徳スポーツ大会のお知らせ）",
 sl("[[5:Oct 2 (Wed)]] / Seitoku Sports Day!", "10月2日（水） / 成徳スポーツ大会！") +
 sl("This year, / our special school sports day / will take place in the school.", "今年、 / 特別な学校のスポーツ大会が / 学校で行われます。") +
 sl("[[1:You can choose ( ① ) sports events]] / you would like to take part in.", "（①）種目を選べます / 参加したい。") +
 sl("[[2:There will be three teams]] / [[2:made of all students]] / [[2:in high school grades 1-3.]]", "3つのチームがあります / 全生徒で作られた / 高校1〜3年の。") +
 sl("The three teams are / Red, White and Blue.", "3つのチームは / 赤・白・青です。") +
 sl("Look at the events / in the table below / [[3:and choose which ones you want to take part in.]]", "種目を見て / 下の表の / 参加したいものを選びなさい。") +
 sl("[[4:You can choose one from each box.]]", "それぞれの枠から1つ選べます。") +
 sl("[[4:Color one circle black in each ( ② ).]]", "それぞれの（②）の丸を1つ黒くぬりなさい。") +
 sl("[[3:Write your name and class name below.]]", "下に名前とクラス名を書きなさい。") +
 sl("[[3:Then, give it to your homeroom teacher]] / [[5:by this Friday.]]", "そして、それを担任の先生にわたしなさい / 今週の金曜日までに。") +
 para("Date and Time: Wednesday, October 16（日時：10月16日水曜日）") +
 sl("❖ Choose one event from each box. / Each event will have four teams.", "❖ それぞれの枠から1つ種目を選ぶ。 / 各種目には4チームが出る。") +
 sl("❖ [[6:The number next to the event name]] / [[6:shows how many people are in one team.]]", "❖ 種目名の横の数字は / 1チームの人数を表す。") +
 sl("❖ You will need to give this form to your teacher / by ( ③ ).", "❖ この用紙を先生にわたす必要がある / （③）までに。") +
 sl("❖ If there are more than student applications for an event, / a lottery will be used / to choose names for each event.", "❖ 種目への生徒の申し込みが多すぎたら / くじ引きを使う / 各種目の名前を決めるために。") +
 para("Schedule（スケジュール表）") + TABLE +
 sl("❖ The final places for each event / will be announced on Monday, October 7.", "❖ 各種目の最終的な配置は / 10月7日月曜日に発表される。") +
 sl("❖ You will be placed in one of the three color teams / before Sports Day.", "❖ 3つの色のチームのどれかに入る / 大会の前に。") +
 sl("❖ [[7:You will be given your own special colored T-shirt]] / before Sports Day.", "❖ 自分専用の色つきTシャツがわたされる / 大会の前に。") +
 sl("[[7:Don't forget to bring it]] / to Sports Day!", "持ってくるのを忘れないで / 大会に！") +
 note("〔注〕application 申し込み／lottery くじ引き"))

def Q(n, ttl, jq, chs, body):
    return qcard(n, f"({n})", "", ttl, prob(jq + "次のア～エの中から1つ選び、記号で答えなさい。<br>" + en(chs)) + body)

q1 = Q(1, "( ① ) choose which ～（どの～かを選ぶ）", "文中の（ ① ）に入る語を", "You can choose ( ① ) sports events you would like to take part in.<br>ア which　イ who　ウ when　エ how",
 askline("choose（選ぶ）のあと、名詞 sports events の前に置ける語。") +
 steps([("空所の前後を見る。", chunks([("choose", "選ぶ", 0), ("( ① )", "どの？", 4), ("sports events", "スポーツの種目", 1), ("you would like to take part in", "参加したい", 0)])),
        "「<b>どの</b>種目に参加したいかを選べる」が自然。名詞の前に置いて「どの～」となるのは <b>which</b>。"]) +
 ans("ア　which") +
 ox([("ア", "which　どの", "○", "○", "which ＋ 名詞 ＝ どの～"),
     ("イ", "who　だれ", "×", "意味が合わない", "種目は人ではない"),
     ("ウ", "when　いつ", "×", "意味が合わない", ""),
     ("エ", "how　どのように", "×", "意味が合わない", "")], head=("", "選択肢の意味", "", "理由")))

q2 = Q(2, "説明文：チームの数を読む", "スポーツ大会に参加するのは何チームですか。",
 "ア Three teams from each grade　イ Three teams from grades 1-3<br>ウ Red, White and Blue teams from each grade　エ Four teams from grades 1-3",
 askline("大会のチームの数と、どの学年で作るか。") +
 link(2, [("Three teams from grades 1-3", "1〜3年から3チーム", "There will be three teams made of all students in high school grades 1-3.", "高校1〜3年の全生徒で作った3チームがある")]) +
 bub("made of ～ ＝「～で作られた」。1〜3年<b>全員で</b>3チーム。from each grade（学年ごと）だと全部で9チームになる。") +
 ans("イ") +
 ox([("ア", "各学年から3チーム", "×", "ちがう", "学年ごとではない"),
     ("イ", "1〜3年から3チーム", "○", "○", "three teams made of all students in grades 1-3"),
     ("ウ", "各学年から赤・白・青", "×", "ちがう", "学年ごとではない"),
     ("エ", "1〜3年から4チーム", "×", "ちがう", "大会のチームは three teams")]) +
 '<div class="note2">※❖の注意には Each event will have four teams.（各種目に4チーム）ともありますが、学校の解答はイです。</div>')

q3 = Q(3, "説明文：選んだあとの手順を順番に読む", "参加したい種目を選んだあと、何をする必要がありますか。",
 "ア To tell your homeroom teacher by this Friday　イ To write the name of the event you chose<br>ウ To color all the circles in black　エ To give the form to the teacher",
 askline("種目を選んだ<b>あとの手順</b>。") +
 tbl(("順番", "英文", "すること"), [("1", "choose which ones you want to take part in", "種目を選ぶ"), ("2", "Color one circle black in each ( ② )", "丸を1つ黒くぬる"),
     ("3", "Write your name and class name", "名前とクラスを書く"), (">4", "give it to your homeroom teacher", "担任の先生に用紙をわたす")]) +
 bub("it は「この用紙」（❖ give this form to your teacher）。用紙をわたす → エ。") +
 ans("エ") +
 ox([("ア", "今週の金曜日までに担任に伝える", "×", "ちがう", "tell（伝える）ではなく、用紙を give（わたす）"),
     ("イ", "選んだ種目名を書く", "×", "ちがう", "書くのは名前とクラス。種目は丸をぬる"),
     ("ウ", "丸を全部黒くぬる", "×", "逆", "one circle（1つだけ）"),
     ("エ", "用紙を先生にわたす", "○", "○", "give it to your homeroom teacher")]))

q4 = Q(4, "( ② ) 前の文と同じ語を入れる", "文中の（ ② ）に入る語（句）を", "Color one circle black in each ( ② ).<br>ア event　イ box　ウ schedule　エ name and class",
 askline("すぐ<b>前の文</b>と同じ言い方をくり返している。") +
 link(4, [("in each ( ② )", "それぞれの（　）で", "You can choose one from each box.", "それぞれの枠から1つ選べる")]) +
 bub("「それぞれの<b>枠</b>から1つ選ぶ」→「それぞれの<b>枠</b>の丸を1つぬる」。box ＝ 表の◎がならぶ枠。") +
 ans("イ　box") +
 ox([("ア", "event　種目", "×", "意味が合わない", "種目ごとに1つぬると全種目に出ることになる"),
     ("イ", "box　枠", "○", "○", "前の文 each box"),
     ("ウ", "schedule　予定表", "×", "意味が合わない", "表は1つ"),
     ("エ", "name and class　名前とクラス", "×", "意味が合わない", "丸をぬる所ではない")], head=("", "選択肢の意味", "", "理由")))

q5 = Q(5, "( ③ ) 「今週の金曜日」は何日か", "文中の（ ③ ）に入る最も適切な日にちを", "ア Friday, October 11　イ Wednesday, October 16<br>ウ Friday, October 4　エ Wednesday, October 2",
 askline("用紙を出すしめ切り（<b>this Friday</b>）は何日か。") +
 link(5, [("by ( ③ )", "（③）までに", "give it to your homeroom teacher by this Friday", "今週の金曜日までに担任にわたす")]) +
 steps([("お知らせの日付は Oct 2 (Wed)（10月2日水曜日）。そこから数える。",
         chunks([("10/2", "水（お知らせ）", 0), ("10/3", "木", 0), ("10/4", "金", 4)]))], cap="数え方") +
 ans("ウ　Friday, October 4") +
 ox([("ア", "10月11日（金）", "×", "時", "次の週の金曜日"),
     ("イ", "10月16日（水）", "×", "時", "大会の日"),
     ("ウ", "10月4日（金）", "○", "○", "10月2日（水）の週の金曜日"),
     ("エ", "10月2日（水）", "×", "時", "お知らせの日")]) +
 miss("大会の日（10月16日）や次の週の金曜日（10月11日）を選ばない。「今週の」金曜日を数える。"))

q6 = Q(6, "表：数字の意味を確かめてからくらべる", "チームの人数が一番多い種目は何ですか。", "ア dodgeball　イ football　ウ softball　エ basketball",
 askline("1チームの人数が<b>一番多い</b>種目。") +
 link(6, [("チームの人数", "", "The number next to the event name shows how many people are in one team.", "種目名の横の数字は1チームの人数")]) +
 tbl(("種目", "1チームの人数"), [("Softball", "10"), (">Football", "11"), ("Basketball", "5"), ("Dodgeball", "10")]) +
 ans("イ　football") +
 ox([("ア", "dodgeball", "×", "少ない", "10人"), ("イ", "football", "○", "○", "11人"),
     ("ウ", "softball", "×", "少ない", "10人"), ("エ", "basketball", "×", "少ない", "5人")], head=("", "種目", "", "人数")))

q7 = Q(7, "英問英答：bring（持ってくる）を探す", "次の質問に対する正しい答えを、", "What do you have to bring to Sports Day?<br>ア Your team color.　イ Your lunch box.<br>ウ Your team colored T-shirt.　エ The schedule sheet with your name and class.",
 askline("大会に<b>持ってくる</b>（bring）もの。") +
 link(7, [("bring to Sports Day", "大会に持ってくる", "your own special colored T-shirt … Don't forget to bring it", "自分の色つきTシャツ … 忘れずに持ってきて")]) +
 bub("it ＝ 前の文の T-shirt。Don't forget to ～ ＝「忘れずに～しなさい」。") +
 ans("ウ") +
 ox([("ア", "チームの色", "×", "ちがう", "色は持ってくる物ではない"),
     ("イ", "お弁当箱", "×", "ない", "表の Lunch は時間だけ"),
     ("ウ", "チームの色のTシャツ", "○", "○", "Don't forget to bring it"),
     ("エ", "名前とクラスを書いた予定表", "×", "時", "用紙は金曜日に先生にわたす")]) +
 miss("Lunch が表にあるのでイを選びやすい。表は昼食の時間を書いているだけ。"))

D2 = dict(n=2, title="案内文（成徳スポーツ大会）", pt="", head=ASK2 + W2 + P2, qs=[q1, q2, q3, q4, q5, q6, q7])
