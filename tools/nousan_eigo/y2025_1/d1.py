# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "男の人はどうやってボブの家に行くか", "How ＝ <b>方法</b>。by ～ ／ on foot", "1"),
    (2, "女の子は昨夜何時間ねたか", "How long ＝ <b>長さ</b>。～ hours", "2"),
    (3, "正しいもの（どこで何をするか）", "<b>午前</b>と<b>午後</b>の場所", "3"),
    (4, "男の子はあしたの朝何時に家を出るか", "時刻。最後に決まった時刻", "4"),
])

T = lt([
    ("1", "How will the man go to Bob's house?", "男の人はどうやってボブの家に行くか。",
     [("①", "By bike.", "自転車で"), ("②", "By bus.", "バスで"), ("③", "By car.", "車で"), ("④", "On foot.", "歩いて")], "③",
     "How ＝「どうやって」。乗り物の語（bike ／ bus ／ car ／ walk）を全部メモし、<b>最後に決まった行き方</b>を選ぶ。"),
    ("2", "How long did the girl sleep last night?", "女の子は昨夜どれくらいねたか。",
     [("①", "For two hours.", "2時間"), ("②", "For four hours.", "4時間"), ("③", "For five hours.", "5時間"), ("④", "For six hours.", "6時間")], "②",
     "How long ＝「どれくらいの長さ」。<b>ねた時刻と起きた時刻</b>から計算することもある。数字はすべてメモする。"),
    ("3", "Which is true?", "正しいものはどれか。",
     [("①", "They will meet at a café in the morning and eat lunch there.", "午前にカフェで会い、そこで昼食"), ("②", "They will study and eat lunch at the city library.", "市の図書館で勉強し昼食"),
      ("③", "They will study at a café all day.", "1日中カフェで勉強"), ("④", "They will study at the city library in the morning and at a café in the afternoon.", "午前は図書館、午後はカフェで勉強")], "④",
     "選択肢のちがいは<b>場所（library ／ café）</b>と<b>時（morning ／ afternoon ／ all day）</b>。表にしてメモする。"),
    ("4", "What time will the boy leave home tomorrow morning?", "男の子はあしたの朝何時に家を出るか。",
     [("①", "At 7:20.", "7時20分"), ("②", "At 7:30.", "7時30分"), ("③", "At 7:40.", "7時40分"), ("④", "At 7:50.", "7時50分")], "①",
     "時刻がいくつか出ても、<b>家を出る（leave home）</b>時刻を選ぶ。「～分前に」など計算させる言い方にも注意。"),
])

D1 = dict(n=1, title="対話を聞いて答える（リスニング）", pt="", head=ASK + NOLIS + T, qs=[])
