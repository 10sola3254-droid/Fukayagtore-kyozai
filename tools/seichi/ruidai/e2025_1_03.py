# -*- coding: utf-8 -*-
# 類題プリント 2025年度 第1回 英語 大問C（会話文：適文選択）
from etool import *

META = EMETA(2025, 1, "C", "会話文（適文選択）")
U = "会話文"

QA1 = QA(1, "質問の形と答えの形を合わせる", "Why → Because／理由",
         "（　）に入る文を〔　〕から選びなさい。",
         [("(1)", "A: (　)<br>B: Because I love animals.<br>〔ア Why do you want to be a vet?　イ What animal do you have?〕"),
          ("(2)", "A: You have to come at 7 a.m. (　)<br>B: Yes, no problem.<br>〔ア Is that OK?　イ What time is it?〕")], space=10)
AA1 = AP(U, "A 型の確認①", "質問の形と答えの形を合わせる", "(1) Because 〜　(2) Yes, no problem.", "(1) ア　(2) ア",
  [("答えの形から質問を決める",
    TABLE(["答え", "質問の形"], [["Because 〜（〜だから）", "**Why** 〜?（なぜ）"], ["Yes, no problem.（はい、問題ありません）", "**Is that OK?**（それでいいですか）など Yes/No で答える質問"]]))],
  miss=[("(2) で What time is it? を選ぶ", "What の質問には Yes/No で答えない")])

QA2 = QA(2, "あいさつ・お礼の決まった言い方", "言われたら何と返す？",
         "次の言葉への返事として合うものを〔　〕から選びなさい。",
         [("(1)", "Nice to meet you.　〔ア Nice to meet you, too.　イ You're welcome.〕"),
          ("(2)", "Thank you for coming today.　〔ア Thank you for having me.　イ Me, too.〕"),
          ("(3)", "Don't forget to bring your notebook.　〔ア I got it.　イ I forgot it.〕")], space=8)
AA2 = AP(U, "A 型の確認②", "あいさつ・お礼の決まった言い方", "Nice to meet you. / Thank you for coming. / Don't forget to 〜.", "(1) ア　(2) ア　(3) ア",
  [("組で覚える", TABLE(["言われた言葉", "返事"], [["Nice to meet you.（はじめまして）", "Nice to meet you, too. / Glad to meet you."],
                                                 ["Thank you for coming.（来てくれてありがとう）", "Thank you for having me.（呼んでくれてありがとう）"],
                                                 ["Don't forget to 〜.（〜を忘れないで）", "I got it. / OK, I won't.（わかりました）"]]))],
  miss=[("(3) で I forgot it. を選ぶ", "これからのこと。「忘れた」ではなく「わかった」")])

CSEL = ["I live near the hotel.", "Please wear a white shirt.", "Nice to meet you.", "Do you have any questions?",
        "Can you work on Sundays?", "I enjoyed the trip.", "What did you eat?", "Why are you interested in this job?"]
TALK = [("Ms. Hill", "Hello. I'm Kate Hill, the manager of this hotel restaurant."),
        ("Daiki", "Hello. My name is Daiki Mori. ( 13 )"),
        ("Ms. Hill", "Nice to meet you, too. Please sit down. So, Daiki, ( 14 )"),
        ("Daiki", "I want to be a hotel worker in the future. I'd like to learn how to serve customers here."),
        ("Ms. Hill", "Good. We need someone who can work in the morning. ( 15 )"),
        ("Daiki", "Yes. I don't have any classes on Sundays. ( 16 ) It takes only ten minutes by bike."),
        ("Ms. Hill", "Great. Then you can start next Sunday. ( 17 ) And come at 6:30."),
        ("Daiki", "OK. I'll remember that. Thank you very much.")]
LEAD = ("次の会話文はアルバイトの面接の場面である。読んで、( 13 )〜( 17 )に入る最も適切なものを、下の①〜⑧から1つずつ選びなさい。"
        + PSG("", TALK, note="〔注〕manager 店長／serve customers 客の相手をする", talk=True) + CH(*CSEL, cols=1))
QB1 = QB("会話文（適文選択）", LEAD, [("", "( 13 )［　　］　( 14 )［　　］　( 15 )［　　］　( 16 )［　　］　( 17 )［　　］")], space=6)

JP = ["ヒルさん：こんにちは。このホテルのレストランの店長、ケイト・ヒルです。", "ダイキ：こんにちは。森大輝です。（13）",
      "ヒルさん：こちらこそ、はじめまして。どうぞすわって。では、ダイキ、（14）",
      "ダイキ：将来ホテルで働きたいんです。ここでお客さんの相手のしかたを学びたいです。",
      "ヒルさん：いいですね。朝に働ける人が必要なの。（15）", "ダイキ：はい。日曜日は授業がありません。（16）自転車でたった10分です。",
      "ヒルさん：よかった。それなら次の日曜日から始められるわね。（17）それと、6時30分に来てね。", "ダイキ：はい。覚えておきます。ありがとうございました。"]
SEL_JP = ("①ホテルの近くに住んでいます　②白いシャツを着てきてください　③はじめまして　④何か質問はありますか　"
          "⑤日曜日に働けますか　⑥旅行を楽しみました　⑦何を食べましたか　⑧なぜこの仕事に興味があるのですか")
B = [PG(U, "B 類題", "会話の訳と選択肢の意味", "アルバイトの面接（ヒルさんとダイキ）", "(13) ③　(14) ⑧　(15) ⑤　(16) ①　(17) ②",
        blocks=[ST("会話の訳", JT(JP)), ST("選択肢の意味", P(SEL_JP))]),
     AP(U, "B 類題(13)", "初めて会ったときのあいさつ", "ダイキ：My name is Daiki Mori. ( 13 )　ヒルさん：Nice to meet you, too.", "③　Nice to meet you.",
        [("次の返事を見る", "返事が **Nice to meet you, too.**（こちらこそはじめまして）→ ダイキは Nice to meet you. と言った。")],
        rows=[("③", "はじめまして", True, "返事の too と合う"), ("④", "何か質問はありますか", False, "面接を受ける人が最初に言わない")]),
     AP(U, "B 類題(14)", "店長がたずねた理由", "ヒルさん：So, Daiki, ( 14 )　ダイキ：I want to be a hotel worker … I'd like to learn …",
        "⑧　Why are you interested in this job?",
        [("次の返事を見る", "ダイキは「将来ホテルで働きたい・ここで学びたい」と**理由**を話している → 「なぜこの仕事に興味があるの？」")],
        rows=[("⑦", "何を食べましたか", False, "返事と合わない"), ("⑧", "なぜこの仕事に興味があるのですか", True, "理由を話している")], cont=True),
     AP(U, "B 類題(15)", "条件を確かめる", "ヒルさん：We need someone who can work in the morning. ( 15 )　ダイキ：Yes. I don't have any classes on Sundays.",
        "⑤　Can you work on Sundays?",
        [("次の返事を見る", "Yes. ＋「日曜日は授業がない」→ 質問は「**日曜日に働けますか**」。")],
        rows=[("④", "何か質問はありますか", False, "Yes のあとの説明と合わない"), ("⑤", "日曜日に働けますか", True, "Sundays の話が続く")], cont=True),
     AP(U, "B 類題(16)", "朝早くても来られる理由", "ダイキ：Yes. I don't have any classes on Sundays. ( 16 ) It takes only ten minutes by bike.",
        "①　I live near the hotel.",
        [("次の文を見る", "「自転車でたった10分」→ 前に「**ホテルの近くに住んでいる**」があると自然。")],
        rows=[("①", "ホテルの近くに住んでいる", True, "10分で来られる"), ("⑥", "旅行を楽しんだ", False, "話に合わない")], cont=True),
     AP(U, "B 類題(17)", "初日の注意", "ヒルさん：Then you can start next Sunday. ( 17 ) And come at 6:30.　ダイキ：OK. I'll remember that.",
        "②　Please wear a white shirt.",
        [("流れ", "初日について店長が**注意**を2つ言っている：（白いシャツを着て）**And** 6時30分に来て → ダイキ「覚えておきます」。")],
        rows=[("②", "白いシャツを着てきて", True, "And で注意がもう1つ続く"), ("④", "何か質問はありますか", False, "I'll remember that. と合わない")], cont=True)]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
