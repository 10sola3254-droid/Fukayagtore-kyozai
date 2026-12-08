# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "サクラについて正しいもの", "サクラの<b>スポーツ</b>・<b>家族</b>・<b>何年の知り合い</b>か", "1"),
    (2, "女の人はいくら払うか", "値段 ＋ <b>割引</b>・<b>何個</b>の計算", "2"),
    (3, "電車は何時に出るか", "時刻。<b>おくれ</b>などの変更に注意", "3"),
    (4, "女の人が知りたがっていること", "wonder ＝ ～かなと思う。<b>How</b> の後ろ", "4"),
])

T = lt([
    ("1", "Which is true about Sakura?", "サクラについて正しいのはどれか。",
     [("①", "She has known Lucas for ten years.", "ルーカスと10年来の知り合い"), ("②", "She is Laura's sister.", "ローラの姉（妹）"),
      ("③", "She likes playing tennis.", "テニスをするのが好き"), ("④", "She sometimes plays basketball.", "ときどきバスケットボールをする")], "③",
     "Which is true ＝ 正しいもの。選択肢の<b>ちがい</b>（10年・姉妹・テニス・バスケ）をメモし、<b>サクラ</b>のことか<b>ほかの人</b>のことかを分ける。"),
    ("2", "How much will the woman pay?", "女の人はいくら払うか。",
     [("①", "$10.", "10ドル"), ("②", "$12.", "12ドル"), ("③", "$16.", "16ドル"), ("④", "$20.", "20ドル")], "③",
     "How much ＝ 値段。<b>1つの値段・個数・割引</b>を聞き、自分で計算する。最初に聞こえた数字がそのまま答えとは限らない。"),
    ("3", "What time will the train leave?", "電車は何時に出発するか。",
     [("①", "At 9:00.", "9時"), ("②", "At 9:10.", "9時10分"), ("③", "At 9:20.", "9時20分"), ("④", "At 9:30.", "9時30分")], "④",
     "時刻が2つ以上出たら、<b>late ／ delayed（おくれる）</b>など変更の言葉のあとの時刻を選ぶ。"),
    ("4", "What does the woman wonder about?", "女の人は何について知りたいと思っているか。",
     [("①", "How people will find the books they want.", "ほしい本をどうやって見つけるか"), ("②", "How people will get to the new library.", "新しい図書館へどうやって行くか"),
      ("③", "How people will read the local newspaper.", "地元の新聞をどうやって読むか"), ("④", "How people will use the library's computers.", "図書館のコンピューターをどう使うか")], "①",
     "wonder ＝「～かなと思う」。選択肢は全部 How people will ～。<b>find books ／ get to ／ newspaper ／ computers</b> のどれかを聞く。"),
])

D1 = dict(n=1, title="対話を聞いて答える（リスニング）", pt="", head=ASK + NOLIS + T, qs=[])
