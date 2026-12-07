# -*- coding: utf-8 -*-
# 類題プリント 2023年度 第1回 英語 大問D（会話文：応答を選ぶ）
from etool import *

META = EMETA(2023, 1, "D", "会話文（応答を選ぶ）")
U = "応答"

QA1 = QA(1, "あいづち「そうなの？」は前の文の動詞に合わせる", "前の文の 主語・動詞・時",
         "（　）に入るあいづちを〔　〕から選びなさい。",
         [("(1)", "A: My brother went to Canada last year.<br>B: (　)　〔ア Did he?　イ Was he?〕"),
          ("(2)", "A: I'm very hungry.<br>B: (　) Let's have lunch.　〔ア Do you?　イ Are you?〕")], space=8)
AA1 = AP(U, "A 型の確認①", "あいづちは前の文の動詞に合わせる", "(1) My brother went 〜　(2) I'm very hungry", "(1) ア　(2) イ",
  [("前の文から作る", TABLE(["前の文", "主語 → 代名詞", "動詞 → 助動詞", "あいづち"], [["My brother **went**", "he", "過去の一般動詞 → did", "**Did he?**"],
                                                                         ["I'**m** hungry", "you", "be 動詞 → are", "**Are you?**"]]))],
  miss=[("(1) を Was he? にする", "went は一般動詞。be 動詞ではない")])

QA2 = QA(2, "電話・道案内の決まった言い方", "場面に印",
         "（　）に入るものを〔　〕から選びなさい。",
         [("(1)", "A: Can I speak to Ken?<br>B: Sorry, he's out now.<br>A: (　)<br>〔ア Can I leave a message?　イ Can I take a message?〕"),
          ("(2)", "A: Turn right at the second corner, and …<br>B: (　) I didn't catch that.<br>〔ア Pardon?　イ Thank you.〕")], space=10)
AA2 = AP(U, "A 型の確認②", "電話・聞き返しの言い方", "(1) かけた側が伝言を残す　(2) 聞き取れなかった", "(1) ア　(2) ア",
  [("決まった言い方", TABLE(["場面", "言い方"], [["（かけた側）伝言を残してもいい？", "**Can I leave a message?**"], ["（受けた側）伝言を受けましょうか", "Can I take a message?"],
                                               ["もう一度言って", "**Pardon?** / Could you say that again?"], ["もっとゆっくり話して", "Could you speak more slowly?"]]))],
  miss=[("(1) を take にする", "take a message は電話を受けた側の言葉")])

LEAD = "次の会話文の（　）に入る最も適切なものを、それぞれ①〜④から1つずつ選びなさい。"
items = [
 MC(U, "(1)", "Did he?「そうなの？」", "A: Your watch is really nice.<br>B: Thanks. My uncle bought it for me in Switzerland.<br>A: (　)<br>B: Yes. He goes there every year for work.",
    ["Was it?", "Did he?", "Does it?", "You're welcome."], 2,
    "前の文：My uncle **bought**（一般動詞の過去）→ he ＋ did → **Did he?**（おじさんが買ってくれたの？）。あとの Yes. He goes there 〜 とも合う。",
    [("", "bought は一般動詞"), ("（おじさんが）買ってくれたの？", "○"), ("", "時と主語が合わない"), ("どういたしまして", "お礼への返事")], cols=1),
 MC(U, "(2)", "How about you?「あなたは？」", "A: What do you usually do on Sundays?<br>B: I usually play soccer with my friends. (　)<br>A: I often go fishing with my father.",
    ["How about you?", "How are you?", "How did you go there?", "How long did you play?"], 1,
    "自分のことを言ったあと、**相手にも同じことを聞く** →「あなたは？」。A が「父とつりに行く」と答えている。",
    [("あなたは？", "○"), ("元気？", "話に合わない"), ("どうやって行ったの？", "話に合わない"), ("どのくらいしたの？", "A の答えと合わない")], cont=True, cols=1, pos=3),
 MC(U, "(3)", "伝言を受ける", "A: Hello, this is Yuki. May I speak to Emma?<br>B: Sorry, she's taking a bath now.<br>A: Can I leave a message for her?<br>B: (　)",
    ["No, I'm not.", "Sure. What is it?", "You're welcome.", "Hold on, please."], 2,
    "Can I leave a message?（伝言を残してもいい？）→「**いいよ。何？**」。",
    [("", "形が合わない"), ("いいよ。何？", "○"), ("どういたしまして", "お礼への返事"), ("（電話を）切らずに待って", "本人は出られない")], cont=True, cols=1, pos=4),
 MC(U, "(4)", "もう一度言って", "A: Excuse me. Where is the post office?<br>B: Go down this street and turn right at the bank. It's next to the hospital.<br>A: Sorry. (　)<br>B: Sure. Go down this street …",
    ["Could you say that again?", "Can you see the bank?", "Do you want to go there?", "Where are you going?"], 1,
    "あとで B が **Sure. Go down this street …**（同じ説明をくり返している）→「**もう一度言ってくれますか**」。",
    [("もう一度言ってくれますか", "○"), ("銀行が見えますか", "道を聞いている人の言葉ではない"), ("そこに行きたいですか", "人がちがう"), ("どこに行くの？", "人がちがう")], cont=True, cols=1, pos=2),
 MC(U, "(5)", "手伝ってくれる？", "A: Oh no, my room is a mess. My friends are coming in an hour.<br>B: Really?<br>A: (　)<br>B: Sorry, I'm busy. You should clean it yourself.",
    ["What happened?", "Shall I help you?", "Can you help me clean it?", "Do you want me to clean it?"], 3,
    "あとの B：「ごめん、いそがしい。**自分で**そうじしなさい」→ A は**手伝いをたのんだ** →「そうじを手伝ってくれる？」。",
    [("何があったの？", "話に合わない"), ("手伝いましょうか", "手伝う側の言葉"), ("そうじを手伝ってくれる？", "○"), ("私にそうじしてほしい？", "手伝う側の言葉")], cont=True, cols=1),
]
QB1 = QB("会話文（応答を選ぶ）", LEAD, [q for q, _ in items], space=6)
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for _, b in items]
