# -*- coding: utf-8 -*-
from core import *

TXT = ("<div class='en'>　Japanese schools have changed a lot over the years. I found a website that shows many new teaching tools. Today, there are small projectors and big screens in classrooms. They help to make lessons easier to understand. More than twenty years ago, when I was a junior high school student, we only had a blackboard with the teacher's writing and a few pictures. Without all the useful tools we have now, you would have trouble in understanding the lesson in the past. However, some reports say that because of so many pictures and videos, students are not using their imagination.<br>"
 "　I read an article about a new system of elementary schools in Japan. In the past, one teacher usually taught all subjects. Today, however, more and more schools are adopting a subject teacher system in some subjects, such as science or English. In the article, a student said, \"I was nervous at first about having a different teacher in some subjects. But I am happy now because I can learn from many teachers.\"<br>"
 "　What do you think about the use of computers, such as tablets? You can watch videos to study on your computer at home. Now, I'm going to ask you one question. Which do you like better, studying in a classroom with teachers and friends or studying by watching videos at home?</div>"
 "<div class='note2'>〔注〕over the years 長年にわたって／projector プロジェクター／screen スクリーン／without ～ ～がなかったら／have trouble in ～ ～に苦労する／imagination 想像力／article 記事／system 制度／adopt a subject teacher system 教科担任制を採用する／tablet タブレット型のコンピュータ</div>")

intro5 = '<div class="intro"><div class="cap">この大問の重要表現</div>' + table(["表現", "発音", "意味", "例文"], [
    ["make ～ easier to understand", "イーズィア", "～をわかりやすくする", "They help to make lessons easier to understand."],
    ["have trouble in ～ing", "トラブル", "～するのに苦労する", "You would have trouble in understanding the lesson."],
    ["more and more ～", "モア アンド モア", "ますます多くの～", "More and more schools are adopting it."],
    ["Which do you like better, A or B?", "ウィッチ／ベタァ", "AとBではどちらが好き？", "Which do you like better, tea or coffee?"],
    ["I like ～ because …", "ビコーズ", "…なので～が好き", "I like studying at home because I can …"]]) + \
    '<div style="margin-top:1mm"><b style="color:#1F4E79">単語表</b></div>' + table(["単語", "発音", "意味", "単語", "発音", "意味"], [
    ["useful", "ユースフル", "役に立つ", "subject", "サブジェクト", "教科"],
    ["tool", "トゥール", "道具", "nervous", "ナーヴァス", "緊張して"],
    ["blackboard", "ブラックボード", "黒板", "article", "アーティクル", "記事"],
    ["imagination", "イマジネイション", "想像力", "video", "ヴィディオウ", "動画"]]) + '</div>'

passage5 = ('<div class="passage"><div class="cap">本文（Ms. King のスピーチ・全文スラッシュ訳）</div>' +
 '<div class="para">第1段落：教室の道具の変化</div>' +
 sl3("Japanese schools have changed a lot / over the years.", "日本の学校は大きく変わりました / 長年にわたって。") +
 sl3("I found a website / that shows many new teaching tools.", "ウェブサイトを見つけました / 新しい教える道具をたくさん紹介する。") +
 sl3("Today, / there are small projectors and big screens / in classrooms.", "今日、 / 小さなプロジェクターと大きなスクリーンがあります / 教室に。") +
 sl3("[[They help to make lessons]] / [[easier to understand.]]", "それらは授業を～にするのに役立ちます / よりわかりやすく。") +
 sl3("More than twenty years ago, / [[when I was a junior high school student,]] / [[we only had a blackboard]] / with the teacher's writing and a few pictures.", "20年以上前、 / 私が中学生だったとき、 / 黒板しかありませんでした / 先生の文字と少しの絵がある。") +
 sl3("Without all the [[useful]] tools / we have now, / you would have trouble / in understanding the lesson / in the past.", "役に立つ道具が全部なかったら / 今ある、 / 苦労したでしょう / 授業を理解するのに / 昔は。") +
 sl3("However, / some reports say / that because of so many pictures and videos, / students are not using their imagination.", "しかし、 / ～と言う報告もあります / たくさんの絵や動画のせいで / 生徒が想像力を使っていないと。") +
 '<div class="para">第2段落：小学校の教科担任制</div>' +
 sl3("I read an article / about a new system / of elementary schools in Japan.", "記事を読みました / 新しい制度について / 日本の小学校の。") +
 sl3("In the past, / one teacher usually taught all subjects.", "昔は、 / ふつう1人の先生が全教科を教えていました。") +
 sl3("Today, however, / more and more schools are adopting a subject teacher system / in some subjects, / such as science or English.", "しかし今日、 / 教科担任制を採用する学校がふえています / いくつかの教科で、 / 理科や英語のような。") +
 sl3("In the article, / a student said, / \"I was nervous at first / about having a different teacher / in some subjects.", "記事の中で、 / ある生徒が言いました、 / 「最初は緊張していました / ちがう先生に習うことに / いくつかの教科で。") +
 sl3("But I am happy now / because I can learn / from many teachers.\"", "でも今はうれしいです / 学べるので / たくさんの先生から。」") +
 '<div class="para">第3段落：Ms. King からの質問</div>' +
 sl3("What do you think / about the use of computers, / such as tablets?", "どう思いますか / コンピュータを使うことについて、 / タブレットのような。") +
 sl3("You can watch videos / to study / on your computer at home.", "動画を見ることができます / 勉強するために / 家でコンピュータで。") +
 sl3("Now, / I'm going to ask you one question.", "では、 / 1つ質問をします。") +
 sl3("Which do you like better, / studying in a classroom with teachers and friends / or studying by watching videos at home?", "どちらが好きですか、 / 先生や友達と教室で学ぶことと / 家で動画を見て学ぶことでは？") + '</div>')

PTXT = ("<div class='en'>　When I was a child, I went to the library every week and borrowed many paper books. Today, many people read e-books on their smartphones. E-books are light, and you can carry many books in one small phone. That is very convenient for people who travel a lot. However, some people say reading on a screen makes their eyes tired.<br>"
 "　Last year, I read an article about a school in Japan. Students there read paper books for ten minutes every morning. A student said, \"At first, I didn't like reading. But now I enjoy it because I can choose books I like.\"<br>"
 "　Now, I'm going to ask you one question. Which do you like better, reading paper books or reading e-books?</div>"
 "<div class='note2'>〔注〕borrow 借りる／e-book 電子書籍／light 軽い／convenient 便利な／travel 旅行する</div>")

q1 = dict(no="問1", pt="3点", ttl="本文から1語をぬき出す",
 ask="New teaching tools, such as projectors and screens, are（　）when students study at school. の（　）に入る1語を本文からぬき出す。",
 prob=TXT + "問1 本文の内容に合うように、次の英文の（　）にあてはまる最も適切な1語を、本文中から抜き出して書きなさい。<br>New teaching tools, such as projectors and screens, are（　　）when students study at school.",
 ans="useful", kata=K("（　）の文のキーワード（projectors and screens）を本文で探す", "are（　）→ 形容詞が入ると決める", "本文の中で道具を説明する形容詞を1語ぬき出す"),
 first="聞かれているのは「道具がどんなものか（形容詞1語）」。まず本文で tools を説明している形容詞を探す。→ are のあとには形容詞が入るから。",
 ss=[("（　）に入る語の種類を決める", ["New teaching tools … are（形容詞）", "← 道具は「どんな」もの？"], chunks([("New teaching tools", "新しい道具は", 1), ("are（ ? ）", "～である", 4), ("when students study", "生徒が学ぶとき", 2)])),
     ("本文で tools の前の形容詞を探す", ["all the useful tools we have now", "← useful（役に立つ）が tools を説明"], chain("道具はどんなもの？", "all the [[useful]] tools we have now", "useful")),
     ("意味を確かめる", ["They help to make lessons easier to understand ← 役に立つ話", "確かめ：new は（　）の前にすでにある"], table(["候補", "合う？"], [["{{useful}}（役に立つ）", "{{○}} 授業がわかりやすくなる"], ["new", "× 文の最初にある"], ["small／big", "× 大きさの話ではない"]]))],
 terms=["useful（ユースフル）役に立つ", "tool（トゥール）道具"],
 miss=["× easier（比較級で形が合わない）→ ○ tools を説明する useful"],
 touan=("この形で書けば3点", "New teaching tools, such as projectors and screens, are（ <span class='fill'>useful</span> ）when students study at school.<br>答 <span class='r'>useful</span>"),
 prac=dict(q=PTXT + "問 本文の内容に合うように、次の英文の（　）にあてはまる最も適切な1語を、本文中から抜き出して書きなさい。<br>E-books are（　　）for people who travel a lot because they are light.",
  hint="people who travel a lot が出てくる文を探す。", a="convenient",
  ss=[("同じ語がある文を探す", ["That is very convenient for people who travel a lot.", "That ＝ 軽くてたくさん持ち運べること"], chain("電子書籍はどんなもの？", "very [[convenient]] for people who travel a lot", "convenient")),
      ("（　）に入れて確かめる", ["E-books are convenient for people who travel a lot.", "確かめ：light（軽い）は文の最後にすでにある"], chunks([("E-books are", "電子書籍は", 1), ("{{convenient}}", "便利だ", 4), ("for people who travel a lot", "よく旅行する人にとって", 2)]))],
  touan=("この形で書けば3点", "E-books are（ <span class='fill'>convenient</span> ）for people who travel a lot because they are light.")))

q2 = dict(no="問2", pt="3点", ttl="本文の内容と合う文を選ぶ（日本語の選択肢）",
 ask="本文の内容と合うものを、日本語の選択肢ア〜エから1つ選ぶ。",
 prob=TXT + "問2 本文の内容と合うものを、次のア～エの中から一つ選びなさい。<br>ア プロジェクターやスクリーンによって、生徒は授業を理解することに苦労している。<br>イ 教科によって先生が変わるので、ある小学生は今でも緊張している。<br>ウ Ms. King が中学生の頃、授業は黒板を使って行われていた。<br>エ 教科担任制を採用する学校は、減ってきている。",
 ans="ウ", kata=K("選択肢のキーワード（苦労・今でも緊張・中学生の頃・減って）に印をつける", "本文の同じ場所を探す", "時（今・昔）や増減の向きまでくらべて ○× をつける"),
 first="聞かれているのは「本文と合う文」。まず選択肢のキーワードを英語で考え、本文の場所を探す。→ 中学生の頃 ＝ when I was a junior high school student のように、言いかえで見つかるから。",
 ss=[("キーワードを英語にして探す", ["中学生の頃 → when I was a junior high school student", "黒板 → a blackboard"], chain("Ms. King が中学生の頃は？", "[[when I was a junior high school student, we only had a blackboard]]", "ウ")),
     ("ほかの選択肢と比べる", ["ア：苦労するのは道具が「なかったら」← 逆", "イ：now happy（今はうれしい）← 今でも緊張は×", "エ：more and more（ふえている）← 減っては×"], oxtable([("ア", "道具で苦労している", "×", "without（なかったら）苦労"), ("イ", "今でも緊張している", "×", "I am happy now"), ("ウ", "中学生の頃は黒板の授業", "○", "[[we only had a blackboard]]"), ("エ", "教科担任制の学校が減った", "×", "more and more schools")]))],
 terms=["more and more ～ ますます多くの～", "nervous（ナーヴァス）緊張して"],
 miss=["× 「緊張」が本文にあるのでイ → ○ at first（最初は）と now（今は）を区別する"],
 prac=dict(q=PTXT + "問 本文の内容と合うものを選びなさい。<br>ア 画面で読むと目がつかれないと言う人がいる。<br>イ 筆者は子どものころ、毎週図書館で本を借りていた。<br>ウ ある生徒は今でも読書がきらいだ。<br>エ その学校では夕方に10分間読書をする。",
  hint="子どものころ → When I was a child の文を見る。", a="イ",
  ss=[("本文と照らす", ["イ：When I was a child, I went to the library every week ← 合う", "ア makes their eyes tired（つかれる）← 逆", "ウ now I enjoy it ← 今は好き", "エ every morning（毎朝）← 夕方は×"],
       oxtable([("ア", "目がつかれない", "×", "makes their eyes tired"), ("イ", "毎週図書館で借りていた", "○", "[[went to the library every week]]"), ("ウ", "今でも読書がきらい", "×", "now I enjoy it"), ("エ", "夕方に10分", "×", "every morning")]))]))

q3 = dict(no="問3", pt="6点", ttl="自分の考えを3文以上で書く（条件英作文）",
 ask="教室で先生や友達と学ぶのと、家で動画を見て学ぶのと、どちらが好きか。1文目は I like studying に続けて書き、2文目以降で理由を2文以上書く。",
 prob=("問3 下線部（Which do you like better, studying in a classroom with teachers and friends or studying by watching videos at home?）について、あなたは英語の授業でスピーチを行います。〔条件〕に従い、空欄 A に3文以上の英文を書いて、スピーチ原稿を完成させなさい。<br>"
       "<div class='en'>Hi, everyone. Today, I'm going to tell you my favorite way to study.<br>[ A ]<br>Thank you.</div>"
       "〔条件〕① 1文目は、教室で先生や友達と学ぶことと、家で動画を見て学ぶことの、どちらが好きか、I like studying に続けて、解答欄の①に書きなさい。<br>② 2文目以降は、その理由が伝わるように、2文以上で解答欄の②に書きなさい。"),
 ans="I like studying in a classroom with teachers and friends. I can ask my teachers questions when I don't understand something. Also, I can learn different ideas from my friends.",
 kata=K("1文目で立場を決める（教室 か 家で動画 か）", "理由を2つ、日本語でメモする", "I can ～ ／ Also, ～ の型で、知っている単語だけで英語にする"),
 first="聞かれているのは「どちらが好きか＋理由」。まず書きやすい方の立場を決める。→ 理由を2つ英語で書ける方を選べば、まちがいが減るから。",
 ss=[("立場を決める", ["① 教室で先生や友達と → I like studying in a classroom with teachers and friends.", "② 家で動画 → I like studying by watching videos at home."], chunks([("I like studying", "学ぶのが好き", 1), ("in a classroom with teachers and friends", "教室で先生や友達と", 4)])),
     ("理由1・理由2を日本語でメモ", ["理由1：わからないとき先生に質問できる", "理由2：友達からちがう考えを学べる"], table(["", "日本語メモ", "使う型"], [["理由1", "わからないとき先生に質問できる", "I can ～ when …"], ["理由2", "友達からちがう考えを学べる", "Also, I can ～"]])),
     ("英語にする（型を色分け）", ["{{I can}} ask my teachers questions {{when}} I don't understand something.", "{{Also, I can}} learn different ideas from my friends."], chunks([("I can ～", "～できる", 4), ("when …", "…のとき", 2), ("Also, ～", "また、～", 3)]))],
 terms=["ask 人 questions 人に質問する", "different ideas ちがう考え"],
 miss=["× I like study → ○ like のあとは studying（ing 形）", "× 理由が1文だけ → ○ 2文目以降で2文以上"],
 touan=("この形で書けば6点", "① I like studying <span class='fill'>in a classroom with teachers and friends.</span><br>② <span class='fill'>I can ask my teachers questions when I don't understand something. Also, I can learn different ideas from my friends.</span><br>"
        "<span class='wc'>文の数：①1文＋②2文＝3文（条件OK）</span><br>"
        "<span class='wc'>家で動画の例：I like studying by watching videos at home. I can watch the videos again and again. Also, I can study at my own speed.</span>"),
 prac=dict(q=(PTXT + "問 下線部（Which do you like better, reading paper books or reading e-books?）について、あなたはスピーチをします。〔条件〕に従い、3文以上の英文を書きなさい。<br>"
              "〔条件〕① 1文目は、紙の本と電子書籍のどちらで読むのが好きか、I like reading に続けて書く。② 2文目以降は、その理由が伝わるように2文以上で書く。"),
  hint="立場 → 理由2つを日本語でメモ → I can ～／Also, ～ の型で英語に。", a="I like reading paper books. I can write notes in them. Also, my eyes don't get tired.",
  ss=[("立場を決めて理由をメモ", ["紙の本：書きこめる／目がつかれない", "電子書籍：たくさん持ち運べる／どこでも買える"], table(["立場", "理由1", "理由2"], [["{{紙の本}}", "書きこみができる", "目がつかれない"], ["電子書籍", "たくさん持ち運べる", "すぐに買える"]])),
      ("英語にする", ["I like reading paper books.", "{{I can}} write notes in them. {{Also,}} my eyes don't get tired."], chunks([("I like reading paper books.", "立場", 1), ("I can write notes in them.", "理由1", 4), ("Also, my eyes don't get tired.", "理由2", 3)]))],
  touan=("この形で書けば満点", "I like reading paper books. I can write notes in them. Also, my eyes don't get tired.<br>"
         "<span class='wc'>電子書籍の例：I like reading e-books. I can carry many books in my phone. Also, I can buy new books quickly.</span>")))

D5 = dict(n=5, title="Ms. King のスピーチ", pt="12点", intro=intro5, passage=passage5, qs=[q1, q2, q3])
