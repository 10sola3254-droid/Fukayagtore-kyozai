# -*- coding: utf-8 -*-
# 類題プリント 2023年度 第2回 英語 大問D（会話文：応答を選ぶ）
from etool import *

META = EMETA(2023, 2, "D", "会話文（応答を選ぶ）")
U = "応答"

QA1 = QA(1, "「でも〜でしょ？」への返事は理由を言う", "But のあとの言葉に注目",
         "（　）に入るものを〔　〕から選びなさい。",
         [("(1)", "A: I want a new bike.<br>B: But you have one already.<br>A: (　)<br>〔ア It's too small for me now.　イ I like my bike.〕"),
          ("(2)", "A: I'm going to the station. And you?<br>B: (　)<br>〔ア I'm going to the bank.　イ Yes, I am.〕")], space=10)
AA1 = AP(U, "A 型の確認①", "But への返事・And you?", "(1) But you have one already.　(2) And you?", "(1) ア　(2) ア",
  [("何を言えばよいか", TABLE(["相手の言葉", "答え方"], [["But you have 〜 already.（もう持ってるでしょ）", "**新しいのがほしい理由**（小さい・こわれた など）"],
                                                  ["〜. And you?（あなたは？）", "**同じことを自分について**答える"]]))],
  miss=[("(2) で Yes, I am. を選ぶ", "And you? は「あなたはどこへ？」。Yes / No では答えない")])

QA2 = QA(2, "すすめる・ことわる・たのむの言い方", "次の人の返事を見る",
         "（　）に入るものを〔　〕から選びなさい。",
         [("(1)", "A: I forgot my pen.<br>B: Here's mine. (　)<br>A: Thanks a lot.　〔ア You can use it.　イ I need it.〕"),
          ("(2)", "A: Can we talk now?<br>B: Sorry, (　) Can you come back after lunch?　〔ア I'm busy now.　イ I'm free now.〕")], space=8)
AA2 = AP(U, "A 型の確認②", "すすめる・ことわる", "(1) Here's mine.　(2) Sorry, 〜 Can you come back 〜?", "(1) ア　(2) ア",
  [("前後をつなぐ", TABLE(["", "前", "後ろ", "答え"], [["(1)", "Here's mine.（ぼくのをどうぞ）", "Thanks a lot.", "**使っていいよ**"],
                                                  ["(2)", "Sorry,", "あとでまた来てくれる？", "**今は忙しい**"]]))],
  miss=[("(2) で I'm free now. を選ぶ", "Sorry と「あとで来て」に合わない")])

LEAD = "次の会話文の（　）に入る最も適切なものを、それぞれ①〜④から1つずつ選びなさい。"
items = [
 MC(U, "(1)", "新しいのがほしい理由", "A: What do you want for Christmas?<br>B: I want a new umbrella.<br>A: But you have a nice blue one.<br>B: (　)",
    ["Yes, I like blue.", "I lost it on the train last week.", "It's raining now.", "You can use mine."], 2,
    "A：「でも、すてきな青いのを持ってるでしょ」→ B は**新しいのがほしい理由**を言う →「先週電車でなくしたんだ」。",
    [("うん、青が好き", "理由にならない"), ("先週電車でなくした", "○"), ("今雨がふっている", "理由にならない"), ("ぼくのを使っていいよ", "人がちがう")], cols=1),
 MC(U, "(2)", "And you?「あなたは？」", "A: Hi, Mike. What are you doing here?<br>B: I'm waiting for my sister. And you?<br>A: (　)",
    ["Yes, I'm waiting.", "I'm here to buy a birthday present.", "She is my sister.", "I'm fine, thank you."], 2,
    "And you? ＝「あなたは（ここで何をしているの）？」→ **自分がここにいる理由**を答える。",
    [("はい、待っている", "Yes / No では答えない"), ("誕生日プレゼントを買いに来た", "○"), ("彼女はぼくの姉だ", "話に合わない"), ("元気です", "How are you? への返事")], cont=True, cols=1, pos=4),
 MC(U, "(3)", "使っていいよ", "A: What's wrong, Yuta?<br>B: It's raining, but I don't have an umbrella.<br>A: I have two. (　)<br>B: Thank you. You're so kind.",
    ["You can use this one.", "I don't need one.", "Where did you buy it?", "It will stop soon."], 1,
    "A「2本持っている」→（　）→ B「ありがとう。親切だね」→「**こっちを使っていいよ**」。",
    [("こっちを使っていいよ", "○"), ("ぼくは必要ない", "「親切」につながらない"), ("どこで買ったの？", "話に合わない"), ("すぐやむよ", "「親切」につながらない")], cont=True, cols=1, pos=3),
 MC(U, "(4)", "今は忙しい", "A: Excuse me. I'd like to ask some questions about the volunteer work.<br>B: Sure, (　)<br>A: All right. When should I come back?<br>B: Around three. I'll be free then.",
    ["but I'm busy right now.", "and you can ask me now.", "but I don't know about it.", "and here's the answer."], 1,
    "あとで A：「いつまた来ればいい？」B：「3時ごろ。そのときは**手があく**」→ 今は**忙しい**。",
    [("でも今はちょっと忙しい", "○"), ("今聞いていいよ", "あとで来る話と合わない"), ("でもそれについて知らない", "3時に来てと言っている"), ("これが答えだ", "話に合わない")], cont=True, cols=1, pos=2),
 MC(U, "(5)", "別のものと交換したい", "A: Excuse me. I bought these shoes here yesterday, but they're too small. (　)<br>B: Sure. Do you have the receipt?<br>A: Yes, here it is.",
    ["Do you have a bag?", "How much are they?", "Can I change them for a bigger size?", "Where can I buy shoes?"], 3,
    "「小さすぎる」→（　）→ 店員「いいですよ。レシートはありますか」→「**大きいサイズと交換できますか**」。",
    [("ふくろはありますか", "話に合わない"), ("いくらですか", "もう買っている"), ("大きいサイズと交換できますか", "○"), ("どこでくつを買えますか", "ここで買っている")], cont=True, cols=1),
]
QB1 = QB("会話文（応答を選ぶ）", LEAD, [q for q, _ in items], space=6)
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for _, b in items]
