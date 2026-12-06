# -*- coding: utf-8 -*-
# 類題プリント 2025年度 第1回 英語 大問B（適語（句）選択）
from etool import *

META = EMETA(2025, 1, "B", "適語（句）選択")
U = "適語選択"

QA1 = QA(1, "決まった組み合わせ（前置詞・〜ing）", "前の語とセットで覚える",
         "（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "I'm interested (　) history.　〔in・at〕"),
          ("(2)", "Ken was absent (　) school today.　〔from・of〕"),
          ("(3)", "Please stop (　) and listen to me.　〔talking・to talk〕"),
          ("(4)", "She can play both the piano (　) the violin.　〔and・or〕")], space=8)
AA1 = AP(U, "A 型の確認①", "決まった組み合わせ", "interested (　)／absent (　)／stop (　)／both A (　) B", "(1) in　(2) from　(3) talking　(4) and",
  [("セットで覚える",
    TABLE(["形", "意味"], [["be interested **in** 〜", "〜に興味がある"], ["be absent **from** 〜", "〜を休む"], ["stop **〜ing**", "〜するのをやめる"],
                          ["both A **and** B", "A も B も"], ["either A **or** B", "A か B のどちらか"]])),
   ("stop のあとの形に注意", ["stop talking（話すのをやめる）／stop to talk（話すために立ち止まる）。「やめる」は **〜ing**。"])],
  miss=[("(3) を to talk にする", "stop to 〜 は「〜するために止まる」")])

QA2 = QA(2, "名詞を後ろから説明する語を選ぶ", "前の名詞と（　）の関係",
         "（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "This is a cake (　) by my mother.　〔made・making〕"),
          ("(2)", "I know a girl (　) is playing the piano.　〔who・which〕"),
          ("(3)", "This is the bike (　) was given to me by my uncle.　〔that・who〕")], space=8)
AA2 = AP(U, "A 型の確認②", "名詞を後ろから説明する語を選ぶ", "(1) a cake (　) by my mother　(2) a girl (　) is …　(3) the bike (　) was …", "(1) made　(2) who　(3) that",
  [("前の名詞と（　）の関係",
    TABLE(["", "前の名詞", "関係", "答え"], [["(1)", "a cake", "ケーキは作**られる**", "made（過去分詞）"],
                                          ["(2)", "a girl（人）", "後ろが動詞 is", "who"], ["(3)", "the bike（もの）", "後ろが動詞 was", "that（which も可）"]]))],
  miss=[("(1) を making にする", "ケーキは自分で作らない。「作られた」→ made")])

LEAD = "次の英文の（　）に入る最も適切なものを、それぞれ①〜④から1つずつ選びなさい。"
items = [
 MC(U, "(1)", "上着を着た理由", "It was very (　) outside, so I put on my coat.", ["hot", "cold", "bright", "quiet"], 2,
    "so の後ろ「だからコートを着た」→ 前は**寒い**。", [("暑い", "コートは着ない"), ("寒い", "○"), ("明るい", "コートと関係ない"), ("静かな", "コートと関係ない")]),
 MC(U, "(2)", "graduation ceremony ＝ 卒業式", "My parents came to my graduation (　) last March.", ["party", "ceremony", "contest", "festival"], 2,
    "graduation **ceremony** ＝ 卒業式。opening ceremony（開会式）と同じ ceremony（式）。",
    [("パーティー", "graduation party は「卒業パーティー」で式ではない"), ("式", "○"), ("コンテスト", "意味が合わない"), ("祭り", "意味が合わない")], cont=True, pos=3),
 MC(U, "(3)", "lend「貸す」と borrow「借りる」", "Can you (　) me your dictionary? I left mine at home.", ["borrow", "lend", "take", "keep"], 2,
    "me（私に）＋ your dictionary（あなたの辞書を）→ 「私に辞書を**貸して**」→ lend。",
    [("借りる", "borrow ＋ もの ＋ from 人 の形"), ("貸す", "○ lend ＋ 人 ＋ もの"), ("取る", "意味が合わない"), ("持っておく", "意味が合わない")], cont=True),
 MC(U, "(4)", "until「〜まで（ずっと）」", "Let's wait here (　) the rain stops.", ["by", "until", "since", "during"], 2,
    "「雨がやむ**まで**ずっと待つ」→ 続くこと → until。by は「〜までに（しめきり）」。",
    [("〜までに", "続く動作には使わない"), ("〜まで（ずっと）", "○"), ("〜から", "意味が合わない"), ("〜の間", "後ろに文は来ない")], cont=True, pos=4),
 MC(U, "(5)", "either A or B", "You can choose (　) tea or coffee.", ["both", "either", "neither", "all"], 2,
    "後ろが **or** → either A or B（A か B のどちらか）。both は and と組。",
    [("A も B も", "and と組"), ("A か B のどちらか", "○"), ("どちらも〜ない", "nor と組"), ("全部", "形が合わない")], cont=True, pos=1),
 MC(U, "(6)", "be good at 〜", "My brother is good (　) playing soccer.", ["in", "for", "at", "of"], 3,
    "be good **at** 〜（〜が得意だ）。", [("", "形が合わない"), ("", "形が合わない"), ("〜が得意", "○"), ("", "形が合わない")], cont=True),
 MC(U, "(7)", "be late for 〜", "Hurry up, or you will be late (　) the train.", ["for", "to", "from", "with"], 1,
    "be late **for** 〜（〜におくれる）。", [("〜におくれる", "○"), ("", "形が合わない"), ("", "形が合わない"), ("", "形が合わない")], cont=True),
 MC(U, "(8)", "finish 〜ing", "Did you finish (　) the letter?", ["write", "to write", "writing", "wrote"], 3,
    "finish のあと → **〜ing**（〜し終える）。stop・enjoy も同じ。",
    [("", "原形は来ない"), ("", "finish は to 〜 をとらない"), ("書き終える", "○"), ("", "過去形は来ない")], cont=True),
 MC(U, "(9)", "名詞 ＋ 過去分詞「〜される」", "English is a language (　) in many countries.", ["speak", "spoke", "speaking", "spoken"], 4,
    "言語は話**される** → 過去分詞 spoken が a language を後ろから説明。",
    [("", "動詞の原形"), ("", "過去形"), ("話している", "言語は話さない"), ("話されている", "○")], cont=True),
 MC(U, "(10)", "もの ＋ that（主格）", "I have a dog (　) runs very fast.", ["who", "that", "what", "where"], 2,
    "前が**動物（もの）**、後ろが**動詞**（runs）→ that（which も可）。",
    [("人のとき", "dog は人ではない"), ("（とても速く走る）", "○"), ("", "前の名詞を説明できない"), ("場所", "後ろに主語がない")], cont=True),
]
QB1 = QB("適語（句）選択", LEAD, [q for q, _ in items], space=6)
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for _, b in items]
