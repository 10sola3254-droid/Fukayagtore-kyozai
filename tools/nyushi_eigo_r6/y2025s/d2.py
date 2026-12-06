# -*- coding: utf-8 -*-
from core import *

ASK2 = asklist([
    (1, "〔 I / the / from / make / ones / different 〕の並べかえ", "different from ～（～とちがう）＋ the ones I make"),
    (2, "Let's do it. の do it は何をさすか（日本語で）", "直前の Lisa の提案 Why don't we ～?"),
    (3, "Why was it comfortable for Taiga to ride the LRT?（英語で答える）", "thanks to ～（～のおかげで）"),
    (4, "年表の ① 人口が増え始めた年 ② 小学校が開校した年", "for three years until 2018 ／ two years before"),
    (5, "「運転手やスタッフはバスに必要なくなるでしょう」の4語", "will ＋ not ＋ be ＋ 過去分詞（受け身）"),
    (6, "本文3と合う文を1つ選ぶ", "emergency（非常事態）のときにだれが動かすか"),
    (7, "本文1〜4と合う文の続き (1)(2)", "選択肢のキーワードを本文でさがす"),
    (8, "I wish（　）the Linear Chuo Shinkansen right now. の3語以上", "I wish ＋ 主語 ＋ could ～（かなわない願い）"),
])

W2 = words([
    ("streetcar", "ストリートカー", "路面電車"), ("noise", "ノイズ", "騒音"), ("public transportation", "パブリック トランスポテイション", "公共交通機関"),
    ("self-driving bus", "セルフドライヴィング", "自動運転バス"), ("do research on ～", "リサーチ", "～について調べる"), ("operation", "アペレイション", "営業・運行"),
    ("stop", "スタップ", "停留所"), ("extend", "イクステンド", "延長する"), ("population", "パピュレイション", "人口"),
    ("grow", "グロウ", "増える"), ("until ～", "アンティル", "～まで"), ("technology", "テクナロヂィ", "科学技術"),
    ("thanks to ～", "サンクス トゥ", "～のおかげで"), ("comfortable", "カンファタブル", "快適な"), ("emergency", "イマーヂェンスィ", "非常事態"),
    ("elderly", "エルダリィ", "年配の"), ("necessary", "ネセセリィ", "必要な"), ("purpose", "パーパス", "目的"),
])

def S(en, ja, spk):
    return sl(en, ja, spk=spk)

P2 = passage("本文（Taiga・Chiaki・Lisa の会話）",
 para("本文1：教室で（LRT の話）") +
 S("I went to Utsunomiya City / with my family / last week.", "宇都宮市に行ったよ / 家族と / 先週。", "Taiga") +
 S("That's nice. / How was it?", "いいね。 / どうだった？", "Chiaki") +
 S("It was very good / and I ate gyoza there. / They were very delicious.", "とてもよかったよ、 / そこでぎょうざを食べたんだ。 / すごくおいしかった。", "Taiga") +
 S("[[1:The gyoza I ate there were very]] / [[1:〔 I ／ the ／ from ／ make ／ ones ／ different 〕at home.]]", "そこで食べたぎょうざはとても / 家でぼくが作るものとちがっていたよ。", "Taiga") +
 S("After eating gyoza, / we took the LRT. / That's my favorite memory.", "ぎょうざを食べたあと、 / LRT に乗ったんだ。 / それが一番の思い出。", "Taiga") +
 S("The LRT? / What is that?", "LRT？ / それは何？", "Lisa") +
 S("The LRT is a kind of streetcar. / [[7:It has a lower floor than most streetcars,]] / [[7:and it is not difficult to get on the LRT]] / [[7:because there are no steps.]]", "LRT は路面電車の一種だよ。 / ほとんどの路面電車より床が低くて、 / LRT に乗るのはむずかしくないよ / 段差がないから。", "Taiga") +
 S("Also, / [[3:{{thanks to less noise}} from the LRT,]] / [[3:it was a comfortable ride.]]", "それに、 / LRT の音が小さいおかげで、 / 快適な乗り心地だったよ。", "Taiga") +
 S("Wow, / I want to take it, too.", "わあ、 / 私も乗りたい。", "Chiaki") +
 S("Me too. / The news I watched last night said / that there are other new kinds of public transportation.", "私も。 / 昨夜見たニュースで言っていたよ / ほかにも新しい種類の公共交通機関があるって。", "Lisa") +
 S("I heard / there are plans for self-driving buses / in Japan.", "聞いたよ / 自動運転バスの計画があるって / 日本で。", "Chiaki") +
 S("[[2:Why don't we]] / [[2:{{do research on new kinds of public transportation}}?]]", "～しない？ / 新しい種類の公共交通機関について調べる。", "Lisa") +
 S("That sounds good. / [[2:Let's do it.]]", "いいね。 / そうしよう。", "Taiga") +
 para("本文2：次の日（Taiga が LRT について）") +
 S("I've done some research / on the LRT in Utsunomiya City. / The LRT began operation in 2023.", "調べてきたよ / 宇都宮市の LRT について。 / LRT は2023年に営業を始めたんだ。", "Taiga") +
 S("So, the LRT is quite new! / Tell me more about it.", "じゃあ、LRT はかなり新しいんだね！ / もっと教えて。", "Lisa") +
 S("The company set up about twenty stops for the LRT. / Now, it has become easier for people / to go to Utsunomiya Station or other famous places / in the city.", "会社は LRT の停留所を約20か所作ったよ。 / 今では、人々にとって楽になったんだ / 宇都宮駅やほかの有名な場所へ行くのが / 市内の。", "Taiga") +
 S("The company plans to extend the LRT. / It plans to begin operation of the extended line / around 2030.", "会社は LRT を延長する計画だよ。 / 延長した線の運行を始める予定なんだ / 2030年ごろに。", "Taiga") +
 S("I see. / By the way, / has the population of Utsunomiya City grown / because of the LRT?", "なるほど。 / ところで、 / 宇都宮市の人口は増えたの？ / LRT のおかげで。", "Chiaki") +
 S("Yes. / Actually, / [[4:the population of Utsunomiya City continued to grow]] / [[4:{{for three years until 2018}}.]]", "うん。 / 実は、 / 宇都宮市の人口は増え続けたんだ / 2018年までの3年間。", "Taiga") +
 S("For three years!", "3年間も！", "Lisa") +
 S("The company showed the LRT plan / in 2016. / People were happy to hear of it, / and some of them decided to live / in the LRT service area.", "会社は LRT の計画を発表したんだ / 2016年に。 / 人々はそれを聞いて喜んで、 / 住むことに決めた人もいたよ / LRT が通る地域に。", "Taiga") +
 S("[[4:A new elementary school opened]] / [[4:{{two years before}} the LRT began operation,]] / too.", "新しい小学校も開校したよ / LRT が営業を始める2年前に、 / それも。", "Taiga") +
 S("That's amazing! / I think / that the LRT has brought many changes / to people and the city.", "すごいね！ / 思うよ / LRT はたくさんの変化をもたらしたって / 人々と市に。", "Lisa") +
 para("本文3：Chiaki が自動運転バスについて") +
 S("I did some research / on self-driving buses in Japan. / [[7:They are {{already used}} in some areas.]]", "調べたよ / 日本の自動運転バスについて。 / もういくつかの地域で使われているの。", "Chiaki") +
 S("Oh, really? / I'm surprised / that there are areas / which already have those buses in operation.", "え、本当？ / おどろいたよ / 地域があるなんて / もうそのバスが運行している。", "Taiga") +
 S("Technology is always improving, isn't it? / I'm looking forward to seeing / how our lives will change / in the future.", "科学技術はいつも進歩しているよね？ / 楽しみだよ / 私たちの生活がどう変わるのかを見るのが / 将来に。", "Taiga") +
 S("That's true. / But why are those buses running / in the area?", "そうだね。 / でも、なぜそのバスは走っているの / その地域で？", "Lisa") +
 S("I think / there are not enough bus drivers.", "思うよ / バスの運転手が足りないんだって。", "Taiga") +
 S("Yeah, / that's why self-driving buses are used. / Instead of a bus driver, / a staff member rides the bus.", "そう、 / だから自動運転バスが使われるの。 / 運転手の代わりに、 / 係の人がバスに乗るの。", "Chiaki") +
 S("The staff member is on the bus / [[6:for emergencies.]] / [[6:If something happens,]] / such as an earthquake, / [[6:the staff member will {{control the bus}}]] / by using something like a video game controller.", "係の人はバスに乗っているの / 非常事態のために。 / 何かが起きたら、 / 地震のような、 / 係の人がバスを動かすの / ゲームのコントローラーのようなものを使って。", "Chiaki") +
 S("[[5:In the future, / when self-driving technology is fully developed,]] / [[5:drivers or staff members（　　　　）on the bus.]] / However, / it may take time / to develop such self-driving technology.", "将来、 / 自動運転の技術が完全にできたら、 / 運転手も係の人もバスに（必要なくなるでしょう）。 / でも、 / 時間がかかるかもしれない / そんな自動運転の技術を作るには。", "Chiaki") +
 S("By the way, / where are the self-driving buses running?", "ところで、 / 自動運転バスはどこを走っているの？", "Taiga") +
 S("They are running in areas / with a large elderly population. / Some people say / they are happy to have a bus stop near their homes. / The buses are needed for their daily lives.", "地域を走っているの / お年寄りが多い。 / 言う人もいるよ / 家の近くにバス停があってうれしいって。 / バスは毎日の生活に必要なの。", "Chiaki") +
 para("本文4：Lisa の考え（リニア中央新幹線）") +
 S("I did a little research / on the Linear Chuo Shinkansen.", "少し調べたよ / リニア中央新幹線について。", "Lisa") +
 S("I heard about it on the news. / It's faster than the Shinkansen, isn't it? / But we already have the Shinkansen, / and it's useful.", "ニュースで聞いたよ。 / 新幹線より速いんだよね？ / でも、もう新幹線があるし、 / 便利だよ。", "Taiga") +
 S("Yes, it is. / Why is the Linear Chuo Shinkansen necessary?", "うん、そうだね。 / なぜリニア中央新幹線は必要なの？", "Chiaki") +
 S("Well, the Tokaido Shinkansen already runs / through Tokyo, Nagoya, and Osaka. / But developing the Linear Chuo Shinkansen / will bring faster and more stable passenger transport / between those big cities.", "ええと、東海道新幹線はもう走っているよね / 東京・名古屋・大阪を。 / でもリニア中央新幹線を作ると / もっと速くて安定した旅客輸送ができるの / それらの大都市の間で。", "Lisa") +
 S("Some people say / that it will take only forty minutes / to get to Nagoya from Tokyo / by the Linear Chuo Shinkansen.", "言う人もいるよ / たった40分しかかからないって / 東京から名古屋へ行くのに / リニア中央新幹線で。", "Lisa") +
 S("Oh, I see. / Now I understand why it is needed. / Creating new kinds of public transportation / can really make our lives easier.", "ああ、なるほど。 / なぜ必要なのか、やっとわかったよ。 / 新しい種類の公共交通機関を作ることは / 私たちの生活を本当に楽にできるね。", "Chiaki") +
 S("Each new kind of public transportation / has its own purpose. / I hope / that new kinds of public transportation will be developed / to support different areas / and the people who use them.", "新しい公共交通機関には1つ1つ / それぞれの目的があるんだね。 / 願っているよ / 新しい種類の公共交通機関が作られることを / いろいろな地域を支えるために / そして使う人々を。", "Taiga") +
 '<div class="note2">〔注〕LRT 次世代型路面電車／streetcar 路面電車／noise 騒音／step 段差／public transportation 公共交通機関／self-driving bus 自動運転バス／do research on ～ ～について調べる／operation 営業／extend ～ ～を延長する／population 人口／LRT service area LRT が運行している地域／change 変化／technology 科学技術／look forward to ～ ～を楽しみに待つ／emergency 非常事態／fully 完全に／elderly 年配の／Linear Chuo Shinkansen リニア中央新幹線／fast and stable passenger transport 高速で安定的な旅客輸送／purpose 目的</div>')


q1 = qcard(2, "問1", "4点", "語を並べかえる（different from ～）",
 prob("〔 I / the / from / make / ones / different 〕内のすべての語を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>The gyoza I ate there were very〔　　　　〕at home.</span>") +
 askline("「そこで食べたぎょうざは、ぼくが家で作る<b>ものとはとてもちがっていた</b>」の文にする。") +
 steps([("very のあとは形容詞 → <b>different from</b>（～とちがう）。", chunks([("very different", "① とてもちがう", 4), ("from the ones", "② ～もの（ぎょうざ）と", 2), ("I make", "③ ぼくが作る", 1), ("at home", "家で", 0)])),
        "ones ＝ gyoza のくり返しをさける語。<b>the ones</b>（そのもの）。",
        "the ones のあとに「ぼくが作る」I make を続ける（the ones ＋ 主語 ＋ 動詞）。"]) +
 grp(ans("different from the ones I make"),
     touan("この形で書けば4点", "The gyoza I ate there were very（ <span class='fill'>different from the ones I make</span> ）at home.")) +
 miss("× different the ones from I make（from のあとに比べる物）　× I make the ones（ones の説明は後ろから）"))

q2 = qcard(2, "問2", "4点", "do it がさす内容を日本語で書く",
 prob("下線部 <span class='en'>Let's do it.</span> の do it は、どのようなことをさしていますか。日本語で書きなさい。") +
 askline("Taiga が「<b>それをしよう</b>」と言った「それ」は何か。") +
 link(2, [("Let's do it.", "それをしよう", "Why don't we do research on new kinds of public transportation?", "新しい種類の公共交通機関について調べない？", "←直前", "下線部", "本文")]) +
 bub("do it は<b>直前の提案</b>（Why don't we ～?＝～しない？）の <b>do research on ～</b> をさす。research＝調べること、public transportation＝公共交通機関。") +
 grp(ans("新しい種類の公共交通機関について調べること。"),
     touan("この形で書けば4点", "<span class='fill'>新しい種類の公共交通機関について調べること。</span>（文の終わりは「～こと。」）")) +
 gen([("LRT に乗ること", "新しい公共交通機関について調べること", "直前の文は Lisa の提案"), ("公共交通機関について調べること", "「新しい種類の」まで書く", "大事な言葉がぬけると減点")]))

q3 = qcard(2, "問3", "4点", "英語の質問に英語で答える",
 prob("本文1の内容に関する次の質問に、英語で答えなさい。<br><span class='en'>Why was it comfortable for Taiga to ride the LRT?</span>") +
 askline("Taiga にとって LRT に乗るのが<b>なぜ快適</b>だったか。") +
 link(3, [("Why was it comfortable …?", "なぜ快適だった？", "thanks to less noise from the LRT, it was a comfortable ride", "LRT の音が小さいおかげで、快適な乗り心地だった", "→", "質問", "本文")]) +
 bub("質問の comfortable と同じ語を本文でさがす。<b>thanks to ～</b>（～のおかげで）のあとが理由 → less noise（音が小さい）。") +
 kata(["Because ___主語＋動詞___ ～ ."], [("Because it made less noise.", "音が小さかったからです。"), ("Because the LRT was quiet.", "LRT が静かだったからです。")]) +
 grp(ans("Because it made less noise.", "Because the LRT was quiet. なども可"),
     touan("この形で書けば4点", "<span class='fill'>Because it made less noise.</span>")) +
 gen([("Because less noise.", "Because it made less noise.", "Because のあとは「主語＋動詞」"), ("Because there are no steps.", "less noise", "段差がないのは「乗りやすい」理由")]))

q4 = qcard(2, "問4", "3点", "年表の年を計算する",
 prob("本文2の内容と合うように、次の年表内の①と②にあてはまる数字の組み合わせとして正しいものを、ア～エの中から一つ選びなさい。<br>"
      "<span class='en'>① The population of Utsunomiya City started to increase.　② A new elementary school opened.　2023 The LRT began operation.　Around 2030 The extended line of the LRT will begin operation.</span><br>"
      "ア ①2016 ②2021　イ ①2018 ②2020　ウ ①2016 ②2020　エ ①2018 ②2021") +
 askline("① 人口が<b>増え始めた</b>年　② 小学校が<b>開校した</b>年 を計算する。") +
 link(4, [("① started to increase", "人口が増え始めた", "continued to grow for three years until 2018", "2018年までの3年間増え続けた", "→", "年表", "本文"),
          ("② A new elementary school opened", "小学校が開校した", "two years before the LRT began operation（2023）", "LRT 開業（2023年）の2年前", "→", "年表", "本文")]) +
 steps([("① until 2018 ＝ 2018年まで。3年間 → <b>2016・2017・2018</b> → 増え始めたのは<b>2016年</b>（LRT の計画発表と同じ年）。", ""),
        ("② LRT 開業は2023年。その <b>two years before</b>（2年前）→ 2023 − 2 ＝ <b>2021年</b>。", "")], cap="計算のしかた") +
 ans("ア") +
 miss("① 2018 − 3 ＝ 2015 としない。「3年間」は 2016・2017・2018 の3つ。"))

q5 = qcard(2, "問5", "4点", "日本語に合うように4語を書く（受け身）",
 prob("下線部が「将来、自動運転技術が完全に発達すると、運転手やスタッフはバスに必要なくなるでしょう。」という意味になるように、（　）に適切な4語の英語を書きなさい。<br><span class='en'>drivers or staff members（　　　　）on the bus.</span>") +
 askline("「運転手やスタッフは<b>必要とされなくなるでしょう</b>」を4語で。") +
 steps([("「～でしょう」→ <b>will</b>、「～ない」→ <b>not</b>。", chunks([("will", "① でしょう", 4), ("not", "② ない", 2), ("be needed", "③ 必要とされる", 1)])),
        "主語は drivers or staff members（人）。人は「必要とされる」側 → 受け身 <b>be needed</b>。",
        "will のあとは元の形 be。合わせて will not be needed（4語）。"]) +
 grp(ans("will not be needed"),
     touan("この形で書けば4点", "drivers or staff members（ <span class='fill'>will not be needed</span> ）on the bus.　<span class='wc'>will(1) not(2) be(3) needed(4)＝4語</span>")) +
 gen([("won't be needed（3語）", "will not be needed", "短縮形は1語と数える → 4語にならない"), ("will not need", "will not be needed", "人が「必要とされる」→ be＋過去分詞"), ("will not are needed", "will not be needed", "will のあとは元の形 be")]))

q6 = qcard(2, "問6", "3点", "本文3と合う文を1つ選ぶ",
 prob("本文3の内容と合うものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア People in some areas have stopped using buses with staff members.<br>イ In some areas of Japan, self-driving buses are used because the area is not large.<br>ウ Self-driving buses will be developed because of many elderly people's help.<br>エ In an emergency, the self-driving bus is controlled by a staff member.</span>") +
 askline("ア〜エに1つずつ ○× をつける。") +
 link(6, [("In an emergency, … controlled by a staff member", "非常時は係の人が動かす", "for emergencies … the staff member will control the bus", "非常時のために … 係の人がバスを動かす", "＝", "選択肢エ", "本文")]) +
 bub("本文「係の人が<b>バスを動かす</b>」を、選択肢は「バスは係の人に<b>動かされる</b>」（受け身）に言いかえている。") +
 ans("エ") +
 ox([("ア", "係の人が乗るバスを使うのをやめた", "×", "逆", "今は係の人が乗っている"),
     ("イ", "地域が広くないので使われている", "×", "ない", "理由は運転手が足りないから"),
     ("ウ", "お年寄りの助けで開発される", "×", "ない", "そうは言っていない"),
     ("エ", "非常時は係の人がバスを動かす", "○", "○", "the staff member will control the bus")]) +
 miss("ア：「運転手やスタッフが必要なくなる」のは<b>将来</b>の話。今ではない。"))

q7 = qcard(2, "問7", "各3点", "本文1〜4と合う文の続きを選ぶ",
 prob("本文1～4の内容と合うように、次の(1)、(2)の英語に続く最も適切なものを、ア～エの中から一つずつ選びなさい。<br>"
      "<span class='en'>(1) While the students were talking,<br>ア Lisa learned the purpose of different kinds of public transportation by taking the Linear Chuo Shinkansen.<br>イ Chiaki took the self-driving bus and felt good because there was no bus driver.<br>ウ Taiga explained how different the LRT is from most streetcars.<br>エ they realized that each new kind of public transportation is still expensive to use.<br>"
      "(2) According to the students,<br>ア the Linear Chuo Shinkansen will be used when an earthquake happens.<br>イ people in some areas of Japan can already use self-driving buses.<br>ウ the LRT was made for students at the new elementary school in Utsunomiya City.<br>エ the LRT, self-driving buses, and the Linear Chuo Shinkansen will be created by the same person.</span>") +
 askline("(1)(2) それぞれ、ア〜エに1つずつ ○× をつける。") +
 link(7, [("(1)ウ how different the LRT is from most streetcars", "LRT がふつうの路面電車とどうちがうか説明した", "It has a lower floor than most streetcars … no steps", "ほとんどの路面電車より床が低い…段差がない"),
          ("(2)イ can already use self-driving buses", "もう自動運転バスを使える", "They are already used in some areas.", "もういくつかの地域で使われている")]) +
 bub("(1) Taiga は「床が低い・段差がない」と<b>ふつうの路面電車とのちがい</b>を説明している。(2) are used（使われている）→ can use（使える）の言いかえ。") +
 ans("(1) ウ　(2) イ") +
 ox([("(1) ア", "Lisa はリニアに乗って目的を学んだ", "×", "ない", "リニアはまだ乗れない（調べただけ）"), ("(1) イ", "Chiaki は自動運転バスに乗った", "×", "ない", "Chiaki は調べただけ"),
     ("(1) ウ", "Taiga は LRT とふつうの路面電車のちがいを説明した", "○", "○", "a lower floor than most streetcars"), ("(1) エ", "新しい交通機関はまだ高いと気づいた", "×", "ない", "値段の話は出ない"),
     ("(2) ア", "地震のときにリニアが使われる", "×", "話", "地震はバスの係の人の話"), ("(2) イ", "もう自動運転バスを使える地域がある", "○", "○", "already used in some areas"),
     ("(2) ウ", "LRT は小学校の生徒のために作られた", "×", "ない", "小学校は開校した話だけ"), ("(2) エ", "3つとも同じ人が作る", "×", "ない", "そうは言っていない")]) +
 miss("(2) ア：earthquake は本文3（バス）の言葉。<b>どの乗り物の話か</b>を取りちがえない。"))

q8 = qcard(2, "問8", "4点", "会話の（　）に3語以上の英語を書く（I wish）",
 prob("次は、後日の Lisa と Taiga の会話です。自然な流れになるように、（　）に適切な3語以上の英語を書きなさい。<br>"
      "<span class='en'>Lisa: It was interesting to know that there are new kinds of public transportation in Japan.<br>"
      "Taiga: Yeah, are there any new kinds of public transportation you want to take?<br>"
      "Lisa: I wish（　　　）the Linear Chuo Shinkansen right now.<br>"
      "Taiga: That would be nice. But some people say that we need to wait several years for it to begin operation.</span>") +
 askline("「今すぐリニアに<b>乗れたらいいのに</b>」（でも何年も待つ必要がある）。") +
 link(8, [("I wish（　）the Linear … right now.", "今すぐリニアに（　）", "we need to wait several years", "何年も待つ必要がある（＝今は乗れない）", "←", "空欄", "Taiga の返事")]) +
 kata(["I wish ___I could take___ the Linear Chuo Shinkansen right now."],
      [("I could take（the Linear …）", "（リニアに）乗れたらいいのに"), ("I could ride（the Linear …）", "（リニアに）乗れたらいいのに")],
      note="I wish のあとは「主語＋過去形」（今はできないことへの願い）。can → could。") +
 grp(ans("I could take", "I could ride なども可"),
     touan("この形で書けば4点", "I wish（ <span class='fill'>I could take</span> ）the Linear Chuo Shinkansen right now.　<span class='wc'>I(1) could(2) take(3)＝3語</span>")) +
 gen([("I can take", "I could take", "I wish のあとは過去形（can → could）"), ("to take", "I could take", "I wish のあとは「主語＋動詞」"), ("I could take to", "I could take", "take のあとにすぐ乗り物")]))

D2 = dict(n=2, title="新しい公共交通機関についての会話", pt="32点", head=ASK2 + W2 + P2, qs=[q1, q2, q3, q4, q5, q6, q7, q8])
