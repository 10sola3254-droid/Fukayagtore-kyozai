# -*- coding: utf-8 -*-
import os
from tk import *

# No.1〜6 は学力検査と同じ。No.7 だけ（　）の問題がちがう。
G = {}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "y2023g", "d1.py"), encoding="utf-8").read(), G)

no7 = (qhead("大問1 No.7", "会話を聞いて、答えの文の（　）に英語を書く", "各3点（9点）") +
 mondai("Tomoki と Alice の会話を聞いて、(1)〜(3)の答えの文の（　）に英語を書きなさい。<br><span class='en'>"
        "(1) What did Alice ask Tomoki when he showed the pictures to her? → She（　　）the man in the pictures was.<br>"
        "(2) How long did Tomoki and his friend, David, talk on the bus? → They kept talking until Tomoki（　　）the bus.<br>"
        "(3) Why did Alice feel that Tomoki's experience in the U.S. was wonderful? → Because she felt the word \"Konnichiwa\" created a（　　）Tomoki and David.</span>") +
 yaru("（　）の<b>前とうしろ</b>を先に読み、入る言葉の形を決めてから聞く。") +
 dougu("（　）に入る言葉の形", dt(["", "前後", "入る言葉"], [["(1)", "She（　）the man … was.", "<b>asked who</b>（だれか たずねた）"], ["(2)", "until Tomoki（　）the bus", "<b>バスを降りた</b>（過去の形）"], ["(3)", "created a（　）Tomoki and David", "<b>名詞＋between</b>（～の間に）"]])) +
 first("放送の前に、3つの答えの文を読んでおく。", "（　）のうしろの was・the bus・Tomoki and David が、入る言葉のヒント。") +
 step(1, "(1) Alice がたずねたこと",
  wg("Wait,|!who|is this man, Tomoki?", "待って|だれ|この男の人は、トモキ", "待って、この男の人はだれ？", "ウェイト|フー|イズ ズィス マン トモキ", "Alice") +
  "<p>「だれか」をたずねた → <b>asked who</b>。うしろに the man … was があるので who のあとは主語＋動詞の順。</p>" +
  boxes([("She", "", "fix"), ("asked", "たずねた", "a"), ("who", "だれか", "a"), ("the man in the pictures was.", "", "fix")])) +
 step(2, "(2) いつまで話した？",
  wg("we started talking|*until|!I got off|the bus.", "話し始めた|～まで|ぼくが降りる|バスを", "ぼくがバスを降りるまで話した。", "ウィ スターティッド トーキング|アンティル|アイ ガット オフ|ザ バス", "Tomoki") +
  boxes([("until Tomoki", "", "fix"), ("got", "", "a"), ("off", "降りた", "a"), ("the bus.", "", "fix")])) +
 step(3, "(3) こんにちは が生んだもの",
  wg("\"Konnichiwa\"|created|!a friendship|!between|you and him!", "こんにちは が|生んだ|友情を|～の間に|あなたと彼", "「こんにちは」があなたと彼の間に友情を生んだ！", "コンニチワ|クリエイティッド|ア フレンドシップ|ビトウィーン|ユー アンド ヒム", "Alice") +
  boxes([("created a", "", "fix"), ("friendship", "友情", "a"), ("between", "～の間に", "a"), ("Tomoki and David.", "", "fix")])) +
 kotae("(1) asked who　(2) got off　(3) friendship between",
       ["(1) She（ <span class='r'>asked who</span> ）the man in the pictures was.", "(2) … until Tomoki（ <span class='r'>got off</span> ）the bus.", "(3) … created a（ <span class='r'>friendship between</span> ）Tomoki and David."]) +
 machi(["(1) asked who is と書く。→ うしろに was があるので is はいらない。", "(2) get off と書く。→ 過去の話なので got off。", "(3) friendship だけ書く。→ between（～の間に）が必要。"]))

CARDS = G["CARDS"][:-1] + [no7]
