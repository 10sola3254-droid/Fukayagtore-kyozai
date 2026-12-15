# -*- coding: utf-8 -*-
from core import *

ASK3 = asklist([
    (1, "At first, that looked very strange to me. を入れる場所", "that（それ）がさすもの＝前の文の内容"),
    (2, "〔 is / the / whole / covered / country 〕の並べかえ", "be covered in ～（～でおおわれている）"),
    (3, "I wish I（　）a traditional Irish instrument.（ア〜エ）", "I wish のあとの動詞の形"),
    (4, "セント・パトリックス・デーに何を着るか（They usually（　）.）", "第2段落 wearing green clothes"),
    (5, "本文と合う文を1つ選ぶ", "パレードの場所、だれが何をしたか"),
])

W3 = words([
    ("national holiday", "ナショナル ハリデイ", "国民の祝日"), ("religion", "リリヂョン", "宗教"), ("celebrate", "セレブレイト", "祝う"),
    ("clothes", "クロウズ", "服"), ("reason", "リーズン", "理由"), ("another name", "アナザァ ネイム", "別の名前"),
    ("whole", "ホウル", "全体の"), ("be covered in ～", "カヴァド", "～でおおわれている"), ("wet", "ウェット", "しめった"),
    ("join", "ヂョイン", "参加する"), ("traditional", "トラディショナル", "伝統的な"), ("I wish I could ～", "ウィッシュ", "～できたらいいのに"),
    ("popular", "パピュラァ", "人気のある"), ("for example", "イグザンプル", "たとえば"), ("take part in ～", "テイク パート", "～に参加する"),
])

P3 = passage("本文（Ayumi の発表：セント・パトリックス・デー）",
 para("第1段落：アイルランドでの経験") +
 sl("When I was an elementary school student, / I lived in Ireland.", "小学生のころ、 / 私はアイルランドに住んでいました。") +
 sl("I had a great time / and a lot of experiences.", "すばらしい時間を過ごし、 / たくさんの経験をしました。") +
 sl("Today / I'll tell you about one of my interesting experiences / in Ireland.", "今日は / 私のおもしろい経験の1つについて話します / アイルランドでの。") +
 para("第2段落：緑の服の日") +
 sl("There are a lot of national holidays / related to religion / in Ireland.", "国民の祝日がたくさんあります / 宗教と関係のある / アイルランドには。") +
 sl("One is Saint Patrick's Day. / Do you know it? / It is celebrated every year on March 17.", "1つはセント・パトリックス・デーです。 / 知っていますか。 / 毎年3月17日に祝われます。") +
 sl("These are the pictures of the day. / [[1:In the pictures,]] / [[4:people are {{wearing green clothes}}]] / [[1:and are dancing on the street.]]", "これはその日の写真です。 / 写真では、 / 人々が緑の服を着て / 通りでおどっています。") +
 sl("[[1:So, the streets become green.]] / 【 A 】", "だから、通りが緑になります。 / 【A】") +
 sl("[[1:Why do people wear green clothes / on Saint Patrick's Day?]]", "なぜ人々は緑の服を着るのでしょう / セント・パトリックス・デーに。") +
 sl("One of the reasons is related to / another name for Ireland, / The Emerald Isle. / 【 B 】", "理由の1つは関係があります / アイルランドの別の名前と / 「エメラルドの島」という。 / 【B】") +
 sl("[[2:This name means / that〔 is ／ the ／ whole ／ covered ／ country 〕in green,]] / because it rains a lot, / and is warm and wet in summer.", "この名前は意味します / 国全体が緑でおおわれていることを、 / 雨がたくさん降り、 / 夏は暖かくしめっているので。") +
 sl("So, green is the symbol of Ireland / and used on Saint Patrick's Day.", "だから、緑はアイルランドの象徴で、 / セント・パトリックス・デーに使われます。") +
 para("第3段落：パレードに参加") +
 sl("[[5:On the day, / I wore green clothes / and {{joined the parade}} with my family.]]", "その日、 / 私は緑の服を着て、 / 家族とパレードに参加しました。") +
 sl("It was a wonderful time / [[5:because I {{enjoyed traditional Irish music}}, / clothes, and food.]] / 【 C 】", "すばらしい時間でした / 伝統的なアイルランドの音楽を楽しんだから、 / 服や食べ物も。 / 【C】") +
 sl("The sound of Irish music was interesting. / [[3:I wish I（　　）a traditional Irish instrument.]]", "アイルランドの音楽の音はおもしろかったです。 / 伝統的なアイルランドの楽器を（　）。") +
 para("第4段落：世界に広がる") +
 sl("Today, / Saint Patrick's Day is becoming popular. / It is celebrated in other cities and countries.", "今日では、 / セント・パトリックス・デーは人気になってきています。 / ほかの都市や国でも祝われています。") +
 sl("For example, / one of the biggest parades is held in New York / because a lot of Irish people live there.", "たとえば、 / いちばん大きなパレードの1つはニューヨークで行われます / たくさんのアイルランドの人が住んでいるので。") +
 sl("People are happy / to take part in the Saint Patrick's Day parade.", "人々は喜んでいます / セント・パトリックス・デーのパレードに参加して。") +
 '<div class="note2">〔注〕relate to ～ ～と関連がある／religion 宗教／The Emerald Isle エメラルドの島／symbol 象徴／parade 行進／Irish アイルランドの／instrument 楽器／hold ～ ～を開催する</div>')

q1 = qcard(3, "問1", "3点", "1文を入れる場所を選ぶ",
 prob("本文中の【A】～【C】のいずれかに、<span class='en'>At first, that looked very strange to me.</span> という1文を補います。どこに補うのが最も適切ですか。【A】～【C】の中から一つ選びなさい。") +
 askline("「<b>最初は、それ</b>は私にはとても<b>奇妙に見えた</b>」。that（それ）がさすものはどれか。") +
 link(1, [("that looked very strange", "それは奇妙に見えた", "people are wearing green clothes … the streets become green【 A 】", "人々が緑の服でおどり、通りが緑になる", "←前", "入れる文", "本文"),
          ("At first（最初は）", "", "Why do people wear green clothes …?", "なぜ緑の服を着るの？（理由の説明へ）", "→後ろ", "入れる文", "本文")]) +
 bub("通りが<b>緑だらけ</b> → 「最初は<b>奇妙に見えた</b>」→「<b>なぜ</b>緑の服を着るの？」と理由の説明へ。A に入れると、気持ちと疑問がつながる。") +
 ans("A") +
 ox([("【A】", "通りが緑になる、のあと", "○", "○", "奇妙に見えた → なぜ？とつながる"), ("【B】", "エメラルドの島、のあと", "×", "話", "名前の説明のとちゅう。that がさすものがない"), ("【C】", "パレードを楽しんだ、のあと", "×", "逆", "wonderful time（すばらしい）と strange が合わない")]) +
 miss("that（それ）は<b>前の文の内容</b>をさす。入れたあと、前の文と次の文がつながるか読んで確かめる。"))

q2 = qcard(3, "問2", "4点", "語を並べかえる",
 prob("〔 is / the / whole / covered / country 〕内のすべての語を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>This name means that〔　　　　　　〕in green, …</span>") +
 askline("「この名前は、<b>国全体が緑でおおわれている</b>ことを意味する」の文にする。") +
 steps([("that のあとは「主語＋動詞」。主語は<b>the whole country</b>（国全体）。the ＋ whole（全体の）＋ country の順。", chunks([("the whole country", "① 国全体が", 1), ("is covered", "② おおわれている", 4), ("in green", "③ 緑で", 0)])),
        "動詞は be covered in ～（～でおおわれている）→ <b>is covered</b>。",
        "うしろの in green につながる。"]) +
 grp(ans("the whole country is covered"),
     touan("この形で書けば4点", "This name means that〔 <span class='fill'>the whole country is covered</span> 〕in green, …")) +
 miss("× the country whole（whole は名詞の前）　× is the whole country covered（疑問文の語順にしない）"))

q3 = qcard(3, "問3", "3点", "（　）に入る語句を選ぶ",
 prob("下線部について、（　）にあてはまる最も適切なものを、次のア～エの中から一つ選びなさい。<br><span class='en'>I wish I（　）a traditional Irish instrument.</span><br>ア could play　イ will play　ウ are playing　エ have played") +
 askline("「伝統的なアイルランドの楽器を<b>（　）</b>」。I wish のあとの形。") +
 link(3, [("I wish I（　）", "～ならいいのに", "I wish ＋ 主語 ＋ 過去形（could）", "今できないことを願う形（仮定法）", "→", "空欄の文", "文法")]) +
 bub("I wish ～ は「（実際はちがうけれど）<b>～ならいいのに</b>」。うしろは<b>過去形</b>を使う → <b>could play</b>（演奏できたらいいのに）。") +
 ans("ア") +
 ox([("ア", "could play（演奏できたらいいのに）", "○", "○", "I wish ＋ 過去形"), ("イ", "will play", "×", "形", "I wish のあとに will は使わない"),
     ("ウ", "are playing", "×", "形", "I のあとに are は使わない"), ("エ", "have played", "×", "形", "I wish のあとは過去形")]) +
 miss("I wish の文は「今の願い」でも<b>過去形</b>（could／were など）にする。"))

q4 = qcard(3, "問4", "4点", "英語の質問に答える（（　）をうめる）",
 prob("本文の内容に関する次の質問の答えとなるように、（　）に適切な英語を書きなさい。<br><span class='en'>Question: What do people in Ireland wear on Saint Patrick's Day?<br>Answer: They usually（　　　）.</span>") +
 askline("セント・パトリックス・デーに、人々は<b>何を着る</b>か。") +
 link(4, [("What do people … wear …?", "何を着る？", "people are wearing green clothes", "人々は緑の服を着ている", "→", "質問", "本文")]) +
 bub("答えの文は They usually（　）. → <b>動詞から</b>書く。質問の wear を使って <b>wear green clothes</b>。") +
 grp(ans("wear green clothes"),
     touan("この形で書けば4点", "They usually（ <span class='fill'>wear green clothes</span> ）.")) +
 gen([("green clothes", "wear green clothes", "（　）の前に動詞がないので wear から書く"), ("wearing green clothes", "wear green clothes", "usually のあとは現在形 wear"), ("wear green", "wear green clothes", "「緑の服」まで書く")]))

q5 = qcard(3, "問5", "4点", "本文と合う文を1つ選ぶ",
 prob("本文の内容と合うものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア People in Ireland say that the Saint Patrick's Day parade is only held in Ireland.<br>イ People in Ireland believe that \"The Emerald Isle\" comes from Saint Patrick's Day.<br>ウ Ayumi joined the Saint Patrick's Day parade and enjoyed traditional Irish music.<br>エ Ayumi thinks that Saint Patrick's Day has not become popular around the world yet.</span>") +
 askline("ア〜エに1つずつ ○× をつける。") +
 link(5, [("joined the parade and enjoyed traditional Irish music", "パレードに参加し、伝統的な音楽を楽しんだ", "joined the parade … enjoyed traditional Irish music", "パレードに参加…伝統的な音楽を楽しんだ", "＝", "選択肢ウ", "本文")]) +
 bub("第3段落の2つの文を、ウは<b>1文にまとめたもの</b>。") +
 ans("ウ") +
 ox([("ア", "パレードはアイルランドだけで行われる", "×", "逆", "ニューヨークでも行われる"),
     ("イ", "エメラルドの島はこの日から来ている", "×", "逆", "名前は「国全体が緑」だから。日の名前からではない"),
     ("ウ", "パレードに参加し、伝統的な音楽を楽しんだ", "○", "○", "joined the parade / enjoyed traditional Irish music"),
     ("エ", "まだ世界で人気になっていない", "×", "逆", "is becoming popular / other cities and countries")]) +
 miss("イは本文の言葉（The Emerald Isle・Saint Patrick's Day）を使っているが、<b>関係が逆</b>。どちらが理由かを確かめる。"))

D3 = dict(n=3, title="Ayumi の発表（セント・パトリックス・デー）", pt="18点", head=ASK3 + W3 + P3, qs=[q1, q2, q3, q4, q5])
