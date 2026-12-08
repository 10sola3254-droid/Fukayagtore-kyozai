# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "ベンはいつおばあさんのお見舞いに行くか", "When ＝ <b>いつ</b>。today ／ in a few days を聞き分ける", "1"),
    (2, "男の人の困っていること（problem）", "「お金」「天気」「家に帰る」「親を待つ」のどれか", "2"),
    (3, "男の人はどの部屋にかばんを運ぶか", "部屋の番号。<b>-teen</b> と <b>-ty</b> の聞き分け", "3"),
    (4, "何時に会って話すか", "時計の絵 ＝ <b>時刻</b>。最後に決まった時刻", "4"),
])

T = lt([
    ("1", "When will Ben visit his grandmother in the hospital?", "ベンはいつ入院中のおばあさんを訪ねるか。",
     [("①", "After he goes to the party.", "パーティーに行ったあと"), ("②", "After school today.", "今日の放課後"),
      ("③", "In a few days.", "数日後"), ("④", "When his grandmother feels better.", "おばあさんの具合がよくなったら")], "②",
     "When ＝「いつ」。<b>today ／ in a few days ／ party</b> のどれが出てくるかを聞く。予定が変わる会話が多いので、<b>最後に決まったこと</b>を答える。"),
    ("2", "What is the man's problem?", "男の人の問題（困っていること）は何か。",
     [("①", "He doesn't have any money.", "お金を持っていない"), ("②", "He doesn't like the weather.", "天気が好きではない"),
      ("③", "He has to go home.", "家に帰らなければならない"), ("④", "He has to wait for his parents.", "両親を待たなければならない")], "①",
     "problem ＝「困っていること」。<b>money ／ weather ／ go home ／ parents</b> のどれが出るかを聞く。"),
    ("3", "Which room will the man take the bags to?", "男の人はどの部屋にかばんを運ぶか。",
     [("①", "715.", "seven fifteen"), ("②", "750.", "seven fifty"), ("③", "913.", "nine thirteen"), ("④", "930.", "nine thirty")], "③",
     "<b>thirteen</b>（サーティーン：後ろを強く）と <b>thirty</b>（サーティ：前を強く）を聞き分ける。メモに数字を書きながら聞く。"),
    ("4", "What time will they meet to talk?", "2人は何時に会って話すか。",
     [("①", "（時計）9時", ""), ("②", "（時計）11時", ""), ("③", "（時計）3時", ""), ("④", "（時計）5時", "")], "②",
     "時計の絵 ＝ 時刻の問題。会話にいくつか時刻が出ても、<b>最後に2人が決めた時刻</b>を選ぶ。"),
])

D1 = dict(n=1, title="対話を聞いて答える（リスニング）", pt="", head=ASK + NOLIS + T, qs=[])
