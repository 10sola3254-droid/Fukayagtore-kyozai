# -*- coding: utf-8 -*-
# 類題プリント 2026年度 第2回 英語 大問D（並べかえ：4番目の語（句））
from etool import *

META = EMETA(2026, 2, "D", "並べかえ（4番目の語）")
U = "並べかえ"

QA1 = QA(1, "動詞 ＋ 人 ＋ to 〜 / 人 ＋ もの", "動詞のあとの順番",
         "日本文に合うように（　）内の語句を並べかえなさい。",
         [("(1)", "私はあなたに来てほしい。<br>I (you / to / want / come)."),
          ("(2)", "その写真を私に見せてください。<br>Please (me / the picture / show).")], space=14)
AA1 = AP(U, "A 型の確認①", "動詞 ＋ 人 ＋ to 〜 / 人 ＋ もの", "(1) 私はあなたに来てほしい。　(2) その写真を私に見せて。",
  "(1) want you to come　(2) show me the picture",
  [("形",
    TABLE(["形", "意味", "例"], [["want ＋ 人 ＋ to 〜", "人に〜してほしい", "want **you** to come"],
                                ["show / give / tell ＋ 人 ＋ もの", "人にものを見せる・あげる・伝える", "show **me** the picture"]])),
   ("並べた順", [order(["want", "you", "to", "come"]), order(["show", "me", "the picture"])])],
  miss=[("want to come you にする", "人は want のすぐあと"), ("show the picture me にする", "「人 → もの」の順")])

QA2 = QA(2, "比べる形・たずね方のかたまり", "決まったかたまりを先に作る",
         "日本文に合うように（　）内の語句を並べかえなさい。",
         [("(1)", "私は兄ほど背が高くない。<br>I am (as / not / tall / as) my brother."),
          ("(2)", "駅への行き方を教えてくれませんか。<br>Could you (the way / me / tell / to) the station?")], space=14)
AA2 = AP(U, "A 型の確認②", "比べる形・たずね方のかたまり", "(1) 兄ほど背が高くない　(2) 駅への行き方", "(1) not as tall as　(2) tell me the way to",
  [("かたまり", ["not as 〜 as …（…ほど〜ない）", "tell ＋ 人 ＋ the way to 〜（人に〜への道を教える）"]),
   ("並べた順", [order(["not", "as", "tall", "as"]), order(["tell", "me", "the way", "to"])])],
  miss=[("as not tall as にする", "not は be動詞のすぐあと → am not as 〜 as")])

LEAD = ("次の日本文の意味を表すように（　）内の語（句）を並べかえたとき、（　）内で<b>4番目</b>に来る語（句）を選び、番号で答えなさい。"
        "ただし、文頭に来る語も小文字で示してある。")
QS = [("(1)", "私はあなたにこの箱を運んでほしいのですが。<br>I (　).<br>〔① to　② this　③ you　④ want　⑤ carry　⑥ box〕"),
      ("(2)", "これは私の父が撮った写真です。<br>This (　).<br>〔① taken　② is　③ picture　④ by　⑤ my father　⑥ the〕"),
      ("(3)", "私に何か冷たい飲み物を持ってきてください。<br>Please (　).<br>〔① cold　② bring　③ to　④ me　⑤ something　⑥ drink〕"),
      ("(4)", "この山はあの山ほど高くありません。<br>This (　) one.<br>〔① as　② high　③ mountain　④ isn't　⑤ as　⑥ that〕"),
      ("(5)", "図書館への行き方を教えてくれませんか。<br>(　) the library?<br>〔① you　② me　③ could　④ tell　⑤ the way　⑥ to〕")]
QB1 = QB("並べかえ（4番目の語）", LEAD, QS, space=12)

def DA(no, title, jp, w, a, steps, miss, cont=True):
    return AP(U, f"B 類題{no}", title, jp, a, steps + [("並べた順（4番目が答え）", order(w))], miss=miss, cont=cont)

B = [DA("(1)", "want ＋ 人 ＋ to 〜", "私はあなたにこの箱を運んでほしい。I (　).", ["④ want", "③ you", "① to", "⑤ carry", "② this", "⑥ box"], "⑤　carry",
        [("形", "「人に〜してほしい」→ **want ＋ 人 ＋ to ＋ 動詞の原形**。"), ("できた文", "I **want you to carry this box**.")],
        [("want to carry you にする", "人（you）は want のすぐあと")], cont=False),
     DA("(2)", "名詞 ← 過去分詞のかたまり", "これは私の父が撮った写真です。This (　).", ["② is", "⑥ the", "③ picture", "① taken", "④ by", "⑤ my father"], "①　taken",
        [("骨組み", "This is the picture.（これは写真です）"), ("後ろから説明", "「父が撮った」→「父によって撮られた」**taken by my father** を the picture の後ろに。"),
         ("できた文", "This **is the picture taken by my father**.")],
        [("taken を the picture の前に置く", "2語以上の説明は名詞の後ろ")]),
     DA("(3)", "give/bring ＋ 人 ＋ something 〜 to …", "私に何か冷たい飲み物を持ってきて。Please (　).", ["② bring", "④ me", "⑤ something", "① cold", "③ to", "⑥ drink"], "①　cold",
        [("形", "bring ＋ 人 ＋ もの（人にものを持ってくる）。"), ("something ＋ 形容詞 ＋ to 〜", "「何か冷たい飲み物」→ **something cold to drink**（形容詞は something の後ろ）。"),
         ("できた文", "Please **bring me something cold to drink**.")],
        [("cold something にする", "-thing の語は形容詞を後ろに置く")]),
     DA("(4)", "not as 〜 as …", "この山はあの山ほど高くない。This (　) one.", ["③ mountain", "④ isn't", "① as", "② high", "⑤ as", "⑥ that"], "②　high",
        [("形", "「…ほど〜ない」→ **not as 〜 as …**。"), ("できた文", "This **mountain isn't as high as** that one.")],
        [("as を2つ続けて置く", "as ＋ 形容詞 ＋ as の形")]),
     DA("(5)", "Could you tell me the way to 〜?", "図書館への行き方を教えてくれませんか。(　) the library?", ["③ could", "① you", "④ tell", "② me", "⑤ the way", "⑥ to"], "②　me",
        [("形", "Could you 〜?（〜してくれませんか）＋ tell ＋ 人 ＋ the way to 〜。"), ("できた文", "**Could you tell me the way to** the library?")],
        [("文頭を you にする", "たのむ文は Could you 〜? で始める")])]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
