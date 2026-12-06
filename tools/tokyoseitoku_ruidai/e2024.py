# -*- coding: utf-8 -*-
"""東京成徳大深谷 2024年度 英語 類題プリント（大問1〜7）  python3 e2024.py [番号...]"""
import sys, os
from rcommon import *
from common import tbl
from e2025 import card, plain, en, mailbox, kaki, defq, OUT

Y = '2024'


def out(n):
    return os.path.join(OUT, f'tokyoseitoku-{Y}-eigo-ruidai0{n}.pdf')


# ============================ 大問1 ============================
MAIL1 = [
    ("Hi Lucy,", "こんにちは、ルーシー"),
    ("Thank you for coming to Japan / next month.", "日本に来てくれてありがとう / 来月。"),
    ("I'm making a plan / for our day trip to Kamakura.", "計画を立てています / 鎌倉への日帰り旅行の。"),
    ("[[1:At first, / I wanted to go to the beach / and swim in the sea.]]", "最初は、 / 海辺に行って / 海で泳ぎたいと思っていました。"),
    ("[[2:However, / the weather news says / it will be cold that week,]] / so swimming is not a good idea.", "しかし、 / 天気予報によると / その週は寒くなるそうなので、 / 泳ぐのはよい考えではありません。"),
    ("Now I think / we should visit Tsurugaoka Hachimangu Shrine first.", "今は思っています / まず鶴岡八幡宮に行くべきだと。"),
    ("[[3:It is one of the most famous places in Kamakura,]] / [[3:and it has a long history / of about 900 years.]]", "そこは鎌倉で最も有名な場所の1つで、 / 長い歴史があります / 約900年の。"),
    ("[[7:After that, / we can see the Great Buddha.]]", "そのあと、 / 大仏を見られます。"),
    ("[[4:It is about 11 meters tall, / and you can go inside it.]]", "大仏は高さ約11メートルで、 / 中に入ることができます。"),
    ("What do you think? / Ken", "どう思いますか。 / ケン"),
]
MAIL2 = [
    ("Hi Ken,", "こんにちは、ケン"),
    ("Thank you for your plan!", "計画をありがとう！"),
    ("[[7:I want to see the shrine and the Great Buddha, too.]]", "わたしも神社と大仏を見たいです。"),
    ("[[5:But I also want to try some local food.]] / [[5:Can we go to Komachi Street / for lunch?]]", "でも地元の食べ物も食べてみたいです。 / 小町通りに行けますか / 昼食に。"),
    ("[[6:My sister went there last year, / and she said / the sweets were really good.]]", "姉が去年そこへ行って、 / 言っていました / お菓子がとてもおいしかったと。"),
    ("Also, / I'd like to take a lot of pictures.", "それと、 / 写真をたくさんとりたいです。"),
    ("Let's visit the shrine, Komachi Street, and the Great Buddha.", "神社と小町通りと大仏に行きましょう。"),
    ("[[8:Let's decide the times soon.]] / Lucy", "時間はすぐに決めましょう。 / ルーシー"),
]


def e1():
    A = (qq('A1', '次の文を読んで、昨日わたしたちが実際にしたことを選びなさい。<br>' + en('At first, we wanted to play tennis. However, it started to rain, so we played cards at home.')
            + chs('ア テニス', 'イ トランプ', 'ウ 雨の中の散歩', 'エ 買い物')) + space(15)
         + qq('A2', '2人のメールを読んで、2人とも行きたい場所を選びなさい。<br>' + en('Ken: I want to go to the zoo and the museum.　Lucy: I want to go to the museum and the park.')
              + chs('ア zoo', 'イ museum', 'ウ park', 'エ zoo and park')) + space(15))
    AANS = (ak('A1', 'イ', '<b>At first</b>（最初は）のあとは「はじめの計画」、<b>However</b>（しかし）のあとで計画が変わる。so のあと we played cards（トランプをした）が実際にしたこと。<br><span class="r">まちがえやすい：</span>最初に出てくる tennis を選ばない。')
            + ak('A2', 'イ', '2人の文の<b>両方に出てくる</b>語に印をつける → museum。zoo はケンだけ、park はルーシーだけ。'))
    intro = en('Ken lives in Japan. His friend Lucy from Australia is going to visit Japan next month. They are writing e-mails about their trip.')
    B = ('<div class="ex" style="text-indent:0">' + intro
         + mailbox("Ken's e-mail", MAIL1) + mailbox("Lucy's e-mail", MAIL2)
         + '<div class="small" style="color:#555">〔注〕day trip 日帰り旅行　Tsurugaoka Hachimangu Shrine 鶴岡八幡宮　the Great Buddha 大仏　local 地元の　Komachi Street 小町通り</div></div>'
         + qq('(1)', 'ケンが最初に考えていた計画は何ですか。' + chs('ア 海で泳ぐ', 'イ 神社に行く', 'ウ 大仏の中に入る', 'エ 小町通りで昼食'))
         + qq('(2)', 'ケンが最初の計画を変えた理由は何ですか。<br>ア その週は寒くなると天気予報が言っているから。　イ 海までが遠いから。<br>ウ ルーシーが泳げないから。　エ 神社が休みだから。')
         + qq('(3)', 'ケンは鶴岡八幡宮についてどのように書いていますか。<br>ア 鎌倉で最も有名な場所の1つで、約900年の歴史がある。　イ 最近新しくできた。<br>ウ 中に入ることができる。　エ お菓子がおいしい。')
         + qq('(4)', 'ケンによると、大仏の特別なところは何ですか。<br>ア 高さが約11メートルあり、中に入ることができる。　イ 約900年の歴史がある。<br>ウ 海のすぐ近くにある。　エ 夜にしか見られない。')
         + qq('(5)', 'ルーシーが提案したことは何ですか。' + chs('ア 小町通りで昼食をとる', 'イ 海で泳ぐ', 'ウ 旅行をやめる', 'エ 家族も連れて行く'))
         + qq('(6)', 'ルーシーが小町通りに興味を持った理由は何ですか。<br>ア 姉が去年行き、お菓子がとてもおいしかったと言ったから。　イ 写真をたくさんとりたいから。<br>ウ ケンがすすめたから。　エ 値段が安いから。')
         + qq('(7)', '2人とも訪れたいと考えている場所はどこですか。' + chs('ア 神社と大仏', 'イ 海と神社', 'ウ 小町通りだけ', 'エ 海と大仏'))
         + qq('(8)', '旅行の計画は今どうなっていますか。<br>ア 行く場所は決まったが、時間はまだ決まっていない。　イ すべて決まった。<br>ウ 旅行は中止になった。　エ 海に行くことになった。'))
    ASK = asklist([(1, "ケンが最初に考えていた計画", "At first（最初は）"), (2, "計画を変えた理由", "However（しかし）のあと"), (3, "神社について書いていること", "神社のあとの It の文"),
                   (4, "大仏の特別なところ", "Great Buddha のあとの文"), (5, "ルーシーの提案", "ルーシーのメールの But のあと"), (6, "小町通りに興味を持った理由", "小町通りのあとの文"),
                   (7, "2人とも訪れたい場所", "2人のメールの両方に出る場所"), (8, "計画は今どうなっている", "メールの最後 Let's decide ～ soon.")])
    WD = words([("day trip", "デイ トリップ", "日帰り旅行"), ("at first", "ファースト", "最初は"), ("however", "ハウエヴァー", "しかし"), ("weather news", "ウェザー ニューズ", "天気予報"),
                ("shrine", "シュライン", "神社"), ("history", "ヒストリィ", "歴史"), ("the Great Buddha", "グレイト ブッダ", "大仏"), ("inside", "インサイド", "中に"),
                ("local", "ローカル", "地元の"), ("sweets", "スウィーツ", "お菓子"), ("I'd like to ～", "アイドゥ ライク", "～したい"), ("decide", "ディサイド", "決める")])
    P = passage("本文（ケンとルーシーのEメール）", mailbox('ケンのメール', MAIL1, True) + mailbox('ルーシーのメール', MAIL2, True))
    QS = [card(1, "(1)", "At first ＝ 最初は", "最初の計画。", link(1, [("最初に考えていた", "", "At first, I wanted to go to the beach and swim in the sea.", "海で泳ぎたかった")]), "ア",
               [("ア", "海で泳ぐ", "○", "○", "At first のあと"), ("イ", "神社", "×", "時", "変えたあとの計画"), ("ウ", "大仏の中", "×", "時", "変えたあと"), ("エ", "小町通り", "×", "人", "ルーシーの提案")], "最初の計画と今の計画を分けて読む。"),
          card(2, "(2)", "However のあとに理由", "計画を変えた理由。", link(2, [("変えた理由", "", "the weather news says it will be cold that week", "その週は寒くなる")]), "ア",
               [("ア", "寒くなると天気予報", "○", "○", "However のあと"), ("イ", "海が遠い", "×", "ない", ""), ("ウ", "ルーシーが泳げない", "×", "ない", ""), ("エ", "神社が休み", "×", "ない", "")], "so（だから）の前が理由、あとが結果。"),
          card(3, "(3)", "It が指すものを確かめる", "神社について。", link(3, [("鶴岡八幡宮", "", "It is one of the most famous places in Kamakura … about 900 years", "")]), "ア",
               [("ア", "最も有名・約900年", "○", "○", ""), ("イ", "新しくできた", "×", "逆", "長い歴史"), ("ウ", "中に入れる", "×", "人", "大仏のこと"), ("エ", "お菓子がおいしい", "×", "人", "小町通りのこと")], "ウは大仏の文。It が何を指すかで選ぶ。"),
          card(4, "(4)", "Great Buddha のすぐあとの文", "大仏の特別なところ。", link(4, [("大仏", "", "It is about 11 meters tall, and you can go inside it.", "")]), "ア",
               [("ア", "11メートル・中に入れる", "○", "○", ""), ("イ", "900年", "×", "人", "神社のこと"), ("ウ", "海の近く", "×", "ない", ""), ("エ", "夜だけ", "×", "ない", "")], "神社と大仏の説明をまぜない。"),
          card(5, "(5)", "提案は But のあと・Can we ～?", "ルーシーの提案。", link(5, [("提案", "", "But I also want to try some local food. Can we go to Komachi Street for lunch?", "")]), "ア",
               [("ア", "小町通りで昼食", "○", "○", "Can we ～?"), ("イ", "海で泳ぐ", "×", "ない", ""), ("ウ", "旅行をやめる", "×", "ない", ""), ("エ", "家族も連れて行く", "×", "ない", "")], "Can we ～?（～できますか）は提案の形。"),
          card(6, "(6)", "興味の理由は場所のすぐあと", "小町通りに興味を持った理由。", link(6, [("理由", "", "My sister went there last year, and she said the sweets were really good.", "")]), "ア",
               [("ア", "姉がお菓子がおいしいと", "○", "○", "there＝小町通り"), ("イ", "写真をとりたい", "×", "一部", "小町通りの理由ではない"), ("ウ", "ケンがすすめた", "×", "人", "提案したのはルーシー"), ("エ", "安い", "×", "ない", "")], "there が小町通りを指していることを確かめる。"),
          card(7, "(7)", "両方のメールに出る場所", "2人とも訪れたい場所。", link(7, [("ケン", "", "visit Tsurugaoka Hachimangu Shrine / see the Great Buddha", ""), ("ルーシー", "", "I want to see the shrine and the Great Buddha, too.", "")]), "ア",
               [("ア", "神社と大仏", "○", "○", "too ＝ わたしも"), ("イ", "海と神社", "×", "時", "海はやめた"), ("ウ", "小町通りだけ", "×", "一部", "ルーシーの提案"), ("エ", "海と大仏", "×", "時", "")], "too（～も）は「相手と同じ」のしるし。"),
          card(8, "(8)", "メールの最後で今の状態がわかる", "計画は今どうなっているか。", link(8, [("今", "", "Let's visit the shrine, Komachi Street, and the Great Buddha. Let's decide the times soon.", "場所は決まり、時間はこれから")]), "ア",
               [("ア", "場所は決まり、時間はまだ", "○", "○", ""), ("イ", "すべて決まった", "×", "ない", "時間はまだ"), ("ウ", "中止", "×", "ない", ""), ("エ", "海に行く", "×", "逆", "")], "decide ～ soon（すぐに決めよう）＝まだ決まっていない。")]
    eprint('eigo', Y, '大問1', '長文読解（Eメール）', '① At first（最初の計画）と However（変わったあと）を分ける ② It・there が指すものを確かめる ③ 提案は Can we ～?／Let\'s ～ ④ too ＝ 相手と同じ ⑤ decide ～ soon ＝ まだ決まっていない',
           A, AANS, B, ASK + WD + P + ''.join(QS), out(1), btime='目標 15分（本番の大問1と同じ8問）', atime='目標 各3分')


# ============================ 大問2 ============================
EVENTS = ('<table><tr><th>Event</th><th>Members per team</th><th>Note</th></tr>'
          '<tr><td>Relay</td><td>6</td><td>Each runner runs 100 meters.</td></tr>'
          '<tr><td>Tug of War</td><td>10</td><td>Wear gloves.</td></tr>'
          '<tr><td>Ball Toss</td><td>8</td><td>Two games in the afternoon.</td></tr>'
          '<tr><td>Long Jump Rope</td><td>12</td><td>Practice with your team before Sports Day.</td></tr></table>')


def e2():
    A = (qq('A1', '（　）に入る語を選びなさい。<br>' + en('Please tell me (　　) book you want to read.') + chs('ア which', 'イ who', 'ウ where', 'エ when')) + space(12)
         + qq('A2', '次の手順を読んで、2番目にすることを選びなさい。<br>' + en('Choose a song. After you choose, write the title on the card. Then give the card to your teacher.')
              + chs('ア 歌を選ぶ', 'イ カードに曲名を書く', 'ウ 先生にカードを出す', 'エ 歌を歌う')) + space(12))
    AANS = (ak('A1', 'ア　which', '（　）のすぐあとが <b>book（名詞）</b>。〈<b>which ＋ 名詞</b>〉＝「どの～」。who・where・when のあとに名詞は続かない。')
            + ak('A2', 'イ', '<b>After you choose</b>（選んだあと）→ write the title（曲名を書く）。手順は After ～／Then で順番をたどる。'))
    B = ('<div class="ex"><p>' + en('Sports Day is coming! This year, every student must choose ( ① ) sports events they want to join. There will be 12 teams, and each team will have students from all grades. '
                                   'Please read the list below and choose two events. After you choose, write your name and class on the form. The form has a box for each event. Color one circle black in each ( ② ). '
                                   'Then give the form to your class leader by this Friday, May 10. Don\'t forget to bring your gym clothes and a water bottle on Sports Day.') + '</p>'
         f'<div class="notice">{EVENTS}</div>'
         '<div class="small" style="color:#555">〔注〕event 種目　grade 学年　form 用紙　color ぬる　class leader 学級委員　tug of war つな引き　ball toss 玉入れ　gloves 手ぶくろ</div></div>'
         + qq('(1)', '( ① ) に入る語を選びなさい。' + chs('ア which', 'イ who', 'ウ where', 'エ when'))
         + qq('(2)', 'スポーツデーには何チームが参加しますか。' + chs('ア 2チーム', 'イ 6チーム', 'ウ 10チーム', 'エ 12チーム'))
         + qq('(3)', '種目を選んだあと、生徒は何をしますか。<br>ア 用紙に名前とクラスを書く。　イ 体操服を持ってくる。<br>ウ チームで練習する。　エ 学級委員に種目を話す。')
         + qq('(4)', '( ② ) に入る語を選びなさい。' + chs('ア box', 'イ team', 'ウ class', 'エ day'))
         + qq('(5)', '用紙を出すしめ切りはいつですか。' + chs('ア 5月10日（金）', 'イ スポーツデーの日', 'ウ 5月10日の次の月曜日', 'エ 午後の2試合のあと'))
         + qq('(6)', '1チームの人数が一番多い種目はどれですか。' + chs('ア Relay', 'イ Tug of War', 'ウ Ball Toss', 'エ Long Jump Rope'))
         + qq('(7)', en('What do you have to bring to Sports Day?') + '<br>' + en('ア Gym clothes and a water bottle.　イ The form.　ウ Gloves only.　エ A list of events.')))
    ASK = asklist([(1, "choose ( ① ) sports events", "choose のあと、名詞の前"), (2, "参加するのは何チーム", "There will be ～ teams"), (3, "種目を選んだあと", "After you choose"),
                   (4, "Color one circle black in each ( ② )", "すぐ前の文 a box for each event"), (5, "用紙のしめ切り", "by this Friday, May 10"), (6, "1チームの人数が一番多い種目", "Members per team の列"),
                   (7, "What do you have to bring ～?", "Don't forget to bring ～")])
    WD = words([("event", "イヴェント", "種目"), ("grade", "グレイド", "学年"), ("list", "リスト", "表・一覧"), ("form", "フォーム", "用紙"), ("color", "カラー", "ぬる"),
                ("circle", "サークル", "丸"), ("class leader", "クラス リーダー", "学級委員"), ("by ～", "バイ", "～までに"), ("Don't forget to ～", "フォゲット", "忘れずに～して"),
                ("gym clothes", "ジム クロウズ", "体操服"), ("water bottle", "ウォーター バトル", "水とう"), ("member", "メンバー", "メンバー・人数")])
    T = mk('<table class="ox"><tr><th>Event（種目）</th><th>Members per team（1チームの人数）</th><th>Note（注意）</th></tr>'
           '<tr><td>Relay（リレー）</td><td>6</td><td>1人100メートル走る</td></tr><tr><td>Tug of War（つな引き）</td><td>10</td><td>手ぶくろをつける</td></tr>'
           '<tr><td>Ball Toss（玉入れ）</td><td>8</td><td>午後に2試合</td></tr><tr><td>[[6:Long Jump Rope（大なわとび）]]</td><td>[[6:12]]</td><td>当日の前にチームで練習</td></tr></table>')
    P = passage("本文（スポーツデーのお知らせ）",
                sl("Sports Day is coming!", "スポーツデーがやってきます！")
                + sl("This year, / [[1:every student must choose ( ① ) sports events]] / they want to join.", "今年は、 / 全員が（どの①）種目を選ばなければなりません / 参加したい。")
                + sl("[[2:There will be 12 teams,]] / and each team will have students / from all grades.", "12チームがあり、 / 各チームには生徒がいます / 全学年の。")
                + sl("Please read the list below / and choose two events.", "下の表を読んで / 2つの種目を選んでください。")
                + sl("[[3:After you choose, / write your name and class / on the form.]]", "選んだあと、 / 名前とクラスを書いてください / 用紙に。")
                + sl("[[4:The form has a box / for each event.]]", "用紙にはわくがあります / 種目ごとに。")
                + sl("[[4:Color one circle black / in each ( ② ).]]", "丸を1つ黒くぬってください / それぞれの（②）に。")
                + sl("Then / give the form to your class leader / [[5:by this Friday, May 10.]]", "それから / 用紙を学級委員に出してください / 今週の金曜日、5月10日までに。")
                + sl("[[7:Don't forget to bring / your gym clothes and a water bottle]] / on Sports Day.", "忘れずに持ってきてください / 体操服と水とうを / スポーツデーに。") + T)
    QS = [card(1, "(1)", "疑問詞 ＋ 名詞 ＝ which", "choose（　）sports events：あとに名詞。", link(1, [("( ① ) sports events", "", "which ＋ 名詞 ＝ どの～", "")]), "ア　which",
               [("ア", "which　どの", "○", "○", "which sports events"), ("イ", "who", "×", "形", "人をたずねる・名詞が続かない"), ("ウ", "where", "×", "形", "場所"), ("エ", "when", "×", "形", "時")], "（　）のすぐあとが名詞かどうかを見る。"),
          card(2, "(2)", "There will be ～ ＝ ～がある（だろう）", "チームの数。", link(2, [("何チーム", "", "There will be 12 teams", "")]), "エ",
               [("ア", "2", "×", "一部", "選ぶ種目の数"), ("イ", "6", "×", "一部", "リレーの人数"), ("ウ", "10", "×", "一部", "つな引きの人数"), ("エ", "12", "○", "○", "")], "数字が多い文章。何の数かを名詞で確かめる。"),
          card(3, "(3)", "After you choose ＝ 選んだあと", "選んだあとすること。", link(3, [("選んだあと", "", "After you choose, write your name and class on the form.", "")]), "ア",
               [("ア", "名前とクラスを書く", "○", "○", ""), ("イ", "体操服", "×", "時", "当日に持ってくるもの"), ("ウ", "チームで練習", "×", "一部", "大なわとびの注意"), ("エ", "学級委員に話す", "×", "一部", "用紙を出す相手")], "手順は After ～ → Then の順で読む。"),
          card(4, "(4)", "空所はすぐ前の文とつなぐ", "in each（　）。", link(4, [("( ② )", "", "The form has a box for each event.", "わく")]), "ア　box",
               [("ア", "box", "○", "○", "前の文の box"), ("イ", "team", "×", "ない", ""), ("ウ", "class", "×", "ない", ""), ("エ", "day", "×", "ない", "")], "each の後ろは単数名詞。前の文に同じ語がある。"),
          card(5, "(5)", "by ～ ＝ ～までに", "しめ切り。", link(5, [("しめ切り", "", "give the form to your class leader by this Friday, May 10", "")]), "ア",
               [("ア", "5月10日（金）", "○", "○", "this Friday, May 10"), ("イ", "スポーツデー", "×", "時", ""), ("ウ", "次の月曜日", "×", "ない", ""), ("エ", "午後の試合のあと", "×", "一部", "玉入れの注意")], "this Friday と May 10 は同じ日。"),
          card(6, "(6)", "表の数字の列をくらべる", "1チームの人数が一番多い。", link(6, [("一番多い", "", "Long Jump Rope … 12", "")]), "エ",
               [("ア", "Relay 6", "×", "ない", ""), ("イ", "Tug of War 10", "×", "ない", "2番目"), ("ウ", "Ball Toss 8", "×", "ない", ""), ("エ", "Long Jump Rope 12", "○", "○", "")], "チームの数（12）と人数（12）はたまたま同じ。列名を確かめる。"),
          card(7, "(7)", "Don't forget to bring ～", "当日持ってくるもの。", link(7, [("bring", "", "Don't forget to bring your gym clothes and a water bottle", "")]), "ア",
               [("ア", "体操服と水とう", "○", "○", ""), ("イ", "用紙", "×", "時", "金曜日までに出す"), ("ウ", "手ぶくろだけ", "×", "一部", "つな引きの注意"), ("エ", "種目の表", "×", "ない", "")], "「だけ（only）」のついた選択肢は特に注意。")]
    eprint('eigo', Y, '大問2', '長文読解（お知らせ）', '① which ＋ 名詞 ＝ どの～ ② 空所はすぐ前の文の語とつなぐ ③ 手順は After ～／Then の順 ④ by ～ ＝ ～までに ⑤ 表の数字は列名を確かめる ⑥ Don\'t forget to bring ～ ＝ 持ち物',
           A, AANS, B, ASK + WD + P + ''.join(QS), out(2), btime='目標 12分（本番の大問2と同じ7問）', atime='目標 各3分')


# ============================ 大問3 ============================
CHAT = [("①", "Yui", "Hi, Tom. / Let's decide our plan / for the trip to Yokohama / next Saturday. / Aya and Ken are coming, too.", "こんにちは、トム。 / 計画を決めよう / 横浜への旅行の / 今度の土曜日の。 / アヤとケンも来るよ。"),
        ("②", "Tom", "Great! / [[1:I want to visit Chinatown, / because I love Chinese food / and I want to try real dumplings.]]", "いいね！ / 中華街に行きたいな、 / 中華料理が大好きで / 本物のぎょうざを食べてみたいから。"),
        ("③", "Yui", "Good. / After lunch, / how about the Cup Noodles Museum? / You can make your own cup noodles there.", "いいね。 / 昼食のあと、 / カップヌードルミュージアムはどう？ / そこで自分だけのカップめんを作れるよ。"),
        ("④", "Yui", "[[2:I think it's a good idea / because it will be a fun memory / for everyone.]]", "いい考えだと思う / 楽しい思い出になるから / みんなにとって。"),
        ("⑤", "Tom", "Sounds fun. / When can we go shopping? / I need a present / for my host family.", "楽しそう。 / いつ買い物に行ける？ / プレゼントが必要なんだ / ホストファミリーへの。"),
        ("⑥", "Yui", "[[3:Let's go shopping after the museum, / at about three.]] / There are many shops / near the station.", "ミュージアムのあとに買い物に行こう、 / 3時ごろに。 / たくさんの店があるよ / 駅の近くに。"),
        ("⑦", "Tom", "OK. / How do we get there?", "わかった。 / どうやって行くの？"),
        ("⑧", "Yui", "By train. / [[4:It takes only forty minutes / from our town.]]", "電車で。 / 40分しかかからないよ / わたしたちの町から。"),
        ("⑨", "Tom", "[[4:Only forty minutes!]] / I thought / it was much farther.", "たった40分！ / 思っていたよ / もっとずっと遠いと。")]


def e3():
    A = (qq('A1', '会話を読んで、質問の答えを選びなさい。<br>' + en('A: Why do you want to go to Hokkaido?　B: Because I want to see the snow festival.') + '<br>'
            + en('Q: Why does B want to go to Hokkaido?') + '<br>' + en('ア To eat seafood.　イ To see the snow festival.　ウ To ski.　エ To meet a friend.')) + space(12)
         + qq('A2', '会話を読んで、2人が買い物に行く時を選びなさい。<br>' + en('A: Let\'s go shopping in the morning.　B: I have a club meeting in the morning. How about after lunch?　A: OK.') + '<br>'
              + chs('ア 朝', 'イ 昼食のあと', 'ウ 夕方', 'エ 部活のあいだ')) + space(12))
    AANS = (ak('A1', 'イ', 'Why ～? には <b>Because ～</b> の発言をさがす。Because I want to see the snow festival → イ。To ～（～するため）の形でも理由を表せる。')
            + ak('A2', 'イ', '最初の案（in the morning）は B に用事があるので変更。How about after lunch? → OK で決まる。'))
    B = ('<div class="ex" style="text-indent:0">' + ''.join(f'<div><b>{n} {w}:</b> {plain(e)}</div>' for n, w, e, j in CHAT) + '</div>'
         + qq('(1)', en('Why does Tom want to visit Chinatown?') + '<br>' + en('ア Because he loves Chinese food and wants to try real dumplings.<br>イ Because he wants to buy a present there.<br>ウ Because it is near the station.<br>エ Because Yui likes it.'))
         + qq('(2)', en('Why does Yui think going to the Cup Noodles Museum is a good idea?') + '<br>' + en('ア Because it is free.<br>イ Because it will be a fun memory for everyone.<br>ウ Because it is near Chinatown.<br>エ Because Tom asked her to go there.'))
         + qq('(3)', en('When are the four members going to go shopping?') + '<br>' + en('ア Before lunch.　イ In the morning.　ウ After the museum.　エ After dinner.'))
         + qq('(4)', en('What surprised Tom?') + '<br>' + en('ア The museum was closed.<br>イ It takes only forty minutes to go to Yokohama by train.<br>ウ There are many shops near the station.<br>エ Aya and Ken are coming.')))
    ASK = asklist([(1, "Why does Tom want to visit Chinatown?", "トムの because の発言"), (2, "Why does Yui think … a good idea?", "ミュージアムの話のすぐあと"),
                   (3, "When … go shopping?", "go shopping の前後"), (4, "What surprised Tom?", "トムの「！」の発言")])
    WD = words([("decide", "ディサイド", "決める"), ("Chinatown", "チャイナタウン", "中華街"), ("dumpling", "ダンプリング", "ぎょうざ"), ("own", "オウン", "自分自身の"),
                ("memory", "メモリィ", "思い出"), ("host family", "ホウスト", "ホームステイ先の家族"), ("take", "テイク", "（時間が）かかる"), ("farther", "ファーザー", "もっと遠い"),
                ("surprise", "サプライズ", "おどろかせる")])
    P = passage("本文（ユイとトムの会話）", ''.join(sl(e, j, spk=f"{n} {w}") for n, w, e, j in CHAT))
    QS = [card(1, "(1)", "Why ～? → because の発言", "トムが中華街に行きたい理由。", link(1, [("Why … Chinatown?", "", "because I love Chinese food and I want to try real dumplings", "")]), "ア",
               [("ア", "中華料理が好き・ぎょうざ", "○", "○", "②"), ("イ", "プレゼントを買う", "×", "一部", "買い物の目的"), ("ウ", "駅の近く", "×", "一部", "店の場所"), ("エ", "ユイが好き", "×", "人", "")], "because のあとを最後まで読む。"),
          card(2, "(2)", "I think ～ because …", "ユイがよいと思う理由。", link(2, [("good idea", "", "I think it's a good idea because it will be a fun memory for everyone.", "")]), "イ",
               [("ア", "無料", "×", "ない", ""), ("イ", "みんなの楽しい思い出", "○", "○", "④"), ("ウ", "中華街の近く", "×", "ない", ""), ("エ", "トムが頼んだ", "×", "逆", "提案したのはユイ")], "③の「カップめんを作れる」はできることの説明。理由は④の because。"),
          card(3, "(3)", "When ～? → 時の言葉", "買い物に行く時。", link(3, [("go shopping", "", "Let's go shopping after the museum, at about three.", "")]), "ウ",
               [("ア", "昼食の前", "×", "時", "昼食のあとにミュージアム"), ("イ", "朝", "×", "ない", ""), ("ウ", "ミュージアムのあと", "○", "○", "⑥"), ("エ", "夕食のあと", "×", "ない", "")], "after lunch（ミュージアム）と after the museum（買い物）の順を整理する。"),
          card(4, "(4)", "おどろきは「！」の発言", "トムがおどろいたこと。", link(4, [("surprised", "", "Only forty minutes! I thought it was much farther.", "")]), "イ",
               [("ア", "閉まっていた", "×", "ない", ""), ("イ", "電車で40分しかかからない", "○", "○", "⑧⑨"), ("ウ", "店が多い", "×", "一部", "おどろいてはいない"), ("エ", "アヤとケンが来る", "×", "ない", "")], "「！」と I thought（～と思っていた）は、おどろき・予想とのちがいのしるし。")]
    eprint('eigo', Y, '大問3', '会話文（チャット）', '① Why ～? → because／I think ～ because ② When ～? → after ～／at ～ の時の言葉 ③ 最初の案と変わった案を分ける ④ おどろきは「！」と I thought ～',
           A, AANS, B, ASK + WD + P + ''.join(QS), out(3), btime='目標 8分（本番の大問3と同じ4問）', atime='目標 各3分')


# ============================ 大問4 ============================
def e4():
    A = defq('A1', 'a person who cooks food in a restaurant', ['ア doctor', 'イ cook', 'ウ pilot', 'エ farmer']) + space(10) + defq('A2', 'the month that comes between April and June', ['ア March', 'イ May', 'ウ July', 'エ August']) + space(10)
    AANS = (ak('A1', 'イ　cook', '<b>a person</b>（人）→ <b>who cooks food</b>（料理をする）。cook は「料理する」と「料理人」の両方。')
            + ak('A2', 'イ　May', '<b>the month</b>（月）→ <b>between April and June</b>（4月と6月の間）＝ 5月。'))
    B = ('<div style="margin-bottom:1.5mm">次の英文が表す語を、ア～エの中から1つずつ選び、記号で答えなさい。</div>'
         + defq('(1)', 'a tool that you use to look at things that are very far away, such as stars', ['ア camera', 'イ telescope', 'ウ glasses', 'エ map'])
         + defq('(2)', 'a room in a school where students eat lunch together', ['ア gym', 'イ library', 'ウ cafeteria', 'エ classroom'])
         + defq('(3)', 'the season when the leaves of many trees turn red and yellow', ['ア spring', 'イ summer', 'ウ autumn', 'エ winter'])
         + defq('(4)', 'a musical instrument that has black and white keys', ['ア guitar', 'イ piano', 'ウ drum', 'エ violin']))
    ASK = asklist([(1, "a tool … look at things that are very far away", "道具 ＋ 遠くを見る"), (2, "a room in a school where students eat lunch", "学校の部屋 ＋ 昼食"),
                   (3, "the season when the leaves … turn red and yellow", "季節 ＋ 葉が色づく"), (4, "a musical instrument … black and white keys", "楽器 ＋ 白と黒のけん")])
    QS = [card(1, "(1)", "tool ＋ 何に使うか", "とても遠くの物（星など）を見る道具。", tbl(["選択肢", "tool", "look at", "very far away"], [["camera", "○", "△（写す）", "×"], [">telescope（望遠鏡）", "○", "○", "○"], ["glasses（めがね）", "○", "○", "×"], ["map", "○", "×", "×"]]), "イ　telescope", None, "look at だけで glasses にしない。stars（星）まで見る。"),
          card(2, "(2)", "a room where ～ ＝ ～する部屋", "生徒がいっしょに昼食を食べる学校の部屋。", tbl(["選択肢", "room in a school", "eat lunch", ""], [["gym", "○", "×（運動）", "×"], ["library", "○", "×（本）", "×"], [">cafeteria（食堂）", "○", "○", "○"], ["classroom", "○", "△", "×"]]), "ウ　cafeteria", None, "教室で食べる学校もあるが、「食べるための部屋」は cafeteria。"),
          card(3, "(3)", "the season when ～ ＝ ～の季節", "多くの木の葉が赤や黄色になる季節。", tbl(["選択肢", "season", "leaves red and yellow", ""], [["spring", "○", "×", "×"], ["summer", "○", "×", "×"], [">autumn（秋）", "○", "○", "○"], ["winter", "○", "×", "×"]]), "ウ　autumn", None, "autumn ＝ fall（秋）。"),
          card(4, "(4)", "instrument ＋ 形の特ちょう", "白と黒のけんがある楽器。", tbl(["選択肢", "instrument", "black and white keys", ""], [["guitar", "○", "×（弦）", "×"], [">piano", "○", "○", "○"], ["drum", "○", "×", "×"], ["violin", "○", "×（弦）", "×"]]), "イ　piano", None, "key は「かぎ」のほかに「けん（鍵盤）」の意味もある。")]
    eprint('eigo', Y, '大問4', '単語の定義', '① 最初の名詞（a tool／a room／the season／an instrument）で仲間を決める ② that ～／where ～／when ～ の説明を条件に分ける ③ 選択肢を表で1つずつ○×',
           A, AANS, B, ASK + ''.join(QS), out(4), btime='目標 4分（本番の大問4と同じ4問）', atime='目標 各2分')


# ============================ 大問5 ============================
def e5():
    A = kaki('A1', 'That bike is his bike.', 'That bike is (　　　).') + space(10) + kaki('A2', 'If you don\'t hurry, you will be late.', 'Hurry up, (　　　) you will be late.') + space(10)
    AANS = (ak('A1', 'his', '「彼の自転車」→「彼のもの」。his は「彼の」と「彼のもの」が同じ形（my → mine、your → yours、her → hers）。')
            + ak('A2', 'or', '〈<b>命令文, or ～</b>〉＝「…しなさい、さもないと～」。If you don\'t ～（～しないと）は or。〈命令文, and ～〉は「そうすれば」。'))
    B = ('<div style="margin-bottom:1.5mm">次の各組の英文がほぼ同じ内容になるように、（　）に適切な語を1語ずつ入れなさい。</div>'
         + kaki('(1)', 'This is my notebook.', 'This notebook is (　　　).')
         + kaki('(2)', 'If you get up early, you can catch the first train.', 'Get up early, (　　　) you can catch the first train.')
         + kaki('(3)', 'We have known each other for five years.', 'We met each other five years (　　　).'))
    ASK = asklist([(1, "my notebook → This notebook is（　）.", "2語を1語に"), (2, "If you ～, you can … → 命令文,（　）you can …", "If → 命令文"), (3, "for five years → five years（　）", "5年間 → 5年前")])
    QS = [card(1, "(1)", "my ＋ 名詞 ＝ mine", "「わたしのノート」→「わたしのもの」。", steps(["my notebook の2語を1語に", "「わたしのもの」＝ <b>mine</b>"]), "mine", None, "my だけでは「わたしの」で止まる。"),
          card(2, "(2)", "If ～ ＝ 命令文, and ～", "早く起きれば → 早く起きなさい、そうすれば。", steps(["If you get up early（早く起きれば）→ Get up early（早く起きなさい）", "「そうすれば」＝ <b>and</b>"]), "and", None, "or は「さもないと」。意味が逆になる。"),
          card(3, "(3)", "for ～ years（～年間）⇔ ～ years ago（～年前）", "5年間知り合い → 5年前に出会った。", steps(["have known … for five years（5年間ずっと知っている）", "met … five years <b>ago</b>（5年前に出会った）"]), "ago", None, "before は単独で「以前に」。「5年前」は five years ago。")]
    eprint('eigo', Y, '大問5', '書きかえ（適語補充）', '① 2語 → 1語（my notebook → mine） ② If ～ → 命令文, and（そうすれば）／命令文, or（さもないと） ③ for ～ years（間）⇔ ～ years ago（前）',
           A, AANS, B, ASK + ''.join(QS), out(5), btime='目標 4分（本番の大問5と同じ3問）', atime='目標 各2分')


# ============================ 大問6 ============================
def e6():
    A = (qq('A1', en('English is (　　) in many countries.') + chs('ア speak', 'イ spoke', 'ウ spoken', 'エ speaking')) + space(8)
         + qq('A2', en('Mt. Fuji is the highest mountain (　　) Japan.') + chs('ア of', 'イ in', 'ウ than', 'エ at')) + space(8))
    AANS = (ak('A1', 'ウ　spoken', '英語は「話される」→ 受け身〈<b>be 動詞 ＋ 過去分詞</b>〉。speak の過去分詞は spoken。')
            + ak('A2', 'イ　in', '最上級の「～の中で」：<b>場所・グループ</b>は in（in Japan、in my class）、<b>複数のもの</b>は of（of the five、of all）。'))
    B = ('<div style="margin-bottom:1.5mm">次の英文の（　）に最も適する語（句）を、ア～エの中から1つずつ選び、記号で答えなさい。</div>'
         + qq('(1)', en('This song is (　　) by many young people.') + chs('ア loved', 'イ loving', 'ウ love', 'エ to love'))
         + qq('(2)', en('We finished (　　) the room before dinner.') + chs('ア cleaning', 'イ to clean', 'ウ clean', 'エ cleaned'))
         + qq('(3)', en('Tom is the tallest (　　) the five boys.') + chs('ア of', 'イ in', 'ウ than', 'エ at')))
    ASK = asklist([(1, "This song is（　）by many young people.", "歌は愛される → 受け身"), (2, "We finished（　）the room", "finish のあとの形"), (3, "the tallest（　）the five boys", "最上級 ＋ of / in")])
    QS = [card(1, "(1)", "受け身：be 動詞 ＋ 過去分詞（～される）", "歌は多くの若者に「愛されている」。", '', "ア　loved",
               [("ア", "loved", "○", "○", "is loved by ～"), ("イ", "loving", "×", "形", "進行形になり意味が合わない"), ("ウ", "love", "×", "形", "is love とは言わない"), ("エ", "to love", "×", "形", "")], "by ～（～によって）があれば受け身を考える。"),
          card(2, "(2)", "finish ～ing", "そうじし終えた。", '', "ア　cleaning",
               [("ア", "cleaning", "○", "○", "finish ～ing"), ("イ", "to clean", "×", "形", "finish to ～ とは言わない"), ("ウ", "clean", "×", "形", ""), ("エ", "cleaned", "×", "形", "")], "enjoy・finish・stop は ～ing。"),
          card(3, "(3)", "最上級 ＋ of ＋ 複数", "5人の男の子の中で。", '', "ア　of",
               [("ア", "of", "○", "○", "of the five boys（複数）"), ("イ", "in", "×", "形", "場所・グループのとき"), ("ウ", "than", "×", "形", "比較級で使う"), ("エ", "at", "×", "形", "")], "数（five）や all がつく複数なら of。")]
    eprint('eigo', Y, '大問6', '適語（句）選択', '① by ～ があれば受け身（be ＋ 過去分詞） ② enjoy・finish は ～ing ③ 最上級：複数のもの → of、場所・グループ → in',
           A, AANS, B, ASK + ''.join(QS), out(6), btime='目標 3分（本番の大問6と同じ3問）', atime='目標 各2分')


# ============================ 大問7 ============================
def e7():
    A = (qq('A1', 'わたしはあなたにパーティーに来てほしい。<br>' + en('I want (ア to　イ you　ウ come) to my party.')) + space(10)
         + qq('A2', 'この箱はあの箱よりずっと大きい。<br>' + en('This box is (ア bigger　イ much　ウ than) that one.')) + space(10))
    AANS = (ak('A1', 'イ → ア → ウ（you to come）', '「人に～してほしい」＝ <b>want ＋ 人 ＋ to ～</b>。')
            + ak('A2', 'イ → ア → ウ（much bigger than）', '「ずっと～」＝ <b>much ＋ 比較級</b>。very bigger とは言わない。'))
    B = ('<div style="margin-bottom:1.5mm">日本文の意味になるように、（　）内のア～エの語（句）を並べかえて、記号で答えなさい。</div>'
         + qq('(1)', '母はわたしに部屋をそうじしてほしいと思っています。<br>' + en('My mother (ア me　イ wants　ウ to clean　エ my room).'))
         + qq('(2)', 'わたしは彼に古いカメラを見せました。<br>' + en('I (ア my old camera　イ showed　ウ to　エ him).'))
         + qq('(3)', 'わたしには英語を話せる兄がいます。<br>' + en('I have a brother (ア English　イ who　ウ speak　エ can).'))
         + qq('(4)', '今日は昨日よりずっと暑い。<br>' + en('Today is (ア hotter　イ much　ウ than　エ yesterday).')))
    ASK = asklist([(1, "母はわたしに部屋をそうじしてほしい", "want ＋ 人 ＋ to ～"), (2, "彼に古いカメラを見せた", "show ＋ もの ＋ to ＋ 人"), (3, "英語を話せる兄", "人 ＋ who ＋ 動詞"), (4, "ずっと暑い", "much ＋ 比較級")])
    QS = [card(1, "(1)", "want ＋ 人 ＋ to ～", "わたしに（人）そうじしてほしい。", chunks([("My mother wants", "母は望んでいる", 1), ("me", "わたしに", 4), ("to clean my room", "部屋をそうじすることを", 2)]), "イ → ア → ウ → エ", None, "want to clean me … としない。人は want のすぐあと。"),
          card(2, "(2)", "show ＋ もの ＋ to ＋ 人", "to があるので「もの」が先。", chunks([("I showed", "わたしは見せた", 1), ("my old camera", "古いカメラを", 4), ("to him", "彼に", 2)]), "イ → ア → ウ → エ", None, "showed him my old camera なら to はいらない。to があれば「もの → to 人」。"),
          card(3, "(3)", "人 ＋ who ＋ 動詞", "英語を話せる兄。", chunks([("a brother", "兄", 1), ("who can speak", "話せる", 4), ("English", "英語を", 2)]), "イ → エ → ウ → ア", None, "can は動詞の前。who speak can としない。"),
          card(4, "(4)", "much ＋ 比較級 ＋ than", "ずっと暑い。", chunks([("Today is", "今日は", 1), ("much hotter", "ずっと暑い", 4), ("than yesterday", "昨日より", 2)]), "イ → ア → ウ → エ", None, "much は比較級の前。hotter much としない。")]
    eprint('eigo', Y, '大問7', '並べかえ（整序）', '① want ＋ 人 ＋ to ～ ② give・show ＋ もの ＋ to ＋ 人 ③ 人 ＋ who ＋（can）動詞 ④ much ＋ 比較級 ＋ than',
           A, AANS, B, ASK + ''.join(QS), out(7), btime='目標 4分（本番の大問7と同じ4問）', atime='目標 各2分')


ALL = {1: e1, 2: e2, 3: e3, 4: e4, 5: e5, 6: e6, 7: e7}
if __name__ == '__main__':
    for k in ([int(a) for a in sys.argv[1:]] or list(ALL)):
        ALL[k]()
