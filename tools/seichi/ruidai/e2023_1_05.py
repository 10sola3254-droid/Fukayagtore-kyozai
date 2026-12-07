# -*- coding: utf-8 -*-
# 類題プリント 2023年度 第1回 英語 大問E（並べかえ：4番目の語）
from etool import *

META = EMETA(2023, 1, "E", "並べかえ（4番目の語）")
U = "並べかえ"

QA1 = QA(1, "気持ち ＋ to 〜／Shall I 〜?", "決まったかたまりを先に作る",
         "日本文に合うように（　）内の語（句）を並べかえなさい。",
         [("(1)", "その知らせを聞いて私はおどろきました。<br>I (to / was / surprised / hear) the news."),
          ("(2)", "窓を開けましょうか。<br>(I / open / shall) the window?")], space=14)
AA1 = AP(U, "A 型の確認①", "気持ち ＋ to 〜・Shall I 〜?", "(1) 聞いておどろいた　(2) 開けましょうか", "(1) was surprised to hear　(2) Shall I open",
  [("型", TABLE(["形", "意味"], [["be ＋ 気持ち（glad・surprised・sad）＋ **to 〜**", "〜して（うれしい・おどろく・悲しい）"],
                                 ["**Shall I** 〜?", "（私が）〜しましょうか"]])),
   ("並べた順", [order(["was", "surprised", "to", "hear"]), order(["Shall", "I", "open"])])],
  miss=[("(1) を I surprised was にする", "be 動詞 ＋ 気持ち の順")])

QA2 = QA(2, "名詞 ← 主語 ＋ 動詞／think that ＋ 文", "大きなかたまりを作ってから中を並べる",
         "日本文に合うように（　）内の語（句）を並べかえなさい。",
         [("(1)", "これは父が作ったいすです。<br>This is (my father / the chair / made)."),
          ("(2)", "彼は親切だと思います。<br>I (he / think / is / that) kind.")], space=14)
AA2 = AP(U, "A 型の確認②", "名詞 ← 主語 ＋ 動詞・think that 〜", "(1) 父が作ったいす　(2) 〜だと思う", "(1) the chair my father made　(2) think that he is",
  [("型", TABLE(["形", "意味"], [["名詞 ＋ **主語 ＋ 動詞**", "（主語）が〜した（名詞）"], ["think / believe / know ＋ **that ＋ 主語 ＋ 動詞**", "〜だと思う・信じる・知っている"]])),
   ("並べた順", [order(["the chair", "my father", "made"]), order(["think", "that", "he", "is"])])],
  miss=[("(1) を my father made the chair にする", "This is のあとに文がもう1つ入ってしまう。名詞（the chair）を先に")])

LEAD = ("次の日本文の意味を表すように（　）内の語（句）を並べかえたとき、（　）内で<b>4番目</b>に来る語（句）を選び、番号で答えなさい。"
        "ただし、文頭に来る語も小文字で示してある。")
QS = [("(1)", "あなたからの手紙を受け取ってうれしかったです。<br>I (　) letter.<br>〔① get　② was　③ your　④ to　⑤ happy〕"),
      ("(2)", "あなたに写真を何枚か見せましょうか。<br>(　) pictures?<br>〔① show　② some　③ I　④ shall　⑤ you〕"),
      ("(3)", "私の姉は一度も北海道へ行ったことがありません。<br>My sister (　).<br>〔① has　② to　③ never　④ been　⑤ Hokkaido〕"),
      ("(4)", "私はあなたの考えはよいと思います。<br>I (　) good.<br>〔① that　② very　③ is　④ think　⑤ your idea〕"),
      ("(5)", "これは私の兄がくれた本です。<br>This (　) me.<br>〔① the book　② my brother　③ is　④ gave　⑤ to〕")]
QB1 = QB("並べかえ（4番目の語（句））", LEAD, QS, space=12)

def DA(no, title, jp, w, a, steps, miss, cont=True):
    return AP(U, f"B 類題{no}", title, jp, a, steps + [("並べた順（4番目が答え）", order(w))], miss=miss, cont=cont)

B = [DA("(1)", "be ＋ 気持ち ＋ to 〜", "あなたからの手紙を受け取ってうれしかったです。I (　) letter.",
        ["② was", "⑤ happy", "④ to", "① get", "③ your"], "①　get",
        [("型", "「〜してうれしい」→ **be happy to 〜**。"), ("できた文", "I **was happy to get your** letter.")],
        [("I was to get happy にする", "be ＋ 気持ち ＋ to 〜 の順")], cont=False),
     DA("(2)", "Shall I ＋ 動詞 ＋ 人 ＋ もの", "あなたに写真を何枚か見せましょうか。(　) pictures?",
        ["④ shall", "③ I", "① show", "⑤ you", "② some"], "⑤　you",
        [("「〜しましょうか」", "**Shall I** 〜?"), ("show ＋ 人 ＋ もの", "show **you some** pictures。"), ("できた文", "**Shall I show you some** pictures?")],
        [("show some pictures you にする", "show ＋ 人 ＋ もの の順")]),
     DA("(3)", "has never been to 〜", "私の姉は一度も北海道へ行ったことがありません。My sister (　).",
        ["① has", "③ never", "④ been", "② to", "⑤ Hokkaido"], "②　to",
        [("経験（一度も〜ない）", "**have / has never been to** 〜（〜へ行ったことがない）。"), ("できた文", "My sister **has never been to Hokkaido**.")],
        [("never has been にする", "never は has と過去分詞の間")]),
     DA("(4)", "think that ＋ 主語 ＋ 動詞", "私はあなたの考えはよいと思います。I (　) good.",
        ["④ think", "① that", "⑤ your idea", "③ is", "② very"], "③　is",
        [("〜だと思う", "I **think that** ＋ 主語 ＋ 動詞。"), ("できた文", "I **think that your idea is very** good.")],
        [("I think your idea that is にする", "that のすぐあとに主語（your idea）")]),
     DA("(5)", "名詞 ← 主語 ＋ 動詞", "これは私の兄がくれた本です。This (　) me.",
        ["③ is", "① the book", "② my brother", "④ gave", "⑤ to"], "④　gave",
        [("かたまり", "「兄がくれた本」→ **the book ← my brother gave** (to me)。"), ("できた文", "This **is the book my brother gave to** me.")],
        [("This is my brother gave the book にする", "名詞（the book）を先に、うしろから説明")])]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
