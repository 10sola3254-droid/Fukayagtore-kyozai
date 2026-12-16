# -*- coding: utf-8 -*-
import os
from tk import *

# No.1〜6 は学力検査と同じ。No.7 だけ（　）の問題がちがう。
G = {}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "y2021g", "d1.py"), encoding="utf-8").read(), G)

no7 = (qhead("大問1 No.7", "会話を聞いて、答えの文の（　）に英語を書く", "各3点（9点）") +
 mondai("ミホと、ロンドン出身の ALT フォード先生の会話を聞いて、(1)〜(3)の答えの文の（　）に英語を書きなさい。<br><span class='en'>"
        "(1) When is Mr. Ford happy? → He is happy when students（　　）in English.<br>"
        "(2) Where does Mr. Ford often go to enjoy bird watching in Japan? → He goes to the（　　）house.<br>"
        "(3) What did Mr. Ford want to be when he was a junior high school student? → He wanted to be（　　）.</span>") +
 yaru("（　）の<b>前とうしろ</b>を先に読み、入る言葉の数を決めてから聞く。学力検査より（　）に入る語が多い。") +
 dougu("me → him、my → his", dt(["", "放送", "答えの文"], [["(1)", "talk to <b>me</b>", "talk to <b class='r'>him</b>"], ["(2)", "near <b>my</b> house", "near <b class='r'>his</b> house"]]) +
  "<p>フォード先生のことを「彼」として書くので、言いかえる。</p>") +
 first("(1) は（　）のうしろが in English、(2) は house。", "(1) は him まで、(2) は near his まで入る。") +
 step(1, "(1) いつうれしい？",
  wg("I'm happy|*when|students|!talk to me|in English.", "うれしい|～とき|生徒が|私に話しかける|英語で", "生徒が英語で話しかけてくれるとうれしい。", "アイム ハピィ|ウェン|ステューデンツ|トーク トゥ ミー|イン イングリッシュ", "Mr. Ford") +
  boxes([("students", "", "fix"), ("talk", "話す", "a"), ("to", "～に", "a"), ("him", "彼に", "a"), ("in English.", "", "fix")])) +
 step(2, "(2) どこへ行く？",
  wg("I often go bird watching|*at the|!lake near my house.", "よくバードウォッチングに行く|～で|家の近くの湖", "家の近くの湖によくバードウォッチングに行く。", "アイ オーフン ゴウ バード ワッチング|アット ザ|レイク ニア マイ ハウス", "Mr. Ford") +
  boxes([("the", "", "fix"), ("lake", "湖", "a"), ("near", "～の近くの", "a"), ("his", "彼の", "a"), ("house.", "", "fix")])) +
 step(3, "(3) 中学生のとき、何になりたかった？",
  wg("I wanted to be|!a doctor,|*then.", "～になりたかった|医者に|そのころ", "そのころは医者になりたかった。", "アイ ワンティッド トゥ ビー|ア ダクタァ|ゼン", "Mr. Ford") +
  boxes([("wanted to be", "", "fix"), ("a", "1人の", "a"), ("doctor", "医者", "a")])) +
 kotae("(1) talk to him　(2) lake near his　(3) a doctor") +
 machi(["(1) を talk to me と書く。→ 答えの文は「彼」の話なので him。", "(2) を lake near my と書く。→ his。", "(3) を a teacher。→ それは高校生のとき。"]))

CARDS = G["CARDS"][:-1] + [no7]
