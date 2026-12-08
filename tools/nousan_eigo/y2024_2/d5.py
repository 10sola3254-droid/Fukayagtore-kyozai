# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "タンが何歳でデジタル大臣になったか", "33歳 ＋ Two years later"),
    (2, "下線部㋐ this information の中身", "すぐ前の文 information about …"),
    (3, "下線部㋑の並べかえ（3番目と5番目）", "日本文「人々はマスクを買える場所を見つけることができた」"),
    (4, "\"Fair\" についての説明", "第3段落の最初の文 all people … equally"),
    (5, "（㋒）まちがった情報は～しか広まらなかった", "前の文 jokes spread faster"),
    (6, "本文と合う英文", "第4段落 fun pictures and jokes"),
    (7, "本文の主題", "最初の文と最後の段落 response"),
])

W = words([
    ("government", "ガヴァメント", "政府"), ("response", "リスポンス", "対応"), ("praise", "プレイズ", "ほめる"),
    ("retire", "リタイア", "引退する"), ("minister", "ミニスタァ", "大臣"), ("be based on ～", "ベイスト", "～にもとづく"),
    ("fair", "フェア", "公平な"), ("have trouble ～ing", "トラブル", "～するのに苦労する"), ("share", "シェア", "共有する"),
    ("engineer", "エンジニア", "技術者"), ("improve", "インプルーヴ", "よりよくする"), ("policy", "ポリシィ", "政策"),
    ("equally", "イークワリィ", "平等に"), ("drugstore", "ドラッグストア", "薬局"), ("humor", "ヒューマァ", "ユーモア"),
    ("correct", "コレクト", "正しい"), ("false", "フォールス", "まちがった"), ("spread", "スプレッド", "広がる"),
])

P = passage("本文（オードリー・タンのコロナ対応）",
 para("第1段落：オードリー・タン") +
 sl("[[7:The Taiwanese government's response to Covid-19]] / has been praised around the world.", "新型コロナへの台湾政府の対応は / 世界中でほめられている。") +
 sl("That response was led by Audrey Tang.", "その対応はオードリー・タンが率いた。") +
 sl("Tang learned about computers / when she was very young.", "タンはコンピューターを学んだ / とても幼いころに。") +
 sl("When she was 8, / she made a math learning game / for her younger brother.", "8歳のとき / 彼女は算数の学習ゲームを作った / 弟のために。") +
 sl("She started an IT company in her teens, / and she worked with Apple and other companies in the U.S. / from the age of 19.", "彼女は10代でIT企業を始め / アメリカでアップルなどの会社と働いた / 19歳から。") +
 sl("But [[1:at the age of 33, / she retired from business.]]", "しかし33歳で / 彼女はビジネスから引退した。") +
 sl("[[1:Two years later, / she became Taiwan's Digital Minister.]]", "その2年後 / 彼女は台湾のデジタル大臣になった。") +
 para("第2段落：Fast（速く）") +
 sl("Tang's Covid-19 response was based on three Fs: / Fast, Fair, and Fun.", "タンのコロナ対応は3つのFにもとづいていた / 速い・公平・楽しい。") +
 sl("\"Fast\" means acting quickly / when there is a problem.", "「Fast」はすばやく行動することだ / 問題があるときに。") +
 sl("In early February 2020, / people had trouble finding masks in stores.", "2020年2月はじめ / 人々は店でマスクを見つけるのに苦労した。") +
 sl("[[6:Some people used LINE]] / [[2:to share information about stores with masks.]]", "LINEを使う人もいた / マスクがある店の情報を共有するために。") +
 sl("An engineer named Howard Wu collected [[2:<u>this information</u>]] / and put it on a website with maps.", "ハワード・ウーという技術者がこの情報を集め / 地図つきのウェブサイトにのせた。") +
 sl("Tang found Wu's website / and thought it was a good idea.", "タンはウーのサイトを見つけ / よい考えだと思った。") +
 sl("She worked with Wu and other developers / using Taiwan's mask database / to improve the website.", "彼女はウーやほかの開発者と協力した / 台湾のマスクのデータベースを使い / サイトをよくするために。") +
 sl("A new website was started / in just three days / along with Taiwan's new mask policy.", "新しいサイトが始まった / わずか3日で / 台湾の新しいマスク政策といっしょに。") +
 sl("The government gave masks to people, / and [[3:<u>on the site, ( able ／ masks ／ people ／ places ／ to buy ／ to find ／ were ).</u>]]", "政府は人々にマスクを配り / そのサイト上で人々はマスクを買える場所を見つけることができた。") +
 para("第3段落：Fair（公平に）") +
 sl("[[4:\"Fair\" means / that all people can use the service equally.]]", "「Fair」は意味する / すべての人が平等にサービスを使えることを。") +
 sl("With Taiwan's new mask policy, / [[4:people only had to show their health insurance cards]] / to get masks at drugstores.", "台湾の新しいマスク政策では / 人々は保険証を見せるだけでよかった / 薬局でマスクをもらうのに。") +
 sl("Some people needed masks / but could not get them / because of their work schedules / or because they did not live near drugstores.", "マスクが必要な人もいた / しかし手に入らなかった / 仕事の予定のせいで / または薬局の近くに住んでいないせいで。") +
 sl("[[4:Tang listened to their needs]] / [[4:and improved the service to help them.]]", "タンは彼らの声を聞き / 彼らを助けるためにサービスをよくした。") +
 para("第4段落：Fun（楽しく）") +
 sl("\"Fun\" means using humor / to share information.", "「Fun」はユーモアを使うことだ / 情報を共有するのに。") +
 sl("[[6:Tang used fun pictures and jokes]] / [[6:to share correct information.]]", "タンは楽しい絵やジョークを使った / 正しい情報を共有するために。") +
 sl("[[5:The jokes spread faster / than the false information]] / in some cases.", "ジョークは速く広まった / まちがった情報より / 場合によっては。") +
 sl("So, / [[5:( ㋒ ) false information was shared]] / during the pandemic.", "だから / まちがった情報は（㋒）しか共有されなかった / 世界的流行の間。") +
 para("第5段落：世界が学ぶ対応") +
 sl("Tang's excellent response is one reason / for Taiwan's very low number of Covid-19 cases.", "タンのすばらしい対応は理由の1つだ / 台湾のコロナ感染者がとても少ない。") +
 sl("She listened to people and took action, / and now the government and people are closer.", "彼女は人々の声を聞いて行動し / 今では政府と人々の距離は近い。") +
 sl("[[7:Today, / other countries are learning from her response.]]", "今日 / ほかの国々が彼女の対応から学んでいる。") +
 note("〔注〕response 対応／praise ～を称賛する／lead 率いる／Digital Minister デジタル大臣／developer 開発者／health insurance card 健康保険証／pandemic 世界的な感染爆発"))

q1 = qcard(1, "問1", "", "年れいを計算する",
 prob("Audrey Tangが何歳の時にデジタル大臣に就任しましたか。" + ch("① 19歳", "② 21歳", "③ 33歳", "④ 35歳")) +
 askline("デジタル大臣になった<b>年れい</b>。数字の文と時の言葉をつなぐ。") +
 link(1, [("デジタル大臣になった年れい", "何歳？", "at the age of 33, she retired ／ Two years later, she became Taiwan's Digital Minister", "33歳で引退した／その2年後にデジタル大臣になった")]) +
 steps(["33歳で引退 → <b>Two years later</b>（その2年後）に大臣 → 33 ＋ 2 ＝ <b>35歳</b>。"], cap="計算のしかた") +
 ans("④　35歳") +
 ox([("①", "19歳", "×", "時がちがう", "アメリカで働きはじめた年れい"), ("②", "21歳", "×", "本文にない", ""),
     ("③", "33歳", "×", "時がちがう", "引退した年れい"), ("④", "35歳", "○", "○", "33 ＋ Two years later")], head=("", "選択肢", "", "理由")) +
 miss("本文にある数字（33）をそのまま選ばない。later（～後）があれば足し算。"))

q2 = qcard(2, "問2", "", "this information の中身",
 prob("下線部㋐の内容。" + ch("① コロナ感染の情報", "② 新しく開発されるマスクの情報", "③ Howard Wuさんの個人情報", "④ マスクを売っているお店の情報")) +
 askline("「<b>この情報</b>」＝ すぐ前の文に出た information。") +
 link(2, [("this information", "この情報", "information about stores with masks", "マスクがある店についての情報")]) +
 ans("④") +
 ox([("①", "コロナ感染の情報", "×", "本文にない", ""), ("②", "新しく開発されるマスクの情報", "×", "本文にない", "マスクの開発の話はない"),
     ("③", "ウーさんの個人情報", "×", "意味が合わない", "ウーさんが<b>集めた</b>情報"), ("④", "マスクを売っている店の情報", "○", "○", "information about stores with masks")]) +
 miss("this ＋ 名詞 は、すぐ前に出た<b>同じ名詞</b>をさがせばよい（information → this information）。"))

q3 = qcard(3, "問3", "", "並べかえ（3番目と5番目）",
 prob("下線部㋑の（　）内の語（句）を日本語に合うように並べかえるとき、3番目と5番目にくるもの。<br>「そのサイト上で人々はマスクを買える場所を見つけることができた。」<br>"
      + en("on the site, ( 1 able　2 masks　3 people　4 places　5 to buy　6 to find　7 were ).") + ch("① 1－2", "② 1－4", "③ 3－5", "④ 3－7")) +
 askline("「～できた」＝ <b>were able to</b> ～。「マスクを買える場所」＝ places <b>to buy</b> masks。") +
 steps([("骨組み「人々は見つけることができた」", chunks([("people", "3 人々は", 1), ("were", "7", 2), ("able", "1 できた", 2), ("to find", "6 見つける", 2)])),
        ("「マスクを買うための場所」＝ 場所の後ろに to buy masks", chunks([("places", "4 場所", 1), ("to buy", "5 買うための", 4), ("masks", "2 マスクを", 0)])),
        ("全部並べてから数える：people(1) were(2) {{able}}(3) to find(4) {{places}}(5) to buy(6) masks(7)", None)]) +
 ans("②　1－4", "people were able to find places to buy masks") +
 miss("to find と to buy の2つの to を取りちがえない。able の後ろは to find（見つけることができた）。"))

q4 = qcard(4, "問4", "", "\"Fair\" の説明",
 prob("\"Fair\" についての記述。" + chl("① Taiwan's new mask policy was made for everyone.", "② When people needed masks, they didn't have to show their health insurance cards.", "③ Only people who lived near drugstores could buy masks.", "④ Audrey Tang didn't listen to people's needs to improve the service.")) +
 askline("Fair の段落（第3段落）の<b>最初の文</b>が説明。選択肢を1つずつくらべる。") +
 link(4, [("made for everyone", "すべての人のために作られた", "all people can use the service equally", "すべての人が平等にサービスを使える")]) +
 ans("①") +
 ox([("①", "新しいマスク政策はすべての人のため", "○", "○", "all people … equally"),
     ("②", "保険証を見せなくてよかった", "×", "本文と逆", "only had to show their health insurance cards（見せるだけでよかった）"),
     ("③", "薬局の近くの人だけが買えた", "×", "本文と逆", "近くにいない人のためにもサービスをよくした"),
     ("④", "タンは声を聞かなかった", "×", "本文と逆", "Tang listened to their needs")]) +
 miss("②の only had to show（見せる<b>だけでよかった</b>）は「見せる必要があった」という意味。didn't have to（必要がなかった）とは逆。"))

q5 = qcard(5, "問5", "", "（㋒）less ＋ 数えられない名詞",
 prob("本文中の空欄（㋒）に入る最も適当なもの。" + ch("① fewer", "② less", "③ more", "④ much")) +
 askline("ジョークが速く広まった。<b>だから</b>まちがった情報は（㋒）しか広まらなかった。") +
 link(5, [("So, ( ㋒ ) false information was shared", "だから（㋒）のまちがった情報が共有された", "The jokes spread faster than the false information", "ジョークはまちがった情報より速く広まった")]) +
 steps(["ジョーク（正しい情報）が速く広まった → まちがった情報は<b>より少なく</b>なった。",
        "information は<b>数えられない</b>名詞 → 「より少ない」は <b>less</b>（数えられる名詞なら fewer）。"], cap="2つの手がかり") +
 ans("②　less") +
 ox([("①", "fewer より少ない（数）", "×", "形が合わない", "数えられる名詞用（fewer books）"), ("②", "less より少ない（量）", "○", "○", "information は数えられない"),
     ("③", "more より多い", "×", "逆", "正しい情報が速く広まった"), ("④", "much たくさんの", "×", "逆", "")], head=("", "選択肢の意味", "", "理由")) +
 miss("fewer と less はどちらも「より少ない」。information ／ water ／ money など数えられない名詞には less。"))

q6 = qcard(6, "問6", "", "本文と合う英文",
 prob("本文の内容に一致するもの。" + chl("① The \"Three Fs\" plan started before the pandemic.", "② Tang used LINE to give out masks to Taiwanese people.", "③ The government built many drugstores for their mask policy.", "④ Jokes were used to give people correct information.")) +
 askline("選択肢のキーワード（before the pandemic ／ LINE ／ built drugstores ／ jokes）を本文でさがす。") +
 link(6, [("Jokes were used to give people correct information.", "正しい情報をあたえるためにジョークが使われた", "Tang used fun pictures and jokes to share correct information.", "タンは正しい情報を共有するために楽しい絵やジョークを使った")]) +
 ans("④") +
 ox([("①", "3つのFは流行の前に始まった", "×", "時がちがう", "コロナへの対応（Covid-19 response）"),
     ("②", "タンはLINEでマスクを配った", "×", "人がちがう", "LINE を使ったのは一部の人々。店の情報を共有しただけ"),
     ("③", "政府は薬局をたくさん建てた", "×", "本文にない", ""),
     ("④", "正しい情報のためにジョークが使われた", "○", "○", "used … jokes to share correct information")]) +
 miss("②は LINE と masks の両方が本文にあるので選びやすい。だれが何のために使ったかまで確かめる。"))

q7 = qcard(7, "問7", "", "本文の主題",
 prob("本文の主題。" + chl("① About the IT company Audrey Tang started.", "② How Audrey Tang became Taiwan's Digital Minister.", "③ How Audrey Tang responded to the pandemic.", "④ The effect of masks in the pandemic.")) +
 askline("文章<b>全体</b>で言いたいこと。<b>最初の文</b>と<b>最後の段落</b>でくり返している言葉をさがす。") +
 link(7, [("How Audrey Tang responded to the pandemic", "タンが世界的流行にどう対応したか", "response to Covid-19 ／ other countries are learning from her response", "コロナへの対応／ほかの国が彼女の対応から学んでいる")]) +
 ans("③") +
 ox([("①", "タンが始めたIT企業について", "×", "一部だけ", "第1段落の1文だけ"), ("②", "タンがデジタル大臣になったいきさつ", "×", "一部だけ", "第1段落だけ"),
     ("③", "タンが世界的流行にどう対応したか", "○", "○", "最初と最後の response"), ("④", "流行の中のマスクの効果", "×", "一部だけ", "マスクは Fast の例の1つ")]) +
 miss("主題は1つの段落の話ではない。3つのF（Fast・Fair・Fun）全部をまとめる言葉を選ぶ。"))

D5 = dict(n=5, title="長文読解（説明文：オードリー・タン）", pt="", head=ASK + W + P, qs=[q1, q2, q3, q4, q5, q6, q7])
