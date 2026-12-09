# -*- coding: utf-8 -*-
from ts import *

PM = [("お知らせ", "10月2日（水）。成徳スポーツ大会。（①）種目を選べる。1〜3年の全生徒で3チーム（赤・白・青）"),
      ("手順", "表を見て種目を選ぶ → 各枠で丸を1つ黒くぬる（②）→ 名前とクラス → 今週の金曜日までに担任にわたす"),
      ("❖注意", "大会は10月16日（水）。種目名の横の数字＝1チームの人数。（③）までに用紙を出す"),
      ("スケジュール表", "Softball (10)・Football (11)・Basketball (5)・Dodgeball (10)"),
      ("❖最後", "大会の前に自分の色のTシャツがわたされる。忘れずに持ってくる")]

HEAD = head(2, "案内文（成徳スポーツ大会）",
    "学校の<b>スポーツ大会</b>のお知らせ。種目を選んで、用紙を<b>担任の先生</b>に出す。<b>スケジュール表</b>の種目名の横の数字は1チームの人数。",
    [("(1)", "( ① ) choose（　）sports events", 2), ("(2)", "大会のチームの数", 2), ("(3)", "種目を選んだあとにすること", 2), ("(4)", "( ② ) each（　）", 3),
     ("(5)", "( ③ ) 用紙のしめ切りの日", 2), ("(6)", "人数がいちばん多い種目", 3), ("(7)", "持ってくるもの（英語の質問）", 3)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

MON = "次のア～エの中から1つ選び、記号で答えなさい。<br>"

q1 = card(2, 1, "( ① ) どの種目を選ぶか",
 "文中の（ ① ）に入る語を" + MON + en("You can choose ( ① ) sports events you would like to take part in.") + ch("ア which", "イ who", "ウ when", "エ how"),
 "（　）のあとが <b>sports events（種目）</b>。名詞の前に置いて「<b>どの</b>～」になる語を選ぶ。",
 ("疑問詞の意味", dt(["語", "意味", "名詞の前に置ける？"], [["<span class='r'>which</span>", "<span class='r'>どの</span>", "<span class='r'>○ which events</span>"], ["who", "だれ", "×"], ["when", "いつ", "×"], ["how", "どのように", "×"]])),
 ("（　）のすぐ後ろの語を見る。", "名詞の前に置けるのは which だけ。"),
 [("文を1語ずつ", wg("You can|choose|!( ① )|^sports events|you would like to|take part in.", "あなたは～できる|選ぶ|？|スポーツの種目|～したい|参加する", "（どの）種目に参加したいかを選べる。"))],
 "ア　which", ["「だれが参加するか」と考えて who にする。→ who のあとに種目（events）は置けない。"])

q2 = card(2, 2, "大会のチームの数",
 "スポーツ大会に参加するのは何チームですか。" + MON + en("ア Three teams from each grade　イ Three teams from grades 1-3<br>ウ Red, White and Blue teams from each grade　エ Four teams from grades 1-3"),
 "「<b>チーム</b>」＝ team がある文をさがし、<b>数</b>と<b>どの学年で作るか</b>を読む。",
 ("選択肢の言葉", dt(["英語", "意味"], [["from each grade", "学年ごとに（1年で3、2年で3…）"], ["from grades 1-3", "1〜3年全体で"], ["made of ～", "～で作られた"]])),
 ("お知らせの最初のほうで teams をさがす。", "チームの数は1か所に書いてある。"),
 [("文を1語ずつ", pmap(PM, 0) +
   wg("There will be|!three teams|made of|all students|^in high school grades 1-3.", "～がある|3つのチーム|～で作られた|全生徒|高校1〜3年の", "高校1〜3年の全生徒で作った3つのチームがある。")),
  ("選択肢を消す", ox([("ア", "学年ごとに3チーム", "×", "ちがう", "全部で9チームになる"), ("イ", "1〜3年で3チーム", "○", "○", "made of all students"),
                     ("ウ", "学年ごとに赤・白・青", "×", "ちがう", "学年ごとではない"), ("エ", "1〜3年で4チーム", "×", "ちがう", "four は1種目に出るチーム数")]))],
 "イ", ["❖の four teams（各種目に4チーム）を見てエにする。→ それは「1つの種目に出るチーム」。大会のチームは3つ。"])

q3 = card(2, 3, "種目を選んだあとにすること",
 "参加したい種目を選んだあと、何をする必要がありますか。" + MON + en("ア To tell your homeroom teacher by this Friday　イ To write the name of the event you chose<br>ウ To color all the circles in black　エ To give the form to the teacher"),
 "手順を<b>順番に</b>ならべて、最後にすることを見る。",
 ("手順の表", tb(["順番", "英文", "すること"], [["1", "choose which ones you want", "種目を選ぶ"], ["2", "Color one circle black", "丸を<b>1つ</b>黒くぬる"], ["3", "Write your name and class name", "名前とクラスを書く"], ["4", "give it to your homeroom teacher", "用紙を担任にわたす"]], on=[3])),
 ("お知らせの命令文（Look・Color・Write・give）に印をつける。", "命令文が手順。最後の give が「用紙を出す」。"),
 [("最後の手順を1語ずつ", pmap(PM, 1) +
   wg("*Then,|!give|!it|to your homeroom teacher|by this Friday.", "それから|わたしなさい|それ（用紙）を|担任の先生に|今週の金曜日までに", "それから、用紙を担任の先生にわたしなさい。")),
  ("選択肢を消す", ox([("ア", "担任に伝える", "×", "ちがう", "tell ではなく give（用紙をわたす）"), ("イ", "選んだ種目の名前を書く", "×", "ちがう", "書くのは自分の名前とクラス"),
                     ("ウ", "丸を全部ぬる", "×", "逆", "1つだけぬる"), ("エ", "用紙を先生にわたす", "○", "○", "give it")]))],
 "エ", ["ウの all（全部）を見落とす。→ ぬるのは各枠で<b>1つ</b>だけ。"])

q4 = card(2, 4, "( ② ) each（　）に入る語",
 "文中の（ ② ）に入る語（句）を" + MON + en("Color one circle black in each ( ② ).") + ch("ア event", "イ box", "ウ schedule", "エ name and class"),
 "すぐ<b>前の文</b>を見る。同じ言い方（each ～）をくり返している。",
 ("前の文と同じ形", tiles([("one from each box", "前の文", 1), ("→", "", 0), ("one circle … in each ( ② )", "この文", 4)])),
 ("（　）のすぐ前の文を読む。", "each（それぞれの）のあとの語が、前の文にもある。"),
 [("2つの文を1語ずつ", pmap(PM, 1) +
   wg("You can choose|one|*from each|^box.", "選べる|1つ|それぞれの～から|枠", "それぞれの枠から1つ選べる。") +
   wg("Color|one circle|black|*in each|!( ② ).", "ぬりなさい|丸を1つ|黒く|それぞれの～で|？", "それぞれの（枠）で丸を1つ黒くぬりなさい。"))],
 "イ　box", ["event（種目）にする。→ 前の文と同じ each box。表の枠ごとに1つぬる。"])

q5 = card(2, 5, "( ③ ) 用紙のしめ切りの日",
 "文中の（ ③ ）に入る最も適切な日にちを" + MON + en("ア Friday, October 11　イ Wednesday, October 16<br>ウ Friday, October 4　エ Wednesday, October 2"),
 "しめ切りは <b>this Friday（今週の金曜日）</b>。お知らせの日付から数える。",
 ("曜日の英語", dt(["水", "木", "金"], [["Wednesday (Wed)", "Thursday", "<span class='r'>Friday</span>"]])),
 ("お知らせのいちばん上の日付（Oct 2 (Wed)）を見る。", "「今週の金曜日」は、お知らせの日から数える。"),
 [("しめ切りの文", pmap(PM, 1) + wg("give it|to your homeroom teacher|*by|!this Friday.", "それをわたす|担任の先生に|～までに|今週の金曜日", "今週の金曜日までに担任にわたす。")),
  ("数える", tiles([("10/2", "水（お知らせ）", 0), ("10/3", "木", 0), ("10/4", "金", 4)]) + "<p>→ <span class='r'>Friday, October 4</span>。</p>")],
 "ウ　Friday, October 4", ["大会の日（10月16日）にする。→ しめ切りは<b>今週の</b>金曜日。", "次の週の金曜日（10月11日）にする。→ 10月2日の週の金曜日は4日。"])

q6 = card(2, 6, "人数がいちばん多い種目",
 "チームの人数が一番多い種目は何ですか。" + ch("ア dodgeball", "イ football", "ウ softball", "エ basketball"),
 "種目名の横の<b>（数字）</b>＝ 1チームの人数。いちばん大きい数をさがす。",
 ("数字の意味を先に確かめる", wg("^The number|next to the event name|shows|^how many people|are in one team.", "数字は|種目名の横の|表す|何人の人が|1チームにいるか", "種目名の横の数字は、1チームの人数を表す。")),
 ("❖の注意で「数字の意味」を読む。", "数字が何を表すかがわかれば、くらべるだけ。"),
 [("数をくらべる", pmap(PM, 3) + tb(["種目", "1チームの人数"], [["Softball", "10"], ["<span class='r'>Football</span>", "<span class='r'>11</span>"], ["Basketball", "5"], ["Dodgeball", "10"]], on=[1]))],
 "イ　football", ["softball と dodgeball（10人）で迷う。→ football は11人でいちばん多い。"])

q7 = card(2, 7, "持ってくるもの（英語の質問）",
 "次の質問に対する正しい答えを、" + MON + en("What do you have to bring to Sports Day?<br>ア Your team color.　イ Your lunch box.<br>ウ Your team colored T-shirt.　エ The schedule sheet with your name and class."),
 "質問の <b>bring（持ってくる）</b>を本文でさがす。",
 ("Don't forget to ～ ＝ 忘れずに～しなさい", "<p>to のあとが、しなければならないこと。</p>"),
 ("お知らせの最後で bring をさがす。", "bring は最後の文に1回だけ出てくる。"),
 [("最後の2文を1語ずつ", pmap(PM, 4) +
   wg("You will be given|!your own special colored T-shirt|before Sports Day.", "あなたはわたされる|自分専用の色つきTシャツを|大会の前に") +
   wg("*Don't forget to|^bring|!it|to Sports Day!", "忘れずに～しなさい|持ってくる|それ|大会に", "それ（Tシャツ）を忘れずに大会に持ってきて！")),
  ("選択肢を消す", ox([("ア", "チームの色", "×", "ちがう", "色は持ってこられない"), ("イ", "弁当", "×", "ない", "表の Lunch は時間だけ"), ("ウ", "チームの色のTシャツ", "○", "○", "bring it"), ("エ", "名前を書いた表", "×", "ちがう", "用紙は先に出す")]))],
 "ウ", ["表に Lunch があるのでイにする。→ 表は昼食の<b>時間</b>を書いているだけ。"])

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7]
