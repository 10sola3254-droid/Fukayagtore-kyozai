# -*- coding: utf-8 -*-
from core import *

ASK5 = asklist([
    (1, "Ms. Moore watched an international rugby match（　）New Zealand and Australia. の1語を本文からぬき出す", "the rugby match ～ New Zealand and Australia"),
    (2, "本文と合う文を1つ選ぶ（日本語の選択肢）", "場所（TV／スタジアム）、回数、日本で行われたか"),
    (3, "スポーツを見るのとするのとどちらが好きか、3文以上で書く", "決まった型に入れる"),
])

W5 = words([
    ("rugby match", "ラグビィ マッチ", "ラグビーの試合"), ("fan", "ファン", "ファン"), ("rival", "ライヴァル", "ライバル"),
    ("international match", "インタナショナル", "国際試合"), ("several times", "セヴラル", "何回か"), ("stadium", "ステイディアム", "スタジアム"),
    ("twice", "トワイス", "2回"), ("traditional dance", "トラディショナル", "伝統的な踊り"), ("perform", "パフォーム", "演じる"),
    ("respect", "リスペクト", "尊敬"), ("graduation ceremony", "グラヂュエイション", "卒業式"), ("tie", "タイ", "引き分け"),
    ("on weekends", "ウィーケンズ", "週末に"), ("Which do you like better, A or B?", "", "AとBどちらが好き？"),
])

P5 = passage("本文（ALT の Ms. Moore のスピーチ）",
 para("第1段落：昨夜のラグビーの試合") +
 sl("What did you do last night? / [[2:I watched the rugby match]] / [[1:{{between}} New Zealand and Australia]] / [[2:on TV.]]", "昨夜は何をしましたか。 / 私はラグビーの試合を見ました / ニュージーランドとオーストラリアの間の / テレビで。") +
 sl("I am from New Zealand, / so I am a big fan of the New Zealand team.", "私はニュージーランド出身なので、 / ニュージーランドチームの大ファンです。") +
 sl("New Zealand and Australia / have been long-time rugby rivals.", "ニュージーランドとオーストラリアは / 長年のラグビーのライバルです。") +
 sl("The match I watched last night / is called the Bledisloe Cup.", "昨夜見た試合は / ブレディスローカップと呼ばれます。") +
 sl("It is an international match / that began around 1930 / and holds a special meaning / among many rugby fans.", "それは国際試合です / 1930年ごろに始まり / 特別な意味を持つ / 多くのラグビーファンの間で。") +
 sl("[[2:Both teams play {{several times}} a year.]]", "両チームは1年に何回か試合をします。") +
 sl("The Bledisloe Cup is usually held / at stadiums in New Zealand or Australia, / but it is sometimes held / in other countries. / [[2:It was {{held in Japan twice}}.]]", "ブレディスローカップはふつう開かれます / ニュージーランドかオーストラリアのスタジアムで、 / でもときどき開かれます / ほかの国で。 / 日本で2回開かれました。") +
 para("第2段落：ハカ") +
 sl("Have you ever heard the word \"Haka\"? / It is a traditional dance in New Zealand.", "「ハカ」という言葉を聞いたことがありますか。 / それはニュージーランドの伝統的な踊りです。") +
 sl("Some people say / that it is performed / as an expression of respect and gratitude.", "～と言う人もいます / それは演じられる / 尊敬と感謝を表すものとして。") +
 sl("[[2:You will often see it / at graduation ceremonies, / sports matches, / and many other events.]]", "よく見られます / 卒業式や、 / スポーツの試合や、 / ほかのたくさんの行事で。") +
 sl("Watching the dance, Haka, / performed by the New Zealand team before the match / also makes me excited.", "ハカの踊りを見ることも / 試合前にニュージーランドチームが演じる / 私をわくわくさせます。") +
 sl("When I watch the dance, / I realize the match will begin soon.", "その踊りを見ると、 / もうすぐ試合が始まると気づきます。") +
 para("第3段落：見るのとするのと、どちらが好き？") +
 sl("Last night's match was exciting. / It ended in a tie, / but it was a very good match.", "昨夜の試合はわくわくしました。 / 引き分けで終わりましたが、 / とてもよい試合でした。") +
 sl("Actually, / I am a member of a local rugby team / and I play rugby on weekends.", "実は、 / 私は地域のラグビーチームのメンバーで、 / 週末にラグビーをしています。") +
 sl("Sports are fun / to watch and to play.", "スポーツは楽しいです / 見るのもするのも。") +
 sl("[[3:Which do you like better, / watching or playing sports?]]", "あなたはどちらが好きですか、 / スポーツを見ることとすること。") +
 '<div class="note2">〔注〕long-time 長年の／rival ライバル／Bledisloe Cup ブレディスローカップ／international match 国際試合／Haka ハカ／gratitude 感謝／tie 引き分け</div>')

q1 = qcard(5, "問1", "3点", "（　）に入る1語を本文からぬき出す",
 prob("本文の内容に合うように、次の英文の（　）にあてはまる最も適切な1語を、本文中から抜き出して書きなさい。<br><span class='en'>Ms. Moore watched an international rugby match（　）New Zealand and Australia.</span>") +
 askline("「Ms. Moore はニュージーランド<b>と</b>オーストラリア<b>の間の</b>国際試合を見た」") +
 link(1, [("watched an international rugby match（　）New Zealand and Australia", "", "I watched the rugby match between New Zealand and Australia", "ニュージーランドとオーストラリアの間の試合を見た", "＝")]) +
 bub("問題の文と本文は、ほぼ同じ形。match と New Zealand の<b>間の1語</b>をぬき出す → <b>between</b>（A and B の間の）。") +
 grp(ans("between"), touan("この形で書けば3点", "Ms. Moore watched an international rugby match（ <span class='fill'>between</span> ）New Zealand and Australia.")) +
 miss("× with ／ of（本文にある語をそのまま書く）。between A and B ＝「A と B の間の」。"))

q2 = qcard(5, "問2", "3点", "本文と合う文を1つ選ぶ",
 prob("本文の内容と合うものを、次のア～エの中から一つ選びなさい。<br>ア Ms. Moore は、昨夜スタジアムでラグビーの国際試合を観戦した。<br>イ Bledisloe Cup は日本で行われたことがある。<br>ウ Haka は、スポーツの国際試合のみでみられる伝統的な踊りである。<br>エ New Zealand と Australia のラグビーの試合は毎年一回行われる。") +
 askline("日本語の選択肢のキーワードを英語にして、本文をさがす。") +
 link(2, [("日本で行われたことがある", "選択肢イ", "It was held in Japan twice.", "日本で2回開かれた", "＝", "選択肢イ", "本文")]) +
 bub("held（開かれた）＝「行われた」。<b>twice（2回）</b>行われたので「行われたことがある」は正しい。") +
 ans("イ") +
 ox([("ア", "昨夜スタジアムで観戦した", "×", "ない", "on TV（テレビで）見た"),
     ("イ", "日本で行われたことがある", "○", "○", "It was held in Japan twice"),
     ("ウ", "ハカはスポーツの国際試合<b>のみ</b>", "×", "一部", "卒業式やほかの行事でも見られる"),
     ("エ", "毎年<b>一回</b>行われる", "×", "ない", "several times a year（1年に何回か）")]) +
 miss("ウ：「のみ」「だけ」がつく選択肢は要注意。本文は many other events（ほかの行事でも）。"))

q3 = qcard(5, "問3", "6点", "自分の考えを3文以上で書く",
 prob("下線部について、あなたはスポーツをみることとすることのどちらが好きかについて英語の授業でスピーチをします。〔条件〕に従い、空欄 A に3文以上の英文を書いて、スピーチ原稿を完成させなさい。<br>"
      "<span class='en'>Hi, everyone. Today, I'm going to tell you how I enjoy sports.　【 A 】　Thank you.</span><br>"
      "〔条件〕① 1文目は、あなたはスポーツをみることとすることのどちらが好きか、<b>I like</b> に続けて、解答欄の①に書きなさい。<br>② 2文目以降は、その理由が伝わるように、<b>2文以上</b>で解答欄の②に書きなさい。") +
 askline("①見るのとするのとどちらが好きか（1文）　②その理由（2文以上）。合わせて3文以上。") +
 kata(["① I like ___watching sports / playing sports___ better.",
       "② ___理由1___ .　 ___Also, 理由2___ ."],
      [("I can see great plays by famous players.", "有名な選手のすごいプレーが見られます。〔見る〕"),
       ("Also, I can enjoy cheering with my family.", "また、家族と応援を楽しめます。〔見る〕"),
       ("Playing sports is good for my health.", "スポーツをすることは健康によいです。〔する〕"),
       ("Also, I can make friends on my team.", "また、チームで友達ができます。〔する〕")],
      note="立場は「理由を英語で2つ書ける方」を選ぶ。本文の言葉（watching or playing sports）をそのまま使うとまちがえない。") +
 touan("答え　この形で書けば6点", "① I like <span class='fill'>playing sports better.</span><br>"
       "② <span class='fill'>Playing sports is good for my health. Also, I can make friends on my team.</span><br>"
       "<span class='wc'>文の数：①1文＋②2文＝3文。見る例：I like watching sports better. I can see great plays by famous players. Also, I can enjoy cheering with my family.</span>") +
 gen([("I like play sports.", "I like playing sports.", "like のあとは ing 形（または to ＋ 動詞）"),
      ("理由が1文だけ", "2文以上", "Also, ～ で2つ目を足す"),
      ("I like both.", "どちらか1つ", "条件は「どちらが好きか」"),
      ("I can made friends", "I can make friends", "can のあとは元の形")]))

D5 = dict(n=5, title="Ms. Moore のスピーチ", pt="12点", head=ASK5 + W5 + P5, qs=[q1, q2, q3])
