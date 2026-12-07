# -*- coding: utf-8 -*-
# 類題プリント 2024年度 第2回 英語 大問D（会話文：応答を選ぶ）
from etool import *

META = EMETA(2024, 2, "D", "会話文（応答を選ぶ）")
U = "応答"

QA1 = QA(1, "How で始まる質問への返事", "Yes / No では答えない",
         "Aの言葉への返事として合うものを〔　〕から選びなさい。",
         [("(1)", "A: How was your trip to Kyoto?<br>B: (　)　〔ア It was great.　イ Yes, it was.〕"),
          ("(2)", "A: How about going to the movies tonight?<br>B: (　)　〔ア By bus.　イ That sounds nice.〕")], space=8)
AA1 = AP(U, "A 型の確認①", "How で始まる質問への返事", "(1) How was 〜?　(2) How about 〜ing?", "(1) ア　(2) イ",
  [("何を聞いているか", TABLE(["質問", "意味", "答え方"], [["How was 〜?", "〜は**どうだった**？（感想）", "It was great. など"],
                                                       ["How about 〜ing?", "〜**しない**？（さそい）", "**That sounds nice.** / Sounds good."],
                                                       ["How do you come?", "**どうやって**（方法）", "By bus."]]))],
  miss=[("(1) で Yes, it was. を選ぶ", "How の質問に Yes / No では答えない")])

QA2 = QA(2, "（　）のあとの文とつなげる", "あとの文がヒント",
         "（　）に入るものを〔　〕から選びなさい。",
         [("(1)", "A: Can you help me with my homework?<br>B: (　) I'm busy now.　〔ア Sorry, I can't.　イ Sure.〕"),
          ("(2)", "A: Thank you for the nice present.<br>B: (　)　〔ア You're welcome.　イ That's too bad.〕")], space=8)
AA2 = AP(U, "A 型の確認②", "（　）のあとの文とつなげる", "(1) あと：I'm busy now.　(2) お礼を言われた", "(1) ア　(2) ア",
  [("(1) あとの文を見る", "「今いそがしい」→ 手伝えない →「**ごめん、できない**」。"),
   ("(2) 決まった組", TABLE(["言われたこと", "返事"], [["Thank you.（お礼）", "**You're welcome.**（どういたしまして）"],
                                                  ["悪い知らせ・困りごと", "**That's too bad.**（それはお気の毒に）"]]))],
  miss=[("(1) で Sure. を選ぶ", "あとの「今いそがしい」とつながらない")])

LEAD = "次の会話文の（　）に入る最も適切なものを①〜④から1つずつ選びなさい。"
items = [
 MC(U, "(1)", "How was 〜?（感想）", "A: How was the concert last night?<br>B: (　)",
    ["Yes, it was.", "It was wonderful.", "At the city hall.", "I went with my sister."], 2,
    "How was 〜? ＝「〜は**どうだった**？」と**感想**を聞いている →「すばらしかったよ」。",
    [("はい、そうでした", "How の質問に Yes で答えない"), ("すばらしかった", "○"), ("市役所で", "場所（Where）の答え"), ("姉と行った", "だれと（Who）の答え")], cols=2),
 MC(U, "(2)", "But の前後は反対", "A: Is your headache better now?<br>B: (　) But I'm still a little tired.",
    ["Yes, it is.", "No, it isn't.", "You're welcome.", "Here you are."], 1,
    "「頭痛はよくなった？」→（　）→「**でも**まだ少しつかれている」。But の前は反対の内容 →「うん、よくなった」。",
    [("うん、よくなった", "○ よくなった ⇔ でもつかれている"), ("ううん、よくなっていない", "But とつながらない"), ("どういたしまして", "お礼への返事"), ("はい、どうぞ", "物をわたすとき")], cont=True, cols=2, pos=3),
 MC(U, "(3)", "Can I 〜? への返事", "A: Can I use your dictionary?<br>B: (　) Here you are.",
    ["No, thank you.", "I'm afraid I can't.", "Of course.", "Yes, you are."], 3,
    "「辞書を使ってもいい？」→（　）→「**はい、どうぞ**」とわたしている →「**もちろん**」。",
    [("いいえ、けっこうです", "すすめられたときのことわり"), ("残念ながらできない", "あとで辞書をわたしている"), ("もちろん", "○"), ("はい、あなたはそうです", "形が合わない")], cont=True, cols=2),
 MC(U, "(4)", "相手が困っているとき", "A: I lost my bike key this morning.<br>B: (　)",
    ["That's too bad.", "Nice to meet you.", "You're welcome.", "Good idea."], 1,
    "「今朝、自転車のかぎをなくした」という**困りごと** →「**それはお気の毒に**」。",
    [("それはお気の毒に", "○"), ("はじめまして", "初めて会ったとき"), ("どういたしまして", "お礼への返事"), ("いい考えだね", "提案への返事")], cont=True, cols=2, pos=4),
 MC(U, "(5)", "come と go（相手の所へ行く）", "A: Kenta, can you come here and help me?<br>B: OK, Dad. (　)",
    ["I'm going out.", "I'll be back.", "I'm coming.", "I'll call you."], 3,
    "「こっちに来て手伝って」→「今**行く**よ」。**相手のいる所へ行く**ときは **come** を使う。",
    [("出かけるよ", "相手からはなれる"), ("もどってくるよ", "話に合わない"), ("今行くよ", "○"), ("電話するね", "話に合わない")], cont=True, cols=2, pos=2),
]
QB1 = QB("会話文（応答を選ぶ）", LEAD, [q for q, _ in items], space=6)
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for _, b in items]
