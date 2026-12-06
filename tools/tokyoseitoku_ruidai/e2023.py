# -*- coding: utf-8 -*-
"""東京成徳大深谷 2023年度 英語 類題プリント（大問1〜7）  python3 e2023.py [番号...]"""
import sys, os
from rcommon import *
from common import tbl
from e2025 import card, plain, en, mailbox, kaki, defq, OUT

Y = '2023'


def out(n):
    return os.path.join(OUT, f'tokyoseitoku-{Y}-eigo-ruidai0{n}.pdf')


# ============================ 大問1 ============================
MAIL1 = [
    ("Hi Emma,", "こんにちは、エマ"),
    ("[[1:Thank you for helping me ( ① ) my homework / last month.]]", "わたしの宿題（①）手伝ってくれてありがとう / 先月。"),
    ("I'm writing a speech / about video games / for English class.", "スピーチを書いています / テレビゲームについての / 英語の授業のために。"),
    ("[[2:Can you tell me / about games in Canada?]]", "教えてくれませんか / カナダのゲームについて。"),
    ("[[3:I usually play games / for two hours / every day.]]", "ぼくはふだんゲームをします / 2時間 / 毎日。"),
    ("My brother plays / for more than three hours!", "兄は遊びます / 3時間以上も！"),
    ("On weekends, / I sometimes play / for four hours.", "週末は、 / ときどき遊びます / 4時間。"),
    ("[[5:Last week / I made a big ( ② ).]]", "先週 / 大きな（②）をしました。"),
    ("[[5:I played games / until two in the morning, / and I was late for school.]]", "ゲームをして / 夜中の2時まで、 / 学校に遅れました。"),
    ("Sota", "ソウタ"),
]
MAIL2 = [
    ("Hi Sota,", "こんにちは、ソウタ"),
    ("Sure!", "もちろん！"),
    ("[[4:At my school in Canada, / students don't have school lunch.]] / [[4:We bring our own lunch.]]", "カナダのわたしの学校では、 / 給食がありません。 / 自分のお昼ごはんを持っていきます。"),
    ("Also, / we don't clean our classrooms.", "それに、 / 教室をそうじしません。"),
    ("[[6:In class, / we often use tablets,]] / [[6:but we use paper dictionaries / in English class.]]", "授業では、 / タブレットをよく使いますが、 / 紙の辞書を使います / 英語の授業では。"),
    ("[[7:My parents ( ③ ) very strict / about games,]] / [[7:but they ask me / to stop at nine.]]", "両親はゲームについて / あまりきびしく（③）が、 / わたしにたのみます / 9時にやめるように。"),
    ("[[8:I don't play games much / these days.]]", "あまりゲームをしません / 最近は。"),
    ("[[8:I joined the basketball team / this spring, / and I practice / every day after school.]]", "バスケットボール部に入って / この春、 / 練習しています / 毎日放課後に。"),
    ("[[8:That makes me very tired, / so I go to bed early.]]", "それでとても疲れるので、 / 早く寝ます。"),
    ("Good luck with your speech! / Emma", "スピーチがんばってね！ / エマ"),
]


def e1():
    A = (qq('A1', '（　）に入る語を選びなさい。<br>' + en('Can you help me (　　) my science report?') + chs('ア by', 'イ for', 'ウ to', 'エ with')) + space(12)
         + qq('A2', '次の文を読んで、ユキが毎日勉強する時間を選びなさい。<br>' + en('Yuki studies for three hours every day. Her sister studies for five hours. On Sundays, Yuki studies for six hours.')
              + chs('ア 3時間', 'イ 5時間', 'ウ 6時間', 'エ 8時間')) + space(12))
    AANS = (ak('A1', 'エ　with', '〈<b>help ＋ 人 ＋ with ＋ こと</b>〉＝「人の～を手伝う」。for・to・by は使わない。')
            + ak('A2', 'ア', '<b>主語が Yuki</b> で <b>every day</b> の文をさがす → three hours。Her sister（姉）の文や On Sundays（日曜日）の文はちがう条件。'))
    intro = en('Sota is a junior high school student in Japan. Emma is his friend in Canada. They are writing e-mails to each other.')
    B = ('<div class="ex" style="text-indent:0">' + intro
         + mailbox("Sota's e-mail", MAIL1) + mailbox("Emma's e-mail", MAIL2)
         + '<div class="small" style="color:#555">〔注〕speech スピーチ　until ～まで　own 自分自身の　tablet タブレット　paper dictionary 紙の辞書　strict きびしい</div></div>'
         + qq('(1)', '文中の（ ① ）に入る語を選びなさい。' + chs('ア by', 'イ for', 'ウ to', 'エ with'))
         + qq('(2)', 'ソウタがエマに頼んでいることは何ですか。<br>ア カナダのゲームについて教えること。　イ スピーチの英語を直すこと。<br>ウ 宿題を手伝うこと。　エ 日本に来ること。')
         + qq('(3)', 'ソウタはふだん毎日どのくらいゲームをしますか。' + chs('ア 1時間', 'イ 2時間', 'ウ 3時間以上', 'エ 4時間'))
         + qq('(4)', 'カナダのエマの学校と日本の学校のちがいとして正しいものを選びなさい。<br>ア カナダの生徒は自分のお昼ごはんを持っていく。　イ カナダの生徒は教室をそうじする。<br>ウ カナダの生徒は授業でタブレットを使わない。　エ カナダには英語の授業がない。')
         + qq('(5)', '文中の（ ② ）に入る語を選びなさい。' + chs('ア mistake', 'イ promise', 'ウ friend', 'エ dream'))
         + qq('(6)', 'エマの学校の生徒が授業で使うものの組み合わせを選びなさい。<br>ア タブレットと紙の辞書　イ タブレットと電子辞書<br>ウ 教科書だけ　エ 紙の辞書とノートパソコン')
         + qq('(7)', '文中の（ ③ ）に入る語を選びなさい。' + chs("ア weren't", "イ aren't", 'ウ are', 'エ were'))
         + qq('(8)', 'エマが最近あまりゲームをしない理由は何ですか。<br>ア 毎日バスケットボールの練習でとても疲れて、早く寝るから。　イ 両親にゲームを禁止されたから。<br>ウ 宿題が多いから。　エ ゲームがきらいになったから。'))
    ASK = asklist([(1, "help me ( ① ) my homework", "help ＋ 人 ＋ ？ ＋ こと"), (2, "ソウタが頼んでいること", "Can you ～?"), (3, "ソウタが毎日ゲームをする時間", "主語 I ＋ every day"),
                   (4, "カナダと日本の学校のちがい", "At my school in Canada のあと"), (5, "I made a big ( ② )", "次の文（夜中まで遊んで遅刻）"), (6, "授業で使うもの", "In class"),
                   (7, "My parents ( ③ ) very strict, but …", "but の前後は反対"), (8, "最近ゲームをしない理由", "That（それ）が指すもの")])
    WD = words([("speech", "スピーチ", "スピーチ"), ("video game", "ヴィディオウ ゲイム", "テレビゲーム"), ("usually", "ユージュアリィ", "ふだん"), ("more than ～", "モア ザン", "～より多く"),
                ("weekend", "ウィーケンド", "週末"), ("mistake", "ミステイク", "まちがい・失敗"), ("until", "アンティル", "～まで"), ("be late for ～", "レイト", "～に遅れる"),
                ("own", "オウン", "自分自身の"), ("tablet", "タブレット", "タブレット"), ("dictionary", "ディクショナリィ", "辞書"), ("strict", "ストリクト", "きびしい"),
                ("these days", "ズィーズ デイズ", "最近"), ("practice", "プラクティス", "練習する"), ("tired", "タイアド", "疲れた")])
    P = passage("本文（ソウタとエマのEメール）", mailbox('ソウタのメール', MAIL1, True) + mailbox('エマのメール', MAIL2, True))
    QS = [card(1, "(1)", "help ＋ 人 ＋ with ＋ こと", "人の～を手伝う。", chunks([("helping", "手伝う", 0), ("me", "わたしを", 3), ("( ① )", "？", 4), ("my homework", "わたしの宿題", 2)]), "エ　with",
               [("ア", "by", "×", "形", ""), ("イ", "for", "×", "形", "help for とは言わない"), ("ウ", "to", "×", "形", "help 人 to do は動詞が続くとき"), ("エ", "with", "○", "○", "help me with ～")], "（　）のあとが名詞（my homework）なら with。"),
          card(2, "(2)", "お願いは Can you ～?", "ソウタの頼みごと。", link(2, [("頼んでいる", "", "Can you tell me about games in Canada?", "")]), "ア",
               [("ア", "カナダのゲームを教える", "○", "○", "Can you tell me ～?"), ("イ", "英語を直す", "×", "ない", ""), ("ウ", "宿題を手伝う", "×", "時", "先月のこと"), ("エ", "日本に来る", "×", "ない", "")], "Thank you for ～（お礼）は「すでにしてもらったこと」。"),
          card(3, "(3)", "主語と条件をそろえる", "ソウタ（I）＋ every day。", link(3, [("ソウタ・毎日", "", "I usually play games for two hours every day.", "")]), "イ",
               [("ア", "1時間", "×", "ない", ""), ("イ", "2時間", "○", "○", "主語 I"), ("ウ", "3時間以上", "×", "人", "兄のこと"), ("エ", "4時間", "×", "一部", "週末のこと")], "数字の文は「だれが」「いつ」に線を引いてから選ぶ。"),
          card(4, "(4)", "カナダの学校の文を集めて1つずつくらべる", "ちがいとして正しいもの。", link(4, [("カナダの学校", "", "students don't have school lunch. We bring our own lunch.", "")]), "ア",
               [("ア", "お昼ごはんを持っていく", "○", "○", ""), ("イ", "教室をそうじする", "×", "逆", "don't clean"), ("ウ", "タブレットを使わない", "×", "逆", "often use tablets"), ("エ", "英語の授業がない", "×", "逆", "in English class")], "don't（～しない）を見落とすと逆の選択肢を選んでしまう。"),
          card(5, "(5)", "空所の次の文が説明になっている", "大きな（②）をした → 夜中まで遊んで遅刻。", link(5, [("( ② )", "", "I played games until two in the morning, and I was late for school.", "失敗")]), "ア　mistake",
               [("ア", "mistake　失敗", "○", "○", "make a mistake"), ("イ", "promise　約束", "×", "ない", "make a promise もあるが内容が合わない"), ("ウ", "friend", "×", "ない", ""), ("エ", "dream", "×", "ない", "")], "make a mistake ＝ まちがえる・失敗する。"),
          card(6, "(6)", "In class（授業で）をさがす", "授業で使うもの。", link(6, [("授業で", "", "In class, we often use tablets, but we use paper dictionaries in English class.", "")]), "ア",
               [("ア", "タブレットと紙の辞書", "○", "○", ""), ("イ", "電子辞書", "×", "ない", "paper ＝ 紙"), ("ウ", "教科書だけ", "×", "ない", ""), ("エ", "ノートパソコン", "×", "ない", "")], "組み合わせは2つとも本文にあるかを確かめる。"),
          card(7, "(7)", "but の前後は反対の内容", "きびしく（③）が、9時にやめるようにと言う。", link(7, [("( ③ )", "", "My parents ( ③ ) very strict about games, but they ask me to stop at nine.", "")]), "イ　aren't",
               [("ア", "weren't", "×", "時", "ask は現在形"), ("イ", "aren't", "○", "○", "あまりきびしくない、でも"), ("ウ", "are", "×", "逆", "but の意味が合わない"), ("エ", "were", "×", "時", "")], "but のあとの動詞（ask）で時制を決める。not very ＝ あまり～ない。"),
          card(8, "(8)", "That（それ）が何を指すか", "ゲームをしない理由。", link(8, [("理由", "", "I practice every day after school. That makes me very tired, so I go to bed early.", "")]), "ア",
               [("ア", "練習で疲れて早く寝る", "○", "○", "That ＝ 毎日の練習"), ("イ", "禁止された", "×", "ない", "9時にやめるだけ"), ("ウ", "宿題が多い", "×", "ない", ""), ("エ", "きらいになった", "×", "ない", "")], "That は前の文全体を指すことが多い。")]
    eprint('eigo', Y, '大問1', '長文読解（メッセージ）', '① help ＋ 人 ＋ with ＋ こと ② お願いは Can you ～? ③ 数字は「だれが」「いつ」をそろえる ④ don\'t に注意して1つずつくらべる ⑤ but の前後は反対 ⑥ That が指すもの',
           A, AANS, B, ASK + WD + P + ''.join(QS), out(1), btime='目標 15分（本番の大問1と同じ8問）', atime='目標 各3分')


# ============================ 大問2 ============================
PLAN = ('<table><tr><th>Day</th><th>Morning</th><th>Afternoon</th><th>Night</th></tr>'
        '<tr><td>July 25 (Tue.)</td><td>Fly to Okinawa</td><td>Visit the aquarium</td><td>Hotel</td></tr>'
        '<tr><td>July 26 (Wed.)</td><td>Snorkeling class</td><td>Study on the beach</td><td>Hotel</td></tr>'
        '<tr><td>July 27 (Thu.)</td><td>Forest walk with a guide</td><td>Free time at the market</td><td>Stay at a farmer\'s house</td></tr>'
        '<tr><td>July 28 (Fri.)</td><td>Make a science report</td><td>Fly back to Haneda</td><td>―</td></tr></table>')


def e2():
    A = (qq('A1', '（　）に入る語を選びなさい。<br>' + en('I have a friend (　　) in Japanese history.') + chs('ア interested', 'イ interesting', 'ウ interest', 'エ to interest')) + space(12)
         + qq('A2', '（　）に入る語を選びなさい。<br>' + en('We will (　　) Osaka at noon.') + chs('ア arrive', 'イ reach', 'ウ get', 'エ come')) + space(12))
    AANS = (ak('A1', 'ア　interested', '〈<b>名詞 ＋ interested in ～</b>〉＝「～に興味がある（名詞）」。人が興味を「持っている」ときは interested。interesting は「（物が）おもしろい」。')
            + ak('A2', 'イ　reach', '（　）のすぐあとが場所（Osaka）。<b>reach ＋ 場所</b>（前置詞なし）。arrive は arrive at／in、get は get to が必要。'))
    B = ('<div class="ex"><p style="text-align:right;margin:0">June 10</p><p>' + en('Are you a student ( ① ) in nature and the sea? Join our Summer Science Trip to Okinawa! Any student in the second or third grade can apply. '
                                   'If more than 30 students apply, we will choose the members by lottery. Please give the form to Ms. Kato by the last day of this month, June ( ② ). '
                                   'We will leave Haneda Airport at 9 a.m. on July 25, and we will ( ③ ) Haneda again at 6 p.m. on July 28. Please read the plan below.') + '</p>'
         f'<div class="notice">{PLAN}</div>'
         '<div class="small" style="color:#555">〔注〕apply 申しこむ　lottery くじ　form 申しこみ用紙　aquarium 水族館　snorkeling シュノーケリング　market 市場　farmer 農家</div></div>'
         + qq('(1)', '文中の（ ① ）に入る語を選びなさい。' + chs('ア interested', 'イ interesting', 'ウ interest', 'エ to interest'))
         + qq('(2)', 'この旅行に参加できるのはだれですか。' + chs('ア 1年生だけ', 'イ 2年生と3年生', 'ウ 全学年', 'エ 理科部の部員だけ'))
         + qq('(3)', '申しこみが30人より多かった場合、どうなりますか。<br>ア くじで参加者を選ぶ。　イ 先に申しこんだ30人が参加する。<br>ウ 旅行を2回に分ける。　エ 3年生が優先される。')
         + qq('(4)', '文中の（ ② ）に入る数字を選びなさい。' + chs('ア 1', 'イ 10', 'ウ 30', 'エ 31'))
         + qq('(5)', '文中の（ ③ ）に入る語を選びなさい。' + chs('ア arrive', 'イ reach', 'ウ get', 'エ come'))
         + qq('(6)', '生徒はいつお土産を買うことができますか。' + chs('ア 7月25日の午後', 'イ 7月26日の午前', 'ウ 7月27日の午後', 'エ 7月28日の午前'))
         + qq('(7)', en('How is Thursday different from the other days?') + '<br>' + en('ア The students stay at a farmer\'s house that night.<br>イ The students visit the aquarium.<br>ウ The students fly to Okinawa.<br>エ The students make a science report.')))
    ASK = asklist([(1, "a student ( ① ) in nature", "名詞のあと ＋ in"), (2, "参加できるのはだれ", "Any student ～ can apply"), (3, "30人より多いとき", "If more than 30"),
                   (4, "this month, June ( ② )", "the last day（最後の日）＋ 日付"), (5, "we will ( ③ ) Haneda", "空所のすぐあとが場所"), (6, "お土産を買えるとき", "表の market"),
                   (7, "Thursday がほかの日とちがう点", "表の Thursday の行を全部くらべる")])
    WD = words([("nature", "ネイチャー", "自然"), ("join", "ジョイン", "参加する"), ("grade", "グレイド", "学年"), ("apply", "アプライ", "申しこむ"), ("lottery", "ラタリィ", "くじ"),
                ("form", "フォーム", "申しこみ用紙"), ("the last day", "ラスト デイ", "最後の日"), ("leave", "リーヴ", "出発する"), ("reach", "リーチ", "～に着く"),
                ("aquarium", "アクウェアリアム", "水族館"), ("guide", "ガイド", "案内人"), ("free time", "フリー タイム", "自由時間"), ("market", "マーケット", "市場"), ("farmer", "ファーマー", "農家")])
    T = mk('<table class="ox"><tr><th>日</th><th>午前</th><th>午後</th><th>夜</th></tr>'
           '<tr><td>7月25日（火）</td><td>沖縄へ飛ぶ</td><td>水族館</td><td>ホテル</td></tr>'
           '<tr><td>7月26日（水）</td><td>シュノーケリング教室</td><td>海辺で学習</td><td>ホテル</td></tr>'
           '<tr><td>[[7:7月27日（木）]]</td><td>案内人と森を歩く</td><td>[[6:市場で自由時間]]</td><td>[[7:農家にとまる]]</td></tr>'
           '<tr><td>7月28日（金）</td><td>理科のレポート作り</td><td>羽田へもどる</td><td>―</td></tr></table>')
    P = passage("本文（理科旅行のお知らせ）",
                sl("[[4:June 10]]", "6月10日")
                + sl("[[1:Are you a student ( ① ) in nature and the sea?]]", "自然や海に興味が（①）生徒ですか。")
                + sl("Join our Summer Science Trip to Okinawa!", "沖縄への夏の理科旅行に参加しよう！")
                + sl("[[2:Any student in the second or third grade / can apply.]]", "2年生か3年生の生徒ならだれでも / 申しこめます。")
                + sl("[[3:If more than 30 students apply, / we will choose the members / by lottery.]]", "30人より多くの生徒が申しこんだら、 / 参加者を選びます / くじで。")
                + sl("[[4:Please give the form to Ms. Kato / by the last day of this month, / June ( ② ).]]", "加藤先生に用紙を出してください / 今月の最後の日までに / 6月（②）日。")
                + sl("We will leave Haneda Airport / at 9 a.m. on July 25,", "羽田空港を出発します / 7月25日午前9時に、")
                + sl("[[5:and we will ( ③ ) Haneda again / at 6 p.m. on July 28.]]", "そして羽田に再び（③） / 7月28日午後6時に。") + T)
    QS = [card(1, "(1)", "名詞 ＋ interested in ～", "～に興味がある生徒。", link(1, [("( ① )", "", "a student interested in nature", "自然に興味がある生徒")]), "ア　interested",
               [("ア", "interested", "○", "○", "人が興味を持つ"), ("イ", "interesting", "×", "形", "物が「おもしろい」"), ("ウ", "interest", "×", "形", ""), ("エ", "to interest", "×", "形", "")], "（　）のあとの in がヒント。be interested in の be が消えた形。"),
          card(2, "(2)", "Any student ～ can …", "参加できる人。", link(2, [("だれが", "", "Any student in the second or third grade can apply.", "")]), "イ",
               [("ア", "1年生だけ", "×", "ない", ""), ("イ", "2年生と3年生", "○", "○", ""), ("ウ", "全学年", "×", "一部", "Any に引っぱられない"), ("エ", "理科部だけ", "×", "ない", "")], "Any student のあとの in ～ が条件。"),
          card(3, "(3)", "If ～（もし～なら）の文", "30人より多いとき。", link(3, [("If", "", "we will choose the members by lottery", "くじ")]), "ア",
               [("ア", "くじで選ぶ", "○", "○", "by lottery"), ("イ", "先着30人", "×", "ない", ""), ("ウ", "2回に分ける", "×", "ない", ""), ("エ", "3年生優先", "×", "ない", "")], "lottery ＝ くじ。〔注〕の語は必ず使われる。"),
          card(4, "(4)", "「今月」＝お知らせを出した月", "6月の最後の日。", link(4, [("this month", "", "June 10（お知らせの日付）→ 6月 → 6月は30日まで", "")]), "ウ　30",
               [("ア", "1", "×", "ない", ""), ("イ", "10", "×", "一部", "お知らせの日"), ("ウ", "30", "○", "○", "6月は30日まで"), ("エ", "31", "×", "ない", "6月31日はない")], "30日までの月：4・6・9・11月。"),
          card(5, "(5)", "reach ＋ 場所（前置詞なし）", "羽田に着く。", link(5, [("( ③ ) Haneda", "", "reach Haneda ＝ 羽田に着く", "")]), "イ　reach",
               [("ア", "arrive", "×", "形", "arrive at ～"), ("イ", "reach", "○", "○", ""), ("ウ", "get", "×", "形", "get to ～"), ("エ", "come", "×", "形", "come to ～")], "空所のすぐあとが場所なら reach。"),
          card(6, "(6)", "表から「買い物ができる時間」をさがす", "お土産を買える。", link(6, [("お土産", "", "Free time at the market（7月27日 午後）", "")]), "ウ",
               [("ア", "25日午後", "×", "ない", "水族館"), ("イ", "26日午前", "×", "ない", "シュノーケリング"), ("ウ", "27日午後", "○", "○", "市場で自由時間"), ("エ", "28日午前", "×", "ない", "レポート")], "souvenir の語がなくても market（市場）で買い物とわかる。"),
          card(7, "(7)", "4日間を同じ項目でくらべる", "木曜日だけちがう点。", link(7, [("Thursday", "", "Stay at a farmer's house（ほかの日はホテル）", "")]), "ア",
               [("ア", "農家にとまる", "○", "○", "夜の列"), ("イ", "水族館", "×", "時", "火曜日"), ("ウ", "沖縄へ飛ぶ", "×", "時", "火曜日"), ("エ", "レポート", "×", "時", "金曜日")], "午前・午後・夜の列を上から下へ見て、1つだけちがうマスを見つける。")]
    eprint('eigo', Y, '大問2', '長文読解（案内・予定表）', '① 名詞 ＋ interested in ～ ② If ～ の文は条件と結果 ③ 「今月」はお知らせの日付から ④ reach ＋ 場所 ⑤ 表は同じ列を上から下へくらべる',
           A, AANS, B, ASK + WD + P + ''.join(QS), out(2), btime='目標 12分（本番の大問2と同じ7問）', atime='目標 各3分')


# ============================ 大問3 ============================
CHAT = [("①", "Mari", "Hi, Ben. / My cousin Jun is going to study / in Switzerland / next year.", "こんにちは、ベン。 / いとこのジュンが勉強しに行くの / スイスに / 来年。"),
        ("②", "Ben", "Sweden? / My uncle lives there!", "スウェーデン？ / おじさんがそこに住んでるよ！"),
        ("③", "Mari", "No, not Sweden. / Switzerland. / It's famous for mountains and chocolate.", "ちがう、スウェーデンじゃないよ。 / スイス。 / 山とチョコレートで有名なところ。"),
        ("④", "Ben", "Oh, sorry! / I mixed them up. / Why is he going there?", "あ、ごめん！ / まぜちゃった。 / どうして彼はそこに行くの？"),
        ("⑤", "Mari", "[[1:Because he wants to learn / how to make watches.]] / Many good watches are made there.", "学びたいからだよ / 時計の作り方を。 / いい時計がたくさん作られているの。"),
        ("⑥", "Ben", "Cool. / My uncle visited Switzerland once. / [[2:He said / people there speak several languages, / so they are good at learning new languages.]]", "かっこいい。 / おじさんは一度スイスに行ったんだ。 / 言ってたよ / そこの人たちはいくつかの言葉を話すから、 / 新しい言葉を学ぶのが得意だって。"),
        ("⑦", "Mari", "Wow. / [[3:Jun's parents are worried, / because he can't speak French or German yet.]]", "へえ。 / ジュンの両親は心配しているの、 / 彼はまだフランス語もドイツ語も話せないから。"),
        ("⑧", "Ben", "[[4:Many people there / also speak English.]]", "そこの多くの人は / 英語も話すよ。"),
        ("⑨", "Mari", "Really? / [[4:I think that is good news / for Jun.]] / He can learn French / by using English.", "ほんと？ / それはいい知らせだと思う / ジュンにとって。 / フランス語を学べるね / 英語を使って。")]


def e3():
    A = (qq('A1', '会話を読んで、質問の答えを選びなさい。<br>' + en('A: My father said the museum was very crowded, so he went home early.') + '<br>'
            + en('Q: What did A\'s father say about the museum?') + '<br>' + en('ア It was closed.　イ It was very crowded.　ウ It was free.　エ It was new.')) + space(12)
         + qq('A2', '会話を読んで、that が指すものを選びなさい。<br>' + en('A: The bus comes every ten minutes.　B: I think that is very useful.')
              + chs('ア バスが10分ごとに来ること', 'イ バスが来ないこと', 'ウ 10分歩くこと', 'エ Bが便利な人であること')) + space(12))
    AANS = (ak('A1', 'イ', '<b>said</b> のあとが言った内容 → the museum was very crowded。so のあと（家に早く帰った）は結果。')
            + ak('A2', 'ア', 'that（それ）は<b>直前の相手の発言</b>を指す → The bus comes every ten minutes。'))
    B = ('<div class="ex" style="text-indent:0">' + ''.join(f'<div><b>{n} {w}:</b> {plain(e)}</div>' for n, w, e, j in CHAT)
         + '<div class="small" style="color:#555">〔注〕Switzerland スイス　Sweden スウェーデン　mix up ～をまぜこぜにする　several いくつかの　French フランス語　German ドイツ語</div></div>'
         + qq('(1)', en('Why is Jun going to Switzerland?') + '<br>' + en('ア Because his uncle lives there.<br>イ Because he wants to learn how to make watches.<br>ウ Because he likes chocolate.<br>エ Because he wants to climb mountains.'))
         + qq('(2)', en('What did Ben\'s uncle say about the people in Switzerland?') + '<br>' + en('ア They are good at learning new languages.<br>イ They make good chocolate.<br>ウ They don\'t speak English.<br>エ They live in Sweden.'))
         + qq('(3)', en('What do Jun\'s parents think?') + '<br>' + en('ア They are happy because Jun can speak French.<br>イ They are worried because Jun can\'t speak French or German yet.<br>ウ They want to go to Switzerland, too.<br>エ They think Jun should go to Sweden.'))
         + qq('(4)', en('What does Mari think is good news for Jun?') + '<br>' + en('ア Many good watches are made in Switzerland.<br>イ Ben\'s uncle visited Switzerland.<br>ウ Many people in Switzerland also speak English.<br>エ Jun\'s parents are worried.')))
    ASK = asklist([(1, "Why is Jun going to Switzerland?", "Because の発言"), (2, "What did Ben's uncle say …?", "He said のあと"),
                   (3, "What do Jun's parents think?", "Jun's parents の文"), (4, "What does Mari think is good news?", "that が指す直前の発言")])
    WD = words([("cousin", "カズン", "いとこ"), ("Switzerland", "スウィッツァランド", "スイス"), ("Sweden", "スウィードゥン", "スウェーデン"), ("be famous for ～", "フェイマス", "～で有名だ"),
                ("mix up", "ミックス アップ", "まぜこぜにする"), ("watch", "ワッチ", "うで時計"), ("several", "セヴラル", "いくつかの"), ("language", "ラングウィッジ", "言語"),
                ("worried", "ワリィド", "心配して"), ("French", "フレンチ", "フランス語"), ("German", "ジャーマン", "ドイツ語"), ("news", "ニューズ", "知らせ")])
    P = passage("本文（マリとベンの会話）", ''.join(sl(e, j, spk=f"{n} {w}") for n, w, e, j in CHAT))
    QS = [card(1, "(1)", "Switzerland と Sweden を区別する", "ジュンがスイスへ行く理由。", link(1, [("Why … Switzerland?", "", "Because he wants to learn how to make watches.", "")]), "イ",
               [("ア", "おじさんが住んでいる", "×", "人", "ベンのおじさん・スウェーデン"), ("イ", "時計の作り方を学ぶ", "○", "○", "⑤"), ("ウ", "チョコレートが好き", "×", "ない", "有名なだけ"), ("エ", "山に登りたい", "×", "ない", "")], "似た国名は1字ずつ確かめる。②のベンはまちがえている。"),
          card(2, "(2)", "He said ～ の they ＝ そこの人々", "おじさんが言ったこと。", link(2, [("He said", "", "people there speak several languages, so they are good at learning new languages", "")]), "ア",
               [("ア", "新しい言葉を学ぶのが得意", "○", "○", "⑥"), ("イ", "チョコレート", "×", "ない", ""), ("ウ", "英語を話さない", "×", "逆", "⑧"), ("エ", "スウェーデンに住む", "×", "ない", "")], "so（だから）の前が理由、あとが結果。どちらも言った内容。"),
          card(3, "(3)", "so・because の前が理由", "ジュンの両親の気持ち。", link(3, [("parents", "", "Jun's parents are worried, because he can't speak French or German yet.", "")]), "イ",
               [("ア", "フランス語が話せて喜ぶ", "×", "逆", "can't"), ("イ", "話せないので心配", "○", "○", "⑦"), ("ウ", "自分たちも行きたい", "×", "ない", ""), ("エ", "スウェーデンへ", "×", "ない", "")], "can't を見落とさない。"),
          card(4, "(4)", "that（それ）が何を指すか", "マリが「いい知らせ」と思うこと。", link(4, [("that", "", "Many people there also speak English.（直前のベンの発言）", "")]), "ウ",
               [("ア", "時計が作られている", "×", "ない", "⑤の話"), ("イ", "おじさんが行った", "×", "ない", ""), ("ウ", "英語も話す", "○", "○", "⑧"), ("エ", "両親が心配", "×", "逆", "")], "that は直前の相手の発言を指す。")]
    eprint('eigo', Y, '大問3', '会話文（チャット）', '① 似た国名・人名は1字ずつ確かめる ② He said ～ のあとが言った内容 ③ because・so の前後で理由と結果 ④ that は直前の発言を指す',
           A, AANS, B, ASK + WD + P + ''.join(QS), out(3), btime='目標 8分（本番の大問3と同じ4問）', atime='目標 各3分')


# ============================ 大問4 ============================
def e4():
    A = defq('A1', 'a person who teaches students at school', ['ア teacher', 'イ nurse', 'ウ singer', 'エ farmer']) + space(10) + defq('A2', 'the day that comes after Monday', ['ア Sunday', 'イ Tuesday', 'ウ Thursday', 'エ Friday']) + space(10)
    AANS = (ak('A1', 'ア　teacher', '<b>a person</b>（人）→ <b>who teaches students</b>（生徒に教える）。')
            + ak('A2', 'イ　Tuesday', '<b>the day</b>（曜日）→ <b>after Monday</b>（月曜日のあと）＝ 火曜日。'))
    B = ('<div style="margin-bottom:1.5mm">次の英文が表す語を、ア～エの中から1つずつ選び、記号で答えなさい。</div>'
         + defq('(1)', 'a place where you can borrow books', ['ア bank', 'イ library', 'ウ station', 'エ hospital'])
         + defq('(2)', 'a person who helps sick people at a hospital with a doctor', ['ア pilot', 'イ nurse', 'ウ police officer', 'エ cook'])
         + defq('(3)', 'something that you use to cut paper', ['ア scissors', 'イ eraser', 'ウ ruler', 'エ glue'])
         + defq('(4)', 'the meal that you eat in the morning', ['ア lunch', 'イ dinner', 'ウ breakfast', 'エ snack']))
    ASK = asklist([(1, "a place where you can borrow books", "場所 ＋ 本を借りる"), (2, "a person who helps sick people … with a doctor", "人 ＋ 病院で医師と"),
                   (3, "something that you use to cut paper", "物 ＋ 紙を切る"), (4, "the meal … in the morning", "食事 ＋ 朝")])
    QS = [card(1, "(1)", "a place where ～ ＝ ～する場所", "本を借りられる場所。", tbl(["選択肢", "place", "borrow books", ""], [["bank", "○", "×（お金）", "×"], [">library（図書館）", "○", "○", "○"], ["station", "○", "×", "×"], ["hospital", "○", "×", "×"]]), "イ　library", None, "borrow ＝ 借りる、lend ＝ 貸す。"),
          card(2, "(2)", "a person who ～ ＝ ～する人", "病院で医師といっしょに病人を助ける人。", tbl(["選択肢", "person", "sick people", "with a doctor"], [["pilot", "○", "×", "×"], [">nurse（看護師）", "○", "○", "○"], ["police officer", "○", "×", "×"], ["cook", "○", "×", "×"]]), "イ　nurse", None, "doctor そのものは選択肢にない。with a doctor ＝ 医師と「いっしょに」。"),
          card(3, "(3)", "something that you use to ～ ＝ ～するために使う物", "紙を切る道具。", tbl(["選択肢", "物", "cut paper", ""], [[">scissors（はさみ）", "○", "○", "○"], ["eraser", "○", "×（消す）", "×"], ["ruler", "○", "×（線）", "×"], ["glue", "○", "×（はる）", "×"]]), "ア　scissors", None, "文房具は使い方（動詞）で区別する。"),
          card(4, "(4)", "the meal ＋ いつ", "朝に食べる食事。", tbl(["選択肢", "meal", "in the morning", ""], [["lunch", "○", "×（昼）", "×"], ["dinner", "○", "×（夜）", "×"], [">breakfast（朝食）", "○", "○", "○"], ["snack", "△", "×", "×"]]), "ウ　breakfast", None, "meal ＝ 食事。")]
    eprint('eigo', Y, '大問4', '単語の定義', '① 最初の名詞（a place／a person／something／the meal）で仲間を決める ② where ～／who ～／that ～ の説明を条件に分ける ③ 選択肢を表で1つずつ○×',
           A, AANS, B, ASK + ''.join(QS), out(4), btime='目標 4分（本番の大問4と同じ4問）', atime='目標 各2分')


# ============================ 大問5 ============================
def e5():
    A = kaki('A1', 'He was so tired that he couldn\'t walk.', 'He was (　　　) tired to walk.') + space(10) + kaki('A2', 'Kenta is a fast runner.', 'Kenta runs (　　　).') + space(10)
    AANS = (ak('A1', 'too', '〈<b>so ～ that … can\'t</b>〉＝〈<b>too ～ to …</b>〉「あまりに～なので…できない」。')
            + ak('A2', 'fast', '「速い走者」→「速く走る」。〈形容詞 ＋ 名詞〉→〈動詞 ＋ 副詞〉。fast は形容詞も副詞も同じ形。'))
    B = ('<div style="margin-bottom:1.5mm">次の各組の英文がほぼ同じ内容になるように、（　）に適切な語を1語ずつ入れなさい。</div>'
         + kaki('(1)', 'This box is so heavy that I can\'t carry it.', 'This box is (　　　) heavy for me to carry.')
         + kaki('(2)', 'My father goes to his office on foot.', 'My father (　　　) to his office.')
         + kaki('(3)', 'Ms. Ito is a good singer.', 'Ms. Ito is good at (　　　).'))
    ASK = asklist([(1, "so heavy that I can't → (　) heavy for me to", "so ～ that can't → too ～ to"), (2, "goes … on foot → (　) to", "歩いて行く ＝ 1語"), (3, "a good singer → good at (　)", "at のあとの形")])
    QS = [card(1, "(1)", "so ～ that … can't ＝ too ～ to …", "重すぎて運べない。", steps(["so heavy that I can't carry it（とても重いので運べない）", "<b>too</b> heavy for me to carry（運ぶには重すぎる）"]), "too", None, "for me（わたしには）は to の前に入る。it は消える。"),
          card(2, "(2)", "go on foot ＝ walk", "歩いて行く。", steps(["goes to his office on foot（歩いて会社に行く）", "<b>walks</b> to his office（主語 3人称単数・現在 → s）"]), "walks", None, "walk に s をつけ忘れない。"),
          card(3, "(3)", "a good ～er ＝ good at ～ing", "歌が上手。", steps(["a good singer（上手な歌い手）", "good at <b>singing</b>（歌うことが上手）"]), "singing", None, "at（前置詞）のあとの動詞は ～ing。")]
    eprint('eigo', Y, '大問5', '書きかえ（適語補充）', '① so ～ that … can\'t ＝ too ～ to … ② go on foot ＝ walk（3単現の s） ③ a good ～er ＝ good at ～ing',
           A, AANS, B, ASK + ''.join(QS), out(5), btime='目標 4分（本番の大問5と同じ3問）', atime='目標 各2分')


# ============================ 大問6 ============================
def e6():
    A = (qq('A1', en('These cars are (　　) in Japan.') + chs('ア make', 'イ made', 'ウ making', 'エ to make')) + space(8)
         + qq('A2', en('If you (　　) free tomorrow, let\'s play tennis.') + chs('ア are', 'イ will be', 'ウ were', 'エ be')) + space(8))
    AANS = (ak('A1', 'イ　made', '車は「作られる」→ 受け身〈<b>be 動詞 ＋ 過去分詞</b>〉。make の過去分詞は made。')
            + ak('A2', 'ア　are', '<b>If（もし～なら）の中は、未来のことでも現在形</b>。will be にしない。'))
    B = ('<div style="margin-bottom:1.5mm">次の英文の（　）に最も適する語（句）を、ア～エの中から1つずつ選び、記号で答えなさい。</div>'
         + qq('(1)', en('This picture was (　　) by my grandfather.') + chs('ア take', 'イ took', 'ウ taken', 'エ taking'))
         + qq('(2)', en('(　　) Ken have to get up early tomorrow?') + chs('ア Do', 'イ Does', 'ウ Is', 'エ Has'))
         + qq('(3)', en('If it (　　) tomorrow, we will stay home.') + chs('ア rains', 'イ will rain', 'ウ rained', 'エ raining')))
    ASK = asklist([(1, "This picture was (　) by my grandfather.", "写真はとられた → 受け身"), (2, "(　) Ken have to ～?", "have to の疑問文"), (3, "If it (　) tomorrow", "If の中の時制")])
    QS = [card(1, "(1)", "受け身：be 動詞 ＋ 過去分詞", "写真は祖父に「とられた」。", '', "ウ　taken",
               [("ア", "take", "×", "形", ""), ("イ", "took", "×", "形", "過去形。was took とは言わない"), ("ウ", "taken", "○", "○", "take-took-taken"), ("エ", "taking", "×", "形", "進行形になり意味が合わない")], "by ～ があれば受け身を考える。"),
          card(2, "(2)", "have to の疑問文は Do／Does", "主語 Ken は3人称単数。", '', "イ　Does",
               [("ア", "Do", "×", "形", "主語が I・you・複数のとき"), ("イ", "Does", "○", "○", ""), ("ウ", "Is", "×", "形", ""), ("エ", "Has", "×", "形", "Has Ken to ～ とは言わない")], "have to は一般動詞と同じく Do／Does で疑問文。"),
          card(3, "(3)", "If の中は現在形", "明日雨が降れば。", '', "ア　rains",
               [("ア", "rains", "○", "○", "3単現の s"), ("イ", "will rain", "×", "時", "If の中に will は使わない"), ("ウ", "rained", "×", "時", ""), ("エ", "raining", "×", "形", "")], "tomorrow があっても If の中は現在形。")]
    eprint('eigo', Y, '大問6', '適語（句）選択', '① by ～ があれば受け身（be ＋ 過去分詞） ② have to の疑問文は Do／Does ③ If の中は未来でも現在形',
           A, AANS, B, ASK + ''.join(QS), out(6), btime='目標 3分（本番の大問6と同じ3問）', atime='目標 各2分')


# ============================ 大問7 ============================
def e7():
    A = (qq('A1', 'わたしは犬よりねこのほうが好きです。<br>' + en('I like (ア better　イ cats　ウ than) dogs.')) + space(10)
         + qq('A2', '何か温かい食べ物がほしい。<br>' + en('I want something (ア hot　イ eat　ウ to).')) + space(10))
    AANS = (ak('A1', 'イ → ア → ウ（cats better than）', '「B より A が好き」＝ <b>like A better than B</b>。')
            + ak('A2', 'ア → ウ → イ（hot to eat）', '〈<b>something ＋ 形容詞 ＋ to ～</b>〉＝「何か～な…するもの」。形容詞は something のあと。'))
    B = ('<div style="margin-bottom:1.5mm">日本文の意味になるように、（　）内のア～エの語（句）を並べかえて、記号で答えなさい。</div>'
         + qq('(1)', 'わたしは夏より冬のほうが好きです。<br>' + en('I (ア better　イ winter　ウ like　エ than) summer.'))
         + qq('(2)', '塩をとってくれませんか。<br>' + en('Can you (ア me　イ pass　ウ the salt　エ please)?'))
         + qq('(3)', '何か冷たい飲み物がほしい。<br>' + en('I want (ア cold　イ something　ウ drink　エ to).'))
         + qq('(4)', 'あなたは何回京都に行ったことがありますか。<br>' + en('(ア times　イ many　ウ how　エ have) you been to Kyoto?')))
    ASK = asklist([(1, "夏より冬のほうが好き", "like A better than B"), (2, "塩をとってくれませんか", "pass ＋ 人 ＋ もの"), (3, "何か冷たい飲み物", "something ＋ 形容詞 ＋ to ～"), (4, "何回行ったことがありますか", "How many times ＋ 現在完了の疑問文")])
    QS = [card(1, "(1)", "like A better than B", "B より A が好き。", chunks([("I like", "わたしは好き", 1), ("winter", "冬が", 4), ("better than summer", "夏よりも", 2)]), "ウ → イ → ア → エ", None, "better は好きなもの（winter）のあと。"),
          card(2, "(2)", "pass ＋ 人 ＋ もの", "わたしに塩を回す。", chunks([("Can you pass", "回してくれませんか", 1), ("me", "わたしに", 4), ("the salt, please", "塩を", 2)]), "イ → ア → ウ → エ", None, "人 → もの の順。please は最後。"),
          card(3, "(3)", "something ＋ 形容詞 ＋ to ～", "何か冷たい飲み物。", chunks([("I want", "ほしい", 1), ("something cold", "何か冷たい", 4), ("to drink", "飲むための", 2)]), "イ → ア → エ → ウ", None, "cold something としない。形容詞は something のあと。"),
          card(4, "(4)", "How many times ＋ have you ～?", "何回～したことがありますか。", chunks([("How many times", "何回", 1), ("have you", "あなたは", 4), ("been to Kyoto", "京都に行ったことが", 2)]), "ウ → イ → ア → エ", None, "How many のあとは複数名詞（times）。")]
    eprint('eigo', Y, '大問7', '並べかえ（整序）', '① like A better than B ② pass・give ＋ 人 ＋ もの ③ something ＋ 形容詞 ＋ to ～ ④ How many times ＋ 現在完了の疑問文',
           A, AANS, B, ASK + ''.join(QS), out(7), btime='目標 4分（本番の大問7と同じ4問）', atime='目標 各2分')


ALL = {1: e1, 2: e2, 3: e3, 4: e4, 5: e5, 6: e6, 7: e7}
if __name__ == '__main__':
    for k in ([int(a) for a in sys.argv[1:]] or list(ALL)):
        ALL[k]()
