# -*- coding: utf-8 -*-
from core import *

ASK2 = asklist([
    (1, "ポスターの空欄 A・B・C に入る英語1語（メモの日本語を英語に）", "メモの同じ行の日本語"),
    (2, "空欄 ① に入る3語以上（お店がたくさんあります）", "「～がある」の型 There are ～"),
    (3, "ウェブサイトにのせる文を2文以上（Do you ～?＋語群から1語）", "決まった型に入れる"),
])

W2 = words([
    ("Sunday", "サンデイ", "日曜日"), ("entrance", "エントランス", "入場"), ("cost", "コスト", "料金"),
    ("adult", "アダルト", "大人"), ("child", "チャイルド", "子ども（1人）"), ("voice actor", "ヴォイス アクタァ", "声優"),
    ("shake hands", "シェイク ハンズ", "握手する"), ("sell", "セル", "売る"), ("comic book", "カミック ブック", "漫画本"),
    ("also", "オールソウ", "～もまた"), ("special program", "スペシャル プロウグラム", "特別なプログラム"), ("official website", "オフィシャル", "公式ウェブサイト"),
])

MEMO = ('<div class="prob" style="background:#fff"><span class="l" style="background:#C07000">日本語のメモ</span>コバトンアニメフェスティバル<br>'
        '１ 日時：10月12日 <span class="mk" style="background:#FFF2A3">日曜日</span> 午前10時～午後4時　２ 場所：コバトン公園<br>'
        '３ 入場料金：1,000円（大人ひとり）18歳以上／500円（<span class="mk" style="background:#FFF2A3">子供</span>ひとり）<br>'
        '４ 特別イベント：声優さんたちが来てくれます！ 写真撮影や握手も可能です！<br>'
        'たくさんの方にこのアニメフェスティバルに来てもらいたいと思っています。<span class="mk" style="background:#CFE4FF">公園にはアニメポスターや新曲のCD，漫画本を販売するお店がたくさんあります。</span>'
        '<span class="mk" style="background:#FFF2A3">また</span>，特別なプログラムも用意しています！ 入場チケットの購入を希望する方は，公式ウェブサイトをご覧ください。</div>')

P2 = passage("英語のポスター（メモと同じ順に並んでいる）",
 sl("Kobaton Anime Festival", "コバトンアニメフェスティバル") +
 sl("1 Time & Date: / From 10 a.m. to 4 p.m. / [[1:on【 A 】, October 12th]]", "1 日時： / 午前10時から午後4時 / 10月12日【A】") +
 sl("2 Place: Kobaton Park", "2 場所：コバトン公園") +
 sl("3 Entrance Cost: / 1,000 yen（For one adult）18 years or older / [[1:500 yen（For one【 B 】）]]", "3 入場料金： / 1,000円（大人1人）18歳以上 / 500円（【B】1人）") +
 sl("4 Special Event: / Voice actors are coming! / You can take photos / and shake hands with them!", "4 特別イベント： / 声優さんたちが来ます！ / 写真をとったり / 握手したりできます！") +
 sl("We want many people / to visit our Anime Festival.", "たくさんの人に来てほしいです / アニメフェスティバルに。") +
 sl("[[2:【 ① 】]] / [[2:shops that sell anime posters, new CDs or comic books]] / [[2:in the park.]]", "【①】 / アニメポスターや新しいCD、漫画本を売るお店が / 公園に。") +
 sl("We [[1:【 C 】]] have a special program!", "私たちは【C】特別なプログラムを用意しています！") +
 sl("Please visit our official website / if you want an entrance ticket.", "公式ウェブサイトを見てください / 入場チケットがほしい方は。"),
 how="メモの日本語の行と、ポスターの英語の行が1対1で対応しています。")

q1 = qcard(2, "問1", "各3点", "メモをもとに、空欄に英語1語を書く",
 prob("〔日本語のメモ〕をもとに、空欄 A ～ C にあてはまる適切な1語を、それぞれ英語で書きなさい。なお、省略した形や数字は使わないものとします。") +
 askline("A・B・C の場所にあたる日本語を、メモの<b>同じ行</b>から見つけて英語にする。") +
 link(1, [("on【 A 】, October 12th", "日時の行 → 10月12日 ＿曜日", "10月12日 日曜日", "Sunday", "→", "ポスター", "メモ"),
          ("For one【 B 】", "500円の行 → ＿ひとり", "500円（子供ひとり）", "child", "→", "ポスター", "メモ"),
          ("We【 C 】have a special program", "＿ 特別なプログラムも", "また，特別なプログラムも", "also", "→", "ポスター", "メモ")]) +
 bub("ポスターは、メモを<b>そのまま英語にしたもの</b>。B は one（1人）のあとなので<b>1人の形</b> child。C は「<b>また</b>～も」＝ also（have の前に置く）。") +
 grp(ans("A Sunday　B child　C also"), touan("この形で書けば各3点", "A <span class='fill'>Sunday</span>（大文字の S で始める）　B <span class='fill'>child</span>　C <span class='fill'>also</span>")) +
 gen([("sunday ／ Sun.", "Sunday", "曜日は大文字で始める。省略形は条件で×"),
      ("children", "child", "one（1人）のあとは1人の形"),
      ("too", "also", "too は文の最後に置く語。have の前には also")]))

q2 = qcard(2, "問2", "4点", "空欄に3語以上の英語を書く",
 prob("〔日本語のメモ〕をもとに、空欄 ① に適切な3語以上の英語を書きなさい。<br><span class='en'>【 ① 】shops that sell anime posters, new CDs or comic books in the park.</span>") +
 askline("「公園には…お店が<b>たくさんあります</b>」の、shops の前の部分（3語以上）。") +
 link(2, [("＿＿ shops that sell … in the park.", "＿＿ 売るお店 … 公園に", "お店がたくさんあります", "～がある → There are、たくさん → many", "←", "ポスター", "メモ")]) +
 kata(["___There are___ ___many___ shops … in the park."],
      [("There are many（shops）", "たくさんの（お店）があります"), ("There are a lot of（shops）", "たくさんの（お店）があります")],
      note="「（場所）に～がある」は There is ／ There are。shops は複数なので are。") +
 grp(ans("There are many", "There are a lot of も可"), touan("この形で書けば4点", "（ <span class='fill'>There are many</span> ）shops that sell …　<span class='wc'>There(1) are(2) many(3)＝3語</span>")) +
 gen([("There is many", "There are many", "shops は複数 → are"),
      ("There are（2語）", "There are many", "「たくさん」を入れて3語以上"),
      ("Many shops are", "There are many", "後ろに shops があるので、前に置くのは There are many")]))

q3 = qcard(2, "問3", "4点", "ウェブサイトにのせる文を2文以上で書く",
 prob("次は、Kobaton Anime Festival の英語版公式ウェブサイトの画面です。空欄 ② に2文以上の英語を書きなさい。"
      "1文目は <b>Do you</b> に続けて「アニメを見ることが好きですか。」とたずね、2文目以降は【語群】の中の語を<b>1語のみ</b>使って、ウェブサイトを見た人が参加したくなるような内容を書きなさい。<br>"
      "<span class='en'>Kobaton Anime Festival is coming!<br>【 ② 】<br>1 Time &amp; Date: 10 a.m. - 4 p.m., October 12th.　2 Place: Kobaton Park</span>　【語群】・buy　・enjoy　・join") +
 askline("①「アニメを見ることが好きですか」　②語群から1語だけ使って「来たくなる」内容。") +
 kata(["① Do you like ___to watch／watching___ anime?",
       "② You can ___buy／enjoy／join を使った文___ ."],
      [("You can enjoy a special program.", "特別なプログラムを楽しめます。〔enjoy〕"),
       ("You can buy new anime CDs at the shops.", "お店で新しいアニメのCDを買えます。〔buy〕"),
       ("Please join our festival!", "フェスティバルに参加してください！〔join〕"),
       ("You can meet voice actors there.", "そこで声優さんに会えます。（語群を使わない文は足してもよい）")],
      note="「～することが好き」は like to ～ ／ like ～ing。メモやポスターに書いてあること（特別なプログラム・お店・声優）を使うと書きやすい。") +
 touan("答え　この形で書けば4点", "Do you <span class='fill'>like to watch anime</span>?<br>"
       "<span class='fill'>You can enjoy a special program.</span><br>"
       "<span class='wc'>別の例：Do you like watching anime? You can buy new CDs and comic books there.（buy を使う）</span>") +
 gen([("Do you like watch anime?", "like to watch ／ like watching", "like のあとに動詞をそのまま続けない"),
      ("buy と enjoy を両方使う", "1語だけ", "条件で「1語のみ」"),
      ("Do you like anime?", "like to watch anime", "「見ることが」が入っていない"),
      ("1文だけ", "2文以上", "たずねる文＋参加したくなる文")]))

D2 = dict(n=2, title="日本語のメモ → 英語のポスター", pt="17点", head=ASK2 + W2 + MEMO + P2, qs=[q1, q2, q3])
