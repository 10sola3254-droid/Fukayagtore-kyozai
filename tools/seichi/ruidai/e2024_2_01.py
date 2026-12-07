# -*- coding: utf-8 -*-
# 類題プリント 2024年度 第2回 英語 大問A（文の中で強く読む語）
from etool import *

META = EMETA(2024, 2, "A", "強く読む語（文の中の強勢）")
U = "文の強勢"

QA1 = QA(1, "答えの中心（質問にこたえる語）を強く読む", "質問の疑問詞に注目",
         "B の文で、いちばん強く読む語を〔　〕から選びなさい。",
         [("(1)", "A: Where did you go yesterday?<br>B: I went to the library.　〔I・went・library〕"),
          ("(2)", "A: Who made this cake?<br>B: My sister made it.　〔sister・made・it〕")], space=8)
AA1 = AP(U, "A 型の確認①", "答えの中心を強く読む", "(1) Where …?　(2) Who …?", "(1) library　(2) sister",
  [("疑問詞がたずねていること", TABLE(["", "質問", "答えの中心"], [["(1)", "**Where**（どこ）", "**library**（図書館）"], ["(2)", "**Who**（だれ）", "**sister**（姉・妹）"]])),
   ("型", "相手が知りたい「新しい情報」をいちばん強く読む。I・it・the などはふつう弱く読む。")],
  miss=[("(2) で made を選ぶ", "made は質問にもある語（もう知っている情報）")])

QA2 = QA(2, "くらべる語・言い直す語を強く読む", "前の文とちがう所",
         "B の文で、いちばん強く読む語を〔　〕から選びなさい。",
         [("(1)", "A: Do you like dogs?<br>B: No, I like cats.　〔No・like・cats〕"),
          ("(2)", "A: I'm going to have pizza. What are you going to have?<br>B: I'm going to have pasta. What are YOU…? → What are (　) going to have?　〔What・you・have〕")], space=8)
AA2 = AP(U, "A 型の確認②", "くらべる語を強く読む", "(1) dogs ではなく cats　(2) 相手と自分をくらべる", "(1) cats　(2) you",
  [("前の文とちがう所", ["(1) A は dogs、B は **cats** → ちがう所（くらべる語）を強く読む。",
                         "(2) 「私はピザ。**あなたは**何を食べる？」→ 自分と相手をくらべるので **you** を強く読む。"])],
  miss=[("いつも名詞を強く読むと決める", "くらべる語なら you や I も強く読む")])

LEAD = "次の対話で、B の下線部の文の中で最も強く読む語を、それぞれ①〜④から1つずつ選びなさい。"
QB1 = QB("強く読む語（文の中の強勢）", LEAD,
         [("(1)", "A: How did you come to school today?<br>B: <u>I came by bus because it was raining.</u>" + CH("I", "came", "bus", "raining", cols=4)),
          ("(2)", "A: I'm going to visit Kyoto this summer. Where are you going to go?<br>B: <u>I'm going to go to Okinawa.</u> Where are you going to stay in Kyoto?"
                  + CH("I'm", "going", "go", "Okinawa", cols=4))], space=10)
B = [AP(U, "B 類題(1)", "答えの中心を強く読む", "A: How did you come to school today?　B: I came by bus because it was raining.", "③　bus",
        [("質問がたずねていること", "**How**（どうやって）来たか → 答えの中心は **bus**（バスで）。")],
        rows=[("①", "I", False, "わかっている語（弱く読む）"), ("②", "came", False, "質問の come と同じ"), ("③", "bus", True, "How の答え"), ("④", "raining", False, "理由をつけたしただけ")]),
     AP(U, "B 類題(2)", "くらべる語を強く読む", "A: I'm going to visit Kyoto … Where are you going to go?　B: I'm going to go to Okinawa.", "④　Okinawa",
        [("質問とくらべる", "**Where**（どこへ）→ 答えの中心は **Okinawa**。A の Kyoto とくらべる語でもある。")],
        rows=[("①", "I'm", False, "答えの中心ではない"), ("②", "going", False, "質問にある語"), ("③", "go", False, "質問にある語"), ("④", "Okinawa", True, "Where の答え・Kyoto とくらべる")],
        miss=[("going to の going を強く読む", "be going to はふつう弱く読む")], cont=True)]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
