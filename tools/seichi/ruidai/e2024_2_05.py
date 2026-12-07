# -*- coding: utf-8 -*-
# 類題プリント 2024年度 第2回 英語 大問E（並べかえ：4番目の語）
from etool import *

META = EMETA(2024, 2, "E", "並べかえ（4番目の語）")
U = "並べかえ"

QA1 = QA(1, "動詞 ＋ 人 ＋ もの／make ＋ 人 ＋ 気持ち", "動詞のあとの順番",
         "日本文に合うように（　）内の語を並べかえなさい。",
         [("(1)", "私に写真を見せてください。<br>Please (me / show / the picture)."),
          ("(2)", "その手紙は彼女を悲しくさせた。<br>The letter (sad / her / made).")], space=14)
AA1 = AP(U, "A 型の確認①", "動詞 ＋ 人 ＋ もの・make ＋ 人 ＋ 気持ち", "(1) 私に写真を見せる　(2) 彼女を悲しくさせた", "(1) show me the picture　(2) made her sad",
  [("型", TABLE(["形", "意味"], [["show / tell / give ＋ **人 ＋ もの**", "人に ものを 〜する"], ["make ＋ **人 ＋ 気持ち**", "人を 〜（の気持ち）にする"]])),
   ("並べた順", [order(["show", "me", "the picture"]), order(["made", "her", "sad"])])],
  miss=[("(2) を made sad her にする", "make ＋ 人 ＋ 気持ち の順")])

QA2 = QA(2, "現在完了の疑問文／名詞 ＋ 〜ing（うしろから説明）", "かたまりを先に作る",
         "日本文に合うように（　）内の語を並べかえなさい。",
         [("(1)", "あなたはどのくらいここで働いていますか。<br>How (worked / long / you / have) here?"),
          ("(2)", "ベンチにすわっている女の人は私の先生です。<br>The (on / woman / sitting) the bench is my teacher.")], space=14)
AA2 = AP(U, "A 型の確認②", "How long ＋ 現在完了・名詞 ＋ 〜ing", "(1) どのくらい働いている　(2) すわっている女の人", "(1) long have you worked　(2) woman sitting on",
  [("型", TABLE(["形", "意味"], [["**How long have ＋ 主語 ＋ 過去分詞**?", "どのくらい（ずっと）〜していますか"],
                                 ["名詞 ＋ **〜ing ＋ 場所**", "〜している（名詞）"]])),
   ("並べた順", [order(["long", "have", "you", "worked"]), order(["woman", "sitting", "on"])])],
  miss=[("(1) を How long you have worked にする", "疑問文なので have を主語の前に出す")])

LEAD = ("次の日本文の意味を表すように（　）内の語を並べかえたとき、（　）内で<b>4番目</b>に来る語を選び、番号で答えなさい。"
        "ただし、文頭に来る語も小文字で示してある。")
QS = [("(1)", "図書館へ行く道を教えてくださいませんか。<br>(　) to the library?<br>〔① me　② could　③ the way　④ tell　⑤ you〕"),
      ("(2)", "その映画を見て私たちはとても悲しくなった。<br>(　).<br>〔① us　② the movie　③ sad　④ made　⑤ very〕"),
      ("(3)", "あなたはどのくらいその犬を飼っていますか。<br>(　) the dog?<br>〔① had　② long　③ how　④ you　⑤ have〕"),
      ("(4)", "メアリーはピアノをひくのが上手です。<br>Mary (　).<br>〔① a　② piano　③ is　④ good　⑤ player〕"),
      ("(5)", "公園で走っている女の子は私の妹です。<br>The (　) is my sister.<br>〔① the　② running　③ girl　④ park　⑤ in〕")]
QB1 = QB("並べかえ（4番目の語）", LEAD, QS, space=12)

def DA(no, title, jp, w, a, steps, miss, cont=True):
    return AP(U, f"B 類題{no}", title, jp, a, steps + [("並べた順（4番目が答え）", order(w))], miss=miss, cont=cont)

B = [DA("(1)", "Could you tell ＋ 人 ＋ the way", "図書館へ行く道を教えてくださいませんか。(　) to the library?",
        ["② could", "⑤ you", "④ tell", "① me", "③ the way"], "①　me",
        [("ていねいなお願い", "「〜してくださいませんか」→ **Could you** 〜?"), ("tell ＋ 人 ＋ もの", "「私に道を教える」→ **tell me the way**。"),
         ("できた文", "**Could you tell me the way** to the library?")],
        [("Could you tell the way me にする", "tell ＋ 人 ＋ もの の順")], cont=False),
     DA("(2)", "make ＋ 人 ＋ 気持ち", "その映画を見て私たちはとても悲しくなった。(　).",
        ["② the movie", "④ made", "① us", "⑤ very", "③ sad"], "⑤　very",
        [("主語を決める", "「映画を見て悲しくなった」＝「映画が私たちを悲しくさせた」→ 主語は **the movie**。"),
         ("make ＋ 人 ＋ 気持ち", "**made us very sad**（very は sad の前）。"), ("できた文", "**The movie made us very sad.**")],
        [("We made the movie sad のように考える", "「〜して…になった」は、原因（映画）を主語にして make を使う")]),
     DA("(3)", "How long ＋ 現在完了の疑問文", "あなたはどのくらいその犬を飼っていますか。(　) the dog?",
        ["③ how", "② long", "⑤ have", "④ you", "① had"], "④　you",
        [("期間をたずねる", "「どのくらい（ずっと）〜していますか」→ **How long have you** ＋ 過去分詞?"),
         ("have の過去分詞", "have（飼う）→ had → **had**。"), ("できた文", "**How long have you had** the dog?")],
        [("How long you have had にする", "疑問文なので have が主語の前")]),
     DA("(4)", "be a good 〜er（〜するのが上手）", "メアリーはピアノをひくのが上手です。Mary (　).",
        ["③ is", "① a", "④ good", "② piano", "⑤ player"], "②　piano",
        [("言いかえ", "「ピアノをひくのが上手」＝「上手なピアノひき（ピアノをひく人）」→ **a good piano player**。"),
         ("できた文", "Mary **is a good piano player**.")],
        [("Mary is a piano good player にする", "a ＋ 形容詞（good）＋ 名詞（piano player）の順")]),
     DA("(5)", "名詞 ＋ 〜ing ＋ 場所", "公園で走っている女の子は私の妹です。The (　) is my sister.",
        ["③ girl", "② running", "⑤ in", "① the", "④ park"], "①　the",
        [("主語のかたまり", "「公園で走っている女の子」→ **girl ← running in the park**（うしろから説明）。"),
         ("できた文", "**The girl running in the park** is my sister.")],
        [("The running girl in the park にする", "〜ing に語句（in the park）がつくときは名詞のうしろ")])]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
