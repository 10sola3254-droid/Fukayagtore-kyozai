# -*- coding: utf-8 -*-
import os
from tk import *

# No.1〜6 は学力検査と同じ。No.7 だけ（　）の問題がちがう。
G = {}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "y2022g", "d1.py"), encoding="utf-8").read(), G)

no7 = (qhead("大問1 No.7", "会話を聞いて、答えの文の（　）に英語を書く", "各3点（9点）") +
 mondai("Kayo と、アメリカからの留学生 John の会話を聞いて、(1)〜(3)の答えの文の（　）に英語を書きなさい。<br><span class='en'>"
        "(1) Why does John read a Japanese newspaper every morning? → To（　　）.<br>"
        "(2) How many days a week does Kayo listen to the English program on the radio? → She listens to the program（　　）week.<br>"
        "(3) Why did John ask Kayo to help him with his math homework? → Because she is（　　）math.</span>") +
 yaru("（　）の<b>前とうしろ</b>を先に読み、入る言葉の形を決めてから聞く。") +
 dougu("（　）に入る言葉の形", dt(["", "前後", "放送で待つ言葉 → 入る言葉"], [["(1)", "To（　）.（～するため）", "a good way to ～ → <b>learn Japanese</b>"], ["(2)", "（　）week（週に何日）", "from Monday to Friday → <b>five days a</b>"], ["(3)", "she is（　）math", "you're ～ math → <b>good at</b>"]])) +
 first("放送の前に、3つの答えの文を読んでおく。", "(2) は放送の言葉そのままではない。<b>月〜金 ＝ 5日</b>に言いかえる。") +
 step(1, "(1) なぜ新聞を読む？",
  wg("I read a Japanese newspaper|every morning|*because|it's a good way|!to learn Japanese.", "日本語の新聞を読む|毎朝|なぜなら|いい方法だから|日本語を学ぶのに", "日本語を学ぶのにいい方法だから、毎朝日本語の新聞を読む。",
     "アイ リード ア ヂャパニーズ ニューズペイパァ|エヴリィ モーニング|ビコーズ|イッツ ア グッド ウェイ|トゥ ラーン ヂャパニーズ", "John") +
  boxes([("To", "", "fix"), ("learn", "学ぶ", "a"), ("Japanese.", "日本語を", "a")])) +
 step(2, "(2) 週に何日？",
  wg("I listen to it|every day|!from Monday to Friday.", "それを聞いている|毎日|月曜から金曜まで", "月曜から金曜まで毎日聞いている。", "アイ リスン トゥ イット|エヴリィ デイ|フラム マンデイ トゥ フライデイ", "Kayo") +
  "<p>月・火・水・木・金 ＝ <b>5日</b>。「週に5日」＝ five days <b>a</b> week。</p>" +
  boxes([("She listens to the program", "", "fix"), ("five", "5", "a"), ("days", "日", "a"), ("a", "～につき", "a"), ("week.", "", "fix")])) +
 step(3, "(3) なぜ手伝って？",
  wg("I need your help|*because|you're|!good at|math.", "手伝ってほしい|なぜなら|きみは|得意|数学が", "きみは数学が得意だから手伝ってほしい。", "アイ ニード ユア ヘルプ|ビコーズ|ユア|グッド アット|マス", "John") +
  boxes([("Because she is", "", "fix"), ("good", "得意な", "a"), ("at", "～が", "a"), ("math.", "", "fix")])) +
 kotae("(1) learn Japanese　(2) five days a　(3) good at") +
 machi(["(2) に five days と書いて a を忘れる。→ 「週に」は a week。（　）のあとに week があるので a まで書く。", "(2) を every day と書く。→ 何日かを数で答える。", "(3) に good だけ。→ good at で1つ。"]))

CARDS = G["CARDS"][:-1] + [no7]
