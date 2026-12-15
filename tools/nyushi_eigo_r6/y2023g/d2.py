# -*- coding: utf-8 -*-
from core import *

ASK2 = asklist([
    (1, "メールの空欄 A・B・C に入る英語1語（メモの日本語を英語に）", "メモの同じ行の日本語"),
    (2, "空欄 D に入る3語以上（友達や家族と来てはどうでしょうか）", "「～してはどう？」の型 Why don't you ～?"),
    (3, "さそいを断る返信メールを2文以上（I'm sorry, but ＋語群から1語）", "決まった型に入れる"),
])

W2 = words([
    ("brass band", "ブラス バンド", "吹奏楽部"), ("concert", "カンサァト", "コンサート"), ("information", "インフォメイション", "情報・お知らせ"),
    ("May", "メイ", "5月"), ("gym", "ヂム", "体育館"), ("famous", "フェイマス", "有名な"),
    ("sure", "シュア", "きっと～だと思う"), ("Why don't you ～?", "ワイ ドウンチュー", "～してはどう？"), ("dentist", "デンティスト", "歯医者"),
    ("homework", "ホウムワーク", "宿題"), ("next time", "ネクスト タイム", "次回"), ("hope", "ホウプ", "望む"),
])

MEMO = ('<div class="prob" style="background:#fff"><span class="l" style="background:#C07000">日本語のメモ</span>彩中学校 吹奏楽部コンサート<br>'
        '日付：<span class="mk" style="background:#FFF2A3">５月</span>13日（土）　開演：午後１時30分　場所：彩中学校体育館<br>'
        '・たくさんの<span class="mk" style="background:#FFF2A3">有名な</span>曲を演奏します。<br>'
        '・<span class="mk" style="background:#FFF2A3">きっと</span>知っている曲もあり，楽しんで聞いてもらえると思います。<br>'
        '・コンサートに来られますか。<span class="mk" style="background:#CFE4FF">友達や家族と来てはどうでしょうか。</span></div>')

P2 = passage("英語のメール（メモと同じ順に並んでいる）",
 sl("Hello Jenny, / How are you?", "こんにちは、ジェニー。 / 元気？") +
 sl("We have a brass band concert next weekend. / Here's the information.", "来週末に吹奏楽部のコンサートがあるよ。 / お知らせはこちら。") +
 sl("[[1:Date: Saturday,【 A 】13]] / Start: 1:30 p.m. / Place: Sai Junior High School Gym", "日付：【A】13日（土） / 開演：午後1時30分 / 場所：彩中学校体育館") +
 sl("[[1:We're going to play / a lot of【 B 】music.]]", "演奏するよ / たくさんの【B】曲を。") +
 sl("[[1:I'm【 C 】]] / that you know some of the music, / and you can enjoy listening to it.", "私は【C】 / あなたが知っている曲もあって、 / 楽しんで聞けると。") +
 sl("Can you come to the concert? / [[2:【 D 】come with your friends and family, too?]]", "コンサートに来られる？ / 【D】友達や家族といっしょに来る？") +
 sl("Your friend, / Mika", "あなたの友達 / ミカより"),
 how="メモの日本語の行と、メールの英語の行が1対1で対応しています。")

q1 = qcard(2, "問1", "各3点", "メモをもとに、空欄に英語1語を書く",
 prob("〔日本語のメモ〕をもとに、空欄 A ～ C にあてはまる適切な1語を、それぞれ英語で書きなさい。なお、省略した形や数字は使わないものとします。") +
 askline("A・B・C の場所にあたる日本語を、メモの<b>同じ行</b>から見つけて英語にする。") +
 link(1, [("Saturday,【 A 】13", "土曜日、＿13日", "５月13日（土）", "May", "→", "メール", "メモ"),
          ("a lot of【 B 】music", "たくさんの＿曲", "たくさんの有名な曲", "famous", "→", "メール", "メモ"),
          ("I'm【 C 】that you know …", "私は＿ あなたが知っていると", "きっと知っている曲もあり", "sure", "→", "メール", "メモ")]) +
 bub("A は「<b>5月</b>」→ May（大文字で始める）。B は music の前で「どんな曲」→ <b>famous</b>。C は I'm sure that ～ ＝「<b>きっと～だと思う</b>」。") +
 grp(ans("A May　B famous　C sure"), touan("この形で書けば各3点", "A <span class='fill'>May</span>（大文字の M で始める）　B <span class='fill'>famous</span>　C <span class='fill'>sure</span>")) +
 gen([("may", "May", "月の名前は大文字で始める（may だと「～かもしれない」）"),
      ("5 ／ fifth", "May", "数字・省略形は条件で×。「5月」は May"),
      ("think", "sure", "I'm think とは言わない。I'm のあとは形容詞 sure")]))

q2 = qcard(2, "問2", "4点", "空欄に3語以上の英語を書く",
 prob("〔日本語のメモ〕をもとに、空欄 D に適切な3語以上の英語を書きなさい。<br><span class='en'>【 D 】come with your friends and family, too?</span>") +
 askline("「友達や家族と<b>来てはどうでしょうか</b>」の、come の前の部分（3語以上）。") +
 link(2, [("＿＿ come with your friends and family, too?", "＿＿ 友達や家族と来る？", "友達や家族と来てはどうでしょうか", "～してはどう？ → Why don't you ～?", "←", "メール", "メモ")]) +
 kata(["___Why___ ___don't___ ___you___ come with your friends and family, too?"],
      [("Why don't you come …?", "来てはどう？（さそう・すすめる）"), ("Would you like to come …?", "来ませんか？（ていねいにさそう）")],
      note="うしろが <b>come（動詞の原形）</b>なので、前は「Why don't you」「Would you like to」のように原形が続く形。最後の ? にも合う。") +
 grp(ans("Why don't you", "Would you like to も可"), touan("この形で書けば4点", "（ <span class='fill'>Why don't you</span> ）come with your friends and family, too?　<span class='wc'>Why(1) don't(2) you(3)＝3語</span>")) +
 gen([("How about you", "Why don't you", "How about のあとは ～ing。come にはつながらない"),
      ("Why you don't", "Why don't you", "語順は Why don't you"),
      ("Do you（2語）", "Why don't you", "「～してはどう？」の意味と3語以上の条件")]))

q3 = qcard(2, "問3", "4点", "さそいを断る返信メールを2文以上で書く",
 prob("次は、Mika からの誘いを断る、Jenny の返信メールです。空欄 E に2文以上の英文を書きなさい。"
      "1文目は <b>I'm sorry, but</b> に続けて「コンサートに行けない」ということを伝え、2文目以降は、【語群】の中の語を<b>1語のみ</b>使ってその理由を書きなさい。<br>"
      "<span class='en'>Hi, Mika! Thank you for your e-mail.【 E 】I hope I can go to your brass band concert next time.</span>　【語群】・dentist　・family　・homework") +
 askline("①「コンサートに行けない」　②語群から1語だけ使って、行けない<b>理由</b>。") +
 kata(["① I'm sorry, but I ___can't go___ to the concert.",
       "② I ___have to___ ＋（dentist／family／homework を使った理由）."],
      [("I have to go to the dentist that day.", "その日は歯医者に行かなければなりません。〔dentist〕"),
       ("I'm going to visit my grandmother with my family.", "家族と祖母を訪ねる予定です。〔family〕"),
       ("I have a lot of homework to do that weekend.", "その週末はやる宿題がたくさんあります。〔homework〕")],
      note="理由は「その日に<b>～しなければならない／～する予定</b>」の形が書きやすい（have to ～ ／ be going to ～）。") +
 touan("答え　この形で書けば4点", "I'm sorry, but <span class='fill'>I can't go to the concert.</span><br>"
       "<span class='fill'>I have to go to the dentist that day.</span><br>"
       "<span class='wc'>別の例：I'm sorry, but I can't come. I'm going to go shopping with my family.（family を使う）</span>") +
 gen([("I'm sorry, but I don't go …", "can't go", "「行けない」は can't go"),
      ("dentist と homework を両方使う", "1語だけ", "条件で「1語のみ」"),
      ("I have to go to dentist.", "the dentist", "「歯医者に行く」は go to the dentist"),
      ("1文だけ", "2文以上", "断る文＋理由の文")]))

D2 = dict(n=2, title="日本語のメモ → コンサートにさそうメール", pt="17点", head=ASK2 + W2 + MEMO + P2, qs=[q1, q2, q3])
