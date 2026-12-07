# -*- coding: utf-8 -*-
# 類題プリント 2023年度 第2回 英語 大問G（長文読解：Eメール）
from etool import *

META = EMETA(2023, 2, "G", "長文読解（Eメール）")
U = "長文読解"

QA1 = QA(1, "メールの目的は「By the way」「I'm writing to 〜」のあと", "話題が変わる所に印",
         PSG("", ["Hi Yumi, I enjoyed the movie last Sunday. Thank you for coming with me. "
                  "By the way, I'm going to make a cake for my mother's birthday this weekend. Can you teach me how to make one?"]),
         [("", "このメールの目的として最も適切なものを選びなさい。" + CH("映画の感想を伝えること", "ケーキの作り方を教えてもらうこと", "母の誕生日を知らせること", "週末に映画にさそうこと", cols=2))], space=8)
AA1 = AP(U, "A 型の確認①", "目的は By the way のあと", "メールの目的", "②",
  [("メールの組み立て", TABLE(["部分", "内容"], [["はじめ", "あいさつ・この前のお礼（映画）"], ["**By the way**（ところで）", "**本題**：ケーキの作り方を教えて"]])),
   ("型", "目的は**たのみごと・質問**（Can you 〜? / Do you have any ideas?）の文に出ることが多い。")],
  miss=[("最初の話題（映画）を選ぶ", "はじめはあいさつ。本題は By the way のあと")])

QA2 = QA(2, "日付の計算：メールの日付 ＋ in 〜 days", "日付と期間に印",
         PSG("", ["<b>From: Mark　Date: May 2</b><br>Hi Nana, I'm back from Kyoto. I bought you a present. I'll give it to you at school. See you in five days!"]),
         [("", "Mark と Nana が次に会うのはいつか。" + CH("May 2", "May 5", "May 7", "May 10", cols=4))], space=8)
AA2 = AP(U, "A 型の確認②", "日付 ＋ in 〜 days", "次に会う日", "③　May 7",
  [("数字を集める", TABLE(["本文", "意味"], [["Date: **May 2**", "メールを書いた日"], ["See you **in five days**", "5日後に会おう"]])),
   ("計算", "5月2日 ＋ 5日 ＝ **5月7日**。")],
  miss=[("メールの日付（May 2）を選ぶ", "in 〜 days（〜日後）を足す")])

PASS = PSG("", [
 "<b>Email 1　From: Ken　To: Sara　Date: July 10, 19:30</b><br>"
 "Hi Sara, how are you? I went to Okinawa with my family last week. The sea was beautiful, but I was surprised that it was so hot even at night. "
 "By the way, our friend Tom is going back to Australia at the end of this month. I want to have a goodbye party for him. Do you have any good ideas?",
 "<b>Email 2　From: Sara　To: Ken　Date: July 10, 21:05</b><br>"
 "Hi Ken. That's a great idea! I'm sad that Tom is leaving. I have art club practice on weekdays, but I'm free ( ア ) Saturday, July 22. "
 "How about singing karaoke together? Tom loves Japanese songs. There is a karaoke shop near the station. "
 "It costs 1,000 yen per hour for a room, so we need to bring some money.",
 "<b>Email 3　From: Ken　To: Sara　Date: July 10, 22:40</b><br>"
 "Thanks, Sara. July 22 is good for me, too. My mother said we can use our living room that day. We have a karaoke machine at home! "
 "( イ ) paying for a room, let's buy a nice present for Tom with that money. Maybe a T-shirt with Japanese words on it? "
 "Let's talk more about it at school. See you in three days."],
 note="〔注〕goodbye party お別れ会／weekday 平日／cost （お金が）かかる／per hour 1時間につき／living room 居間")
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS
items = [
 RQ(U, "(1)", "メールの目的", "Email 1 の目的として最も適切なものを選びなさい。",
    ["沖縄旅行の感想を伝えること。", "友だちのお別れ会について相談すること。", "カラオケの店を予約すること。", "オーストラリアへの行き方を聞くこと。"], 2,
    "**By the way** のあと：Tom が月末にオーストラリアに帰る → お別れ会をしたい → **Do you have any good ideas?**（何かいい考えある？）。",
    [("", "はじめのあいさつの部分"), ("", "○ By the way のあとの本題"), ("", "Email 2 の話。予約はしていない"), ("", "書いていない")], cont=False, pos=3),
 RQ(U, "(2)", "本文と一致するもの", "本文の内容と一致するものを選びなさい。",
    ["Ken は沖縄で、夜でもとても暑いことにおどろいた。", "Ken は家族とオーストラリアへ行った。", "Sara は平日ならいつでもひまだ。", "Tom は日本の歌がきらいだ。"], 1,
    "Email 1：I was surprised that **it was so hot even at night**.",
    [("", "○ Email 1"), ("", "Okinawa に行った"), ("", "平日は美術部の練習がある"), ("", "Tom loves Japanese songs")], pos=4),
 RQ(U, "(3)", "空所(ア)　曜日の前置詞", "空欄( ア )に入る最も適切な語を選びなさい。", ["at", "in", "on", "to"], 3,
    "曜日・日付の前は **on**（on Saturday, July 22）。",
    [("", "時刻の前（at 7:00）"), ("", "月・年・季節の前（in July）"), ("", "○ 曜日・日付"), ("", "意味が合わない")], cols=4, pos=1),
 RQ(U, "(4)", "空所(イ)　〜のかわりに", "空欄( イ )に入る最も適切な語句を選びなさい。", ["Because of", "Instead of", "For example", "In front of"], 2,
    "前：家にカラオケがある → 部屋代を**はらうかわりに**、そのお金でプレゼントを買おう → **Instead of** 〜ing（〜するかわりに）。",
    [("〜のために（原因）", "意味が合わない"), ("〜のかわりに", "○"), ("たとえば", "後ろに 〜ing は来ない"), ("〜の前に（場所）", "意味が合わない")], cols=2),
 RQ(U, "(5)", "次に会うのはいつ？", "次の質問に対する最も適切な解答を選びなさい。<br>When will Ken and Sara meet next?",
    ["On July 10.", "On July 13.", "On July 22.", "At the end of July."], 2,
    "Email 3 の日付は **July 10**、最後に **See you in three days**（3日後に会おう）→ 7月10日 ＋ 3日 ＝ **7月13日**。学校で話そうとも言っている。",
    [("", "メールを書いた日"), ("", "○ 10＋3"), ("", "パーティーの日"), ("", "Tom が帰るころ")], cols=2, pos=2),
 RQ(U, "(6)", "本文と一致するもの", "本文の内容と一致するものを選びなさい。",
    ["Sara has a karaoke machine at home.", "Ken's mother said they could use the living room.",
     "Tom is going to stay in Japan for a long time.", "Ken and Sara decided to sing at the karaoke shop."], 2,
    "Email 3：**My mother said we can use our living room** that day.",
    [("", "カラオケの機械があるのは Ken の家"), ("", "○ Email 3"), ("", "月末にオーストラリアへ帰る"), ("", "Ken の家ですることにした")], pos=3),
]
JP = ["【メール1　ケンからサラへ　7月10日 19:30】こんにちは、サラ。元気？先週、家族と沖縄に行ったよ。海はきれいだったけど、夜でもとても暑いのにおどろいたよ。ところで、友だちのトムが今月の終わりにオーストラリアに帰るんだ。トムのためにお別れ会を開きたいんだけど、何かいい考えはある？",
      "【メール2　サラからケンへ　7月10日 21:05】こんにちは、ケン。いい考えだね！トムが行ってしまうのはさびしいな。平日は美術部の練習があるけど、7月22日の土曜日はあいているよ。いっしょにカラオケで歌うのはどう？トムは日本の歌が大好きだから。駅の近くにカラオケ店があるよ。部屋は1時間1,000円かかるから、お金を持っていく必要があるね。",
      "【メール3　ケンからサラへ　7月10日 22:40】ありがとう、サラ。7月22日はぼくも大丈夫。母がその日は居間を使っていいと言ってくれたよ。家にカラオケの機械があるんだ！部屋代をはらうかわりに、そのお金でトムにすてきなプレゼントを買おうよ。日本語が書いてあるTシャツなんかどうかな？学校でもっと話そう。3日後に会おうね。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（Eメール）", LEAD, items, JP, None)
