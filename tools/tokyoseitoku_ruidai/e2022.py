# -*- coding: utf-8 -*-
"""東京成徳大深谷 2022年度 英語 類題プリント（大問1〜7）  python3 e2022.py [番号...]"""
import sys, os
from rcommon import *
from common import tbl
from e2025 import card, plain, en, mailbox, kaki, defq, OUT

Y = '2022'


def out(n):
    return os.path.join(OUT, f'tokyoseitoku-{Y}-eigo-ruidai0{n}.pdf')


# ============================ 大問1 ============================
MAIL = [
    ("Hello, Haruto.", "こんにちは、ハルト。"),
    ("Thank you for your e-mail.", "メールをありがとう。"),
    ("We are very happy / [[1:that you will stay with us ( ① ) two weeks]] / this winter.", "とてもうれしいです / あなたがわたしたちの家に2週間（①）滞在してくれることが / この冬に。"),
    ("I will answer your questions.", "質問に答えますね。"),
    ("First, / [[2:on Sundays, / we usually go to the mountains / near our house.]]", "まず、 / 日曜日には、 / ふだん山へ行きます / 家の近くの。"),
    ("We walk there / and sometimes ski.", "そこで歩いて / ときどきスキーをします。"),
    ("[[3:Our children, Tom and Lily, / love to play tennis and cook.]]", "うちの子どもたち、トムとリリーは / テニスと料理が大好きです。"),
    ("Please tell us / what you like to do.", "教えてください / あなたが何をするのが好きか。"),
    ("[[8:Second,]] / we all like reading.", "2つ目に、 / わたしたちはみんな読書が好きです。"),
    ("[[4:Mark reads history books, / and I like them too.]]", "マークは歴史の本を読み、 / わたしも好きです。"),
    ("[[4:Lily enjoys ( ② ) comic books, / even Japanese ones.]]", "リリーはまんがを（②）のを楽しみます、 / 日本のまんがも。"),
    ("[[4:Tom reads books / about space.]]", "トムは本を読みます / 宇宙についての。"),
    ("[[8:About your last question,]] / [[6:Mark leaves home first, / at seven.]]", "最後の質問について、 / マークが最初に家を出ます / 7時に。"),
    ("[[6:Tom and Lily leave at eight, / but Lily always leaves / before Tom.]]", "トムとリリーは8時に出ますが、 / リリーはいつも出ます / トムより前に。"),
    ("[[6:I leave after them.]]", "わたしは2人のあとに出ます。"),
    ("In the evening, / I get home at four.", "夕方は、 / わたしは4時に帰ります。"),
    ("Lily gets home / before Tom.", "リリーは帰ります / トムより前に。"),
    ("[[6:Tom has basketball practice, / and Mark gets home / after him.]]", "トムはバスケットボールの練習があり、 / マークは帰ります / トムのあとに。"),
    ("[[7:Please bring warm clothes / ( ③ ) it is very cold here / in winter.]]", "暖かい服を持ってきてください / ここはとても寒い（③） / 冬は。"),
    ("We are waiting for you! / Susan Brown", "待っています！ / スーザン・ブラウン"),
]


def e1():
    A = (qq('A1', '（　）に入る語を選びなさい。<br>' + en('I enjoyed (　　) with my friends yesterday.') + chs('ア talk', 'イ talking', 'ウ to talk', 'エ talked')) + space(12)
         + qq('A2', '次の文を読んで、最後に家に帰る人を選びなさい。<br>' + en('Ken gets home at five. Mika gets home before Ken. Their father gets home after Ken.')
              + chs('ア Ken', 'イ Mika', 'ウ 父', 'エ 全員同じ')) + space(12))
    AANS = (ak('A1', 'イ　talking', '<b>enjoy ～ing</b>（～するのを楽しむ）。enjoy to ～ とは言わない。finish・stop も ～ing。')
            + ak('A2', 'ウ', 'before（前）・after（あと）で<b>順番を図にする</b>：Mika → Ken（5時）→ 父。最後は父。'))
    intro = en('Haruto is going to stay with the Brown family in Canada. He got an e-mail from Susan, the mother of the family.')
    B = ('<div class="ex" style="text-indent:0">' + intro + mailbox("Susan's e-mail", MAIL)
         + '<div class="small" style="color:#555">〔注〕ski スキーをする　history 歴史　comic book まんが　space 宇宙　practice 練習　warm 暖かい</div></div>'
         + qq('(1)', '文中の（ ① ）に入る語を選びなさい。' + chs('ア by', 'イ for', 'ウ from', 'エ on'))
         + qq('(2)', 'ブラウン家の人々はいつ山へ出かけますか。' + chs('ア 土曜日', 'イ 日曜日', 'ウ 平日', 'エ この冬だけ'))
         + qq('(3)', 'トムとリリーが好きなことは何ですか。<br>ア テニスと料理。　イ スキーと読書。<br>ウ バスケットボールとまんが。　エ 歴史と宇宙の勉強。')
         + qq('(4)', 'ブラウン家の人々が読むのが好きな本の組み合わせとして正しいものを選びなさい。<br>ア 歴史の本・まんが・宇宙の本　イ 歴史の本・料理の本・まんが<br>ウ 宇宙の本・スポーツの本・まんが　エ 料理の本・歴史の本・宇宙の本')
         + qq('(5)', '文中の（ ② ）に入る語を選びなさい。' + chs('ア read', 'イ reading', 'ウ to read', 'エ reads'))
         + qq('(6)', '朝、2番目に家を出るのはだれですか。また、夕方、一番最後に家に帰るのはだれですか。<br>ア 2番目：リリー　最後：マーク　イ 2番目：トム　最後：トム<br>ウ 2番目：リリー　最後：トム　エ 2番目：スーザン　最後：マーク')
         + qq('(7)', '文中の（ ③ ）に入る語を選びなさい。' + chs('ア because', 'イ but', 'ウ or', 'エ so'))
         + qq('(8)', 'このメールの題名として最も適切なものを選びなさい。<br>' + en('ア Answers to Haruto\'s Questions about Our Family　イ How to Ski in Canada<br>ウ Tom\'s Basketball Team　エ Japanese Comic Books')))
    ASK = asklist([(1, "stay with us ( ① ) two weeks", "期間の前の語"), (2, "山へ出かけるとき", "go to the mountains の文"), (3, "トムとリリーが好きなこと", "Our children の文"),
                   (4, "読むのが好きな本", "Second のあとを人ごとに"), (5, "Lily enjoys ( ② ) comic books", "enjoy のあとの形"), (6, "2番目に出る人・最後に帰る人", "before / after で順番"),
                   (7, "warm clothes ( ③ ) it is very cold", "2つの文の関係"), (8, "題名", "First／Second／last question の流れ")])
    WD = words([("stay with ～", "ステイ", "～の家に泊まる"), ("for ～ weeks", "ウィークス", "～週間"), ("mountain", "マウンテン", "山"), ("ski", "スキー", "スキーをする"),
                ("history", "ヒストリィ", "歴史"), ("comic book", "カミック", "まんが"), ("space", "スペイス", "宇宙"), ("leave home", "リーヴ", "家を出る"),
                ("before ～", "ビフォー", "～の前に"), ("after ～", "アフター", "～のあとに"), ("get home", "ゲット ホウム", "帰宅する"), ("practice", "プラクティス", "練習"), ("warm", "ウォーム", "暖かい")])
    P = passage("本文（ホストファミリーの母スーザンからのEメール）", mailbox('スーザンのメール', MAIL, True))
    ORD = ('<table class="ox"><tr><th></th><th>1番</th><th>2番</th><th>3番</th><th>4番</th></tr>'
           '<tr><td>朝 家を出る</td><td>マーク（7時）</td><td><b class="r">リリー</b></td><td>トム</td><td>スーザン</td></tr>'
           '<tr><td>夕方 帰る</td><td>スーザン（4時）</td><td>リリー</td><td>トム</td><td><b class="r">マーク</b></td></tr></table>')
    QS = [card(1, "(1)", "for ＋ 期間（～の間）", "2週間（　）。", link(1, [("( ① ) two weeks", "", "for two weeks ＝ 2週間", "")]), "イ　for",
               [("ア", "by", "×", "形", "期限（～までに）"), ("イ", "for", "○", "○", "期間"), ("ウ", "from", "×", "形", "起点"), ("エ", "on", "×", "形", "曜日・日付")], "for ＋ 長さ（two weeks）、during ＋ 期間の名前（the winter）。"),
          card(2, "(2)", "曜日を表す語に線を引く", "山に行くとき。", link(2, [("いつ", "", "on Sundays, we usually go to the mountains near our house", "")]), "イ",
               [("ア", "土曜日", "×", "ない", ""), ("イ", "日曜日", "○", "○", "on Sundays"), ("ウ", "平日", "×", "ない", ""), ("エ", "この冬だけ", "×", "一部", "ハルトの滞在時期")], "Sundays（s つき）＝毎週日曜日。"),
          card(3, "(3)", "Our children の文", "子ども2人が好きなこと。", link(3, [("好きなこと", "", "Tom and Lily love to play tennis and cook.", "")]), "ア",
               [("ア", "テニスと料理", "○", "○", ""), ("イ", "スキーと読書", "×", "人", "家族みんなのこと"), ("ウ", "バスケとまんが", "×", "一部", "1人ずつ別々"), ("エ", "歴史と宇宙", "×", "人", "マークとトムの本")], "1人ずつの好み（ウ）と2人いっしょの好き（ア）を分ける。"),
          card(4, "(4)", "本（books）だけを人ごとに集める", "家族が読む本。", link(4, [("マーク・スーザン", "", "history books", ""), ("リリー", "", "comic books", ""), ("トム", "", "books about space", "")]), "ア",
               [("ア", "歴史・まんが・宇宙", "○", "○", ""), ("イ", "料理の本", "×", "ない", "料理は好きなこと"), ("ウ", "スポーツの本", "×", "ない", ""), ("エ", "料理の本", "×", "ない", "")], "「料理が好き」と「料理の本が好き」は別。"),
          card(5, "(5)", "enjoy ～ing", "まんがを読むのを楽しむ。", '', "イ　reading",
               [("ア", "read", "×", "形", ""), ("イ", "reading", "○", "○", "enjoy ～ing"), ("ウ", "to read", "×", "形", "enjoy to ～ とは言わない"), ("エ", "reads", "×", "形", "")], "enjoy・finish・stop のあとは ～ing。"),
          card(6, "(6)", "before／after で順番の表を作る", "朝2番目と夕方の最後。", ORD, "ア",
               [("ア", "リリー・マーク", "○", "○", ""), ("イ", "トム・トム", "×", "一部", "トムはリリーのあと"), ("ウ", "リリー・トム", "×", "一部", "マークはトムのあと"), ("エ", "スーザン・マーク", "×", "一部", "スーザンは最後に出る")], "時こくが書いていない人は before／after だけで決める。"),
          card(7, "(7)", "because ＋ 理由", "暖かい服を持ってきて ← とても寒いから。", link(7, [("( ③ )", "", "Please bring warm clothes because it is very cold here in winter.", "")]), "ア　because",
               [("ア", "because", "○", "○", "あとが理由"), ("イ", "but", "×", "形", "反対の内容ではない"), ("ウ", "or", "×", "形", ""), ("エ", "so", "×", "逆", "so のあとは結果")], "（　）のあとが理由なら because、結果なら so。"),
          card(8, "(8)", "題名はメール全体の流れ", "First／Second／last question。", link(8, [("流れ", "", "I will answer your questions. First … Second … About your last question …", "")]), "ア",
               [("ア", "家族についての質問の答え", "○", "○", ""), ("イ", "スキーの方法", "×", "一部", ""), ("ウ", "トムのチーム", "×", "一部", ""), ("エ", "日本のまんが", "×", "一部", "")], "一部分だけの話題は題名にならない。")]
    eprint('eigo', Y, '大問1', '長文読解（Eメール）', '① for ＋ 期間 ② 曜日・時の言葉に線 ③ 人ごとに好みを集める ④ enjoy ～ing ⑤ before／after で順番の表 ⑥ because ＋ 理由 ⑦ 題名は全体の流れ',
           A, AANS, B, ASK + WD + P + ''.join(QS), out(1), btime='目標 15分（本番の大問1と同じ8問）', atime='目標 各3分')


# ============================ 大問2 ============================
TXT = [
    ("[[1:Crows are very ( ① ) birds.]] / [[1:They can use tools / and remember people's faces.]]", "カラスはとても（①）鳥です。 / 道具を使い、 / 人の顔を覚えることができます。"),
    ("[[2:Some scientists say / that crows are as ( ② ) as a seven-year-old child.]]", "ある科学者たちは言います / カラスは7歳の子どもと同じくらい（②）と。"),
    ("In some cities in Japan, / crows put walnuts / on the road.", "日本のいくつかの町では、 / カラスがクルミを置きます / 道路に。"),
    ("Why? / Walnuts have very hard shells, / and crows cannot break them.", "なぜでしょう。 / クルミにはとてもかたいからがあり、 / カラスはそれを割れません。"),
    ("[[3:So / they wait for cars / to run over the walnuts / and break the shells.]]", "だから / 車を待つのです / クルミをひいて / からを割ってくれるのを。"),
    ("When the light turns red, / they walk onto the road / and eat the nuts.", "信号が赤になると、 / 道路に歩いて出て / 実を食べます。"),
    ("[[4:( ③ ) you ever heard / a story about a crow / giving a present?]]", "聞いたことが（③）か / カラスの話を / プレゼントをくれる。"),
    ("In America, / a girl gave food to crows / every day.", "アメリカで、 / ある少女がカラスにえさをあげていました / 毎日。"),
    ("[[5:After a few years, / the crows began to bring small things to her, / like buttons and pieces of glass.]]", "数年後、 / カラスは小さな物を彼女に持ってくるようになりました、 / ボタンやガラスのかけらのような。"),
    ("She kept them / in a box.", "彼女はそれをとっておきました / 箱に。"),
    ("Crows also remember people / who were bad to them.", "カラスはまた人を覚えています / 自分たちにひどいことをした。"),
    ("In one study, / a scientist wore a mask / and caught some crows.", "ある研究で、 / 科学者がお面をつけて / カラスを何羽かつかまえました。"),
    ("[[7:After that, / crows got angry / when they saw that mask, / even years later.]]", "そのあと、 / カラスはおこりました / そのお面を見ると、 / 何年もたってからでも。"),
    ("[[6:Scientists are trying to understand / ( ④ ) crows remember faces / for such a long time.]]", "科学者たちは理解しようとしています / （④）カラスが顔を覚えているのか / そんなに長い間。"),
]


def e2():
    A = (qq('A1', '（　）に入る語を選びなさい。<br>' + en('My bag is as (　　) as yours.') + chs('ア big', 'イ bigger', 'ウ biggest', 'エ more big')) + space(12)
         + qq('A2', '（　）に入る語を選びなさい。<br>' + en('I don\'t know (　　) he was late for school.') + chs('ア why', 'イ what', 'ウ who', 'エ which')) + space(12))
    AANS = (ak('A1', 'ア　big', '〈<b>as ＋ もとの形 ＋ as</b>〉＝「～と同じくらい…」。比較級（bigger）や最上級は使わない。')
            + ak('A2', 'ア　why', '間接疑問〈<b>疑問詞 ＋ 主語 ＋ 動詞</b>〉。「なぜ遅れたのか」→ why。what・who は文の中に足りない語（主語・目的語）があるときに使う。'))
    B = ('<div class="ex"><p>' + ' '.join(plain(e).replace(' / ', ' ') for e, j in TXT) + '</p>'
         '<div class="small" style="color:#555">〔注〕crow カラス　tool 道具　walnut クルミ　shell から　run over ～をひく　button ボタン　piece かけら　mask お面　study 研究</div></div>'
         + qq('(1)', '文中の（ ① ）に入る語を選びなさい。' + chs('ア clever', 'イ lazy', 'ウ quiet', 'エ weak'))
         + qq('(2)', '文中の（ ② ）に入る語を選びなさい。' + chs('ア smart', 'イ smarter', 'ウ smartest', 'エ more smart'))
         + qq('(3)', 'カラスはなぜクルミを道路に置くのですか。<br>ア 車にクルミをひいてもらい、からを割るため。　イ 道路がクルミをかくすのに安全だから。<br>ウ 人にクルミをあげるため。　エ 信号の色を覚えるため。')
         + qq('(4)', '文中の（ ③ ）に入る語を選びなさい。' + chs('ア Are', 'イ Did', 'ウ Do', 'エ Have'))
         + qq('(5)', 'アメリカの少女に、カラスはどのようなことをしましたか。<br>ア 数年後、ボタンやガラスのかけらなどの小さな物を持ってくるようになった。　イ 少女の顔を忘れてしまった。<br>ウ 少女にえさを持ってきた。　エ 少女の箱をこわした。')
         + qq('(6)', '文中の（ ④ ）に入る語を選びなさい。' + chs('ア why', 'イ what', 'ウ who', 'エ which'))
         + qq('(7)', '本文の内容に合っているものを1つ選びなさい。<br>' + en('ア Crows can break walnut shells with their beaks.<br>イ The girl in America bought presents for crows.<br>ウ Crows remembered the mask for a long time.<br>エ Scientists already know everything about crows.<br>オ Crows eat walnuts when the light is green.')))
    ASK = asklist([(1, "Crows are very ( ① ) birds.", "すぐあとの文"), (2, "as ( ② ) as", "as と as の間の形"), (3, "クルミを道路に置く理由", "Why? のあとの So"),
                   (4, "( ③ ) you ever heard ～?", "ever ＋ 過去分詞"), (5, "アメリカの少女とカラス", "In America のあと"), (6, "understand ( ④ ) crows remember", "疑問詞 ＋ 主語 ＋ 動詞"), (7, "内容に合うもの", "1つずつ本文で確かめる")])
    WD = words([("crow", "クロウ", "カラス"), ("tool", "トゥール", "道具"), ("remember", "リメンバー", "覚えている"), ("scientist", "サイエンティスト", "科学者"), ("walnut", "ウォールナット", "クルミ"),
                ("shell", "シェル", "から"), ("break", "ブレイク", "割る"), ("run over", "ラン オウヴァ", "～をひく"), ("turn red", "ターン", "赤になる"), ("piece", "ピース", "かけら"),
                ("keep", "キープ", "とっておく"), ("mask", "マスク", "お面"), ("catch", "キャッチ", "つかまえる（過去 caught）"), ("angry", "アングリィ", "おこった")])
    P = passage("本文（カラスについての説明文）", ''.join(sl(e, j) for e, j in TXT))
    QS = [card(1, "(1)", "すぐあとの文が説明", "道具を使い、人の顔を覚える鳥。", link(1, [("( ① )", "", "They can use tools and remember people's faces.", "かしこい")]), "ア　clever",
               [("ア", "clever　かしこい", "○", "○", ""), ("イ", "lazy　なまけた", "×", "ない", ""), ("ウ", "quiet　静かな", "×", "ない", ""), ("エ", "weak　弱い", "×", "逆", "")], "形容詞の空所は、次の文の具体例から決める。"),
          card(2, "(2)", "as ＋ もとの形 ＋ as", "7歳の子どもと同じくらいかしこい。", '', "ア　smart",
               [("ア", "smart", "○", "○", ""), ("イ", "smarter", "×", "形", "than とセット"), ("ウ", "smartest", "×", "形", "the とセット"), ("エ", "more smart", "×", "形", "")], "as と as の間は形を変えない。"),
          card(3, "(3)", "Why? のあとの So が答え", "クルミを道路に置く理由。", link(3, [("理由", "", "So they wait for cars to run over the walnuts and break the shells.", "")]), "ア",
               [("ア", "車にからを割ってもらう", "○", "○", ""), ("イ", "安全だから", "×", "ない", ""), ("ウ", "人にあげる", "×", "ない", ""), ("エ", "信号を覚える", "×", "一部", "信号は食べるタイミング")], "筆者が Why? と問いかけたら、答えはすぐあと。"),
          card(4, "(4)", "Have you ever ＋ 過去分詞 ～?", "聞いたことがありますか。", '', "エ　Have",
               [("ア", "Are", "×", "形", ""), ("イ", "Did", "×", "形", "Did のあとは原形"), ("ウ", "Do", "×", "形", ""), ("エ", "Have", "○", "○", "ever ＋ heard（過去分詞）")], "ever と過去分詞（heard）があれば現在完了。"),
          card(5, "(5)", "In America のあとを読む", "カラスが少女にしたこと。", link(5, [("したこと", "", "the crows began to bring small things to her, like buttons and pieces of glass", "")]), "ア",
               [("ア", "小さな物を持ってきた", "○", "○", ""), ("イ", "顔を忘れた", "×", "逆", ""), ("ウ", "えさを持ってきた", "×", "人", "えさをあげたのは少女"), ("エ", "箱をこわした", "×", "ない", "箱は少女がとっておく所")], "だれがだれに何をしたか（gave／bring）を分ける。"),
          card(6, "(6)", "間接疑問：疑問詞 ＋ 主語 ＋ 動詞", "なぜ長い間覚えているのか。", link(6, [("( ④ )", "", "understand why crows remember faces", "")]), "ア　why",
               [("ア", "why", "○", "○", "理由を知りたい"), ("イ", "what", "×", "形", "remember の目的語 faces があるので不要"), ("ウ", "who", "×", "形", "主語 crows がある"), ("エ", "which", "×", "形", "")], "（　）のあとに主語・目的語がそろっていれば why・how・when・where。"),
          card(7, "(7)", "選択肢を1つずつ本文で確かめる", "内容に合うもの。", link(7, [("合う", "", "crows got angry when they saw that mask, even years later", "")]), "ウ",
               [("ア", "くちばしで割る", "×", "逆", "cannot break them"), ("イ", "少女がプレゼントを買った", "×", "人", "プレゼントをくれたのはカラス"), ("ウ", "お面を長く覚えていた", "○", "○", "even years later"),
                ("エ", "すでに全部知っている", "×", "逆", "are trying to understand"), ("オ", "青信号で食べる", "×", "逆", "red")], "already・everything など言い切りの強い語に注意。")]
    eprint('eigo', Y, '大問2', '長文読解（説明文）', '① 形容詞の空所は次の文の具体例から ② as ＋ もとの形 ＋ as ③ Why? の答えはすぐあと ④ Have you ever ＋ 過去分詞 ⑤ 間接疑問（疑問詞 ＋ 主語 ＋ 動詞） ⑥ 内容一致は1つずつ',
           A, AANS, B, ASK + WD + P + ''.join(QS), out(2), btime='目標 12分（本番の大問2と同じ7問）', atime='目標 各3分')


# ============================ 大問3 ============================
CHAT = [("①", "Lucas", "Hi, Kana! / Are you busy this Saturday?", "やあ、カナ！ / 今度の土曜日いそがしい？"),
        ("②", "Kana", "Not really. / What's up?", "そうでもないよ。 / どうしたの？"),
        ("③", "Lucas", "Let's go cycling / along the river. / [[1:I want to get stronger / for the soccer tournament / next month.]]", "サイクリングに行こうよ / 川ぞいを。 / もっと強くなりたいんだ / サッカーの大会のために / 来月の。"),
        ("④", "Kana", "Sounds good, / but the weather news says / it will be windy. / How about going to a museum?", "いいね、 / でも天気予報によると / 風が強いらしいよ。 / 博物館に行くのはどう？"),
        ("⑤", "Lucas", "OK. / The science museum has a new show.", "いいよ。 / 科学博物館で新しい展示をやってるよ。"),
        ("⑥", "Kana", "Can my cousin Emi come, too? / [[2:She is a college student / and studies stars.]]", "いとこのエミも来ていい？ / 大学生で / 星の勉強をしているの。"),
        ("⑦", "Lucas", "[[2:Emi! / She told us about the moon / at the summer camp.]] / I'd love to see her again.", "エミ！ / 月のことを話してくれたよね / サマーキャンプで。 / また会いたいな。"),
        ("⑧", "Kana", "What is the new show about?", "新しい展示は何について？"),
        ("⑨", "Lucas", "[[4:It's about robots / that help people / in space.]]", "ロボットについてだよ / 人を助ける / 宇宙で。"),
        ("⑩", "Kana", "Emi will love it! / Let's meet at the station / at ten. / [[3:I'll send Emi a message / tonight.]]", "エミはきっと気に入る！ / 駅で会おう / 10時に。 / エミにメッセージを送っておくね / 今夜。")]


def e3():
    A = (qq('A1', '会話を読んで、質問の答えを選びなさい。<br>' + en('A: Let\'s go to the library.　B: Why?　A: I have to write a report about trees.') + '<br>'
            + en('Q: Why does A want to go to the library?') + '<br>' + en('ア To read comics.　イ To write a report about trees.　ウ To meet B.　エ To study math.')) + space(12)
         + qq('A2', '会話を読んで、ミキがだれかを選びなさい。<br>' + en('A: Is Miki coming?　B: Yes. She is my sister. She plays the violin.　A: Oh, she played at the school festival!')
              + chs('ア Bの姉妹で、バイオリンをひく人', 'イ Aの姉妹', 'ウ 学園祭の先生', 'エ ピアノをひく人')) + space(12))
    AANS = (ak('A1', 'イ', 'Why? と聞かれたあとの発言が理由。I have to write a report about trees → イ。')
            + ak('A2', 'ア', 'Miki が出てくる発言を<b>全部集める</b>：She is my sister（Bの姉妹）／She plays the violin。2人の発言を合わせて人物をつかむ。'))
    B = ('<div class="ex" style="text-indent:0">' + ''.join(f'<div><b>{n} {w}:</b> {plain(e)}</div>' for n, w, e, j in CHAT)
         + '<div class="small" style="color:#555">〔注〕cycling サイクリング　tournament 大会　windy 風が強い　college 大学　robot ロボット　space 宇宙</div></div>'
         + qq('(1)', en('Why does Lucas want to go cycling?') + '<br>' + en('ア Because it will be windy.<br>イ Because he wants to get stronger for the soccer tournament.<br>ウ Because Emi likes cycling.<br>エ Because the museum is closed.'))
         + qq('(2)', en('Who is Emi?') + '<br>' + en('ア She is Lucas\'s sister who plays soccer.<br>イ She is Kana\'s cousin who studies stars at college.<br>ウ She is a scientist at the museum.<br>エ She is a teacher at the summer camp.'))
         + qq('(3)', en('What will Kana do before they meet?') + '<br>' + en('ア She will go cycling.<br>イ She will send Emi a message.<br>ウ She will buy a ticket.<br>エ She will study the moon.'))
         + qq('(4)', en('What is the new show at the science museum about?') + '<br>' + en('ア Stars and the moon.<br>イ Robots that help people in space.<br>ウ The weather.<br>エ Soccer players.')))
    ASK = asklist([(1, "Why does Lucas want to go cycling?", "ルーカスの cycling の発言"), (2, "Who is Emi?", "Emi が出てくる発言を集める"), (3, "What will Kana do before they meet?", "カナの最後の発言"),
                   (4, "What is the new show about?", "show の説明")])
    WD = words([("busy", "ビズィ", "いそがしい"), ("go cycling", "サイクリング", "サイクリングに行く"), ("along", "アロング", "～にそって"), ("tournament", "トゥアナメント", "大会"),
                ("windy", "ウィンディ", "風が強い"), ("show", "ショウ", "展示・ショー"), ("cousin", "カズン", "いとこ"), ("college", "カレッジ", "大学"), ("robot", "ロウバット", "ロボット"), ("space", "スペイス", "宇宙")])
    P = passage("本文（ルーカスとカナのチャット）", ''.join(sl(e, j, spk=f"{n} {w}") for n, w, e, j in CHAT))
    QS = [card(1, "(1)", "Why ～? → 理由の文", "サイクリングに行きたい理由。", link(1, [("理由", "", "I want to get stronger for the soccer tournament next month.", "③")]), "イ",
               [("ア", "風が強い", "×", "逆", "行かない理由"), ("イ", "大会のために強くなりたい", "○", "○", ""), ("ウ", "エミが好き", "×", "ない", ""), ("エ", "博物館が休み", "×", "ない", "")], "理由は because がなくても、すぐあとの I want to ～ で表される。"),
          card(2, "(2)", "人物の発言を全部集める", "エミはだれか。", link(2, [("カナ", "", "my cousin Emi / She is a college student and studies stars.", "⑥"), ("ルーカス", "", "She told us about the moon at the summer camp.", "⑦")]), "イ",
               [("ア", "ルーカスの姉", "×", "人", "カナのいとこ"), ("イ", "カナのいとこ・大学で星", "○", "○", ""), ("ウ", "博物館の科学者", "×", "ない", ""), ("エ", "キャンプの先生", "×", "一部", "月の話をしただけ")], "my cousin の my はだれか（話している人＝カナ）を確かめる。"),
          card(3, "(3)", "会う前にすること＝未来の I'll ～", "カナがすること。", link(3, [("する", "", "I'll send Emi a message tonight.", "⑩")]), "イ",
               [("ア", "サイクリング", "×", "時", "やめた"), ("イ", "エミにメッセージ", "○", "○", "tonight"), ("ウ", "チケットを買う", "×", "ない", ""), ("エ", "月の勉強", "×", "ない", "")], "tonight（今夜）は会う日（土曜日）より前。"),
          card(4, "(4)", "show の説明の文", "新しい展示の内容。", link(4, [("about", "", "It's about robots that help people in space.", "⑨")]), "イ",
               [("ア", "星と月", "×", "一部", "エミの勉強・キャンプの話"), ("イ", "宇宙で人を助けるロボット", "○", "○", ""), ("ウ", "天気", "×", "ない", ""), ("エ", "サッカー選手", "×", "ない", "")], "that help people in space が robots をくわしく説明している。")]
    eprint('eigo', Y, '大問3', '会話文（チャット）', '① Why ～? → 理由の文（I want to ～ も理由） ② 人物はその名前が出る発言を全部集める ③ 会う前にすること → I\'ll ～ ④ 名詞 ＋ that ～ の説明',
           A, AANS, B, ASK + WD + P + ''.join(QS), out(3), btime='目標 8分（本番の大問3と同じ4問）', atime='目標 各3分')


# ============================ 大問4 ============================
def e4():
    A = defq('A1', 'a person who works on a farm', ['ア farmer', 'イ doctor', 'ウ pilot', 'エ singer']) + space(10) + defq('A2', 'the first month of the year', ['ア December', 'イ January', 'ウ March', 'エ June']) + space(10)
    AANS = (ak('A1', 'ア　farmer', '<b>a person</b>（人）→ <b>who works on a farm</b>（農場で働く）。')
            + ak('A2', 'イ　January', '<b>the first month</b>（最初の月）＝ 1月。'))
    B = ('<div style="margin-bottom:1.5mm">次の英文が表す語を、ア～エの中から1つずつ選び、記号で答えなさい。</div>'
         + defq('(1)', 'a building where you can stay when you travel', ['ア hotel', 'イ school', 'ウ library', 'エ station'])
         + defq('(2)', 'the season that comes after spring', ['ア fall', 'イ summer', 'ウ winter', 'エ spring'])
         + defq('(3)', 'a part of your face that you smell something with', ['ア ear', 'イ eye', 'ウ mouth', 'エ nose'])
         + defq('(4)', 'a machine which keeps food cold', ['ア air conditioner', 'イ refrigerator', 'ウ microwave', 'エ washing machine']))
    ASK = asklist([(1, "a building where you can stay when you travel", "建物 ＋ 旅行で泊まる"), (2, "the season that comes after spring", "季節 ＋ 春のあと"),
                   (3, "a part of your face … smell", "顔の部分 ＋ におい"), (4, "a machine which keeps food cold", "機械 ＋ 食べ物を冷たく")])
    QS = [card(1, "(1)", "a building where ～ ＝ ～する建物", "旅行のとき泊まる建物。", tbl(["選択肢", "building", "stay when you travel", ""], [[">hotel", "○", "○", "○"], ["school", "○", "×", "×"], ["library", "○", "×", "×"], ["station", "○", "×", "×"]]), "ア　hotel", None, "stay ＝ 泊まる・滞在する。"),
          card(2, "(2)", "the season that ～", "春のあとに来る季節。", tbl(["選択肢", "season", "after spring", ""], [["fall", "○", "×（夏のあと）", "×"], [">summer", "○", "○", "○"], ["winter", "○", "×", "×"], ["spring", "○", "×（自分）", "×"]]), "イ　summer", None, "after（あと）と before（前）を逆にしない。"),
          card(3, "(3)", "a part of ～ that you … with ＝ …に使う部分", "においをかぐ顔の部分。", tbl(["選択肢", "face", "smell", ""], [["ear", "○", "×（聞く）", "×"], ["eye", "○", "×（見る）", "×"], ["mouth", "○", "×（食べる）", "×"], [">nose", "○", "○", "○"]]), "エ　nose", None, "with は「～を使って」。"),
          card(4, "(4)", "a machine which ～", "食べ物を冷たく保つ機械。", tbl(["選択肢", "machine", "keeps food cold", ""], [["air conditioner", "○", "×（部屋）", "×"], [">refrigerator（冷蔵庫）", "○", "○", "○"], ["microwave", "○", "×（温める）", "×"], ["washing machine", "○", "×（洗う）", "×"]]), "イ　refrigerator", None, "keep ＋ もの ＋ cold ＝ ～を冷たく保つ。")]
    eprint('eigo', Y, '大問4', '単語の定義', '① 最初の名詞（a building／the season／a part／a machine）で仲間を決める ② where／that／which ～ の説明を条件に分ける ③ 選択肢を表で1つずつ○×',
           A, AANS, B, ASK + ''.join(QS), out(4), btime='目標 4分（本番の大問4と同じ4問）', atime='目標 各2分')


# ============================ 大問5 ============================
def e5():
    A = kaki('A1', 'I don\'t have any brothers.', 'I have (　　　) brothers.') + space(10) + kaki('A2', 'What time does the shop open? Do you know?', 'Do you know what time the shop (　　　)?') + space(10)
    AANS = (ak('A1', 'no', '〈<b>not any ～</b>〉＝〈<b>no ～</b>〉「1つも～ない」。no を使うと don\'t が消える。')
            + ak('A2', 'opens', '間接疑問は〈疑問詞 ＋ <b>主語 ＋ 動詞</b>〉。does が消えるので、動詞に 3単現の s をつける。'))
    B = ('<div style="margin-bottom:1.5mm">次の各組の英文がほぼ同じ内容になるように、（　）に適切な語を1語ずつ入れなさい。</div>'
         + kaki('(1)', 'There isn\'t any milk in the bottle.', 'There is (　　　) milk in the bottle.')
         + kaki('(2)', 'Where does she live? Do you know?', 'Do you know where she (　　　)?')
         + kaki('(3)', 'How can I get to the museum?', 'Can you tell me the (　　　) to the museum?'))
    ASK = asklist([(1, "isn't any → is (　)", "not any ＝ no"), (2, "Where does she live? → where she (　)", "疑問詞 ＋ 主語 ＋ 動詞"), (3, "How can I get to ～? → the (　) to ～", "行き方")])
    QS = [card(1, "(1)", "not any ＝ no", "牛乳が1滴もない。", steps(["isn't any milk（少しもない）", "is <b>no</b> milk（not が消える）"]), "no", None, "There is not milk とはしない。"),
          card(2, "(2)", "間接疑問：疑問詞 ＋ 主語 ＋ 動詞", "彼女がどこに住んでいるか。", steps(["Where <b>does</b> she live?", "where she <b>lives</b>（does が消える → 3単現の s）"]), "lives", None, "live のままにしない。"),
          card(3, "(3)", "the way to ～ ＝ ～への行き方", "博物館への行き方。", steps(["How can I get to ～?（どうやって行けますか）", "the <b>way</b> to ～（～への道・行き方）"]), "way", None, "road（道路）ではなく way（行き方）。")]
    eprint('eigo', Y, '大問5', '書きかえ（適語補充）', '① not any ＝ no ② 間接疑問：疑問詞 ＋ 主語 ＋ 動詞（does が消えたら s） ③ How can I get to ～? ＝ the way to ～',
           A, AANS, B, ASK + ''.join(QS), out(5), btime='目標 4分（本番の大問5と同じ3問）', atime='目標 各2分')


# ============================ 大問6 ============================
def e6():
    A = (qq('A1', en('This book was (　　) by Soseki.') + chs('ア write', 'イ wrote', 'ウ written', 'エ writing')) + space(8)
         + qq('A2', en('The man (　　) on the bench is my uncle.') + chs('ア sits', 'イ sat', 'ウ sitting', 'エ is sitting')) + space(8))
    AANS = (ak('A1', 'ウ　written', '本は「書かれた」→ 受け身〈<b>was ＋ 過去分詞 ＋ by ～</b>〉。write-wrote-written。')
            + ak('A2', 'ウ　sitting', '〈<b>名詞 ＋ ～ing ＋ 語句</b>〉＝「～している（名詞）」。文の動詞は is なので、もう1つ動詞（sits・is sitting）は入らない。'))
    B = ('<div style="margin-bottom:1.5mm">次の英文の（　）に最も適する語（句）を、ア～エの中から1つずつ選び、記号で答えなさい。</div>'
         + qq('(1)', en('This temple (　　) by many people last year.') + chs('ア is visiting', 'イ visited', 'ウ visits', 'エ was visited'))
         + qq('(2)', en('(　　) do you like better, cats or dogs?') + chs('ア How', 'イ What', 'ウ Where', 'エ Which'))
         + qq('(3)', en('The girl (　　) the piano is my sister.') + chs('ア is playing', 'イ played', 'ウ playing', 'エ plays')))
    ASK = asklist([(1, "This temple (　) by many people last year.", "by ＋ last year"), (2, "(　) do you like better, A or B?", "2つから選ぶ"), (3, "The girl (　) the piano is …", "文の動詞は is")])
    QS = [card(1, "(1)", "受け身：was ＋ 過去分詞 ＋ by", "寺は去年多くの人に訪れられた。", '', "エ　was visited",
               [("ア", "is visiting", "×", "形", "寺が訪れているになる"), ("イ", "visited", "×", "形", "寺が訪れた"), ("ウ", "visits", "×", "形", ""), ("エ", "was visited", "○", "○", "last year → 過去")], "by ～ と last year の両方を見る。"),
          card(2, "(2)", "Which ～ better, A or B?", "ねこと犬のどちらが好き？", '', "エ　Which",
               [("ア", "How", "×", "形", ""), ("イ", "What", "×", "形", "選択肢が決まっていないとき"), ("ウ", "Where", "×", "形", ""), ("エ", "Which", "○", "○", "A or B から選ぶ")], "A or B があれば Which。"),
          card(3, "(3)", "名詞 ＋ ～ing ＋ 語句", "ピアノをひいている女の子。", '', "ウ　playing",
               [("ア", "is playing", "×", "形", "動詞が2つになる"), ("イ", "played", "×", "形", "ピアノがひかれた女の子？"), ("ウ", "playing", "○", "○", ""), ("エ", "plays", "×", "形", "動詞が2つ")], "文の動詞（is）がすでにあれば、空所は ～ing か過去分詞。")]
    eprint('eigo', Y, '大問6', '適語（句）選択', '① 受け身：was ＋ 過去分詞 ＋ by ② A or B から選ぶ → Which ③ 名詞 ＋ ～ing（文の動詞が別にあるとき）',
           A, AANS, B, ASK + ''.join(QS), out(6), btime='目標 3分（本番の大問6と同じ3問）', atime='目標 各2分')


# ============================ 大問7 ============================
def e7():
    A = (qq('A1', '今日は早く寝なければならない。<br>' + en('I (ア go　イ to　ウ have) to bed early today.')) + space(10)
         + qq('A2', '彼らは彼をケンと呼びます。<br>' + en('They (ア Ken　イ him　ウ call).')) + space(10))
    AANS = (ak('A1', 'ウ → イ → ア（have to go）', '「～しなければならない」＝ <b>have to ＋ 動詞の原形</b>。')
            + ak('A2', 'ウ → イ → ア（call him Ken）', '「A を B と呼ぶ」＝ <b>call A B</b>。A（人）が先、B（呼び名）があと。'))
    B = ('<div style="margin-bottom:1.5mm">日本文の意味になるように、（　）内のア～エの語（句）を並べかえて、記号で答えなさい。</div>'
         + qq('(1)', '道をわたるときは気をつけなければならない。<br>' + en('You (ア to　イ be　ウ have　エ careful) when you cross the street.'))
         + qq('(2)', '英語の歌を歌うことはとても楽しい。<br>' + en('(ア English songs　イ a lot of fun　ウ is　エ singing).'))
         + qq('(3)', 'あそこで走っている男の子を知っていますか。<br>' + en('Do you know (ア the boy　イ running　ウ over　エ there)?'))
         + qq('(4)', 'わたしたちはそのねこをタマと呼びます。<br>' + en('We (ア Tama　イ the　ウ call　エ cat).')))
    ASK = asklist([(1, "気をつけなければならない", "have to be ＋ 形容詞"), (2, "歌を歌うことは楽しい", "～ing が主語"), (3, "あそこで走っている男の子", "名詞 ＋ ～ing ＋ 語句"), (4, "ねこをタマと呼ぶ", "call A B")])
    QS = [card(1, "(1)", "have to ＋ be ＋ 形容詞", "気をつけなければならない。", chunks([("You have to", "～しなければならない", 1), ("be careful", "気をつける", 4)]), "ウ → ア → イ → エ", None, "careful は形容詞なので be が必要。"),
          card(2, "(2)", "～ing が主語（～することは）", "歌を歌うことは。", chunks([("Singing English songs", "英語の歌を歌うことは", 1), ("is", "～だ", 4), ("a lot of fun", "とても楽しい", 2)]), "エ → ア → ウ → イ", None, "～ing ＋ 語句 で1つの主語。動詞は is（単数）。"),
          card(3, "(3)", "名詞 ＋ ～ing ＋ 語句", "あそこで走っている男の子。", chunks([("the boy", "男の子", 1), ("running", "走っている", 4), ("over there", "あそこで", 2)]), "ア → イ → ウ → エ", None, "running the boy としない。～ing は名詞のあと。"),
          card(4, "(4)", "call A B（A を B と呼ぶ）", "そのねこをタマと。", chunks([("We call", "呼ぶ", 1), ("the cat", "そのねこを", 4), ("Tama", "タマと", 2)]), "ウ → イ → エ → ア", None, "call Tama the cat にすると「タマをそのねこと呼ぶ」。")]
    eprint('eigo', Y, '大問7', '並べかえ（整序）', '① have to be ＋ 形容詞 ② ～ing が主語 ③ 名詞 ＋ ～ing ＋ 語句 ④ call A B',
           A, AANS, B, ASK + ''.join(QS), out(7), btime='目標 4分（本番の大問7と同じ4問）', atime='目標 各2分')


ALL = {1: e1, 2: e2, 3: e3, 4: e4, 5: e5, 6: e6, 7: e7}
if __name__ == '__main__':
    for k in ([int(a) for a in sys.argv[1:]] or list(ALL)):
        ALL[k]()
