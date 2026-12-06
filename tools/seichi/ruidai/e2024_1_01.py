# -*- coding: utf-8 -*-
# 類題プリント 2024年度 第1回 英語 大問A（発音：下線部の発音が同じもの）
from etool import *

META = EMETA(2024, 1, "A", "発音（下線部の発音が同じもの）")
U = "発音"

QA1 = QA(1, "oo の音は「ウー」か「ウ」か", "1語ずつ声に出す",
         "次の語の下線部 oo の音を〔ウー・ウ〕から選びなさい。",
         [("(1)", "m<u>oo</u>n"), ("(2)", "g<u>oo</u>d"), ("(3)", "sch<u>oo</u>l"), ("(4)", "f<u>oo</u>t")], space=8)
AA1 = AP(U, "A 型の確認①", "oo の音は「ウー」か「ウ」か", "moon・good・school・foot の下線部", "(1) ウー　(2) ウ　(3) ウー　(4) ウ",
  [("1語ずつ声に出す", TABLE(["語", "読み方", "音"], [["m<u>oo</u>n", "<b>ムー</b>ン", "ウー"], ["g<u>oo</u>d", "<b>グ</b>ッド", "ウ"],
                                                     ["sch<u>oo</u>l", "ス<b>クー</b>ル", "ウー"], ["f<u>oo</u>t", "<b>フ</b>ット", "ウ"]])),
   ("組で覚える", ["oo が **ウー**：food・moon・school・noon・room・pool　／　oo が **ウ**：book・look・good・cook・foot・wood"])],
  miss=[("book を「ブーク」と読む", "book・look・cook は短い「ウ」")])

QA2 = QA(2, "i の音は「アイ」か「イ」か（長い語）", "強く読む所を声に出す",
         "次の語の下線部 i の音を〔アイ・イ〕から選びなさい。",
         [("(1)", "l<u>i</u>brary"), ("(2)", "c<u>i</u>ty"), ("(3)", "<u>i</u>sland"), ("(4)", "m<u>i</u>nute（分）")], space=8)
AA2 = AP(U, "A 型の確認②", "i の音は「アイ」か「イ」か", "library・city・island・minute の下線部 i", "(1) アイ　(2) イ　(3) アイ　(4) イ",
  [("1語ずつ声に出す", TABLE(["語", "読み方", "音"], [["l<u>i</u>brary", "<b>ライ</b>ブラリ", "アイ"], ["c<u>i</u>ty", "<b>スィ</b>ティ", "イ"],
                                                     ["<u>i</u>sland", "<b>アイ</b>ランド", "アイ（s は読まない）"], ["m<u>i</u>nute", "<b>ミ</b>ニット", "イ"]]))],
  miss=[("island を「イスランド」と読む", "island は「アイランド」")])

LEAD = "次の各語の下線部と発音が同じものを、それぞれ①〜④から1つずつ選びなさい。"
QB1 = QB("発音（下線部の発音が同じもの）", LEAD,
         [("(1)", "p<u>oo</u>l" + CH("w<u>oo</u>d", "r<u>oo</u>m", "l<u>oo</u>k", "c<u>oo</u>k", cols=4)),
          ("(2)", "cl<u>i</u>mb" + CH("r<u>i</u>ver", "d<u>i</u>nner", "w<u>i</u>nter", "dr<u>i</u>ve", cols=4))], space=12)
B = [AP(U, "B 類題(1)", "pool の oo（ウー）と同じ音", "p<u>oo</u>l　① w<u>oo</u>d　② r<u>oo</u>m　③ l<u>oo</u>k　④ c<u>oo</u>k", "②　r<u>oo</u>m",
        [("問題の語を声に出す", "p<u>oo</u>l（<b>プー</b>ル）の oo は **ウー**。")],
        rows=[("①", "w<u>oo</u>d　ウッド", False, "ウ"), ("②", "r<u>oo</u>m　ルーム", True, "ウー"), ("③", "l<u>oo</u>k　ルック", False, "ウ"), ("④", "c<u>oo</u>k　クック", False, "ウ")]),
     AP(U, "B 類題(2)", "climb の i（アイ）と同じ音", "cl<u>i</u>mb　① r<u>i</u>ver　② d<u>i</u>nner　③ w<u>i</u>nter　④ dr<u>i</u>ve", "④　dr<u>i</u>ve",
        [("問題の語を声に出す", "cl<u>i</u>mb（ク<b>ライ</b>ム）の i は **アイ**（b は読まない）。")],
        rows=[("①", "r<u>i</u>ver　リヴァー", False, "イ"), ("②", "d<u>i</u>nner　ディナー", False, "イ"), ("③", "w<u>i</u>nter　ウィンター", False, "イ"), ("④", "dr<u>i</u>ve　ドライヴ", True, "アイ（i＋子音字1つ＋e）")],
        miss=[("climb を「クリム」と読む", "climb は「クライム」")], cont=True)]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
