# -*- coding: utf-8 -*-
"""東京成徳大深谷 2026年度 英語 類題プリント（大問1〜7）  python3 e2026.py [番号...]"""
import sys, os
from rcommon import *
import e2026_1 as E1
from common import tbl

Y = '2026'
OUT = os.environ.get('RUIDAI_OUT', '/home/claude/ruidai_out')


def card(n, no, ttl, ask, lk, a, oxr, ms, extra='', oxhead=None):
    o = ox(oxr, head=oxhead) if (oxr and oxhead) else (ox(oxr) if oxr else '')
    return qcard(n, no, "", ttl, askline(ask) + lk + extra + ans(a) + o + miss(ms))


# ============================ 大問1 ============================
def e1():
    A = (qq('A1', '次の料金表を見て、Ken（14歳）・父・妹（9歳）・弟（3歳）の4人の入場料の合計を答えなさい。'
            '<div class="notice" style="margin:1mm 0"><span class="en">Tickets: Adults (13 and older) 800 yen / Children (4 to 12) 400 yen / Children under 4: free</span></div>')
         + space(25)
         + qq('A2', '2027年に、博物館のガイドが次のように言いました。（　）に入る語を選びなさい。<br>'
              '<span class="en">"Our museum opened in 1998. Next year we will celebrate our (　　) anniversary."</span>' + chs('ア 29th', 'イ 30th', 'ウ 31st', 'エ 40th'))
         + space(25))
    AANS = (ak('A1', '2,000円', 'Ken は14歳 → 13 and older なので<b>大人 800円</b>。父 800円。妹9歳 → 4 to 12 なので 400円。弟3歳 → under 4 なので 0円。<br>800 ＋ 800 ＋ 400 ＋ 0 ＝ <b>2,000円</b><br><span class="r">まちがえやすい：</span>中学生の Ken を子どもにしない。料金表の「何歳から」を1人ずつ見る。')
            + ak('A2', 'イ　30th', '話しているのは2027年。Next year ＝ <b>2028年</b>。2028 − 1998 ＝ 30 → 30th。<br><span class="r">まちがえやすい：</span>2027 − 1998 ＝ 29 で止めない。'))
    B = E1.PASS + E1.QB
    BANS = E1.ASKB + E1.WB + E1.PB + ''.join(E1.QS)
    eprint('eigo', Y, '大問1', '長文読解（案内文つき）', '①熟語の前置詞（famous for など） ②下線部の理由は because のあと ③「だれが」は主語 ④案内の「してよい／いけない」 ⑤年れいの条件で料金計算 ⑥⑦空所は案内のルールで決める ⑧何周年は「来年」に注意',
           A, AANS, B, BANS, os.path.join(OUT, f'tokyoseitoku-{Y}-eigo-ruidai01.pdf'), btime='目標 15分（本番の大問1と同じ長さ・同じ8問）')


# ============================ 大問2 ============================
ACT = ('<table><tr><th>Activity</th><th>What you do</th><th>Special Point</th></tr>'
       '<tr><td>Library Helper</td><td>Read picture books to small children</td><td>Make a poster for the library</td></tr>'
       '<tr><td>Park Clean-up</td><td>Pick up trash and plant flowers</td><td>Get a free T-shirt</td></tr>'
       '<tr><td>Nursing Home Visit</td><td>Talk and play games with elderly people</td><td>Perform music at the Summer Party</td></tr>'
       '<tr><td>Animal Shelter</td><td>Walk dogs and clean cages</td><td>Learn how to take care of animals from a vet</td></tr>'
       '<tr><td>Museum Guide</td><td>Show visitors around in English</td><td>Meet people from foreign countries</td></tr></table>')
DATES = ('<table style="margin-top:1.5mm"><tr><th>Important Dates</th><th></th></tr>'
         '<tr><td>June 20, 2026</td><td>Information Day – students listen to the leaders of each activity and ask questions.</td></tr>'
         '<tr><td>July 3, 2026</td><td>Application Deadline – students must choose one activity and send the form to the city office by e-mail.</td></tr>'
         '<tr><td>July 18, 2026</td><td>First Meeting – students meet their group members and start the activity.</td></tr>'
         '<tr><td>August 21, 2026</td><td>Summer Party – some groups perform or show what they did.</td></tr></table>')


def e2():
    A = (qq('A1', '（　）に入る語を選びなさい。<br><span class="en">My mother (　　) me cook dinner last Sunday.</span>' + chs('ア helped', 'イ wanted', 'ウ told', 'エ asked'))
         + space(15)
         + qq('A2', '次の表を見て答えなさい。Ken は月曜日と火曜日にピアノのレッスン、金曜日に塾があります。Ken が受けられるレッスンはどれですか。'
              '<div class="notice" style="margin:1mm 0"><span class="en">Swimming – Monday 4:00 ／ Tennis – Tuesday 5:00 ／ Dance – Thursday 4:30 ／ Cooking – Friday 3:30</span></div>'
              + chs('ア Swimming', 'イ Tennis', 'ウ Dance', 'エ Cooking'))
         + space(15))
    AANS = (ak('A1', 'ア　helped', '〈<b>help ＋ 人 ＋ 動詞の原形</b>〉＝「人が～するのを手伝う」。( ) のあとが me cook（原形）なので help。<br>'
               'want・tell・ask は〈動詞 ＋ 人 ＋ <b>to</b> ～〉の形（My mother told me <b>to</b> cook …）。to がないので×。')
            + ak('A2', 'ウ　Dance', 'Ken があいていない日：月・火・金。Swimming（月）×、Tennis（火）×、Cooking（金）×。<b>木曜日の Dance</b> だけ受けられる。<br>'
                 '<span class="r">まちがえやすい：</span>表を見る前に「できない日」を先に書き出すと速い。'))
    B = ('<div class="ex"><p>This summer, junior high school students in Fukaya can join the Summer Volunteer Program. In this program, students can work together with people ( ① ) many different places, such as libraries, parks, and nursing homes. '
         'Volunteering ( ② ) students learn new things, meet new people, and become more confident. Please look at the tables below and choose the activity you like.</p>'
         f'<div class="notice">{ACT}{DATES}</div>'
         '<div class="small" style="color:#555">〔注〕nursing home 老人ホーム　confident 自信のある　elderly 年をとった　shelter 保護施設　vet じゅう医　deadline しめ切り</div></div>'
         + qq('(1)', '( ① ) に入る語を選びなさい。' + chs('ア from', 'イ to', 'ウ by', 'エ on'))
         + qq('(2)', '( ② ) に入る語を選びなさい。' + chs('ア helps', 'イ tells', 'ウ wants', 'エ asks'))
         + qq('(3)', '動物の世話のしかたを学びたい生徒にあう活動はどれですか。' + chs('ア 図書館の手伝い', 'イ 公園のそうじ', 'ウ 老人ホーム訪問', 'エ 動物保護施設'))
         + qq('(4)', '2026年6月20日に予定されていることは何ですか。<br>ア 生徒が各活動のリーダーの話を聞き、質問をする。　イ 生徒が申込書をメールで送る。<br>ウ 生徒がグループのメンバーに会う。　エ グループが活動の発表をする。')
         + qq('(5)', '生徒は7月3日までに申込書をどこに送る必要がありますか。' + chs('ア 学校の先生', 'イ 活動のリーダー', 'ウ 市役所', 'エ 自分の家族'))
         + qq('(6)', '生徒がグループのメンバーに初めて会い、活動を始めるのはいつですか。' + chs('ア 6月20日', 'イ 7月3日', 'ウ 7月18日', 'エ 8月21日'))
         + qq('(7)', '<span class="en">Which activity gives students a free T-shirt?</span>' + chs('<span class="en">ア Library Helper.</span>', '<span class="en">イ Park Clean-up.</span>', '<span class="en">ウ Museum Guide.</span>', '<span class="en">エ Animal Shelter.</span>')))
    ASK = asklist([(1, "( ① ) people（　）many different places", "「人」と「場所」をつなぐ語"), (2, "( ② ) Volunteering（　）students learn …", "〈動詞＋人＋原形〉"),
                   (3, "動物の世話を学びたい生徒の活動", "Special Point の take care of animals"), (4, "6月20日の予定", "Important Dates の June 20"),
                   (5, "申込書の送り先", "Application Deadline の to"), (6, "メンバーに会い活動を始める日", "First Meeting"), (7, "無料のTシャツ（英語の質問）", "Special Point の free T-shirt")])
    WD = words([("volunteer", "ヴォランティア", "ボランティア（をする）"), ("such as ～", "サッチ アズ", "たとえば～のような"), ("confident", "コンフィデント", "自信のある"),
                ("trash", "トラッシュ", "ごみ"), ("plant", "プラント", "植える"), ("elderly", "エルダリィ", "年をとった"), ("perform", "パフォーム", "演じる・演奏する"),
                ("shelter", "シェルター", "保護施設"), ("take care of ～", "テイク ケア", "～の世話をする"), ("vet", "ヴェット", "じゅう医"),
                ("leader", "リーダー", "リーダー"), ("deadline", "デッドライン", "しめ切り"), ("form", "フォーム", "申込書"), ("city office", "スィティ オフィス", "市役所")])
    T = mk('<table class="ox" style="margin:0.6mm 0 1mm"><tr><th>Activity</th><th>What you do（すること）</th><th>Special Point（特ちょう）</th></tr>'
           '<tr><td>Library Helper<br><span class="small">図書館の手伝い</span></td><td>Read picture books to small children<br><span class="small">小さい子に絵本を読む</span></td><td>Make a poster for the library<br><span class="small">図書館のポスターを作る</span></td></tr>'
           '<tr><td>[[7:Park Clean-up]]<br><span class="small">公園のそうじ</span></td><td>Pick up trash and plant flowers<br><span class="small">ごみを拾い花を植える</span></td><td>[[7:Get a free T-shirt]]<br><span class="small">無料のTシャツがもらえる</span></td></tr>'
           '<tr><td>Nursing Home Visit<br><span class="small">老人ホーム訪問</span></td><td>Talk and play games with elderly people<br><span class="small">お年寄りと話しゲームをする</span></td><td>Perform music at the Summer Party<br><span class="small">夏のパーティーで演奏</span></td></tr>'
           '<tr><td>[[3:Animal Shelter]]<br><span class="small">動物保護施設</span></td><td>Walk dogs and clean cages<br><span class="small">犬の散歩、おりのそうじ</span></td><td>[[3:Learn how to take care of animals from a vet]]<br><span class="small">じゅう医から動物の世話のしかたを学ぶ</span></td></tr>'
           '<tr><td>Museum Guide<br><span class="small">博物館ガイド</span></td><td>Show visitors around in English<br><span class="small">英語で案内する</span></td><td>Meet people from foreign countries<br><span class="small">外国の人に会える</span></td></tr></table>'
           '<table class="ox" style="margin:0.6mm 0 1mm"><tr><th style="width:28mm">Important Dates</th><th>予定（英語）</th><th style="width:42mm">意味</th></tr>'
           '<tr><td>[[4:June 20, 2026]]</td><td><span class="en">[[4:Information Day – students listen to the leaders of each activity and ask questions.]]</span></td><td>説明会：リーダーの話を聞いて質問する</td></tr>'
           '<tr><td>[[5:July 3, 2026]]</td><td><span class="en">Application Deadline – students must choose one activity and [[5:send the form to the city office]] by e-mail.</span></td><td>しめ切り：1つ選び、申込書を市役所にメールで送る</td></tr>'
           '<tr><td>[[6:July 18, 2026]]</td><td><span class="en">[[6:First Meeting – students meet their group members and start the activity.]]</span></td><td>最初の集まり：メンバーに会い、活動を始める</td></tr>'
           '<tr><td>August 21, 2026</td><td><span class="en">Summer Party – some groups perform or show what they did.</span></td><td>夏のパーティー：発表する</td></tr></table>')
    P = passage("本文（Summer Volunteer Program）",
                sl("This summer, / junior high school students in Fukaya / can join the Summer Volunteer Program.", "この夏、 / 深谷の中学生は / 夏のボランティアプログラムに参加できます。")
                + sl("In this program, / students can work together / with [[1:people ( ① ) many different places]], / such as libraries, parks, and nursing homes.", "このプログラムでは / 生徒はいっしょに活動できます / 多くの様々な場所（①）の人々と / 図書館・公園・老人ホームのような。")
                + sl("[[2:Volunteering ( ② ) students learn new things]], / meet new people, / and become more confident.", "ボランティアは生徒が新しいことを学ぶ（②）、 / 新しい人に会う / もっと自信をもつ。")
                + sl("Please look at the tables below / and choose the activity you like.", "下の表を見て / 好きな活動を選んでください。") + T)
    QS = [card(1, "(1)", "( ① ) 人と場所をつなぐ前置詞", "people（人）のあとで「どこから来た人か」を表す語。", link(1, [("people ( ① ) many different places", "多くの場所（から）の人々", "people from ～", "～から（来た）人・～の人")]), "ア　from",
               [("ア", "from　～から（の）", "○", "○", "出身・所属の from"), ("イ", "to　～へ", "×", "ない", "向かう先"), ("ウ", "by　～によって", "×", "ない", ""), ("エ", "on　～の上に", "×", "ない", "")], "「場所の人」だから in と考えない（選択肢にもない）。人の所属・出身は from。"),
          card(2, "(2)", "( ② ) 〈help ＋ 人 ＋ 原形〉", "( ) のあとが students learn（人 ＋ 動詞の原形）。この形をとる動詞。", link(2, [("( ② ) students learn", "", "help ＋ 人 ＋ 原形", "人が～するのを助ける")]), "ア　helps",
               [("ア", "helps", "○", "○", "help 人 原形 ○"), ("イ", "tells", "×", "形", "tell 人 to ～（to が必要）"), ("ウ", "wants", "×", "形", "want 人 to ～"), ("エ", "asks", "×", "形", "ask 人 to ～")], "tell・want・ask は to がいる。to がないので help だけ。"),
          card(3, "(3)", "表の Special Point をさがす", "動物の世話のしかたを学べる活動。", link(3, [("動物の世話のしかたを学ぶ", "", "Learn how to take care of animals from a vet", "じゅう医から動物の世話のしかたを学ぶ")]), "エ　動物保護施設",
               [("ア", "図書館の手伝い", "×", "ない", ""), ("イ", "公園のそうじ", "×", "ない", ""), ("ウ", "老人ホーム訪問", "×", "ない", ""), ("エ", "動物保護施設", "○", "○", "Animal Shelter の Special Point")], "What you do（犬の散歩）だけでなく Special Point まで見る。"),
          card(4, "(4)", "日付の行をさがす", "June 20 の予定。", link(4, [("6月20日", "", "Information Day – students listen to the leaders … and ask questions", "リーダーの話を聞き質問する")]), "ア",
               [("ア", "リーダーの話を聞き質問", "○", "○", "June 20"), ("イ", "申込書を送る", "×", "時", "July 3"), ("ウ", "メンバーに会う", "×", "時", "July 18"), ("エ", "発表する", "×", "時", "August 21")], "日付をまちがえないよう、表の行を指でおさえて読む。"),
          card(5, "(5)", "send … to ～ の「to のあと」", "申込書の送り先。", link(5, [("どこに送る", "", "send the form to the city office", "申込書を市役所に送る")]), "ウ　市役所",
               [("ア", "学校の先生", "×", "ない", ""), ("イ", "活動のリーダー", "×", "一部", "leaders は June 20 の行"), ("ウ", "市役所", "○", "○", "to the city office"), ("エ", "自分の家族", "×", "ない", "")], "by e-mail（メールで）は送り方。送り先は to のあと。"),
          card(6, "(6)", "「初めて会う・始める」は First Meeting", "メンバーに初めて会い、活動を始める日。", link(6, [("初めて会い、始める", "", "First Meeting – students meet their group members and start the activity", "")]), "ウ　7月18日",
               [("ア", "6月20日", "×", "時", "説明会"), ("イ", "7月3日", "×", "時", "しめ切り"), ("ウ", "7月18日", "○", "○", "First Meeting"), ("エ", "8月21日", "×", "時", "夏のパーティー")], "June 20 も「リーダーに会う」日。メンバーと会い活動を始めるのは First Meeting。"),
          card(7, "(7)", "英語の質問は Which activity … ?", "無料のTシャツがもらえる活動（Which activity gives … a free T-shirt?）。", link(7, [("a free T-shirt", "無料のTシャツ", "Park Clean-up … Get a free T-shirt", "公園のそうじ")]), "イ　Park Clean-up.",
               [("ア", "Library Helper", "×", "ない", "ポスターを作る"), ("イ", "Park Clean-up", "○", "○", "Get a free T-shirt"), ("ウ", "Museum Guide", "×", "ない", ""), ("エ", "Animal Shelter", "×", "ない", "")], "質問の free T-shirt を表でさがせば一つに決まる。")]
    eprint('eigo', Y, '大問2', '長文読解（案内・表）', '① 空所の前置詞は前の語とのセット（people from ～） ② 〈help＋人＋原形〉と〈tell/want/ask＋人＋to～〉のちがい ③ 表の問題は「問題の言葉」を表でさがす ④ 日付は行をおさえて読む ⑤ 英語の質問は質問の名詞を表でさがす',
           A, AANS, B, ASK + WD + P + ''.join(QS), os.path.join(OUT, f'tokyoseitoku-{Y}-eigo-ruidai02.pdf'), btime='目標 12分（本番の大問2と同じ7問）')


# ============================ 大問3 ============================
CHAT = [("①", "Rika", "Hi, Kenta. / Do you have any plans / this Saturday?", "こんにちは、ケンタ。 / 何か予定はある？ / 今度の土曜日"),
        ("②", "Kenta", "Not really. / Why?", "とくにないよ。 / どうして？"),
        ("③", "Rika", "There's [[1:a new animation movie]] / at the cinema. / Do you want to [[1:see it]] with me?", "新しいアニメ映画をやっているの / 映画館で。 / わたしといっしょに見ない？"),
        ("④", "Kenta", "Sounds great! / But I heard / the cinema near the station / is always crowded on weekends.", "いいね！ / でも聞いたよ / 駅の近くの映画館は / 週末はいつもこんでいるって。"),
        ("⑤", "Rika", "That's true. / How about [[1:the one in the shopping mall]]? / It's a little far, / but [[2:the seats are bigger]] / [[2:and it's cheaper for students]].", "そうだね。 / ショッピングモールの映画館はどう？ / 少し遠いけど / 席が大きいし / 学生には安いよ。"),
        ("⑥", "Kenta", "Nice. / [[2:I prefer that one.]] / Should we ask [[3:Saki]], too? / She loves animation.", "いいね。 / そっちのほうがいいな。 / サキもさそう？ / アニメが大好きだから。"),
        ("⑦", "Rika", "Good idea. / I'll send her a message tonight. / The movie starts at 2:15.", "いい考えね。 / 今夜メッセージを送るよ。 / 映画は2時15分に始まるの。"),
        ("⑧", "Kenta", "Then / [[4:let's meet in front of the mall / at a quarter to two]]. / We can buy drinks / before the movie.", "それなら / モールの前で会おう / 2時15分前に。 / 飲み物を買えるね / 映画の前に。"),
        ("⑨", "Rika", "OK. / See you on Saturday!", "わかった。 / 土曜日にね！")]


def e3():
    A = (qq('A1', '次の時刻を数字で書きなさい。<br><span class="en">(a) half past four　(b) ten to five　(c) a quarter past six</span>', False)
         + '<div style="margin:-1mm 0 1.6mm 3mm">(a) ＿＿＿＿　(b) ＿＿＿＿　(c) ＿＿＿＿</div>' + space(8)
         + qq('A2', '会話を読んで、質問の答えを選びなさい。<br><span class="en">A: Which do you like better, the bus or the train?　B: The train. It\'s faster, and I can read a book on it.</span><br>'
              '<span class="en">Q: Why does B prefer the train?</span><br><span class="en">ア Because it is cheaper.　イ Because it is faster and B can read on it.　ウ Because B\'s house is near the station.　エ Because B doesn\'t like books.</span>')
         + space(15))
    AANS = (ak('A1', '(a) 4:30　(b) 4:50　(c) 6:15', '<b>half past</b> ～ ＝ ～時半（30分すぎ）。<b>ten to</b> ～ ＝ ～時の10分前（to は「～まで」）→ 5時の10分前 ＝ 4:50。<b>a quarter</b> ＝ 15分。past は「すぎ」、to は「前」。')
            + ak('A2', 'イ', 'prefer ＝「～のほうを好む」。理由は B の答えの It\'s faster, and I can read a book on it.。ア・ウは会話にない。エは「本が好きではない」で逆。'))
    B = ('<div class="ex" style="text-indent:0">' + ''.join(f'<div><b>{n} {w}:</b> {re.sub(r"\[\[\d:(.+?)\]\]", r"\1", e).replace(" / ", " ")}</div>' for n, w, e, j in CHAT) + '</div>'
         + qq('(1)', '<span class="en">What are Rika and Kenta planning to do?</span><br><span class="en">ア They are planning to go shopping at the mall.<br>イ They are planning to watch a movie at the cinema in the mall.<br>ウ They are planning to watch a movie at the cinema near the station.<br>エ They are planning to study at the library.</span>')
         + qq('(2)', '<span class="en">Why do they prefer the cinema in the shopping mall?</span><br><span class="en">ア Because it is near the station and not crowded.<br>イ Because the seats are bigger and it is cheaper for students.<br>ウ Because Saki works there.<br>エ Because it shows only animation movies.</span>')
         + qq('(3)', '<span class="en">Who else do they want to invite?</span><br><span class="en">ア They want to invite Kenta.　イ They want to invite Rika.<br>ウ They want to invite Saki.　エ They want to invite Saki\'s sister.</span>')
         + qq('(4)', '<span class="en">What time will they meet?</span><br><span class="en">ア At two fifteen.　イ At a quarter past two.　ウ At a quarter to two.　エ At half past one.</span>'))
    ASK = asklist([(1, "What … planning to do?（何をする予定）", "③ see it ＋ ⑤ the one in the shopping mall"), (2, "Why … prefer …?（なぜそっちがいい）", "⑤ but のあと ＋ ⑥ I prefer"),
                   (3, "Who else … invite?（ほかにだれをさそう）", "⑥ Should we ask ～, too?"), (4, "What time … meet?（何時に会う）", "⑧ at a quarter to two")])
    WD = words([("plan", "プラン", "予定"), ("animation", "アニメイション", "アニメ"), ("cinema", "スィネマ", "映画館"), ("crowded", "クラウディッド", "こんでいる"),
                ("How about ～?", "ハウ アバウト", "～はどう？"), ("seat", "スィート", "座席"), ("cheap", "チープ", "安い"), ("prefer", "プリファー", "～のほうを好む"),
                ("a quarter to ～", "クウォーター", "～時15分前"), ("in front of ～", "フロント", "～の前で")])
    P = passage("本文（リカとケンタの会話）", ''.join(sl(e, j, spk=f"{n} {w}") for n, w, e, j in CHAT))
    QS = [card(1, "(1)", "予定は「さそい」と「場所」を合わせる", "2人が何をする予定か。", link(1, [("planning to do", "", "Do you want to see it (a new animation movie) …? / How about the one in the shopping mall?", "映画を見る ＋ モールの映画館")]), "イ",
               [("ア", "モールで買い物", "×", "ない", "モールは映画館の場所"), ("イ", "モールの映画館で映画", "○", "○", "③⑤⑥"), ("ウ", "駅の近くの映画館で映画", "×", "逆", "④ 週末はこむ → ⑤ でモールに変えた"), ("エ", "図書館で勉強", "×", "ない", "")], "最初に出た「駅の近くの映画館」をそのまま選ばない。話は途中で変わる。"),
          card(2, "(2)", "prefer の理由は but のあと", "モールの映画館のほうがいい理由。", link(2, [("prefer", "", "the seats are bigger and it's cheaper for students", "席が大きく、学生に安い")]), "イ",
               [("ア", "駅に近くこまない", "×", "逆", "駅の近くはこむ・モールは少し遠い"), ("イ", "席が大きく学生に安い", "○", "○", "⑤"), ("ウ", "サキが働いている", "×", "ない", ""), ("エ", "アニメだけ上映", "×", "ない", "")], "It's a little far（少し遠い）は悪い点。理由は but のあと。"),
          card(3, "(3)", "Who else ＝ 2人以外のだれ", "ほかにさそいたい人。", link(3, [("invite", "さそう", "Should we ask Saki, too?", "サキもさそう？")]), "ウ",
               [("ア", "Kenta", "×", "人", "話している本人"), ("イ", "Rika", "×", "人", "話している本人"), ("ウ", "Saki", "○", "○", "⑥"), ("エ", "Saki's sister", "×", "ない", "")], "else ＝「ほかに」。話している2人は入らない。"),
          card(4, "(4)", "a quarter to ～ ＝ ～時15分前", "何時に会うか。", link(4, [("meet", "", "let's meet … at a quarter to two", "2時15分前 ＝ 1時45分")]), "ウ",
               [("ア", "2時15分", "×", "一部", "映画が始まる時刻"), ("イ", "2時15分すぎ", "×", "ない", "2:15 と同じ"), ("ウ", "2時15分前", "○", "○", "⑧ 1:45"), ("エ", "1時半", "×", "ない", "")], "映画の開始（2:15）と会う時刻をまぜない。質問は meet。")]
    eprint('eigo', Y, '大問3', '会話文（英問英答）', '① 質問の疑問詞（What／Why／Who／What time）で答える形を決める ② 話は途中で変わる（最初の案をそのまま選ばない） ③ 理由は but のあと・prefer の前後 ④ 時刻の表し方（half past／a quarter to など）',
           A, AANS, B, ASK + WD + P + ''.join(QS), os.path.join(OUT, f'tokyoseitoku-{Y}-eigo-ruidai03.pdf'), btime='目標 8分（本番の大問3と同じ4問）')


# ============================ 大問4 ============================
def defq(no, en, chs_):
    return qq(no, f'<span class="en">{en}</span>' + chs(*chs_))


def e4():
    A = defq('A1', 'A person who teaches students at school.', ['ア doctor', 'イ teacher', 'ウ pilot', 'エ farmer']) + space(10) + defq('A2', 'The day that comes after Friday.', ['ア Thursday', 'イ Sunday', 'ウ Saturday', 'エ Monday']) + space(10)
    AANS = (ak('A1', 'イ　teacher', '最初の名詞 <b>A person</b>（人）で仲間を決め、<b>who teaches students</b>（生徒に教える）で1つにしぼる。')
            + ak('A2', 'ウ　Saturday', '<b>The day</b>（曜日）→ <b>after Friday</b>（金曜日の<b>あと</b>）。before（前）と after（あと）を読みまちがえない。'))
    B = ('<div style="margin-bottom:1.5mm">次の英文が表す語を、ア～エの中から1つずつ選び、記号で答えなさい。</div>'
         + defq('(1)', 'A long yellow fruit. Monkeys like to eat it.', ['ア banana', 'イ lemon', 'ウ melon', 'エ grape'])
         + defq('(2)', 'A place where you can borrow books.', ['ア museum', 'イ library', 'ウ hospital', 'エ bank'])
         + defq('(3)', 'The season between spring and fall. It is usually the hottest season in Japan.', ['ア winter', 'イ summer', 'ウ autumn', 'エ spring'])
         + defq('(4)', 'A tool that you use to cut paper.', ['ア scissors', 'イ glue', 'ウ stapler', 'エ eraser']))
    QS = [card(1, "(1)", "fruit ＋ 色・形", "長い・黄色い・猿が好きなくだもの。", tbl(["選択肢", "fruit?", "long", "yellow", ""], [[">banana", "○", "○", "○", "○"], ["lemon", "○", "×", "○", "×"], ["melon", "○", "×", "×", "×"], ["grape", "○", "×", "×", "×"]]), "ア　banana", None, "yellow だけで lemon にしない。long（長い）も合わせる。"),
          card(2, "(2)", "A place where ～ ＝ ～する場所", "本を借りられる場所。", tbl(["選択肢", "place?", "borrow books", ""], [["museum", "○", "×", "×"], [">library", "○", "○", "○"], ["hospital", "○", "×", "×"], ["bank", "○", "×（お金）", "×"]]), "イ　library", None, "borrow（借りる）を知っていれば一発。bank はお金を借りる所。"),
          card(3, "(3)", "between A and B ＝ AとBの間", "春と秋の間の季節。", tbl(["選択肢", "season?", "spring と fall の間", "hottest"], [["winter", "○", "×", "×"], [">summer", "○", "○", "○"], ["autumn", "○", "×（fall と同じ）", "×"], ["spring", "○", "×", "×"]]), "イ　summer", None, "fall ＝ autumn（秋）。fall を「落ちる」と読まない。"),
          card(4, "(4)", "A tool that you use to ～ ＝ ～するのに使う道具", "紙を切る道具。", tbl(["選択肢", "tool?", "cut paper", ""], [[">scissors", "○", "○", "○"], ["glue", "○", "×（はる）", "×"], ["stapler", "○", "×（とめる）", "×"], ["eraser", "○", "×（消す）", "×"]]), "ア　scissors", None, "scissors（はさみ）はいつも複数形。")]
    eprint('eigo', Y, '大問4', '単語の定義', '① 最初の名詞（A person／A place／A tool など）で仲間を決める ② 残りの説明（where／who／that ～）を条件に分ける ③ 選択肢を表で1つずつ○×',
           A, AANS, B, ''.join(QS), os.path.join(OUT, f'tokyoseitoku-{Y}-eigo-ruidai04.pdf'), btime='目標 4分（本番の大問4と同じ4問）')


# ============================ 大問5 ============================
def kaki(no, a, b):
    return qq(no, f'<span class="en">{a}<br>{b}</span>')


def e5():
    A = kaki('A1', 'He is a good cook.', 'He cooks (　　　).') + space(10) + kaki('A2', 'I was tired, so I went to bed early.', 'I went to bed early (　　　) I was tired.') + space(10)
    AANS = (ak('A1', 'well', '「上手な料理人だ」＝「上手に料理する」。形容詞 good（名詞を説明）→ 副詞 <b>well</b>（動詞を説明）。')
            + ak('A2', 'because', '〈結果, so 原因〉→〈結果 <b>because</b> 原因〉。so の文は「原因 → 結果」、because の文は「結果 → 原因」の順。'))
    B = ('<div style="margin-bottom:1.5mm">次の各組の英文がほぼ同じ内容になるように、（　）に適切な語を1語ずつ入れなさい。</div>'
         + kaki('(1)', 'My sister plays the piano very well.', 'My sister is a very good (　　　).')
         + kaki('(2)', 'Ken is good at playing tennis.', 'Ken plays tennis (　　　).')
         + kaki('(3)', 'It was rainy, so we didn\'t go out.', 'We didn\'t go out (　　　) it was rainy.'))
    QS = [card(1, "(1)", "動詞 → 「～する人」", "plays the piano well → a good（　）。", steps(["2つの文を上下に並べる：plays the piano very well ／ is a very good（　）", "「ピアノを上手にひく」＝「上手な<b>ピアニスト</b>」"], cap="答えの作り方"), "pianist", None, "player だけでは何の選手かわからない。piano player でも意味は合うが1語なので pianist。"),
          card(2, "(2)", "be good at ～ing ＝ ～するのが上手", "is good at playing tennis → plays tennis（　）。", steps(["上の文の「上手だ（good）」を、下の文では動詞 plays を説明する語にする", "動詞を説明する「上手に」は副詞 <b>well</b>"], cap="答えの作り方"), "well", None, "good（形容詞）をそのまま入れない。動詞のあとは well。"),
          card(3, "(3)", "so ⇔ because（順番が入れかわる）", "雨だった → 出かけなかった。", steps(["上の文：It was rainy（原因）, so we didn't go out（結果）", "下の文：We didn't go out（結果）（　）it was rainy（原因）→ 原因の前に <b>because</b>"], cap="答えの作り方"), "because", None, "so を入れない。so のあとは結果、because のあとは原因。")]
    eprint('eigo', Y, '大問5', '書きかえ（適語補充）', '① 2つの文を上下に並べ、変わった所に印をつける ② 変わった所の「意味」と「形（品詞）」の両方を考える ③ よく出る組：good ⇔ well、～する人（pianist・swimmer）、so ⇔ because',
           A, AANS, B, ''.join(QS), os.path.join(OUT, f'tokyoseitoku-{Y}-eigo-ruidai05.pdf'), btime='目標 4分（本番の大問5と同じ3問）')


# ============================ 大問6 ============================
def e6():
    A = (qq('A1', '<span class="en">Have you finished your lunch (　　)?</span>' + chs('ア yet', 'イ already', 'ウ just', 'エ still')) + space(8)
         + qq('A2', '<span class="en">Who (　　) the guitar in the music room now?</span>' + chs('ア is playing', 'イ are playing', 'ウ play', 'エ played')) + space(8))
    AANS = (ak('A1', 'ア　yet', '現在完了の<b>疑問文の文末</b>の「もう」は <b>yet</b>。already は肯定文の「もう」、just は「ちょうど」。')
            + ak('A2', 'ア　is playing', 'now（今）→ 現在進行形。<b>Who は3人称単数あつかい</b> → is playing。'))
    B = ('<div style="margin-bottom:1.5mm">次の英文の（　）に最も適する語（句）を、ア～エの中から1つずつ選び、記号で答えなさい。</div>'
         + qq('(1)', '<span class="en">She (　　) be able to come to the party next week.</span>' + chs('ア will', 'イ wills', 'ウ is', 'エ can'))
         + qq('(2)', '<span class="en">Which of you (　　) English every day?</span>' + chs('ア study', 'イ studies', 'ウ studying', 'エ to study'))
         + qq('(3)', '<span class="en">I have (　　) finished my homework.</span>' + chs('ア yet', 'イ already', 'ウ still', 'エ ever')))
    QS = [card(1, "(1)", "未来の「できる」＝ will be able to", "next week（未来）＋ be able to（～できる）。", '', "ア　will",
               [("ア", "will", "○", "○", "will be able to ～"), ("イ", "wills", "×", "形", "助動詞に s はつかない"), ("ウ", "is", "×", "形", "is be とは言わない"), ("エ", "can", "×", "形", "can と be able to は重ねない")], "助動詞は2つ重ねない（will can ×）。未来は will be able to。"),
          card(2, "(2)", "Which of you ～? は3人称単数", "主語 Which of you（あなたたちのうちのだれ）＋ every day（現在）。", '', "イ　studies",
               [("ア", "study", "×", "形", "3単現の s がない"), ("イ", "studies", "○", "○", "主語は「だれ（1人）」→ 3単現"), ("ウ", "studying", "×", "形", "be 動詞がない"), ("エ", "to study", "×", "形", "動詞がない文になる")], "you につられて study にしない。主語は Which。"),
          card(3, "(3)", "肯定文の「もう」＝ already", "have ＋ 過去分詞の間に入る「もう」。", '', "イ　already",
               [("ア", "yet", "×", "形", "疑問文・否定文で使う"), ("イ", "already", "○", "○", "肯定文の「もう」"), ("ウ", "still", "×", "ない", "「まだ」"), ("エ", "ever", "×", "ない", "疑問文の「今までに」")], "yet は肯定文で使わない（疑問文の「もう」・否定文の「まだ」）。")]
    eprint('eigo', Y, '大問6', '適語（句）選択', '① （　）の前後で「いつの話か（now／next week／every day）」を見る ② 主語が3人称単数か（Who／Which of you も単数） ③ already（肯定）／yet（疑問・否定）',
           A, AANS, B, ''.join(QS), os.path.join(OUT, f'tokyoseitoku-{Y}-eigo-ruidai06.pdf'), btime='目標 3分（本番の大問6と同じ3問）')


# ============================ 大問7 ============================
def e7():
    A = (qq('A1', 'これは私が昨日買った本です。<br><span class="en">This is (ア I　イ the book　ウ bought) yesterday.</span>') + space(10)
         + qq('A2', '彼は世界で最も有名な歌手の一人です。<br><span class="en">He is (ア one　イ the　ウ of　エ most famous) singers in the world.</span>') + space(10))
    AANS = (ak('A1', 'イ → ア → ウ（the book I bought）', '「私が昨日買った本」→ <b>名詞 ＋ 主語 ＋ 動詞</b>（the book / I bought）。名詞のすぐあとに「だれが・どうした」を置く。')
            + ak('A2', 'ア → ウ → イ → エ（one of the most famous）', '「～の一人」＝ <b>one of the ＋ 最上級 ＋ 複数名詞</b>。singers が複数形なのがヒント。'))
    B = ('<div style="margin-bottom:1.5mm">日本文の意味になるように、（　）内のア～エの語（句）を並べかえて、記号で答えなさい。</div>'
         + qq('(1)', 'これは先週書かれた手紙です。<br><span class="en">(ア this　イ written　ウ the letter　エ is) last week.</span>')
         + qq('(2)', '富士山は日本で一番高い山です。<br><span class="en">Mt. Fuji is (ア mountain　イ the　ウ highest　エ in) Japan.</span>')
         + qq('(3)', 'あなたはどのくらいの間ここに住んでいますか。<br><span class="en">(ア how　イ have　ウ long　エ you) lived here?</span>')
         + qq('(4)', '私には医者をしているおじがいます。<br><span class="en">I have (ア who　イ an uncle　ウ is　エ a doctor).</span>'))
    QS = [card(1, "(1)", "名詞 ＋ 過去分詞（～された…）", "「先週書かれた手紙」。", chunks([("This is", "これは～です", 1), ("the letter", "手紙", 4), ("written last week", "先週書かれた", 2)]), "ア → エ → ウ → イ", None, "written を the letter の前に置かない。説明が2語以上なら名詞のあと。"),
          card(2, "(2)", "the ＋ 最上級 ＋ 名詞 ＋ in ～", "「日本で一番高い山」。", chunks([("the highest", "一番高い", 4), ("mountain", "山", 1), ("in Japan", "日本で", 2)]), "イ → ウ → ア → エ", None, "範囲が場所・グループ名なら in、複数の仲間なら of（of the three など）。"),
          card(3, "(3)", "How long have you ＋ 過去分詞 ～?", "「どのくらいの間～していますか」＝ 現在完了の継続。", chunks([("How long", "どのくらいの間", 4), ("have you", "（疑問文の形）", 1), ("lived here?", "ここに住んで", 2)]), "ア → ウ → イ → エ", None, "how と long を離さない。How long がひとかたまり。"),
          card(4, "(4)", "名詞 ＋ who ＋ 動詞（関係代名詞）", "「医者をしているおじ」。", chunks([("I have", "私にはいる", 1), ("an uncle", "おじ", 4), ("who is a doctor", "医者をしている", 2)]), "イ → ア → ウ → エ", None, "who のすぐ前に「どんな人か説明される名詞」を置く。")]
    eprint('eigo', Y, '大問7', '並べかえ（整序）', '① 日本文から「だれが・どうする」の骨組みを先に作る ② 名詞を説明する語（過去分詞・who・主語＋動詞）は名詞のあと ③ ひとかたまり（How long／one of the 最上級）を離さない',
           A, AANS, B, ''.join(QS), os.path.join(OUT, f'tokyoseitoku-{Y}-eigo-ruidai07.pdf'), btime='目標 4分（本番の大問7と同じ4問）')


ALL = {1: e1, 2: e2, 3: e3, 4: e4, 5: e5, 6: e6, 7: e7}
if __name__ == '__main__':
    for k in ([int(a) for a in sys.argv[1:]] or list(ALL)):
        ALL[k]()
