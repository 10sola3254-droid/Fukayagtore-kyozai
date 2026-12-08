# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "ボブの家族はなぜ電車で熊本へ行ったか", "Why ＝ <b>理由</b>。because のあと", "1"),
    (2, "ジェシカはこのあと何をするか", "What … do next ＝ <b>次にすること</b>", "2"),
    (3, "決勝戦は何時に始まるか", "時刻。<b>変更</b>されたら新しい時刻", "3"),
    (4, "女の子はスカーフにいくら払うか", "値段 ＋ <b>割引</b>（off）の計算", "4"),
])

T = lt([
    ("1", "Why did Bob and his family go to Kumamoto by train?", "ボブと家族はなぜ電車で熊本へ行ったのか。",
     [("①", "Because Bob likes to ride trains.", "ボブが電車に乗るのが好きだから"), ("②", "Because Bob's father doesn't like planes.", "父が飛行機をきらいだから"),
      ("③", "Because Bob's grandmother likes hot springs.", "祖母が温泉好きだから"), ("④", "Because it only takes two hours to get there.", "2時間しかかからないから")], "②",
     "Why ＝「なぜ」。選択肢は全部 Because ～。<b>だれが何を好き・きらい</b>かを聞き分ける。"),
    ("2", "What will Jessica do next?", "ジェシカは次に何をするか。",
     [("①", "She will call Ken in half an hour.", "30分後にケンに電話する"), ("②", "She will call Ken's mother.", "ケンの母に電話する"),
      ("③", "She will go to a supermarket.", "スーパーに行く"), ("④", "She will wait for a phone call from Ken.", "ケンからの電話を待つ")], "④",
     "do next ＝「次にすること」。会話の<b>最後のやりとり</b>で決まることが多い。call する側か待つ側かに注意。"),
    ("3", "What time will the final game start?", "決勝戦は何時に始まるか。",
     [("①", "2:20", "two twenty"), ("②", "2:40", "two forty"), ("③", "3:00", "three o'clock"), ("④", "3:10", "three ten")], "③",
     "時刻がいくつか出ても、<b>final game（決勝）</b>の始まる時刻を選ぶ。おくれる・早まるの言葉にも注意。"),
    ("4", "How much will the girl pay for the scarf?", "女の子はスカーフにいくら払うか。",
     [("①", "2,500 yen.", "2,500円"), ("②", "3,000 yen.", "3,000円"), ("③", "4,000 yen.", "4,000円"), ("④", "4,800 yen.", "4,800円")], "③",
     "How much ＝ 値段。<b>もとの値段</b>と <b>～ yen off ／ ～% off</b>（割引）を聞き、自分で計算する。"),
])

D1 = dict(n=1, title="対話を聞いて答える（リスニング）", pt="", head=ASK + NOLIS + T, qs=[])
