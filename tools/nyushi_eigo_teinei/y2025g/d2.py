# -*- coding: utf-8 -*-
from tk import *

MEMO = ('<div class="mondai" style="background:#fff"><span class="l" style="background:#E07B00">日本語のメモ</span>コバトンアニメフェスティバル<br>'
        '１ 日時：10月12日 <span class="hl">日曜日</span> 午前10時～午後4時　２ 場所：コバトン公園<br>'
        '３ 入場料金：1,000円（大人ひとり）18歳以上／500円（<span class="hl">子供</span>ひとり）<br>'
        '４ 特別イベント：声優さんたちが来てくれます！ 写真撮影や握手も可能です！<br>'
        '<span style="background:#E3F2FD">公園にはアニメポスターや新曲のCD，漫画本を販売するお店がたくさんあります。</span><span class="hl">また</span>，特別なプログラムも用意しています！</div>')

HEAD = daimon(2, "日本語のメモ → 英語のポスター", "17点",
    "アニメフェスティバルのお知らせの<b>日本語のメモ</b>を、<b>英語のポスター</b>にした。ポスターの空らんに英語を入れる。"
    "<br><b>メモとポスターは、同じことが同じ順番で書いてある。</b>メモの日本語を見れば何を書くかがわかる。",
    [("問1", "空らん A・B・C に英語1語（曜日・子ども・また）", "各3点", 3), ("問2", "空らん ① に3語以上（お店がたくさんある）", "4点", 2),
     ("問3", "ウェブサイトにのせる文を2文以上", "4点", 2)],
    extra=MEMO + dougu("メモ と ポスター は1行ずつ同じ",
      dt(["メモ（日本語）", "ポスター（英語）"], [["10月12日 日曜日", "on <b>【 A 】</b>, October 12th"], ["500円（子供ひとり）", "500 yen (For one <b>【 B 】</b>)"],
         ["お店がたくさんあります", "<b>【 ① 】</b> shops that sell …"], ["また、特別なプログラムも", "We <b>【 C 】</b> have a special program!"]])))

q1 = (qhead("大問2 問1", "メモを見て、空らんに英語1語を書く", "各3点（9点）") +
 mondai("〔日本語のメモ〕をもとに、空欄 A ～ C にあてはまる適切な1語を、それぞれ英語で書きなさい。なお、省略した形や数字は使わないものとします。") +
 yaru("空らんのまわりの英語と同じ意味の日本語を<b>メモの同じ行</b>で見つけ、<b>残った1語</b>を英語にする。") +
 dougu("曜日の名前（大文字で始める）",
  dt(["日", "月", "火", "水", "木", "金", "土"], [["<span class='r'>Sunday</span>", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]]) +
  dt(["日本語", "英語", "注意"], [["子ども（1人）", "child", "2人以上は children"], ["また（～も）", "also", "動詞（have）の前に置く"]])) +
 first("空らんのとなりの英語（October 12th・For one・have a special program）の意味を見る。", "わかる英語をメモで消していくと、空らんの日本語が1つ残る。") +
 step(1, "A：10月12日 ＿曜日",
  wg("on|!【 A 】,|^October 12th", "～に|？|10月12日", "") +
  "<p>メモは「10月12日 <span class='hl'>日曜日</span>」→ <span class='r'>Sunday</span>。</p>") +
 step(2, "B：500円（＿ひとり）",
  wg("500 yen|For|^one|!【 B 】", "500円|～用|1人の|？", "") +
  "<p>メモは「500円（<span class='hl'>子供</span>ひとり）」→ one（1人）のあとなので <span class='r'>child</span>（children ではない）。</p>") +
 step(3, "C：「また」特別なプログラムも",
  wg("We|!【 C 】|^have|^a special program!", "私たちは|？|用意している|特別なプログラム", "") +
  "<p>メモは「<span class='hl'>また</span>，特別なプログラムも」→ have の前に置く「また・～も」は <span class='r'>also</span>。</p>") +
 kotae("A Sunday　B child　C also", ["A <span class='r'>Sunday</span>（大文字の S で始める）　B <span class='r'>child</span>　C <span class='r'>also</span>"]) +
 machi(["sunday・Sun. と書く。→ 大文字で始めて、全部つづる。", "children と書く。→ one（1人）のあとは child。", "too と書く。→ too は文の最後。have の前は also。"]))

q2 = (qhead("大問2 問2", "空らん ① に3語以上の英語を書く", "4点") +
 mondai("〔日本語のメモ〕をもとに、空欄 ① に適切な3語以上の英語を書きなさい。<br><span class='en'>【 ① 】shops that sell anime posters, new CDs or comic books in the park.</span>") +
 yaru("メモの「公園には…お店が<b>たくさんあります</b>」を、shops の前に3語で書く。") +
 dougu("There are ～（～がある）",
  tiles([("There are", "～がある", 4, "2人以上・2つ以上"), ("many", "たくさんの", 3), ("shops", "お店", 1), ("in the park.", "公園に", 2)]) +
  dt(["1つ", "2つ以上"], [["There <b>is</b> a shop.", "There <b>are</b> many shops."]])) +
 first("空らんのうしろの shops（お店）が<b>複数</b>（s がついている）ことを見る。", "複数なので There <b>are</b>。") +
 step(1, "マスに入れる",
  boxes([("There", "", "a"), ("are", "～がある", "a"), ("many", "たくさんの", "a"), ("shops that sell … in the park.", "", "fix")]) +
  "<p>There are a lot of（5語）でもよい。</p>") +
 kotae("There are many", ["（ <span class='r'>There are many</span> ）shops that sell anime posters, new CDs or comic books in the park."], note="There are a lot of も正解") +
 machi(["There is many と書く。→ shops は複数なので are。", "There are だけ（2語）。→「たくさん」many を入れて3語。"]))

q3 = (qhead("大問2 問3", "ウェブサイトにのせる文を2文以上で書く", "4点") +
 mondai("英語版公式ウェブサイトの空欄 ② に2文以上の英語を書きなさい。1文目は <b>Do you</b> に続けて「アニメを見ることが好きですか。」とたずね、"
        "2文目以降は【語群】の中の語を<b>1語のみ</b>使って、ウェブサイトを見た人が参加したくなるような内容を書きなさい。<br>【語群】 buy ／ enjoy ／ join") +
 yaru("①「アニメを見ることが好きですか」（型）＋ ② 語群から<b>1語だけ</b>使った「来たくなる」文。") +
 dougu("like ～ing（～することが好き）と You can ～（～できます）",
  tiles([("Do you", "あなたは", 0), ("like", "好き", 1), ("watching", "見ること", 4, "ing の形"), ("anime?", "アニメを", 2)]) +
  "<p>「～することが好き」は <b>like ～ing</b> または <b>like to ～</b>。</p>") +
 first("1文目は型どおり。2文目は語群でいちばん使いやすい語（enjoy）を選ぶ。", "メモにある「特別なプログラム」を enjoy（楽しむ）と合わせると書きやすい。") +
 step(1, "1文目",
  boxes([("Do you", "", "fix"), ("like", "好き", "a"), ("watching", "見ること", "a"), ("anime?", "アニメ", "a")])) +
 step(2, "2文目（語群から1語）",
  dt(["使う語", "そのまま使える文", "意味"], [["<b>enjoy</b>", "You can enjoy a special program.", "特別なプログラムを楽しめます。"],
     ["<b>buy</b>", "You can buy new anime CDs at the shops.", "お店で新しいアニメのCDを買えます。"], ["<b>join</b>", "Please join our festival!", "フェスティバルに参加してください！"]])) +
 kotae("下の答案の形", ["Do you <span class='r'>like watching anime</span>?", "<span class='r'>You can enjoy a special program.</span>"]) +
 machi(["Do you like watch anime? と書く。→ like watching（または like to watch）。", "buy と enjoy を両方使う。→ 語群は1語だけ。", "Do you like anime? と書く。→「見ることが」が入っていない。"]))

CARDS = [HEAD, q1, q2, q3]
