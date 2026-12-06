# -*- coding: utf-8 -*-
# 類題プリント 2026年度 第2回 英語 大問F（長文読解：説明文）
from etool import *

META = EMETA(2026, 2, "F", "長文読解（説明文）")
U = "長文読解"

QA1 = QA(1, "質問のキーワードを本文で探す（日本語の質問）", "キーワードに印",
         PSG("", ["The first Olympic Games of modern times were held in Athens in 1896. About 240 athletes joined them. "
                  "The next Games were held in Paris in 1900. Women joined the Olympics for the first time there."]),
         [("", "女性が初めてオリンピックに参加したのはどこか。" + CH("アテネ", "パリ", "ロンドン", "東京", cols=4))], space=8)
AA1 = AP(U, "A 型の確認①", "質問のキーワードを本文で探す", "女性が初めて参加したのはどこか", "②　パリ",
  [("キーワードを英語にして探す", "「女性」＝ **Women**、「初めて」＝ **for the first time**。"),
   ("その文の「そこ（there）」を前にもどって確かめる", "Women joined … for the first time **there**. → there ＝ 前の文の **Paris**。")],
  miss=[("最初に出てくる Athens を選ぶ", "there が指す場所は、すぐ前の文の Paris")])

QA2 = QA(2, "「〜のほかに大切なこと」は but・also の後ろ", "not only・but also に印",
         PSG("", ["In sports, winning is important. But many players say that enjoying the game with friends is also important."]),
         [("", "勝つことのほかに大切なこととして書かれているものを選びなさい。"
               + CH("Practicing every day", "Enjoying the game with friends", "Buying good shoes", "Watching games on TV", cols=2))], space=8)
AA2 = AP(U, "A 型の確認②", "「〜のほかに大切なこと」は but・also の後ろ", "勝つことのほかに大切なこと", "②",
  [("but と also に印", "winning is important. **But** … enjoying the game with friends is **also** important."),
   ("also ＝「〜も」", "「勝つこと」のほかに「も」大切 → 友だちと試合を楽しむこと。")],
  miss=[("① を選ぶ", "本文に書いていない。常識ではなく本文で選ぶ")])

PASS = PSG("", [
 "The Paralympic Games are a big international sports event for athletes with disabilities. "
 "They are held every four years, right after the Olympic Games, in the same city. The most recent Summer Paralympics were held in Paris in 2024.",
 "The first Paralympic Games were held in Rome in 1960. About 400 athletes from 23 countries took part. "
 "Today, more than 4,000 athletes from all over the world join the Games.",
 "One of the most exciting things about the Paralympics is that athletes use their own ways to play sports. "
 "For example, in wheelchair basketball, players move their wheelchairs very fast and pass the ball. "
 "In blind football, players listen to the sound of a ball with a bell inside it.",
 "The Games also have (A) <u>some special rules and ideas</u>. Runners who cannot see well run with a guide runner, and the two people are tied together by a short rope. "
 "In swimming, a staff member touches the swimmer's head with a long stick to tell them that the wall is near. "
 "Some sports also use special balls that make sounds.",
 "For the athletes, winning a medal is a big goal. But many of them say that showing their best to the world is also important. "
 "The Paralympics show people that everyone has the power to try new things. So, when you watch the Games, ( ).",
 ], note="〔注〕disability 障がい／take part 参加する／wheelchair 車いす／blind 目の見えない／guide runner 伴走者／tie 結ぶ")
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS
items = [
 RQ(U, "(1)", "最近の大会が開かれた都市", "最近の夏のパラリンピックが行われたのはどこか。", ["ローマ", "東京", "パリ", "ロンドン"], 3,
    "第1段落：The most recent Summer Paralympics were held in **Paris** in 2024.",
    [("", "最初の大会（1960年）"), ("", "本文にない"), ("", "most recent ＝ いちばん最近"), ("", "本文にない")], cols=4),
 RQ(U, "(2)", "最もわくわくすることの1つ", "パラリンピックで最もわくわくすることの1つとして挙げられていることは何か。",
    ["4年に1度開かれること", "選手が自分たちのやり方でスポーツをすること", "4,000人以上の選手が参加すること", "オリンピックと同じ都市で開かれること"], 2,
    "第3段落：**One of the most exciting things** about the Paralympics is that athletes use **their own ways** to play sports.",
    [("", "本当だが「わくわくすること」ではない"), ("", "One of the most exciting things のあとと同じ"), ("", "本当だが「わくわくすること」ではない"), ("", "本当だが「わくわくすること」ではない")]),
 RQ(U, "(3)", "下線部に当てはまらないもの", "下線部(A)の内容に<b>当てはまらない</b>ものを選びなさい。",
    ["目の見えにくい選手が伴走者とロープで結ばれて走る", "水泳で、スタッフが長い棒で選手の頭にふれて壁が近いことを知らせる",
     "音の出る特別なボールを使う競技がある", "車いすの選手は試合の前に必ず休む時間がある"], 4,
    "第4段落に書かれていることを3つ探す：伴走者とロープ・長い棒で頭にふれる・音の出るボール。**ないもの**が答え。",
    [("", "a guide runner … tied together by a short rope"), ("", "touches the swimmer's head with a long stick"), ("", "special balls that make sounds"), ("", "どこにも書いていない")]),
 RQ(U, "(4)", "メダルのほかに大切なこと", "選手たちにとって、メダルをとることのほかに大切なことは何か。",
    ["Making a lot of money", "Showing their best to the world", "Visiting many countries", "Making new rules"], 2,
    "第5段落：winning a medal is a big goal. **But** … showing their best to the world is **also** important.",
    [("お金をかせぐこと", "書いていない"), ("世界に自分のベストを見せること", "but … also の後ろ"), ("多くの国を訪れること", "書いていない"), ("新しいルールを作ること", "書いていない")], cols=2),
 RQ(U, "(5)", "最後の（　）", "（　）に当てはまるのは次のどれか。",
    ["please watch only the strongest team", "please cheer for all the athletes who try hard", "you should buy tickets early", "you can play blind football at home"], 2,
    "前の文「パラリンピックは、だれにでも新しいことに挑戦する力があることを示す」→ **So**（だから）見るときは「がんばる選手全員を応援して」。",
    [("いちばん強いチームだけを見て", "「だれにでも挑戦する力」と反対"), ("がんばるすべての選手を応援して", "挑戦する力 → 全員を応援"),
     ("チケットを早く買うべき", "話に合わない"), ("家でブラインドサッカーができる", "話に合わない")], cols=1),
 RQ(U, "(6)", "本文のタイトル", "本文のタイトルとして最もふさわしいものを選びなさい。",
    ["The History of Rome", "How to Play Wheelchair Basketball", "The Paralympics: Sports for Everyone", "The Rules of Swimming"], 3,
    "段落の話題：①パラリンピックとは　②歴史　③わくわくすること　④特別なルール　⑤大切なこと。全部「パラリンピック」の話。",
    [("ローマの歴史", "第2段落に地名が出るだけ"), ("車いすバスケのやり方", "第3段落の例だけ"), ("パラリンピック：みんなのスポーツ", "全部の段落に関係"), ("水泳のルール", "第4段落の例だけ")], cols=1),
]
JP = ["パラリンピックは、障がいのある選手のための大きな国際スポーツ大会だ。4年に1度、オリンピックのすぐあとに同じ都市で開かれる。いちばん最近の夏のパラリンピックは、2024年にパリで開かれた。",
      "最初のパラリンピックは1960年にローマで開かれた。23か国から約400人の選手が参加した。今では、世界中から4,000人以上の選手が大会に参加する。",
      "パラリンピックで最もわくわくすることの1つは、選手たちが自分たちのやり方でスポーツをすることだ。たとえば、車いすバスケットボールでは、選手が車いすをとても速く動かしてボールをパスする。ブラインドサッカーでは、選手は中に鈴の入ったボールの音を聞く。",
      "大会には特別なルールや工夫もある。目がよく見えないランナーは伴走者といっしょに走り、2人は短いロープで結ばれている。水泳では、壁が近いことを知らせるために、スタッフが長い棒で選手の頭にふれる。音の出る特別なボールを使う競技もある。",
      "選手たちにとって、メダルをとることは大きな目標だ。しかし多くの選手は、世界に自分のベストを見せることも大切だと言う。パラリンピックは、だれにでも新しいことに挑戦する力があることを人々に示している。だから大会を見るときは、がんばるすべての選手を応援してほしい。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（説明文）", LEAD, items, JP, None)
