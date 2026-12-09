# -*- coding: utf-8 -*-
from tk import *

MEMO = ('<div class="mondai" style="background:#fff"><span class="l" style="background:#E07B00">日本語のメモ</span>彩の国中学校　文化祭<br>'
        '日時：<span class="hl">10月</span>2日　金曜日　午前9時～午後3時　場所：彩の国中学校<br>'
        '・生徒による<span class="hl">美術</span>と書写の作品が壁にたくさん掲示されます。<br>・吹奏楽部によるコンサートが今年も開催されます。<br>'
        '・地域の方々と2年生たちが地域の伝統的な<span class="hl">踊り</span>をお見せします。<br>'
        '・<span style="background:#E3F2FD">きっとすてきな1日になると思います！</span>　・詳しい情報は学校ウェブサイトへ。</div>')

HEAD = daimon(2, "日本語のメモ → 英語のポスター", "17点",
    "Suzuka が、文化祭のお知らせの<b>日本語のメモ</b>を、<b>英語のポスター</b>にした。ポスターの空らんに英語を入れる。"
    "<br><b>メモとポスターは、同じことが同じ順番で書いてある。</b>だから英語が読めなくても、メモの日本語を見れば何を書くかがわかる。",
    [("問1", "空らん A・B・C に英語1語（月・美術・踊り）", "各3点", 3), ("問2", "空らん D に3語以上（すてきな1日を過ごす）", "4点", 2),
     ("問3", "来てくれた人へのお礼を2文以上", "4点", 2)],
    extra=MEMO + dougu("メモ と ポスター は1行ずつ同じ",
      dt(["メモ（日本語）", "ポスター（英語）"], [["10月2日 金曜日", "on Friday, <b>【 A 】</b> 2nd"], ["美術と書写の作品", "works of <b>【 B 】</b> and calligraphy"],
         ["地域の伝統的な踊り", "a local traditional <b>【 C 】</b>"], ["きっとすてきな1日になると思います", "We are sure that <b>【 D 】</b> a nice day!"]])))

q1 = (qhead("大問2 問1", "メモを見て、空らんに英語1語を書く", "各3点（9点）") +
 mondai("〔日本語のメモ〕をもとに、空欄 A ～ C にあてはまる適切な1語を、それぞれ英語で書きなさい。なお、省略した形や数字は使わないものとします。") +
 yaru("空らんのまわりの英語と同じ意味の日本語を<b>メモの同じ行</b>で見つけ、<b>残った1語</b>を英語にする。") +
 dougu("月の名前（大文字で始める）",
  dt(["1月", "2月", "3月", "4月", "5月", "6月"], [["January", "February", "March", "April", "May", "June"]]) +
  dt(["7月", "8月", "9月", "<span class='r'>10月</span>", "11月", "12月"], [["July", "August", "September", "<span class='r'>October</span>", "November", "December"]])) +
 first("空らんのとなりの英語（2nd・and calligraphy・local traditional）の意味を見る。", "わかる英語をメモで消していくと、空らんに入る日本語が1つだけ残る。") +
 step(1, "A：「2日」の前 → 月",
  wg("on Friday,|!【 A 】|^2nd", "金曜日に|？|2日", "", None) +
  "<p>メモは「<span class='hl'>10月</span>2日 金曜日」。2nd（2日）の前に来るのは月 → <span class='r'>October</span>。</p>") +
 step(2, "B：「書写」と並ぶもの",
  wg("works|of|!【 B 】|and|^calligraphy", "作品|～の|？|と|書写", "") +
  "<p>メモは「<span class='hl'>美術</span>と書写の作品」。calligraphy＝書写 なので、残りは「美術」→ <span class='r'>art</span>。</p>") +
 step(3, "C：「地域の 伝統的な ＿＿」",
  wg("a|^local|^traditional|!【 C 】", "1つの|地域の|伝統的な|？", "") +
  "<p>メモは「地域の伝統的な<span class='hl'>踊り</span>」→ <span class='r'>dance</span>。a（1つの）があるので s はつけない。</p>") +
 kotae("A October　B art　C dance", ["A <span class='r'>October</span>（大文字の O で始める）　B <span class='r'>art</span>　C <span class='r'>dance</span>"]) +
 machi(["october（小文字）・Oct.（省略）・10（数字）と書く。→ 月の名前は大文字で始め、全部つづる。", "arts・dances と書く。→ a があるので1つ。s はいらない。", "picture（絵）と書く。→「美術」は art。"]))

q2 = (qhead("大問2 問2", "空らん D に3語以上の英語を書く", "4点") +
 mondai("〔日本語のメモ〕をもとに、空欄 D に適切な3語以上の英語を書きなさい。<br><span class='en'>We are sure that【 D 】a nice day!</span>") +
 yaru("メモの「きっと<b>すてきな1日になる</b>と思います」を、<b>主語＋will＋動詞</b>の形にする。") +
 dougu("that のあとは「だれが ＋ どうする」",
  tiles([("We are sure", "きっと～と思う", 0), ("that", "～ということ", 0), ("you", "だれが", 1, "主語"), ("will have", "過ごすだろう", 4, "will＋動詞"), ("a nice day", "すてきな1日を", 2)]) +
  "<p>that のあとは「文」。<b>だれが（主語）</b>と<b>どうする（動詞）</b>が必要。これからのことなので <b>will</b> を使う。</p>") +
 first("空らんのあとの a nice day（すてきな1日）を見て、「すてきな1日を<b>過ごす</b>」＝ have a nice day を思い出す。", "have a nice day（よい1日を）は決まった言い方。あとは主語と will をつけるだけ。") +
 step(1, "主語を決める → you（あなたたち）",
  "<p>文化祭に来る人に向けたポスター → 「<b>あなたたちは</b>すてきな1日を過ごすでしょう」。</p>") +
 step(2, "マスに1語ずつ入れる",
  boxes([("We are sure that", "", "fix"), ("you", "あなたは", "a"), ("will", "～だろう", "a"), ("have", "過ごす", "a"), ("a nice day!", "", "fix")]) +
  "<p>3語ちょうど。<b>it will be</b>（それは～になるだろう）も正解。</p>") +
 kotae("you will have", ["We are sure that（ <span class='r'>you will have</span> ）a nice day!"], note="it will be も正解") +
 machi(["will have と書く（主語がない）。→ that のあとには「だれが」が必要。", "you have と書く（2語）。→ 3語以上。未来なので will を入れる。"]))

q3 = (qhead("大問2 問3", "お礼の英文を2文以上で書く", "4点") +
 mondai("Suzuka は、文化祭後、来場してくれた方に対してお礼の文を英語で掲載します。空欄 E に2文以上の英文を書きなさい。"
        "1文目は Thank you for に続けて「私たちの文化祭に来てくれてありがとう。」となるように書き、2文目以降は【語群】の中の語を1語のみ使って、来年も文化祭に来場してもらえるような内容を書きなさい。"
        "<br>【語群】 best ／ make ／ new") +
 yaru("① お礼の文（決まった型）　② 語群から<b>1語だけ</b>使って「来年も来てね」の文。") +
 dougu("Thank you for ～ing（～してくれてありがとう）",
  tiles([("Thank you for", "～してくれてありがとう", 0), ("coming", "来ること", 4, "ing の形"), ("to our culture festival.", "私たちの文化祭に", 2)]) +
  "<p>for のあとの動詞は <b>ing の形</b>（come → coming）。</p>") +
 first("1文目は型どおりに書く。2文目は、語群で<b>いちばん使いやすい語</b>を1つ選ぶ。", "1文目は全員同じ答え。2文目は型を1つ覚えておけばよい。") +
 step(1, "1文目（型どおり）",
  boxes([("Thank you for", "", "fix"), ("coming", "来ること", "a"), ("to", "～に", "a"), ("our", "私たちの", "a"), ("culture", "文化", "a"), ("festival.", "祭り", "a")])) +
 step(2, "2文目（語群から1語）＋ 3文目（また来てね）",
  dt(["使う語", "そのまま使える文", "意味"], [["<b>make</b>", "We will make our festival better next year.", "来年は文化祭をもっとよくします。"],
     ["<b>new</b>", "We will have new events next year.", "来年は新しい行事をします。"], ["<b>best</b>", "We will do our best next year, too.", "来年も全力をつくします。"]]) +
  "<p>最後に <b>Please come again!</b>（また来てください！）をつけると、もっと伝わる。語群の語は<b>1つだけ</b>。</p>") +
 kotae("下の答案の形", ["Thank you for <span class='r'>coming to our culture festival</span>.", "<span class='r'>We will make our festival better next year. Please come again!</span>"]) +
 machi(["Thank you for come と書く。→ for のあとは coming。", "make と new を両方使う。→ 語群の語は1語だけ。", "文の最初を小文字で書く。→ We のように大文字で始める。"]))

CARDS = [HEAD, q1, q2, q3]
