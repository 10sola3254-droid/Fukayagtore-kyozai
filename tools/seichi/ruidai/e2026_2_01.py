# -*- coding: utf-8 -*-
# 類題プリント 2026年度 第2回 英語 大問A（発音：下線部の発音が同じもの）
from etool import *

META = EMETA(2026, 2, "A", "発音（下線部の発音が同じもの）")
U = "発音"

QA1 = QA(1, "a の音は「エイ」か「ア」か", "1語ずつ声に出す",
         "次の語の下線部 a の音は「エイ」と「ア」のどちらか。〔エイ〕か〔ア〕で答えなさい。",
         [("(1)", "g<u>a</u>me"), ("(2)", "c<u>a</u>t"), ("(3)", "w<u>a</u>ke"), ("(4)", "b<u>a</u>g")], space=10)
AA1 = AP(U, "A 型の確認①", "a の音は「エイ」か「ア」か", "game・cat・wake・bag の下線部 a", "(1) エイ　(2) ア　(3) エイ　(4) ア",
  [("1語ずつ小さく声に出す",
    TABLE(["語", "読み方", "a の音"], [["g<u>a</u>me", "<b>ゲイ</b>ム", "エイ"], ["c<u>a</u>t", "<b>キャ</b>ット", "ア"],
                                     ["w<u>a</u>ke", "<b>ウェイ</b>ク", "エイ"], ["b<u>a</u>g", "<b>バ</b>ッグ", "ア"]])),
   ("めやす", ["a ＋ 子音字1つ ＋ e（game・wake・space・make）→ **エイ**。a のあとに子音字で終わる（cat・bag・map）→ **ア**。"])],
  miss=[("cat を「カット」と考えて ア 以外にする", "「キャット」の ア（エとアの間の音）")])

QA2 = QA(2, "ea の音は「エ」か「イー」か", "1語ずつ声に出す",
         "次の語の下線部 ea の音は「エ」と「イー」のどちらか。",
         [("(1)", "br<u>ea</u>d"), ("(2)", "s<u>ea</u>"), ("(3)", "h<u>ea</u>vy"), ("(4)", "r<u>ea</u>d（現在形）")], space=10)
AA2 = AP(U, "A 型の確認②", "ea の音は「エ」か「イー」か", "bread・sea・heavy・read の下線部 ea", "(1) エ　(2) イー　(3) エ　(4) イー",
  [("1語ずつ声に出す",
    TABLE(["語", "読み方", "音"], [["br<u>ea</u>d", "ブ<b>レ</b>ッド", "エ"], ["s<u>ea</u>", "<b>スィー</b>", "イー"],
                                 ["h<u>ea</u>vy", "<b>ヘ</b>ヴィ", "エ"], ["r<u>ea</u>d", "<b>リー</b>ド", "イー"]])),
   ("覚えておく組", ["ea が **エ**：head・bread・heavy・health・ready・weather・breakfast",
                    "ea が **イー**：sea・eat・read・teach・speak・clean・dream",
                    "^^read の過去形は「レッド」（エ）。同じつづりでも音が変わる。^^"])],
  miss=[("ea はいつも「イー」と決める", "head・bread・health は「エ」")])

LEAD = "次の各語の下線部と発音が同じものを、それぞれ①〜④から1つずつ選びなさい。"
QB1 = QB("発音（下線部の発音が同じもの）", LEAD,
         [("(1)", "pl<u>a</u>ne" + CH("c<u>a</u>p", "s<u>a</u>le", "c<u>a</u>tch", "gl<u>a</u>d", cols=4)),
          ("(2)", "w<u>ea</u>ther" + CH("br<u>ea</u>kfast", "m<u>ea</u>t", "l<u>ea</u>ve", "t<u>ea</u>m", cols=4))], space=12)
B = [AP(U, "B 類題(1)", "plane の a と同じ音", "pl<u>a</u>ne　① c<u>a</u>p　② s<u>a</u>le　③ c<u>a</u>tch　④ gl<u>a</u>d", "②　s<u>a</u>le",
        [("問題の語を声に出す", "pl<u>a</u>ne（プ<b>レイ</b>ン）の a は **エイ**（a＋子音字1つ＋e）。")],
        rows=[("①", "c<u>a</u>p　<b>キャ</b>ップ", False, "ア"), ("②", "s<u>a</u>le　<b>セイ</b>ル", True, "エイ（a＋子音字1つ＋e）"),
              ("③", "c<u>a</u>tch　<b>キャ</b>ッチ", False, "ア"), ("④", "gl<u>a</u>d　グ<b>ラ</b>ッド", False, "ア")]),
     AP(U, "B 類題(2)", "weather の ea と同じ音", "w<u>ea</u>ther　① br<u>ea</u>kfast　② m<u>ea</u>t　③ l<u>ea</u>ve　④ t<u>ea</u>m", "①　br<u>ea</u>kfast",
        [("問題の語を声に出す", "w<u>ea</u>ther（<b>ウェ</b>ザー）の ea は **エ**。")],
        rows=[("①", "br<u>ea</u>kfast　<b>ブレ</b>ックファスト", True, "エ"), ("②", "m<u>ea</u>t　<b>ミー</b>ト", False, "イー"),
              ("③", "l<u>ea</u>ve　<b>リー</b>ヴ", False, "イー"), ("④", "t<u>ea</u>m　<b>ティー</b>ム", False, "イー")],
        miss=[("breakfast を break（ブレイク）と同じ音にする", "breakfast は「ブレックファスト」。エ の音")], cont=True)]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
