# -*- coding: utf-8 -*-
# 類題プリント 2023年度 第2回 英語 大問C（書きかえ：同じ意味の文）
from etool import *

META = EMETA(2023, 2, "C", "書きかえ（同じ意味になる語）")
U = "書きかえ"

QA1 = QA(1, "受け身・比べる文の向きを変える", "主語が何に変わったか",
         "2つの文がほぼ同じ意味になるように、（　）に入る語句を〔　〕から選びなさい。",
         [("(1)", "They sell fresh fish at this store.<br>Fresh fish (　) at this store.　〔sells・is sold〕"),
          ("(2)", "Ken is taller than Taro.<br>Taro is not (　) Ken.　〔as tall as・taller than〕")], space=8)
AA1 = AP(U, "A 型の確認①", "受け身・比べる文の向き", "(1) They sell fresh fish　(2) Ken is taller than Taro", "(1) is sold　(2) as tall as",
  [("主語が変わったら形も変わる", TABLE(["上の文", "下の文", "形"], [["They **sell** fresh fish", "Fresh fish (　)", "もの が主語 → **be ＋ 過去分詞**（受け身）"],
                                                               ["Ken is **taller than** Taro", "Taro is not (　) Ken", "向きが反対 → **not as 〜 as**"]]))],
  miss=[("(2) で taller than を選ぶ", "「タロウはケンより背が高くない」では「同じ背たけ」もふくむので、意味がずれる")])

QA2 = QA(2, "かたまりの言いかえ", "決まった組で覚える",
         "2つの文がほぼ同じ意味になるように、（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "She is a member of the tennis team.<br>She (　) to the tennis team.　〔belongs・joins〕"),
          ("(2)", "As soon as he got home, he took a bath.<br>(　) getting home, he took a bath.　〔On・In〕")], space=8)
AA2 = AP(U, "A 型の確認②", "かたまりの言いかえ", "(1) a member of 〜　(2) As soon as 〜", "(1) belongs　(2) On",
  [("同じ意味の組", TABLE(["上の文", "下の文", "意味"], [["be a member of 〜", "**belong to** 〜", "〜に所属している"],
                                                    ["As soon as 主語 ＋ 動詞", "**On** 〜ing", "〜するとすぐに"],
                                                    ["not only A but also B", "**both** A and B", "A だけでなく B も"]]))],
  miss=[("(1) で joins を選ぶ", "join は「（新しく）入る」。join to とは言わない")])

LEAD = "次の各組の英文がほぼ同じ意味になるように、（　）に入る最も適切なものを①〜④から1つずつ選びなさい。"
items = [
 MC(U, "(1)", "受け身「〜されている」", "People in Brazil speak Portuguese.<br>Portuguese (　) in Brazil.",
    ["speaks", "is speaking", "is spoken", "spoke"], 3, "主語が Portuguese（ことば）に変わった →「話されている」→ **is spoken**（受け身）。",
    [("", "ことばが話す、になる"), ("", "ことばが話している、になる"), ("話されている", "○"), ("", "ことばが話した、になる")], cols=2),
 MC(U, "(2)", "比較級 ⇔ not as 〜 as", "Emi can swim faster than her brother.<br>Her brother cannot swim (　) Emi.",
    ["as fast as", "fast than", "fastest of", "so fast that"], 1, "「エミは兄より速く泳げる」→ 主語が兄 →「兄はエミ**ほど速く**泳げない」→ **as fast as**。",
    [("〜ほど速く", "○"), ("", "fast than とは言わない"), ("", "形が合わない"), ("", "後ろに文が必要")], cont=True, cols=2, pos=2),
 MC(U, "(3)", "On 〜ing「〜するとすぐに」", "As soon as she heard the news, she started to cry.<br>(　) hearing the news, she started to cry.",
    ["In", "At", "For", "On"], 4, "As soon as 〜（〜するとすぐに）＝ **On** 〜ing。",
    [("", "意味が合わない"), ("", "意味が合わない"), ("", "意味が合わない"), ("〜するとすぐに", "○")], cont=True, cols=2),
 MC(U, "(4)", "belong to ＝ be a member of", "My brother belongs to the brass band.<br>My brother is a (　) of the brass band.",
    ["player", "member", "leader", "friend"], 2, "belong to 〜（〜に所属している）＝ be a **member** of 〜（〜の一員である）。",
    [("選手", "意味がちがう"), ("一員", "○"), ("リーダー", "意味がちがう"), ("友だち", "意味がちがう")], cont=True, cols=2, pos=3),
 MC(U, "(5)", "not only A but also B ＝ both A and B", "This bike is not only light but also strong.<br>This bike is (　) light and strong.",
    ["either", "both", "neither", "so"], 2, "not only A but also B（A だけでなく B も）＝ **both** A and B（A も B も）。",
    [("どちらか", "either A or B の形"), ("両方", "○"), ("どちらも〜ない", "neither A nor B の形・意味が反対"), ("", "形が合わない")], cont=True, cols=2, pos=1),
]
QB1 = QB("書きかえ（同じ意味になる語）", LEAD, [q for q, _ in items], space=6)
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for _, b in items]
