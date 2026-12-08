# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "女の子はなぜ疲れているか", "Why ＝ <b>理由</b>。because のあと", "1"),
    (2, "2人はどこで会うか", "Where ＝ <b>場所</b>。最後に決まった場所", "2"),
    (3, "男の人のお母さんの誕生日はいつか", "月（January ／ December）と日付", "3"),
    (4, "京都行きの急行は何時に出るか", "express（急行）の時刻。<b>-teen</b> と <b>-ty</b>", "4"),
])

T = lt([
    ("1", "Why is the girl tired?", "女の子はなぜ疲れているのか。",
     [("①", "She didn't eat dinner.", "夕食を食べなかった"), ("②", "She didn't sleep well.", "よく眠れなかった"),
      ("③", "She had to help her sister.", "妹（姉）を手伝わなければならなかった"), ("④", "She studied late.", "おそくまで勉強した")], "②",
     "Why ＝「なぜ」。<b>because</b> や「～だから」のあとを聞く。sleep ／ dinner ／ sister ／ studied のどれが理由として出るか。"),
    ("2", "Where will they meet?", "2人はどこで会うか。",
     [("①", "At Bob's house.", "ボブの家で"), ("②", "At Mary's house.", "メアリーの家で"),
      ("③", "At the post office.", "郵便局で"), ("④", "At the station.", "駅で")], "④",
     "Where ＝「どこで」。場所がいくつか出ても、<b>最後に決まった場所</b>を選ぶ。"),
    ("3", "When is the man's mother's birthday?", "男の人のお母さんの誕生日はいつか。",
     [("①", "January 13.", "1月13日"), ("②", "January 30.", "1月30日"), ("③", "December 22.", "12月22日"), ("④", "December 25.", "12月25日")], "①",
     "<b>月</b>と<b>日</b>の2つを聞く。thirteenth（13日：後ろを強く）と thirtieth（30日：前を強く）の聞き分け。"),
    ("4", "What time does the express train for Kyoto leave?", "京都行きの急行列車は何時に出発するか。",
     [("①", "8:03", "eight oh three"), ("②", "8:57", "eight fifty-seven"), ("③", "9:03", "nine oh three"), ("④", "9:57", "nine fifty-seven")], "②",
     "express（急行）の時刻を聞く。ふつうの電車の時刻も出てきやすいので、<b>どの電車の時刻か</b>をメモで分ける。"),
])

D1 = dict(n=1, title="対話を聞いて答える（リスニング）", pt="", head=ASK + NOLIS + T, qs=[])
