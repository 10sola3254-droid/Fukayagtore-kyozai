# -*- coding: utf-8 -*-
# 類題プリント 2023年度 第2回 英語 大問A（アクセントの位置が他と異なる語）
from etool import *

META = EMETA(2023, 2, "A", "アクセント（強く読む位置が他と異なる語）")
U = "アクセント"

QA1 = QA(1, "2つに分けた語：前か後ろか", "声に出して強い方に印",
         "次の語で、いちばん強く読む部分を〔前・後ろ〕から選びなさい。",
         [("(1)", "be-gin"), ("(2)", "pic-ture"), ("(3)", "ho-tel"), ("(4)", "chil-dren")], space=8)
AA1 = AP(U, "A 型の確認①", "2つに分けた語：前か後ろか", "begin・picture・hotel・children", "(1) 後ろ　(2) 前　(3) 後ろ　(4) 前",
  [("1語ずつ声に出す", TABLE(["語", "読み方（太字が強い所）", "強い所"], [["be-gin", "ビ<b>ギン</b>", "後ろ"], ["pic-ture", "<b>ピク</b>チャー", "前"],
                                                                 ["ho-tel", "ホウ<b>テル</b>", "後ろ"], ["chil-dren", "<b>チル</b>ドレン", "前"]])),
   ("おぼえ方", "2つに分ける語は**前が強い**ことが多い。後ろが強い語（begin・hotel・guitar・allow・forget・mistake・July）を**組で覚える**。")],
  miss=[("hotel を「ホ」で強く読む", "日本語の「ホテル」とちがい、英語は ho-**tel**")])

QA2 = QA(2, "3つに分けた語：何番目か", "カタカナ語に注意",
         "次の語で、いちばん強く読む部分は何番目か答えなさい。",
         [("(1)", "ba-nan-a"), ("(2)", "in-ter-net"), ("(3)", "Jap-a-nese"), ("(4)", "va-ca-tion")], space=8)
AA2 = AP(U, "A 型の確認②", "3つに分けた語：何番目か", "banana・internet・Japanese・vacation", "(1) 2番目　(2) 1番目　(3) 3番目　(4) 2番目",
  [("1語ずつ声に出す", TABLE(["語", "読み方（太字が強い所）", "番目"], [["ba-nan-a", "バ<b>ナ</b>ナ", "2"], ["in-ter-net", "<b>イン</b>ターネット", "1"],
                                                               ["Jap-a-nese", "ジャパ<b>ニーズ</b>", "3"], ["va-ca-tion", "ヴェイ<b>ケイ</b>ション", "2"]])),
   ("型", "**-tion・-sion** の語はそのすぐ前が強い（va-**ca**-tion）。**-ese・-eer・-ee** の語はそこが強い（Japa**nese**・volun**teer**）。")],
  miss=[("banana を「バ」で強く読む", "英語は ba-**nan**-a")])

LEAD = "次の①〜④の中から、最も強く発音する部分が<b>他と異なるもの</b>を、それぞれ1つずつ選びなさい。"
QB1 = QB("アクセント（強く読む位置が他と異なる語）", LEAD,
         [("(1)", CH("for-get", "mis-take", "sis-ter", "be-cause", cols=4)),
          ("(2)", CH("ex-am-ple", "Can-a-da", "pi-an-o", "com-put-er", cols=4))], space=12)
B = [AP(U, "B 類題(1)", "1つだけ前を強く読む", "① for-get　② mis-take　③ sis-ter　④ be-cause", "③　sis-ter",
        [("1語ずつ強い所に印", "4つとも声に出して、強い所が**前か後ろか**を書く。"), ("1つだけちがうもの", "後ろが3つ、前が1つ → 前の sister が答え。")],
        rows=[("①", "フォ<b>ゲット</b>　forget", False, "後ろ"), ("②", "ミス<b>テイク</b>　mistake", False, "後ろ"),
              ("③", "<b>スィ</b>スター　sister", True, "前（ちがう）"), ("④", "ビ<b>コーズ</b>　because", False, "後ろ")]),
     AP(U, "B 類題(2)", "1つだけ1番目を強く読む", "① ex-am-ple　② Can-a-da　③ pi-an-o　④ com-put-er", "②　Can-a-da",
        [("1語ずつ強い所に印", "3つに分けた語は**何番目か**を書く。"), ("カタカナ語に注意", "ピアノ・カナダは日本語とちがう所を強く読む。")],
        rows=[("①", "イグ<b>ザン</b>プル　example", False, "2番目"), ("②", "<b>キャ</b>ナダ　Canada", True, "1番目（ちがう）"),
              ("③", "ピ<b>ア</b>ノウ　piano", False, "2番目"), ("④", "コン<b>ピュー</b>ター　computer", False, "2番目")],
        miss=[("Canada を「カ<b>ナ</b>ダ」と読む", "英語は **Can**-a-da。1番目が強い")], cont=True)]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
