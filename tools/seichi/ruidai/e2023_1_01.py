# -*- coding: utf-8 -*-
# 類題プリント 2023年度 第1回 英語 大問A（いちばん強く読む所の母音が異なる語）
from etool import *

META = EMETA(2023, 1, "A", "発音（いちばん強く読む母音が異なる語）")
U = "発音"

QA1 = QA(1, "まず「いちばん強く読む所」を見つける", "声に出して強い所に印",
         "次の語で、いちばん強く読む所の母音字に○をつけなさい。",
         [("(1)", "understand"), ("(2)", "computer"), ("(3)", "afternoon"), ("(4)", "breakfast")], space=8)
AA1 = AP(U, "A 型の確認①", "いちばん強く読む所を見つける", "understand・computer・afternoon・breakfast", "(1) st<u>a</u>nd の a　(2) p<u>u</u> の u　(3) n<u>oo</u>n の oo　(4) br<u>ea</u>k の ea",
  [("1語ずつ声に出す", TABLE(["語", "読み方（太字が強い所）"], [["understand", "アンダ<b>スタ</b>ンド"], ["computer", "コン<b>ピュー</b>ター"],
                                                          ["afternoon", "アフター<b>ヌー</b>ン"], ["breakfast", "<b>ブレッ</b>クファスト"]])),
   ("型", "強い所の母音だけをくらべる。ほかの所の音は答えに関係ない。")],
  miss=[("understand の強い所を un にする", "under ＋ stand。強いのは後ろの stand")])

QA2 = QA(2, "同じ文字でも音がちがう（a・i）", "「ア／エイ」「イ／アイ」に分ける",
         "次の語の、強く読む所の母音を〔　〕から選びなさい。",
         [("(1)", "c<u>a</u>t　〔ア・エイ〕"), ("(2)", "n<u>a</u>me　〔ア・エイ〕"), ("(3)", "s<u>i</u>ster　〔イ・アイ〕"), ("(4)", "n<u>i</u>ce　〔イ・アイ〕")], space=8)
AA2 = AP(U, "A 型の確認②", "同じ文字でも音がちがう", "cat・name・sister・nice", "(1) ア　(2) エイ　(3) イ　(4) アイ",
  [("音の組", TABLE(["文字", "短い音", "長い音（名前の読み）"], [["a", "**ア**（cat・apple・happy）", "**エイ**（name・table・favorite）"],
                                                        ["i", "**イ**（sister・city・village）", "**アイ**（nice・library・silent）"]])),
   ("見分けのヒント", "a・i ＋ 子音字1つ ＋ e（name・nice）は長い音になることが多い。")],
  miss=[("table を「タブル」と読む", "table は「テイブル」でエイ")])

LEAD = "次の左側の語の下線部と、最も強く発音する部分の母音が<b>異なる</b>語を、それぞれ①〜④から1つずつ選びなさい。"
QB1 = QB("発音（いちばん強く読む母音が異なる語）", LEAD,
         [("(1)", "h<u>a</u>ppy" + CH("apple", "travel", "table", "practice", cols=4)),
          ("(2)", "l<u>i</u>ttle" + CH("library", "listen", "kitchen", "English", cols=4))], space=12)
H = ("", "読み方（太字が強い所）", "", "音")
B = [AP(U, "B 類題(1)", "happy の a（ア）とちがう", "h<u>a</u>ppy　① apple　② travel　③ table　④ practice", "③　table",
        [("左の語を声に出す", "h<u>a</u>ppy（<b>ハ</b>ッピー）の強い母音は **ア**。"), ("「異なる」ものを選ぶ", "同じ「ア」の3つではなく、1つだけちがう音の語が答え。")],
        rows=[("①", "<b>ア</b>ップル　apple", False, "ア"), ("②", "ト<b>ラ</b>ヴェル　travel", False, "ア"),
              ("③", "<b>テイ</b>ブル　table", True, "エイ（ちがう）"), ("④", "プ<b>ラ</b>クティス　practice", False, "ア")],
        miss=[("「同じ」ものを選んでしまう", "問題文の「異なる」に線を引いてから解く")]),
     AP(U, "B 類題(2)", "little の i（イ）とちがう", "l<u>i</u>ttle　① library　② listen　③ kitchen　④ English", "①　library",
        [("左の語を声に出す", "l<u>i</u>ttle（<b>リ</b>トル）の強い母音は **イ**。")],
        rows=[("①", "<b>ライ</b>ブラリ　library", True, "アイ（ちがう）"), ("②", "<b>リ</b>スン　listen", False, "イ（t は読まない）"),
              ("③", "<b>キ</b>ッチン　kitchen", False, "イ"), ("④", "<b>イ</b>ングリッシュ　English", False, "イ（E と書くが音はイ）")],
        miss=[("English の E を「エ」と考える", "English は「イングリッシュ」。強い母音はイ")], cont=True)]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
