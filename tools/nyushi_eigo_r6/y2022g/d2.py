# -*- coding: utf-8 -*-
from core import *

ASK2 = asklist([
    (1, "案内の空欄 A・B・C に入る英語1語（メモの日本語を英語に）", "メモの同じ行の日本語"),
    (2, "空欄 D に入る3語以上（買い物のためのバッグを持ってきてください）", "Please のあとは動詞の原形"),
])

W2 = words([
    ("flea market", "フリー マーケット", "フリーマーケット"), ("enjoy", "インヂョイ", "楽しむ"), ("kind", "カインド", "種類"),
    ("used", "ユーズド", "中古の"), ("dish", "ディッシュ", "皿・食器"), ("chance", "チャンス", "機会"),
    ("June", "ヂューン", "6月"), ("Saturday", "サタデイ", "土曜日"), ("place", "プレイス", "場所"),
    ("bring", "ブリング", "持ってくる"), ("bag", "バッグ", "バッグ・ふくろ"), ("shopping", "シャピング", "買い物"),
])

MEMO = ('<div class="prob" style="background:#fff"><span class="l" style="background:#C07000">日本語のメモ</span><b>けやき街フリーマーケット</b><br>'
        'けやき街フリーマーケットに来て<span class="mk" style="background:#FFF2A3">楽しんで</span>ください！<br>'
        'たくさんの<span class="mk" style="background:#FFF2A3">種類</span>の中古の本，CD，DVD や食器などがあります。<br>'
        '何かいいものをみつける絶好の機会です。<br>'
        '1　日時：<span class="mk" style="background:#FFF2A3">6月</span>18日（土）　午前9時～午後5時<br>'
        '2　会場：けやき街ファミリー公園　けやき駅からバスで10分<br>'
        '<span class="mk" style="background:#CFE4FF">買い物のためのバッグを持ってきてください。</span></div>')

P2 = passage("英語の案内（メモと同じ順に並んでいる）",
 sl("Keyaki Town Flea Market", "けやき街フリーマーケット") +
 sl("[[1:Come and【 A 】 / the Keyaki Town Flea Market!]]", "来て【A】ください / けやき街フリーマーケットを！") +
 sl("[[1:There will be many【 B 】 / of used books, CDs, DVDs and dishes.]]", "たくさんの【B】があります / 中古の本、CD、DVD、食器の。") +
 sl("It's a great chance / to find something nice.", "絶好の機会です / 何かいいものを見つける。") +
 sl("[[1:1 Time and Date: / From 9 a.m. to 5 p.m. / on Saturday,【 C 】18]]", "1 日時： / 午前9時から午後5時まで / 【C】18日（土）") +
 sl("2 Place: Keyaki Town Family Park / 10 minutes from Keyaki Station by bus", "2 会場：けやき街ファミリー公園 / けやき駅からバスで10分") +
 sl("[[2:Please【 D 】 / for shopping.]]", "【D】ください / 買い物のための。"),
 how="メモの日本語の行と、案内の英語の行が1対1で対応しています。")

q1 = qcard(2, "問1", "各3点", "メモをもとに、空欄に英語1語を書く",
 prob("〔日本語のメモ〕をもとに、空欄 A ～ C にあてはまる適切な1語を、それぞれ英語で書きなさい。なお、空欄 A ～ C には省略した形や数字は使わないものとします。") +
 askline("A・B・C の場所にあたる日本語を、メモの<b>同じ行</b>から見つけて英語にする。") +
 link(1, [("Come and【 A 】the … Flea Market!", "来て＿ください", "来て楽しんでください", "enjoy", "→", "案内", "メモ"),
          ("many【 B 】of used books …", "たくさんの＿の中古の本", "たくさんの種類の中古の本", "kinds", "→", "案内", "メモ"),
          ("Saturday,【 C 】18", "土曜日、＿18日", "6月18日（土）", "June", "→", "案内", "メモ")]) +
 bub("A は「来て<b>楽しんで</b>」→ Come and <b>enjoy</b>。B は many のあとなので<b>複数形 kinds</b>（many kinds of ～＝たくさんの種類の～）。C は「<b>6月</b>」→ June（大文字で始める）。") +
 grp(ans("A enjoy　B kinds　C June"), touan("この形で書けば各3点", "A <span class='fill'>enjoy</span>　B <span class='fill'>kinds</span>（s をつける）　C <span class='fill'>June</span>（大文字の J で始める）")) +
 gen([("kind", "kinds", "many のあとの名詞は複数形"),
      ("june ／ July", "June", "月の名前は大文字。July は7月"),
      ("6 ／ Jun.", "June", "数字・省略形は条件で×"),
      ("enjoying", "enjoy", "Come and のあとは原形")]))

q2 = qcard(2, "問2", "4点", "空欄に3語以上の英語を書く",
 prob("〔日本語のメモ〕をもとに、空欄 D に適切な3語以上の英語を書きなさい。<br><span class='en'>Please【 D 】for shopping.</span>") +
 askline("「買い物のための<b>バッグを持ってきて</b>ください」の、Please と for shopping の間。") +
 link(2, [("Please ＿＿ for shopping.", "＿＿ください 買い物のための", "買い物のためのバッグを持ってきてください", "持ってくる＝bring ＋ バッグ＝a bag", "←", "案内", "メモ")]) +
 kata(["Please ___bring___ ___a___ ___bag___ for shopping."],
      [("bring a bag", "バッグを持ってくる"), ("bring your bag", "あなたのバッグを持ってくる"), ("bring your own bag", "自分のバッグを持ってくる")],
      note="Please のあとは<b>動詞の原形</b>（命令文）。bag は数えられる名詞なので <b>a</b> か <b>your</b> をつける。") +
 grp(ans("bring a bag", "bring your bag なども可"), touan("この形で書けば4点", "Please <span class='fill'>bring a bag</span> for shopping.　<span class='wc'>bring(1) a(2) bag(3)＝3語</span>")) +
 gen([("bring bag", "bring a bag", "bag の前に a／your（2語だと条件にも合わない）"),
      ("brings a bag", "bring a bag", "Please のあとは原形"),
      ("take a bag", "bring a bag", "会場に「持ってくる」は bring")]))

D2 = dict(n=2, title="日本語のメモ → フリーマーケットの案内", pt="13点", head=ASK2 + W2 + MEMO + P2, qs=[q1, q2])
