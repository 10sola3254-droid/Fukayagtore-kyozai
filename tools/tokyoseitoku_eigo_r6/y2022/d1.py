# -*- coding: utf-8 -*-
from common import *

ASK1 = asklist([
    (1, "We are looking forward to seeing you（ ① ）homestay", "homestay の前の語"),
    (2, "タッカー家の人々はいつ海へ出かけるか", "go to the beach の文"),
    (3, "マックスの子供たちが自由な時間にしたいこと", "Our two children の文"),
    (4, "タッカー家の人々が見るのが好きな映画", "❹ movies を人ごとに集める"),
    (5, "Kylie loves（ ② ）animation movies", "loves のあとの形"),
    (6, "朝2番目に家を出る人・最後に帰る人", "❺ before / after で順番を並べる"),
    (7, "go to school with you（ ③ ）you stay", "2つの文をつなぐ語"),
    (8, "この文章の題名", "メール全体で何を書いているか"),
])

W1 = words([
    ("homestay parents", "ホウムステイ ペアレンツ", "ホームステイ先の両親"), ("find out", "ファインド アウト", "知る"), ("look forward to ～ing", "ルック フォーワード", "～するのを楽しみにする"),
    ("at the weekends", "ウィーケンズ", "週末に"), ("surf", "サーフ", "サーフィンをする"), ("theme park", "スィーム パーク", "テーマパーク"),
    ("free time", "フリー タイム", "自由な時間"), ("program", "プロウグラム", "番組"), ("adventure", "アドヴェンチャア", "冒険"),
    ("wife", "ワイフ", "妻"), ("animation", "アニメイション", "アニメ"), ("documentary", "ダキュメンタリィ", "記録番組"),
    ("leave home", "リーヴ ホウム", "家を出る"), ("both A and B", "ボウス", "AもBも両方"), ("just after ～", "ジャスト", "～のすぐあと"),
    ("get home", "ゲット ホウム", "帰宅する"), ("club activity", "クラブ アクティヴィティ", "部活動"), ("relax", "リラクス", "くつろぐ"),
])

def m(n, en_, ja):
    return sl(en_, ja, spk=f"マックス{n}")

P1 = passage("本文（ホームステイ先の父マックスからのEメール）",
 sl("Your homestay parents in Australia / have answered your e-mail / about your stay this spring.", "オーストラリアのホームステイ先の両親が / あなたのメールに返事をくれました / この春の滞在についての。") +
 para("Welcome!（ようこそ！）　Max Tucker　to me（マックス・タッカーから、私あて）") +
 m("❶", "Hello, Kenta. / Hope you are doing well.", "こんにちは、ケンタ。 / 元気だといいな。") +
 m("❷", "Thank you for your e-mail yesterday.", "昨日はメールをありがとう。") +
 sl("It was great / to find out some information about you.", "とてもよかった / 君についていくつか知ることができて。") +
 sl("[[1:We are looking forward to seeing you ( ① ) homestay]] / next spring.", "ホームステイ（①）君に会えるのを楽しみにしているよ / 来年の春の。") +
 m("❸", "I will try to answer your questions / in your e-mail.", "質問に答えてみるね / メールにあった。") +
 sl("[[2:First, at the weekends]] / [[2:we often go to the beach.]]", "まず、週末には / よく海に行くよ。") +
 sl("[[3:Our two children, Jason and Kylie,]] / [[3:love to surf and swim.]]", "うちの2人の子ども、ジェイソンとカイリーは / サーフィンと水泳が大好きなんだ。") +
 sl("I hope you like swimming too.", "君も水泳が好きだといいな。") +
 sl("Sometimes we also go / to the zoo, theme parks and shopping.", "ときどき行くこともある / 動物園やテーマパークや買い物に。") +
 sl("Please tell us / what you like to do in your free time.", "教えてね / 自由な時間に何をするのが好きか。") +
 m("❹", "[[8:Second,]] / we like to watch all kinds of TV programs and movies.", "2つ目に、 / ぼくたちはいろんなテレビ番組や映画を見るのが好きだよ。") +
 sl("[[4:I like action and adventure movies,]] / [[4:and my wife, Sheila, likes them too.]]", "ぼくはアクション映画と冒険映画が好きで、 / 妻のシーラも好きなんだ。") +
 sl("[[4:Kylie loves ( ② ) animation movies,]] / [[4:even Japanese ones.]]", "カイリーはアニメ映画を（②）のが大好き、 / 日本のアニメ映画もね。") +
 sl("Jason watches TV documentaries / about travel and animals.", "ジェイソンはテレビの記録番組を見るよ / 旅行や動物についての。") +
 m("❺", "[[8:About your last question,]] / we all leave home early in the morning.", "最後の質問について、 / ぼくたちはみんな朝早く家を出るよ。") +
 sl("[[6:I leave home before eight o'clock.]]", "ぼくは8時前に家を出る。") +
 sl("[[6:Both Kylie and Jason leave just after eight]] / to go to school, / [[6:but Kylie is always earlier than Jason.]]", "カイリーもジェイソンも8時すぐあとに出る / 学校に行くために、 / でもカイリーがいつもジェイソンより早い。") +
 sl("[[6:Sheila leaves after them.]]", "シーラは2人のあとに出る。") +
 sl("[[7:Kylie and Jason will go to school with you ( ③ ) you stay.]]", "君が滞在する（③）、カイリーとジェイソンは君といっしょに学校に行くよ。") +
 sl("We all get home / at about five o'clock in the evening.", "ぼくたちはみんな帰宅する / 夕方5時ごろに。") +
 sl("[[6:Sheila gets home before Kylie and Jason.]]", "シーラはカイリーとジェイソンより前に帰る。") +
 sl("[[6:Jason has club activity]] / [[6:and gets home after Kylie.]]", "ジェイソンは部活があって / カイリーのあとに帰る。") +
 sl("[[6:Then I get home just after them.]]", "そして、ぼくは2人のすぐあとに帰るんだ。") +
 sl("We like to have dinner early / and then relax.", "夕食を早く食べるのが好きで / それからくつろぐ。") +
 sl("I think / you get home late from school in Japan.", "思うんだけど / 日本では学校から遅く帰るよね。") +
 sl("It will be a big change for you here!", "こっちでは君にとって大きな変化になるよ！") +
 m("❻", "Message us anytime / if you have any more questions. / Max", "いつでもメッセージしてね / もっと質問があったら。 / マックス") +
 note("〔注〕theme parks テーマパーク／documentaries ドキュメンタリー（記録番組）"),
 how="英文はスラッシュ（／）で区切り、下に訳。❶❷…は段落の番号。色のついたところが答えの根拠（問の色と同じ）。")

def Q(n, ttl, jq, chs, body):
    return qcard(n, f"({n})", "", ttl, prob(jq + "次のア～エの中から1つ選び、記号で答えなさい。<br>" + en(chs)) + body)

q1 = Q(1, "on homestay（ホームステイで）", "文中の（ ① ）に入る単語を", "We are looking forward to seeing you ( ① ) homestay next spring.<br>ア by　イ for　ウ from　エ on",
 askline("homestay（ホームステイ）の前に置いて「ホームステイ<b>で</b>（ホームステイ中に）」となる語。") +
 steps([("空所の前後を見る。", chunks([("seeing you", "君に会うこと", 0), ("( ① )", "？", 4), ("homestay", "ホームステイ", 1), ("next spring", "来年の春", 2)])),
        "on は「～の上に」のほか、旅行などの「<b>～中で</b>」を表す（on a trip 旅行中で、on vacation 休暇中で）。"]) +
 ans("エ　on") +
 ox([("ア", "by　～によって", "×", "意味が合わない", ""), ("イ", "for　～のために", "×", "意味が合わない", ""),
     ("ウ", "from　～から", "×", "意味が合わない", ""), ("エ", "on　～中で", "○", "○", "on (a) homestay")], head=("", "選択肢の意味", "", "理由")) +
 miss("look forward to のあとは ～ing（seeing）。to see にしない。"))

q2 = Q(2, "weekends（週末）＝ 土曜日と日曜日", "タッカー家の人々はいつ海へ出かけますか。",
 "ア next spring　イ Saturdays and Sundays　ウ Saturdays only　エ weekdays",
 askline("海へ行く<b>とき</b>。「海へ行く」＝ <b>go to the beach</b>。") +
 link(2, [("Saturdays and Sundays", "土曜日と日曜日", "❸ First, at the weekends we often go to the beach.", "まず、週末にはよく海に行く")]) +
 bub("weekend ＝ 週末 ＝ <b>土曜日と日曜日</b>。weekday ＝ 平日（月〜金）。") +
 ans("イ") +
 ox([("ア", "来年の春", "×", "時", "ケンタが来る時期"),
     ("イ", "土曜日と日曜日", "○", "○", "❸ at the weekends"),
     ("ウ", "土曜日だけ", "×", "一部", "週末は土曜も日曜も"),
     ("エ", "平日", "×", "逆", "weekdays は月〜金")]))

q3 = Q(3, "Our two children（2人の子ども）の文", "マックスの子供たちは自由な時間に何をしたいと思っていますか。",
 "ア They like to go shopping and traveling.<br>イ They like to go swimming and surfing.<br>ウ They watch animal and animation movies.<br>エ They watch Japanese movies and television together.",
 askline("<b>子どもたち</b>（ジェイソンとカイリー）が<b>2人とも</b>好きなこと。") +
 link(3, [("go swimming and surfing", "泳ぎとサーフィンに行く", "❸ Our two children, Jason and Kylie, love to surf and swim.", "うちの2人の子どもはサーフィンと水泳が大好き")]) +
 ans("イ") +
 ox([("ア", "買い物と旅行に行くのが好き", "×", "人", "買い物は家族でときどき／旅行はジェイソンの番組"),
     ("イ", "泳ぎとサーフィンに行くのが好き", "○", "○", "❸ love to surf and swim"),
     ("ウ", "動物とアニメの映画を見る", "×", "一部", "動物はジェイソン、アニメはカイリーで別々"),
     ("エ", "日本の映画とテレビをいっしょに見る", "×", "ない", "together（いっしょに）とは書いていない")]) +
 miss("love to ～ ＝ ～するのが大好きだ。ウは1人ずつ別々の好みで、2人で「したいこと」ではない。"))

q4 = Q(4, "映画（movies）だけを人ごとに集める", "タッカー家の人々はどのような映画を見るのが好きですか。",
 "ア Action, adventure, animal, and travel movies.<br>イ Action, animal, animation, and travel movies.<br>ウ Adventure, action, animation, and Japanese movies.<br>エ Adventure, animation, Japanese animation, and action movies.",
 askline("家族が好きな<b>映画</b>（movies）。テレビ番組（TV）とは分ける。") +
 tbl(("だれ", "本文", "好きなもの"), [(">マックスとシーラ", "I like action and adventure movies, and … Sheila likes them too", "アクション映画・冒険映画"),
     (">カイリー", "Kylie loves ( ② ) animation movies, even Japanese ones", "アニメ映画・日本のアニメ映画"),
     ("ジェイソン", "Jason watches TV documentaries about travel and animals", "テレビの記録番組（映画ではない）")]) +
 bub("ones ＝ animation movies。Japanese ones ＝ <b>日本のアニメ映画</b>。") +
 ans("エ") +
 ox([("ア", "アクション・冒険・動物・旅行", "×", "ちがう", "動物・旅行はテレビ番組"),
     ("イ", "アクション・動物・アニメ・旅行", "×", "ちがう", "動物・旅行はテレビ番組"),
     ("ウ", "冒険・アクション・アニメ・日本の映画", "×", "ちがう", "日本の映画全部ではなく、日本のアニメ"),
     ("エ", "冒険・アニメ・日本のアニメ・アクション", "○", "○", "❹ の映画を全部集めた")]) +
 miss("travel・animal を映画と考えない。ジェイソンが見るのは TV documentaries（テレビの記録番組）。"))

q5 = Q(5, "love ～ing（～するのが大好き）", "（ ② ）に入る最も適切なものを", "Kylie loves ( ② ) animation movies, even Japanese ones.<br>ア watch　イ watched　ウ watches　エ watching",
 askline("loves（大好き）のあとに置く「<b>見ること</b>」の形。") +
 steps([("空所の前に動詞 loves がある。動詞をもう1つそのまま置けない。", chunks([("Kylie", "カイリーは", 0), ("loves", "大好きだ", 1), ("( ② )", "見ること", 4), ("animation movies", "アニメ映画を", 2)])),
        "「～すること」＝ <b>～ing</b>（または to ～）。選択肢にあるのは <b>watching</b>。"]) +
 ans("エ　watching") +
 ox([("ア", "watch", "×", "形が合わない", "動詞が2つ続く"), ("イ", "watched", "×", "形が合わない", "動詞が2つ続く"),
     ("ウ", "watches", "×", "形が合わない", "動詞が2つ続く"), ("エ", "watching", "○", "○", "love ～ing")], head=("", "選択肢", "", "理由")))

q6 = Q(6, "家を出る順・帰る順を図にする", "朝二番目に家を出るのは誰ですか？また、一番最後に帰宅するのは誰ですか？その組み合わせを",
 "ア 朝：Kylie　夕：Max　イ 朝：Kylie　夕：Sheila<br>ウ 朝：Max　夕：Jason　エ 朝：Max　夕：Sheila",
 askline("朝<b>2番目</b>に出る人と、夕方<b>最後</b>に帰る人。このメールの <b>I</b> は書いた人の<b>マックス</b>。") +
 steps([("朝、家を出る順番を並べる。", tbl(("本文", "わかること"), [("I leave home before eight o'clock.", "マックス（I）は8時前 → 1番"),
          ("Both Kylie and Jason leave just after eight …, but Kylie is always earlier than Jason.", "カイリー → ジェイソン（8時すぎ）"), ("Sheila leaves after them.", "シーラは2人のあと")]) +
          chunks([("Max", "1番", 0), ("Kylie", "2番", 4), ("Jason", "3番", 0), ("Sheila", "4番", 0)])),
        ("夕方、帰る順番を並べる。", tbl(("本文", "わかること"), [("Sheila gets home before Kylie and Jason.", "シーラが先"),
          ("Jason … gets home after Kylie.", "カイリー → ジェイソン"), ("Then I get home just after them.", "マックス（I）は最後")]) +
          chunks([("Sheila", "1番", 0), ("Kylie", "2番", 0), ("Jason", "3番", 0), ("Max", "最後", 4)]))]) +
 ans("ア　朝：Kylie　夕：Max") +
 ox([("ア", "朝カイリー・夕マックス", "○", "○", "朝 Max→Kylie、夕 …→Max"),
     ("イ", "朝カイリー・夕シーラ", "×", "逆", "シーラは最初に帰る"),
     ("ウ", "朝マックス・夕ジェイソン", "×", "ちがう", "マックスは朝1番"),
     ("エ", "朝マックス・夕シーラ", "×", "ちがう", "マックスは朝1番、シーラは最初に帰る")]) +
 miss("before ～ ＝ ～の前に、after ～ ＝ ～のあとに。A is earlier than B ＝ AはBより早い。"))

q7 = Q(7, "接続詞 when（～するとき）", "文中の（ ③ ）に入る単語を", "Kylie and Jason will go to school with you ( ③ ) you stay.<br>ア before　イ how　ウ when　エ where",
 askline("2つの文をつなぐ語。前も後ろも〈主語 ＋ 動詞〉。") +
 steps([("空所の前後を見る。", chunks([("Kylie and Jason will go to school with you", "2人は君と学校に行く", 1), ("( ③ )", "？", 4), ("you stay", "君が滞在する", 2)])),
        "「君が滞在する<b>とき</b>、いっしょに学校に行く」→ <b>when</b>。"]) +
 ans("ウ　when") +
 ox([("ア", "before　～の前に", "×", "時", "滞在する前には学校に行けない"), ("イ", "how　どのように", "×", "意味が合わない", ""),
     ("ウ", "when　～するとき", "○", "○", "～ when 主語 ＋ 動詞"), ("エ", "where　どこで", "×", "意味が合わない", "")], head=("", "選択肢の意味", "", "理由")))

q8 = Q(8, "題名：メール全体で何を書いているか", "この文章の題名として最も適切なものを",
 "ア An e-mail about Australia　イ E-mailing to Australia<br>ウ Homestay information　エ What to bring to Australia",
 askline("メール<b>全体</b>の内容を表す題名。1つの段落だけを見ない。") +
 tbl(("段落", "書いてあること"), [("❸ First,", "週末のすごし方（海・動物園・買い物）"), ("❹ Second,", "家族の好きな映画やテレビ"), ("❺ About your last question,", "家を出る・帰る時間")]) +
 bub("ケンタの質問に答えて、<b>ホームステイ先の家族の情報</b>を書いている。") +
 ans("ウ") +
 ox([("ア", "オーストラリアについてのメール", "×", "ちがう", "国の説明はない"),
     ("イ", "オーストラリアにメールを送ること", "×", "ちがう", "メールの送り方の話ではない"),
     ("ウ", "ホームステイの情報", "○", "○", "❸❹❺ 家族の生活の情報"),
     ("エ", "オーストラリアに持っていくもの", "×", "ない", "持ち物の話はない")]))

D1 = dict(n=1, title="Eメール（オーストラリアのホームステイ先から）", pt="", head=ASK1 + W1 + P1, qs=[q1, q2, q3, q4, q5, q6, q7, q8])
