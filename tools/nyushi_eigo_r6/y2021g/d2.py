# -*- coding: utf-8 -*-
from core import *

ASK2 = asklist([
    (1, "手紙の空欄 A・B・C・D に入る英語1語（メモの日本語を英語に）", "メモの同じ行の日本語。many のあとは複数形"),
])

W2 = words([
    ("Dear ～", "ディア", "～へ（手紙の書き出し）"), ("have a great time", "グレイト タイム", "楽しくすごす"), ("high school", "ハイ スクール", "高校"),
    ("science", "サイエンス", "科学・理科"), ("club", "クラブ", "部・クラブ"), ("member", "メンバァ", "部員・メンバー"),
    ("brother", "ブラザァ", "兄・弟"), ("July", "ヂュライ", "7月"), ("plan to ～", "プラン", "～する計画をする"),
    ("look at ～", "ルック アット", "～を見る"), ("star", "スター", "星"), ("excited", "イクサイティッド", "わくわくした"),
    ("Please take care.", "テイク ケア", "お元気で"), ("Sincerely,", "スィンスィアリィ", "（手紙の結び）"),
])

MEMO = ('<div class="prob" style="background:#fff"><span class="l" style="background:#C07000">日本語のメモ</span><b>グリーン先生へ</b><br>'
        'お元気ですか。<br>私は，高校生活を楽しんでいます。<br>'
        '私は，<span class="mk" style="background:#FFF2A3">科学</span>部に入りました。<br>'
        '部員は15人です。<span class="mk" style="background:#FFF2A3">兄</span>も部員です。<br>'
        '<span class="mk" style="background:#FFF2A3">7月</span>には，たくさんの<span class="mk" style="background:#FFF2A3">星</span>を観察する計画をしています。<br>'
        'とてもわくわくしています。<br>お元気で。　　明夫</div>')

P2 = passage("英語の手紙（メモと同じ順に並んでいる）",
 sl("Dear Ms. Green,", "グリーン先生へ") +
 sl("How are you?", "お元気ですか。") +
 sl("I'm having a great time / in high school.", "私は楽しくすごしています / 高校で。") +
 sl("[[1:I'm in the【 A 】club now.]]", "私は今【A】部に入っています。") +
 sl("There are fifteen members.", "部員は15人です。") +
 sl("[[1:My【 B 】 / is a member, too.]]", "私の【B】も / 部員です。") +
 sl("[[1:In【 C 】, / we are planning / to look at many【 D 】.]]", "【C】には、 / 私たちは計画しています / たくさんの【D】を見ることを。") +
 sl("I'm really excited.", "とてもわくわくしています。") +
 sl("Please take care. / Sincerely, Akio", "お元気で。 / 明夫より"),
 how="メモの日本語の行と、手紙の英語の行が1対1で対応しています。")

q1 = qcard(2, "A〜D", "各3点", "メモをもとに、空欄に英語1語を書く",
 prob("Akio が中学校の ALT の Ms. Green への手紙を英語で作成します。〔日本語のメモ〕をもとに、空欄 A ～ D にあてはまる適切な1語を、それぞれ英語で書きなさい。なお、空欄 A ～ D には省略した形や数字は使わないものとします。") +
 askline("A〜D の場所にあたる日本語を、メモの<b>同じ行</b>から見つけて英語にする。") +
 link(1, [("I'm in the【 A 】club now.", "私は＿部に入っている", "科学部に入りました", "science", "→", "手紙", "メモ"),
          ("My【 B 】is a member, too.", "私の＿も部員", "兄も部員です", "brother", "→", "手紙", "メモ"),
          ("In【 C 】, we are planning …", "＿には計画している", "7月には", "July", "→", "手紙", "メモ"),
          ("look at many【 D 】", "たくさんの＿を見る", "たくさんの星を観察する", "stars", "→", "手紙", "メモ")]) +
 bub("A「<b>科学</b>部」→ science club。B「<b>兄</b>」→ brother。C「<b>7月</b>」→ July（大文字で始める）。D は many のあとなので<b>複数形 stars</b>。") +
 grp(ans("A science　B brother　C July　D stars"), touan("この形で書けば各3点", "A <span class='fill'>science</span>　B <span class='fill'>brother</span>　C <span class='fill'>July</span>（大文字の J）　D <span class='fill'>stars</span>（s をつける）")) +
 gen([("star", "stars", "many のあとの名詞は複数形"),
      ("june ／ June", "July", "7月は July（June は6月）。月の名前は大文字"),
      ("7 ／ Jul.", "July", "数字・省略形は条件で×"),
      ("sister ／ brothers", "brother", "兄は brother。My のあと1人なので s はつけない"),
      ("sience", "science", "つづりに注意：s-c-i-e-n-c-e")]))

D2 = dict(n=2, title="日本語のメモ → ALT への手紙", pt="12点", head=ASK2 + W2 + MEMO + P2, qs=[q1])
