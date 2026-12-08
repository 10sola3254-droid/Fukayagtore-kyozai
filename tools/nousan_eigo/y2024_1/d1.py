# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "2人はどこで話しているか", "Where ＝ <b>場所</b>。店員・品物の言葉から決める", "1"),
    (2, "2人の問題（困っていること）は何か", "problem ＝ 困っていること", "2"),
    (3, "男の人はなぜ病院へ行ったか", "Why ＝ <b>理由</b>（To ～ ＝ ～するため）", "3"),
    (4, "2人は何について話しているか", "話の<b>中心</b>（だれが・どこで）", "4"),
])

T = lt([
    ("1", "Where are they talking?", "2人はどこで話しているか。",
     [("①", "At a food store.", "食料品店で"), ("②", "At a library.", "図書館で"), ("③", "At a shoe store.", "くつ屋で"), ("④", "At a theater.", "劇場で")], "③",
     "場所の名前は会話に出ないことが多い。<b>size ／ try on ／ borrow</b> など、その場所でよく使う言葉から決める。"),
    ("2", "What is their problem?", "2人の問題は何か。",
     [("①", "The bank is crowded.", "銀行がこんでいる"), ("②", "The man forgot his promise.", "男の人が約束を忘れた"),
      ("③", "The restaurant is closed.", "レストランが閉まっている"), ("④", "They are waiting at different places.", "ちがう場所で待っている")], "④",
     "problem ＝ 困っていること。電話の会話なら「<b>今どこにいるか</b>」を2人とも聞き取る。"),
    ("3", "Why did the man go to the hospital?", "男の人はなぜ病院へ行ったのか。",
     [("①", "To do volunteer work.", "ボランティアをするため"), ("②", "To play soccer.", "サッカーをするため"),
      ("③", "To see a doctor.", "診察を受けるため"), ("④", "To see his brother.", "兄（弟）に会うため")], "④",
     "選択肢は To ～（～するため）。病院 ＝ 自分が病気とは限らない。<b>だれのために</b>行ったかを聞く。"),
    ("4", "What are they talking about?", "2人は何について話しているか。",
     [("①", "A letter Nancy wrote.", "ナンシーが書いた手紙"), ("②", "A university in Japan.", "日本の大学"),
      ("③", "Nancy's friend coming to Japan.", "日本に来るナンシーの友だち"), ("④", "Nancy's stay in New Zealand.", "ナンシーのニュージーランド滞在")], "③",
     "What … talking about ＝ 話の中心。<b>だれが・どこへ</b>（Nancy か friend か、Japan か New Zealand か）を聞き分ける。"),
])

D1 = dict(n=1, title="対話を聞いて答える（リスニング）", pt="", head=ASK + NOLIS + T, qs=[])
