# -*- coding: utf-8 -*-
from core import *

ASK3 = asklist([
    (1, "明治以降、なぜ洋傘が日本で人気になったか（英語で答える）", "became popular because of ～"),
    (2, "日本人が傘をよく使う理由（Mayumi の意見・日本語）", "In my opinion, because of ～"),
    (3, "空欄 A・B に入る語（語群から選び、必要なら形をかえる）", "be used to ～／easily ～（受け身）"),
    (4, "空欄 ①〜③ に入る文（ア〜カ）", "前後の文とのつながり"),
    (5, "〔 I / in / be / like / will / what / imagine / umbrellas 〕の並べかえ", "imagine what ～ will be like"),
    (6, "まとめの文の（1）〜（3）に2語ずつ", "本文の言葉を言いかえる"),
])

W3 = words([
    ("deal with ～", "ディール ウィズ", "～に対処する"), ("wonder", "ワンダァ", "～かなと思う"), ("shape", "シェイプ", "形"),
    ("research", "リサーチ", "調べる"), ("authority", "オソーリティ", "権威"), ("evidence", "エヴィデンス", "形跡・証拠"),
    ("article", "アーティクル", "記事"), ("expensive", "イクスペンスィヴ", "高価な"), ("spread", "スプレッド", "広まる"),
    ("Western", "ウェスタン", "西洋の"), ("light weight", "ライト ウェイト", "軽さ"), ("invent", "インヴェント", "発明する"),
    ("overseas", "オウヴァスィーズ", "海外で"), ("average", "アヴェレッヂ", "平均"), ("humidity", "ヒューミディティ", "湿度"),
    ("dry off", "ドライ オフ", "かわく"), ("depend on ～", "ディペンド", "～による"), ("notice", "ノウティス", "気づく"),
])

P3 = passage("本文（Mayumi の英文：傘の歴史と文化）",
 para("第1段落：傘の形はなぜ変わらない？") +
 sl("How do you deal with rainy days? / I use an umbrella.", "雨の日にどう対処しますか。 / 私は傘を使います。") +
 sl("[[6:Whenever I use an umbrella, / I wonder / why the shape of umbrellas never changes.]]", "傘を使うたびに、 / 不思議に思います / なぜ傘の形は変わらないのかと。") +
 sl("I wish there were an umbrella / that I didn't have to hold with my hands.", "傘があればいいのに / 手で持たなくてもいい。") +
 sl("[[6:I researched the history and culture of umbrellas]] / to answer my questions.", "私は傘の歴史と文化を調べました / 疑問に答えるために。") +
 para("第2段落：はじめの傘") +
 sl("Early umbrellas looked like a canopy with a stick / and could not close（Picture 1）.", "初期の傘は棒のついた天蓋のようで、 / 閉じることができませんでした（写真1）。") +
 sl("[[3:It seems / that they were used to【 A 】 / the authority of the owner, / such as a king.]]", "～のようです / それらは【A】ために使われた / 持ち主の権威を、 / 王のような。") +
 para("第3段落：日本の傘") +
 sl("The earliest evidence of umbrellas in Japan / is from the Kofun period.", "日本の傘のいちばん古い形跡は / 古墳時代のものです。") +
 sl("[[6:After reading some articles and books, / I learned / that people began {{to use umbrellas}} / after the middle of the Edo period.]]", "いくつかの記事や本を読んで、 / 知りました / 人々が傘を使い始めたのは / 江戸時代の中ごろよりあとだと。") +
 sl("Japanese umbrellas were made from bamboo shafts and bones / covered with oil paper.", "和傘は竹の軸と骨で作られていました / 油紙でおおわれた。") +
 sl("They were very expensive, / so only rich people could buy them.", "とても高価だったので、 / お金持ちしか買えませんでした。") +
 sl("[[3:They could open and close / but were heavy and easily【 B 】.]]", "開いたり閉じたりできましたが、 / 重くて、かんたんに【B】。") +
 sl("So, until the Edo period, / most people used mino and sugegasa / on rainy days（Picture 2）.", "だから江戸時代までは、 / ほとんどの人はみのとすげがさを使いました / 雨の日には（写真2）。") +
 sl("After the way of making Japanese umbrellas spread, / they became easier and cheaper to make.", "和傘の作り方が広まると、 / 作るのがかんたんで安くなりました。") +
 sl("Japanese umbrella makers thought / their umbrellas would be popular, / but the introduction of Western umbrellas to Japan / changed the situation.", "和傘の職人たちは思いました / 自分たちの傘は人気になると、 / でも洋傘の日本への伝来が / 状況を変えました。") +
 para("第4段落：洋傘の伝来") +
 sl("Many Japanese people first saw Western umbrellas / when Commodore Perry came to Japan by ship.", "多くの日本人が初めて洋傘を見たのは / ペリー提督が船で日本に来たときでした。") +
 sl("After the Meiji period, / Western umbrellas were brought to and sold in Japan.", "明治時代以降、 / 洋傘が日本に持ちこまれ、売られました。") +
 sl("[[1:They became popular / because of {{their light weight and cool design}},]] / and soon they spread around Japan.", "洋傘は人気になりました / 軽さとかっこいいデザインのために、 / そしてすぐに日本中に広まりました。") +
 para("第5段落：日本の傘づくり") +
 sl("However, / some makers tried hard / to create their own umbrellas.", "しかし、 / がんばった職人たちもいました / 自分たちの傘を作ろうと。") +
 sl("Around 1950, / some makers created folding umbrellas, / based on the ones developed in Germany.", "1950年ごろ、 / 折りたたみ傘を作った職人たちがいました / ドイツで開発されたものをもとに。") +
 sl("About 10 years later, / an umbrella maker invented the vinyl umbrella.", "約10年後、 / ある傘職人がビニール傘を発明しました。") +
 sl("It became popular in Japan and overseas. / [[4:In this way,【 ① 】]]", "それは日本と海外で人気になりました。 / このようにして、【①】") +
 para("第6段落：ほかの国では？") +
 sl("[[4:In the rainy season, / it rains suddenly / and stops after a short time.]]", "雨季には、 / 急に雨が降り、 / 短い時間でやみます。") +
 sl("[[4:For this reason, many people say, / \"We don't use umbrellas because【 ② 】\"]]", "このため、多くの人が言います、 / 「傘は使いません、なぜなら【②】」") +
 para("第7段落：日本とニュージーランド") +
 sl("It said / each person has an average of 3.3 umbrellas in Japan / and the average for other countries is 2.4 umbrellas.", "それによると / 日本では1人平均3.3本の傘を持ち、 / ほかの国の平均は2.4本です。") +
 sl("[[4:However, in New Zealand, / people don't use umbrellas very often / when it rains, / though【 ③ 】]]", "しかし、ニュージーランドでは、 / 人々はあまり傘を使いません / 雨が降っても、 / 【③】けれど。") +
 sl("I compared the humidity of the two countries / and found that Japan has higher humidity.", "2つの国の湿度を比べて、 / 日本のほうが湿度が高いとわかりました。") +
 sl("[[2:In my opinion, / because of {{the high humidity}}, / {{it takes longer to dry off}} if they get wet,]] / so Japanese people use umbrellas more often / than people in other countries.", "私の意見では、 / 湿度が高いために、 / ぬれるとかわくのに時間がかかるので、 / 日本人はよく傘を使うのです / ほかの国の人より。") +
 sl("[[6:It seems / that the way of thinking about umbrellas / {{depends on}} the weather of the country / which you live in.]]", "～のようです / 傘についての考え方は / その国の天気によって変わる / 住んでいる。") +
 para("第8段落：未来の傘") +
 sl("However, / when I researched the history of umbrellas, / I learned / that they have actually changed shape.", "しかし、 / 傘の歴史を調べると、 / わかりました / 実は形が変わってきたと。") +
 sl("[[5:Sometimes〔 I ／ in ／ be ／ like ／ will ／ what ／ imagine ／ umbrellas 〕the future.]]", "ときどき、未来の傘はどんなものになるか想像します。") +
 sl("[[6:We may {{get a hint}} for creating a new umbrella / by learning about its history.]]", "新しい傘を作るヒントを得られるかもしれません / 傘の歴史を学ぶことで。") +
 '<div class="note2">〔注〕deal with ～ ～に対処する／canopy with a stick 棒のついた天蓋／authority of the owner 所有者の権威／evidence 形跡／shaft and bone 軸と骨／introduction 伝来／Commodore Perry ペリー提督／vinyl ビニール／distinct はっきりしている／average 平均／tend to ～ ～する傾向にある／humidity 湿度／notice ～ ～に気づく（本文は一部省略）</div>')

q1 = qcard(3, "問1", "4点", "英語の質問に英語で答える",
 prob("本文の内容に関する次の質問に、英語で答えなさい。<br><span class='en'>Why did Western umbrellas become popular in Japan after the Meiji period?</span>") +
 askline("明治以降、洋傘が人気になった<b>理由</b>。") +
 link(1, [("Why did Western umbrellas become popular …?", "なぜ洋傘は人気になった？", "They became popular because of their light weight and cool design", "軽さとかっこいいデザインのために人気になった", "→", "質問", "本文")]) +
 bub("because of ～（～のために）のあとが理由。Why には <b>Because ～.</b> で答える。") +
 grp(ans("Because they were light and had a cool design.", "Because of their light weight and cool design. も可"),
     touan("この形で書けば4点", "<span class='fill'>Because they were light and had a cool design.</span>")) +
 gen([("Because their light weight …（動詞がない）", "they were light ／ Because of ～", "Because のあとは主語＋動詞。名詞だけなら Because of"), ("light weight だけ", "light weight and cool design", "理由は2つとも書く")]))

q2 = qcard(3, "問2", "3点", "Mayumi の意見を日本語で書く",
 prob("Mayumi は、自身の意見として、日本人が、他国の人々と比べて傘を使う頻度が高いのはなぜだと述べていますか。日本語で書きなさい。") +
 askline("<b>In my opinion</b>（私の意見では）のあとをさがす。") +
 link(2, [("自身の意見として", "", "In my opinion, because of the high humidity, it takes longer to dry off if they get wet", "湿度が高いので、ぬれるとかわくのに時間がかかる", "→", "問題", "本文")]) +
 bub("理由は2つの段階：①<b>湿度が高い</b> → ②<b>ぬれるとかわくのに時間がかかる</b>。両方を入れる。") +
 grp(ans("（日本は）湿度が高いので、ぬれるとかわくのに時間がかかるから。"),
     touan("この形で書けば3点", "<span class='fill'>日本は湿度が高く、ぬれるとかわくまでに時間がかかるから。</span>")) +
 gen([("雨が多いから", "湿度が高い", "Mayumi の意見は湿度。雨の量は理由にしていない"), ("湿度が高いから（だけ）", "かわくのに時間がかかる", "なぜ傘を使うかまでつなげる")]))

q3 = qcard(3, "問3", "各3点", "空欄 A・B に入る語を選び、形をかえる",
 prob("空欄 A、B にあてはまる最も適切なものを、次の中から一つずつ選び、必要に応じて、それぞれ正しい形にかえて書きなさい。<br>break　surprise　show　sell　worry　buy　learn　know") +
 askline("A「持ち主の権威を<b>（　）</b>ために使われた」　B「重くて、かんたんに<b>（　）</b>」") +
 link(3, [("were used to【 A 】the authority", "権威を＿＿ために使われた", "show（見せる・示す）", "to のあとは原形 → show", "→", "空欄A", "語群"),
          ("were heavy and easily【 B 】", "重くて、かんたんに＿＿", "break（こわす）→ 受け身 broken", "were（be動詞）＋ 過去分詞", "→", "空欄B", "語群")]) +
 bub("A は <b>to ＋ 原形</b>（～するために）なので形はそのまま show。B は were heavy and（were）easily ～ → 「こわされる」＝ <b>were broken</b>（受け身）。") +
 grp(ans("A show　B broken"), touan("この形で書けば各3点", "A <span class='fill'>show</span>　B <span class='fill'>broken</span>")) +
 gen([("A showed", "show", "to のあとは原形"), ("B break ／ broke", "broken", "were のあとは過去分詞（受け身）"), ("A know", "show", "「権威を知る」ではなく「権威を示す」")]))

q4 = qcard(3, "問4", "各3点", "空欄 ①〜③ に入る文を選ぶ",
 prob("空欄 ①～③ にあてはまる最も適切な文を、次のア～カの中から一つずつ選びなさい。なお、同じ記号を2度以上使うことはありません。<br>"
      "<span class='en'>ア many umbrella makers stopped making new umbrellas.　イ it is sold at a higher price.　ウ some types of umbrellas were made by Japanese makers.<br>エ it rains as much as in Japan.　オ everyone uses an umbrella when it rains.　カ it will soon stop raining.</span>") +
 askline("① 段落のまとめ（In this way）　② 傘を使わない理由（because）　③ though（～けれど）の後ろ") +
 link(4, [("In this way,【 ① 】", "このようにして", "folding umbrellas … vinyl umbrella …（日本の職人が作った）", "折りたたみ傘・ビニール傘", "←", "空欄①", "前の文"),
          ("because【 ② 】", "なぜなら", "it rains suddenly and stops after a short time", "急に降って短い時間でやむ", "←", "空欄②", "前の文"),
          ("don't use umbrellas … though【 ③ 】", "あまり使わない…けれど", "（日本と同じくらい雨は降る）", "though は反対の内容", "←", "空欄③", "前の文")]) +
 bub("① 折りたたみ傘・ビニール傘を<b>日本の職人が作った</b> → まとめは ウ。② <b>すぐやむ</b>から傘を使わない → カ。③「傘をあまり使わない」の反対 →「<b>日本と同じくらい雨が降る</b>けれど」→ エ。") +
 ans("① ウ　② カ　③ エ") +
 ox([("ア", "多くの職人が新しい傘を作るのをやめた", "×", "逆", "新しい傘を作った話"), ("イ", "より高い値段で売られる", "×", "ない", "値段の話は出ない"), ("ウ", "いくつかの種類の傘が日本の職人によって作られた", "○", "①", "折りたたみ傘・ビニール傘のまとめ"),
     ("エ", "日本と同じくらい雨が降る", "○", "③", "though（けれど）の後ろ"), ("オ", "雨が降るとみんな傘を使う", "×", "逆", "傘を使わない話"), ("カ", "すぐに雨がやむだろう", "○", "②", "stops after a short time")]) +
 miss("③ though は「<b>～だけれど</b>」。前の「傘をあまり使わない」と<b>反対向き</b>の内容が入る。"))

q5 = qcard(3, "問5", "3点", "語を並べかえる",
 prob("〔 I / in / be / like / will / what / imagine / umbrellas 〕内のすべての語を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>Sometimes〔　　　　　　〕the future.</span>") +
 askline("「ときどき、<b>未来の傘はどんなものになるか想像する</b>」の文にする。") +
 kata(["What will ＋ 主語 ＋ be like?（～はどのようなものになるか）", "→ 文の中では what ＋ 主語 ＋ will be like（間接疑問）"]) +
 steps([("主語と動詞 → <b>I imagine</b>（私は想像する）。", chunks([("I imagine", "① 私は想像する", 1), ("what umbrellas", "② 傘が何に", 2), ("will be like", "③ どのようになるか", 4), ("in the future", "④ 未来に", 0)])),
        "imagine のあと「何を想像するか」→ <b>what umbrellas will be like</b>（間接疑問なので 主語＋will の順）。",
        "最後の in が the future につながる。"]) +
 grp(ans("I imagine what umbrellas will be like in"),
     touan("この形で書けば3点", "Sometimes〔 <span class='fill'>I imagine what umbrellas will be like in</span> 〕the future.")) +
 miss("× what will umbrellas be like（文の中の疑問詞のあとは<b>主語→動詞</b>の順）"))

q6 = qcard(3, "問6", "各3点", "まとめの文の（1）〜（3）に2語ずつ書く",
 prob("次の英文は、本文の内容をまとめたものです。（1）～（3）に適切な英語を、それぞれ<b>2語</b>で書きなさい。<br>"
      "<span class='en'>Mayumi wondered why umbrellas have not changed their shape. She researched the history and culture of umbrellas. She learned that people in Japan started（ 1 ）after the middle of the Edo period. … "
      "She also learned that Japanese people have（ 2 ）from people in other countries about using umbrellas. … She thought learning the history of umbrellas would（ 3 ）a hint for creating a new umbrella.</span>") +
 askline("本文の言葉を、まとめの文の形に合わせて<b>言いかえる</b>。") +
 link(6, [("started（ 1 ）after the middle of the Edo period", "江戸中期以降に～し始めた", "people began to use umbrellas after the middle of the Edo period", "人々が傘を使い始めた", "→", "まとめ", "本文"),
          ("have（ 2 ）from people in other countries", "ほかの国の人と～がある", "the way of thinking about umbrellas depends on the weather", "傘の考え方は天気で変わる", "→", "まとめ", "本文"),
          ("would（ 3 ）a hint", "ヒントを～だろう", "We may get a hint … by learning about its history", "歴史を学ぶとヒントを得られる", "→", "まとめ", "本文")]) +
 bub("(1) started のあと → <b>using umbrellas</b>（started ～ing）。(2) 考え方が国で<b>ちがう</b> → have <b>different ideas</b> from ～。(3) 主語は learning（学ぶこと）→「学ぶことが彼女に<b>ヒントを与える</b>」→ <b>give her</b>。") +
 grp(ans("(1) using umbrellas　(2) different ideas　(3) give her", "(2) different opinions なども可"),
     touan("この形で書けば各3点", "(1) started（ <span class='fill'>using umbrellas</span> ）　(2) have（ <span class='fill'>different ideas</span> ）from …　(3) would（ <span class='fill'>give her</span> ）a hint")) +
 gen([("(1) use umbrellas", "using umbrellas", "started のあとは ～ing か to ～（to use は3語）"), ("(2) different way", "different ideas", "from people … に合う「ちがう考え」"), ("(3) get a", "give her", "主語は learning（学ぶこと）。学ぶことが「ヒントをくれる」")]))

D3 = dict(n=3, title="Mayumi の英文（傘の歴史と文化）", pt="34点", head=ASK3 + W3 + P3, qs=[q1, q2, q3, q4, q5, q6])
