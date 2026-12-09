# -*- coding: utf-8 -*-
from tk import *

MEMO = ('<div class="mondai" style="background:#fff"><span class="l" style="background:#E07B00">日本語のメモ</span>けやき中 スタディタイム<br>'
        '数名の先生や生徒が，<span class="hl">テスト</span>勉強をお手伝いします。一緒に勉強しましょう！<br>'
        '５月14日（火）午後3時40分～午後4時40分　図書室<br>'
        '５月17日（<span class="hl">金</span>）午後3時40分～午後4時40分　英語教室<br>'
        '☆スタディタイムに興味のある人は担任の先生に５月７日<span class="hl">までに</span>申し出てください。<br>'
        '☆<span style="background:#E3F2FD">勉強したい教科</span>の教科書とノートを持ってきてください。</div>')

HEAD = daimon(2, "日本語のメモ → 英語のポスター", "17点",
    "けやき中の「スタディタイム」（先生や生徒がテスト勉強を手伝う会）の<b>日本語のメモ</b>を、<b>英語のポスター</b>にした。ポスターの空らんに英語を入れる。"
    "<br><b>メモとポスターは、同じことが同じ順番で書いてある。</b>メモの日本語を見れば何を書くかがわかる。",
    [("問1", "空らん A・B・C に英語1語（テスト・金曜日・までに）", "各3点", 3), ("問2", "空らん D に3語以上（勉強したい）", "4点", 3),
     ("問3", "ALT の先生へのメモを2文以上", "4点", 2)],
    extra=MEMO + dougu("メモ と ポスター は1行ずつ同じ",
      dt(["メモ（日本語）", "ポスター（英語）"], [["テスト勉強をお手伝い", "help you study for the <b>【 A 】</b>"], ["５月17日（金）", "<b>【 B 】</b>, May 17"],
         ["５月７日までに", "<b>【 C 】</b> May 7"], ["勉強したい教科", "for subjects you <b>【 D 】</b>"]])))

q1 = (qhead("大問2 問1", "メモを見て、空らんに英語1語を書く", "各3点（9点）") +
 mondai("〔日本語のメモ〕をもとに、空欄 A ～ C にあてはまる適切な1語を、それぞれ英語で書きなさい。なお、省略した形や数字は使わないものとします。") +
 yaru("空らんのまわりの英語と同じ意味の日本語を<b>メモの同じ行</b>で見つけ、<b>残った1語</b>を英語にする。") +
 dougu("曜日の名前と「までに」",
  dt(["日", "月", "火", "水", "木", "金", "土"], [["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "<span class='r'>Friday</span>", "Saturday"]]) +
  dt(["日本語", "英語", "注意"], [["～<b>までに</b>（しめきり）", "<span class='r'>by</span>", "5月7日までに言う"], ["～までずっと（続ける）", "until", "ここでは使わない"]])) +
 first("空らんのとなりの英語（study for the・May 17・May 7）の意味を見る。", "わかる英語をメモで消していくと、空らんの日本語が1つ残る。") +
 step(1, "A：＿の勉強",
  wg("help you|study for the|!【 A 】.", "あなたを手伝う|～の勉強をする|？", "") +
  "<p>メモは「<span class='hl'>テスト</span>勉強」→ <span class='r'>test</span>。</p>") +
 step(2, "B：5月17日 ＿曜日",
  wg("!【 B 】,|^May 17", "？|5月17日", "") + "<p>メモは「５月17日（<span class='hl'>金</span>）」→ <span class='r'>Friday</span>。</p>") +
 step(3, "C：5月7日 ＿",
  wg("Please tell|your homeroom teacher|!【 C 】|^May 7", "伝えてください|担任の先生に|？|5月7日", "") +
  "<p>メモは「５月７日<span class='hl'>までに</span>」→ しめきりなので <span class='r'>by</span>。</p>") +
 kotae("A test　B Friday　C by", ["A <span class='r'>test</span>　B <span class='r'>Friday</span>（大文字の F）　C <span class='r'>by</span>"]) +
 machi(["friday・Fri. と書く。→ 大文字で始めて、全部つづる。", "until と書く。→ しめきり（～までに）は by。"]))

q2 = (qhead("大問2 問2", "空らん D に3語以上の英語を書く", "4点") +
 mondai("〔日本語のメモ〕をもとに、空欄 D に適切な3語以上の英語を書きなさい。<br><span class='en'>Please bring your textbooks and notebooks for subjects you【 D 】.</span>") +
 yaru("メモの「<b>勉強したい</b>教科」の「勉強したい」を、you のあとに3語で書く。") +
 dougu("want to ＋ 動詞（～したい）",
  tiles([("subjects", "教科", 0), ("you", "あなたが", 1), ("want to", "～したい", 4), ("study", "勉強する", 2)]) +
  "<p>subjects you ～ ＝「あなたが～する教科」（説明はうしろから）。</p>") +
 first("you のあとに「～したい」want to を置く。", "「勉強したい」＝ want to study。") +
 step(1, "マスに入れる", boxes([("for subjects you", "", "fix"), ("want", "～したい", "a"), ("to", "", "a"), ("study", "勉強する", "a"), (".", "", "fix")])) +
 kotae("want to study", ["for subjects you（ <span class='r'>want to study</span> ）."], note="would like to study も正解") +
 machi(["want study と書く。→ want のあとは to ＋ 動詞。", "study だけ書く。→「したい」を入れて3語以上。"]))

q3 = (qhead("大問2 問3", "ALT の先生へのメモを2文以上で書く", "4点") +
 mondai("Yosuke が ALT の Ms. Doyle に渡すメモの空欄 E に2文以上の英文を書きなさい。1文目は <b>Could you</b> に続けて「Study Time に参加してくれませんか。」とお願いし、"
        "2文目以降は【語群】の中の語を<b>1語のみ</b>使ってその理由を書きなさい。<br>【語群】 hard ／ useful ／ help") +
 yaru("①「参加してくれませんか」（型）＋ ② 語群から<b>1語だけ</b>使った理由。") +
 dougu("Could you ＋ 動詞の元の形 ～?（～してくれませんか）",
  tiles([("Could you", "～してくれませんか", 4), ("join", "参加する", 2, "元の形"), ("Study Time?", "スタディタイムに", 1)])) +
 first("1文目は型どおり。2文目は語群でいちばん使いやすい語（help）を選ぶ。", "「英語の勉強に<b>助け</b>が必要」と書けば、ALT の先生に来てほしい理由になる。") +
 step(1, "1文目", boxes([("Could you", "", "fix"), ("join", "参加する", "a"), ("Study", "", "a"), ("Time?", "", "a")])) +
 step(2, "2文目（語群から1語）",
  dt(["使う語", "そのまま使える文", "意味"], [["<b>help</b>", "We need your help to study English.", "英語の勉強にあなたの助けが必要です。"],
     ["<b>useful</b>", "Your advice will be useful for us.", "あなたのアドバイスは私たちに役立ちます。"], ["<b>hard</b>", "Some students think English is hard.", "英語がむずかしいと思っている生徒がいます。"]])) +
 kotae("下の答案の形", ["Could you <span class='r'>join Study Time</span>?", "<span class='r'>We need your help to study English.</span>"]) +
 machi(["Could you joining … と書く。→ Could you のあとは元の形 join。", "help と useful を両方使う。→ 語群は1語だけ。", "Could you join Study Time. と書く。→ お願いの文は ? で終わる。"]))

CARDS = [HEAD, q1, q2, q3]
