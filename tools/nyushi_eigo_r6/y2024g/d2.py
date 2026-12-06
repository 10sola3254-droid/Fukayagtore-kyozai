# -*- coding: utf-8 -*-
from core import *

ASK2 = asklist([
    (1, "ポスターの空欄 A・B・C に入る英語1語（メモの日本語を英語に）", "メモの同じ行の日本語"),
    (2, "空欄 D に入る3語以上（勉強したい教科）", "subjects のあとに「あなたが勉強したい」"),
    (3, "ALT へのメモを2文以上（Could you ～?＋語群から1語）", "決まった型に入れる"),
])

W2 = words([
    ("study for the test", "テスト", "テスト勉強をする"), ("Tuesday", "テューズデイ", "火曜日"), ("Friday", "フライデイ", "金曜日"),
    ("library", "ライブレリィ", "図書室"), ("homeroom teacher", "ホウムルーム", "担任の先生"), ("by ～", "バイ", "～までに"),
    ("until ～", "アンティル", "～までずっと"), ("be interested in ～", "インタレスティッド", "～に興味がある"), ("bring", "ブリング", "持ってくる"),
    ("subject", "サブヂェクト", "教科"), ("Could you ～?", "クッヂュー", "～してくれませんか"), ("join", "ヂョイン", "参加する"),
])

MEMO = ('<div class="prob" style="background:#fff"><span class="l" style="background:#C07000">日本語のメモ</span>けやき中 スタディタイム<br>'
        '数名の先生や生徒が，<span class="mk" style="background:#FFF2A3">テスト</span>勉強をお手伝いします。一緒に勉強しましょう！<br>'
        '５月14日（火）午後3時40分～午後4時40分　図書室<br>'
        '５月17日（<span class="mk" style="background:#FFF2A3">金</span>）午後3時40分～午後4時40分　英語教室<br>'
        '☆スタディタイムに興味のある人は担任の先生に５月７日<span class="mk" style="background:#FFF2A3">までに</span>申し出てください。<br>'
        '☆<span class="mk" style="background:#CFE4FF">勉強したい教科</span>の教科書とノートを持ってきてください。</div>')

P2 = passage("英語のポスター（メモと同じ順に並んでいる）",
 sl("Keyaki J.H.S. Study Time", "けやき中 スタディタイム") +
 sl("Some teachers and students are going to help you / [[1:study for the【 A 】.]] / Let's study together!", "数名の先生や生徒があなたを手伝います / 【A】の勉強を。 / いっしょに勉強しましょう！") +
 sl("3:40 p.m. - 4:40 p.m. / Tuesday, May 14 / Library", "午後3時40分～4時40分 / 5月14日 火曜日 / 図書室") +
 sl("3:40 p.m. - 4:40 p.m. / [[1:【 B 】, May 17]] / English Room", "午後3時40分～4時40分 / 5月17日【B】 / 英語教室") +
 sl("☆ Please tell your homeroom teacher / [[1:【 C 】May 7]] / if you are interested in Study Time.", "☆ 担任の先生に伝えてください / 5月7日【C】 / スタディタイムに興味があれば。") +
 sl("☆ Please bring your textbooks and notebooks / [[2:for subjects you【 D 】.]]", "☆ 教科書とノートを持ってきてください / あなたが【D】教科の。"),
 how="メモの日本語の行と、ポスターの英語の行が1対1で対応しています。")

q1 = qcard(2, "問1", "各3点", "メモをもとに、空欄に英語1語を書く",
 prob("〔日本語のメモ〕をもとに、空欄 A ～ C にあてはまる適切な1語を、それぞれ英語で書きなさい。なお、省略した形や数字は使わないものとします。") +
 askline("A・B・C の場所にあたる日本語を、メモの<b>同じ行</b>から見つけて英語にする。") +
 link(1, [("study for the【 A 】", "＿の勉強", "テスト勉強をお手伝いします", "test", "→", "ポスター", "メモ"),
          ("【 B 】, May 17", "5月17日 ＿曜日", "５月17日（金）", "Friday", "→", "ポスター", "メモ"),
          ("【 C 】May 7", "5月7日 ＿", "５月７日までに", "by", "→", "ポスター", "メモ")]) +
 bub("C の「～<b>までに</b>」（しめきり）は <b>by</b>。until は「～までずっと」（続ける）なので、ここでは使わない。") +
 grp(ans("A test　B Friday　C by"), touan("この形で書けば各3点", "A <span class='fill'>test</span>　B <span class='fill'>Friday</span>（大文字の F）　C <span class='fill'>by</span>")) +
 gen([("friday ／ Fri.", "Friday", "曜日は大文字で始める。省略形は条件で×"),
      ("until", "by", "しめきりは by。until は「ずっと」"),
      ("exam など意味のちがう語", "test", "メモの「テスト」をそのまま英語に")]))

q2 = qcard(2, "問2", "4点", "空欄に3語以上の英語を書く",
 prob("〔日本語のメモ〕をもとに、空欄 D に適切な3語以上の英語を書きなさい。<br><span class='en'>Please bring your textbooks and notebooks for subjects you【 D 】.</span>") +
 askline("「<b>勉強したい</b>教科」の「勉強したい」の部分（you のあと、3語以上）。") +
 link(2, [("for subjects you ＿＿", "あなたが＿＿教科", "勉強したい教科", "～したい → want to ＋ 動詞", "←", "ポスター", "メモ")]) +
 kata(["… for subjects you ___want to study___ ."],
      [("want to study", "勉強したい"), ("would like to study", "勉強したい（ていねい）")],
      note="subjects you ～ ＝「あなたが～する教科」。you のあとに動詞を続ける。") +
 grp(ans("want to study", "would like to study も可"), touan("この形で書けば4点", "for subjects you（ <span class='fill'>want to study</span> ）.　<span class='wc'>want(1) to(2) study(3)＝3語</span>")) +
 gen([("want study", "want to study", "want のあとは to ＋ 動詞"), ("study（1語）", "want to study", "「したい」を入れて3語以上"), ("wants to study", "want to study", "主語は you")]))

q3 = qcard(2, "問3", "4点", "ALT へのメモを2文以上で書く",
 prob("次は、Yosuke が ALT の Ms. Doyle に渡す英語のメモです。空欄 E に2文以上の英文を書きなさい。"
      "1文目は <b>Could you</b> に続けて「Study Time に参加してくれませんか。」とお願いし、2文目以降は【語群】の中の語を<b>1語のみ</b>使ってその理由を書きなさい。<br>"
      "<span class='en'>Hello, Ms. Doyle,<br>This is a poster about Study Time in our school.<br>【 E 】<br>I'll talk to you later.　Yosuke</span>　【語群】・hard　・useful　・help") +
 askline("①「Study Time に参加してくれませんか」　②語群から1語だけ使って<b>その理由</b>。") +
 kata(["① Could you ___join Study Time___ ?",
       "② ___help／useful／hard を使った理由の文___ ."],
      [("We need your help to study English.", "英語の勉強にあなたの助けが必要です。〔help〕"),
       ("Your advice will be useful for us.", "あなたのアドバイスは私たちに役立ちます。〔useful〕"),
       ("Some students think English is hard.", "英語がむずかしいと思っている生徒がいます。〔hard〕")],
      note="Could you のあとは動詞の元の形。理由は「ALT の先生に来てほしいわけ」＝英語の勉強の話にするとつながる。") +
 touan("答え　この形で書けば4点", "Could you <span class='fill'>join Study Time</span>?<br>"
       "<span class='fill'>We need your help to study English.</span><br>"
       "<span class='wc'>別の例：Could you join Study Time? Your advice will be useful for students who study English.（useful を使う）</span>") +
 gen([("Could you joining …", "Could you join …", "Could you のあとは元の形"),
      ("help と useful を両方使う", "1語だけ", "条件で「1語のみ」"),
      ("1文だけ", "2文以上", "お願い＋理由"),
      ("Could you join Study Time.", "… Study Time?", "お願いの文は ? で終わる")]))

D2 = dict(n=2, title="日本語のメモ → 英語のポスター", pt="17点", head=ASK2 + W2 + MEMO + P2, qs=[q1, q2, q3])
