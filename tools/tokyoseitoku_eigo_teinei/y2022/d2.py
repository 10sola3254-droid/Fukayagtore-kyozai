# -*- coding: utf-8 -*-
from ts import *

PM = [("❶前半", "イルカはとても（①）動物。かしこくて人なつこいと思われている。科学者が英語の言葉を教えた → ボールを運んだ。犬と同じくらい（②）"),
      ("❶後半", "ニュースのあと、世界中の水族館がイルカショーを始めた"),
      ("❷", "イルカは海で伝え合う。言語はないが「超音波」を使う。家族や友達が危険なとき・食べ物の場所を伝えたいときに出す"),
      ("❸", "イルカは人を助けてきた。（③）聞いたことある？ オーストラリア：サメから守った。ペルー：おぼれた人を浜辺へ。（④）助けるのかはなぞ"),
      ("❹", "今は、水族館はせまく、イルカは幸せでないと考える人が多い → ショーをやめた")]

HEAD = head(2, "説明文（イルカの能力）",
    "<b>イルカ</b>のかしこさ（言葉がわかる）、<b>超音波</b>で伝え合うこと、<b>人を助けた話</b>、そして<b>水族館</b>についての考えが変わったことを説明している。",
    [("(1)", "a very（　）animal", 2), ("(2)", "as（　）as", 2), ("(3)", "超音波を使う理由", 2), ("(4)", "（　）you ever heard", 2),
     ("(5)", "ペルーでの助け方", 2), ("(6)", "（　）dolphins help people", 3), ("(7)", "内容に合うもの", 3)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

MON = "次のア～エの中から1つ選び、記号で答えなさい。<br>"

q1 = card(2, 1, "a very（　）animal",
 "文中の（ ① ）に入る最も適切な単語を" + MON + en("The dolphin is a very ( ① ) animal that lives in the sea around Japan.") + ch("ア important", "イ old", "ウ popular", "エ young"),
 "（　）の文だけではわからない。<b>すぐ次の文</b>で、イルカがどう思われているかを見る。",
 ("選択肢の意味", dt(["英語", "意味"], [["important", "大切な"], ["old", "年をとった"], ["<span class='r'>popular</span>", "<span class='r'>人気のある</span>"], ["young", "若い"]])),
 ("次の文の Many people think（多くの人が思う）に印をつける。", "多くの人によく思われている ＝ 人気がある。"),
 [("2つの文を1語ずつ", pmap(PM, 0) + wg("The dolphin is|a very|!( ① )|animal", "イルカは～だ|とても|人気のある|動物", "イルカはとても人気のある動物だ。") +
   wg("^Many people think|that dolphins are|^very clever and friendly.", "多くの人が思っている|イルカは～だと|とてもかしこくて人なつこい", "多くの人が、イルカはかしこくて人なつこいと思っている。"))],
 "ウ　popular", ["important にする。→ 次の文は「大切」ではなく「多くの人に好かれている」話。"])

q2 = card(2, 2, "as ～ as（…と同じくらい～）",
 "文中の（ ② ）に入る単語を" + MON + en("So, dolphins are as ( ② ) as dogs.") + ch("ア smart", "イ smarter", "ウ smartest", "エ smarting"),
 "<b>as と as の間</b>は、er も est もつけない<b>もとの形</b>。",
 ("as ＋ もとの形 ＋ as", tiles([("as", "同じくらい", 2), ("smart", "かしこい（もとの形）", 4), ("as dogs", "犬と", 2)])),
 ("（　）の前後の as … as に印をつける。", "as … as を見たら、もとの形と決まる。"),
 [("文を1語ずつ", pmap(PM, 0) + wg("So,|dolphins are|*as|!( ② )|*as dogs.", "だから|イルカは～だ|同じくらい|かしこい|犬と", "だから、イルカは犬と同じくらいかしこい。")),
  ("選択肢を消す", ox([("ア", "smart", "○", "○", "as ～ as の間"), ("イ", "smarter", "×", "形", "than がない"), ("ウ", "smartest", "×", "形", "the がない"), ("エ", "smarting", "×", "形", "")]))],
 "ア　smart", ["「かしこい方」と考えて smarter にする。→ as … as の間はもとの形。"])

q3 = card(2, 3, "超音波を使う理由",
 "イルカはなぜ ultrasound（超音波）を使うのですか。その理由を" + MON +
 "ア 危険や食料の場所を知らせるため　イ 自分の居場所を伝えるため<br>ウ 暗い海の中で敵を追い払うため　エ サメなどの敵から逃げるため",
 "本文で <b>ultrasonic waves</b>（超音波）を出す文をさがし、<b>when（～とき）</b>のあとを読む。",
 ("目じるしの言葉", dt(["英語", "意味"], [["give off", "出す"], ["in danger", "危険な状態で"], ["where food is", "食べ物がどこにあるか"]])),
 ("❷で ultrasonic に印をつける。", "その文の when のあとが「どんなときに使うか」＝ 理由。"),
 [("❷ を1語ずつ", pmap(PM, 2) + wg("They|give off|^ultrasonic waves|*when|their family or friends|!are in danger", "イルカは|出す|超音波を|～とき|家族や友達が|危険な状態だ", "家族や友達が危険なとき、超音波を出す。") +
   wg("or|want to communicate|!where food is.", "または|伝えたい|食べ物がどこにあるか", "または、食べ物の場所を伝えたいとき。")),
  ("選択肢を消す", ox([("ア", "危険や食料の場所を知らせる", "○", "○", "in danger / where food is"), ("イ", "自分の居場所", "×", "ない", ""), ("ウ", "敵を追い払う", "×", "ちがう", "❸の別の話"), ("エ", "サメから逃げる", "×", "ちがう", "❸の別の話")]))],
 "ア", ["サメの話（エ）にする。→ サメは❸の「人を助けた話」で、超音波の理由ではない。"])

q4 = card(2, 4, "Have you ever ＋ 過去分詞 ～?",
 "文中の（ ③ ）に入る単語を" + MON + en("( ③ ) you ever heard such a story?") + ch("ア Are", "イ Did", "ウ Do", "エ Have"),
 "<b>ever（今までに）</b>と <b>heard（過去分詞）</b>を見て、経験をたずねる形にする。",
 ("経験をたずねる形", tiles([("Have", "", 4), ("you", "あなたは", 0), ("ever", "今までに", 1), ("heard", "過去分詞", 2), ("～?", "したことがある？", 0)])),
 ("（　）のあとの ever と heard に印をつける。", "ever ＋ 過去分詞 → Have you ever ～?"),
 [("文を1語ずつ", pmap(PM, 3) + wg("!( ③ )|you|^ever|^heard|such a story?", "～したことがある？|あなたは|今までに|聞いた|そんな話を", "今までにそんな話を聞いたことがありますか？")),
  ("選択肢を消す", ox([("ア", "Are", "×", "形", "受け身の形になる"), ("イ", "Did", "×", "形", "Did のあとは hear"), ("ウ", "Do", "×", "形", "Do のあとは hear"), ("エ", "Have", "○", "○", "")]))],
 "エ　Have", ["過去の話だから Did にする。→ Did のあとは原形 hear。heard があるので Have。"])

q5 = card(2, 5, "ペルーでの助け方",
 "ペルーでイルカはどのようにして男の人を救ったのですか。" + MON +
 "ア 波を立てて泳ぎやすくした　イ 近くにいた船まで案内した<br>ウ 近くの浜辺まで連れて行った　エ 飛び跳ねて緊急事態を知らせた",
 "本文で <b>Peru（ペルー）</b>をさがし、<b>次の文</b>を読む。",
 ("take ＋ 人 ＋ to ＋ 場所 ＝ 人を～へ連れて行く", tiles([("took", "連れて行った", 1), ("him", "彼を", 2), ("to the nearest beach", "いちばん近い浜辺へ", 4)])),
 ("❸で Peru に印をつける。", "ペルーの話はそこから2文だけ。"),
 [("❸ のペルーの文", pmap(PM, 3) + wg("^In Peru,|a man|was drowning|at sea.", "ペルーで|ある男の人が|おぼれていた|海で", "ペルーで、男の人が海でおぼれていた。") +
   wg("Suddenly,|five dolphins|came to the man|!and took him|!to the nearest beach.", "突然|5頭のイルカが|男の人の所へ来た|そして彼を連れて行った|いちばん近い浜辺へ", "5頭のイルカが来て、近くの浜辺へ連れて行った。")),
  ("選択肢を消す", ox([("ア", "波を立てた", "×", "ない", ""), ("イ", "船まで案内", "×", "ちがう", "船ではなく浜辺"), ("ウ", "浜辺まで連れて行った", "○", "○", ""), ("エ", "跳ねて知らせた", "×", "ない", "")]))],
 "ウ", ["オーストラリアの話（サメから守った）とまぜる。→ ペルーは「浜辺へ連れて行った」。"])

q6 = card(2, 6, "（　）dolphins help people",
 "文中の（ ④ ）に入る単語を" + MON + en("Scientists are trying to understand ( ④ ) dolphins help people, but the mystery is not clear yet.") + ch("ア how", "イ when", "ウ where", "エ why"),
 "<b>but のあと</b>「なぞはまだわからない」を見る。話に<b>書いていないこと</b>が「なぞ」。",
 ("話に書いてあること・ないこと", tb(["疑問詞", "話に書いてある？"], [["how（どのように）", "○ 守った・浜辺へ連れて行った"], ["when（いつ）", "○ サーフィン中・おぼれたとき"], ["where（どこで）", "○ オーストラリア・ペルー"], ["<span class='r'>why（なぜ）</span>", "<span class='r'>× わからない ＝ なぞ</span>"]], on=[3])),
 ("but the mystery is not clear yet に印をつける。", "なぞ ＝ まだわからないこと。"),
 [("文を1語ずつ", pmap(PM, 3) + wg("Scientists|are trying to understand|!( ④ )|dolphins help people,", "科学者は|理解しようとしている|なぜ|イルカが人を助けるのか", "科学者は、なぜイルカが人を助けるのかを理解しようとしている。") +
   wg("but|^the mystery|is not clear yet.", "でも|そのなぞは|まだはっきりしない", "でも、そのなぞはまだわからない。"))],
 "エ　why", ["how にする。→ 助け方は本文に書いてある。わからないのは「なぜ」。"])

q7 = card(2, 7, "本文の内容に合うもの",
 "次のア～オの英文の中で、本文の内容に合っているものを1つ選び、記号で答えなさい。<br>" +
 en("ア Dolphins are the smartest animals in the world.<br>イ Dolphins cannot understand our words at the moment.<br>ウ A scientist helped dolphins to understand basic human language.<br>エ Scientists can understand dolphins' ultrasonic waves.<br>オ Most people think dolphins in aquariums have a happy life."),
 "選択肢を1つずつ、<b>本文のどこ</b>の話かを地図で決めて、○×をつける。",
 None,
 ("選択肢の大事な言葉（smartest・cannot・scientist・ultrasonic・happy）に印。", "その言葉を本文でさがせば、場所がすぐわかる。"),
 [("ウ の根拠（❶）", pmap(PM, 0) + wg("^The scientist|taught them|!English words", "その科学者は|イルカに教えた|英語の言葉を", "科学者がイルカに英語の言葉を教えた。") +
   wg("Some dolphins|!understood the words|a few days later.", "何頭かのイルカは|言葉を理解した|数日後に", "数日後、何頭かのイルカが言葉を理解した。")),
  ("選択肢を消す", ox([("ア", "世界でいちばんかしこい", "×", "ちがう", "❶ as smart as dogs"), ("イ", "今は言葉がわからない", "×", "逆", "❶ can understand"), ("ウ", "科学者が言葉の理解を手助けした", "○", "○", "❶ taught … understood"),
                     ("エ", "科学者は超音波がわかる", "×", "ない", ""), ("オ", "水族館のイルカは幸せと思う人が多い", "×", "逆", "❹ don't think … happy")]))],
 "ウ", ["アにする。→ 本文は「犬と<b>同じくらい</b>かしこい」。いちばんではない。"])

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7]
