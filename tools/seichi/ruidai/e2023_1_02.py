# -*- coding: utf-8 -*-
# 類題プリント 2023年度 第1回 英語 大問B（適語（句）選択）
from etool import *

META = EMETA(2023, 1, "B", "適語（句）選択")
U = "適語選択"

QA1 = QA(1, "命令文の be・受け身の疑問文", "後ろが形容詞・過去分詞なら be 動詞",
         "（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "(　) quiet in the library.　〔Be・Do〕"),
          ("(2)", "Don't (　) afraid of making mistakes.　〔be・are〕"),
          ("(3)", "(　) this picture painted by your sister?　〔Did・Was〕"),
          ("(4)", "(　) these cakes made by Ken?　〔Was・Were〕")], space=8)
AA1 = AP(U, "A 型の確認①", "命令文の be・受け身の疑問文", "(1)(2) 後ろが形容詞　(3)(4) 後ろが過去分詞", "(1) Be　(2) be　(3) Was　(4) Were",
  [("後ろの形を見る", TABLE(["", "後ろ", "答え"], [["(1)", "quiet（形容詞）", "命令文 → **Be** 〜."], ["(2)", "afraid（形容詞）", "Don't のあとは原形 → **be**"],
                                               ["(3)", "painted（過去分詞）＋ this picture（1つ）", "受け身 → **Was**"], ["(4)", "made ＋ these cakes（複数）", "受け身 → **Were**"]])),
   ("型", "受け身の疑問文は **be 動詞 ＋ 主語 ＋ 過去分詞**?（Did は使わない）")],
  miss=[("(3) を Did にする", "painted は過去分詞（〜された）。受け身は be 動詞で聞く")])

QA2 = QA(2, "名詞 ＋ 〜ing・better・to 〜", "まわりの語で形を決める",
         "（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "The boy (　) under the tree is Tom.　〔sitting・sits〕"),
          ("(2)", "I like summer (　) than winter.　〔better・best〕"),
          ("(3)", "She hopes (　) a nurse.　〔to become・becoming〕")], space=8)
AA2 = AP(U, "A 型の確認②", "名詞 ＋ 〜ing・better・to 〜", "(1) The boy (　) under the tree　(2) than　(3) hope", "(1) sitting　(2) better　(3) to become",
  [("目じるし", TABLE(["", "目じるし", "答え"], [["(1)", "あとに is がある → 文の動詞はもうある", "名詞 ＋ **〜ing**（〜している男の子）"],
                                              ["(2)", "**than**", "like A **better** than B"], ["(3)", "hope / want / decide", "＋ **to 〜**"]]))],
  miss=[("(1) を sits にする", "動詞が is と sits の2つになる")])

LEAD = "次の英文の（　）に入る最も適切なものを、それぞれ①〜④から1つずつ選びなさい。"
items = [
 MC(U, "(1)", "Don't be 〜「〜してはいけない」", "Don't (　) noisy in the classroom.", ["is", "be", "are", "do"], 2,
    "Don't のあとは動詞の**原形**。noisy（うるさい）は形容詞 → be 動詞の原形 **be**。",
    [("", "原形ではない"), ("うるさくしてはいけない", "○"), ("", "原形ではない"), ("", "do noisy とは言わない")], pos=1),
 MC(U, "(2)", "受け身の疑問文（過去）", "(　) these letters written by your grandmother?", ["Was", "Did", "Were", "Do"], 3,
    "written（過去分詞）＝「書かれた」→ 受け身。these letters は**複数** → **Were**。",
    [("", "主語が複数なので使えない"), ("", "受け身は Did で聞かない"), ("書かれたのですか", "○"), ("", "受け身は Do で聞かない")], cont=True),
 MC(U, "(3)", "名詞 ＋ 〜ing「〜している」", "The girl (　) the piano over there is my sister.", ["play", "plays", "played", "playing"], 4,
    "あとに **is**（文の動詞）がある → (　) は girl を説明する形 → **playing**（ピアノをひいている女の子）。",
    [("", "動詞が2つになる"), ("", "動詞が2つになる"), ("", "「ひかれた女の子」で意味が合わない"), ("ひいている", "○")], cont=True, pos=3),
 MC(U, "(4)", "like A better than B", "My father likes coffee (　) than tea.", ["more good", "best", "well", "better"], 4,
    "**than** がある → 比較級。like A **better** than B（B より A が好き）。",
    [("", "good の比較級は better"), ("", "最上級で than と使えない"), ("", "原級で than と使えない"), ("より好き", "○")], cont=True),
 MC(U, "(5)", "decide to 〜", "We decided (　) a party for Ms. Brown.", ["have", "having", "to have", "had"], 3,
    "decide のあとは **to 〜**（〜することに決める）。",
    [("", "原形は来ない"), ("", "decide は 〜ing をとらない"), ("開くことに決めた", "○"), ("", "形が合わない")], cont=True, pos=2),
]
QB1 = QB("適語（句）選択", LEAD, [q for q, _ in items], space=6)
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for _, b in items]
