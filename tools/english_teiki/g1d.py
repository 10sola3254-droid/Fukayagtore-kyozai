# 中1 Real Life English 4（レストランで注文する）I'd like ～.（2026-12 定期試験対策で追加）
from common import N, S, H

C = "中1 英語"

RLE4 = dict(
file="english-teiki-1-rle4-id-like", chip=C, title="1年RLE4 I'd like ～.「～をお願いします」（注文する）",
topic="I'd like ～.「～をお願いします・～がほしいのですが」",
goal="お店で注文するときは {I'd like} ～.（～をお願いします）を使います。I'd は [[I would]] を短くした形で、want よりていねいな言い方です。\n店員の「何になさいますか」は {What would you like?}、「～はいかがですか」は {Would you like} ～? です。",
explain=[
 ("kata", "文の型（～をお願いします）", [("I'd", "私は（I would）"), ("{like}", "ほしい（ていねい）", 1), ("{a hamburger.}", "何を")],
  "I'd like ～. ＝ I want ～. のていねいな言い方。like に s はつけない（would のあとは原形）。"),
 ("table", "レストラン・お店の会話", [
   ("店員", "{What would you like?}", "ワット ウッジュー ライク", "何になさいますか。（ご注文は？）"),
   ("客", "{I'd like} a hamburger and a cola.", "アイドゥ ライク", "ハンバーガーとコーラをお願いします。"),
   ("店員", "{Would you like} some dessert?", "ウッジュー ライク", "デザートはいかがですか。"),
   ("客", "{Yes, please.} / {No, thank you.}", "イエス プリーズ／ノウ サンキュー", "はい、お願いします。／いいえ、けっこうです。"),
   ("店員", "Anything else? ― That's all.", "エニスィング エルス／ザッツ オール", "ほかにございますか。― それで全部です。"),
   ("客", "{How much} is it? ― It's 800 yen.", "ハウ マッチ", "いくらですか。― 800円です。")]),
 ("two", [("I'd like ＋ もの", "I'd like {some water}.\n→ 「～をお願いします」「～がほしいのですが」"),
          ("I'd like to ＋ 動詞の原形", "I'd like {to eat} curry.\n→ 「～したいのですが」（want to のていねいな形）")]),
],
kotsu="「ほしいのですがね」の部分を I'd like のまとまりにします。たずねるときは What / Would を先に出して、would you like の順にします。",
miss=["I'd {likes} は×。would（'d）のあとは原形 like", "Would you like ～? の答えは {Yes, please.} / {No, thank you.}（Yes, I like. は×）", "What do you like?（何が好き？）と What would you like?（何になさいますか）をまちがえない"],
test=["What would you like? ― I'd like ～. の会話の空所補充がよく出る", "Would you like ～? への答え方（Yes, please. / No, thank you.）を選ぶ問題がよく出る"],
examples=[
 N("私はハンバーガーがほしいのですが。（ハンバーガーをお願いします。）",
   [("私はね", "I", "誰が"), ("ハンバーガーが", "a hamburger", "何を"), ("ほしいのですが", "'d like", "ほしい（ていねい）")],
   [0, 2, 1],
   "「～がほしいのですが」「～をお願いします」→ {I'd like} ～。I'd は I would を短くした形。",
   "I'd like a hamburger.",
   "誰が → I ／ ほしい（ていねい）→ 'd like ／ 何を → a hamburger",
   "I'd likes は×。like はいつも原形。",
   label="I'd like ＋ もの", kana="アイドゥ ライク ア ハンバーガァ"),
 N("何になさいますか。（ご注文は何ですか。）",
   [("", "What", "何を", H), ("あなたはね", "would you", "誰が（ていねいにたずねる）"), ("なさいますか", "like", "ほしいか")],
   [0, 1, 2],
   "「何を」→ What で始める。ていねいにたずねるので do ではなく {would} を使う。",
   "What would you like?",
   "何を → What ／ ていねいにたずねるしるし＋誰が → would you ／ ほしいか → like",
   "What do you like? だと「何が好きですか」になってしまう。",
   label="店員の質問", kana="ワット ウッジュー ライク"),
],
q=[
 dict(h="問1 正しい語句を選ぶ", inst="次の（　）内から正しいものを選びなさい。", items=[
  S("I'd (like / likes) some orange juice.", "like", "'d（would）のあとは原形 like。", hint="would のあとの動詞の形は？"),
  S("A: What (would / do) you like?　B: I'd like a pizza.", "would", "注文をたずねる → What would you like?", hint="B は「ピザをお願いします」と注文している。"),
  S("A: Would you like some tea?\nB: (Yes, please. / Yes, I like.)", "Yes, please.", "すすめられたときの答えは Yes, please.（はい、お願いします）。", hint="「はい、お願いします」はどちら？"),
  S("I'd like (to eat / eating) curry.", "to eat", "「～したいのですが」→ I'd like to ＋ 動詞の原形。", hint="want to と同じ形。"),
 ]),
 dict(h="問2 日本語に合う文にする", inst="日本語に合うように（　）に1語ずつ入れなさい。", items=[
  S("A: 何になさいますか。　B: サンドイッチをお願いします。\nA: (　) would you like?　B: I'd (　) a sandwich.", "What / like", "店員 → What would you like? ／ 客 → I'd like ～.", hint="「何を」と「ほしい」。"),
  S("コーヒーはいかがですか。\n(　) you (　) some coffee?", "Would / like", "「～はいかがですか」→ Would you like ～?", hint="ていねいにすすめる言い方。"),
  S("A: ほかにございますか。　B: それで全部です。\nA: Anything (　)?　B: That's (　).", "else / all", "Anything else? ― That's all. はセットで覚える。", hint="「ほかに」と「全部」。"),
 ]),
 dict(h="問3 並べかえ", inst="日本語に合うように（　）内の語句を並べかえなさい。", items=[
  N("私はフライドポテトがほしいのですが。",
    [("私はね", "I'd", "誰が（I would）"), ("フライドポテトが", "French fries", "何を"), ("ほしいのですが", "like", "ほしい")],
    [0, 2, 1], "「～がほしいのですが」→ I'd like ～。", "I'd like French fries.",
    "誰が → I'd ／ ほしい → like ／ 何を → French fries", "French fries（フライドポテト）は2語で1つのまとまり。",
    words="like / French / I'd / fries", hint="I'd like ＋ もの の順。"),
  N("水はいかがですか。",
    [("", "Would", "ていねいにすすめる", H), ("あなたはね", "you", "誰が"), ("水は", "some water", "何を"), ("いかがですか", "like", "ほしいか")],
    [0, 1, 3, 2], "「～はいかがですか」→ Would you like ～? Would を最初に。", "Would you like some water?",
    "ていねいにすすめる → Would ／ 誰が → you ／ ほしいか → like ／ 何を → some water", "Do you like some water? は×（「好きですか」になる）。",
    words="some / like / would / water / you", hint="Would で始めよう。"),
  N("私は大きいサイズのコーラがほしいのですが。",
    [("私はね", "I'd", "誰が（I would）"), ("大きいサイズのコーラが", "a large cola", "何を"), ("ほしいのですが", "like", "ほしい")],
    [0, 2, 1], "I'd like のあとに「何を」。large（大きい）は cola の前。", "I'd like a large cola.",
    "誰が → I'd ／ ほしい → like ／ 何を → a large cola", "a large cola の語順（a → large → cola）に注意。",
    words="a / cola / I'd / large / like", hint="形容詞は名詞の前。"),
 ]),
 dict(h="問4 英作文", inst="次の日本語を英語にしなさい。", long=True, items=[
  N("（店員として）何になさいますか。",
    [("", "What", "何を", H), ("あなたはね", "would you", "誰が（ていねいにたずねる）"), ("なさいますか", "like", "ほしいか")],
    [0, 1, 2], "注文をたずねる → What would you like?", "What would you like?",
    "何を → What ／ would you ／ ほしいか → like", "do ではなく would。", hint="What で始めて、ていねいに。"),
  N("私はチーズバーガーを1つお願いします。",
    [("私はね", "I'd", "誰が（I would）"), ("チーズバーガーを1つ", "a cheeseburger", "何を"), ("お願いします", "like", "ほしい")],
    [0, 2, 1], "「～をお願いします」→ I'd like ～。", "I'd like a cheeseburger.",
    "誰が → I'd ／ ほしい → like ／ 何を → a cheeseburger", "「1つ」は a で表す。", hint="I'd like ＋ もの。"),
  N("私はお茶を飲みたいのですが。",
    [("私はね", "I'd", "誰が（I would）"), ("お茶を", "some tea", "何を"), ("飲みたいのですが", "like to drink", "～したい（ていねい）")],
    [0, 2, 1], "「～したいのですが」→ I'd like to ＋ 動詞の原形。", "I'd like to drink some tea.",
    "誰が → I'd ／ ～したい → like to drink ／ 何を → some tea", "I'd like drink は×。to を忘れない。", hint="want to のていねいな形。"),
 ]),
])

UNITS = [RLE4]
