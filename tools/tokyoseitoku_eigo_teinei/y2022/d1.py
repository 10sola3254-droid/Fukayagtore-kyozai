# -*- coding: utf-8 -*-
from ts import *

PM = [("❷", "メールありがとう。来年の春のホームステイ（①）君に会えるのを楽しみにしている"),
      ("❸", "まず、週末はよく海へ。2人の子ども（ジェイソンとカイリー）はサーフィンと水泳が大好き。ときどき動物園・テーマパーク・買い物"),
      ("❹", "2つ目に、映画とテレビ。マックスとシーラ：アクション・冒険映画。カイリー：アニメ映画（日本のも）。ジェイソン：テレビの旅行・動物の記録番組"),
      ("❺", "最後の質問。朝：マックス8時前 → カイリー → ジェイソン → シーラ。夕方：シーラ → カイリー → ジェイソン → マックス"),
      ("❻", "質問があればいつでもメッセージしてね")]

HEAD = head(1, "Eメール（オーストラリアのホームステイ先から）",
    "<b>ケンタ</b>がこの春ホームステイするオーストラリアの家の父<b>マックス</b>から、ケンタの質問に答えるメールが届いた。家族は4人（マックス・妻シーラ・ジェイソン・カイリー）。",
    [("(1)", "seeing you（　）homestay", 3), ("(2)", "家族が海へ行くとき", 2), ("(3)", "子どもたちがしたいこと", 2), ("(4)", "家族が好きな映画", 3),
     ("(5)", "loves（　）の形", 2), ("(6)", "朝2番目に出る人・最後に帰る人", 3), ("(7)", "2つの文をつなぐ語", 2), ("(8)", "メールの題名", 2)],
    extra=dougu("メールの地図（日本語で）", pmap(PM, set(), "") + "<p>このメールの <b>I</b> は書いた人＝<b>マックス</b>。you はケンタ。</p>"))

MON = "次のア～エの中から1つ選び、記号で答えなさい。<br>"

q1 = card(1, 1, "on homestay（ホームステイで）",
 "文中の（ ① ）に入る単語を" + MON + en("We are looking forward to seeing you ( ① ) homestay next spring.") + ch("ア by", "イ for", "ウ from", "エ on"),
 "homestay の前に置いて「ホームステイ<b>で</b>（ホームステイ中に）」となる語を選ぶ。",
 ("on ＝ ～中で（旅行など）", dt(["英語", "意味"], [["on a trip", "旅行中で"], ["on vacation", "休暇中で"], ["<span class='r'>on homestay</span>", "<span class='r'>ホームステイで</span>"]])),
 ("（　）のすぐあとの homestay を見る。", "旅行やホームステイの「～で」は on。"),
 [("文を1語ずつ", pmap(PM, 0) + wg("We are looking forward to|seeing you|!( ① )|^homestay|next spring.", "楽しみにしている|君に会うこと|～で|ホームステイ|来年の春", "来年の春のホームステイで君に会えるのを楽しみにしている。")),
  ("選択肢を消す", ox([("ア", "by（～によって）", "×", "ちがう", ""), ("イ", "for（～のために）", "×", "ちがう", ""), ("ウ", "from（～から）", "×", "ちがう", ""), ("エ", "on（～中で）", "○", "○", "on homestay")]))],
 "エ　on", ["「ホームステイのために」と考えて for にする。→ 旅行などの「～で」は on。"])

q2 = card(1, 2, "家族が海へ行くとき",
 "タッカー家の人々はいつ海へ出かけますか。" + MON + en("ア next spring　イ Saturdays and Sundays　ウ Saturdays only　エ weekdays"),
 "「海へ行く」＝ <b>go to the beach</b> の文をさがし、<b>いつ</b>の言葉を見る。",
 ("weekend ＝ 週末", dt(["英語", "意味"], [["<span class='r'>weekend</span>", "<span class='r'>週末 ＝ 土曜日と日曜日</span>"], ["weekday", "平日（月〜金）"]])),
 ("❸で beach に印をつける。", "その文の最初に「いつ」がある。"),
 [("❸ を1語ずつ", pmap(PM, 1) + wg("First,|!at the weekends|we|often|^go to the beach.", "まず|週末に|ぼくたちは|よく|海に行く", "まず、週末にはよく海に行くよ。")),
  ("選択肢を消す", ox([("ア", "来年の春", "×", "時", "ケンタが来る時期"), ("イ", "土曜日と日曜日", "○", "○", "weekends"), ("ウ", "土曜日だけ", "×", "一部", "日曜日もふくむ"), ("エ", "平日", "×", "逆", "weekdays は月〜金")]))],
 "イ", ["next spring（ア）にする。→ それはケンタが来る時期。"])

q3 = card(1, 3, "子どもたちがしたいこと",
 "マックスの子供たちは自由な時間に何をしたいと思っていますか。" + MON +
 en("ア They like to go shopping and traveling.<br>イ They like to go swimming and surfing.<br>ウ They watch animal and animation movies.<br>エ They watch Japanese movies and television together."),
 "<b>Our two children</b>（2人の子ども）の文をさがし、<b>2人とも</b>好きなことを見る。",
 ("love to ～ ＝ ～するのが大好き", tiles([("love", "大好き", 1), ("to surf", "サーフィンすること", 4), ("and swim", "と泳ぐこと", 4)])),
 ("❸で Our two children に印をつける。", "子ども2人のことは、そこに書いてある。"),
 [("❸ を1語ずつ", pmap(PM, 1) + wg("^Our two children,|Jason and Kylie,|love to|!surf and swim.", "うちの2人の子ども|ジェイソンとカイリー|～するのが大好き|サーフィンと水泳", "2人の子どもはサーフィンと水泳が大好き。")),
  ("選択肢を消す", ox([("ア", "買い物と旅行", "×", "人", "買い物は家族で、ときどき"), ("イ", "水泳とサーフィン", "○", "○", "love to surf and swim"),
                     ("ウ", "動物とアニメの映画", "×", "一部", "動物はジェイソン（テレビ）、アニメはカイリー"), ("エ", "いっしょに日本の映画", "×", "ない", "together とは書いていない")]))],
 "イ", ["映画の話（ウ）にする。→ 2人別々の好みで、「2人とも」ではない。"])

q4 = card(1, 4, "家族が好きな映画",
 "タッカー家の人々はどのような映画を見るのが好きですか。" + MON +
 en("ア Action, adventure, animal, and travel movies.<br>イ Action, animal, animation, and travel movies.<br>ウ Adventure, action, animation, and Japanese movies.<br>エ Adventure, animation, Japanese animation, and action movies."),
 "❹から<b>映画（movies）</b>だけを人ごとに集める。<b>テレビ（TV）</b>は入れない。",
 ("ones ＝ 前に出た名詞のくり返し", "<p>Japanese ones の ones ＝ animation movies。つまり<b>日本のアニメ映画</b>。</p>"),
 ("❹で movies と TV に別々の印をつける。", "映画とテレビを分ければ、選択肢がしぼれる。"),
 [("❹ を人ごとに表にする", pmap(PM, 2) + tb(["だれ", "本文", "映画？"], [["マックス・シーラ", "action and adventure movies", "<span class='r'>○ アクション・冒険</span>"], ["カイリー", "animation movies, even Japanese ones", "<span class='r'>○ アニメ・日本のアニメ</span>"], ["ジェイソン", "TV documentaries about travel and animals", "× テレビ番組"]])),
  ("選択肢を消す", ox([("ア", "アクション・冒険・動物・旅行", "×", "ちがう", "動物・旅行はテレビ"), ("イ", "アクション・動物・アニメ・旅行", "×", "ちがう", "動物・旅行はテレビ"),
                     ("ウ", "冒険・アクション・アニメ・日本の映画", "×", "一部", "日本のアニメ映画"), ("エ", "冒険・アニメ・日本のアニメ・アクション", "○", "○", "映画を全部集めた")]))],
 "エ", ["animal・travel も映画と考える。→ ジェイソンが見るのは TV（テレビの記録番組）。"])

q5 = card(1, 5, "love ～ing（～するのが大好き）",
 "（ ② ）に入る最も適切なものを" + MON + en("Kylie loves ( ② ) animation movies, even Japanese ones.") + ch("ア watch", "イ watched", "ウ watches", "エ watching"),
 "loves（動詞）のあとに、もう1つ動詞をそのまま置けない。「<b>見ること</b>」の形にする。",
 ("love ～ing ＝ ～するのが大好き", tiles([("loves", "大好き（動詞）", 1), ("watching", "見ること", 4), ("animation movies", "アニメ映画を", 2)])),
 ("（　）の前の loves を見る。", "動詞のあとに「～すること」を置く形。"),
 [("文を1語ずつ", pmap(PM, 2) + wg("Kylie|*loves|!( ② )|animation movies,|even Japanese ones.", "カイリーは|大好き|見ること|アニメ映画を|日本のものも", "カイリーはアニメ映画を見るのが大好き。")),
  ("選択肢を消す", ox([("ア", "watch", "×", "形", "動詞が2つ続く"), ("イ", "watched", "×", "形", "動詞が2つ続く"), ("ウ", "watches", "×", "形", "動詞が2つ続く"), ("エ", "watching", "○", "○", "love ～ing")]))],
 "エ　watching", ["主語が Kylie だから watches にする。→ s がつくのは loves の方。"])

q6 = card(1, 6, "朝2番目に出る人・最後に帰る人",
 "朝二番目に家を出るのは誰ですか？また、一番最後に帰宅するのは誰ですか？その組み合わせを" + MON +
 "ア 朝：Kylie　夕：Max　イ 朝：Kylie　夕：Sheila<br>ウ 朝：Max　夕：Jason　エ 朝：Max　夕：Sheila",
 "❺の文を1つずつ読み、<b>順番の列</b>を作る。<b>I</b> ＝ 書いた人の<b>マックス</b>。",
 ("順番の言葉", dt(["英語", "意味"], [["before ～", "～の前に"], ["after ～", "～のあとに"], ["A is earlier than B", "AはBより早い"]])),
 ("❺の I をマックスに書きかえる。", "だれのことかがはっきりして、順番が作れる。"),
 [("朝、家を出る順", pmap(PM, 3) + tb(["本文", "わかること"], [["I leave home before eight", "マックス：8時前 → 1番"], ["Kylie is always earlier than Jason", "カイリー → ジェイソン"], ["Sheila leaves after them", "シーラ：最後"]]) +
   tiles([("Max", "1番", 0), ("Kylie", "2番", 4), ("Jason", "3番", 0), ("Sheila", "4番", 0)])),
  ("夕方、帰る順", tb(["本文", "わかること"], [["Sheila gets home before Kylie and Jason", "シーラが先"], ["Jason … gets home after Kylie", "カイリー → ジェイソン"], ["I get home just after them", "マックス：最後"]]) +
   tiles([("Sheila", "1番", 0), ("Kylie", "2番", 0), ("Jason", "3番", 0), ("Max", "最後", 4)]))],
 "ア　朝：Kylie　夕：Max", ["I をケンタと考える。→ メールの I は書いた人＝マックス。"])

q7 = card(1, 7, "接続詞 when（～するとき）",
 "文中の（ ③ ）に入る単語を" + MON + en("Kylie and Jason will go to school with you ( ③ ) you stay.") + ch("ア before", "イ how", "ウ when", "エ where"),
 "（　）の前も後ろも〈主語＋動詞〉。2つの文を<b>意味</b>でつなぐ語を選ぶ。",
 ("文と文をつなぐ when", tiles([("2人は君と学校に行く", "", 1), ("when", "～するとき", 4), ("you stay", "君が滞在する", 2)])),
 ("（　）のあとの you stay（君が滞在する）を訳す。", "「滞在する<b>とき</b>」なら意味が通る。"),
 [("文を1語ずつ", pmap(PM, 3) + wg("Kylie and Jason|will go to school|with you|!( ③ )|^you stay.", "カイリーとジェイソンは|学校に行く|君と|～するとき|君が滞在する", "君が滞在するとき、2人は君といっしょに学校に行く。")),
  ("選択肢を消す", ox([("ア", "before（～の前に）", "×", "時", "来る前は学校に行けない"), ("イ", "how（どのように）", "×", "ちがう", ""), ("ウ", "when（～するとき）", "○", "○", ""), ("エ", "where（どこで）", "×", "ちがう", "")]))],
 "ウ　when", ["before にする。→ ケンタが来る前に、いっしょに学校へは行けない。"])

q8 = card(1, 8, "メールの題名",
 "この文章の題名として最も適切なものを" + MON + en("ア An e-mail about Australia　イ E-mailing to Australia<br>ウ Homestay information　エ What to bring to Australia"),
 "題名は<b>メール全体</b>の内容。First・Second・last question の段落を順に見る。",
 ("First, Second, … ＝ 話の区切り", "<p>マックスはケンタの<b>質問</b>に、1つ目・2つ目・最後と順に答えている。</p>"),
 ("❸❹❺の最初の言葉に印をつける。", "3つの段落が何の話かを並べれば、全体がわかる。"),
 [("段落ごとの話", pmap(PM, [1, 2, 3]) + tb(["段落", "話"], [["❸ First,", "週末のすごし方"], ["❹ Second,", "家族の好きな映画・テレビ"], ["❺ About your last question,", "家を出る・帰る時間"]]) +
   "<p>全部、ホームステイ先の<b>家族の情報</b> → <span class='r'>ウ</span>。</p>"),
  ("選択肢を消す", ox([("ア", "オーストラリアについて", "×", "ちがう", "国の説明はない"), ("イ", "オーストラリアにメールする", "×", "ちがう", ""), ("ウ", "ホームステイの情報", "○", "○", "❸❹❺"), ("エ", "持っていくもの", "×", "ない", "")]))],
 "ウ", ["Australia が何度も出るのでアにする。→ 書いてあるのは国ではなく家族のこと。"])

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7, q8]
