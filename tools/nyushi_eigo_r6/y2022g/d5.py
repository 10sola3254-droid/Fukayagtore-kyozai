# -*- coding: utf-8 -*-
from core import *

ASK5 = asklist([
    (1, "it became their（　）movie. に入る1語を本文からぬき出す", "She said that the old movie was her favorite."),
    (2, "本文と合う文を1つ選ぶ（日本語の選択肢）", "何回見たか、だれが何をしたか"),
    (3, "将来の夢を3文以上で書く（My dream ～）", "決まった型に入れる"),
])

W5 = words([
    ("movie", "ムーヴィ", "映画"), ("favorite", "フェイヴァリット", "お気に入りの"), ("science fiction movie", "サイエンス フィクション", "SF映画"),
    ("scientist", "サイエンティスト", "科学者"), ("time machine", "タイム マシーン", "タイムマシン"), ("future", "フューチャァ", "未来・将来"),
    ("happen", "ハプン", "起こる"), ("record", "リコード", "録画する"), ("as much as ～", "アズ マッチ アズ", "～と同じくらい"),
    ("since then", "スィンス ゼン", "それ以来"), ("as for ～", "アズ フォー", "～について言えば"), ("come true", "カム トゥルー", "かなう"),
])

P5 = passage("本文（Danny からのメール）",
 sl("Hi, how are you doing?", "やあ、元気？") +
 sl("Last month, / I watched an old movie on TV / with my mother.", "先月、 / テレビで古い映画を見たんだ / 母といっしょに。") +
 sl("[[1:She said / that the old movie was her {{favorite}}.]]", "母は言ったよ / その古い映画がお気に入りだって。") +
 sl("She watched it many times / when she was young.", "母はそれを何度も見たんだ / 若いころに。") +
 sl("It was a science fiction movie, / and in the movie, / a scientist makes many things, / like a time machine.", "それは SF 映画で、 / 映画の中では、 / 科学者がいろいろなものを作るんだ、 / タイムマシンのような。") +
 sl("With a time machine, / you can go to the future / and see what happens.", "タイムマシンがあれば、 / 未来に行って / 何が起こるか見られる。") +
 sl("I really loved the movie.", "ぼくはその映画が本当に気に入ったよ。") +
 sl("That night, / my little brother went to bed early, / so my mother recorded the movie for him.", "その夜、 / 弟は早く寝てしまったので、 / 母は弟のために映画を録画したんだ。") +
 sl("The next day, / she showed him the movie, too.", "次の日、 / 母は弟にもその映画を見せたよ。") +
 sl("After he finished watching the movie, / he said, / \"I want to go to the future, too!\"", "映画を見終わると、 / 弟は言ったんだ、 / 「ぼくも未来に行きたい！」って。") +
 sl("[[1:My brother and I like the movie / as much as our mother likes it.]]", "弟とぼくはその映画が好きなんだ / 母と同じくらい。") +
 sl("[[2:We have watched it {{many times}} / since then.]]", "ぼくたちは何度も見ているよ / それ以来。") +
 sl("If I traveled to the future, / I could see what my life is like.", "もし未来に行けたら、 / 自分の人生がどんなか見られるのに。") +
 sl("As for my future, / I'd like to be a doctor. / I hope my dream will come true.", "ぼくの将来について言えば、 / 医者になりたいんだ。 / 夢がかなうといいな。") +
 sl("How about you? / [[3:What is your dream for the future?]]", "きみはどう？ / きみの将来の夢は何？") +
 '<div class="note2">〔注〕science fiction movie SF映画／as for ～ ～について言えば</div>')

q1 = qcard(5, "問1", "3点", "（　）に入る1語を本文からぬき出す",
 prob("本文の内容に合うように、次の英文の（　）にあてはまる最も適切な1語を、本文中から抜き出して書きなさい。<br><span class='en'>After Danny and his brother watched the old movie, it became their（　　）movie.</span>") +
 askline("「映画を見たあと、それは2人の<b>（　）な</b>映画になった」。movie の前に入る1語。") +
 link(1, [("it became their（　）movie", "2人の（　）な映画になった", "the old movie was her favorite", "その古い映画は母のお気に入り", "←", "問題", "本文"),
          ("Danny and his brother", "", "My brother and I like the movie as much as our mother likes it.", "母と同じくらい好き", "＝", "問題", "本文")]) +
 bub("母の<b>お気に入り</b>（favorite）だった映画を、2人も母と<b>同じくらい好き</b>になった → their <b>favorite</b> movie。") +
 grp(ans("favorite"), touan("この形で書けば3点", "it became their（ <span class='fill'>favorite</span> ）movie.")) +
 gen([("old", "favorite", "「古い」映画になった、では意味が通らない"), ("loved", "favorite", "movie の前に置ける形（形容詞）")]))

q2 = qcard(5, "問2", "3点", "本文と合う文を1つ選ぶ",
 prob("本文の内容と合うものを、次のア～エの中から一つ選びなさい。<br>ア Danny は、このメールを書くまでに何度もその映画を見た。<br>イ Danny の母は科学者なので、タイムマシンを作りたいと考えている。<br>ウ Danny は先月初めて、Danny の弟にその映画を見せてもらった。<br>エ Danny は、弟と一緒に見るまで、その映画を見たことがなかった。") +
 askline("ア〜エに1つずつ ○× をつける。") +
 link(2, [("何度もその映画を見た", "", "We have watched it many times since then.", "それ以来何度も見ている", "＝", "選択肢ア", "本文")]) +
 ans("ア") +
 ox([("ア", "メールを書くまでに何度も見た", "○", "○", "have watched it many times since then（現在完了＝今までに）"),
     ("イ", "母は科学者でタイムマシンを作りたい", "×", "話", "科学者は映画の中の人"),
     ("ウ", "先月、弟に見せてもらった", "×", "逆", "弟に見せたのは母。Danny は母と見た"),
     ("エ", "弟と見るまで見たことがなかった", "×", "順", "先に母と見ている（弟は次の日）")]) +
 miss("ウ・エは<b>だれが・いつ</b>がずれている。先月：Danny と母 → その夜：母が録画 → 次の日：母が弟に見せた。"))

q3 = qcard(5, "問3", "6点", "将来の夢を3文以上で書く",
 prob("下線部について、あなたの将来の夢について、〔条件〕に従い、Danny に伝わるように、A に3文以上の英文を書いて、メールを完成させなさい。<br>"
      "〔条件〕① 1文目は、あなたの将来の夢はどのようなものかを、My dream に続けて書きなさい。② 2文目以降は、①について具体的に、2文以上で書きなさい。<br>"
      "<span class='en'>Hi, Danny. How are you? Thank you for your interesting e-mail.【 A 】See you!</span>") +
 askline("① My dream is to ＋（なりたいもの・したいこと）.　② そのくわしい説明（なぜ／何をしたいか）を2文以上。") +
 kata(["① My dream is ___to be a teacher___ .",
       "② I want to ___teach___ ＋（何を・だれに）.",
       "③ ___I will study hard___ ＋（そのためにすること）."],
      [("My dream is to travel around the world.", "私の夢は世界中を旅行することです。"),
       ("I want to meet a lot of people.", "たくさんの人に会いたいです。"),
       ("I will learn about many other cultures.", "ほかの多くの文化について学びます。")],
      note="My dream is のあとは <b>to ＋ 動詞の原形</b>（～すること）か <b>to be ＋ 職業</b>。2文目以降は「何をしたいか」「なぜか」「そのために何をするか」。") +
 touan("答え（例）　この形で書けば6点", "<span class='fill'>My dream is to be a teacher.</span><br>"
       "<span class='fill'>I want to teach English to children.</span><br>"
       "<span class='fill'>I will study English hard to make my dream come true.</span>") +
 gen([("My dream is teacher.", "to be a teacher", "dream＝夢 → 「先生になること」は to be a teacher"),
      ("My dream is become a doctor.", "to become", "is のあとに動詞の原形だけは×。to をつける"),
      ("2文だけ", "3文以上", "My dream の文＋具体的な文2つ")]))

D5 = dict(n=5, title="Danny からのメール（将来の夢）", pt="12点", head=ASK5 + W5 + P5, qs=[q1, q2, q3])
