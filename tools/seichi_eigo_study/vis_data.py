# -*- coding: utf-8 -*-
"""文法問題の図解データ（2026-12-16）。キー＝(セット, 大問, 小問)。並べかえは build.py が「完成した文」の図を自動で足す。
部品は vis_kit.py（B=文の色分け・P=形・W=書きかえの対応・T=時の線・TB=表・PI=絵・C=くらべる棒）"""
from vis_kit import B, P, W, T, TB, PI, C

V = {}


def add(book, X, n, *scenes):
    V[(book, X, n)] = list(scenes)


# よく使う図
def T_since(start, now_lab="今", bar="ずっと続いている"):
    return T("過去から今まで「ずっと」", f"8:{start}:📅;88:{now_lab}:🙋", f"8-88:{bar}", "過去に始まって<b>今も続いている</b> → <b>have / has ＋ 過去分詞</b>（現在完了）。")


def T_past(lab, emoji="📅"):
    return T("いつの話？", f"30:{lab}:{emoji};80:今:🙋::#9aa5b5", None, "<b>過去</b>の1回のこと → 動詞は<b>過去形</b>。")


def T_habit(lab):
    return T("毎日くりかえすこと（習慣）", f"15:{lab}:🔁;35:{lab}:🔁;55:{lab}:🔁;75:今も:🔁", None, "今も毎日くりかえしている → <b>現在形</b>。主語が he / she / 1人なら <b>-s / -es</b>。")


# ================= 2023 第1回 =================
b = "y2023_1"
add(b, "B", 1,
    P("「〜してはいけない」の形", "Don't:x:してはいけない|＋:n|動詞の原形:v:be / go / eat …", "<b>Don't のあとは動詞の原形</b>。late（遅れて）は動詞ではないので、be をつけて <b>be late</b>（遅刻する）。", ex="Don't <b>be</b> late. ／ Don't <b>run</b> here."),
    B("文の形", "Don't:x:してはいけない|be:v:原形*|late:c:遅れて|for school:m:学校に", "late だけでは動詞がない → <b>be</b> が必要。is / are は原形ではない。"))
add(b, "B", 2,
    P("受け身の疑問文", "Was / Were:x:前に出す|＋:n|主語:s:|＋:n|過去分詞:v:〜される", "受け身は <b>be動詞 ＋ 過去分詞</b>。疑問文は be動詞を<b>主語の前</b>へ。"),
    B("文の形", "Was:x:be動詞（過去）*|the woman:s:その女性は（1人）|seen:v:見られた|at the store:m:店で|yesterday:m:昨日", "the woman は1人・yesterday は過去 → <b>Was</b>。"))
add(b, "B", 3,
    B("後ろから説明する 〜ing", "The man:s:その男の人|talking with Mary:c:メアリーと話している*|is:v:です|my teacher:c:私の先生", "名詞のすぐ後ろの <b>〜ing のかたまり</b>が「〜している」と<b>前の名詞を説明</b>する。", arr=[(1, 0, "説明")]),
    PI("イメージ", "🧑‍🏫:The man|←|💬:talking with Mary", "「どの男の人？」→「メアリーと話している男の人」"))
add(b, "B", 4,
    PI("A のほうが好き", "🍞:bread|＞|🍚:rice", "パンのほうがごはんより好き。"),
    P("形", "like A:s:Aが好き|better:x:よりもっと*|than B:m:Bより", "than があったら <b>比較級</b>。like の比較級は <b>better</b>（more ではない）。"))
add(b, "B", 5,
    P("決めた内容は to ＋ 動詞の原形", "decided:v:決めた|to:x:*|study:o:勉強すること|abroad:m:外国で", "decide のあとは <b>to ＋ 動詞の原形</b>（〜することに決める）。"),
    TB("to が来る動詞・ing が来る動詞", "to ＋ 原形|〜ing", "decide（決める）|enjoy（楽しむ）;want（したい）|finish（終える）;hope（望む）|stop（やめる）", "0,0"))
add(b, "C", 8,
    W("同じ意味の2文", "How about:1:〜はどう？|playing baseball:2:野球をすること|tomorrow?:3", "Why don't you:1:〜したら？*|play baseball:2:野球をする|tomorrow?:3", "どちらも「〜したらどう？」とさそう言い方。How about のあとは <b>〜ing</b>、Why don't you のあとは<b>原形</b>。"))
add(b, "C", 9,
    W("書きかえの対応", "as far as:1:できるだけ遠く|possible:2:可能な", "as far as:1|he could:2:彼ができる*", "<b>as 〜 as possible ＝ as 〜 as 主語 can</b>。threw（過去）に合わせて <b>could</b>。"),
    T_past("threw（投げた）", "⚾"))
add(b, "C", 10,
    W("書きかえの対応", "a house:1:家|with:2:〜のある|a red roof:3:赤い屋根", "a house:1:家|whose:2:その家の*|roof is red:3:屋根が赤い", "with ＋ 名詞（〜のある）＝ <b>whose ＋ 名詞</b>（その〜が…）。"),
    B("whose のはたらき", "a house:s:家|whose roof:x:その家の屋根が*|is red:c:赤い", "whose は「<b>その〜の</b>」。前の名詞（house）と後ろの名詞（roof）を<b>持ち主の関係</b>でつなぐ。", arr=[(1, 0, "その家の")]))
add(b, "C", 11,
    W("too ⇔ so … that can't", "too:1:〜すぎて|old:2:年をとって|to work:3:働けない", "so:1:とても*|old:2|that she can't work:3:働けない", "<b>too 〜 to …</b>（〜すぎて…できない）＝ <b>so 〜 that 主語 can't …</b>。"),
    PI("イメージ", "👵:とても年をとった|➡|🚫💼:だから働けない"))
add(b, "C", 12,
    W("人のことばを伝える文", "Ken said to me,:1:ケンは私に言った|“Where does Mary live?”:2:質問", "Ken asked me:1:ケンは私にたずねた*|where Mary lived.:2:どこにメアリーが住んでいるか", "質問を伝えるときは <b>ask ＋ 人 ＋ 疑問詞 ＋ 主語 ＋ 動詞</b>。said に合わせて過去形 <b>asked</b>。"))
add(b, "E", 1,
    P("気持ちの理由を言う形", "be glad:c:うれしい|to:x:|meet you:o:あなたに会えて", "<b>be glad to 〜</b>（〜してうれしい）。気持ちの形容詞のあとの to 〜 は「〜して」の<b>理由</b>。"))
add(b, "E", 2,
    P("「〜しましょうか」と申し出る", "Shall I:x:私が〜しましょうか|bring:v:持ってくる|you:o:あなたに|a cup of coffee:o:コーヒー1杯を", "<b>Shall I 〜?</b> は「（私が）〜しましょうか」。bring ＋ 人 ＋ もの（人にものを持ってくる）。"))
add(b, "E", 3,
    T("「行ったことがない」＝経験", "10:生まれてから:👶;88:今:🙋", "10-88:一度も行っていない", "生まれてから今までの<b>経験</b> → 現在完了。"),
    P("形", "has:v:|never:x:一度も〜ない|been to:v:行ったことがある|America:m:アメリカに", "「行ったことがある」は <b>have been to</b>（gone ではない）。never は has のすぐ後ろ。"))
add(b, "E", 4,
    P("思っている内容をつなぐ that", "I:s:|believe:v:思う|that:x:〜ということを|this story:s:この話が|is:v:|true:c:本当だ", "<b>believe that ＋ 主語 ＋ 動詞</b>。that のあとはふつうの文の順（主語 → 動詞）。"))
add(b, "E", 5,
    B("後ろから説明（主語 ＋ 動詞）", "the hat:s:帽子|I bought:c:私が買った|yesterday:m:昨日", "名詞のすぐ後ろに <b>主語 ＋ 動詞</b> を置くと「私が買った帽子」。", arr=[(1, 0, "説明")]))

# ================= 2023 第2回 =================
b = "y2023_2"
add(b, "B", 1,
    PI("wear ＝ 身につけている", "👓:glasses|🧢:a cap|👕:a shirt", "めがね・帽子・服・時計…体につけているものはぜんぶ <b>wear</b>。"),
    P("形", "wear:v:かける|glasses:x:めがね*", "めがねはレンズが2つ → いつも <b>glasses</b>（複数形）。"))
add(b, "B", 2,
    PI("draw と write", "✏️🗺️:draw a map（絵・図をかく）|＞|✍️📝:write a letter（字を書く）", "地図や絵は <b>draw</b>。過去の文なので <b>drew</b>。"),
    TB("draw の変化", "原形|過去形|過去分詞", "draw|drew|drawn", "0,1"))
add(b, "B", 3,
    PI("何のために外国へ？", "✈️:go abroad|➡|📚:to study English（勉強するために）", "「〜するために」は <b>to ＋ 動詞の原形</b>。"),
    B("文の形", "people:s:人々は|go:v:行く|abroad:m:外国へ|to study:x:勉強するために*|English:o:英語を", "", arr=[(3, 1, "目的")]))
add(b, "B", 4,
    B("後ろから説明する that", "many birds:s:たくさんの鳥|that:x:*|sang:v:鳴いた|in the park:m:公園で", "<b>もの・動物 ＋ that ＋ 動詞</b> で「〜した〇〇」。人なら who。", arr=[(1, 0, "説明")]),
    TB("つなぐ語", "前の名詞|使う語", "人|who / that;もの・動物|which / that", "1,1"))
add(b, "B", 5,
    T("きのう・きょう・あした", "10:おととい:⏪;30:きのう:⬅;50:きょう:📍;70:あした:➡;90:あさって:⏩", None, "あした＝tomorrow、あさって＝「あしたの<b>後</b>の日」＝ the day <b>after</b> tomorrow。"))
add(b, "C", 8,
    W("書きかえ（受け身）", "Many people:1:多くの人が|speak:2:話す|French:3:フランス語を", "French:3:フランス語は|is spoken:2:話されている*|(by many people):1", "目的語（French）を主語にすると <b>be動詞 ＋ 過去分詞</b>（受け身）。French は1つ → is。"))
add(b, "C", 9,
    C("歌のうまさ", "お父さん:90:better;妹:55:", "お父さんのほうが上手。"),
    W("向きを逆にする", "My father:1|can sing better than:2:より上手に歌える|my sister:3", "My sister:3|cannot sing as well as:2:ほど上手に歌えない*|my father:1", "<b>A は B より上手 ＝ B は A ほど上手ではない（not as well as）</b>。well の比較級が better。"))
add(b, "C", 10,
    W("書きかえ", "As soon as:1:〜するとすぐに|I arrived:2:着いた", "On:1:〜するとすぐに*|arriving:2:着くこと", "<b>On 〜ing ＝ As soon as 主語 ＋ 動詞</b>（〜するとすぐに）。"),
    T("すぐに", "30:東京に着く:🚉;45:すぐ:⚡;60:彼を訪ねた:🏠", None, ""))
add(b, "C", 11,
    W("書きかえ", "I:1|belong to:2:〜に所属している|the baseball club:3", "I am:1|a member of:2:〜の一員*|the baseball club:3", "<b>belong to 〜 ＝ be a member of 〜</b>（〜の一員）。"))
add(b, "C", 12,
    W("書きかえ", "not only:1:〜だけでなく|expensive:2:高い|but also:1:〜も|bad for our health:3:健康に悪い", "both:1:両方*|expensive:2|and:1|bad for our health:3", "<b>not only A but also B ＝ both A and B</b>（A も B も）。"),
    PI("イメージ", "💴:高い|＋|🏥:健康に悪い|＝|✌️:両方"))
add(b, "E", 1,
    B("後ろから説明する who", "the man:s:男性|who:x:|I met:c:私が会った|yesterday:m:昨日|was:v:|Rob's brother:c:ロブの兄", "<b>人 ＋ who ＋ 主語 ＋ 動詞</b> で「私が会った男性」。文の中心は The man was Rob's brother。", arr=[(1, 0, "説明")]))
add(b, "E", 2,
    P("ていねいなお願い", "Could you:x:〜してくれますか|tell:v:教える|me:o:私に（人）|the way:o:道を（もの）|to the library:m:図書館への", "<b>tell ＋ 人 ＋ もの</b>（人にものを教える）。人が先、ものが後。"))
add(b, "E", 3,
    P("楽しみにしている", "I'm:s:|looking forward:v:楽しみにしている|to:x:この to は前置詞|seeing:o:会うこと|you:o:", "<b>look forward to 〜ing</b>。to のあとは<b>〜ing</b>（see ではない）。"))
add(b, "E", 4,
    T("ちょうど今、使い切った", "60:お金を使う:💸;88:今:🙋", "60-88:just（ちょうど）", "過去のことが<b>今</b>に結びつく「ちょうど〜したところ」→ <b>have just ＋ 過去分詞</b>。"),
    P("形", "I:s:|have:v:|just:x:ちょうど|spent:v:使った（過去分詞）|all my money:o:", "just は have と過去分詞の<b>間</b>。"))
add(b, "E", 5,
    P("起こす", "Will you:x:〜してくれますか|wake:v:起こす|me:o:私を|up:m:|at 6:m:6時に", "<b>wake ＋ 人 ＋ up</b>。me のような代名詞は wake と up の<b>間</b>にはさむ。"))

# ================= 2024 第1回 =================
b = "y2024_1"
add(b, "B", 1,
    TB("during と for", "during ＋|for ＋", "期間の名前（いつ）|期間の長さ（どのくらい）;the summer vacation|two weeks;the war|three days", "1,0", "「夏休み」は<b>期間の名前</b> → <b>during</b>。"),
    T("夏休みの間に", "20:夏休み:🏖️;80:夏休み終わり:🏫", "20-80:during the summer vacation", ""))
add(b, "B", 2,
    P("楽しむ内容は 〜ing", "enjoyed:v:楽しんだ|playing:x:すること*|tennis:o:", "<b>enjoy のあとは 〜ing</b>（to play は ×）。"),
    TB("ing が来る動詞", "〜ing だけ", "enjoy（楽しむ）;finish（終える）;stop（やめる）", "0,0"))
add(b, "B", 3,
    C("いちばん一生けんめい", "彼:100:hardest;Aくん:70;Bさん:60", ""),
    TB("最上級の「〜の中で」", "後ろ|使う語", "仲間・数（us all, the three）|of;場所・グループ（in Japan, in the class）|in", "0,1", "us all（私たち全員）は<b>仲間</b> → <b>of</b>。"))
add(b, "B", 4,
    B("前から説明する 〜ing", "that:n:あの|dancing:x:踊っている*|boy:s:男の子", "1語の 〜ing は<b>名詞の前</b>から「〜している」と説明。", arr=[(1, 2, "説明")]),
    PI("イメージ", "🕺:dancing boy"))
add(b, "B", 5,
    TB("must と need not", "質問|Yes|No", "Must I 〜?|Yes, you must.|No, you need not.（〜しなくてよい）", "0,0;0,2", "答えが need not → 質問は <b>Must I 〜?</b>（〜しなければなりませんか）。"))
add(b, "C", 8,
    W("書きかえ", "He:1|could:2:できた|play the piano:3", "He:1|was able to:2:できた*|play the piano:3", "<b>can ＝ be able to</b>。過去なので <b>was able to</b>。"),
    T_past("若いとき", "🎹"))
add(b, "C", 9,
    W("書きかえ", "the way to:1:〜への道|the station:2", "how to:1:どうやって〜するか*|get to the station:2:駅に着く", "<b>the way to 〜 ＝ how to get to 〜</b>（〜への行き方）。"))
add(b, "C", 10,
    W("書きかえ", "a house:1|whose roof is blue:2:その屋根が青い", "a house:1|with a blue roof:2:青い屋根のある*", "<b>whose ＋ 名詞 ＋ is 〜 ＝ with ＋ 〜な名詞</b>（〜のある）。"),
    PI("イメージ", "🏠:a house|＋|🟦:with a blue roof"))
add(b, "C", 11,
    C("値段", "彼の時計:90:more expensive;私の時計:55", "彼の時計のほうが高い。"),
    W("向きを逆にする", "My watch:1|is not as expensive as:2:ほど高くない|his watch:3", "His watch:3|is more expensive than:2:より高い*|my watch:1", "<b>A is not as 〜 as B ＝ B is 〜er（more 〜）than A</b>。主語が入れかわる。"))
add(b, "C", 12,
    W("命令を伝える", "Bob said to me,:1|“Close the door.”:2:命令", "Bob told me:1:私に言った|to close the door.:2:ドアを閉めるように*", "命令文を伝えるときは <b>tell ＋ 人 ＋ to ＋ 原形</b>（〜するように言う）。"))
add(b, "E", 1,
    P("文の中の疑問文（間接疑問）", "I:s:|didn't know:v:わからなかった|what:x:何を|she:s:彼女が|had:v:持っていた|in her hands:m:", "文の中では <b>疑問詞 ＋ 主語 ＋ 動詞</b>（did she have にしない）。"))
add(b, "E", 2,
    P("どんな種類の〜", "What kind of:x:どんな種類の|books:o:本|do you:v:|like best?:v:いちばん好き", "<b>What kind of 〜</b> をひとかたまりで文の先頭に。そのあと do you like。"))
add(b, "E", 3,
    P("〜するために使われる", "Milk:s:|is used:v:使われる|for:x:〜のために|making:o:作ること|butter and cheese:o:", "<b>be used for 〜ing</b>。for は前置詞 → 後ろは<b>〜ing</b>。"))
add(b, "E", 4,
    P("〜のままにしておく", "keep:v:しておく|the door:o:ドアを|open:c:開いた状態に|when you go out:m:出ていくとき", "<b>keep ＋ もの ＋ 状態</b>（ものを〜のままにしておく）。"),
    PI("イメージ", "🚪:the door|＝|🔓:open"))
add(b, "E", 5,
    B("後ろから説明（主語 ＋ 動詞）", "The book:s:本|I wanted to buy:c:私が買いたかった|was not:v:なかった|in the bookstore:m:", "名詞の後ろに <b>主語 ＋ 動詞</b> で説明。want to buy（買いたい）の to も忘れずに。", arr=[(1, 0, "説明")]))

# ================= 2024 第2回 =================
b = "y2024_2"
add(b, "B", 1,
    T_habit("テニス"),
    B("文の形", "Tom:s:トム（1人）|sometimes:m:ときどき|plays:x:する*|tennis:o:", "sometimes（ときどき）は習慣 → 現在形。Tom は1人 → <b>plays</b>。"))
add(b, "B", 2,
    TB("時を表す前置詞", "at|on|in", "時刻（at 8:30）|日・曜日（on Monday）|月・年・季節（in May）", "0,0", "eight thirty は<b>時刻</b> → <b>at</b>。"),
    PI("イメージ", "🕣:at eight thirty"))
add(b, "B", 3,
    TB("「〜の」と「〜のもの」", "〜の（後ろに名詞）|〜のもの", "my|mine;your|yours;his|his", "0,0", "後ろに school（名詞）がある → 「私の」<b>my</b>。"))
add(b, "B", 4,
    P("助動詞のあと", "He:s:|must:v:助動詞|write:x:原形*|a letter:o:", "<b>must / can / will のあとは動詞の原形</b>。He でも -s はつけない。"))
add(b, "B", 5,
    P("〜すぎて…できない", "too:x:〜すぎて|young:c:若い|to:x:*|go to school:o:学校に行けない", "<b>too 〜 to ＋ 原形</b>。"),
    PI("イメージ", "👶:若すぎて|➡|🚫🏫:学校に行けない"))
add(b, "C", 8,
    W("書きかえ", "There are:1:ある|7 days:2|in a week:3:1週間に", "A week:3:1週間は|has:1:持っている*|7 days:2", "「〜に…がある」＝「〜は…を持っている」。A week は1つ → <b>has</b>。"))
add(b, "C", 9,
    C("暑さ", "夏:100:hottest;春:55;秋:50;冬:20", "夏がいちばん暑い。"),
    W("書きかえ", "No other season:1:ほかのどの季節も…ない|is as hot as:2:ほど暑い|summer:3", "Summer:3|is the hottest:2:いちばん暑い*|season:1", "<b>No other 〜 is as … as A ＝ A is the 最上級</b>。hot → hottest（t を重ねる）。"))
add(b, "C", 10,
    W("書きかえ", "Ken runs very fast.:1|Mamoru runs very fast, too.:2", "Both:3:両方*|Ken and Mamoru:1|run very fast.:2", "<b>both A and B</b>（A も B も）。主語が2人 → runs ではなく run。"))
add(b, "C", 11,
    W("書きかえ", "She:1|is able to:2:できる|answer:3", "She:1|can:2:できる*|answer:3", "<b>be able to ＝ can</b>。can のあとは原形。"))
add(b, "C", 12,
    W("書きかえ", "My brother:1|can use:2:使える|the telephone:3", "My brother:1|knows how to use:2:使い方を知っている*|the telephone:3", "<b>how to ＋ 原形</b>（〜のしかた）。"))
add(b, "E", 1,
    P("ていねいなお願い", "Would you:x:〜してくれませんか|tell:v:|me:o:私に（人）|the way:o:道を（もの）|to the station:m:", "<b>tell ＋ 人 ＋ もの</b>。"))
add(b, "E", 2,
    P("人を〜にする", "The news:s:その知らせが|made:v:した|me:o:私を|happy:c:うれしい気持ちに", "<b>make ＋ 人 ＋ 気持ち</b>（人を〜にする）。日本語の「私は」を主語にしない。"),
    PI("イメージ", "📰:The news|➡|😊:me happy"))
add(b, "E", 3,
    T_since("日本に来たとき", "今", "How long（どのくらい）？"),
    P("形", "How long:x:どのくらい|have:v:|you:s:|lived:v:住んでいる|in Japan?:m:", "期間をたずねる <b>How long have you ＋ 過去分詞?</b>"))
add(b, "E", 4,
    P("〜するのが得意 ＝ 上手な話し手", "Ken:s:|is:v:|a good speaker:c:上手な話し手|of:x:〜の|English:o:英語", "「英語を話すのが得意」＝「英語の上手な話し手だ」<b>a good speaker of 〜</b>。"))
add(b, "E", 5,
    B("後ろから説明する 〜ing", "The boy:s:男の子|playing baseball:c:野球をしている|over there:m:向こうで|is:v:|my brother:c:", "2語以上の 〜ing のかたまりは<b>名詞の後ろ</b>から説明。", arr=[(1, 0, "説明")]))

# ================= 2025 第1回 =================
b = "y2025_1"
add(b, "B", 1,
    PI("明かりをつけた理由", "🌑:暗すぎた|➡|💡:明かりをつけた", "so（だから）の前は<b>理由</b>。明かりをつける理由 → <b>dark</b>（暗い）。"))
add(b, "B", 2,
    P("開会式", "the opening:m:開会の|ceremony:x:式*|of the Olympic Games:m:", "<b>opening ceremony ＝ 開会式</b>（closing ceremony ＝ 閉会式）。"))
add(b, "B", 3,
    PI("borrow と lend", "📕➡🙋:borrow（借りる）|⇔|🙋➡📕:lend（貸す）", "図書館<b>から</b>（from）本を自分のほうへ → <b>borrow</b>。"))
add(b, "B", 4,
    T("〜まで（ずっと）", "20:仕事を始める:💼;85:真夜中:🌙", "20-85:until midnight（ずっと働く）", "<b>until</b> ＝ その時まで<b>ずっと続く</b>。by は「〜までに（1回）」。"))
add(b, "B", 5,
    P("A も B も", "both:x:両方*|French:o:フランス語|and:n:と|Chinese:o:中国語", "後ろに <b>A and B</b> → <b>both</b>。"),
    PI("イメージ", "🇫🇷:French|＋|🇨🇳:Chinese|＝|✌️:both"))
add(b, "B", 6,
    P("〜に興味がある", "be interested:c:興味がある|in:x:*|skateboarding:o:スケボー", "<b>be interested in 〜</b>。in は「〜の中に（気持ちが入っている）」。"))
add(b, "B", 7,
    P("〜を休む", "be absent:c:休んでいる|from:x:〜から（はなれて）*|school:o:学校", "<b>be absent from 〜</b>（〜を欠席する）。from ＝ 〜から離れて。"),
    PI("イメージ", "🏫|➡|🛌:from school"))
add(b, "B", 8,
    P("やめる内容は 〜ing", "stopped:v:やめた|playing:x:すること*|my video game:o:", "<b>stop 〜ing</b> ＝ 〜するのをやめる。"),
    TB("stop のあと", "stop 〜ing|stop to 〜", "〜するのをやめる|〜するために立ち止まる", "0,0"))
add(b, "B", 9,
    B("後ろから説明する 過去分詞", "someone:s:だれか|called:x:呼ばれている*|Jake:c:ジェイクと", "<b>名詞 ＋ 過去分詞</b> で「〜される／〜された名詞」。", arr=[(1, 0, "説明")]),
    TB("ing と 過去分詞", "〜ing|過去分詞", "〜している（する側）|〜される（される側）", "0,1"))
add(b, "B", 10,
    B("後ろから説明する that", "a hotel:s:ホテル|that:x:*|was built:v:建てられた|more than 200 years ago:m:200年以上前に", "<b>もの ＋ that ＋ 動詞</b>。hotel は「もの」→ that（which）。", arr=[(1, 0, "説明")]))
add(b, "D", 1,
    C("高さ", "富士山:100:higher;ほかのどの山:60", ""),
    P("形", "higher:x:より高い|than:n:|any other:m:ほかのどの|mountain:o:山（単数）", "<b>比較級 ＋ than any other ＋ 単数名詞</b> ＝ ほかのどの〜よりも（＝いちばん）。"))
add(b, "D", 2,
    P("〜から作られる（材料が変わる）", "Wine:s:|is made:v:作られる|from:x:〜から|grapes:o:ブドウ", "形が変わって元が見えないとき <b>from</b>、見えるときは of。"),
    PI("イメージ", "🍇:grapes|➡|🍷:wine"))
add(b, "D", 3,
    B("後ろから説明（主語 ＋ 動詞）", "These photos:s:これらの写真|I took:c:私が撮った|during the trip to Europe:m:ヨーロッパ旅行中に|were:v:|beautiful:c:", "名詞の後ろに <b>主語 ＋ 動詞</b>。文の中心は These photos were beautiful。", arr=[(1, 0, "説明")]))
add(b, "D", 4,
    P("〜ing が主語", "Washing your hands:s:手を洗うことは|before eating:m:食べる前に|is:v:1つのこと → is|very important:c:", "<b>〜ing のかたまり</b>が主語。before は前置詞 → 後ろは<b>eating</b>。"))
add(b, "D", 5,
    P("ていねいなお願い", "Could you:x:|pass:v:手わたす|me:o:私に（人）|the salt:o:塩を（もの）", "<b>pass ＋ 人 ＋ もの</b>。"))

# ================= 2025 第2回 =================
b = "y2025_2"
add(b, "B", 1,
    PI("順番に起きたこと", "🛒:市場へ行った|➡|🍎:果物を買った", "「そして」→ <b>and</b>。"))
add(b, "B", 2,
    P("決めた内容は to ＋ 原形", "decided:v:決めた|to start:x:始めること*|the meeting earlier:o:", "<b>decide to ＋ 原形</b>。"))
add(b, "B", 3,
    P("人に話をする", "told:x:話した*|his friend:o:友達に（人）|an interesting story:o:おもしろい話を（もの）", "<b>tell ＋ 人 ＋ もの</b>。say / speak / talk は「人 ＋ もの」の形をとらない。"))
add(b, "B", 4,
    T("〜の間（ずっと）", "15:3年前:📅;88:今:🙋", "15-88:for three years", "<b>for ＋ 期間の長さ</b>。since は「〜から」（始まり）。"))
add(b, "B", 5,
    B("後ろから説明する who", "the man:s:男の人|who:x:*|lives:v:住んでいる|near our school:m:学校の近くに", "<b>人 ＋ who ＋ 動詞</b>。", arr=[(1, 0, "説明")]))
add(b, "B", 6,
    TB("How ＋ 形容詞", "How ＋|意味", "far|どのくらい遠い（距離）;long|どのくらい長い（期間）;many|いくつ（数）", "0,0", "駅までの<b>距離</b> → <b>How far</b>。"))
add(b, "B", 7,
    P("行ったことがない", "has:v:|never:m:一度も〜ない|been:x:*|to Hong Kong:m:香港に", "<b>have never been to 〜</b>。has のあとは過去分詞 been。"))
add(b, "B", 8,
    B("後ろから説明する 過去分詞", "The cake:s:ケーキ|made:x:作られた*|by his mother:m:お母さんによって|was:v:|delicious:c:", "<b>名詞 ＋ 過去分詞 ＋ by 〜</b>（〜によって作られた）。", arr=[(1, 0, "説明")]))
add(b, "B", 9,
    B("whose ＝ その〜を", "a tennis player:s:テニス選手|whose name:x:その名前を*|everyone knows:c:みんなが知っている", "<b>whose ＋ 名詞</b>（その人の〜）。", arr=[(1, 0, "その選手の")]))
add(b, "B", 10,
    P("〜におどろく", "be surprised:c:おどろく|at:x:*|the news:o:", "<b>be surprised at 〜</b>。at ＝ ある一点（ニュース）に反応。"),
    PI("イメージ", "📰:the news|➡|😲:surprised"))
add(b, "D", 1,
    C("楽しさ", "海で泳ぐ:90:more fun;プールで泳ぐ:60", ""),
    P("形", "Swimming in the sea:s:海で泳ぐことは|is:v:|more fun:x:もっと楽しい|than:m:|swimming in the pool:o:", "<b>〜ing が主語</b> ＋ <b>more 〜 than</b>。fun の比較級は more fun。"))
add(b, "D", 2,
    B("後ろから説明する who", "The woman:s:女性|who he met:c:彼が会った|yesterday:m:|was:v:|very kind:c:", "<b>人 ＋ who ＋ 主語 ＋ 動詞</b>。", arr=[(1, 0, "説明")]))
add(b, "D", 3,
    P("〜しなければならない", "We:s:|have to:x:しなければならない|finish:v:原形|the project:o:|by Friday:m:金曜日までに", "<b>have to ＋ 原形</b>。<b>by</b> ＝ 〜までに（しめきり）。"),
    T("by ＝ しめきり", "20:今:🙋;80:金曜日:🗓️", "20-80:この間に終える", ""))
add(b, "D", 4,
    P("疑問詞の疑問文", "Where:x:どこで|do:v:|you:s:|usually:m:ふだん|study:v:|English?:o:", "usually（ふだん）は<b>動詞（study）の前</b>。"))
add(b, "D", 5,
    P("It is 〜 to …", "It:s:それは（仮の主語）|is:v:|interesting:c:おもしろい|to learn:x:学ぶことは|about different cultures:o:", "長い主語（to learn …）を後ろへ。<b>It is 〜 to ＋ 原形</b>。"))

# ================= 2026 第1回 =================
b = "y2026_1"
add(b, "B", 1,
    B("主語の中心はどれ？", "One:s:1人*|of my classmates:g:クラスメートのうちの|was:x:*|absent:c:休んで|yesterday:m:昨日", "主語の中心は <b>One（1人）</b>。yesterday で過去 → <b>was</b>。", arr=[(2, 0, "1人に合わせる")]),
    T_past("yesterday（昨日）"))
add(b, "B", 2,
    TB("「〜の」と「〜のもの」", "〜の（後ろに名詞）|〜のもの（1語）", "your|yours;their|theirs;her|hers;his|his", "3,1", "is のあとに名詞がない → 「〜のもの」。<b>his は「彼の」「彼のもの」どちらも his</b>。"),
    PI("イメージ", "🖊️:The pen|＝|👦:his（彼のもの）"))
add(b, "B", 3,
    P("a ＋ 形容詞 ＋ 名詞", "a:n:1人の|very good:c:とても上手な|cook:x:料理人（名詞）*", "a very good のあとは<b>名詞</b>。cook ＝ 料理人。cooker は調理器具（人ではない）。"),
    PI("イメージ", "👩‍🍳:cook（人）|≠|🍳:cooker（道具）"))
add(b, "B", 4,
    T_since("last Monday（先週の月曜）"),
    B("文の形", "I:s:|have lived:x:ずっと住んでいる*|here:m:ここに|since last Monday:m:先週の月曜から", "<b>since ＝ 〜から（ずっと）</b> → 現在完了。"))
add(b, "B", 5,
    P("命令文, and …", "Get up early:v:早く起きなさい|,:n:|and:x:そうすれば*|you will have more time:c:時間がもっとある", "命令文のあと <b>, and ＝ そうすれば（良いこと）</b>、<b>, or ＝ さもないと（悪いこと）</b>。"),
    PI("イメージ", "⏰:早起き|➡|😊⏳:時間ができる（良いこと → and）"))
add(b, "B", 6,
    PI("2つのうちどっち？", "🍵:tea|or|☕:coffee", "2つを比べる → <b>better</b>（比較級）。"),
    P("形", "Which:x:どちら|do you like:v:好き|better:x:より*|, A or B?:o:", "<b>Which do you like better, A or B?</b>"))
add(b, "B", 7,
    P("したいことは to ＋ 原形", "wanted:v:したかった|to talk:x:話すこと*|with Nancy:m:", "<b>want to ＋ 原形</b>。wanted が過去なので to のあとは原形のまま。"))
add(b, "B", 8,
    P("とても〜なので…", "so:x:とても*|beautiful:c:美しい|that:n:ので|everyone looked at it:o:みんなが見た", "後ろに <b>that</b> → <b>so 〜 that …</b>。too は to とセット。"),
    PI("イメージ", "🌅:とても美しい夕日|➡|👀:みんなが見た"))
add(b, "B", 9,
    P("〜で有名", "is:v:|famous:x:有名な*|for:m:〜で|its beautiful flowers:o:", "<b>be famous for 〜</b>。"))
add(b, "B", 10,
    B("後ろから説明する who", "The girl:s:女の子|who:x:*|is talking with Tom:c:トムと話している|is:v:|my sister:c:", "<b>人 ＋ who ＋ 動詞</b>。", arr=[(1, 0, "説明")]))
add(b, "D", 1,
    P("〜すぎて（人には）…できない", "too:x:〜すぎて|hot:c:熱い|for me:o:私には|to drink:m:飲めない", "<b>too 〜 for 人 to …</b>。for me は hot と to の<b>間</b>。"),
    PI("イメージ", "☕🔥:熱すぎる|➡|🙅:私には飲めない"))
add(b, "D", 2,
    P("人を〜にする", "Tom's speech:s:スピーチが|made:v:した|his friends:o:友達を|happy:c:うれしく", "<b>make ＋ 人 ＋ 形容詞</b>。"),
    PI("イメージ", "🎤:speech|➡|😊😊:friends happy"))
add(b, "D", 3,
    B("前から・後ろから説明", "that:n:あの|tall:c:背の高い|girl:s:女の子|playing the guitar:m:ギターを弾いている", "1語（tall）は<b>前</b>から、かたまり（playing the guitar）は<b>後ろ</b>から説明。", arr=[(1, 2, ""), (3, 2, "説明")]))
add(b, "D", 4,
    P("文の中の疑問文", "Do you know:v:知っていますか|where:x:どこに|he:s:彼が|lives:v:住んでいる", "<b>疑問詞 ＋ 主語 ＋ 動詞</b>（does he live にしない）。"))
add(b, "D", 5,
    B("anything を後ろから説明", "anything:s:何か|I can do:c:私ができる|for you:m:あなたのために", "名詞（anything）の後ろに <b>主語 ＋ 動詞</b>。", arr=[(1, 0, "説明")]))

# ================= 2026 第2回 =================
b = "y2026_2"
add(b, "B", 1,
    P("「〜してはいけない」の形", "Don't:x:|be:v:原形*|late:c:遅れて|for school:m:", "late は動詞ではない → <b>be</b> をつける。"))
add(b, "B", 2,
    T_since("8か月前", "今", "for eight months"),
    B("文の形", "Minori:s:（1人）|has worked:x:ずっと働いている*|at this restaurant:m:|for eight months:m:8か月間", "<b>for ＋ 期間</b> で今まで続いている → <b>has ＋ 過去分詞</b>。"))
add(b, "B", 3,
    T_habit("ニュースを見る"),
    TB("3単現の -s / -es", "原形|3単現", "watch|watches;play|plays;study|studies", "0,1", "ch で終わる語は <b>-es</b>。"))
add(b, "B", 4,
    B("後ろから説明する who（目的格）", "the lady:s:女性|who:x:*|we met:c:私たちが会った|at the party:m:", "<b>人 ＋ who ＋ 主語 ＋ 動詞</b>。人なので which ではない。", arr=[(1, 0, "説明")]))
add(b, "B", 5,
    PI("理由をつなぐ", "😊:とてもうれしい|⬅|📝✅:because 合格した", "<b>because ＋ 理由</b>。"))
add(b, "B", 6,
    PI("食洗機を買った", "🍽️🤖:食洗機|➡|🙆:洗わなくていい", "<b>don't have to</b> ＝ 〜しなくてよい。must not は「してはいけない」。"),
    TB("意味のちがい", "形|意味", "must not|〜してはいけない;don't have to|〜しなくてよい", "1,1"))
add(b, "B", 7,
    PI("答えから考える", "❓:How …?|➡|🚲:By bike.（自転車で）", "答えが <b>手段</b>（どうやって）→ <b>How</b>。"))
add(b, "B", 8,
    P("望むことは to ＋ 原形", "hope:v:望む|to see:x:会うこと*|you again:o:", "<b>hope to ＋ 原形</b>。"))
add(b, "B", 9,
    TB("「〜も」", "ふつうの文|否定文", "too|either", "0,1", "<b>否定文</b>（will not go）の「〜も」は <b>either</b>。"))
add(b, "B", 10,
    T("〜するとすぐに", "30:家に着く:🏠;45:すぐ:⚡;60:手を洗った:🧼", None, "<b>As soon as ＋ 主語 ＋ 動詞</b> ＝ 〜するとすぐに。"))
add(b, "D", 1,
    P("人に〜してほしい", "Do you:v:|want:v:ほしい|us:o:私たちに（人）|to help:x:手伝って|you:o:|today:m:", "<b>want ＋ 人 ＋ to ＋ 原形</b>（人に〜してほしい）。"))
add(b, "D", 2,
    B("後ろから説明する 過去分詞", "the bike:s:自転車|used:c:使われている|by my brother:m:弟によって", "<b>名詞 ＋ 過去分詞 ＋ by 〜</b>。", arr=[(1, 0, "説明")]))
add(b, "D", 3,
    P("何か温かい飲み物", "give:v:ください|me:o:私に|something:s:何か|hot:c:温かい|to drink:m:飲むための", "<b>something ＋ 形容詞 ＋ to ＋ 原形</b>。形容詞は something の<b>後ろ</b>。"))
add(b, "D", 4,
    C("速さ", "マイク:90:fast;ジョン:55", "ジョンはマイクほど速くない。"),
    P("形", "John:s:|can't run:v:走れない|as fast as:x:同じくらい速く|Mike:o:", "<b>not as 〜 as …</b> ＝ …ほど〜ない。"))
add(b, "D", 5,
    P("ていねいなお願い", "Could you:x:|tell:v:|me:o:私に（人）|the way:o:道を（もの）|to school:m:", "<b>tell ＋ 人 ＋ もの</b>。"))
