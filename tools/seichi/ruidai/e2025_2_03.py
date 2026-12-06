# -*- coding: utf-8 -*-
# 類題プリント 2025年度 第2回 英語 大問C（会話文：適文選択）
from etool import *

META = EMETA(2025, 2, "C", "会話文（適文選択）")
U = "会話文"

QA1 = QA(1, "Have you 〜? と「まだ・もう」", "現在完了の返事",
         "（　）に入る文を〔　〕から選びなさい。",
         [("(1)", "A: Have you seen the new movie?<br>B: No, (　) I want to see it soon.<br>〔ア I haven't seen it yet.　イ I saw it last week.〕"),
          ("(2)", "A: (　)<br>B: Yes, I've already finished it.<br>〔ア Have you finished your homework?　イ What did you do?〕")], space=10)
AA1 = AP(U, "A 型の確認①", "Have you 〜? と「まだ・もう」", "(1) No, (　) I want to see it soon.　(2) Yes, I've already finished it.", "(1) ア　(2) ア",
  [("現在完了の質問と返事", TABLE(["質問", "返事"], [["Have you 〜 yet?（もう〜した？）", "Yes, I have. / Yes, I've already 〜.（もう〜した）"],
                                                  ["", "No, I haven't. / No, not yet.（まだ）"]])),
   ("前後の内容", "(1) 後ろ「早く見たい」→ まだ見ていない。(2) 返事が「もう終えた」→ Have you finished 〜?")],
  miss=[("(1) で I saw it last week. を選ぶ", "No と答えたあと「先週見た」は合わない")])

QA2 = QA(2, "さそう・予定を決める言い方", "Shall we 〜?・How about 〜?",
         "次の言葉への返事として合うものを〔　〕から選びなさい。",
         [("(1)", "Why don't we go to the zoo together?　〔ア Sounds good.　イ You're welcome.〕"),
          ("(2)", "How about meeting at the station at ten?　〔ア That works for me.　イ It's ten o'clock.〕")], space=8)
AA2 = AP(U, "A 型の確認②", "さそう・予定を決める言い方", "Why don't we 〜? / How about 〜?", "(1) ア　(2) ア",
  [("さそう言い方と返事", TABLE(["さそう", "OKの返事", "ことわる返事"],
                              [["Why don't we 〜? / Shall we 〜? / Let's 〜.", "Sounds good. / Sure. / I'd love to.", "Sorry, I can't. I'm busy."],
                               ["How about 〜?（〜はどう？）", "That works for me.（それで大丈夫）", "How about 〜 instead?"]]))],
  miss=[("(2) で時刻を答える", "How about 〜? は「〜はどう？」という提案")])

CSEL = ["I'll bring them to school tomorrow.", "what happened to your bike?", "thanks for your help.", "let's meet at the gate at one.",
        "did you see any animals?", "I haven't been there yet.", "I'm busy on Sunday.", "we could go there together this weekend."]
TALK = [("Mika", "Hi, Tom. How was your summer vacation?"),
        ("Tom", "It was great. I went camping in the mountains with my family. We saw a lot of stars at night."),
        ("Mika", "Wow, that sounds wonderful. And ( 13 )"),
        ("Tom", "Yes, we saw some deer near our tent! I took lots of pictures of them. ( 14 )"),
        ("Mika", "Thanks. I'd love to see them. By the way, do you know the new park near the station?"),
        ("Tom", "Yes, I've heard about it. But ( 15 ) Have you?"),
        ("Mika", "Yes, I went there last Sunday. It has a big pond and a nice café."),
        ("Tom", "That sounds great. Maybe ( 16 )"),
        ("Mika", "Sure. How about Saturday afternoon?"),
        ("Tom", "OK. Then ( 17 )"),
        ("Mika", "Great. See you then.")]
LEAD = ("次の会話文を読んで、( 13 )〜( 17 )に入る最も適切なものを、下の①〜⑧から1つずつ選びなさい。"
        + PSG("", TALK, note="〔注〕deer シカ／pond 池", talk=True) + CH(*CSEL, cols=1))
QB1 = QB("会話文（適文選択）", LEAD, [("", "( 13 )［　　］　( 14 )［　　］　( 15 )［　　］　( 16 )［　　］　( 17 )［　　］")], space=6)

JP = ["ミカ：こんにちは、トム。夏休みはどうだった？", "トム：最高だったよ。家族と山へキャンプに行ったんだ。夜はたくさん星が見えたよ。",
      "ミカ：わあ、すてきね。それで、（13）", "トム：うん、テントの近くでシカを何頭か見たよ！シカの写真をたくさん撮ったんだ。（14）",
      "ミカ：ありがとう。ぜひ見たいな。ところで、駅の近くの新しい公園を知ってる？", "トム：うん、聞いたことはあるよ。でも（15）君は行った？",
      "ミカ：うん、この前の日曜日に行ったの。大きな池とすてきなカフェがあるのよ。", "トム：いいね。もしかしたら（16）",
      "ミカ：いいわよ。土曜日の午後はどう？", "トム：わかった。じゃあ（17）", "ミカ：いいわね。じゃあそのときに。"]
SEL_JP = ("①明日学校に持ってくるね　②あなたの自転車に何があったの？　③手伝ってくれてありがとう　④1時に門で会おう　"
          "⑤何か動物を見た？　⑥ぼくはまだそこに行ったことがない　⑦日曜日はいそがしい　⑧今週末いっしょにそこへ行けるね")
B = [PG(U, "B 類題", "会話の訳と選択肢の意味", "夏休みと新しい公園の話（ミカとトム）", "(13) ⑤　(14) ①　(15) ⑥　(16) ⑧　(17) ④",
        blocks=[ST("会話の訳", JT(JP)), ST("選択肢の意味", P(SEL_JP))]),
     AP(U, "B 類題(13)", "動物について聞く", "ミカ：And ( 13 )　トム：Yes, we saw some deer near our tent!", "⑤　did you see any animals?",
        [("次の返事を見る", "**Yes**, we saw some deer（はい、シカを見た）→ 質問は「何か**動物を見た**？」")],
        rows=[("②", "自転車に何があったの？", False, "Yes で答えられない"), ("⑤", "何か動物を見た？", True, "Yes, we saw some deer")]),
     AP(U, "B 類題(14)", "写真を見せる約束", "トム：I took lots of pictures of them. ( 14 )　ミカ：Thanks. I'd love to see them.", "①　I'll bring them to school tomorrow.",
        [("次の返事を見る", "ミカ「ありがとう。ぜひ**見たい**」→ トムは写真を見せる約束をした。them ＝ the pictures。")],
        rows=[("①", "明日学校に持ってくるね", True, "見たい・ありがとう と合う"), ("③", "手伝ってくれてありがとう", False, "手伝ってもらっていない")], cont=True),
     AP(U, "B 類題(15)", "まだ行っていない", "トム：Yes, I've heard about it. But ( 15 ) Have you?　ミカ：Yes, I went there last Sunday.", "⑥　I haven't been there yet.",
        [("前後を読む", "But（でも）→ 聞いたことはある **けれど** 行ったことはない。そのあと Have you (been there)?（君は行ったことある？）とたずねている。")],
        rows=[("⑥", "まだ行ったことがない", True, "But と Have you? の両方に合う"), ("⑦", "日曜日はいそがしい", False, "Have you? とつながらない")], cont=True),
     AP(U, "B 類題(16)", "いっしょに行こうとさそう", "トム：Maybe ( 16 )　ミカ：Sure. How about Saturday afternoon?", "⑧　we could go there together this weekend.",
        [("次の返事を見る", "ミカ「いいわよ。**土曜日の午後はどう？**」→ トムは「今週末いっしょに行けるね」とさそった。")],
        rows=[("④", "1時に門で会おう", False, "まだ日にちが決まっていない"), ("⑧", "今週末いっしょに行ける", True, "Sure と日にちの提案が続く")], cont=True),
     AP(U, "B 類題(17)", "会う時間と場所を決める", "ミカ：How about Saturday afternoon?　トム：OK. Then ( 17 )　ミカ：Great. See you then.", "④　let's meet at the gate at one.",
        [("流れ", "「土曜日の午後は？」「OK。じゃあ**1時に門で会おう**」「いいわね。じゃあそのときに」。")],
        rows=[("④", "1時に門で会おう", True, "午後・See you then と合う"), ("⑦", "日曜日はいそがしい", False, "土曜日の話。OK と合わない")], cont=True)]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
