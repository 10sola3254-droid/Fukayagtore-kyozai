# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "2人はどこで話しているか", "Where ＝ <b>場所</b>。borrow ／ return などの言葉", "1"),
    (2, "ルーシーは今だれのコンピューターを使っているか", "Whose ＝ <b>だれの</b>。<b>now</b>（今）", "2"),
    (3, "彼女の電車は何時に出るか", "時刻。<b>fifteen</b> ／ <b>fifty</b> の聞き分け", "3"),
    (4, "2人はおもに何について話しているか", "mainly ＝ 話の<b>中心</b>", "4"),
])

T = lt([
    ("1", "Where are they talking?", "2人はどこで話しているか。",
     [("①", "At a bookstore.", "書店で"), ("②", "At a department store.", "デパートで"), ("③", "At a library.", "図書館で"), ("④", "At a museum.", "博物館で")], "③",
     "場所の名前は会話に出ないことが多い。本の話なら <b>buy</b>（買う：書店）か <b>borrow ／ return</b>（借りる・返す：図書館）かで決める。"),
    ("2", "Whose computer is Lucy using now?", "ルーシーは今だれのコンピューターを使っているか。",
     [("①", "Her father's.", "父の"), ("②", "Her mother's.", "母の"), ("③", "Her own.", "自分の"), ("④", "Her sister's.", "姉（妹）の")], "④",
     "Whose ＝「だれの」。<b>now</b> がポイント。「いつもは～の」「こわれた」などのあと、<b>今</b>使っているものを聞き取る。"),
    ("3", "What time does her train leave?", "彼女の電車は何時に出発するか。",
     [("①", "At 7:15.", "seven fifteen"), ("②", "At 7:20.", "seven twenty"), ("③", "At 7:50.", "seven fifty"), ("④", "At 7:55.", "seven fifty-five")], "②",
     "<b>fifteen</b>（後ろを強く）と <b>fifty</b>（前を強く）の聞き分け。「～分前に出る」などの計算にも注意。"),
    ("4", "What are they mainly talking about?", "2人はおもに何について話しているか。",
     [("①", "Baseball players they like.", "好きな野球選手"), ("②", "How to get baseball tickets.", "野球のチケットの手に入れ方"),
      ("③", "The man's plans for the summer.", "男の人の夏の予定"), ("④", "The man's uncle in Seattle.", "シアトルにいる男の人のおじ")], "③",
     "mainly ＝「おもに」。1つの言葉（baseball ／ uncle）ではなく、<b>会話全体</b>が何の話かで決める。"),
])

D1 = dict(n=1, title="対話を聞いて答える（リスニング）", pt="", head=ASK + NOLIS + T, qs=[])
