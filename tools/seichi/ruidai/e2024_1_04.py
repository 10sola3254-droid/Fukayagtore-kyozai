# -*- coding: utf-8 -*-
# 類題プリント 2024年度 第1回 英語 大問D（会話文：適文選択）
from etool import *

META = EMETA(2024, 1, "D", "会話文（適文選択）")
U = "会話文"

QA1 = QA(1, "困ったときにたずねる言い方", "次の人の答えを見る",
         "（　）に入る文を〔　〕から選びなさい。",
         [("(1)", "A: The museum is closed today.<br>B: Oh, no! (　)<br>A: You can visit the park next to it.<br>〔ア What can I do?　イ Can I help you?〕"),
          ("(2)", "A: (　)<br>B: The next bus comes at 3:15.<br>〔ア What time does the next bus come?　イ How long does it take?〕")], space=10)
AA1 = AP(U, "A 型の確認①", "困ったときにたずねる言い方", "(1) 次の答え：となりの公園に行けます　(2) 次の答え：3時15分", "(1) ア　(2) ア",
  [("答えから質問を決める", TABLE(["", "答え", "質問"], [["(1)", "You can 〜（〜できますよ）＝ 提案", "**What can I do?**（どうすればいい？）"],
                                                      ["(2)", "at 3:15（時刻）", "**What time** 〜?"]]))],
  miss=[("(1) で Can I help you? を選ぶ", "Can I help you? は手伝う側（店員など）の言葉")])

QA2 = QA(2, "「わかりました」「よかった」の言い方", "決まった返事",
         "次の言葉への返事として合うものを〔　〕から選びなさい。",
         [("(1)", "Please book a room for two nights.　〔ア Certainly.　イ That's too bad.〕"),
          ("(2)", "Your bag was found at the station.　〔ア That's good to hear.　イ No, thank you.〕")], space=8)
AA2 = AP(U, "A 型の確認②", "「わかりました」「よかった」の言い方", "(1) たのまれた　(2) よい知らせ", "(1) ア　(2) ア",
  [("組で覚える", TABLE(["場面", "言い方"], [["たのまれて「かしこまりました」", "**Certainly.** / **Sure.** / **You got it.**"],
                                           ["よい知らせを聞いて「それはよかった」", "**That's good to hear.** / I'm glad to hear that."],
                                           ["すすめられて「いいえ、けっこうです」", "**No, thank you.**"]]))],
  miss=[("(2) で No, thank you. を選ぶ", "何もすすめられていない。よい知らせへの返事")])

CSEL = ["That's good to hear.", "No, thank you.", "What should I do?", "May I help you?",
        "Certainly.", "Where are you from?", "Where can I stay tonight?", "When does the next train leave?"]
TALK = [("Staff", "I'm sorry. The train to Nagano can't run tonight because of the heavy snow."),
        ("Ms. Lee", "Oh, no! I have an important meeting in Nagano tomorrow afternoon. ( 13 )"),
        ("Staff", "You can take the first train tomorrow morning."),
        ("Ms. Lee", "I see. ( 14 )"),
        ("Staff", "It leaves at 6:30 a.m. and arrives in Nagano at 8:45."),
        ("Ms. Lee", "That's fine. Please give me a ticket for that train."),
        ("Staff", "( 15 ) Here is your ticket. It's for seat 5A."),
        ("Ms. Lee", "Thank you. ( 16 ) I don't know this town."),
        ("Staff", "There is a hotel in front of the station. The train company will pay for your room tonight."),
        ("Ms. Lee", "( 17 ) Thank you so much for your help.")]
LEAD = ("次の駅での会話文を読んで、( 13 )〜( 17 )に入る最も適切なものを、下の①〜⑧から1つずつ選びなさい。"
        + PSG("", TALK, note="〔注〕staff 駅員／run （電車が）走る／pay for 〜 〜の代金をはらう", talk=True) + CH(*CSEL, cols=1))
QB1 = QB("会話文（適文選択）", LEAD, [("", "( 13 )［　　］　( 14 )［　　］　( 15 )［　　］　( 16 )［　　］　( 17 )［　　］")], space=6)

JP = ["駅員：申し訳ありません。大雪のため、今夜は長野行きの電車が走れません。", "リーさん：ええっ！明日の午後、長野で大事な会議があるんです。（13）",
      "駅員：明日の朝の始発電車に乗れますよ。", "リーさん：わかりました。（14）", "駅員：午前6時30分に出発して、長野に8時45分に着きます。",
      "リーさん：それで大丈夫です。その電車の切符をください。", "駅員：（15）こちらが切符です。5Aの席です。",
      "リーさん：ありがとう。（16）この町を知らないんです。", "駅員：駅の前にホテルがあります。今夜の部屋代は鉄道会社がはらいます。",
      "リーさん：（17）助けてくれて本当にありがとうございます。"]
SEL_JP = ("①それはよかった　②いいえ、けっこうです　③どうすればいいですか　④お手伝いしましょうか　⑤かしこまりました　"
          "⑥どこの出身ですか　⑦今夜はどこに泊まればいいですか　⑧次の電車はいつ出発しますか")
B = [PG(U, "B 類題", "会話の訳と選択肢の意味", "駅での会話（駅員とリーさん）", "(13) ③　(14) ⑧　(15) ⑤　(16) ⑦　(17) ①",
        blocks=[ST("会話の訳", JT(JP)), ST("選択肢の意味", P(SEL_JP))]),
     AP(U, "B 類題(13)", "どうすればいいか聞く", "リーさん：I have an important meeting … ( 13 )　駅員：You can take the first train tomorrow morning.", "③　What should I do?",
        [("次の返事を見る", "駅員が **You can 〜**（〜できますよ）と方法を教えている → 「**どうすればいいですか**」とたずねた。")],
        rows=[("③", "どうすればいいですか", True, "方法を教える返事と合う"), ("④", "お手伝いしましょうか", False, "駅員が言う言葉")]),
     AP(U, "B 類題(14)", "電車の時刻を聞く", "リーさん：I see. ( 14 )　駅員：It leaves at 6:30 a.m. …", "⑧　When does the next train leave?",
        [("次の返事を見る", "It **leaves at 6:30 a.m.**（午前6時30分に出発）→ 「次の電車は**いつ出発**しますか」。")],
        rows=[("⑥", "どこの出身ですか", False, "時刻の答えと合わない"), ("⑧", "次の電車はいつ出発しますか", True, "leaves at 6:30")], cont=True),
     AP(U, "B 類題(15)", "「かしこまりました」", "リーさん：Please give me a ticket for that train.　駅員：( 15 ) Here is your ticket.", "⑤　Certainly.",
        [("前の言葉", "「切符をください」と**たのまれた** → 駅員「**かしこまりました**。こちらが切符です」。")],
        rows=[("②", "いいえ、けっこうです", False, "切符をわたしている"), ("⑤", "かしこまりました", True, "たのまれたときの返事")], cont=True),
     AP(U, "B 類題(16)", "泊まる所を聞く", "リーさん：Thank you. ( 16 ) I don't know this town.　駅員：There is a hotel in front of the station.", "⑦　Where can I stay tonight?",
        [("前後を読む", "後ろ：「この町を知らない」＋ 駅員「駅の前にホテルがある」→ 「今夜は**どこに泊まれば**いいですか」。")],
        rows=[("⑦", "今夜はどこに泊まればいいですか", True, "ホテルの返事と合う"), ("③", "どうすればいいですか", False, "もう(13)で使った・ホテルの答えに合うのは⑦")], cont=True),
     AP(U, "B 類題(17)", "安心したときの言葉", "駅員：The train company will pay for your room tonight.　リーさん：( 17 ) Thank you so much …", "①　That's good to hear.",
        [("前の言葉", "「部屋代は鉄道会社がはらう」＝**よい知らせ** → 「**それはよかった**」。")],
        rows=[("①", "それはよかった", True, "よい知らせへの返事"), ("②", "いいえ、けっこうです", False, "このあとお礼を言っている")], cont=True)]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
