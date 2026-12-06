# -*- coding: utf-8 -*-
# 類題プリント 2025年度 第1回 英語 大問A（発音：下線部の発音が同じもの）
from etool import *

META = EMETA(2025, 1, "A", "発音（下線部の発音が同じもの）")
U = "発音"

QA1 = QA(1, "読まない文字（黙字）", "声に出して音があるか",
         "次の語の下線部の文字を読むか、読まないか。〔読む・読まない〕で答えなさい。",
         [("(1)", "lis<u>t</u>en"), ("(2)", "<u>k</u>now"), ("(3)", "si<u>t</u>"), ("(4)", "hal<u>f</u>"), ("(5)", "<u>w</u>rite")], space=8)
AA1 = AP(U, "A 型の確認①", "読まない文字（黙字）", "listen・know・sit・half・write の下線部", "(1) 読まない　(2) 読まない　(3) 読む　(4) 読む　(5) 読まない",
  [("1語ずつ声に出す",
    TABLE(["語", "読み方", "下線部"], [["lis<u>t</u>en", "リスン", "読まない"], ["<u>k</u>now", "ノウ", "読まない"], ["si<u>t</u>", "スィット", "読む"],
                                     ["hal<u>f</u>", "ハーフ", "読む（l を読まない）"], ["<u>w</u>rite", "ライト", "読まない"]])),
   ("よく出る「読まない文字」", ["t：lis**t**en・Chris**t**mas・of**t**en・cas**t**le　k：**k**now・**k**nife　w：**w**rite・**w**rong　l：ha**l**f・wa**l**k・ta**l**k　b：clim**b**・com**b**"])],
  miss=[("つづりどおりに全部読む", "英語には読まない文字がある。つづりではなく音で考える")])

QA2 = QA(2, "ea・ou の音を聞き分ける", "1語ずつ声に出す",
         "次の語の下線部の音を〔　〕から選びなさい。",
         [("(1)", "sw<u>ea</u>ter　〔エ・イー〕"), ("(2)", "pl<u>ea</u>se　〔エ・イー〕"), ("(3)", "h<u>ou</u>se　〔アウ・ア〕"), ("(4)", "c<u>ou</u>ntry　〔アウ・ア〕")], space=8)
AA2 = AP(U, "A 型の確認②", "ea・ou の音を聞き分ける", "sweater・please・house・country", "(1) エ　(2) イー　(3) アウ　(4) ア",
  [("1語ずつ声に出す", TABLE(["語", "読み方", "音"], [["sw<u>ea</u>ter", "ス<b>ウェ</b>ター", "エ"], ["pl<u>ea</u>se", "プ<b>リー</b>ズ", "イー"],
                                                    ["h<u>ou</u>se", "<b>ハウ</b>ス", "アウ"], ["c<u>ou</u>ntry", "<b>カ</b>ントリ", "ア"]])),
   ("組で覚える", ["ou が **ア**：country・young・touch・double　／　ou が **アウ**：house・mouth・sound・cloud"])],
  miss=[("country を「カウントリ」と読む", "country は「カントリ」")])

LEAD = "次の各語の下線部と発音が同じものを、それぞれ①〜④から1つずつ選びなさい。"
QB1 = QB("発音（下線部の発音が同じもの）", LEAD,
         [("(1)", "of<u>t</u>en" + CH("<u>t</u>ell", "lit<u>t</u>le", "cas<u>t</u>le", "a<u>t</u>", cols=4)),
          ("(2)", "h<u>ea</u>d" + CH("s<u>ea</u>t", "b<u>ea</u>ch", "p<u>ea</u>ce", "h<u>ea</u>vy", cols=4))], space=12)
B = [AP(U, "B 類題(1)", "often の t（読まない）と同じ", "of<u>t</u>en　① <u>t</u>ell　② lit<u>t</u>le　③ cas<u>t</u>le　④ a<u>t</u>", "③　cas<u>t</u>le",
        [("問題の語を声に出す", "of<u>t</u>en（<b>オー</b>フン）の t は**読まない**。同じように t を読まない語を選ぶ。")],
        rows=[("①", "<u>t</u>ell　テル", False, "t を読む"), ("②", "lit<u>t</u>le　リトル", False, "t を読む"),
              ("③", "cas<u>t</u>le　キャスル", True, "t を読まない"), ("④", "a<u>t</u>　アット", False, "t を読む")],
        miss=[("often を「オフトゥン」と読む", "ふつうは t を読まない「オーフン」で覚える")]),
     AP(U, "B 類題(2)", "head の ea と同じ音", "h<u>ea</u>d　① s<u>ea</u>t　② b<u>ea</u>ch　③ p<u>ea</u>ce　④ h<u>ea</u>vy", "④　h<u>ea</u>vy",
        [("問題の語を声に出す", "h<u>ea</u>d（<b>ヘ</b>ッド）の ea は **エ**。")],
        rows=[("①", "s<u>ea</u>t　スィート", False, "イー"), ("②", "b<u>ea</u>ch　ビーチ", False, "イー"),
              ("③", "p<u>ea</u>ce　ピース", False, "イー"), ("④", "h<u>ea</u>vy　ヘヴィ", True, "エ")], cont=True)]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
