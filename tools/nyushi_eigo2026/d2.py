# -*- coding: utf-8 -*-
from core import *

MEMO = ("〔日本語のメモ〕　彩の国中学校　文化祭<br>日時：10月2日　金曜日　午前9時～午後3時　場所：彩の国中学校<br>"
        "・生徒による美術と書写の作品が壁にたくさん掲示されます。<br>・吹奏楽部によるコンサートが今年も開催されます。<br>"
        "・地域の方々と2年生たちが地域の伝統的な踊りをお見せします。<br>きっとすてきな1日になると思います！<br>"
        "文化祭についての詳しい情報は、以下の学校ウェブサイトをご覧ください。")
POSTER = ("〔英語のポスター〕<div class='en'>Culture Festival at Sainokuni Junior High School<br>"
          "Time &amp; Date: From 9 a.m. to 3 p.m. on Friday, [ A ] 2nd　Place: Sainokuni Junior High School<br>"
          "・Many works of [ B ] and calligraphy by our students will be put up on the wall.<br>"
          "・There will be a concert by our brass band club again this year.<br>"
          "・Local people and second-year students will show a local traditional [ C ].<br>"
          "We are sure that [ D ] a nice day!<br>For more detailed information about our culture festival, please check our website below.</div>")

intro2 = '<div class="intro"><div class="cap">この大問の重要表現</div>' + table(["表現", "発音", "意味", "例文"], [
    ["There will be ～", "ゼア ウィル ビー", "～があるでしょう（未来）", "There will be a concert."],
    ["will be put up", "ウィル ビー プット アップ", "掲示される（受け身の未来）", "Works will be put up on the wall."],
    ["We are sure that ～", "シュア", "きっと～だと思う", "We are sure that you will have a nice day."],
    ["Thank you for ～ing", "サンキュー フォー", "～してくれてありがとう", "Thank you for coming."],
    ["please ～", "プリーズ", "どうぞ～してください", "Please come again next year."]]) + \
    '<div style="margin-top:1mm"><b style="color:#1F4E79">単語表</b></div>' + table(["単語", "発音", "意味", "単語", "発音", "意味"], [
    ["October", "アクトウバァ", "10月", "calligraphy", "カリグラフィ", "書写・書道"],
    ["art", "アート", "美術", "brass band", "ブラス バンド", "吹奏楽部"],
    ["dance", "ダンス", "踊り", "traditional", "トラディショナル", "伝統的な"],
    ["works", "ワークス", "作品", "local", "ロウカル", "地域の"]]) + \
    '<div class="small" style="margin-top:0.8mm">月の名前（January〜December）は<b>大文字で始める</b>。数字や省略形（Oct.）は使わない、と条件にあるときは、つづりを全部書く。</div></div>'

passage2 = ('<div class="passage"><div class="cap">〔日本語のメモ〕と〔英語のポスター〕の対応（1行ずつ）</div>' +
  table(["日本語のメモ", "英語のポスター"], [
   ["日時：10月2日 金曜日 午前9時～午後3時", "From 9 a.m. to 3 p.m. on Friday, [[A]] 2nd"],
   ["場所：彩の国中学校", "Place: Sainokuni Junior High School"],
   ["生徒による美術と書写の作品が壁にたくさん掲示されます", "Many works of [[B]] and calligraphy by our students will be put up on the wall."],
   ["吹奏楽部によるコンサートが今年も開催されます", "There will be a concert by our brass band club again this year."],
   ["地域の方々と2年生たちが地域の伝統的な踊りをお見せします", "Local people and second-year students will show a local traditional [[C]]."],
   ["きっとすてきな1日になると思います！", "We are sure that [[D]] a nice day!"]]) +
  '<div class="sl3" style="margin-top:1mm">' +
  sl3("Many works / of [ B ] and calligraphy / by our students / will be put up / on the wall.", "たくさんの作品が / 美術と書写の / 生徒による / 掲示されます / 壁に。") +
  sl3("There will be a concert / by our brass band club / again this year.", "コンサートがあります / 吹奏楽部による / 今年もまた。") +
  sl3("Local people and second-year students / will show / a local traditional [ C ].", "地域の方々と2年生が / 見せます / 地域の伝統的な踊りを。") +
  sl3("We are sure / that [ D ] / a nice day!", "きっと～と思います / ～は / すてきな1日に！") + '</div></div>')

q1 = dict(no="問1", pt="各3点", ttl="メモをもとに空欄に1語を書く",
 ask="〔日本語のメモ〕をもとに、ポスターの空欄 A〜C に入る英語1語をそれぞれ書く（省略形・数字は使わない）。",
 prob=MEMO + "<br>" + POSTER + "問1 〔日本語のメモ〕をもとに、空欄 A ～ C にあてはまる適切な1語を、それぞれ英語で書きなさい。なお、省略した形や数字は使わないものとします。",
 ans="A October　B art　C dance", kata=K("英語の空欄と同じ位置の日本語をメモから探す", "日本語の1語を英語の1語にする（品詞をそろえる）", "つづり・大文字（月の名前）を確かめる"),
 first="聞かれているのは「空欄の1語」。まずメモとポスターを1行ずつ並べ、空欄に当たる日本語を見つける。→ ポスターはメモをそのまま英語にしたものだから。",
 ss=[("A：日時の行を並べる", ["10月2日 金曜日 → on Friday, [ A ] 2nd", "2nd（2日）の前 → 月の名前 ← 10月"], table(["メモ", "ポスター"], [["10月 2日", "[ {{October}} ] 2nd"]])),
     ("B：「美術と書写」の行を並べる", ["美術 と 書写 → [ B ] and calligraphy", "calligraphy＝書写 → 残りの「美術」が B"], chunks([("[ art ]", "美術", 4), ("and", "と", 1), ("calligraphy", "書写", 1)])),
     ("C：「伝統的な踊り」の行を並べる", ["地域の 伝統的な 踊り → a local traditional [ C ]", "local＝地域の、traditional＝伝統的な → 残りの「踊り」"], chunks([("a local", "地域の", 1), ("traditional", "伝統的な", 2), ("[ dance ]", "踊り", 4)])),
     ("つづりと形を確かめる", ["October は大文字の O で始める", "確かめ：Oct.（省略形）や 10（数字）は条件で×"], table(["書いた語", "チェック"], [["October", "大文字 O・省略しない"], ["art", "a のあとなので数えない名詞でよい"], ["dance", "a traditional のあと → 1つの踊り"]]))],
 terms=["calligraphy（カリグラフィ）書写", "traditional（トラディショナル）伝統的な"],
 miss=["× october（小文字）・Oct. → ○ October", "× arts／dances（a のあとに複数形）→ ○ dance"],
 touan=("この形で書けば各3点", "A <span class='fill'>October</span>　B <span class='fill'>art</span>　C <span class='fill'>dance</span><br>答 <span class='r'>A October　B art　C dance</span>"),
 prac=dict(
  q=("〔日本語のメモ〕みどり中学校 体育祭<br>日時：5月16日 土曜日 午前8時半～午後2時　場所：みどり中学校の運動場<br>"
     "・生徒がかいた絵が体育館にたくさん飾られます。<br>・保護者の方もリレーに参加できます。<br>"
     "〔英語のポスター〕<div class='en'>Sports Day at Midori Junior High School<br>Time &amp; Date: From 8:30 a.m. to 2 p.m. on Saturday, [ A ] 16th<br>"
     "・Many [ B ] drawn by our students will be put up in the gym.<br>・Parents can also join the [ C ].</div>"
     "〔日本語のメモ〕をもとに、空欄 A ～ C にあてはまる適切な1語を、それぞれ英語で書きなさい（省略した形や数字は使わない）。"),
  hint="メモとポスターを1行ずつ並べ、空欄の場所の日本語を探そう。月の名前は大文字で始める。",
  a="A May　B pictures　C relay",
  ss=[("A：日時の行を並べる", ["5月16日 → [ A ] 16th ← 5月", "May は大文字で始める"], table(["メモ", "ポスター"], [["5月 16日", "[ {{May}} ] 16th"]])),
      ("B：「絵」の行を並べる", ["生徒がかいた 絵 → Many [ B ] drawn by our students", "Many のあと → 複数形 pictures"], chunks([("Many", "たくさんの", 1), ("[ pictures ]", "絵", 4), ("drawn by our students", "生徒がかいた", 2)])),
      ("C：「リレー」の行を並べる", ["リレーに参加できる → join the [ C ]", "確かめ：relay は1語、the のあとなので s なし"], chunks([("Parents can also join", "保護者も参加できる", 1), ("the [ relay ]", "リレーに", 4)]))],
  touan=("この形で書けば各3点", "A <span class='fill'>May</span>　B <span class='fill'>pictures</span>　C <span class='fill'>relay</span><br>答 <span class='r'>A May　B pictures　C relay</span>")))

q2 = dict(no="問2", pt="4点", ttl="メモをもとに空欄に3語以上を書く",
 ask="「きっとすてきな1日になると思います！」を英語にするため、We are sure that [ D ] a nice day! の D に3語以上を書く。",
 prob=MEMO + "<br>" + POSTER + "問2 〔日本語のメモ〕をもとに、空欄 D に適切な3語以上の英語を書きなさい。",
 ans="you will have（例：it will be も可）", kata=K("that のあとは「主語＋動詞」の文にする", "未来のことなので will を使う", "空欄のあとの語（a nice day）につながる動詞を選ぶ"),
 first="聞かれているのは「that のあとの3語以上」。まず that のあとに主語と動詞が必要だと確かめる。→ We are sure that ～ は「～と確信している」で、～には文が入るから。",
 ss=[("文の形を決める", ["We are sure that ＋ 主語 ＋ 動詞 …", "← that のあとは文"], chunks([("We are sure", "きっと～と思う", 1), ("that", "～ということを", 2), ("主語＋動詞", "[ D ]", 4), ("a nice day!", "すてきな1日", 1)])),
     ("主語と動詞を選ぶ", ["「（みなさんが）すてきな1日を過ごす」→ you will have", "「（それが）すてきな1日になる」→ it will be", "なぜ？：未来のこと → will"], table(["主語", "will ＋ 動詞", "あと"], [["{{you}}", "{{will have}}", "a nice day"], ["it", "will be", "a nice day"]])),
     ("完成文を読む", ["We are sure that you will have a nice day!", "確かめ：3語（you／will／have）→ 条件OK"], chunks([("We are sure that", "きっと", 1), ("you will have", "みなさんは過ごす", 4), ("a nice day!", "すてきな1日を", 1)]))],
 terms=["be sure that ～ きっと～だと思う", "have a nice day すてきな1日を過ごす"],
 miss=["× will have（主語がない）→ ○ you will have", "× you have（未来にならない）→ ○ will を入れる"],
 touan=("この形で書けば4点", "We are sure that（ <span class='fill'>you will have</span> ）a nice day!<br><span class='wc'>語数：you(1) will(2) have(3)＝3語</span><br>答 <span class='r'>you will have</span>"),
 prac=dict(
  q=("〔日本語のメモ〕「きっとみなさんはお祭りを楽しむと思います。」<br>〔英語のポスター〕<div class='en'>I'm sure that [ D ] the festival.</div>"
     "〔日本語のメモ〕をもとに、空欄 D に適切な3語以上の英語を書きなさい。"),
  hint="that のあとは「主語＋動詞」。未来のことなので will を使う。「楽しむ」は enjoy。",
  a="you will enjoy",
  ss=[("文の形を決める", ["I'm sure that ＋ 主語 ＋ 動詞 ＋ the festival", "← that のあとは文"], chunks([("I'm sure that", "きっと", 1), ("主語＋動詞", "[ D ]", 4), ("the festival", "お祭りを", 1)])),
      ("主語と動詞を入れる", ["みなさんは → you／楽しむだろう → will enjoy", "確かめ：you will enjoy で3語"], chunks([("you", "みなさんは", 2), ("will enjoy", "楽しむだろう", 4)]))],
  touan=("この形で書けば4点", "I'm sure that（ <span class='fill'>you will enjoy</span> ）the festival.<br>答 <span class='r'>you will enjoy</span>")))

q3 = dict(no="問3", pt="4点", ttl="お礼の英文を2文以上で書く（条件英作文）",
 ask="文化祭に来てくれた人へのお礼を2文以上で書く。1文目は Thank you for に続けて「文化祭に来てくれてありがとう」、2文目は語群（best／make／new）から1語だけ使い、来年も来てもらえる内容。",
 prob=("問3 次は、学校ウェブサイトの画面の一部です。Suzuka は、文化祭後、来場してくれた方に対して、お礼の文を英語で掲載します。空欄 E に2文以上の英文を書きなさい。"
       "1文目は Thank you for に続けて、「私たちの文化祭に来てくれてありがとう。」となるように書き、2文目以降は【語群】の中の語を1語のみ使って、来年も文化祭に来場してもらえるような内容を書きなさい。<br>"
       "<div class='en'>To everyone who visited us,<br>[ E ]</div>【語群】・best　・make　・new"),
 ans="Thank you for coming to our culture festival. We will make our festival better next year, so please come again.",
 kata=K("1文目は条件どおり Thank you for ＋ 動詞の ing 形 にする", "2文目は語群から1語だけ選び、「来年も来たくなる」内容にする", "語群の語を2つ以上使っていないか、最後に確かめる"),
 first="聞かれているのは「お礼＋来年も来てもらう文」。まず1文目を条件どおりに作る。→ 1文目は形が決まっているので、確実に点がとれるから。",
 ss=[("1文目：Thank you for ＋ ing", ["来てくれて → coming（for のあとは ing 形）", "私たちの文化祭に → to our culture festival"], chunks([("Thank you for", "ありがとう", 1), ("coming", "来てくれて", 4), ("to our culture festival.", "私たちの文化祭に", 2)])),
     ("2文目：語群から1語を選ぶ", ["make → make our festival better（もっとよくする）", "new → new events（新しい行事）／best → do our best"], table(["語", "使い方の例", "意味"], [["{{make}}", "We will make our festival better.", "もっとよくします"], ["new", "We will have new events.", "新しい行事をします"], ["best", "We will do our best.", "全力をつくします"]])),
     ("来年に来てもらう言葉をつける", ["next year（来年）＋ please come again", "確かめ：語群の語は make の1語だけ → OK"], chunks([("We will make our festival better", "もっとよくします", 4), ("next year,", "来年は", 2), ("so please come again.", "また来てください", 1)]))],
 terms=["Thank you for ～ing ～してくれてありがとう", "make A better A をもっとよくする"],
 miss=["× Thank you for come → ○ for のあとは coming", "× make と new を両方使う → ○ 語群は1語だけ"],
 touan=("この形で書けば4点", "Thank you for coming to our culture festival.<br>We will make our festival better next year, so please come again.<br>"
        "<span class='wc'>別の例：Thank you for coming to our culture festival. We will show you new dances next year. Please come again!（new を使う）</span><br>答 <span class='r'>上の2文</span>"),
 prac=dict(
  q=("体育祭のあと、学校ウェブサイトに来場者へのお礼を英語でのせます。空欄に2文以上の英文を書きなさい。1文目は Thank you for に続けて「私たちの体育祭を見に来てくれてありがとう。」となるように書き、"
     "2文目以降は【語群】の語を1語のみ使って、来年も来てもらえるような内容を書きなさい。<br><div class='en'>To everyone who came to our Sports Day,<br>[ E ]</div>【語群】・enjoy　・wait　・practice"),
  hint="「見に来てくれて」は coming to see。2文目は語群から1語だけ。",
  a="Thank you for coming to see our Sports Day. We will practice harder for next year, so please come again.",
  ss=[("1文目を作る", ["Thank you for ＋ coming to see（見に来て）", "＋ our Sports Day"], chunks([("Thank you for", "ありがとう", 1), ("coming to see", "見に来てくれて", 4), ("our Sports Day.", "私たちの体育祭を", 2)])),
      ("2文目：語群から1語", ["practice → We will practice harder（もっと練習する）", "確かめ：enjoy・wait は使っていない"], chunks([("We will practice harder", "もっと練習します", 4), ("for next year,", "来年に向けて", 2), ("so please come again.", "また来てください", 1)]))],
  touan=("この形で書けば4点", "Thank you for coming to see our Sports Day. We will practice harder for next year, so please come again.<br>"
         "<span class='wc'>別の例：… We hope you will enjoy it again next year.（enjoy を使う）</span>")))

D2 = dict(n=2, title="日本語のメモ → 英語のポスター", pt="17点", intro=intro2, passage=passage2, qs=[q1, q2, q3])
