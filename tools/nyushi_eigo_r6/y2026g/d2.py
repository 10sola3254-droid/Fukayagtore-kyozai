# -*- coding: utf-8 -*-
from core import *

ASK2 = asklist([
    (1, "ポスターの空欄 A・B・C に入る英語1語（メモの日本語を英語に）", "メモの同じ行の日本語"),
    (2, "空欄 D に入る3語以上（きっとすてきな1日になる）", "that のあと＝主語＋動詞"),
    (3, "来てくれた人へのお礼を2文以上（Thank you for ～＋来年も来てほしい）", "決まった型に入れる"),
])

W2 = words([
    ("October", "アクトウバァ", "10月"), ("art", "アート", "美術"), ("calligraphy", "カリグラフィ", "書写"),
    ("brass band", "ブラス バンド", "吹奏楽部"), ("traditional", "トラディショナル", "伝統的な"), ("dance", "ダンス", "踊り"),
    ("local", "ロウカル", "地域の"), ("put up", "プット アップ", "掲示する"), ("be sure that ～", "シュア", "きっと～だと思う"),
    ("Thank you for ～ing", "サンキュー フォー", "～してくれてありがとう"), ("come again", "カム アゲン", "また来る"), ("next year", "ネクスト イヤァ", "来年"),
])

MEMO = ('<div class="prob" style="background:#fff"><span class="l" style="background:#C07000">日本語のメモ</span>彩の国中学校　文化祭<br>'
        '日時：<span class="mk" style="background:#FFF2A3">10月</span>2日　金曜日　午前9時～午後3時　場所：彩の国中学校<br>'
        '・生徒による<span class="mk" style="background:#FFF2A3">美術</span>と書写の作品が壁にたくさん掲示されます。<br>・吹奏楽部によるコンサートが今年も開催されます。<br>'
        '・地域の方々と2年生たちが地域の伝統的な<span class="mk" style="background:#FFF2A3">踊り</span>をお見せします。<br>'
        '<span class="mk" style="background:#CFE4FF">きっとすてきな1日になると思います！</span><br>'
        '文化祭についての詳しい情報は、以下の学校ウェブサイトをご覧ください。</div>')

P2 = passage("英語のポスター（メモと同じ順に並んでいる）",
 sl("Culture Festival / at Sainokuni Junior High School", "文化祭 / 彩の国中学校の") +
 sl("Time & Date: / From 9 a.m. to 3 p.m. / on Friday, / [[1:【 A 】2nd]] / Place: Sainokuni Junior High School", "日時： / 午前9時から午後3時 / 金曜日、 / 【A】2日 / 場所：彩の国中学校") +
 sl("・Many works / of [[1:【 B 】and calligraphy]] / by our students / will be put up / on the wall.", "・たくさんの作品が / 【B】と書写の / 生徒による / 掲示されます / 壁に。") +
 sl("・There will be a concert / by our brass band club / again this year.", "・コンサートがあります / 吹奏楽部による / 今年もまた。") +
 sl("・Local people and second-year students / will show / [[1:a local traditional【 C 】.]]", "・地域の方々と2年生が / 見せます / 地域の伝統的な【C】を。") +
 sl("[[2:We are sure that]] / [[2:【 D 】]] / [[2:a nice day!]]", "きっと～と思います / 【D】 / すてきな1日！") +
 sl("For more detailed information / about our culture festival, / please check our website below.", "もっとくわしい情報は / 文化祭についての、 / 下のウェブサイトを見てください。"),
 how="メモの日本語の行と、ポスターの英語の行が1対1で対応しています。")

q1 = qcard(2, "問1", "各3点", "メモをもとに、空欄に英語1語を書く",
 prob("〔日本語のメモ〕をもとに、空欄 A ～ C にあてはまる適切な1語を、それぞれ英語で書きなさい。なお、省略した形や数字は使わないものとします。") +
 askline("A・B・C の場所にあたる日本語を、メモの<b>同じ行</b>から見つけて英語にする。") +
 link(1, [("【 A 】2nd（2日）", "日時の行 → 2日の前は「月」", "10月2日", "October", "→", "ポスター", "メモ"),
          ("【 B 】and calligraphy", "calligraphy＝書写 → 残りは？", "美術と書写", "art", "→", "ポスター", "メモ"),
          ("a local traditional【 C 】", "地域の 伝統的な ＿＿", "地域の伝統的な踊り", "dance", "→", "ポスター", "メモ")]) +
 bub("ポスターは、メモを<b>そのまま英語にしたもの</b>。空欄のまわりの英語（2nd／and calligraphy／local traditional）と同じ意味の日本語を、メモの行の中でさがせば、残った1語が答え。") +
 grp(ans("A October　B art　C dance"), touan("この形で書けば各3点", "A <span class='fill'>October</span>（大文字の O で始める）　B <span class='fill'>art</span>　C <span class='fill'>dance</span>")) +
 gen([("october ／ Oct. ／ 10", "October", "月の名前は大文字で始める。省略形・数字は条件で×"),
      ("arts ／ dances", "art ／ dance", "a traditional のあとは1つ → s をつけない"),
      ("picture（絵）", "art（美術）", "「美術」と「絵」はちがう語")]))

q2 = qcard(2, "問2", "4点", "空欄に3語以上の英語を書く",
 prob("〔日本語のメモ〕をもとに、空欄 D に適切な3語以上の英語を書きなさい。<br><span class='en'>We are sure that【 D 】a nice day!</span>") +
 askline("「きっと<b>すてきな1日になる</b>と思います」の、that のあとの部分（3語以上）。") +
 link(2, [("We are sure that ＿＿ a nice day!", "きっと ＿＿ すてきな1日", "きっとすてきな1日になると思います！", "だれが・どうする？ → あなたが・過ごす", "←", "ポスター", "メモ")]) +
 kata(["We are sure that ___主語___ ___will＋動詞___ a nice day!"],
      [("you will have（a nice day）", "あなたは（すてきな1日を）過ごすでしょう"), ("it will be（a nice day）", "（すてきな1日）になるでしょう")],
      note="that のあとは「主語＋動詞」の文。未来のことなので will を使う。") +
 grp(ans("you will have", "it will be も可"), touan("この形で書けば4点", "We are sure that（ <span class='fill'>you will have</span> ）a nice day!　<span class='wc'>you(1) will(2) have(3)＝3語</span>")) +
 gen([("will have（主語がない）", "you will have", "that のあとには主語がいる"),
      ("you have（2語）", "you will have", "未来のこと → will。語数も3語になる"),
      ("you will nice", "you will have a nice day", "nice は形容詞。動詞 have ／ be がいる")]))

q3 = qcard(2, "問3", "4点", "お礼の英文を2文以上で書く",
 prob("Suzuka は、文化祭後、来場してくれた方に対してお礼の文を英語で掲載します。空欄 E に2文以上の英文を書きなさい。"
      "1文目は <b>Thank you for</b> に続けて「私たちの文化祭に来てくれてありがとう。」となるように書き、2文目以降は【語群】の中の語を<b>1語のみ</b>使って、来年も文化祭に来場してもらえるような内容を書きなさい。<br>"
      "<span class='en'>To everyone who visited us,<br>【 E 】</span>　【語群】・best　・make　・new") +
 askline("①「文化祭に来てくれてありがとう」　②語群から1語だけ使って「来年も来てね」。") +
 kata(["① Thank you for ___coming___ to our culture festival.",
       "② We will ___make／new／best を使った文___ next year. Please come again!"],
      [("We will make our festival better next year.", "来年は文化祭をもっとよくします。〔make〕"),
       ("We will have new events next year.", "来年は新しい行事をします。〔new〕"),
       ("We will do our best next year, too.", "来年も全力をつくします。〔best〕"),
       ("Please come again!", "また来てください！")],
      note="for のあとの動詞は ing 形（coming）。語群の語は1つだけ使う。") +
 touan("答え　この形で書けば4点", "Thank you for <span class='fill'>coming to our culture festival</span>.<br>"
       "<span class='fill'>We will make our festival better next year, so please come again.</span><br>"
       "<span class='wc'>別の例：Thank you for coming to our culture festival. We will show you new dances next year. Please come again!（new を使う）</span>") +
 gen([("Thank you for come", "Thank you for coming", "for のあとは ing 形"),
      ("make と new を両方使う", "1語だけ", "条件で「1語のみ」"),
      ("1文だけ", "2文以上", "お礼の文＋来年の文、の2つ"),
      ("festival. we will …", "festival. We will …", "文の最初は大文字")]))

D2 = dict(n=2, title="日本語のメモ → 英語のポスター", pt="17点", head=ASK2 + W2 + MEMO + P2, qs=[q1, q2, q3])
