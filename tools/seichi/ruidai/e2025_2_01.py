# -*- coding: utf-8 -*-
# 類題プリント 2025年度 第2回 英語 大問A（発音：下線部の発音が同じもの）
from etool import *

META = EMETA(2025, 2, "A", "発音（下線部の発音が同じもの）")
U = "発音"

QA1 = QA(1, "ea の3つの音（イー・エ・エイ）", "1語ずつ声に出す",
         "次の語の下線部 ea の音を〔イー・エ・エイ〕から選びなさい。",
         [("(1)", "gr<u>ea</u>t"), ("(2)", "m<u>ea</u>t"), ("(3)", "br<u>ea</u>d"), ("(4)", "st<u>ea</u>k")], space=8)
AA1 = AP(U, "A 型の確認①", "ea の3つの音", "great・meat・bread・steak の下線部", "(1) エイ　(2) イー　(3) エ　(4) エイ",
  [("1語ずつ声に出す", TABLE(["語", "読み方", "音"], [["gr<u>ea</u>t", "グ<b>レイ</b>ト", "エイ"], ["m<u>ea</u>t", "<b>ミー</b>ト", "イー"],
                                                     ["br<u>ea</u>d", "ブ<b>レ</b>ッド", "エ"], ["st<u>ea</u>k", "ス<b>テイ</b>ク", "エイ"]])),
   ("ea が「エイ」になる語は少ない → 覚える", ["**break・great・steak** の3つは「エイ」。それ以外の多くは イー か エ。"])],
  miss=[("great を「グリート」と読む", "great は「グレイト」")])

QA2 = QA(2, "i の音は「アイ」か「イ」か", "1語ずつ声に出す",
         "次の語の下線部 i の音を〔アイ・イ〕から選びなさい。",
         [("(1)", "n<u>i</u>ght"), ("(2)", "l<u>i</u>ve（動詞）"), ("(3)", "k<u>i</u>nd"), ("(4)", "v<u>i</u>sit")], space=8)
AA2 = AP(U, "A 型の確認②", "i の音は「アイ」か「イ」か", "night・live・kind・visit の下線部 i", "(1) アイ　(2) イ　(3) アイ　(4) イ",
  [("1語ずつ声に出す", TABLE(["語", "読み方", "音"], [["n<u>i</u>ght", "<b>ナイ</b>ト", "アイ"], ["l<u>i</u>ve", "<b>リ</b>ヴ", "イ"],
                                                     ["k<u>i</u>nd", "<b>カイ</b>ンド", "アイ"], ["v<u>i</u>sit", "<b>ヴィ</b>ズィット", "イ"]])),
   ("めやす", ["-igh（night・light・high）、-ind（kind・find）、i＋子音字1つ＋e（time・nice）→ **アイ**。"])],
  miss=[("kind を「キンド」と読む", "kind は「カインド」")])

LEAD = "次の各語の下線部と発音が同じものを、それぞれ①〜④から1つずつ選びなさい。"
QB1 = QB("発音（下線部の発音が同じもの）", LEAD,
         [("(1)", "st<u>ea</u>k" + CH("h<u>ea</u>d", "gr<u>ea</u>t", "t<u>ea</u>", "r<u>ea</u>dy", cols=4)),
          ("(2)", "h<u>i</u>gh" + CH("s<u>i</u>ster", "b<u>i</u>g", "f<u>i</u>sh", "f<u>i</u>nd", cols=4))], space=12)
B = [AP(U, "B 類題(1)", "steak の ea（エイ）と同じ音", "st<u>ea</u>k　① h<u>ea</u>d　② gr<u>ea</u>t　③ t<u>ea</u>　④ r<u>ea</u>dy", "②　gr<u>ea</u>t",
        [("問題の語を声に出す", "st<u>ea</u>k（ス<b>テイ</b>ク）の ea は **エイ**。ea が エイ になる語は break・great・steak。")],
        rows=[("①", "h<u>ea</u>d　ヘッド", False, "エ"), ("②", "gr<u>ea</u>t　グレイト", True, "エイ"), ("③", "t<u>ea</u>　ティー", False, "イー"), ("④", "r<u>ea</u>dy　レディ", False, "エ")]),
     AP(U, "B 類題(2)", "high の i（アイ）と同じ音", "h<u>i</u>gh　① s<u>i</u>ster　② b<u>i</u>g　③ f<u>i</u>sh　④ f<u>i</u>nd", "④　f<u>i</u>nd",
        [("問題の語を声に出す", "h<u>i</u>gh（<b>ハイ</b>）の i は **アイ**。")],
        rows=[("①", "s<u>i</u>ster　スィスター", False, "イ"), ("②", "b<u>i</u>g　ビッグ", False, "イ"), ("③", "f<u>i</u>sh　フィッシュ", False, "イ"), ("④", "f<u>i</u>nd　ファインド", True, "アイ（-ind）")], cont=True)]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
