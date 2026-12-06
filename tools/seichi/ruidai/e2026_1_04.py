# -*- coding: utf-8 -*-
# 類題プリント 2026年度 第1回 英語 大問D（並べかえ：4番目の語）
from etool import *

META = EMETA(2026, 1, "D", "並べかえ（4番目の語）")
U = "並べかえ"

QA1 = QA(1, "骨組み（主語＋動詞）を先に作る", "日本文を言いかえる",
         "日本文に合うように（　）内の語を並べかえなさい。",
         [("(1)", "その知らせを聞いて私たちは悲しくなった。<br>The news (us / sad / made)."),
          ("(2)", "この本は難しすぎて私には読めない。<br>This book is (to / me / too / for / difficult) read.")], space=14)
AA1 = AP(U, "A 型の確認①", "骨組み（主語＋動詞）を先に作る", "(1) その知らせを聞いて私たちは悲しくなった。　(2) この本は難しすぎて私には読めない。",
  "(1) made us sad　(2) too difficult for me to",
  [("日本文を英語の順に言いかえる",
    ["(1)「その知らせが　私たちを　悲しく　した」→ **make ＋ 人 ＋ 形容詞**（人を〜にする）。", order(["made", "us", "sad"])]),
   ("決まった形に入れる",
    ["(2)「難しすぎて〜できない」→ **too 〜 to …**。「私には」は for me で、too difficult と to の間。",
     order(["too", "difficult", "for", "me", "to"])])],
  miss=[("(1) を We were sad … と主語を「私たち」にする", "主語は The news。「知らせが私たちを悲しくした」")])

QA2 = QA(2, "名詞を後ろから説明するかたまり", "名詞 ← かたまり",
         "日本文に合うように（　）内の語を並べかえなさい。",
         [("(1)", "ベンチにすわっている男の人は私のおじです。<br>The (on / man / sitting / the) bench is my uncle."),
          ("(2)", "あなたが昨日買った本を見せて。<br>Show me (book / bought / the / you) yesterday.")], space=14)
AA2 = AP(U, "A 型の確認②", "名詞を後ろから説明するかたまり", "(1) ベンチにすわっている男の人　(2) あなたが昨日買った本",
  "(1) man sitting on the　(2) the book you bought",
  [("まず名詞を置き、後ろから説明する",
    TABLE(["日本語", "英語の順", "形"], [["ベンチにすわっている　男の人", "man ← sitting on the bench", "名詞 ＋ 〜ing"],
                                      ["あなたが昨日買った　本", "the book ← you bought yesterday", "名詞 ＋ 主語 ＋ 動詞"]])),
   ("4番目を数える", [order(["man", "sitting", "on", "the"]), order(["the", "book", "you", "bought"])])],
  miss=[("sitting を man の前に置く", "2語以上の説明は名詞の後ろ")])

LEAD = ("次の日本文の意味を表すように（　）内の語を並べかえたとき、（　）内で<b>4番目</b>に来る語を選び、番号で答えなさい。"
        "ただし、文頭に来る語も小文字で示してある。")
QS = [("(1)", "その箱は重すぎて私には運べませんでした。<br>The box was (　) carry.<br>〔① for　② heavy　③ to　④ me　⑤ too〕"),
      ("(2)", "マリアの手紙を読んで、彼女の両親は幸せな気持ちになった。<br>Maria's (　).<br>〔① happy　② letter　③ parents　④ made　⑤ her〕"),
      ("(3)", "向こうで犬と走っているあの少年はだれですか。<br>Who is that (　) dog over there?<br>〔① running　② with　③ boy　④ a　⑤ little〕"),
      ("(4)", "あなたは彼女がいつ日本に来たか知っていますか。<br>Do (　) to Japan?<br>〔① know　② came　③ you　④ she　⑤ when〕"),
      ("(5)", "何か私が手伝えることはありますか。<br>Is there (　) with?<br>〔① help　② I　③ you　④ can　⑤ anything〕")]
QB1 = QB("並べかえ（4番目の語）", LEAD, QS, space=12)

def DA(no, title, jp, ans_words, a, steps, miss, cont=True):
    return AP(U, f"B 類題{no}", title, jp, a, steps + [("並べた順（4番目が答え）", order(ans_words))], miss=miss, cont=cont)

B = [DA("(1)", "too 〜 for 人 to …", "その箱は重すぎて私には運べませんでした。The box was (　) carry.",
        ["⑤ too", "② heavy", "① for", "④ me", "③ to"], "④　me",
        [("形を決める", ["「重すぎて〜できない」→ **too 〜 to …**。「私には」→ **for me** を too heavy と to の間に入れる。"]),
         ("できた文", "The box was **too heavy for me to** carry.")],
        [("for me を最後に置く", "too heavy for me to carry の順")], cont=False),
     DA("(2)", "make ＋ 人 ＋ 形容詞", "マリアの手紙を読んで、彼女の両親は幸せな気持ちになった。Maria's (　).",
        ["② letter", "④ made", "⑤ her", "③ parents", "① happy"], "③　parents",
        [("日本文を言いかえる", ["「マリアの手紙が　彼女の両親を　幸せに　した」→ **make ＋ 人 ＋ 形容詞**。"]),
         ("できた文", "Maria's **letter made her parents happy**.")],
        [("「両親が」を主語にする", "( ) の前が Maria's なので、主語は Maria's letter")]),
     DA("(3)", "名詞 ← 〜ing のかたまり", "向こうで犬と走っているあの少年はだれですか。Who is that (　) dog over there?",
        ["⑤ little", "③ boy", "① running", "② with", "④ a"], "②　with",
        [("骨組み", ["Who is that **little boy**?（あの少年はだれ？）→ 少年を後ろから説明：**running with a dog**（犬と走っている）。"]),
         ("できた文", "Who is that **little boy running with a** dog over there?")],
        [("little を boy の後ろに置く", "1語の形容詞は名詞の前：little boy")]),
     DA("(4)", "疑問詞 ＋ 主語 ＋ 動詞", "あなたは彼女がいつ日本に来たか知っていますか。Do (　) to Japan?",
        ["③ you", "① know", "⑤ when", "④ she", "② came"], "④　she",
        [("骨組み", ["Do you know 〜?（〜を知っていますか）→「彼女がいつ来たか」は **when she came**（疑問詞 ＋ 主語 ＋ 動詞）。"]),
         ("できた文", "Do **you know when she came** to Japan?")],
        [("when did she come の順にする", "文の中に入ると「疑問詞 ＋ 主語 ＋ 動詞」")]),
     DA("(5)", "anything ← 主語 ＋ 動詞", "何か私が手伝えることはありますか。Is there (　) with?",
        ["⑤ anything", "② I", "④ can", "① help", "③ you"], "①　help",
        [("骨組み", ["Is there **anything**?（何かありますか）→ anything を後ろから「私が手伝える」で説明：**I can help you with**。"]),
         ("help 人 with 〜", "「（人）の〜を手伝う」。ここでは with のあとの〜が anything なので、文の最後に with が残る。"),
         ("できた文", "Is there **anything I can help you** with?")],
        [("can I help と疑問文の順にする", "説明のかたまりは「主語 ＋ 動詞」の順")])]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
