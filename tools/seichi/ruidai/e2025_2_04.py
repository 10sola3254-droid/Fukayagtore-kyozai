# -*- coding: utf-8 -*-
# 類題プリント 2025年度 第2回 英語 大問D（並べかえ：4番目の語）
from etool import *

META = EMETA(2025, 2, "D", "並べかえ（4番目の語）")
U = "並べかえ"

QA1 = QA(1, "It is … to 〜 ／ 〜ing が主語", "「〜することは…だ」の2つの形",
         "日本文に合うように（　）内の語を並べかえなさい。",
         [("(1)", "英語を話すことは楽しい。<br>(fun / is / it / to) speak English."),
          ("(2)", "早起きは健康によい。<br>(up / getting / early) is good for your health.")], space=14)
AA1 = AP(U, "A 型の確認①", "It is … to 〜 ／ 〜ing が主語", "(1) 英語を話すことは楽しい　(2) 早起きは健康によい", "(1) It is fun to　(2) Getting up early",
  [("「〜することは…だ」", TABLE(["形", "例"], [["**It is … to 〜**", "It is fun to speak English."], ["**〜ing ＋ is …**", "Getting up early is good …"]])),
   ("並べた順", [order(["It", "is", "fun", "to"]), order(["Getting", "up", "early"])])],
  miss=[("(1) を To is it fun … にする", "It is ＋ 形容詞 ＋ to 〜 の順")])

QA2 = QA(2, "疑問詞で始まる疑問文・比較級", "語順の型",
         "日本文に合うように（　）内の語を並べかえなさい。",
         [("(1)", "あなたはふだん何時に寝ますか。<br>(you / what time / usually / do) go to bed?"),
          ("(2)", "サッカーは野球より人気がある。<br>Soccer is (popular / more / than) baseball.")], space=14)
AA2 = AP(U, "A 型の確認②", "疑問詞で始まる疑問文・比較級", "(1) 何時に寝ますか　(2) 野球より人気", "(1) What time do you usually　(2) more popular than",
  [("型", TABLE(["", "型"], [["(1)", "疑問詞 ＋ do ＋ 主語 ＋（usually など）＋ 動詞"], ["(2)", "more ＋ 長い形容詞 ＋ than"]])),
   ("並べた順", [order(["What time", "do", "you", "usually"]), order(["more", "popular", "than"])])],
  miss=[("usually を do の前に置く", "疑問文では 主語のあと・動詞の前")])

LEAD = ("次の日本文の意味を表すように（　）内の語（句）を並べかえたとき、（　）内で<b>4番目</b>に来る語（句）を選び、番号で答えなさい。"
        "ただし、文頭に来る語も小文字で示してある。")
QS = [("(1)", "電車で行くほうがバスで行くよりもずっと速い。<br>(　) going by bus.<br>〔① by train　② than　③ faster　④ is　⑤ going　⑥ much〕"),
      ("(2)", "私たちが駅で会った男の人はとても親切だった。<br>(　) very kind.<br>〔① we　② the man　③ met　④ at the station　⑤ was　⑥ who〕"),
      ("(3)", "私は明日までにこのレポートを書かなければならない。<br>(　).<br>〔① this report　② I　③ write　④ have to　⑤ by　⑥ tomorrow〕"),
      ("(4)", "あなたはふだん何時に学校に着きますか。<br>(　)?<br>〔① get to　② do　③ you　④ usually　⑤ what time　⑥ school〕"),
      ("(5)", "毎日日記をつけることは大切です。<br>(　) every day.<br>〔① it　② to　③ important　④ keep　⑤ is　⑥ a diary〕")]
QB1 = QB("並べかえ（4番目の語）", LEAD, QS, space=12)

def DA(no, title, jp, w, a, steps, miss, cont=True):
    return AP(U, f"B 類題{no}", title, jp, a, steps + [("並べた順（4番目が答え）", order(w))], miss=miss, cont=cont)

B = [DA("(1)", "〜ing が主語 ＋ much ＋ 比較級", "電車で行くほうがバスで行くよりもずっと速い。(　) going by bus.",
        ["⑤ going", "① by train", "④ is", "⑥ much", "③ faster", "② than"], "⑥　much",
        [("主語のかたまり", "「電車で行くこと」→ **Going by train**。"), ("比較級を強める much", "「ずっと速い」→ **much faster than**（much は比較級の前）。"),
         ("できた文", "**Going by train is much faster than** going by bus.")],
        [("faster much にする", "much は比較級の前に置く")], cont=False),
     DA("(2)", "名詞 ← who ＋ 主語 ＋ 動詞", "私たちが駅で会った男の人はとても親切だった。(　) very kind.",
        ["② the man", "⑥ who", "① we", "③ met", "④ at the station", "⑤ was"], "③　met",
        [("主語のかたまり", "「私たちが駅で会った男の人」→ **the man ← who we met at the station**。"),
         ("骨組み", "主語のかたまりのあとに **was** very kind。"), ("できた文", "**The man who we met at the station was** very kind.")],
        [("was を man のすぐあとに置く", "説明のかたまり（at the station まで）が終わってから was")]),
     DA("(3)", "have to ＋ 動詞の原形・by「〜までに」", "私は明日までにこのレポートを書かなければならない。(　).",
        ["② I", "④ have to", "③ write", "① this report", "⑤ by", "⑥ tomorrow"], "①　this report",
        [("骨組み", "I **have to write** this report（このレポートを書かなければならない）。"), ("しめきり", "「明日までに」→ **by tomorrow**（by ＝ 〜までに）。"),
         ("できた文", "**I have to write this report by tomorrow.**")],
        [("by を until にする", "until は「〜までずっと」。しめきりは by")]),
     DA("(4)", "疑問詞 ＋ do ＋ 主語 ＋ usually ＋ 動詞", "あなたはふだん何時に学校に着きますか。(　)?",
        ["⑤ what time", "② do", "③ you", "④ usually", "① get to", "⑥ school"], "④　usually",
        [("型", "**What time do you usually get to school?**　usually は主語のあと・動詞の前。")],
        [("usually を文の最初に置く", "疑問文では do ＋ 主語 のあと")]),
     DA("(5)", "It is … to 〜", "毎日日記をつけることは大切です。(　) every day.",
        ["① it", "⑤ is", "③ important", "② to", "④ keep", "⑥ a diary"], "②　to",
        [("型", "「〜することは…だ」→ **It is ＋ 形容詞 ＋ to ＋ 動詞**。keep a diary ＝ 日記をつける。"), ("できた文", "**It is important to keep a diary** every day.")],
        [("To keep a diary is … と始めたくなる", "選択肢に it があるので It is … to 〜 の形")])]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
