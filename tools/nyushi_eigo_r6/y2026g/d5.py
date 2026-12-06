# -*- coding: utf-8 -*-
from core import *

ASK5 = asklist([
    (1, "New teaching tools … are（　）の（　）に入る1語を本文からぬき出す", "道具（tools）を説明している形容詞"),
    (2, "本文と合う文を1つ選ぶ（日本語の選択肢）", "「今」と「昔」、「ふえた」か「減った」か"),
    (3, "教室で学ぶ／家で動画で学ぶ、どちらが好きかを3文以上で書く", "決まった型に入れる"),
])

W5 = words([
    ("useful", "ユースフル", "役に立つ"), ("tool", "トゥール", "道具"), ("blackboard", "ブラックボード", "黒板"),
    ("easier to understand", "イーズィア", "よりわかりやすい"), ("imagination", "イマジネイション", "想像力"), ("subject", "サブジェクト", "教科"),
    ("nervous", "ナーヴァス", "緊張して"), ("at first", "アット ファースト", "最初は"), ("more and more ～", "モア アンド モア", "ますます多くの～"),
    ("article", "アーティクル", "記事"), ("video", "ヴィディオウ", "動画"), ("Which do you like better, A or B?", "", "AとBどちらが好き？"),
])

P5 = passage("本文（ALT の Ms. King のスピーチ）",
 para("第1段落：教室の道具は変わった") +
 sl("Japanese schools have changed a lot / over the years.", "日本の学校は大きく変わりました / 長年にわたって。") +
 sl("I found a website / that shows many new teaching tools.", "ウェブサイトを見つけました / 新しい教える道具をたくさん紹介する。") +
 sl("Today, / there are small projectors and big screens / in classrooms.", "今日、 / 小さなプロジェクターと大きなスクリーンがあります / 教室に。") +
 sl("They help to make lessons / easier to understand.", "それらは授業を～にするのに役立ちます / よりわかりやすく。") +
 sl("More than twenty years ago, / [[2:when I was a junior high school student,]] / [[2:we only had a blackboard]] / with the teacher's writing and a few pictures.",
    "20年以上前、 / 私が中学生だったとき、 / 黒板しかありませんでした / 先生の文字と少しの絵がある。") +
 sl("Without all the [[1:useful]] tools / we have now, / you would have trouble / in understanding the lesson / in the past.",
    "全部の役に立つ道具がなかったら / 今ある、 / 苦労したでしょう / 授業を理解するのに / 昔は。") +
 sl("However, / some reports say / that because of so many pictures and videos, / students are not using their imagination.",
    "しかし、 / ～と言う報告もあります / たくさんの絵や動画のせいで / 生徒が想像力を使っていないと。") +
 para("第2段落：小学校の教科担任制") +
 sl("I read an article / about a new system / of elementary schools in Japan.", "記事を読みました / 新しい制度について / 日本の小学校の。") +
 sl("In the past, / one teacher usually taught all subjects.", "昔は、 / ふつう1人の先生が全教科を教えていました。") +
 sl("Today, however, / [[2:more and more schools are adopting]] a subject teacher system / in some subjects, / such as science or English.",
    "しかし今日、 / 教科担任制を採用する学校がますますふえています / いくつかの教科で、 / 理科や英語のような。") +
 sl("In the article, / a student said, / \"I was nervous at first / about having a different teacher / in some subjects.",
    "記事の中で、 / ある生徒が言いました、 / 「最初は緊張していました / ちがう先生に習うことに / いくつかの教科で。") +
 sl("[[2:But I am happy now]] / because I can learn / from many teachers.\"", "でも今はうれしいです / 学べるので / たくさんの先生から。」") +
 para("第3段落：Ms. King からの質問") +
 sl("What do you think / about the use of computers, / such as tablets?", "どう思いますか / コンピュータを使うことについて、 / タブレットのような。") +
 sl("You can watch videos / to study / on your computer at home.", "動画を見ることができます / 勉強するために / 家でコンピュータで。") +
 sl("Now, / I'm going to ask you one question.", "では、 / 1つ質問をします。") +
 sl("[[3:Which do you like better,]] / [[3:studying in a classroom with teachers and friends]] / [[3:or studying by watching videos at home?]]",
    "どちらが好きですか、 / 先生や友達と教室で学ぶことと / 家で動画を見て学ぶことでは？") +
 '<div class="note2">〔注〕over the years 長年にわたって／projector プロジェクター／screen スクリーン／without ～ ～がなかったら／have trouble in ～ ～に苦労する／imagination 想像力／article 記事／system 制度／adopt a subject teacher system 教科担任制を採用する／tablet タブレット型のコンピュータ</div>')

q1 = qcard(5, "問1", "3点", "本文から1語をぬき出す",
 prob("本文の内容に合うように、次の英文の（　）にあてはまる最も適切な1語を、本文中から抜き出して書きなさい。<br><span class='en'>New teaching tools, such as projectors and screens, are（　　）when students study at school.</span>") +
 askline("新しい道具（プロジェクターなど）は、学校で学ぶとき「<b>どんな</b>」ものか → 1語（形容詞）。") +
 link(1, [("New teaching tools … are（　）", "新しい道具は（どんな）？", "all the useful tools we have now", "今ある、役に立つ道具すべて")]) +
 bub("are（　）のあとは「どんな」を表す語（形容詞）。本文で tools（道具）のすぐ前にある形容詞をさがすと、<b>useful</b>（役に立つ）。意味も「授業がわかりやすくなる」で合う。") +
 grp(ans("useful"), touan("この形で書けば3点", "New teaching tools, such as projectors and screens, are（ <span class='fill'>useful</span> ）when students study at school.")) +
 ox([("new", "新しい", "×", "ない", "文の最初（New teaching tools）にもうある"), ("useful", "役に立つ", "○", "○", "all the useful tools"),
     ("easier", "より簡単な", "×", "話", "lessons（授業）を説明する語。道具ではない")], head=("", "候補の語", "", "理由")) +
 miss("「ぬき出し」なので、本文にある形のまま書く（useful。usefull などのつづりミスに注意）。"))

q2 = qcard(5, "問2", "3点", "本文の内容と合う文を選ぶ（日本語の選択肢）",
 prob("本文の内容と合うものを、ア～エから一つ選びなさい。<br>ア プロジェクターやスクリーンによって、生徒は授業を理解することに苦労している。<br>イ 教科によって先生が変わるので、ある小学生は今でも緊張している。<br>ウ Ms. King が中学生の頃、授業は黒板を使って行われていた。<br>エ 教科担任制を採用する学校は、減ってきている。") +
 askline("ア〜エのうち、本文に根拠がある文はどれか。「今／昔」「ふえた／減った」までくらべる。") +
 link(2, [("Ms. King が中学生の頃", "", "when I was a junior high school student", "私が中学生だったとき"),
          ("黒板を使って授業", "", "we only had a blackboard", "黒板しかなかった")]) +
 bub("日本語の選択肢は、<b>キーワードを英語にして</b>本文をさがす（中学生の頃 → junior high school student）。ほかの選択肢は、本文と「逆」か「時がちがう」。") +
 ans("ウ") +
 ox([("ア", "道具のせいで、生徒は授業の理解に苦労している", "×", "逆", "Without（道具が<b>なかったら</b>）苦労した"),
     ("イ", "ある小学生は<b>今でも</b>緊張している", "×", "時", "nervous <b>at first</b>（最初は）→ happy <b>now</b>（今は）"),
     ("ウ", "Ms. King が中学生の頃、授業は黒板で", "○", "○", "when I was a junior high school student, we only had a blackboard"),
     ("エ", "教科担任制の学校は<b>減って</b>きている", "×", "逆", "<b>more and more</b> schools（ますますふえている）")]) +
 miss("「緊張」という言葉が本文にあってもイにしない。at first（最初は）と now（今は）を区別する。"))

q3 = qcard(5, "問3", "6点", "自分の考えを3文以上で書く",
 prob("下線部（Which do you like better, …?）について、あなたは英語の授業でスピーチを行います。〔条件〕に従い、空欄 A に3文以上の英文を書きなさい。<br>"
      "〔条件〕① 1文目は、教室で先生や友達と学ぶことと、家で動画を見て学ぶことの、どちらが好きか、<b>I like studying</b> に続けて書く。<br>② 2文目以降は、その理由が伝わるように、<b>2文以上</b>で書く。") +
 askline("①どちらが好きか（1文）　②その理由（2文以上）。合わせて3文以上。") +
 kata(["① I like studying ___in a classroom with teachers and friends___ .", "　（または）I like studying ___by watching videos at home___ .",
       "② ___I can＋動詞___ ～.　 ___Also, I can＋動詞___ ～."],
      [("I can ask my teachers questions.", "先生に質問できます。〔教室〕"),
       ("Also, I can learn different ideas from my friends.", "また、友達からちがう考えを学べます。〔教室〕"),
       ("I can watch the videos again and again.", "動画を何度も見られます。〔家〕"),
       ("Also, I can study at my own speed.", "また、自分のペースで勉強できます。〔家〕")],
      note="立場は「理由を英語で2つ書ける方」を選ぶ。本文の言葉（in a classroom with teachers and friends／by watching videos at home）をそのまま使うとまちがえない。") +
 touan("答え　この形で書けば6点", "① I like studying <span class='fill'>in a classroom with teachers and friends.</span><br>"
       "② <span class='fill'>I can ask my teachers questions when I don't understand something. Also, I can learn different ideas from my friends.</span><br>"
       "<span class='wc'>文の数：①1文＋②2文＝3文。家で動画の例：I like studying by watching videos at home. I can watch the videos again and again. Also, I can study at my own speed.</span>") +
 gen([("I like study in …", "I like studying in …", "like のあとは ing 形（条件の I like studying に続ける）"),
      ("理由が1文だけ", "2文以上", "Also, ～ で2つ目を足す"),
      ("I can asked …", "I can ask …", "can のあとは動詞の元の形"),
      ("friend（1人）", "friends", "友達（複数）は s をつける")]))

D5 = dict(n=5, title="Ms. King のスピーチ", pt="12点", head=ASK5 + W5 + P5, qs=[q1, q2, q3])
