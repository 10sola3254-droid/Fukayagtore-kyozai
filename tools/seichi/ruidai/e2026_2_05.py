# -*- coding: utf-8 -*-
# 類題プリント 2026年度 第2回 英語 大問E（長文読解：お礼のメール）
from etool import *

META = EMETA(2026, 2, "E", "長文読解（お礼のメール）")
U = "長文読解"

QA1 = QA(1, "英語の質問は「疑問詞」と「主語・動詞」を見る", "質問の形で答えを探す",
         PSG("", ["Dear Emma,<br>Thank you for the birthday card. Last Sunday, my family and I went to the sea. "
                  "We swam and ate lunch on the beach. My little brother found a big shell.<br>Your friend, Aya"]),
         [("", "What did Aya's little brother do?"
               + CH("He swam in the sea.", "He made lunch.", "He found a big shell.", "He sent a card.", cols=2))], space=8)
AA1 = AP(U, "A 型の確認①", "英語の質問は「疑問詞」と「主語・動詞」を見る", "What did Aya's little brother do?", "③",
  [("質問を日本語にする", "What（何を）did Aya's little brother（アヤの弟は）do（した）? → **弟がしたこと**。"),
   ("主語（弟）が出てくる文を探す", "**My little brother** found a big shell.（弟は大きな貝がらを見つけた）"),
   ("ほかの選択肢", "① 泳いだのは We（家族みんな）。質問は「弟だけがしたこと」。② ④ 書いていない。")],
  miss=[("① を選ぶ", "質問の主語（弟）の文を探す")])

QA2 = QA(2, "メールの書き手と相手の関係を読む", "呼びかけ・お礼の言葉に印",
         PSG("", ["Dear Mr. and Mrs. Brown,<br>Thank you for letting me stay at your house for a week. "
                  "Your daughter Lucy took me to her school, and I made many friends there.<br>Best wishes, Kenta"]),
         [("", "Who is Lucy?" + CH("Kenta's teacher.", "Kenta's sister.", "Mr. and Mrs. Brown's daughter.", "Kenta's classmate in Japan.", cols=2))], space=8)
AA2 = AP(U, "A 型の確認②", "メールの書き手と相手の関係を読む", "Who is Lucy?", "③",
  [("呼びかけと持ち主の語に印", ["Dear **Mr. and Mrs. Brown**（相手）→ **Your** daughter Lucy（あなたたちの娘のルーシー）。",
                                "Your ＝ メールの相手（ブラウン夫妻）。"])],
  miss=[("Your を「ケンタの」と読む", "Your は読んでいる人（メールの相手）")])

PASS = PSG("", [
 "Dear Mr. and Mrs. Wilson,",
 "Hello. This is Riko. I came back to Japan last Tuesday. Thank you very much for everything during my stay in Melbourne.",
 "I had a great time with your family. Last weekend was the best. We went to the beach, and I took a surfing lesson for the first time. "
 "I fell into the water many times, but finally I stood on the board! I also enjoyed the barbecue on the beach. "
 "The sausages you cooked were delicious.",
 "I also enjoyed the art museum in the city very much because I love drawing pictures. I saw many beautiful paintings by Australian artists. "
 "I bought a small book about them, and I am reading it now.",
 "Please say hello to Lily. She was always kind to me, and she helped me with my English every day. "
 "She also taught me how to play the card game \"Go Fish.\" When she visits Japan next year, I want to take her to Kyoto.",
 "I'm sending you some pictures from our trip. I hope you like them. Thank you again (　) your kindness.",
 "Love,<br>Riko"],
 note="〔注〕stay 滞在／Melbourne メルボルン（オーストラリアの都市）／fall into 〜 〜に落ちる／say hello to 〜 〜によろしく伝える")
LEAD = "次の英文はリコがホームステイ先に送ったメールである。読んで、あとの問いに答えなさい。" + PASS
items = [
 RQ(U, "(1)", "先週末にしたこと", "What did Riko do last weekend?",
    ["She went to the mountains.", "She visited Kyoto.", "She took a surfing lesson.", "She cooked sausages."], 3,
    "第2段落：**Last weekend** was the best. We went to the beach, and I **took a surfing lesson** for the first time.",
    [("山に行った", "行ったのは beach（海辺）"), ("京都を訪れた", "来年リリーを連れて行きたい場所"), ("サーフィンのレッスンを受けた", "○"), ("ソーセージを焼いた", "焼いたのは you（ウィルソンさん）")], cols=2),
 RQ(U, "(2)", "美術館を楽しんだ理由", "Why did Riko enjoy the art museum?",
    ["Because she loves drawing pictures.", "Because she wanted to buy a book.", "Because Lily is an artist.", "Because it was near the beach."], 1,
    "第3段落：I also enjoyed the art museum … **because I love drawing pictures**.",
    [("絵をかくのが大好きだから", "because のあとと同じ"), ("本を買いたかったから", "本は買ったが理由ではない"), ("リリーが画家だから", "書いていない"), ("海辺の近くだから", "書いていない")]),
 RQ(U, "(3)", "Lily はだれ？", "Who is Lily likely to be?",
    ["Riko's English teacher in Japan.", "Riko's friend from Kyoto.", "Mr. and Mrs. Wilson's child.", "An artist at the museum."], 3,
    "Please say hello to Lily.（リリーによろしく）＋ helped me with my English **every day** → 毎日いっしょにいたホームステイ先の家族（ウィルソン夫妻の子ども）。",
    [("日本の英語の先生", "リリーはオーストラリアにいる"), ("京都の友だち", "来年日本に来る人"), ("ウィルソン夫妻の子ども", "○"), ("美術館の画家", "書いていない")]),
 RQ(U, "(4)", "Thank you for 〜", "（　）に入る最も適切な語を選びなさい。Thank you again (　) your kindness.", ["to", "for", "with", "at"], 2,
    "**Thank you for 〜**（〜をありがとう）。第1段落にも Thank you very much **for** everything がある。",
    [("", "Thank you to 〜 の形は使わない"), ("〜について", "○ Thank you for 〜"), ("", "形が合わない"), ("", "形が合わない")], cols=4),
 RQ(U, "(5)", "本文と一致するもの", "本文の内容と一致しているものを選びなさい。",
    ["Riko came back to Japan last Sunday.", "Riko could not stand on the surfboard.",
     "Lily taught Riko how to play a card game.", "Riko is going to visit Melbourne again next year."], 3,
    "第4段落：She also **taught me how to play the card game** \"Go Fish.\"",
    [("先週の日曜日に帰国した", "last **Tuesday**"), ("ボードに立てなかった", "finally I **stood** on the board"),
     ("リリーがカードゲームのやり方を教えた", "○"), ("来年メルボルンをまた訪れる", "来年日本に来るのはリリー")]),
]
JP = ["ウィルソンご夫妻へ", "こんにちは。リコです。この前の火曜日に日本に帰りました。メルボルンでの滞在中は、いろいろと本当にありがとうございました。",
      "ご家族と最高の時間を過ごしました。先週末がいちばんでした。海辺に行き、私は初めてサーフィンのレッスンを受けました。何度も水に落ちましたが、最後にはボードの上に立てました！海辺のバーベキューも楽しかったです。あなたが焼いてくれたソーセージはとてもおいしかったです。",
      "私は絵をかくのが大好きなので、市内の美術館もとても楽しかったです。オーストラリアの画家の美しい絵をたくさん見ました。その画家たちについての小さな本を買って、今読んでいます。",
      "リリーによろしく伝えてください。彼女はいつも私にやさしく、毎日英語を手伝ってくれました。「ゴー・フィッシュ」というカードゲームのやり方も教えてくれました。来年彼女が日本に来たら、京都に連れて行きたいです。",
      "旅行の写真を何枚か送ります。気に入ってくれるとうれしいです。親切にしていただき、もう一度ありがとうございました。", "リコより"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（お礼のメール）", LEAD, items, JP, None)
