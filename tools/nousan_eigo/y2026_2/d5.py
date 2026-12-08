# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "下線部㋐と同じ意味の英文", "be different from ～ ＝ ～とちがう"),
    (2, "下線部㋑ <i>attention</i> のはたらき", "下線部の<b>次の文</b> It helps AI focus on …"),
    (3, "下線部㋒ It が指すもの", "第4段落はずっと何の話か"),
    (4, "下線部㋓の並べかえ（3番目と5番目）", "日本文「AIは人間がするようには物事を理解しない」"),
    (5, "下線部㋔「考えている」についての説明", "すぐ前の文 statistical patterns"),
    (6, "（㋕）AIを道具として使い、～としてではなく", "後ろの「自分の判断力」"),
    (7, "本文と合う英文", "最後の段落 In the future …"),
])

W = words([
    ("modern", "モダン", "現代の"), ("technology", "テクノロジィ", "技術"), ("follow", "フォロウ", "（手順に）従う"),
    ("data", "デイタ", "データ"), ("pattern", "パタン", "パターン・型"), ("by example", "イグザンプル", "例によって"),
    ("recognize", "レコグナイズ", "見分ける"), ("tool", "トゥール", "道具"), ("focus on ～", "フォウカス", "～に集中する"),
    ("pay attention to ～", "アテンション", "～に注意を向ける"), ("keyword", "キーワード", "大事な語"), ("feeling", "フィーリング", "感情"),
    ("statistical", "スタティスティカル", "統計の"), ("task", "タスク", "仕事・作業"), ("judgement", "ジャッジメント", "判断（力）"),
    ("common", "コモン", "ふつうの・広く使われる"), ("guide", "ガイド", "導く"), ("wisely", "ワイズリィ", "かしこく"),
])

P = passage("本文（AIはどう「考える」のか）",
 para("第1段落：AIは昔のコンピューターとちがう") +
 sl("We use computers every day.", "私たちは毎日コンピューターを使う。") +
 sl("But [[1:<u>modern AI (Artificial Intelligence) technology</u>]] / [[1:<u>is very different from old computer technology.</u>]]", "しかし現代のAI（人工知能）技術は / 昔のコンピューター技術とは大きくちがう。") +
 sl("AI does not just follow steps.", "AIはただ手順に従うだけではない。") +
 sl("AI can learn from data / and find patterns.", "AIはデータから学び / パターンを見つけられる。") +
 sl("This is how AI \"thinks.\"", "これがAIの「考える」方法だ。") +
 para("第2段落：例から学ぶ") +
 sl("AI learns by example.", "AIは例によって学ぶ。") +
 sl("For example, / an AI program can look at / many pictures of cats.", "たとえば / AIプログラムは見ることができる / たくさんのねこの写真を。") +
 sl("Then it can find out / what cats look like.", "それから知ることができる / ねこがどんな見た目かを。") +
 sl("This helps the AI program / recognize cats later.", "これはAIプログラムを助ける / あとでねこを見分けるのに。") +
 para("第3段落：アテンション（注目）という道具") +
 sl("One of the most important tools in AI / is called [[2:<u><i>attention</i></u>]].", "AIで最も大切な道具の1つは / アテンションと呼ばれる。") +
 sl("[[2:It helps AI focus on important words]] / [[2:or parts of information.]]", "それはAIが大切な言葉に集中するのを助ける / または情報の大切な部分に。") +
 sl("It is like / when we listen to someone / and pay attention to the most important words.", "それは～のようなものだ / 私たちがだれかの話を聞き / 最も大切な言葉に注意を向けるとき。") +
 para("第4段落：アテンションのはたらき") +
 sl("[[3:<i>Attention</i> helps AI]] / by paying attention to keywords.", "アテンションはAIを助ける / キーワードに注意を向けることで。") +
 sl("For example, / to answer a question, / [[3:the tool looks back]] / at the parts of the sentence / that are important.", "たとえば / 質問に答えるために / その道具はふり返る / 文の部分を / 大切な。") +
 sl("[[3:<u>It</u>]] [[3:focuses on the keywords]] / and gives the best possible answer.", "それはキーワードに集中し / できるだけよい答えを出す。") +
 para("第5段落：AIは人間のようには理解しない") +
 sl("But [[4:( AI ／ does ／ humans ／ like ／ not ／ things ／ understand ) do.]]", "しかしAIは人間がするようには物事を理解しない。") +
 sl("[[7:It does not have feelings]] / or real understanding.", "AIは感情を持たない / 本当の理解も。") +
 sl("[[5:AI works by finding statistical patterns.]]", "AIは統計的なパターンを見つけることで動く。") +
 sl("[[5:It is not <u>\"thinking\"</u> like a person does.]]", "人がするように「考えている」のではない。") +
 para("第6段落：AIをどう使うべきか") +
 sl("So, / how should we use AI?", "では / AIをどう使うべきか。") +
 sl("[[6:We should use it as a tool, / not ( ㋕ ).]]", "私たちはAIを道具として使うべきだ / （㋕）としてではなく。") +
 sl("AI can help with tasks / like writing or finding information, / but [[6:we must use our own judgement too.]]", "AIは仕事を手伝える / 書くことや情報をさがすことのような / しかし自分の判断力も使わなければならない。") +
 sl("We must check AI's work / and [[6:think carefully ourselves.]]", "AIの仕事を確かめ / 自分で注意深く考えなければならない。") +
 para("第7段落：これからのAI") +
 sl("[[7:In the future, / AI will be more common and more useful.]]", "将来 / AIはもっと広く使われ、もっと役に立つだろう。") +
 sl("[[7:But humans must guide it.]]", "しかし人間がAIを導かなければならない。") +
 sl("If we use AI wisely, / it can help us learn.", "AIをかしこく使えば / 私たちの学びを助けてくれる。") +
 note("〔注〕recognize ～を識別する"))

q1 = qcard(1, "問1", "", "同じ意味の英文（言いかえ）",
 prob("下線部㋐とほぼ同じ意味。" + chl("① Both modern AI and old computers learn in the same way.", "② Modern AI does not work in a different way from old computers.",
      "③ Old computers and modern AI are almost the same in how they work.", "④ There are big differences between modern AI and old computers.")) +
 askline("「現代のAIは昔のコンピューターと<b>大きくちがう</b>」を、別の言い方にした文。") +
 link(1, [("There are big differences between A and B", "AとBの間には大きなちがいがある", "A is very different from B", "AはBと大きくちがう")]) +
 bub("very different（大きくちがう）＝ big differences（大きなちがい）。① ② ③ は「同じ」という意味になっている。") +
 ans("④") +
 ox([("①", "どちらも同じ方法で学ぶ", "×", "本文と逆", "same ⇔ different"), ("②", "ちがう方法では動かない", "×", "本文と逆", "does not … different ＝ 同じ"),
     ("③", "動き方はほとんど同じ", "×", "本文と逆", "almost the same ⇔ very different"), ("④", "大きなちがいがある", "○", "○", "big differences ＝ very different")]) +
 miss("②は different があるので選びやすいが、前に <b>not</b> がある（ちがわない＝同じ）。"))

q2 = qcard(2, "問2", "", "<i>attention</i> のはたらき",
 prob("下線部㋑の <i>attention</i> が表している内容。<br>① AIがインターネットで重要な情報を検索する仕組み　② AIが感情をもって文章を読む仕組み<br>③ AIが情報の中で大切な言葉などに注目する仕組み　④ AIが人の話を完全に理解するための翻訳を行う仕組み") +
 askline("<i>attention</i> とは何か。<b>下線部のすぐ次の文</b>に説明がある。") +
 link(2, [("大切な言葉などに注目する", "", "It helps AI focus on important words or parts of information.", "AIが大切な言葉や情報の大切な部分に集中するのを助ける")]) +
 ans("③") +
 ox([("①", "インターネットで検索する", "×", "本文にない", "インターネットの話はない"), ("②", "感情をもって読む", "×", "本文と逆", "It does not have feelings（感情はない）"),
     ("③", "大切な言葉などに注目する", "○", "○", "focus on important words"), ("④", "完全に理解するための翻訳", "×", "本文と逆", "real understanding はない／翻訳の話はない")]) +
 miss("むずかしい語（<i>attention</i>）の意味は、すぐ後ろの文が説明していることが多い。"))

q3 = qcard(3, "問3", "", "It が指すもの",
 prob("下線部㋒の It が表している内容。" + ch("① A question", "② <i>Attention</i>", "③ The best possible answer", "④ The sentence")) +
 askline("「<b>それ</b>はキーワードに集中し、よい答えを出す」の「それ」。") +
 link(3, [("It focuses on the keywords", "それはキーワードに集中する", "<i>Attention</i> helps AI by paying attention to keywords ／ the tool looks back", "アテンションはキーワードに注意を向ける／その道具はふり返る")], cap="段落の最初から同じものを追う") +
 bub("第4段落は最初から最後まで <i>Attention</i>（＝ the tool）の話。キーワードに集中して答えを出すのは <i>Attention</i>。") +
 ans("②　<i>Attention</i>") +
 ox([("①", "質問", "×", "意味が合わない", "質問は答えを出さない"), ("②", "アテンション", "○", "○", "paying attention to keywords ＝ focuses on the keywords"),
     ("③", "できるだけよい答え", "×", "意味が合わない", "答えが答えを出すことになる"), ("④", "その文", "×", "意味が合わない", "文はキーワードに集中しない")]) +
 miss("すぐ前の the sentence を選ばない。It に入れて「～がキーワードに集中して答えを出す」と読んで確かめる。"))

q4 = qcard(4, "問4", "", "並べかえ（3番目と5番目）",
 prob("下線部㋓内の語を日本語に合うように並べかえるとき、3番目と5番目に来るもの。<br>「AIは人間がするようには物事を理解しない。」<br>"
      + en("But ( 1 AI　2 does　3 humans　4 like　5 not　6 things　7 understand ) do.") + ch("① 4－3", "② 4－7", "③ 5－4", "④ 5－6")) +
 askline("「AIは物事を理解しない」の骨組みに、「人間がするように」をつける。") +
 steps([("骨組み「AIは物事を理解しない」", chunks([("AI", "1 AIは", 1), ("does", "2", 2), ("not", "5 ～しない", 2), ("understand", "7 理解する", 2), ("things", "6 物事を", 1)])),
        ("「人間がするように」＝ like humans do（like ＝ ～するように）。最後の do はもう（　）の外にある。", chunks([("like", "4 ～ように", 3), ("humans", "3 人間が", 3), ("do", "する", 0)])),
        ("全部並べてから数える：AI(1) does(2) {{not}}(3) understand(4) {{things}}(5) like(6) humans(7)", None)]) +
 ans("④　5－6", "But AI does not understand things like humans do.") +
 miss("like は「好き」だけでなく「<b>～のように</b>」の意味もある。ここでは like humans do ＝ 人間がするように。"))

q5 = qcard(5, "問5", "", "AIの「考える」とは",
 prob("下線部㋔（\"thinking\"）について本文で述べられているもの。<br>① AIは考えることができないので廃棄される可能性がある　② AIは考えるより、パターンを見つけて動いている<br>③ AIは自分の意見を持って考えている　④ AIは人間のように自由に考えることができる") +
 askline("AIは人のように「考えている」<b>のではない</b>。では何をしているのか。") +
 link(5, [("パターンを見つけて動いている", "", "AI works by finding statistical patterns.", "AIは統計的なパターンを見つけることで動く")]) +
 ans("②") +
 ox([("①", "考えられないので捨てられる", "×", "本文にない", "捨てる話はない"), ("②", "考えるより、パターンを見つけて動く", "○", "○", "works by finding statistical patterns"),
     ("③", "自分の意見を持って考える", "×", "本文と逆", "It is not thinking like a person"), ("④", "人間のように自由に考える", "×", "本文と逆", "not thinking like a person does")]) +
 miss("下線部の文は not がついた文。「考えていない」→「かわりに何をしている？」をすぐ前の文でさがす。"))

q6 = qcard(6, "問6", "", "（㋕）道具として使い、～としてではなく",
 prob("本文中の空欄（㋕）に入る最も適当なもの。" + ch("① a brain", "② a notebook", "③ the data", "④ the Internet")) +
 askline("AIを「道具」として使い、「（㋕）」としては使わない。考えるのは自分。") +
 link(6, [("not ( ㋕ )", "（㋕）としてではなく", "we must use our own judgement too ／ think carefully ourselves", "自分の判断力も使う／自分で注意深く考える")]) +
 bub("判断する・考えるのは自分の頭（<b>脳</b>）。AIを「脳」のかわりにしてはいけない、という話。") +
 ans("①　a brain") +
 ox([("①", "a brain 脳", "○", "○", "own judgement ／ think … ourselves"), ("②", "a notebook ノート", "×", "話に合わない", "ノートは考えるものではない"),
     ("③", "the data データ", "×", "話に合わない", "データはAIが学ぶもの"), ("④", "the Internet インターネット", "×", "本文にない", "")]) +
 miss("「道具ではなく何として？」の答えは、後ろの文の「自分で考える」から決める。"))

q7 = qcard(7, "問7", "", "本文と合う英文",
 prob("本文の内容と一致するもの。" + chl("① AI can feel emotions and truly understand things like humans.", "② AI technology learns in the same way that old computer technology does.",
      "③ We should let AI make all decisions for us in the future.", "④ AI will be used more often and will become more helpful in the future.")) +
 askline("選択肢のキーワード（emotions ／ same way ／ all decisions ／ in the future）を本文でさがす。") +
 link(7, [("will be used more often and will become more helpful", "もっと使われ、もっと役に立つ", "AI will be more common and more useful", "AIはもっと広く使われ、もっと役に立つ")]) +
 ans("④") +
 ox([("①", "人間のように感情を持ち、本当に理解できる", "×", "本文と逆", "It does not have feelings or real understanding."),
     ("②", "昔のコンピューターと同じ方法で学ぶ", "×", "本文と逆", "very different from old computer technology"),
     ("③", "将来はすべての決定をAIにまかせるべき", "×", "本文と逆", "humans must guide it ／ use our own judgement"),
     ("④", "将来もっと使われ、もっと役に立つ", "○", "○", "more common and more useful")]) +
 miss("common（広く使われる）＝ used more often、useful ＝ helpful の言いかえに気づけば④に決まる。"))

D5 = dict(n=5, title="長文読解（説明文：AI）", pt="", head=ASK + W + P, qs=[q1, q2, q3, q4, q5, q6, q7])
