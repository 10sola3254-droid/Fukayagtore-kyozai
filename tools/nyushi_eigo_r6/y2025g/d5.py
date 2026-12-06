# -*- coding: utf-8 -*-
from core import *

ASK5 = asklist([
    (1, "If you don't stop trying, the situation may be（　）someday. の1語を本文からぬき出す", "「石の上にも三年」の意味の文"),
    (2, "本文と合う文を1つ選ぶ（日本語の選択肢）", "場所（図書館・自宅）、同じ意味か反対の意味か"),
    (3, "図書館に漫画本はあるべきか、3文以上で書く", "決まった型に入れる"),
])

W5 = words([
    ("library", "ライブレリィ", "図書館"), ("comic book", "カミック ブック", "漫画本"), ("look for ～", "ルック フォー", "～をさがす"),
    ("proverb", "プラヴァーブ", "ことわざ"), ("humor", "ヒューマァ", "ユーモア"), ("situation", "スィチュエイション", "状況"),
    ("worse", "ワース", "より悪い"), ("meaning", "ミーニング", "意味"), ("give up", "ギヴ アップ", "あきらめる"),
    ("in the end", "イン ズィ エンド", "最後には"), ("opposite", "アパズィット", "反対の"), ("take action", "アクション", "行動する"),
    ("succeed", "サクスィード", "成功する"), ("careful", "ケアフル", "注意深い"), ("instead", "インステッド", "その代わりに"),
])

P5 = passage("本文（ALT の Mr. McDonald のスピーチ）",
 para("第1段落：図書館で見つけた本") +
 sl("What did you do last weekend? / I went to the library near my house / last Saturday.", "先週末は何をしましたか。 / 私は家の近くの図書館に行きました / 先週の土曜日に。") +
 sl("I went there to read comic books. / But there were no comic books / in that library.", "漫画本を読みに行きました。 / でも漫画本はありませんでした / その図書館には。") +
 sl("So, I looked for other books to read. / Then, I found some interesting books there.", "だから、ほかに読む本をさがしました。 / すると、おもしろい本を見つけました。") +
 sl("They were about proverbs / around the world.", "それらはことわざについての本でした / 世界中の。") +
 sl("Each proverb taught me something important / about life / with a lot of humor.", "どのことわざも大切なことを教えてくれました / 人生について / ユーモアたっぷりに。") +
 sl("For example, / in Italy, / there is a proverb, / \"Quenching one's thirst with salted ham.\" / This means making a situation worse.", "たとえば、 / イタリアには、 / ことわざがあります、 / 「塩漬けのハムでのどのかわきをいやす」。 / これは状況をもっと悪くするという意味です。") +
 para("第2段落：お気に入りのことわざ") +
 sl("[[2:Some of the books I read]] / [[2:were about the proverbs used in Japan.]]", "読んだ本のいくつかは / 日本で使われていることわざについてでした。") +
 sl("My favorite one is / \"Three years on a stone.\" / Do you know its meaning?", "私のお気に入りは / 「石の上にも三年」です。 / 意味を知っていますか。") +
 sl("It means / [[1:that if you keep trying and never give up,]] / [[1:things will be {{better}} in the end,]] / just as sitting on a cold stone for three years / will make the cold stone warm.", "それは～という意味です / がんばり続けて決してあきらめなければ、 / 最後には物事はよくなる、 / ちょうど冷たい石の上に3年すわると / 冷たい石が温かくなるように。") +
 para("第3段落：反対の意味のことわざ") +
 sl("Now, / here are two proverbs / [[2:with opposite meanings.]]", "では、 / 2つのことわざをしょうかいします / 反対の意味の。") +
 sl("The first one is / \"If you do not enter the tiger's cave, / you will not catch its cub.\"", "1つ目は / 「虎穴に入らずんば / 虎子を得ず」です。") +
 sl("This means / that you need to take action to succeed / even when you feel / that it is not safe.", "これは～という意味です / 成功するには行動する必要がある / 感じるときでも / 安全ではないと。") +
 sl("The other one is / \"Knocking on a stone bridge before you cross it.\"", "もう1つは / 「石橋をたたいて渡る」です。") +
 sl("I think / it means / that it is important to be very careful / when you try to do something.", "思います / それは～という意味だと / とても注意深くすることが大切だ / 何かをしようとするときに。") +
 para("第4段落：漫画本は図書館に必要？") +
 sl("[[2:The library near my house does not have comic books,]] / so I read these other books instead.", "家の近くの図書館には漫画本がないので、 / 代わりにこれらの本を読みました。") +
 sl("They were interesting, / but I still think / reading comic books is fun.", "おもしろかったです、 / でもやはり思います / 漫画本を読むのは楽しいと。") +
 sl("What do you think? / I know / some libraries have comic books. / [[3:Should a library have comic books?]]", "あなたはどう思いますか。 / 知っています / 漫画本がある図書館もあると。 / 図書館は漫画本を置くべきでしょうか。") +
 '<div class="note2">〔注〕proverb ことわざ／humor ユーモア／quenching one\'s thirst with salted ham 塩漬けのハムでのどの渇きをいやす／give up あきらめる／just as ～ ちょうど～するように／opposite 反対の／cave ほら穴／cub （トラなどの）子／succeed 成功する／knock on ～ ～を叩く</div>')

q1 = qcard(5, "問1", "3点", "（　）に入る1語を本文からぬき出す",
 prob("本文の内容に合うように、次の英文の（　）にあてはまる最も適切な1語を、本文中から抜き出して書きなさい。<br><span class='en'>If you don't stop trying, the situation may be（　）someday.</span>") +
 askline("「がんばるのをやめなければ、いつか状況は<b>（　）</b>になるかもしれない」") +
 link(1, [("If you don't stop trying", "がんばるのをやめなければ", "if you keep trying and never give up", "がんばり続けて決してあきらめなければ", "＝"),
          ("the situation may be（　）someday", "いつか状況は（　）に", "things will be better in the end", "最後には物事はよくなる", "＝")]) +
 bub("問題の文は「石の上にも三年」の意味の文の<b>言いかえ</b>。don't stop ＝ keep、situation ＝ things、someday ＝ in the end。be のあとの語をぬき出す → <b>better</b>。") +
 grp(ans("better"), touan("この形で書けば3点", "If you don't stop trying, the situation may be（ <span class='fill'>better</span> ）someday.")) +
 miss("× warm（温かくなるのは石。たとえの部分）　× worse（イタリアのことわざの意味）"))

q2 = qcard(5, "問2", "3点", "本文と合う文を1つ選ぶ",
 prob("本文の内容と合うものを、次のア～エの中から一つ選びなさい。<br>ア ことわざについての本は、Mr. McDonald の自宅にあった。<br>イ Mr. McDonald は、日本で使われていることわざについての本を読んだ。<br>ウ Mr. McDonald は、日本では、二つのことわざが同じ意味で使われていることを知った。<br>エ Mr. McDonald は、図書館で日本の漫画本を読むことを楽しんだ。") +
 askline("日本語の選択肢のキーワードを英語にして、本文をさがす。") +
 link(2, [("日本で使われていることわざについての本を読んだ", "選択肢イ", "Some of the books I read were about the proverbs used in Japan.", "読んだ本のいくつかは日本で使われていることわざについてだった", "＝", "選択肢イ", "本文")]) +
 bub("used in Japan ＝「日本で使われている」。ほかの選択肢は、<b>場所</b>（自宅／図書館）や<b>意味</b>（同じ／反対）が本文とちがう。") +
 ans("イ") +
 ox([("ア", "ことわざの本は自宅にあった", "×", "ない", "本は図書館で見つけた（I found some interesting books there）"),
     ("イ", "日本で使われていることわざの本を読んだ", "○", "○", "the proverbs used in Japan"),
     ("ウ", "2つのことわざが同じ意味", "×", "逆", "two proverbs with opposite meanings（反対の意味）"),
     ("エ", "図書館で漫画本を読んで楽しんだ", "×", "逆", "there were no comic books in that library")]) +
 miss("ウ：opposite は「<b>反対の</b>」。same（同じ）ではない。"))

q3 = qcard(5, "問3", "6点", "自分の意見を3文以上で書く",
 prob("下線部（Should a library have comic books?）のテーマについて、あなたは英語の授業でディベートを行います。〔条件〕に従い、空欄 A に3文以上の英文を書いて、意見の原稿を完成させなさい。<br>"
      "〔条件〕① 1文目は、図書館に漫画本はあるべきかあるべきではないか、<b>A library should</b> に続けて、解答欄の①に書きなさい。<br>② 2文目以降は、その理由が伝わるように、<b>2文以上</b>で解答欄の②に書きなさい。") +
 askline("①漫画本を置くべきか（1文）　②その理由（2文以上）。合わせて3文以上。") +
 kata(["① A library should ___have comic books / not have comic books___ .",
       "② ___理由1___ .　 ___Also, 理由2___ ."],
      [("Comic books are easy to read.", "漫画本は読みやすいです。〔あるべき〕"),
       ("Also, comic books can be the first step for reading books.", "また、漫画本は本を読む最初の一歩になります。〔あるべき〕"),
       ("Students can read comic books at home.", "生徒は漫画本を家で読めます。〔あるべきでない〕"),
       ("Also, a library should have more books for studying.", "また、図書館は勉強の本をもっと置くべきです。〔あるべきでない〕")],
      note="立場は「理由を英語で2つ書ける方」を選ぶ（本当の意見でなくてよい）。should のあとは動詞の元の形。") +
 touan("答え　この形で書けば6点", "① A library should <span class='fill'>have comic books.</span><br>"
       "② <span class='fill'>The pictures in comic books make stories easy to understand. Also, comic books can be the first step for reading books.</span><br>"
       "<span class='wc'>文の数：①1文＋②2文＝3文。あるべきでない例：A library should not have comic books. Students can read comic books at home. Also, a library should have more books for studying.</span>") +
 gen([("I think a library should …", "A library should …", "条件どおり A library should で始める"),
      ("理由が1文だけ", "2文以上", "Also, ～ で2つ目を足す"),
      ("A library should has …", "A library should have …", "should のあとは元の形"),
      ("comic book（s がない）", "comic books", "漫画本（複数）は s をつける")]))

D5 = dict(n=5, title="Mr. McDonald のスピーチ", pt="12点", head=ASK5 + W5 + P5, qs=[q1, q2, q3])
