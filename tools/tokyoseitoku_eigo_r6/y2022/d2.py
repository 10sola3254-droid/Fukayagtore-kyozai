# -*- coding: utf-8 -*-
from common import *

ASK2 = asklist([
    (1, "The dolphin is a very（ ① ）animal", "すぐあとの文 Many people think …"),
    (2, "dolphins are as（ ② ）as dogs", "as と as の間の形"),
    (3, "イルカが ultrasound（超音波）を使う理由", "❷ ultrasonic waves when …"),
    (4, "（ ③ ）you ever heard such a story?", "ever ＋ heard"),
    (5, "ペルーでイルカが男の人を救った方法", "❸ In Peru のあと"),
    (6, "understand（ ④ ）dolphins help people", "but のあと：まだなぞ"),
    (7, "本文の内容に合っているもの", "選択肢ごとに本文の場所を決める"),
])

W2 = words([
    ("dolphin", "ダルフィン", "イルカ"), ("clever", "クレヴァ", "かしこい"), ("friendly", "フレンドリィ", "人なつこい"),
    ("ability", "アビリティ", "能力"), ("marine biologist", "マリーン バイアロジスト", "海洋生物学者"), ("aquarium", "アクウェアリアム", "水族館"),
    ("report", "リポート", "報道する"), ("needless to say", "ニードレス", "言うまでもなく"), ("communicate", "カミューニケイト", "伝え合う"),
    ("ultrasound", "アルトラサウンド", "超音波"), ("give off", "ギヴ オーフ", "放つ"), ("in danger", "デインジャ", "危険な状態で"),
    ("surprisingly", "サプライズィングリィ", "おどろいたことに"), ("shark", "シャーク", "サメ"), ("protect", "プロテクト", "守る"),
    ("drive away", "ドライヴ アウェイ", "追い払う"), ("drown", "ドラウン", "おぼれる"), ("mystery", "ミステリィ", "なぞ"),
])

P2 = passage("本文（イルカの能力についての説明文）",
 sl("❶ [[1:The dolphin is a very ( ① ) animal]] / that lives in the sea around Japan.", "❶ イルカはとても（①）動物です / 日本のまわりの海にすむ。") +
 sl("[[1:Many people think]] / [[1:that dolphins are very clever and friendly,]] / but many people don't know about their abilities.", "多くの人が思っています / イルカはとてもかしこくて人なつこいと、 / でも多くの人はその能力を知りません。") +
 sl("A marine biologist found / that dolphins can understand some of our words.", "ある海洋生物学者が発見しました / イルカは人の言葉をいくつか理解できると。") +
 sl("[[7:The scientist taught them English words]] / like 'ball' and 'carry' / at an aquarium.", "その科学者はイルカに英語の言葉を教えました / 「ボール」や「運ぶ」のような / 水族館で。") +
 sl("[[7:Some dolphins understood the words]] / a few days later / and carried the ball.", "何頭かのイルカは言葉を理解しました / 数日後に / そしてボールを運びました。") +
 sl("[[2:So, dolphins are as ( ② ) as dogs.]]", "だから、イルカは犬と同じくらい（②）。") +
 sl("After the news was reported on TV, / many aquariums around the world started dolphin shows / to show how clever they are.", "そのニュースがテレビで報道されたあと、 / 世界中の多くの水族館がイルカショーを始めました / イルカがどんなにかしこいかを見せるために。") +
 sl("❷ Needless to say, / dolphins live in the sea.", "❷ 言うまでもなく、 / イルカは海にすんでいます。") +
 sl("Another marine biologist said / that they could communicate with each other / in the ocean.", "別の海洋生物学者は言いました / イルカはおたがいに伝え合うことができると / 海の中で。") +
 sl("They don't have a language, / but they use 'ultrasound' / to speak in the silent and dark sea.", "イルカは言語を持っていません、 / でも「超音波」を使います / 静かで暗い海の中で話すために。") +
 sl("[[3:They give off ultrasonic waves]] / [[3:when their family or friends are in danger]] / [[3:or want to communicate where food is.]]", "イルカは超音波を出します / 家族や友達が危険なとき / または食べ物がどこにあるかを伝えたいときに。") +
 sl("❸ Surprisingly, / dolphins have helped people.", "❸ おどろいたことに、 / イルカは人を助けてきました。") +
 sl("[[4:( ③ ) you ever heard such a story?]]", "そんな話を今までに聞いたことが（③）か？") +
 sl("In Australia, / a man was surfing / when a shark attacked him.", "オーストラリアで、 / ある男の人がサーフィンをしていました / サメがおそってきたとき。") +
 sl("A group of dolphins nearby / swam to him / and protected him from the shark.", "近くにいたイルカの群れが / 彼の所へ泳いで来て / サメから彼を守りました。") +
 sl("The shark was driven away / by the dolphins.", "サメは追い払われました / イルカによって。") +
 sl("[[5:In Peru, a man was drowning at sea.]]", "ペルーで、ある男の人が海でおぼれていました。") +
 sl("[[5:Suddenly, five dolphins came to the man]] / [[5:and took him to the nearest beach.]]", "突然、5頭のイルカが男の人の所へ来て / いちばん近い浜辺へ連れて行きました。") +
 sl("There are a lot of other reports / all over the world / that dolphins help people.", "ほかにもたくさんの報告があります / 世界中に / イルカが人を助けるという。") +
 sl("[[6:Scientists are trying to understand ( ④ ) dolphins help people,]] / [[6:but the mystery is not clear yet.]]", "科学者は、（④）イルカが人を助けるのかを理解しようとしています、 / でもそのなぞはまだはっきりしません。") +
 sl("❹ These days, / many people in foreign countries understand / how smart dolphins are.", "❹ 最近、 / 外国の多くの人がわかっています / イルカがどんなにかしこいかを。") +
 sl("They think aquariums are too small, / [[7:and they don't think dolphins are happy.]]", "彼らは水族館はせますぎると考え、 / イルカは幸せではないと思っています。") +
 sl("Many people don't want to go to aquariums anymore, / and many aquariums stopped dolphin shows.", "多くの人がもう水族館に行きたがらず、 / 多くの水族館がイルカショーをやめました。") +
 sl("They can live longer and better lives / in the ocean.", "イルカはもっと長く、よい生活ができます / 海の中では。") +
 note("〔注〕marine biologist 海洋生物学者／scientist 科学者／needless to say 言うまでもなく／ultrasound 超音波／give off 放つ／ultrasonic 超音波の／drive away 追い払う／drown おぼれる"),
 how="英文はスラッシュ（／）で区切り、下に訳。❶❷…は段落の番号。色のついたところが答えの根拠（問の色と同じ）。")

def Q(n, ttl, jq, chs, body, k=4):
    tail = "" if k == 5 else "次のア～エの中から1つ選び、記号で答えなさい。<br>"
    return qcard(n, f"({n})", "", ttl, prob(jq + tail + en(chs)) + body)

q1 = Q(1, "すぐあとの文とつなげて形容詞を選ぶ", "文中の（ ① ）に入る最も適切な単語を", "The dolphin is a very ( ① ) animal that lives in the sea around Japan.<br>ア important　イ old　ウ popular　エ young",
 askline("イルカがどんな動物か。<b>すぐあとの文</b>とつながる語。") +
 steps([("すぐあとの文を読む。", chunks([("Many people think", "多くの人が思っている", 0), ("that dolphins are very clever and friendly", "イルカはとてもかしこくて人なつこい", 1)])),
        "多くの人によいと思われている動物 →「とても<b>人気のある</b>動物」が自然。"]) +
 ans("ウ　popular") +
 ox([("ア", "important　大切な", "×", "意味が合わない", "あとの文とつながらない"), ("イ", "old　年をとった", "×", "意味が合わない", "イルカ全体には使えない"),
     ("ウ", "popular　人気のある", "○", "○", "Many people think … clever and friendly"), ("エ", "young　若い", "×", "意味が合わない", "イルカ全体には使えない")], head=("", "選択肢の意味", "", "理由")))

q2 = Q(2, "as ＋ もとの形 ＋ as（～と同じくらい）", "文中の（ ② ）に入る単語を", "So, dolphins are as ( ② ) as dogs.<br>ア smart　イ smarter　ウ smartest　エ smarting",
 askline("<b>as と as にはさまれた</b>形容詞の形。") +
 steps([("空所の前後を見る。", chunks([("dolphins are", "イルカは", 0), ("as", "同じくらい", 2), ("( ② )", "かしこい", 4), ("as dogs", "犬と", 2)])),
        "<b>as ＋ 形容詞（もとの形）＋ as …</b> ＝「…と同じくらい～」。er や est はつけない。"]) +
 ans("ア　smart") +
 ox([("ア", "smart　かしこい", "○", "○", "as ～ as の間はもとの形"), ("イ", "smarter　よりかしこい", "×", "形が合わない", "than がないので比較級は使わない"),
     ("ウ", "smartest　いちばんかしこい", "×", "形が合わない", ""), ("エ", "smarting", "×", "形が合わない", "")], head=("", "選択肢の意味", "", "理由")) +
 miss("dogs とくらべているので smarter を選ばない。than がないときは比較級にしない。"))

q3 = Q(3, "ultrasonic（超音波の）を探し、when のあとを読む", "イルカはなぜ ultrasound（超音波）を使うのですか。その理由を",
 "ア 危険や食料の場所を知らせるため　イ 自分の居場所を伝えるため<br>ウ 暗い海の中で敵を追い払うため　エ サメなどの敵から逃げるため",
 askline("超音波を<b>使うとき</b>（理由）。ultrasound・ultrasonic を本文で探す。") +
 link(3, [("危険や食料の場所を知らせる", "", "❷ They give off ultrasonic waves when their family or friends are in danger or want to communicate where food is.", "家族や友達が危険なとき、または食べ物の場所を伝えたいときに超音波を出す")]) +
 bub("in danger ＝ 危険な状態で。where food is ＝ 食べ物が<b>どこにあるか</b>。") +
 ans("ア") +
 ox([("ア", "危険や食料の場所を知らせる", "○", "○", "❷ in danger … where food is"),
     ("イ", "自分の居場所を伝える", "×", "ない", "自分の場所とは書いていない"),
     ("ウ", "暗い海で敵を追い払う", "×", "ちがう", "追い払うのは❸の別の話"),
     ("エ", "サメなどの敵から逃げる", "×", "ちがう", "サメは❸の別の話")]))

q4 = Q(4, "Have you ever ＋ 過去分詞 ～?", "文中の（ ③ ）に入る単語を", "( ③ ) you ever heard such a story?<br>ア Are　イ Did　ウ Do　エ Have",
 askline("ever（今までに）と heard（過去分詞）に合う語。") +
 steps([("空所の後ろの形を見る。", chunks([("( ③ )", "？", 4), ("you", "あなたは", 0), ("ever", "今までに", 1), ("heard", "聞いた（過去分詞）", 2), ("such a story?", "そんな話を", 0)])),
        "経験をたずねる形 <b>Have you ever ＋ 過去分詞 ～?</b> ＝ 今までに～したことがありますか。"]) +
 ans("エ　Have") +
 ox([("ア", "Are", "×", "形が合わない", "Are you heard は受け身の形"), ("イ", "Did", "×", "形が合わない", "Did のあとは原形 hear"),
     ("ウ", "Do", "×", "形が合わない", "Do のあとは原形 hear"), ("エ", "Have", "○", "○", "Have you ever ＋ 過去分詞")], head=("", "選択肢", "", "理由")))

q5 = Q(5, "Peru（ペルー）を探して、次の文を読む", "ペルーでイルカはどのようにして男の人を救ったのですか。",
 "ア 波を立てて泳ぎやすくした　イ 近くにいた船まで案内した<br>ウ 近くの浜辺まで連れて行った　エ 飛び跳ねて緊急事態を知らせた",
 askline("<b>ペルー</b>でイルカがしたこと。") +
 steps([("Peru を本文で探す。", chunks([("In Peru,", "ペルーで", 4), ("a man was drowning at sea", "男の人が海でおぼれていた", 0)])),
        ("次の文を意味のまとまりで読む。", chunks([("five dolphins", "5頭のイルカが", 0), ("came to the man", "男の人の所へ来た", 0), ("took him", "彼を連れて行った", 4), ("to the nearest beach", "いちばん近い浜辺へ", 4)]))]) +
 bub("take ＋ 人 ＋ to ＋ 場所 ＝「人を～へ<b>連れて行く</b>」。took は take の過去形。") +
 ans("ウ") +
 ox([("ア", "波を立てて泳ぎやすくした", "×", "ない", "本文にない"),
     ("イ", "近くの船まで案内した", "×", "ちがう", "船ではなく浜辺（beach）"),
     ("ウ", "近くの浜辺まで連れて行った", "○", "○", "took him to the nearest beach"),
     ("エ", "飛び跳ねて知らせた", "×", "ない", "本文にない")]) +
 miss("オーストラリアの話（サメを追い払った）とまぜない。"))

q6 = Q(6, "間接疑問：why ＋ 主語 ＋ 動詞（なぜ～か）", "文中の（ ④ ）に入る単語を", "Scientists are trying to understand ( ④ ) dolphins help people, but the mystery is not clear yet.<br>ア how　イ when　ウ where　エ why",
 askline("科学者にとって<b>まだなぞ</b>（わからない）こと。") +
 steps([("but のあとを読む。", chunks([("but", "でも", 0), ("the mystery is not clear yet", "そのなぞはまだはっきりしない", 4)])),
        "どのように・いつ・どこで助けたかは話に書いてある。わからないのは「<b>なぜ</b>助けるのか」→ <b>why</b>。",
        ("文に入れて確かめる。", chunks([("Scientists are trying to understand", "科学者は理解しようとしている", 0), ("why", "なぜ", 4), ("dolphins help people", "イルカが人を助けるのか", 1)]))]) +
 ans("エ　why") +
 ox([("ア", "how　どのように", "×", "意味が合わない", "助け方は話に書いてある"), ("イ", "when　いつ", "×", "意味が合わない", ""),
     ("ウ", "where　どこで", "×", "意味が合わない", "オーストラリア・ペルーと書いてある"), ("エ", "why　なぜ", "○", "○", "なぞ ＝ 理由がわからない")], head=("", "選択肢の意味", "", "理由")))

q7 = Q(7, "内容一致：選択肢を1つずつ本文で確かめる", "次のア～オの英文の中で、本文の内容に合っているものを1つ選び、記号で答えなさい。<br>",
 "ア Dolphins are the smartest animals in the world.<br>イ Dolphins cannot understand our words at the moment.<br>ウ A scientist helped dolphins to understand basic human language.<br>エ Scientists can understand dolphins' ultrasonic waves.<br>オ Most people think dolphins in aquariums have a happy life.",
 askline("本文に<b>合っている</b>もの。選択肢ごとに本文の場所を決めて、1つずつ○×をつける。") +
 link(7, [("A scientist helped dolphins to understand basic human language", "科学者がイルカが人の基本的な言葉をわかるよう手助けした", "❶ The scientist taught them English words … Some dolphins understood the words", "科学者が英語の言葉を教えた…何頭かは言葉を理解した")]) +
 ans("ウ") +
 ox([("ア", "イルカは世界でいちばんかしこい", "×", "ちがう", "❶ as smart as dogs（犬と同じくらい）"),
     ("イ", "今は人の言葉がわからない", "×", "逆", "❶ can understand some of our words"),
     ("ウ", "科学者が、イルカが人の基本的な言葉をわかるよう手助けした", "○", "○", "❶ taught … understood the words"),
     ("エ", "科学者は超音波がわかる", "×", "ない", "❷ 超音波で話すとだけ書いてある"),
     ("オ", "多くの人は水族館のイルカは幸せだと思う", "×", "逆", "❹ they don't think dolphins are happy")]), k=5)

D2 = dict(n=2, title="説明文（イルカの能力）", pt="", head=ASK2 + W2 + P2, qs=[q1, q2, q3, q4, q5, q6, q7])
