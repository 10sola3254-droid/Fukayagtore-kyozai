# -*- coding: utf-8 -*-
"""東京成徳大深谷 2025年度 英語 類題プリント（大問1〜7）  python3 e2025.py [番号...]"""
import sys, os, re
from rcommon import *
from common import tbl

Y = '2025'
OUT = os.environ.get('RUIDAI_OUT', '/home/claude/ruidai_out')
OXH = ("", "選択肢の意味", "", "×の理由 ／ 本文のどこ")


def card(n, no, ttl, ask, lk, a, oxr, ms, extra=''):
    return qcard(n, no, "", ttl, askline(ask) + lk + extra + ans(a) + (ox(oxr, head=OXH) if oxr else '') + miss(ms))


def plain(s):
    return re.sub(r"\[\[\d:(.+?)\]\]", r"\1", s).replace(" / ", " ")


def en(s):
    return f'<span class="en">{s}</span>'


def out(n):
    return os.path.join(OUT, f'tokyoseitoku-{Y}-eigo-ruidai0{n}.pdf')


# ============================ 大問1 ============================
MAIL1 = [
    ("Hello Ms. Green,", "こんにちは、グリーン先生"),
    ("I have a favor to ask.", "お願いがあります。"),
    ("[[1:The speech contest will be held / on Saturday, November 15th,]] / [[1:and I have to send my speech / to the contest office / three weeks before that.]]",
     "スピーチコンテストは開かれます / 11月15日土曜日に、 / そしてスピーチ原稿を送らなければなりません / コンテストの事務局に / その3週間前に。"),
    ("[[2:My topic is food waste.]]", "わたしのテーマは食品ロスです。"),
    ("I want to talk about / how much food people throw away in Japan, / like food left at restaurants / and food that is too old to sell at stores.",
     "話したいです / 日本の人がどれだけの食べ物を捨てているかを / レストランで残される食べ物や / 古くなって店で売れない食べ物のような。"),
    ("I also want to talk about / what we can do, / like buying only what we need.", "話したいこともあります / わたしたちに何ができるか / 必要な物だけを買うことのような。"),
    ("I wrote a speech, / [[3:but I don't know / how to make it interesting / for the listeners.]]", "スピーチを書きましたが、 / わかりません / それをおもしろくする方法が / 聞く人にとって。"),
    ("Could you give me some advice?", "何か助言をいただけませんか。"),
    ("Also, / I am not good at speaking / in front of many people.", "それと、 / 話すのが得意ではありません / たくさんの人の前で。"),
    ("How can I practice? / Yuto", "どうやって練習すればいいですか。 / ユウト"),
]
MAIL2 = [
    ("Hi Yuto,", "こんにちは、ユウト"),
    ("Thank you for your e-mail. / Food waste is a great topic! / Here are some ideas.", "メールをありがとう。 / 食品ロスはすばらしいテーマです！ / いくつかアイデアがあります。"),
    ("[[4:First, / start your speech with a question,]] / like \"How much food do you throw away every day?\"", "まず、 / スピーチを質問で始めなさい / 「あなたは毎日どれだけの食べ物を捨てていますか」のような。"),
    ("Listeners will start thinking / about the topic.", "聞く人は考え始めるでしょう / そのテーマについて。"),
    ("[[5:Then, / don't just say numbers.]] / [[5:Show a picture / or tell a story from your own life.]]", "それから、 / 数字を言うだけにしないで。 / 写真を見せたり / 自分の生活の話をしたりしなさい。"),
    ("It will help listeners understand.", "それは聞く人が理解するのを助けます。"),
    ("[[6:In the end, / tell them one thing / they can do from tomorrow.]]", "最後に、 / 1つのことを伝えなさい / 明日からできる。"),
    ("A short message / is easy to remember.", "短いメッセージは / 覚えやすいです。"),
    ("To practice, / read your speech aloud / to your family every night.", "練習するには、 / スピーチを声に出して読みなさい / 毎晩家族に。"),
    ("You can also record your voice / and listen to it.", "自分の声を録音して / 聞くこともできます。"),
    ("[[8:If you want me to check your speech, / bring it to the teachers' room / by next Friday.]] / Ms. Green", "わたしにスピーチを見てほしければ、 / 職員室に持ってきなさい / 次の金曜日までに。 / グリーン"),
]


def mailbox(head, rows, marked=False):
    body = ''.join(sl(e, j) for e, j in rows) if marked else ''.join(f'{plain(e)} ' for e, j in rows)
    return f'<div class="notice" style="margin:1mm 0 2mm"><div style="font-weight:bold;font-size:9.5pt">{head}</div>{body}</div>' if not marked else para(head) + body


def e1():
    A = (qq('A1', '次の文を読んで、発表の日まで何週間あるかを答えなさい。<br>' + en('Today is Tuesday, May 6th. Our presentation is on Tuesday, June 3rd.')) + space(22)
         + qq('A2', '次の文を読んで、2番目にすることを選びなさい。<br>' + en('"First, write down your ideas. Then, choose the best one. In the end, make a poster about it."')
              + chs('ア ポスターを作る', 'イ 一番よいアイデアを選ぶ', 'ウ アイデアを書き出す', 'エ ポスターを見せる')) + space(15))
    AANS = (ak('A1', '4週間', '5月6日から1週間ずつ数える：5/13（1）→ 5/20（2）→ 5/27（3）→ <b>6/3（4）</b>。同じ曜日（火曜日）なので、ちょうど4週間。<br>'
               '計算でも：5月は31日まで → 5月6日から5月31日まで25日 ＋ 6月3日まで3日 ＝ 28日 ＝ 7×<b>4</b>。')
            + ak('A2', 'イ', '<b>First</b>（まず）→ <b>Then</b>（それから）→ <b>In the end</b>（最後に）の順。2番目は Then のあと choose the best one ＝ 一番よいアイデアを選ぶ。'))
    intro = en('Yuto is a junior high school student. He is going to join an English speech contest, so he sends an e-mail to Ms. Green, his ALT, for advice.')
    B = ('<div class="ex" style="text-indent:0">' + intro
         + mailbox('Yuto\'s e-mail　Subject: Help with My Speech　Thursday, October 9th', MAIL1)
         + mailbox('Ms. Green\'s e-mail　Subject: Re: Help with My Speech　Saturday, October 11th', MAIL2)
         + '<div class="small" style="color:#555">〔注〕favor 頼みごと　contest office コンテストの事務局　food waste 食品ロス　throw away 捨てる　record 録音する</div></div>'
         + qq('(1)', 'ユウトが、早めにスピーチ原稿を仕上げなければならないのはなぜですか。<br>ア コンテストの3週間前に、原稿を事務局に送らなければならないから。<br>イ グリーン先生が、原稿を毎晩読みたいと言ったから。<br>ウ コンテストが11月の最初の土曜日に開かれるから。<br>エ 家族の前で、毎日スピーチをしなければならないから。')
         + qq('(2)', 'ユウトのスピーチのテーマは何ですか。' + chs('ア 環境汚染', 'イ 食品ロス', 'ウ 日本の伝統料理', 'エ 健康的な食事'))
         + qq('(3)', 'ユウトがグリーン先生に助けを求めていることの1つは何ですか。<br>ア スピーチを聞く人にとっておもしろくする方法。　イ 食品ロスの数字の調べ方。<br>ウ 英語の発音のしかた。　エ スピーチの題名の決め方。')
         + qq('(4)', 'グリーン先生によると、スピーチはどのように始めるべきですか。' + chs('ア 聞く人に質問をする', 'イ 数字を見せる', 'ウ 自己紹介をする', 'エ 短いメッセージを言う'))
         + qq('(5)', 'グリーン先生によると、始めの部分のあと、どのように話すべきですか。<br>ア 数字だけを言うのではなく、写真を見せたり自分の生活の話をしたりする。<br>イ できるだけ多くの数字を正確に言う。<br>ウ 聞く人に何回も質問をする。<br>エ 原稿を見ずに、短く話す。')
         + qq('(6)', 'グリーン先生によると、最後に何を話すべきですか。<br>ア 明日からできることを1つ伝える。　イ 食品ロスの数字をまとめる。<br>ウ 自分の家族の話をする。　エ もう一度最初の質問をする。')
         + qq('(7)', 'ユウトがグリーン先生のメールを受け取った日から、コンテストの日まで何週間ありますか。' + chs('ア 3週間', 'イ 4週間', 'ウ 5週間', 'エ 6週間'))
         + qq('(8)', 'ユウトがグリーン先生にスピーチ原稿を見てほしいとき、どうすればよいですか。<br>ア 次の金曜日までに職員室に持っていく。　イ その日のうちにメールで送る。<br>ウ 家族に読んでもらってから送る。　エ 声を録音して先生に送る。'))
    ASK = asklist([(1, "早めに原稿を仕上げる理由", "コンテストの日より前にあること"), (2, "スピーチのテーマ", "My topic is ～"), (3, "助けを求めていること", "I don't know ～（わからない）"),
                   (4, "どう始めるか", "First（まず）のあと"), (5, "そのあとどう話すか", "Then（それから）のあと"), (6, "最後に何を話すか", "In the end（最後に）のあと"),
                   (7, "メールを受け取ってからコンテストまで何週間", "グリーン先生のメールの日付とコンテストの日"), (8, "原稿を見てほしいときどうする", "If you want me to check ～")])
    WD = words([("favor", "フェイヴァー", "頼みごと"), ("be held", "ヘルド", "開かれる"), ("contest office", "コンテスト オフィス", "コンテストの事務局"), ("topic", "タピック", "テーマ"),
                ("food waste", "フード ウェイスト", "食品ロス"), ("throw away", "スロウ アウェイ", "捨てる"), ("listener", "リスナー", "聞く人"), ("advice", "アドヴァイス", "助言"),
                ("in front of ～", "フロント", "～の前で"), ("practice", "プラクティス", "練習する"), ("aloud", "アラウド", "声に出して"), ("record", "リコード", "録音する"),
                ("teachers' room", "ティーチャーズ ルーム", "職員室"), ("in the end", "エンド", "最後に")])
    P = passage("本文（ユウトとグリーン先生のEメール）",
                sl("Yuto is a junior high school student. / He is going to join an English speech contest, / so he sends an e-mail to Ms. Green, his ALT, / for advice.",
                   "ユウトは中学生です。 / 英語のスピーチコンテストに出る予定なので、 / ALT のグリーン先生にメールを送ります / 助言を求めて。")
                + mailbox('ユウトのメール　件名：スピーチを手伝って　10月9日（木）', MAIL1, True)
                + mailbox('グリーン先生のメール　件名：Re: スピーチを手伝って　10月11日（土）', MAIL2, True))
    QS = [card(1, "(1)", "「しなければならないこと」から理由を読む", "早めに仕上げる理由。", link(1, [("早めに仕上げる", "", "I have to send my speech … three weeks before that", "コンテストの3週間前に送らなければならない")]), "ア",
               [("ア", "3週間前に事務局に送る", "○", "○", "have to send … three weeks before"), ("イ", "先生が毎晩読みたい", "×", "人", "毎晩読むのは家族に向けてユウトがすること"), ("ウ", "11月の最初の土曜日", "×", "ない", "15日は第3土曜日"), ("エ", "毎日家族の前で", "×", "ない", "練習のアドバイスで、理由ではない")],
               "have to ～（～しなければならない）の文が理由になる。"),
          card(2, "(2)", "テーマは My topic is ～", "スピーチのテーマ。", link(2, [("テーマ", "", "My topic is food waste.", "食品ロス")]), "イ",
               [("ア", "環境汚染", "×", "ない", ""), ("イ", "食品ロス", "○", "○", "food waste"), ("ウ", "伝統料理", "×", "ない", "restaurants が出てくるが料理の話ではない"), ("エ", "健康的な食事", "×", "ない", "")], "food（食べ物）だけを見て料理や食事を選ばない。waste（むだ）まで読む。"),
          card(3, "(3)", "助けてほしいことは「わからない」の文", "助けを求めていること。", link(3, [("助けを求める", "", "I don't know how to make it interesting for the listeners", "聞く人にとっておもしろくする方法がわからない")]), "ア",
               [("ア", "おもしろくする方法", "○", "○", "I don't know how to make it interesting"), ("イ", "数字の調べ方", "×", "ない", ""), ("ウ", "発音", "×", "ない", ""), ("エ", "題名の決め方", "×", "ない", "")], "もう1つの相談（人前で話すのが苦手）も「助け」だが、選択肢にあるのはア。"),
          card(4, "(4)", "First（まず）のあとを読む", "スピーチの始め方。", link(4, [("始め方", "", "First, start your speech with a question", "まず、質問で始める")]), "ア",
               [("ア", "質問をする", "○", "○", "start … with a question"), ("イ", "数字を見せる", "×", "逆", "Then で「数字だけにしない」"), ("ウ", "自己紹介", "×", "ない", ""), ("エ", "短いメッセージ", "×", "時", "In the end（最後）にすること")], "順番を表す語（First／Then／In the end）に印をつけてから読む。"),
          card(5, "(5)", "Don't just ～ ＝ ～するだけではだめ", "始めの部分のあと。", link(5, [("そのあと", "", "Then, don't just say numbers. Show a picture or tell a story from your own life.", "数字だけでなく写真や自分の話")]), "ア",
               [("ア", "写真や自分の生活の話", "○", "○", "Show a picture or tell a story"), ("イ", "多くの数字を正確に", "×", "逆", "don't just say numbers"), ("ウ", "何回も質問", "×", "ない", "質問は始めだけ"), ("エ", "原稿を見ずに短く", "×", "ない", "")], "just（～だけ）を読み落とすと、イを選んでしまう。"),
          card(6, "(6)", "In the end（最後に）のあと", "最後に話すこと。", link(6, [("最後に", "", "In the end, tell them one thing they can do from tomorrow.", "明日からできることを1つ")]), "ア",
               [("ア", "明日からできること1つ", "○", "○", "one thing they can do from tomorrow"), ("イ", "数字をまとめる", "×", "ない", ""), ("ウ", "家族の話", "×", "ない", "家族は練習の相手"), ("エ", "最初の質問をもう一度", "×", "ない", "")], "A short message is easy to remember. は「なぜ短く1つか」の理由。"),
          card(7, "(7)", "2つの日付から週の数を数える", "先生のメールを受け取った日 → コンテストの日。", link(7, [("受け取った日", "", "Saturday, October 11th", "先生のメールの日付"), ("コンテストの日", "", "Saturday, November 15th", "")]), "ウ",
               [("ア", "3週間", "×", "一部", "原稿のしめ切りの話"), ("イ", "4週間", "×", "ない", ""), ("ウ", "5週間", "○", "○", "10/11→18→25→11/1→8→15"), ("エ", "6週間", "×", "ない", "ユウトのメール（10/9）から数えてもちがう")],
               "ユウトのメールの日（10/9）ではなく、先生のメールの日（10/11）から数える。どちらも土曜日なので1週間ずつ数えればよい。",
               extra='<div class="small">10月は31日まで：10/11 → 10/18（1）→ 10/25（2）→ 11/1（3）→ 11/8（4）→ <b>11/15（5）</b></div>'),
          card(8, "(8)", "If you want me to ～ ＝ わたしに～してほしければ", "原稿を見てほしいとき。", link(8, [("見てほしい", "", "If you want me to check your speech, bring it to the teachers' room by next Friday.", "次の金曜日までに職員室へ")]), "ア",
               [("ア", "次の金曜日までに職員室へ", "○", "○", "bring it to the teachers' room"), ("イ", "メールで送る", "×", "ない", ""), ("ウ", "家族に読んでもらう", "×", "一部", "練習のしかた"), ("エ", "録音して送る", "×", "一部", "録音は自分で聞く練習")], "bring（持ってくる）と by（～までに）をセットで読む。")]
    eprint('eigo', Y, '大問1', '長文読解（Eメール）', '① 理由は have to ～／because の文 ② テーマは My topic is ～ ③ 助けてほしいことは I don\'t know ～ ④ 順番の語 First → Then → In the end ⑤ 日付の差は同じ曜日なら1週間ずつ数える ⑥ If you want me to ～ ＝ してほしければ',
           A, AANS, B, ASK + WD + P + ''.join(QS), out(1), btime='目標 15分（本番の大問1と同じ8問）', atime='目標 各3分')


# ============================ 大問2 ============================
COURSE = ('<table><tr><th>Course</th><th>Length</th><th>Highlights</th></tr>'
          '<tr><td>Canada (Vancouver)</td><td>3 weeks</td><td>Go hiking in the mountains and see wild animals</td></tr>'
          '<tr><td>Australia (Cairns)</td><td>2 weeks</td><td>Swim in the sea and help take care of koalas at a zoo</td></tr>'
          '<tr><td>New Zealand (Auckland)</td><td>1 week</td><td>Visit a farm and ride horses</td></tr>'
          '<tr><td>the U.K. (London)</td><td>2 weeks</td><td>Visit famous museums and see a musical</td></tr></table>')
SCHED = ('<table style="margin-top:1.5mm"><tr><th>Schedule</th><th></th></tr>'
         '<tr><td>☆ Information Meeting<br>April 12</td><td>Learn about each course with your parents.</td></tr>'
         '<tr><td>☆ Choose Your Course<br>By April 30</td><td>Students must choose one course and give the form to their homeroom teacher.</td></tr>'
         '<tr><td>☆ Payment</td><td>Students need to make two payments. The first payment is due May 20, and the second payment is due June 20. Each payment is 50%.</td></tr>'
         '<tr><td>☆ Pack Your Bags<br>By July 18</td><td>Students must pack everything they need and bring their suitcases to school.</td></tr>'
         '<tr><td>☆ Departure<br>July 22</td><td>Meet at the school gate at 6:00 a.m.</td></tr></table>')


def e2():
    A = (qq('A1', '（　）に入る語を選びなさい。<br>' + en('(　　) student in this class has a tablet.') + chs('ア Each', 'イ All', 'ウ Many', 'エ Both')) + space(12)
         + qq('A2', '次の表を見て、Ken が参加できる講座を選びなさい。Ken は、夏休みのうち<b>8月1日から8月5日</b>だけ家にいません。'
              '<div class="notice" style="margin:1mm 0">' + en('Art Class: Aug. 3 – Aug. 4 ／ Cooking Class: Jul. 30 – Aug. 2 ／ Science Class: Aug. 7 – Aug. 8 ／ Music Class: Aug. 4 – Aug. 6') + '</div>'
              + chs('ア Art Class', 'イ Cooking Class', 'ウ Science Class', 'エ Music Class')) + space(12))
    AANS = (ak('A1', 'ア　Each', '動詞が <b>has</b>（3人称単数）→ 主語は単数。<b>Each ＋ 単数名詞</b>（student）＝「それぞれの～」。All・Many・Both のあとは複数名詞（students）で、動詞は have。')
            + ak('A2', 'ウ　Science Class', 'いない日（8/1〜8/5）と重なるかを1つずつ見る。Art（8/3〜4）×、Cooking（〜8/2）×、Music（8/4〜）×、<b>Science（8/7〜8/8）</b>だけ重ならない。'))
    B = ('<div class="ex"><p>' + en('Minami Junior High School is planning summer English courses for students. ( ① ) course offers a chance to study English and enjoy the local culture. '
                                   'The courses ( ② ) one to three weeks, and students will stay with host families. Please read the information below.') + '</p>'
         f'<div class="notice">{COURSE}{SCHED}</div>'
         '<div class="small" style="color:#555">〔注〕offer 提供する　local 地元の　host family ホームステイ先の家族　highlight 見どころ　koala コアラ　payment 支払い　due しめ切りの　departure 出発</div></div>'
         + qq('(1)', '( ① ) に入る語を選びなさい。' + chs('ア Each', 'イ All', 'ウ Many', 'エ Both'))
         + qq('(2)', '( ② ) に入る語を選びなさい。' + chs('ア last', 'イ lasts', 'ウ lasting', 'エ to last'))
         + qq('(3)', '動物の世話を手伝うことができるコースはどこですか。' + chs('ア カナダ', 'イ オーストラリア', 'ウ ニュージーランド', 'エ イギリス'))
         + qq('(4)', 'イギリスのコースの期間はどれくらいですか。' + chs('ア 1週間', 'イ 2週間', 'ウ 3週間', 'エ 4週間'))
         + qq('(5)', '生徒はいつまでにコースを選ばなければなりませんか。' + chs('ア 4月12日', 'イ 4月30日', 'ウ 5月20日', 'エ 7月18日'))
         + qq('(6)', en('How many payments do students need to make?') + '<br>' + en('ア Two payments.　イ May 20 and June 20.　ウ To join the course.　エ Each payment is 50%.'))
         + qq('(7)', en('What is the last date to bring suitcases to school?') + '<br>' + en('ア April 30.　イ June 20.　ウ July 18.　エ July 22.')))
    ASK = asklist([(1, "( ① ) course offers …", "course と offers の形（単数か複数か）"), (2, "The courses ( ② ) one to three weeks", "主語のあとに動詞がない"),
                   (3, "動物の世話を手伝えるコース", "表の Highlights で take care of"), (4, "イギリスのコースの期間", "表の the U.K. の行 × Length の列"),
                   (5, "いつまでにコースを選ぶか", "☆ Choose Your Course の行"), (6, "How many payments ～?（何回支払う？）", "☆ Payment の行"), (7, "What is the last date ～?（スーツケースの最終日）", "☆ Pack Your Bags の行")])
    WD = words([("offer", "オファー", "提供する"), ("chance", "チャンス", "機会"), ("local", "ローカル", "地元の"), ("last", "ラスト", "（期間が）続く"),
                ("host family", "ホウスト ファミリィ", "ホームステイ先の家族"), ("highlight", "ハイライト", "見どころ"), ("wild", "ワイルド", "野生の"),
                ("take care of ～", "テイク ケア", "～の世話をする"), ("form", "フォーム", "申込書"), ("payment", "ペイメント", "支払い"), ("due", "デュー", "しめ切りの"),
                ("pack", "パック", "荷造りする"), ("suitcase", "スートケイス", "スーツケース"), ("departure", "ディパーチャー", "出発")])
    T = mk('<table class="ox" style="margin:0.6mm 0 1mm"><tr><th>Course</th><th>Length（期間）</th><th>Highlights（見どころ）</th></tr>'
           '<tr><td>Canada<br><span class="small">カナダ</span></td><td>3 weeks</td><td>Go hiking in the mountains and see wild animals<br><span class="small">山でハイキング、野生動物を見る</span></td></tr>'
           '<tr><td>[[3:Australia]]<br><span class="small">オーストラリア</span></td><td>2 weeks</td><td>Swim in the sea and [[3:help take care of koalas]] at a zoo<br><span class="small">海で泳ぎ、動物園でコアラの世話を手伝う</span></td></tr>'
           '<tr><td>New Zealand<br><span class="small">ニュージーランド</span></td><td>1 week</td><td>Visit a farm and ride horses<br><span class="small">農場に行き、馬に乗る</span></td></tr>'
           '<tr><td>[[4:the U.K.]]<br><span class="small">イギリス</span></td><td>[[4:2 weeks]]</td><td>Visit famous museums and see a musical<br><span class="small">有名な博物館、ミュージカル</span></td></tr></table>'
           '<table class="ox" style="margin:0.6mm 0 1mm"><tr><th style="width:34mm">Schedule</th><th>予定（英語）</th><th style="width:44mm">意味</th></tr>'
           '<tr><td>Information Meeting<br>April 12</td><td><span class="en">Learn about each course with your parents.</span></td><td>説明会：保護者とコースについて知る</td></tr>'
           '<tr><td>[[5:Choose Your Course]]<br>[[5:By April 30]]</td><td><span class="en">Students must choose one course and give the form to their homeroom teacher.</span></td><td>しめ切り：1つ選び、申込書を担任に出す</td></tr>'
           '<tr><td>Payment</td><td><span class="en">Students need to make [[6:two payments]]. The first payment is due May 20, and the second payment is due June 20. Each payment is 50%.</span></td><td>支払いは2回（5/20と6/20、半分ずつ）</td></tr>'
           '<tr><td>[[7:Pack Your Bags]]<br>[[7:By July 18]]</td><td><span class="en">Students must pack everything they need and [[7:bring their suitcases to school]].</span></td><td>荷造りしてスーツケースを学校へ</td></tr>'
           '<tr><td>Departure<br>July 22</td><td><span class="en">Meet at the school gate at 6:00 a.m.</span></td><td>出発：朝6時に校門</td></tr></table>')
    P = passage("本文（夏の英語コース）",
                sl("Minami Junior High School is planning / summer English courses for students.", "南中学校は計画しています / 生徒のための夏の英語コースを。")
                + sl("[[1:( ① ) course offers]] / a chance to study English / and enjoy the local culture.", "それぞれの（①）コースは提供します / 英語を勉強する機会を / そして地元の文化を楽しむ（機会を）。")
                + sl("[[2:The courses ( ② ) one to three weeks,]] / and students will stay with host families.", "コースは1〜3週間続き（②）、 / 生徒はホームステイ先の家族の家に泊まります。")
                + sl("Please read the information below.", "下の案内を読んでください。") + T)
    QS = [card(1, "(1)", "動詞の形で主語の数を決める", "( ① ) course offers：course も offers も単数の形。", link(1, [("( ① ) course offers", "", "Each ＋ 単数名詞 ＋ 3単現", "それぞれの～")]), "ア　Each",
               [("ア", "Each　それぞれの", "○", "○", "単数名詞・3単現 offers と合う"), ("イ", "All　すべての", "×", "形", "All courses offer（複数）"), ("ウ", "Many　多くの", "×", "形", "複数名詞が続く"), ("エ", "Both　両方の", "×", "形", "2つのものに使い、複数名詞が続く")], "意味だけで All を選ばない。course（単数）と offers（s がつく）を見る。"),
          card(2, "(2)", "主語のあとに動詞がない → 動詞を入れる", "The courses（複数）＋（　）＋ one to three weeks。", link(2, [("( ② )", "", "The courses last one to three weeks", "コースは1〜3週間続く")]), "ア　last",
               [("ア", "last　続く", "○", "○", "複数の主語 → s なし"), ("イ", "lasts", "×", "形", "主語が複数なので s はつかない"), ("ウ", "lasting", "×", "形", "be 動詞がない"), ("エ", "to last", "×", "形", "文に動詞がなくなる")], "last は「最後の」だけでなく、動詞「続く」もある。"),
          card(3, "(3)", "表の Highlights で言いかえをさがす", "動物の世話を手伝う。", link(3, [("動物の世話を手伝う", "", "help take care of koalas at a zoo", "動物園でコアラの世話を手伝う")]), "イ",
               [("ア", "カナダ", "×", "一部", "野生動物を「見る」だけ"), ("イ", "オーストラリア", "○", "○", "help take care of koalas"), ("ウ", "ニュージーランド", "×", "一部", "馬に「乗る」"), ("エ", "イギリス", "×", "ない", "")], "動物が出てくる行は3つ。「世話を手伝う」まで合うのは1つだけ。"),
          card(4, "(4)", "行（国）と列（Length）が交わる所", "イギリスの期間。", link(4, [("イギリス", "", "the U.K.", "Length の列 → 2 weeks")]), "イ",
               [("ア", "1週間", "×", "ない", "ニュージーランド"), ("イ", "2週間", "○", "○", "the U.K. の行"), ("ウ", "3週間", "×", "ない", "カナダ"), ("エ", "4週間", "×", "ない", "")], "オーストラリアも2週間。行をまちがえても答えが合ってしまうので、指でおさえて読む習慣を。"),
          card(5, "(5)", "By ～ ＝ ～までに", "コースを選ぶしめ切り。", link(5, [("いつまでに選ぶ", "", "Choose Your Course: By April 30", "4月30日までに")]), "イ",
               [("ア", "4月12日", "×", "時", "説明会"), ("イ", "4月30日", "○", "○", "Choose Your Course"), ("ウ", "5月20日", "×", "時", "1回目の支払い"), ("エ", "7月18日", "×", "時", "荷造り")], "日付が4つ以上あるときは、問題の言葉（選ぶ＝choose）を表でさがしてから日付を見る。"),
          card(6, "(6)", "How many ～? は「数」で答える", "支払いの回数。", link(6, [("How many payments", "", "Students need to make two payments.", "2回")]), "ア",
               [("ア", "Two payments.", "○", "○", "数を答えている"), ("イ", "May 20 and June 20.", "×", "形", "「いつ」の答え"), ("ウ", "To join the course.", "×", "形", "「何のため」の答え"), ("エ", "Each payment is 50%.", "×", "形", "「いくら」の答え")], "イの日付も2つだが、How many の答えは数。疑問詞に合う形を選ぶ。"),
          card(7, "(7)", "the last date ＝ 最後の日（しめ切り）", "スーツケースを学校に持ってくる最終日。", link(7, [("bring suitcases to school", "", "Pack Your Bags: By July 18 … bring their suitcases to school", "7月18日まで")]), "ウ",
               [("ア", "April 30.", "×", "時", "コースを選ぶ"), ("イ", "June 20.", "×", "時", "2回目の支払い"), ("ウ", "July 18.", "○", "○", "Pack Your Bags"), ("エ", "July 22.", "×", "時", "出発の日")], "出発日（July 22）を選ばない。スーツケースは出発より前に学校へ。")]
    eprint('eigo', Y, '大問2', '長文読解（案内・表）', '① 空所は「形」で決める：Each＋単数＋3単現、主語のあとに動詞 ② 表の問題は問題の言葉を表でさがす（行×列） ③ By ～＝～までに ④ 英語の質問は疑問詞（How many／What date）に合う答え',
           A, AANS, B, ASK + WD + P + ''.join(QS), out(2), btime='目標 12分（本番の大問2と同じ7問）', atime='目標 各3分')


# ============================ 大問3 ============================
CHAT = [("①", "Emma", "Hi, Haruto. / [[1:Sota's birthday is next Sunday.]] / [[1:What should we give him?]]", "こんにちは、ハルト。 / ソウタの誕生日は今度の日曜日だよ。 / 何をあげたらいいかな？"),
        ("②", "Haruto", "How about a soccer ball? / He plays soccer every day.", "サッカーボールはどう？ / 毎日サッカーをしているよ。"),
        ("③", "Emma", "[[2:He already has a lot of balls.]] / [[2:I think a T-shirt of his favorite team is better.]]", "ボールはもうたくさん持っているよ。 / 好きなチームのTシャツのほうがいいと思う。"),
        ("④", "Haruto", "That's a good idea. / He can wear it / when he watches games.", "いい考えだね。 / それを着られるね / 試合を見るときに。"),
        ("⑤", "Emma", "Let's go to the sports shop / near the station / on Saturday.", "スポーツ店に行こう / 駅の近くの / 土曜日に。"),
        ("⑥", "Haruto", "Sure. / The shop opens at ten. / Shall we meet at ten?", "いいよ。 / 店は10時に開くよ。 / 10時に会おうか？"),
        ("⑦", "Emma", "[[4:I have a piano lesson until eleven.]] / [[4:How about eleven thirty?]]", "11時までピアノのレッスンがあるの。 / 11時半はどう？"),
        ("⑧", "Haruto", "OK. / I'll make a birthday card, too.", "わかった。 / ぼくは誕生日カードも作るよ。"),
        ("⑨", "Emma", "Great. / [[3:I'll bring some colored pens,]] / so we can write messages on it / at lunch.", "いいね。 / わたしは色ペンを持っていくね、 / そうすればカードにメッセージを書けるね / お昼に。")]


def e3():
    A = (qq('A1', '会話を読んで、質問の答えを選びなさい。<br>' + en('A: I\'ll bring sandwiches for the picnic.　B: Great. Then I\'ll bring some drinks.') + '<br>'
            + en('Q: What will B bring?') + '<br>' + en('ア Sandwiches.　イ Some drinks.　ウ A picnic sheet.　エ Some fruit.')) + space(12)
         + qq('A2', '会話を読んで、2人が会う時刻を選びなさい。<br>' + en('A: The movie starts at three. Let\'s meet at three.　B: I want to buy popcorn first. How about two forty?　A: OK.') + '<br>'
              + chs('ア 2:00', 'イ 2:40', 'ウ 3:00', 'エ 3:40')) + space(12))
    AANS = (ak('A1', 'イ', '質問の主語は <b>B</b>。B の発言 Then <b>I\'ll bring some drinks</b>. の I ＝ B。サンドイッチを持ってくるのは A。'
               '<br><span class="r">まちがえやすい：</span>最初に出てきた物（sandwiches）を選ばない。「だれが」を先に決める。')
            + ak('A2', 'イ', '時刻が2つ出てくる。three は映画の始まりで、最初の案。B が How about two forty?（2時40分はどう？）と言いかえ、A が OK と答えている → <b>2:40</b>。'))
    B = ('<div class="ex" style="text-indent:0">' + ''.join(f'<div><b>{n} {w}:</b> {plain(e)}</div>' for n, w, e, j in CHAT) + '</div>'
         + qq('(1)', en('What are Emma and Haruto deciding on?') + '<br>' + en('ア A birthday present for Sota.　イ A soccer team to join.<br>ウ A time to play soccer.　エ A shop to work at.'))
         + qq('(2)', en('Why does Emma prefer a T-shirt to a soccer ball?') + '<br>' + en('ア Because Sota already has a lot of balls.<br>イ Because T-shirts are cheaper than balls.<br>ウ Because Sota doesn\'t play soccer.<br>エ Because Haruto wants a T-shirt.'))
         + qq('(3)', en('What is one thing Emma plans to bring?') + '<br>' + en('ア A birthday card.　イ Some colored pens.　ウ A soccer ball.　エ A T-shirt.'))
         + qq('(4)', en('What time do they plan to meet on Saturday?') + '<br>' + en('ア At ten.　イ At eleven.　ウ At eleven thirty.　エ At twelve.')))
    ASK = asklist([(1, "What are … deciding on?（何を決めている？）", "会話の始まりの話題"), (2, "Why does Emma prefer A to B?（なぜBよりAがいい？）", "エマが T-shirt をすすめる発言"),
                   (3, "What is one thing Emma plans to bring?（エマが持っていくもの）", "bring と主語 I（エマ）"), (4, "What time … meet?（何時に会う？）", "時刻が2つ出てくる")])
    WD = words([("birthday", "バースデイ", "誕生日"), ("How about ～?", "ハウ アバウト", "～はどう？"), ("already", "オールレディ", "もう"), ("favorite", "フェイヴァリット", "大好きな"),
                ("wear", "ウェア", "着る"), ("Shall we ～?", "シャル ウィ", "（いっしょに）～しようか"), ("until", "アンティル", "～まで"), ("colored pen", "カラード ペン", "色ペン"),
                ("decide on ～", "ディサイド", "～に決める"), ("prefer A to B", "プリファー", "BよりAを好む")])
    P = passage("本文（エマとハルトの会話）", ''.join(sl(e, j, spk=f"{n} {w}") for n, w, e, j in CHAT))
    QS = [card(1, "(1)", "話題は会話の始まりで決まる", "2人が決めていること。", link(1, [("deciding on", "", "Sota's birthday is next Sunday. What should we give him?", "誕生日に何をあげるか")]), "ア",
               [("ア", "ソウタへの誕生日プレゼント", "○", "○", "①"), ("イ", "入るサッカーチーム", "×", "ない", ""), ("ウ", "サッカーをする時刻", "×", "ない", "時刻は会う時間"), ("エ", "働く店", "×", "ない", "店は買いに行く所")], "soccer が何回も出るが、話題はプレゼント。"),
          card(2, "(2)", "prefer A to B ＝ B より A がいい", "サッカーボールより Tシャツがいい理由。", link(2, [("prefer a T-shirt", "", "He already has a lot of balls. I think a T-shirt … is better.", "ボールはもうたくさん持っている")]), "ア",
               [("ア", "ボールをたくさん持っている", "○", "○", "③"), ("イ", "Tシャツのほうが安い", "×", "ない", "値段の話はない"), ("ウ", "サッカーをしない", "×", "逆", "② 毎日している"), ("エ", "ハルトがほしい", "×", "人", "")], "④の「試合を見るときに着られる」はハルトの言葉。エマの理由は③。"),
          card(3, "(3)", "bring の主語がだれかを見る", "エマが持っていくもの。", link(3, [("Emma plans to bring", "", "I'll bring some colored pens（⑨ エマ）", "色ペン")]), "イ",
               [("ア", "誕生日カード", "×", "人", "⑧ ハルトが作る"), ("イ", "色ペン", "○", "○", "⑨"), ("ウ", "サッカーボール", "×", "ない", ""), ("エ", "Tシャツ", "×", "ない", "これから店で買う")], "I が出てきたら、だれの発言かを左の名前で確かめる。"),
          card(4, "(4)", "時刻が2つ → あとで決まった方", "土曜日に会う時刻。", link(4, [("meet", "", "I have a piano lesson until eleven. How about eleven thirty?", "11時半")]), "ウ",
               [("ア", "10時", "×", "一部", "ハルトの最初の案（店が開く時刻）"), ("イ", "11時", "×", "一部", "ピアノのレッスンが終わる時刻"), ("ウ", "11時半", "○", "○", "⑦ → ⑧ OK"), ("エ", "12時", "×", "ない", "")], "最初の案（ten）で止めない。How about ～?（～はどう？）で言いかえ → OK で決まる。")]
    eprint('eigo', Y, '大問3', '会話文（チャット）', '① 疑問詞と主語に印をつける（What／Why／What time、Emma か Haruto か） ② 話題は会話の始まり ③ prefer A to B ＝ BよりA ④ I の発言はだれのものか ⑤ 時刻が2つ → How about ～? のあとの OK で決まる',
           A, AANS, B, ASK + WD + P + ''.join(QS), out(3), btime='目標 8分（本番の大問3と同じ4問）', atime='目標 各3分')


# ============================ 大問4 ============================
def defq(no, e, c):
    return qq(no, en(e) + chs(*c))


def e4():
    A = defq('A1', 'a room in a house where people cook food', ['ア bathroom', 'イ kitchen', 'ウ bedroom', 'エ garden']) + space(10) + defq('A2', 'a person who flies a plane', ['ア pilot', 'イ driver', 'ウ captain', 'エ singer']) + space(10)
    AANS = (ak('A1', 'イ　kitchen', '最初の名詞 <b>a room</b>（部屋）で仲間を決める → garden は部屋ではないので×。<b>where people cook food</b>（料理をする）で kitchen に決まる。')
            + ak('A2', 'ア　pilot', '<b>a person</b>（人）→ <b>who flies a plane</b>（飛行機を飛ばす）。driver は車、captain は船長・キャプテン。'))
    B = ('<div style="margin-bottom:1.5mm">次の英文が表す語を、ア～エの中から1つずつ選び、記号で答えなさい。</div>'
         + defq('(1)', 'a large animal that has a very long neck and lives in Africa', ['ア elephant', 'イ giraffe', 'ウ lion', 'エ zebra'])
         + defq('(2)', 'a machine that keeps food and drinks cold', ['ア oven', 'イ refrigerator', 'ウ microwave', 'エ air conditioner'])
         + defq('(3)', 'a sweet food that is made from milk, eggs and sugar, and is usually eaten cold', ['ア cheese', 'イ ice cream', 'ウ bread', 'エ butter'])
         + defq('(4)', 'a place where people go to see a doctor when they are sick', ['ア hospital', 'イ library', 'ウ station', 'エ post office']))
    ASK = asklist([(1, "a large animal that has a very long neck …", "大きな動物 ＋ 長い首"), (2, "a machine that keeps food and drinks cold", "機械 ＋ 食べ物を冷たく"),
                   (3, "a sweet food that is made from milk …", "あまい ＋ 牛乳から ＋ 冷たい"), (4, "a place where people go to see a doctor", "場所 ＋ 医者にみてもらう")])
    QS = [card(1, "(1)", "animal ＋ 体の特ちょう", "首がとても長く、アフリカにすむ大きな動物。", tbl(["選択肢", "large animal", "long neck", "Africa"], [["elephant（ゾウ）", "○", "×（長いのは鼻）", "○"], [">giraffe（キリン）", "○", "○", "○"], ["lion（ライオン）", "○", "×", "○"], ["zebra（シマウマ）", "○", "×", "○"]]), "イ　giraffe", None, "Africa だけで決めない。long neck（長い首）が決め手。"),
          card(2, "(2)", "machine that ～ ＝ ～する機械", "食べ物と飲み物を冷たく保つ機械。", tbl(["選択肢", "machine", "food and drinks", "cold"], [["oven（オーブン）", "○", "○", "×（温める）"], [">refrigerator（冷蔵庫）", "○", "○", "○"], ["microwave（電子レンジ）", "○", "○", "×（温める）"], ["air conditioner（エアコン）", "○", "×（部屋）", "○"]]), "イ　refrigerator", None, "cold だけでエアコンを選ばない。冷やすのは food and drinks。"),
          card(3, "(3)", "food ＋ 材料 ＋ 食べ方", "牛乳・卵・砂糖からできた、ふつう冷たくして食べるあまい食べ物。", tbl(["選択肢", "sweet", "milk, eggs, sugar", "cold"], [["cheese", "×", "△（牛乳だけ）", "△"], [">ice cream", "○", "○", "○"], ["bread", "△", "×（小麦粉）", "×"], ["butter", "×", "△（牛乳だけ）", "△"]]), "イ　ice cream", None, "made from milk だけで cheese・butter にしない。sweet と cold も合わせる。"),
          card(4, "(4)", "A place where ～ ＝ ～する場所", "病気のときに医者にみてもらいに行く場所。", tbl(["選択肢", "place", "see a doctor", ""], [[">hospital（病院）", "○", "○", "○"], ["library（図書館）", "○", "×（本）", "×"], ["station（駅）", "○", "×（電車）", "×"], ["post office（郵便局）", "○", "×（手紙）", "×"]]), "ア　hospital", None, "see a doctor ＝「医者にみてもらう」。「医者に会う」と考えても病院。")]
    eprint('eigo', Y, '大問4', '単語の定義', '① 最初の名詞（a large animal／a machine／a food／a place）で仲間を決める ② that ～／where ～ の説明を条件に分ける ③ 選択肢を表で1つずつ○×（1つの条件だけで決めない）',
           A, AANS, B, ASK + ''.join(QS), out(4), btime='目標 4分（本番の大問4と同じ4問）', atime='目標 各2分')


# ============================ 大問5 ============================
def kaki(no, a, b):
    return qq(no, en(f'{a}<br>{b}'))


def e5():
    A = kaki('A1', 'My room is smaller than yours.', 'Your room is (　　　) than mine.') + space(10) + kaki('A2', 'The game was interesting to me.', 'I was (　　　) in the game.') + space(10)
    AANS = (ak('A1', 'larger（bigger）', '主語が入れかわる（My room → Your room）→ <b>反対の意味</b>の比較級。smaller ⇔ larger／bigger。')
            + ak('A2', 'interested', '主語が「もの（The game）」→ <b>interesting</b>（おもしろい）。主語が「人（I）」→ <b>interested</b>（興味をもった）。be interested in ～ の形。'))
    B = ('<div style="margin-bottom:1.5mm">次の各組の英文がほぼ同じ内容になるように、（　）に適切な語を1語ずつ入れなさい。</div>'
         + kaki('(1)', 'This bag is heavier than that one.', 'That bag is (　　　) than this one.')
         + kaki('(2)', 'Tom can swim, and Ken can swim, too.', '(　　　) Tom and Ken can swim.')
         + kaki('(3)', 'The news was exciting to us.', 'We were (　　　) at the news.'))
    ASK = asklist([(1, "This bag is heavier than that one. → That bag is（　）than …", "主語が入れかわる → 反対の意味"), (2, "Tom …, and Ken …, too. → （　）Tom and Ken …", "AもBも両方"),
                   (3, "The news was exciting … → We were（　）at …", "主語が「もの」→「人」")])
    QS = [card(1, "(1)", "主語を入れかえたら反対の比較級", "This bag ⇔ That bag が入れかわっている。", steps(["上：This bag（重い）＞ that one", "下：That bag（　）＞ this one → 「あのかばんのほうが<b>軽い</b>」", "heavy の反対 light → 比較級 <b>lighter</b>"]), "lighter", None, "heavier をそのまま入れない。主語が入れかわったら意味は反対。"),
          card(2, "(2)", "both A and B ＝ AもBも両方", "トムも泳げる、ケンも泳げる → 2人とも。", steps(["上：Tom can swim, and Ken can swim, too.（トムもケンも）", "下：（　）Tom and Ken → <b>Both</b> Tom and Ken"]), "Both", None, "All は3人以上。2人なら both。文の始めなので大文字 B。"),
          card(3, "(3)", "-ing（もの）⇔ -ed（人）", "The news（もの）→ We（人）。", steps(["上：The news was <b>exciting</b>（わくわくさせる）", "下：主語が人 We → <b>excited</b>（わくわくした）", "be excited at ～ ＝ ～にわくわくする"]), "excited", None, "We were exciting は「わたしたちは人をわくわくさせる」になってしまう。")]
    eprint('eigo', Y, '大問5', '書きかえ（適語補充）', '① 2つの文を上下に並べ、変わった所に印をつける ② 主語が入れかわる比較 → 反対の意味の比較級 ③ AもBも → both A and B ④ 主語が「もの」→ -ing、「人」→ -ed',
           A, AANS, B, ASK + ''.join(QS), out(5), btime='目標 4分（本番の大問5と同じ3問）', atime='目標 各2分')


# ============================ 大問6 ============================
def e6():
    A = (qq('A1', en('"How (　　) does it take to walk to school?" "About ten minutes."') + chs('ア long', 'イ far', 'ウ many', 'エ old')) + space(8)
         + qq('A2', en('I enjoyed (　　) tennis with my friends yesterday.') + chs('ア play', 'イ to play', 'ウ playing', 'エ played')) + space(8))
    AANS = (ak('A1', 'ア　long', '答えが About ten minutes（時間の長さ）→ <b>How long</b>。How far はきょり（About two kilometers）、How many は数。')
            + ak('A2', 'ウ　playing', '<b>enjoy のあとは ～ing</b>（enjoy to play とは言わない）。enjoy・finish・stop は ～ing、want・hope・decide は to ～。'))
    B = ('<div style="margin-bottom:1.5mm">次の英文の（　）に最も適する語（句）を、ア～エの中から1つずつ選び、記号で答えなさい。</div>'
         + qq('(1)', en('"How (　　) is it from here to the station?" "It\'s about two kilometers."') + chs('ア far', 'イ long', 'ウ many', 'エ much'))
         + qq('(2)', en('My brother (　　) to Canada, so he is not in Japan now.') + chs('ア has gone', 'イ has been', 'ウ has visited', 'エ go'))
         + qq('(3)', en('She hopes (　　) a nurse in the future.') + chs('ア to become', 'イ becoming', 'ウ become', 'エ became')))
    ASK = asklist([(1, "\"How（　）is it …?\" \"… about two kilometers.\"", "答えの文（きょり）"), (2, "My brother（　）to Canada, so he is not in Japan now.", "so のあと（今いない）"), (3, "She hopes（　）a nurse.", "hope のあとの形")])
    QS = [card(1, "(1)", "How ～? は答えの文から決める", "答えが two kilometers（きょり）。", '', "ア　far",
               [("ア", "far　どれくらい遠い", "○", "○", "きょりをたずねる"), ("イ", "long　どれくらい長い", "×", "形", "時間・ものの長さ"), ("ウ", "many", "×", "形", "数"), ("エ", "much", "×", "形", "量・値段")], "A1 の How long（時間）とセットで覚える。"),
          card(2, "(2)", "have gone to ～ ＝ 行ってしまった（今ここにいない）", "so he is not in Japan now（だから今日本にいない）。", '', "ア　has gone",
               [("ア", "has gone", "○", "○", "行ってしまって今いない"), ("イ", "has been", "×", "形", "have been to ～ ＝ 行ったことがある（もう帰っている）"), ("ウ", "has visited", "×", "ない", "visit のあとに to はつかない"), ("エ", "go", "×", "形", "主語が3人称単数")], "has been to と has gone to のちがいは、so のあと（今いない）で決める。"),
          card(3, "(3)", "hope のあとは to ～", "hope（望む）＋（　）＋ a nurse。", '', "ア　to become",
               [("ア", "to become", "○", "○", "hope to ～ ＝ ～したいと望む"), ("イ", "becoming", "×", "形", "hope ～ing とは言わない"), ("ウ", "become", "×", "形", "動詞が2つ続く"), ("エ", "became", "×", "形", "")], "enjoy・finish は ～ing、hope・want・decide は to ～。")]
    eprint('eigo', Y, '大問6', '適語（句）選択', '① How ～? は答えの文（時間・きょり・数）で決める ② have gone to（今いない）／have been to（行ったことがある） ③ 動詞のあとの形：hope・want・decide は to ～、enjoy・finish は ～ing',
           A, AANS, B, ASK + ''.join(QS), out(6), btime='目標 3分（本番の大問6と同じ3問）', atime='目標 各2分')


# ============================ 大問7 ============================
def e7():
    A = (qq('A1', '私はその本に興味があります。<br>' + en('I (ア in　イ am　ウ interested) the book.')) + space(10)
         + qq('A2', '彼の話は私たちを笑わせました。<br>' + en('His story (ア laugh　イ us　ウ made).')) + space(10))
    AANS = (ak('A1', 'イ → ウ → ア（am interested in）', '「～に興味がある」＝ <b>be interested in ～</b>。am interested in をひとかたまりで覚える。')
            + ak('A2', 'ウ → イ → ア（made us laugh）', '「人に～させる」＝ <b>make ＋ 人 ＋ 動詞の原形</b>。laugh に to はつかない。'))
    B = ('<div style="margin-bottom:1.5mm">日本文の意味になるように、（　）内のア～エの語（句）を並べかえて、記号で答えなさい。</div>'
         + qq('(1)', '私はその知らせにおどろきました。<br>' + en('I (ア surprised　イ was　ウ the news　エ at).'))
         + qq('(2)', 'あなたはどんな種類の音楽が好きですか。<br>' + en('What (ア music　イ you　ウ do　エ kind of) like?'))
         + qq('(3)', '彼女はおばあさんの世話をよくします。<br>' + en('She (ア care　イ takes　ウ good　エ of) her grandmother.'))
         + qq('(4)', 'その歌は私を幸せな気持ちにします。<br>' + en('The song (ア me　イ makes　ウ feel　エ happy).')))
    ASK = asklist([(1, "私はその知らせにおどろきました。", "受け身 be surprised at ～"), (2, "どんな種類の音楽が好きですか。", "What kind of ～"), (3, "世話をよくします。", "take good care of ～"), (4, "私を幸せな気持ちにします。", "make ＋ 人 ＋ 動詞の原形")])
    QS = [card(1, "(1)", "be surprised at ～ ＝ ～におどろく", "「おどろきました」＝ was surprised。", chunks([("I", "私は", 1), ("was surprised", "おどろいた", 4), ("at the news", "その知らせに", 2)]), "イ → ア → エ → ウ", None, "I surprised the news は「私がその知らせをおどろかせた」になる。人がおどろく → be surprised。"),
          card(2, "(2)", "What kind of ＋ 名詞 ＋ 疑問文の形", "「どんな種類の音楽」がひとかたまり。", chunks([("What kind of music", "どんな種類の音楽", 4), ("do you", "（疑問文の形）", 1), ("like?", "好き", 2)]), "エ → ア → ウ → イ", None, "What kind of のあとにすぐ名詞（music）。do you を先に置かない。"),
          card(3, "(3)", "take good care of ～ ＝ ～の世話をよくする", "take care of の間に good が入る。", chunks([("She takes", "彼女は（世話を）する", 1), ("good care", "よい世話", 4), ("of her grandmother", "おばあさんの", 2)]), "イ → ウ → ア → エ", None, "good の位置は care の前。take care good of としない。"),
          card(4, "(4)", "make ＋ 人 ＋ 動詞の原形 ＋ ～", "「私を幸せな気持ちにする」＝ 私に幸せに感じさせる。", chunks([("The song makes", "その歌は～させる", 1), ("me", "私に", 4), ("feel happy", "幸せに感じる", 2)]), "イ → ア → ウ → エ", None, "makes me happy でも意味は通るが、feel があるので makes me feel happy。")]
    eprint('eigo', Y, '大問7', '並べかえ（整序）', '① 日本文から「だれが・どうする」の骨組みを先に作る ② 決まった形：be surprised at／What kind of ～／take good care of ～ ③ make ＋ 人 ＋ 原形（to はつかない）',
           A, AANS, B, ASK + ''.join(QS), out(7), btime='目標 4分（本番の大問7と同じ4問）', atime='目標 各2分')


ALL = {1: e1, 2: e2, 3: e3, 4: e4, 5: e5, 6: e6, 7: e7}
if __name__ == '__main__':
    for k in ([int(a) for a in sys.argv[1:]] or list(ALL)):
        ALL[k]()
