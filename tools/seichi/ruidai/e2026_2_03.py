# -*- coding: utf-8 -*-
# 類題プリント 2026年度 第2回 英語 大問C（会話文：適文選択）
from etool import *

META = EMETA(2026, 2, "C", "会話文（適文選択）")
U = "会話文"

QA1 = QA(1, "（　）の前後の気持ち・話題をつなぐ", "前と後ろの両方を読む",
         "（　）に入る文を〔　〕から選びなさい。",
         [("(1)", "A: I won the speech contest!<br>B: (　) You practiced very hard.<br>〔ア I'm glad to hear that.　イ That's too bad.〕"),
          ("(2)", "A: I like this town. (　) There are no tall buildings here.<br>〔ア It's very different from Osaka.　イ It's the same as Osaka.〕")], space=10)
AA1 = AP(U, "A 型の確認①", "（　）の前後の気持ち・話題をつなぐ", "(1) スピーチコンテストで優勝！　(2) 高い建物がない", "(1) ア　(2) ア",
  [("前後のヒント",
    TABLE(["", "前・後ろ", "（　）"], [["(1)", "前：優勝した（よい知らせ）", "I'm glad to hear that.（それを聞いてうれしい）"],
                                     ["(2)", "後ろ：ここには高い建物がない", "It's very different from Osaka.（大阪とはずいぶんちがう）"]])),
   ("気持ちの言葉", ["よい知らせ → **I'm glad to hear that.**　悪い知らせ → **That's too bad.** / I'm sorry to hear that."])],
  miss=[("(1) で That's too bad. を選ぶ", "優勝はよい知らせ")])

QA2 = QA(2, "買い物の決まった言い方", "店員・客のどちらの言葉か",
         "次の言葉を言うのは、店員か客か。〔店員・客〕で答えなさい。",
         [("(1)", "May I help you?"), ("(2)", "What do you recommend?"), ("(3)", "Here you go."), ("(4)", "That will be 800 yen.")], space=8)
AA2 = AP(U, "A 型の確認②", "買い物の決まった言い方", "May I help you? / What do you recommend? / Here you go. / That will be 800 yen.",
  "(1) 店員　(2) 客　(3) 客（お金をわたす）　(4) 店員",
  [("意味と言う人",
    TABLE(["言い方", "意味", "言う人"], [["May I help you?", "いらっしゃいませ（お手伝いしましょうか）", "店員"],
                                     ["What do you recommend?", "何がおすすめですか", "客"],
                                     ["Here you go. / Here you are.", "はい、どうぞ（物やお金をわたす）", "わたす人"],
                                     ["That will be 〜 yen.", "〜円になります", "店員"]]))],
  miss=[("Here you go. を「行ってらっしゃい」と考える", "物やお金をわたすときの「はい、どうぞ」")])

CSEL = ["What do you recommend?", "Here you go.", "You look tired.", "I'm glad to hear that.",
        "That's too bad.", "It's too cold to swim there.", "It's very different from my city.", "I'm interested in Japanese food culture."]
TALK = [("Clerk", "Hello. May I help you?"),
        ("Tourist", "Yes. I went to Nikko Toshogu Shrine this morning. It was beautiful!"),
        ("Clerk", "( 13 ) Many people come from all over the world to see it."),
        ("Tourist", "I'd like to buy a present for my family. ( 14 )"),
        ("Clerk", "How about these chopsticks? They are made of wood from the mountains near here."),
        ("Tourist", "They're nice. My mother loves cooking. ( 15 )"),
        ("Clerk", "Then you'll also like this book. It shows how to cook traditional Japanese food."),
        ("Tourist", "Great! I live in New York, so this town is quiet for me. ( 16 ) There are so many trees here."),
        ("Clerk", "Yes, the nature here is wonderful. OK, the chopsticks and the book are 2,500 yen."),
        ("Tourist", "( 17 ) Thank you for your help.")]
LEAD = ("次の会話文を読んで、( 13 )〜( 17 )に入る最も適切なものを、下の①〜⑧から1つずつ選びなさい。"
        + PSG("", TALK, note="〔注〕chopsticks はし／be made of 〜 〜でできている／traditional 伝統的な", talk=True) + CH(*CSEL, cols=1))
QB1 = QB("会話文（適文選択）", LEAD, [("", "( 13 )［　　］　( 14 )［　　］　( 15 )［　　］　( 16 )［　　］　( 17 )［　　］")], space=6)

JP = ["店員：こんにちは。いらっしゃいませ。", "観光客：はい。今朝、日光東照宮に行きました。美しかったです！",
      "店員：（13）世界中からたくさんの人がそれを見に来るんですよ。", "観光客：家族へのプレゼントを買いたいんです。（14）",
      "店員：このおはしはいかがですか。この近くの山の木でできているんです。", "観光客：すてきですね。母は料理が大好きなんです。（15）",
      "店員：それなら、この本も気に入りますよ。伝統的な日本料理の作り方がのっています。",
      "観光客：いいですね！私はニューヨークに住んでいるので、この町は静かに感じます。（16）ここにはとてもたくさんの木があります。",
      "店員：ええ、ここの自然はすばらしいですよ。では、おはしと本で2,500円です。", "観光客：（17）手伝ってくれてありがとう。"]
SEL_JP = ("①何がおすすめですか　②はい、どうぞ　③つかれているようですね　④それを聞いてうれしいです　⑤それはお気の毒に　"
          "⑥そこは寒すぎて泳げません　⑦私の町とはずいぶんちがいます　⑧日本の食文化に興味があります")
B = [PG(U, "B 類題", "会話の訳と選択肢の意味", "おみやげ店での会話（店員と観光客）", "(13) ④　(14) ①　(15) ⑧　(16) ⑦　(17) ②",
        blocks=[ST("会話の訳", JT(JP)), ST("選択肢の意味", P(SEL_JP))]),
     AP(U, "B 類題(13)", "「美しかった！」への返事", "観光客：It was beautiful!　店員：( 13 ) Many people come … to see it.", "④　I'm glad to hear that.",
        [("前の言葉の気持ち", "観光客は「美しかった！」と**よい感想**を言っている → 店員は「それを聞いてうれしい」。")],
        rows=[("③", "つかれているようですね", False, "楽しんだ話をしている"), ("④", "それを聞いてうれしい", True, "よい感想への返事"),
              ("⑤", "それはお気の毒に", False, "悪い知らせへの返事")]),
     AP(U, "B 類題(14)", "おすすめをたずねる", "観光客：I'd like to buy a present … ( 14 )　店員：How about these chopsticks?", "①　What do you recommend?",
        [("次の返事を見る", "店員が **How about 〜?**（〜はいかがですか）とすすめている → 客は「何がおすすめですか」とたずねた。")],
        rows=[("①", "何がおすすめですか", True, "次が How about 〜?"), ("②", "はい、どうぞ", False, "まだ何も買っていない")], cont=True),
     AP(U, "B 類題(15)", "母の料理の話に続ける", "観光客：My mother loves cooking. ( 15 )　店員：Then you'll also like this book. It shows how to cook traditional Japanese food.",
        "⑧　I'm interested in Japanese food culture.",
        [("次の返事を見る", "店員は「**それなら**この本も気に入る（日本料理の作り方の本）」→ 客は日本の**食文化**に興味があると言った。")],
        rows=[("⑥", "そこは寒すぎて泳げない", False, "話に合わない"), ("⑦", "私の町とはずいぶんちがう", False, "ここでは町の話をしていない"),
              ("⑧", "日本の食文化に興味がある", True, "Then 〜 cook Japanese food と合う")], cont=True),
     AP(U, "B 類題(16)", "町をくらべる文", "観光客：I live in New York, so this town is quiet for me. ( 16 ) There are so many trees here.",
        "⑦　It's very different from my city.",
        [("前後を読む", "前：ニューヨークに住んでいる・この町は静か　後ろ：木がとても多い → 自分の町と**くらべて**「ずいぶんちがう」。")],
        rows=[("⑦", "私の町とはずいぶんちがう", True, "ニューヨークとくらべている"), ("⑥", "そこは寒すぎて泳げない", False, "泳ぐ話はない")], cont=True),
     AP(U, "B 類題(17)", "お金をわたすときの言葉", "店員：… the chopsticks and the book are 2,500 yen.　観光客：( 17 ) Thank you for your help.", "②　Here you go.",
        [("前の言葉", "店員「2,500円です」→ 客がお金をわたす →「**はい、どうぞ**」。")],
        rows=[("②", "はい、どうぞ", True, "お金をわたす"), ("④", "それを聞いてうれしい", False, "値段を聞いて言う言葉ではない")], cont=True)]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
