# -*- coding: utf-8 -*-
# 類題プリント 2024年度 第1回 英語 大問E（並べかえ：4番目の語）
from etool import *

META = EMETA(2024, 1, "E", "並べかえ（4番目の語）")
U = "並べかえ"

QA1 = QA(1, "文の中の疑問詞（間接疑問）", "疑問詞 ＋ 主語 ＋ 動詞",
         "日本文に合うように（　）内の語を並べかえなさい。",
         [("(1)", "私は彼がだれか知りません。<br>I don't know (he / who / is)."),
          ("(2)", "あなたは何色がいちばん好きですか。<br>(color / like / you / what / do) best?")], space=14)
AA1 = AP(U, "A 型の確認①", "文の中の疑問詞・What ＋ 名詞", "(1) 彼がだれか　(2) 何色がいちばん好き", "(1) who he is　(2) What color do you like",
  [("型", TABLE(["", "型"], [["(1) 文の中", "疑問詞 ＋ **主語 ＋ 動詞**（who he is）"], ["(2) ふつうの疑問文", "**What ＋ 名詞** ＋ do ＋ 主語 ＋ 動詞"]])),
   ("並べた順", [order(["who", "he", "is"]), order(["What", "color", "do", "you", "like"])])],
  miss=[("(1) を who is he にする", "文の中に入ると 主語 → 動詞 の順")])

QA2 = QA(2, "受け身 ＋ to 〜／keep ＋ もの ＋ 形容詞", "動詞のあとの形",
         "日本文に合うように（　）内の語を並べかえなさい。",
         [("(1)", "この部屋は会議に使われる。<br>This room (used / for / is) meetings."),
          ("(2)", "部屋をきれいにしておきなさい。<br>(clean / room / your / keep).")], space=14)
AA2 = AP(U, "A 型の確認②", "受け身・keep ＋ もの ＋ 形容詞", "(1) 会議に使われる　(2) 部屋をきれいにしておく", "(1) is used for　(2) Keep your room clean",
  [("型", TABLE(["形", "意味"], [["be used for 〜", "〜に（〜のために）使われる"], ["keep ＋ もの ＋ 形容詞", "ものを〜（の状態）にしておく"]])),
   ("並べた順", [order(["is", "used", "for"]), order(["Keep", "your", "room", "clean"])])],
  miss=[("(2) を Keep clean your room にする", "keep ＋ もの ＋ 形容詞 の順")])

LEAD = ("次の日本文の意味を表すように（　）内の語を並べかえたとき、（　）内で<b>4番目</b>に来る語を選び、番号で答えなさい。"
        "ただし、文頭に来る語も小文字で示してある。")
QS = [("(1)", "私は彼がかばんに何を入れたのか分かりませんでした。<br>I (　) in his bag.<br>〔① know　② put　③ didn't　④ he　⑤ what〕"),
      ("(2)", "あなたはどんな種類の音楽がいちばん好きですか。<br>What (　) like best?<br>〔① you　② do　③ music　④ of　⑤ kind〕"),
      ("(4)", "寝るときは窓を閉めたままにしておいてくれませんか。<br>Will you (　) go to bed?<br>〔① the window　② when　③ keep　④ closed　⑤ you〕"),
      ("(5)", "私が読みたかった雑誌は図書館にありませんでした。<br>(　) was not in the library.<br>〔① read　② I　③ wanted　④ to　⑤ the magazine〕")]
QS.insert(2, ("(3)", "この紙はおもちゃを作るのに使われます。<br>This (　) toys.<br>〔① making　② for　③ is　④ used　⑤ paper〕"))
QB1 = QB("並べかえ（4番目の語）", LEAD, QS, space=12)

def DA(no, title, jp, w, a, steps, miss, cont=True):
    return AP(U, f"B 類題{no}", title, jp, a, steps + [("並べた順（4番目が答え）", order(w))], miss=miss, cont=cont)

B = [DA("(1)", "文の中の疑問詞：what ＋ 主語 ＋ 動詞", "私は彼がかばんに何を入れたのか分かりませんでした。I (　) in his bag.",
        ["③ didn't", "① know", "⑤ what", "④ he", "② put"], "④　he",
        [("骨組み", "I **didn't know** 〜（〜がわからなかった）。"), ("文の中の疑問詞", "「彼が何を入れたか」→ **what he put**（疑問詞 ＋ 主語 ＋ 動詞）。"),
         ("できた文", "I **didn't know what he put** in his bag.")],
        [("what did he put にする", "文の中では did を使わず what he put")], cont=False),
     DA("(2)", "What kind of ＋ 名詞", "あなたはどんな種類の音楽がいちばん好きですか。What (　) like best?",
        ["⑤ kind", "④ of", "③ music", "② do", "① you"], "②　do",
        [("かたまり", "「どんな種類の〜」→ **What kind of 〜**。"), ("できた文", "**What kind of music do you** like best?")],
        [("What music kind of にする", "What kind of ＋ 名詞 の順")]),
     DA("(3)", "be used for 〜ing", "この紙はおもちゃを作るのに使われます。This (　) toys.",
        ["⑤ paper", "③ is", "④ used", "② for", "① making"], "②　for",
        [("受け身", "This paper **is used**（使われる）。"), ("目的", "「〜を作るのに」→ **for making** 〜（for のあとは 〜ing）。"),
         ("できた文", "This **paper is used for making** toys.")],
        [("for make にする", "前置詞 for のあとは 〜ing")]),
     DA("(4)", "keep ＋ もの ＋ 形容詞", "寝るときは窓を閉めたままにしておいてくれませんか。Will you (　) go to bed?",
        ["③ keep", "① the window", "④ closed", "② when", "⑤ you"], "②　when",
        [("型", "**keep ＋ もの ＋ 状態**（closed ＝ 閉じた）→ keep the window closed。"), ("「〜するときは」", "**when** you go to bed。"),
         ("できた文", "Will you **keep the window closed when you** go to bed?")],
        [("keep closed the window にする", "keep ＋ もの ＋ 状態 の順")]),
     DA("(5)", "名詞 ← 主語 ＋ 動詞（主語が長い）", "私が読みたかった雑誌は図書館にありませんでした。(　) was not in the library.",
        ["⑤ the magazine", "② I", "③ wanted", "④ to", "① read"], "④　to",
        [("主語のかたまり", "「私が読みたかった雑誌」→ **the magazine ← I wanted to read**。"), ("できた文", "**The magazine I wanted to read** was not in the library.")],
        [("I wanted to read the magazine was … にする", "動詞が2つになる。主語は the magazine")])]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
