# -*- coding: utf-8 -*-
from core import *

ASK5 = asklist([
    (1, "Though he was in a（　）situation, … の1語を本文からぬき出す", "「ふつうの人には乗りこえるのが～だろう」の文"),
    (2, "本文と合う文を1つ選ぶ（日本語の選択肢）", "けがの前か後か（順番）"),
    (3, "本と映画のどちらで物語を楽しむのが好きか、3文以上で書く", "決まった型に入れる"),
])

W5 = words([
    ("hobby", "ハビィ", "趣味"), ("based on ～", "ベイスト オン", "～をもとにした"), ("professional", "プロフェッショナル", "プロの"),
    ("championship", "チャンピオンシップ", "選手権"), ("medal", "メドル", "メダル"), ("break one's leg", "ブレイク", "足の骨を折る"),
    ("disappointed", "ディサポインティッド", "がっかりした"), ("give up", "ギヴ アップ", "あきらめる"), ("coach", "コウチ", "コーチ"),
    ("ordinary", "オーディナリィ", "ふつうの"), ("overcome", "オウヴァカム", "乗りこえる"), ("original", "オリヂナル", "もとの"),
])

P5 = passage("本文（ALT の Mr. Jones のスピーチ）",
 para("第1段落：映画で知った人生") +
 sl("Hi, everyone. / I am going to talk about my hobby. / I like to watch movies.", "みなさん、こんにちは。 / 私の趣味について話します。 / 私は映画を見るのが好きです。") +
 sl("When I watch a movie, / I can relax and enjoy the story.", "映画を見ると、 / くつろいで物語を楽しめます。") +
 sl("Last week, / I watched a movie / based on a man's life.", "先週、 / 映画を見ました / ある男性の人生をもとにした。") +
 sl("It was about the professional basketball player, / Michael Carter.", "それはプロのバスケットボール選手についての映画でした、 / マイケル・カーターという。") +
 sl("[[2:His team won championships three times.]] / [[2:He also joined the Olympics on a national team / and {{got a gold medal}}.]]", "彼のチームは選手権で3回優勝しました。 / 彼はまた代表チームでオリンピックに出て / 金メダルをとりました。") +
 sl("His life seemed to be going well, / [[2:until one day everything changed.]]", "彼の人生はうまくいっているようでした、 / ある日すべてが変わるまでは。") +
 sl("[[2:During a game, / he broke his leg.]]", "試合中に、 / 彼は足の骨を折りました。") +
 sl("A doctor said to him, / \"You should stop playing basketball / because your leg can't handle it.\"", "医者は彼に言いました、 / 「バスケットボールをやめたほうがいい / 足がたえられないから」。") +
 sl("He was so disappointed / because he could not continue playing basketball.", "彼はとてもがっかりしました / バスケを続けられなくなったので。") +
 sl("[[1:But he never gave up his work / related to basketball.]]", "でも彼は仕事を決してあきらめませんでした / バスケに関わる。") +
 sl("A few years later, / he became a coach / and made his team stronger.", "数年後、 / 彼はコーチになり、 / チームを強くしました。") +
 sl("[[1:I thought / that it would be {{difficult}} for an ordinary person / to overcome this situation,]] / but Carter did.", "私は思いました / ふつうの人には難しいだろうと / この状況を乗りこえるのは、 / でもカーターは乗りこえました。") +
 para("第2段落：本と映画、どっちが好き？") +
 sl("I learned about this story through the movie, / but there is an original book / which this movie is based on.", "この話は映画で知りましたが、 / もとの本があります / この映画のもとになった。") +
 sl("I finished reading the book yesterday / and enjoyed it, too.", "きのうその本を読み終えて、 / それも楽しみました。") +
 sl("Now, I have a question for you. / [[3:If you want to enjoy a story, / which do you like better, / reading the book or watching the movie?]]", "では、質問です。 / 物語を楽しみたいとき、 / どちらが好きですか、 / 本を読むことと映画を見ることでは。") +
 '<div class="note2">〔注〕based on ～ ～をもとにしている／championship 選手権／medal メダル／seem to ～ ～にみえる／handle ～ ～に対応する／disappointed がっかりした／relate to ～ ～と関連がある／coach コーチ／ordinary 一般の／overcome ～ ～に打ち勝つ</div>')

q1 = qcard(5, "問1", "3点", "（　）に入る1語を本文からぬき出す",
 prob("本文の内容に合うように、次の英文の（　）にあてはまる最も適切な1語を、本文中から抜き出して書きなさい。<br><span class='en'>Though he was in a（　）situation, Michael Carter did not give up his work related to basketball.</span>") +
 askline("「<b>（　）な状況</b>にあったけれど、カーターはバスケに関わる仕事をあきらめなかった」") +
 link(1, [("did not give up his work related to basketball", "バスケに関わる仕事をあきらめなかった", "he never gave up his work related to basketball", "仕事を決してあきらめなかった", "＝"),
          ("a（　）situation", "（　）な状況", "it would be difficult … to overcome this situation", "この状況を乗りこえるのは難しい", "＝")]) +
 bub("situation（状況）をどう言っているかをさがす → 「乗りこえるのが<b>難しい</b>」状況 → <b>difficult</b>。a のあとなので形容詞1語。") +
 grp(ans("difficult"), touan("この形で書けば3点", "Though he was in a（ <span class='fill'>difficult</span> ）situation, …")) +
 miss("× disappointed（がっかりしたのは<b>人の気持ち</b>。situation には合わない）　× ordinary（ふつうの人の ordinary）"))

q2 = qcard(5, "問2", "3点", "本文と合う文を1つ選ぶ",
 prob("本文の内容と合うものを、次のア～エの中から一つ選びなさい。<br>ア Carter は、けがから復帰した後、選手として優勝した。<br>イ Carter は、けがをした後、選手としてオリンピックに出場した。<br>ウ Carter は、けがをする前に、選手としてオリンピックで金メダルを獲得した。<br>エ Carter は、けがをしたが、選手としての競技生活を引退しなかった。") +
 askline("できごとの<b>順番</b>（けがの前か後か）を本文で確かめる。") +
 steps([("けがの<b>前</b>：選手権で3回優勝、オリンピックで<b>金メダル</b>。", ""),
        ("ある日、試合中に<b>足の骨を折った</b>（けが）。", ""),
        ("けがの<b>後</b>：選手はやめた（could not continue）→ 数年後に<b>コーチ</b>になった。", "")], cap="順番を整理する") +
 link(2, [("けがをする前に、オリンピックで金メダル", "選択肢ウ", "got a gold medal … until one day everything changed. During a game, he broke his leg.", "金メダル → ある日すべてが変わった → 足を骨折", "＝", "選択肢ウ", "本文")]) +
 ans("ウ") +
 ox([("ア", "けがから復帰して選手として優勝", "×", "時", "優勝はけがの前。けがの後は選手を続けられなかった"),
     ("イ", "けがの後にオリンピック出場", "×", "時", "オリンピックはけがの前"),
     ("ウ", "けがの前に金メダル", "○", "○", "got a gold medal → until one day … broke his leg"),
     ("エ", "選手として引退しなかった", "×", "逆", "could not continue playing basketball")]) +
 miss("エの「あきらめなかった」は<b>バスケに関わる仕事</b>（コーチ）のこと。選手としてはやめている。"))

q3 = qcard(5, "問3", "6点", "本と映画のどちらが好きか、3文以上で書く",
 prob("下線部について、あなたは本と映画のどちらで物語を楽しむのが好きかについて英語の授業でスピーチをします。〔条件〕に従い、A に3文以上の英文を書いて、スピーチ原稿を完成させなさい。<br>"
      "〔条件〕① 1文目は、あなたは本と映画のどちらで物語を楽しむのが好きか、<b>I like</b> に続けて書く。　② 2文目以降は、その理由が伝わるように、<b>2文以上</b>で書く。") +
 askline("① どちらが好きか（I like ～ better.）　② 理由を2文以上（理由＋くわしく）。") +
 kata(["① I like ___reading books／watching movies___ better.",
       "② ___理由（Because ～ ／ I can ～）___ .",
       "③ ___くわしく・例（For example, ～ ／ So, ～）___ ."],
      [("I like reading books better.", "本を読むほうが好きです。"),
       ("I can imagine the scenes and the characters freely.", "場面や人物を自由に想像できます。"),
       ("Also, I can read a book anywhere, for example, on the train.", "それに、本はどこでも読めます、たとえば電車の中でも。"),
       ("I like watching movies better.", "映画を見るほうが好きです。"),
       ("Movies have beautiful pictures and music.", "映画には美しい映像と音楽があります。"),
       ("So, I can understand the story easily in a short time.", "だから、短い時間で物語がかんたんにわかります。")],
      note="本文の which do you like better, reading the book or watching the movie? の言葉をそのまま使うと、1文目が正しく書ける。") +
 touan("答え　この形で書けば6点", "① I like <span class='fill'>reading books better</span>.<br>"
       "② <span class='fill'>I can imagine the scenes and the characters freely. Also, I can read a book anywhere, for example, on the train.</span>") +
 gen([("I like read books.", "reading books", "like のあとの動詞は ～ing か to ～"),
      ("I like books better than movies.（だけ）", "理由を2文以上", "1文目のあと、理由の文が2文以上必要"),
      ("Because I can imagine.（だけ）", "Because ～ は前の文につなげる・何をか書く", "Because だけの文は1文と数えにくい。I can ～. で書く"),
      ("理由が1つの文で終わる", "理由＋くわしく", "2文目・3文目で理由をくわしく")]))

D5 = dict(n=5, title="ALT のスピーチ（本と映画）", pt="12点", head=ASK5 + W5 + P5, qs=[q1, q2, q3])
