# -*- coding: utf-8 -*-
"""DS＝書く問題のまちがいの選択肢、OS＝並べかえの英文（スラッシュ訳）、W＝大問3〜5で覚える単語、CHK＝覚えるチェッカー（熟語・連語・文法）"""
J, G = "熟語・連語", "文法"
DS = {(1, 1): ["clock", "look", "time"], (3, 1): ["gone", "visited", "went"], (3, 2): ["play", "playing", "plays"], (3, 3): ["say", "speak", "name"], (3, 4): ["anything", "something", "no"]}
OS = {(1, 4): ("I want you to talk about / something interesting.", "私はきみたちに～について話してほしい / 何かおもしろいこと。"),
      (4, 1): ("Mike is taller / than any other student / in his class.", "マイクは背が高い / ほかのどの生徒よりも / 彼のクラスの。"), (4, 2): ("The soup is too hot / to drink.", "そのスープは熱すぎる / 飲むには。"),
      (4, 3): ("I have a friend / who lives in Italy.", "私には友だちがいる / イタリアに住んでいる。"), (4, 4): ("She knows / how to get to the station.", "彼女は知っている / 駅への行き方を。")}
W = {3: [("have been to ～", "～に行ったことがある"), ("player", "選手"), ("call A B", "AをBとよぶ"), ("free", "ひまな"), ("nothing to do", "することが何もない")], 4: [("any other ～", "ほかのどの～"), ("Italy", "イタリア"), ("get to ～", "～に着く・行く")],
     5: [("stay", "滞在"), ("seem ～", "～のように見える"), ("post office", "郵便局"), ("greeting card", "あいさつのカード"), ("relative", "親戚"), ("postcard", "はがき"), ("zodiac animal", "十二支の動物"), ("snake", "ヘビ"), ("dragon", "竜"), ("culture", "文化")]}
CHK = [
 (J, "turn over the calendar の意味は？", "カレンダーをめくる", ["カレンダーを買う", "カレンダーをかざる", "カレンダーを見る"], "I turned over the calendar on the wall.", "私は壁のカレンダーをめくった。", "over ＝ ひっくり返すイメージ"),
 (J, "at the beginning の意味は？", "はじめは", ["終わりに", "まん中で", "とつぜん"], "I was nervous at the beginning.", "私ははじめは緊張していた。", ""),
 (J, "put up his hand の意味は？", "手を挙げる", ["手をつなぐ", "手を下ろす", "手をたたく"], "Haruki put up his hand.", "ハルキは手を挙げた。", ""),
 (J, "keep an eye on ～ の意味は？", "～から目をはなさない", ["～にウインクする", "～をわすれる", "～をとじる"], "I kept an eye on my watch.", "私は腕時計から目をはなさなかった。", ""),
 (J, "any minute の意味は？", "今すぐにでも", ["1分だけ", "1時間ごとに", "どこでも"], "The interviewers will be here any minute.", "記者の人たちは今すぐにでも来るよ。", "どの1分に来てもおかしくない"),
 (J, "a couple of ～ の意味は？", "2、3の～", ["たくさんの～", "半分の～", "全部の～"], "He sent me a couple of photos.", "彼は写真を2、3枚送ってくれた。", ""),
 (J, "I see. の意味は？", "なるほど", ["見えます", "ほらね", "また会おう"], "I see. I want to send one.", "なるほど。ぼくも1枚送りたいな。", "You see は「ほらね」"),
 (J, "pretty good の意味は？", "なかなかよい", ["かわいくてよい", "少しわるい", "きれいすぎる"], "It's pretty good.", "なかなかいいよ。", "この pretty は「かなり」"),
 (G, "I want you (　) about something interesting.", "to talk", ["talk", "talking", "talked"], "I want you to talk about something interesting.", "きみたちに、何かおもしろいことについて話してほしい。", "want ＋ 人 ＋ to ～"),
 (G, "I have never (　) to Hokkaido.　「行ったことがない」", "been", ["gone", "went", "visited"], "I have never been to Hokkaido.", "私は一度も北海道に行ったことがない。", "have gone は「行ってしまった」"),
 (G, "The soup is (　) hot to drink.　「熱すぎて飲めない」", "too", ["so", "very", "to"], "The soup is too hot to drink.", "そのスープは熱すぎて飲めない。", "too ～ to … ＝ ～すぎて…できない"),
 (G, "I have a friend (　) lives in Italy.", "who", ["which", "he", "what"], "I have a friend who lives in Italy.", "私にはイタリアに住んでいる友だちがいる。", "人の説明は who"),
 (G, "She knows (　) to get to the station.　「行き方」", "how", ["what", "who", "which"], "She knows how to get to the station.", "彼女は駅への行き方を知っている。", "how to ～ ＝ ～のしかた"),
 (G, "You (　) draw a snake.　「かかなくてもよい」", "don't have to", ["must not", "have to", "should"], "You don't have to.", "そうしなくてもいいよ。", "must not は「～してはいけない」"),
]
