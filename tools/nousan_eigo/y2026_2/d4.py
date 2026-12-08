# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "（㋐）に入るつなぎの語", "前後が<b>反対</b>の内容か"),
    (2, "下線部㋑「レモネードスタンドをしたい」の理由", "下線部の<b>次の文</b>"),
    (3, "レモネードスタンドを始めた年れい", "fourth birthday → Later that year"),
    (4, "下線部㋒の並べかえ（3番目と5番目）", "日本文「アレックスのことを聞いた人々は…始めた」"),
    (5, "家族と支援者が活動を続ける理由", "第7段落 Alex believed …"),
    (6, "農大三高の生徒が文化祭ですること", "最後の段落 selling lemonade"),
    (7, "本文と<b>合わない</b>英文", "選択肢を1つずつ本文とくらべる"),
])

W = words([
    ("mission", "ミッション", "使命"), ("cure", "キュア", "治療法"), ("cancer", "キャンサァ", "がん"),
    ("lemonade stand", "レモネイド スタンド", "レモネード売り場"), ("front yard", "フロント ヤード", "家の前の庭"), ("survive", "サヴァイヴ", "生きのびる"),
    ("kick", "キック", "ける"), ("brave", "ブレイヴ", "勇かんな"), ("determined", "ディターミンド", "意志の強い"),
    ("operation", "オペレイション", "手術"), ("raise", "レイズ", "（お金を）集める"), ("research", "リサーチ", "研究"),
    ("supporter", "サポータァ", "支援者"), ("treatment", "トリートメント", "治療"), ("donate", "ドウネイト", "寄付する"),
    ("come true", "カム トゥルー", "（夢が）かなう"), ("by the way", "バイ ザ ウェイ", "ところで"), ("turn", "ターン", "順番"),
])

P = passage("本文（アレックスのレモネードスタンド）",
 para("第1段落：始まりはレモネードスタンド") +
 sl("Alex Scott gave us a mission: / to help find cures / for children with cancer.", "アレックス・スコットは私たちに使命をくれた。 / 治療法を見つけるのを助けること / がんの子どもたちのための。") +
 sl("It all started / with a lemonade stand / in her front yard.", "それはすべて始まった / 1つのレモネードスタンドから / 彼女の家の前庭の。") +
 para("第2段落：生まれてすぐのがん") +
 sl("Alex Scott was born / on January 18, 1996, / in the U.S.", "アレックス・スコットは生まれた / 1996年1月18日に / アメリカで。") +
 sl("[[7:She was the second of four children.]]", "彼女は4人きょうだいの2番目だった。") +
 sl("Before Alex's first birthday, / a doctor told her parents / that she had a type of cancer.", "1歳の誕生日の前に / 医者は両親に言った / 彼女がある種のがんだと。") +
 para("第3段落：脚を動かした") +
 sl("[[7:On her first birthday,]] / [[1:she couldn't move her legs at all.]]", "1歳の誕生日に / 彼女は脚を全く動かせなかった。") +
 sl("The doctor told her parents / [[1:she might never walk again,]] / even if she survived.", "医者は両親に言った / 二度と歩けないかもしれないと / たとえ生きのびても。") +
 sl("[[1:( ㋐ ),]] / two weeks later, / [[1:Alex moved her leg a little]] / when her parents asked her to kick.", "（㋐） / 2週間後 / アレックスは脚を少し動かした / 両親がけってごらんと言うと。") +
 sl("This showed / that she was brave and determined.", "これは示した / 彼女が勇かんで意志が強いことを。") +
 para("第4段落：最初のレモネードスタンド") +
 sl("By her second birthday, / Alex worked hard / to get stronger and to walk.", "2歳の誕生日までに / アレックスはがんばった / 強くなって歩けるように。") +
 sl("She looked better, / but the next year / her cancer came back.", "よくなったように見えたが / 次の年 / がんが再発した。") +
 sl("[[3:In 2000, / the day after her fourth birthday,]] / Alex had an operation.", "2000年 / 4歳の誕生日の次の日に / アレックスは手術を受けた。") +
 sl("After the operation, / she told her mother, / [[2:<u>\"When I leave the hospital, / I want to have a lemonade stand.\"</u>]]", "手術のあと / 彼女は母親に言った / 「退院したら / レモネードスタンドをやりたい」") +
 sl("[[2:She wanted to use the money]] / [[2:to help other children with cancer.]]", "彼女はそのお金を使いたかった / がんのほかの子どもたちを助けるために。") +
 sl("[[3:Later that year,]] / [[7:with her brother's help,]] / [[3:Alex made her first lemonade stand]] / and raised $2,000.", "その年の後半 / 兄の助けで / アレックスは最初のレモネードスタンドを作り / 2,000ドルを集めた。") +
 sl("Before she died, / she had raised $1 million / and gave hope to children with cancer.", "亡くなるまでに / 100万ドルを集め / がんの子どもたちに希望をあたえた。") +
 para("第5段落：自分も病気なのに") +
 sl("[[7:Even while Alex was fighting her own cancer,]] / she and her family made lemonade stands every year / to raise money / for research on cures / for children with cancer.",
    "アレックスは自分のがんとたたかっている間も / 家族と毎年レモネードスタンドを作った / お金を集めるために / 治療法の研究のための / がんの子どもたちの。") +
 sl("[[4:( about Alex ／ heard ／ lemonade stands ／ people ／ started ／ their own ／ who )]] / to help children with cancer.", "アレックスのことを聞いた人々は、自分たちのレモネードスタンドを始めた / がんの子どもたちを助けるために。") +
 para("第6・7段落：アレックスの夢") +
 sl("In August 2004, / Alex died at the age of eight.", "2004年8月 / アレックスは8歳で亡くなった。") +
 sl("She had raised more than $1 million / to help children with cancer.", "彼女は100万ドル以上を集めた / がんの子どもたちを助けるために。") +
 sl("[[5:Her family and supporters have continued her work.]]", "家族と支援者は彼女の活動を続けている。") +
 sl("[[5:Alex believed / that every child with cancer / should get better treatment and a cure.]]", "アレックスは信じていた / がんのどの子どもも / よりよい治療と治療法を受けるべきだと。") +
 sl("You can make this dream come true / by donating money to cancer research.", "あなたもこの夢をかなえられる / がん研究にお金を寄付することで。") +
 para("第8段落：農大三高の文化祭") +
 sl("By the way, / have you ever seen [[6:students selling lemonade]] / at Nodai Sanko's school festival?", "ところで / 生徒がレモネードを売っているのを見たことがあるか / 農大三高の文化祭で。") +
 sl("They started this / at the school festival / a few years ago.", "彼らはこれを始めた / 文化祭で / 数年前に。") +
 sl("Every year, / [[6:they donate the money they have raised.]]", "毎年 / 彼らは集めたお金を寄付している。") +
 sl("They draw a different picture / on every lemonade pack.", "彼らはちがう絵をかく / どのレモネードのパックにも。") +
 sl("Next time, / it might be your turn / to join and help too!", "次は / あなたの番かもしれない / 参加して手伝うのは！") +
 note("〔注〕cure 治療法／determined 意志の強い／raise ～を集める／treatment 治療／donate ～を寄付する"))

q1 = qcard(1, "問1", "", "（㋐）前と後ろが反対 → However",
 prob("本文中の空欄（㋐）に入る最も適当なもの。" + ch("① Also", "② For example", "③ However", "④ In addition")) +
 askline("（㋐）の<b>前</b>と<b>後ろ</b>の内容が、同じ向きか反対かを見る。") +
 link(1, [("前：she might never walk again", "二度と歩けないかもしれない", "後ろ：Alex moved her leg a little", "アレックスは脚を少し動かした", "⇔", "（㋐）の前", "（㋐）の後ろ")]) +
 bub("「歩けないかもしれない」⇔「脚を動かした」は<b>反対</b>の内容 → 「しかし」＝ <b>However</b>。") +
 ans("③　However") +
 ox([("①", "Also また", "×", "つながりが合わない", "同じ向きの内容を足すときの語"), ("②", "For example たとえば", "×", "つながりが合わない", "例をあげるときの語"),
     ("③", "However しかし", "○", "○", "前と後ろが反対"), ("④", "In addition さらに", "×", "つながりが合わない", "同じ向きの内容を足すときの語")], head=("", "選択肢の意味", "", "理由")) +
 miss("つなぎの語の問題は、前と後ろを日本語にして「だから？しかし？たとえば？」と当てはめる。"))

q2 = qcard(2, "問2", "", "下線部の理由は次の文",
 prob("下線部㋑（退院したらレモネードスタンドをやりたい）の理由。<br>① Alexが歩く訓練をする費用を集めるため　② Alexの治療費を集めるため<br>③ がんを持つ他の子どもたちを助けるため　④ 世界中の人々がレモネードスタンドを開く手伝いをするため") +
 askline("なぜレモネードスタンドをやりたいのか。<b>下線部のすぐ次の文</b>に理由がある。") +
 link(2, [("レモネードスタンドをやりたい理由", "なぜ？", "She wanted to use the money to help other children with cancer.", "そのお金を、がんのほかの子どもたちを助けるために使いたかった")]) +
 ans("③") +
 ox([("①", "自分の歩く訓練の費用", "×", "本文にない", "お金は自分のためではない"), ("②", "自分の治療費", "×", "人がちがう", "助けたいのは other children（ほかの子）"),
     ("③", "がんのほかの子どもたちを助ける", "○", "○", "to help other children with cancer"), ("④", "世界中の人がスタンドを開く手伝い", "×", "本文にない", "スタンドを始めたのはアレックスを知った人々（自分から）")]) +
 miss("②「自分の治療費」はありそうに思えるが、本文は other children（<b>ほかの</b>子どもたち）。"))

q3 = qcard(3, "問3", "", "年れいを時の言葉でたどる",
 prob("Alexがレモネードスタンドを始めた時の年齢。" + ch("① Four years old", "② Six years old", "③ Eight years old", "④ Ten years old")) +
 askline("最初のレモネードスタンドを作ったのは<b>何歳</b>のときか。") +
 link(3, [("始めた年れい", "何歳？", "In 2000, the day after her fourth birthday ／ Later that year … made her first lemonade stand", "2000年、4歳の誕生日の次の日（手術）／その年の後半に最初のスタンドを作った")]) +
 steps(["the day after her <b>fourth</b> birthday ＝ 4歳の誕生日の次の日 → このときアレックスは<b>4歳</b>。",
        "Later <b>that year</b>（その年の後半）＝ 同じ2000年のうち → まだ<b>4歳</b>。"], cap="年れいのたどり方") +
 ans("①　Four years old") +
 ox([("①", "4歳", "○", "○", "fourth birthday → Later that year"), ("②", "6歳", "×", "本文にない", ""),
     ("③", "8歳", "×", "時がちがう", "8歳は亡くなった年れい（at the age of eight）"), ("④", "10歳", "×", "本文にない", "")], head=("", "選択肢の意味", "", "理由")) +
 miss("本文に出てくる数字（eight）をそのまま選ばない。何の年れいかを確かめる。"))

q4 = qcard(4, "問4", "", "並べかえ（3番目と5番目）",
 prob("下線部㋒の（　）内の語（句）を日本語に合うように並べかえるとき、3番目と5番目にくるもの。文頭の語も小文字。<br>「アレックスのことを聞いた人々は、彼ら自身のレモネードスタンドを始めた」<br>"
      + en("( 1 about Alex　2 heard　3 lemonade stands　4 people　5 started　6 their own　7 who )") + ch("① 2－3", "② 2－5", "③ 3－2", "④ 3－5")) +
 askline("骨組み「人々は始めた」に、「アレックスのことを聞いた」を who でつなぐ。") +
 steps([("骨組み「人々は自分たちのレモネードスタンドを始めた」", chunks([("People", "4 人々は", 1), ("started", "5 始めた", 1), ("their own", "6 自分たちの", 1), ("lemonade stands", "3 スタンドを", 1)])),
        ("「アレックスのことを聞いた」は people の説明 → who ＋ 動詞で<b>people のすぐ後ろ</b>に入れる。", chunks([("People", "4", 0), ("who", "7", 3), ("heard", "2 聞いた", 2), ("about Alex", "1 アレックスのことを", 2), ("started …", "5", 0)])),
        ("全部並べてから数える：People(1) who(2) {{heard}}(3) about Alex(4) {{started}}(5) their own(6) lemonade stands(7)", None)]) +
 ans("②　2－5", "People who heard about Alex started their own lemonade stands") +
 miss("who のかたまり（who heard about Alex）は、説明する people の<b>すぐ後ろ</b>。started の後ろに置かない。"))

q5 = qcard(5, "問5", "", "活動を続ける理由",
 prob("Alex's family and supporters have continued the lemonade stand because they ＿＿＿＿." + chl("① enjoy selling lemonade", "② have to celebrate Alex's birthday every year", "③ like to communicate with people from different countries", "④ want better treatments and cures for cancer")) +
 askline("家族と支援者がスタンドを続ける理由。続けている話のすぐ次の文＝<b>アレックスの夢</b>。") +
 link(5, [("want better treatments and cures for cancer", "がんのよりよい治療と治療法を望む", "every child with cancer should get better treatment and a cure", "がんのどの子もよりよい治療と治療法を受けるべきだ")]) +
 ans("④") +
 ox([("①", "レモネードを売るのが楽しい", "×", "本文にない", ""), ("②", "毎年誕生日を祝わなければならない", "×", "本文にない", ""),
     ("③", "外国の人と交流するのが好き", "×", "本文にない", ""), ("④", "がんのよりよい治療と治療法を望んでいる", "○", "○", "Alex believed … better treatment and a cure")]) +
 miss("①～③はどれも本文に書いていない。「楽しそう」など自分の想像で選ばない。"))

q6 = qcard(6, "問6", "", "英語の質問に答える",
 prob("What do the students at Nodai Sanko do at their school festival?" + chl("① They invite Alex's family to their school festival.", "② They make a presentation on childhood cancer.", "③ They sell lemonade to raise money.", "④ They teach guests how to make lemonade.")) +
 askline("農大三高の生徒が<b>文化祭で何をするか</b>。最後の段落を見る。") +
 link(6, [("sell lemonade to raise money", "お金を集めるためにレモネードを売る", "students selling lemonade ／ they donate the money they have raised", "生徒がレモネードを売っている／集めたお金を寄付する")]) +
 ans("③") +
 ox([("①", "アレックスの家族を招く", "×", "本文にない", ""), ("②", "子どものがんについて発表する", "×", "本文にない", ""),
     ("③", "お金を集めるためにレモネードを売る", "○", "○", "students selling lemonade ＋ donate the money"), ("④", "お客にレモネードの作り方を教える", "×", "本文にない", "作るのではなく売る")]) +
 miss("質問の Nodai Sanko ／ school festival が本文のどこにあるかをさがせば、最後の段落だけ読めばよい。"))

q7 = qcard(7, "問7", "", "本文と合わない英文",
 prob("本文の内容と<u>一致しないもの</u>。" + chl("① Alex was the second of four children.", "② After Alex's first birthday, she moved her leg a little.", "③ Alex made lemonade stands even while she was sick.", "④ Alex made lemonade stands without any help.")) +
 askline("4つのうち<b>本文と合わない</b>ものを1つ選ぶ（合うものを3つ消す）。") +
 link(7, [("without any help", "何の助けもなしに", "with her brother's help", "兄の助けで", "⇔")], cap="問題の言葉 と 本文の言葉 をくらべる") +
 ans("④") +
 ox([("①", "4人きょうだいの2番目だった", "×", "本文と同じ", "She was the second of four children."),
     ("②", "1歳の誕生日のあと、脚を少し動かした", "×", "本文と同じ", "On her first birthday … two weeks later, Alex moved her leg"),
     ("③", "病気の間もスタンドを作った", "×", "本文と同じ", "Even while Alex was fighting her own cancer"),
     ("④", "何の助けもなしにスタンドを作った", "○", "本文と逆", "with her brother's help（兄の助けで）")], head=("", "選択肢の意味", "答え", "本文と合う？ ／ 本文のどこ")) +
 miss("「一致しないもの」を選ぶ問題。本文と同じものに×をつけて消していく。"))

D4 = dict(n=4, title="長文読解（アレックスのレモネードスタンド）", pt="", head=ASK + W + INTROL + P, qs=[q1, q2, q3, q4, q5, q6, q7])
