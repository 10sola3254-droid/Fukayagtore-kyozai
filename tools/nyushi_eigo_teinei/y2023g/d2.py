# -*- coding: utf-8 -*-
from tk import *

MEMO = ('<div class="mondai" style="background:#fff"><span class="l" style="background:#C07000">日本語のメモ</span>彩中学校 吹奏楽部コンサート<br>'
        '日付：<span class="hl">５月</span>13日（土）　開演：午後１時30分　場所：彩中学校体育館<br>'
        '・たくさんの<span class="hl">有名な</span>曲を演奏します。<br>'
        '・<span class="hl">きっと</span>知っている曲もあり，楽しんで聞いてもらえると思います。<br>'
        '・コンサートに来られますか。<span style="background:#CFE4FF">友達や家族と来てはどうでしょうか。</span></div>')

HEAD = daimon(2, "日本語のメモ → コンサートにさそう英語のメール", "17点",
    "Mika が、アメリカ人の友達 Jenny を<b>吹奏楽部のコンサート</b>にさそうメールを書く。日本語のメモと英語のメールは、<b>同じ順に1行ずつ</b>ならんでいる。"
    "<br><b>メモの日本語を、そのまま英語にするだけ。</b>本文を読む問題ではない。",
    [("問1", "メモの日本語を英語1語に（A・B・C）", "各3点", 3), ("問2", "「来てはどう？」を3語以上で", "4点", 3), ("問3", "さそいを断るメールを2文以上", "4点", 2)],
    extra=MEMO)

q1 = (qhead("大問2 問1", "メモをもとに、空欄に英語1語を書く", "各3点（9点）") +
 mondai("〔日本語のメモ〕をもとに、空欄 A ～ C にあてはまる適切な1語を、それぞれ英語で書きなさい。なお、省略した形や数字は使わないものとします。<br>"
        "<span class='en'>Date: Saturday,【 A 】13<br>We're going to play a lot of【 B 】music.<br>I'm【 C 】that you know some of the music, and you can enjoy listening to it.</span>") +
 yaru("A・B・C のある行と<b>同じ行のメモ</b>を見て、黄色の日本語を英語1語にする。") +
 dougu("メモとメールは1行ずつ対応", dt(["メールの行", "メモの日本語", "英語"], [["Saturday,【A】13", "<span class='hl'>５月</span>13日（土）", "<b>May</b>"],
                                                     ["a lot of【B】music", "たくさんの<span class='hl'>有名な</span>曲", "<b>famous</b>"],
                                                     ["I'm【C】that ～", "<span class='hl'>きっと</span>～と思います", "<b>sure</b>"]])) +
 first("日付の行から始める。", "日付・曜日はかんたんで、まちがえにくい。") +
 step(1, "A：５月", wg("Date:|Saturday,|!【 May 】|13", "日付|土曜日|5月|13日", "日付：５月13日（土）") +
  "<p>月の名前は<b>大文字で始める</b>。may（小文字）は「～かもしれない」という別の言葉。</p>") +
 step(2, "B：有名な", wg("We're going to play|a lot of|!【 famous 】|music.", "演奏する予定|たくさんの|有名な|曲", "たくさんの有名な曲を演奏します。")) +
 step(3, "C：きっと～と思う", wg("I'm|!【 sure 】|that you know some of the music", "私は|きっと～だと思う|あなたが知っている曲もある", "きっと知っている曲もあると思います。") +
  tiles([("I'm sure that ～", "きっと～だと思う", 2)])) +
 kotae("A May　B famous　C sure", ["A <span class='r'>May</span>（大文字の M）", "B <span class='r'>famous</span>", "C <span class='r'>sure</span>"]) +
 machi(["A を may / 5 / fifth と書く。→ 数字・省略形は×。月は大文字の May。", "C を think と書く。→ I'm think とは言わない。I'm sure。"]))

q2 = (qhead("大問2 問2", "「来てはどう？」を3語以上で書く", "4点") +
 mondai("〔日本語のメモ〕をもとに、空欄 D に適切な3語以上の英語を書きなさい。<br><span class='en'>【 D 】come with your friends and family, too?</span>") +
 yaru("メモの「友達や家族と<b>来てはどうでしょうか</b>」の「<b>～してはどう？</b>」を英語にする。") +
 dougu("「～してはどう？」の型", tiles([("Why", "なぜ", 0), ("don't", "～しない", 0), ("you", "あなたは", 0), ("come …?", "来る", 2)]) +
  "<p><b>Why don't you ＋ 動詞の元の形 ～?</b> ＝「～してはどう？」（直訳は「なぜ～しないの？」）</p>") +
 first("（　）のうしろの <b>come</b> を見る。", "come は元の形 → 前は Why don't you がぴったり。") +
 step(1, "マスに入れる", boxes([("Why", "", "a"), ("don't", "", "a"), ("you", "", "a"), ("come with your friends and family, too?", "", "fix")])) +
 kotae("Why don't you", ["（ <span class='r'>Why don't you</span> ）come with your friends and family, too?"], note="Would you like to も正解") +
 machi(["How about you と書く。→ How about のあとは ～ing。come につながらない。", "Why you don't と書く。→ 順番は Why don't you。"]))

q3 = (qhead("大問2 問3", "さそいを断る返信メールを2文以上で書く", "4点") +
 mondai("Mika からの誘いを断る、Jenny の返信メールです。空欄 E に2文以上の英文を書きなさい。1文目は <b>I'm sorry, but</b> に続けて「コンサートに行けない」と伝え、"
        "2文目以降は【語群】の中の語を<b>1語のみ</b>使ってその理由を書きなさい。【語群】dentist　family　homework") +
 yaru("① 行けない　② 理由（語群から<b>1語だけ</b>）の2文を、型に入れて書く。") +
 dougu("2つの型", dt(["文", "型", "意味"], [["1文目", "I'm sorry, but <b>I can't go to the concert.</b>", "ごめんね、でもコンサートに行けない。"],
                                       ["2文目", "<b>I have to</b> ＋ 動詞 ～ / <b>I'm going to</b> ＋ 動詞 ～", "～しなければならない / ～する予定"]]) +
  dt(["語群", "理由の文", "意味"], [["dentist", "I have to go to the dentist that day.", "その日は歯医者に行かないといけない。"],
                                  ["family", "I'm going to visit my grandmother with my family.", "家族と祖母の家に行く予定。"],
                                  ["homework", "I have a lot of homework to do.", "やる宿題がたくさんある。"]])) +
 first("語群から<b>いちばん書きやすい1語</b>を選ぶ（dentist がかんたん）。", "使うのは1語だけ。2語使うと条件に合わない。") +
 step(1, "1文目", boxes([("I'm sorry, but", "", "fix"), ("I", "私は", "a"), ("can't", "できない", "a"), ("go", "行く", "a"), ("to", "～へ", "a"), ("the", "", "a"), ("concert.", "コンサート", "a")])) +
 step(2, "2文目（dentist）", boxes([("I", "私は", "a"), ("have", "", "a"), ("to", "～しないといけない", "a"), ("go", "行く", "a"), ("to", "～へ", "a"), ("the", "", "a"), ("dentist", "歯医者", "a"), ("that", "その", "a"), ("day.", "日", "a")])) +
 kotae("（例）I'm sorry, but I can't go to the concert. I have to go to the dentist that day.",
       ["I'm sorry, but <span class='r'>I can't go to the concert.</span>", "<span class='r'>I have to go to the dentist that day.</span>"]) +
 machi(["語群の語を2つ使う。→ 1語だけ。", "I don't go と書く。→「行けない」は can't go。", "1文で終わる。→ 2文以上。"]))

CARDS = [HEAD, q1, q2, q3]
