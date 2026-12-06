# -*- coding: utf-8 -*-
from core import *

ASK3 = asklist([
    (1, "A few years later, she took part in NASA's training program. を入れる場所", "「数年後」の前に、宇宙飛行士をめざすきっかけ"),
    (2, "（　）women or African-American people went to university（ア〜エ）", "次の文 So, she sometimes had a hard time"),
    (3, "〔 as a doctor / working / started / in 〕の並べかえ", "started working ＋ as a doctor ＋ in 場所"),
    (4, "小さいころ何を夢見ていたか（She dreamed about（　）someday.）", "第1段落 dreamed about"),
    (5, "本文と合う文を1つ選ぶ", "数字（six other astronauts）に注意"),
])

W3 = words([
    ("astronaut", "アストロノート", "宇宙飛行士"), ("space", "スペイス", "宇宙"), ("be interested in ～", "インタレスティッド", "～に興味がある"),
    ("dream about ～", "ドリーム", "～を夢見る"), ("someday", "サムデイ", "いつか"), ("university", "ユーニヴァースィティ", "大学"),
    ("have a hard time", "ハード タイム", "苦労する"), ("graduation", "グラヂュエイション", "卒業"), ("decide to ～", "ディサイド", "～しようと決める"),
    ("return", "リターン", "もどる"), ("take part in ～", "テイク パート", "～に参加する"), ("training program", "トレイニング", "訓練プログラム"),
    ("be chosen", "チョウズン", "選ばれる"), ("experiment", "イクスペリメント", "実験"), ("follow ～", "ファロウ", "～を追う"),
])

P3 = passage("本文（Hitomi の発表：宇宙飛行士 Mae Jemison）",
 para("第1段落：子どものころ") +
 sl("Mae Jemison was a NASA astronaut / and was the first African-American woman / to go to space.", "メイ・ジェミソンは NASA の宇宙飛行士で、 / 初めてのアフリカ系アメリカ人女性でした / 宇宙へ行った。") +
 sl("Jemison was born in 1956. / She was interested in science / when she was a little girl.", "ジェミソンは1956年に生まれました。 / 彼女は科学に興味がありました / 小さい女の子のころ。") +
 sl("She spent a lot of time in the library / during her school days.", "彼女は図書館で長い時間を過ごしました / 学生時代に。") +
 sl("She loved to read books about space / [[4:and {{dreamed about going to space}} someday.]] / 【 A 】", "宇宙についての本を読むのが大好きで、 / いつか宇宙へ行くことを夢見ていました。 / 【A】") +
 para("第2段落：16才で大学へ") +
 sl("Jemison became a student / at a famous university in the U.S. / when she was only sixteen.", "ジェミソンは学生になりました / アメリカの有名な大学の / たった16才のときに。") +
 sl("She was one of the youngest students there.", "彼女はそこで最も若い学生の1人でした。") +
 sl("[[2:At that time,（　　）women or African-American people]] / [[2:went to university.]]", "当時、（　）女性やアフリカ系アメリカ人が / 大学に行っていました。") +
 sl("[[2:So, she sometimes had a hard time]] / at the university.", "だから、彼女はときどき苦労しました / 大学で。") +
 para("第3段落：医師として") +
 sl("After her graduation, / Jemison decided to go to another university / in the U.S. / to be a doctor.", "卒業後、 / ジェミソンは別の大学へ行くことにしました / アメリカの / 医師になるために。") +
 sl("During her years there, / she went to a refugee camp in Thailand / and helped people.", "そこにいた間に、 / 彼女はタイの難民キャンプへ行き、 / 人々を助けました。") +
 sl("After her graduation from the university in 1981, / [[3:she〔 as a doctor ／ working ／ started ／ in 〕Los Angeles.]]", "1981年に大学を卒業したあと、 / 彼女はロサンゼルスで医師として働き始めました。") +
 sl("In 1983, / she joined a group / and went to Africa / as a medical officer.", "1983年に、 / 彼女はあるグループに参加し、 / アフリカへ行きました / 医療従事者として。") +
 sl("[[5:She returned to the U.S. in 1985.]]", "彼女は1985年にアメリカへもどりました。") +
 sl("[[1:She thought / it was time / to use her knowledge and experience]] / [[1:to become an astronaut.]] / [[1:【 B 】]]", "彼女は思いました / 時が来たと / 知識と経験を使う / 宇宙飛行士になるために。 / 【B】") +
 para("第4段落：宇宙へ") +
 sl("[[1:Jemison was chosen]] / as a science mission specialist for NASA, / [[5:and {{with six other astronauts}},]] / [[5:she went to space on September 12, 1992.]]", "ジェミソンは選ばれました / NASA の科学任務の専門家として、 / そしてほかの6人の宇宙飛行士といっしょに、 / 1992年9月12日に宇宙へ行きました。") +
 sl("She did experiments / for about eight days in space.", "彼女は実験をしました / 宇宙で約8日間。") +
 sl("After her flight to space, / she thought / everyone should follow their dreams. / 【 C 】", "宇宙飛行のあと、 / 彼女は思いました / みんな自分の夢を追うべきだと。 / 【C】") +
 '<div class="note2">〔注〕NASA アメリカ航空宇宙局／African-American アフリカ系アメリカ人／space 宇宙／refugee camp in Thailand タイの難民キャンプ／Los Angeles ロサンゼルス／medical officer 医療従事者／knowledge 知識／science mission specialist 科学任務の専門家／experiment 実験／follow ～ ～を追う</div>')

q1 = qcard(3, "問1", "3点", "1文を入れる場所を選ぶ",
 prob("本文中の【A】～【C】のいずれかに、<span class='en'>A few years later, she took part in NASA's training program.</span> という1文を補います。どこに補うのが最も適切ですか。【A】～【C】の中から一つ選びなさい。") +
 askline("「<b>数年後</b>、彼女は NASA の<b>訓練プログラム</b>に参加した」は、どこに入れると話がつながるか。") +
 link(1, [("took part in NASA's training program", "NASA の訓練に参加した", "it was time … to become an astronaut【 B 】", "宇宙飛行士になる時が来たと思った", "←前", "入れる文", "本文"),
          ("A few years later", "数年後", "Jemison was chosen … went to space", "選ばれて宇宙へ行った（1992年）", "→後ろ", "入れる文", "本文")]) +
 bub("「宇宙飛行士になろう」と<b>決めた</b>（1985年）→ <b>数年後に訓練</b> → 選ばれて宇宙へ（1992年）。B に入れると、年の順に話がつながる。") +
 ans("B") +
 ox([("【A】", "子どものころの夢のあと", "×", "時", "まだ大学にも行っていない"), ("【B】", "宇宙飛行士になると決めたあと", "○", "○", "決めた → 訓練 → 選ばれる"), ("【C】", "宇宙飛行のあと", "×", "時", "宇宙へ行ったあとに訓練はおかしい")]) +
 miss("A の「宇宙を夢見た」だけで決めない。<b>A few years later（数年後）</b>の「前のできごと」がどれかで決める。"))

q2 = qcard(3, "問2", "3点", "（　）に入る語を選ぶ",
 prob("下線部について、（　）にあてはまる最も適切なものを、次のア～エの中から一つ選びなさい。<br><span class='en'>At that time,（　）women or African-American people went to university.</span><br>ア much　イ all　ウ a little　エ not many") +
 askline("当時、大学に行く女性やアフリカ系アメリカ人は<b>多かったか・少なかったか</b>。") +
 link(2, [("（　）women … went to university", "（　）女性…が大学に行っていた", "So, she sometimes had a hard time", "だから、彼女はときどき苦労した", "→", "空欄の文", "次の文")]) +
 bub("<b>So（だから）</b>のあとが「苦労した」。苦労した理由になるのは「<b>あまり多くない</b>」人しか大学に行っていなかったこと → not many。") +
 ans("エ") +
 ox([("ア", "much（たくさんの）", "×", "ない", "much は数えられない名詞に使う。people には使えない"), ("イ", "all（すべての）", "×", "逆", "全員なら苦労しない"),
     ("ウ", "a little（少しの）", "×", "ない", "a little も数えられない名詞用"), ("エ", "not many（あまり多くない）", "○", "○", "So, she … had a hard time")]) +
 miss("空欄の文だけで考えない。<b>次の So, ～</b> が手がかり。"))

q3 = qcard(3, "問3", "4点", "語句を並べかえる",
 prob("〔 as a doctor / working / started / in 〕内のすべての語句を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>she〔　　　　　　〕Los Angeles.</span>") +
 askline("「彼女は<b>ロサンゼルスで医師として働き始めた</b>」の文にする。") +
 steps([("主語 she のあとは動詞 → <b>started</b>（始めた）。", chunks([("she", "彼女は", 1), ("started", "① 始めた", 4), ("working", "② 働くことを", 2), ("as a doctor", "③ 医師として", 3), ("in Los Angeles", "④ ロサンゼルスで", 0)])),
        "started のあとに「何を始めたか」→ <b>working</b>（働くこと）。",
        "「医師として」as a doctor、最後に「ロサンゼルスで」in ＋ Los Angeles。"]) +
 grp(ans("started working as a doctor in"),
     touan("この形で書けば4点", "she（ <span class='fill'>started working as a doctor in</span> ）Los Angeles.")) +
 miss("× working started …（動詞が2つ並ぶ順がちがう）　× started in as a doctor working（in のあとは場所）"))

q4 = qcard(3, "問4", "4点", "英語の質問に答える（（　）をうめる）",
 prob("本文の内容に関する次の質問の答えとなるように、（　）に適切な英語を書きなさい。<br><span class='en'>Question: What did Jemison dream about when she was a little girl?<br>Answer: She dreamed about（　　　）someday.</span>") +
 askline("小さいころ、ジェミソンは<b>何を夢見ていた</b>か。") +
 link(4, [("What did Jemison dream about …?", "何を夢見ていた？", "dreamed about going to space someday", "いつか宇宙へ行くことを夢見ていた", "→", "質問", "本文")]) +
 bub("質問の dream about と同じ語を本文でさがす → 第1段落。about と someday の<b>間の語</b>をそのまま書く。") +
 grp(ans("going to space"),
     touan("この形で書けば4点", "She dreamed about（ <span class='fill'>going to space</span> ）someday.")) +
 gen([("go to space", "going to space", "about のあとの動詞は ing 形"), ("going to space someday", "going to space", "someday は答えの文にもうある"), ("space", "going to space", "「宇宙へ行くこと」まで書く")]))

q5 = qcard(3, "問5", "4点", "本文と合う文を1つ選ぶ",
 prob("本文の内容と合うものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア Jemison decided to be a doctor after coming back to the U.S. from Africa.<br>イ There were seven astronauts who went to space on September 12, 1992.<br>ウ People in a refugee camp asked Jemison to be an astronaut.<br>エ Jemison didn't like to read books when she was little.</span>") +
 askline("ア〜エに1つずつ ○× をつける。") +
 link(5, [("seven astronauts … September 12, 1992", "1992年9月12日に宇宙へ行ったのは7人", "with six other astronauts, she went to space", "ほかの6人といっしょに彼女が行った", "＝", "選択肢イ", "本文")]) +
 bub("six <b>other</b> astronauts ＝「彼女<b>以外の</b>6人」。彼女を入れると 6＋1＝<b>7人</b>。") +
 ans("イ") +
 ox([("ア", "アフリカから帰ったあとで医師になると決めた", "×", "時", "医師になると決めたのは大学卒業後（アフリカより前）"),
     ("イ", "1992年9月12日に宇宙へ行ったのは7人", "○", "○", "with six other astronauts（6＋本人）"),
     ("ウ", "難民キャンプの人々が宇宙飛行士になるよう頼んだ", "×", "ない", "そうは書いていない"),
     ("エ", "小さいころ本を読むのが好きではなかった", "×", "逆", "She loved to read books about space")]) +
 miss("six が見えたから「6人」と思わない。<b>other（ほかの）</b>がつくと、本人をたして数える。"))

D3 = dict(n=3, title="Hitomi の発表（宇宙飛行士 Mae Jemison）", pt="18点", head=ASK3 + W3 + P3, qs=[q1, q2, q3, q4, q5])
