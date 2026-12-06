# -*- coding: utf-8 -*-
from core import *

ASK4 = asklist([
    (1, "Let's do it. の do it は何をさすか（日本語で）", "直前の Lisa の提案 Why don't we ～?"),
    (2, "Taiga said that the LRT … に続く文（本文2）", "about twenty stops の文"),
    (3, "年表の ① 人口が増え始めた年 ② 小学校が開校した年", "for three years until 2018 ／ two years before"),
    (4, "〔 change / lives / will / how / our 〕の並べかえ", "seeing のあと → how ＋ 主語 ＋ 動詞"),
    (5, "本文3と合う文を1つ選ぶ", "already used in some areas"),
    (6, "空欄 A に入る質問（ア〜エ）", "Chiaki の Now I understand why it is needed."),
    (7, "後日の会話の（　）に3語以上", "Lisa の答え I want to take it"),
])

W4 = words([
    ("streetcar", "ストリートカー", "路面電車"), ("noise", "ノイズ", "騒音"), ("public transportation", "パブリック トランスポテイション", "公共交通機関"),
    ("self-driving bus", "セルフドライヴィング", "自動運転バス"), ("do research on ～", "リサーチ", "～について調べる"), ("operation", "アペレイション", "営業・運行"),
    ("stop", "スタップ", "停留所"), ("extend", "イクステンド", "延長する"), ("population", "パピュレイション", "人口"),
    ("grow", "グロウ", "増える"), ("until ～", "アンティル", "～まで"), ("technology", "テクナロヂィ", "科学技術"),
    ("look forward to ～ing", "フォーワァド", "～を楽しみに待つ"), ("instead of ～", "インステッド", "～の代わりに"), ("emergency", "イマーヂェンスィ", "非常事態"),
    ("elderly", "エルダリィ", "年配の"), ("necessary", "ネセセリィ", "必要な"), ("purpose", "パーパス", "目的"),
])

def S(en, ja, spk):
    return sl(en, ja, spk=spk)

P4 = passage("本文（Taiga・Chiaki・Lisa の会話）",
 para("本文1：教室で（LRT の話）") +
 S("I went to Utsunomiya City / with my family / last week.", "宇都宮市に行ったよ / 家族と / 先週。", "Taiga") +
 S("That's nice. / How was it?", "いいね。 / どうだった？", "Chiaki") +
 S("It was very good / and I ate gyoza there. / They were very delicious.", "とてもよかったよ、 / そこでぎょうざを食べたんだ。 / すごくおいしかった。", "Taiga") +
 S("After eating gyoza, / we took the LRT. / That's my favorite memory.", "ぎょうざを食べたあと、 / LRT に乗ったんだ。 / それが一番の思い出。", "Taiga") +
 S("The LRT? / What is that?", "LRT？ / それは何？", "Lisa") +
 S("The LRT is a kind of streetcar. / It has a lower floor than most streetcars, / and makes less noise.", "LRT は路面電車の一種だよ。 / ほとんどの路面電車より床が低くて、 / 音も小さいんだ。", "Taiga") +
 S("It is not difficult to get on the LRT / because there are no steps.", "LRT に乗るのはむずかしくないよ / 段差がないから。", "Taiga") +
 S("Wow, / I want to take it, too.", "わあ、 / 私も乗りたい。", "Chiaki") +
 S("Me too. / The news I watched last night said / that there are other new kinds of public transportation.", "私も。 / 昨夜見たニュースで言っていたよ / ほかにも新しい種類の公共交通機関があるって。", "Lisa") +
 S("I heard / there are plans for self-driving buses / in Japan.", "聞いたよ / 自動運転バスの計画があるって / 日本で。", "Chiaki") +
 S("[[1:Why don't we]] / [[1:{{do research on new kinds of public transportation}}?]]", "～しない？ / 新しい種類の公共交通機関について調べる。", "Lisa") +
 S("That sounds good. / [[1:Let's do it.]]", "いいね。 / そうしよう。", "Taiga") +
 para("本文2：次の日（Taiga が LRT について）") +
 S("I've done some research / on the LRT in Utsunomiya City. / The LRT began operation in 2023.", "調べてきたよ / 宇都宮市の LRT について。 / LRT は2023年に営業を始めたんだ。", "Taiga") +
 S("So, the LRT is quite new! / Tell me more about it.", "じゃあ、LRT はかなり新しいんだね！ / もっと教えて。", "Lisa") +
 S("[[2:The company set up about twenty stops for the LRT.]] / [[2:Now, it has become easier for people]] / [[2:to go to Utsunomiya Station or other famous places]] / in the city.", "会社は LRT の停留所を約20か所作ったよ。 / 今では、人々にとって楽になったんだ / 宇都宮駅やほかの有名な場所へ行くのが / 市内の。", "Taiga") +
 S("The company plans to extend the LRT. / It plans to begin operation of the extended line / around 2030.", "会社は LRT を延長する計画だよ。 / 延長した線の運行を始める予定なんだ / 2030年ごろに。", "Taiga") +
 S("I see. / By the way, / has the population of Utsunomiya City grown / because of the LRT?", "なるほど。 / ところで、 / 宇都宮市の人口は増えたの？ / LRT のおかげで。", "Chiaki") +
 S("Yes. / Actually, / [[3:the population of Utsunomiya City continued to grow]] / [[3:{{for three years until 2018}}.]]", "うん。 / 実は、 / 宇都宮市の人口は増え続けたんだ / 2018年までの3年間。", "Taiga") +
 S("For three years!", "3年間も！", "Lisa") +
 S("The company showed the LRT plan / in 2016. / People were happy to hear of it, / and some of them decided to live / in the LRT service area.", "会社は LRT の計画を発表したんだ / 2016年に。 / 人々はそれを聞いて喜んで、 / 住むことに決めた人もいたよ / LRT が通る地域に。", "Taiga") +
 S("[[3:A new elementary school opened]] / [[3:{{two years before}} the LRT began operation,]] / too.", "新しい小学校も開校したよ / LRT が営業を始める2年前に、 / それも。", "Taiga") +
 S("That's amazing! / I think / that the LRT has brought many changes / to people and the city.", "すごいね！ / 思うよ / LRT はたくさんの変化をもたらしたって / 人々と市に。", "Lisa") +
 para("本文3：Chiaki が自動運転バスについて") +
 S("I did some research / on self-driving buses in Japan. / [[5:They are {{already used}} in some areas.]]", "調べたよ / 日本の自動運転バスについて。 / もういくつかの地域で使われているの。", "Chiaki") +
 S("Oh, really? / I'm surprised / that there are areas / which already have those buses in operation.", "え、本当？ / おどろいたよ / 地域があるなんて / もうそのバスが運行している。", "Taiga") +
 S("Technology is always improving, / isn't it? / [[4:I'm looking forward to seeing〔 change ／ lives ／ will ／ how ／ our 〕]] / [[4:in the future.]]", "科学技術はいつも進歩しているよね？ / 楽しみだよ / 私たちの生活がどう変わるのかを見るのが / 将来。", "Taiga") +
 S("That's true. / But why are those buses running / in the area?", "そうだね。 / でも、なぜそのバスは走っているの / その地域で？", "Lisa") +
 S("I think / there are not enough bus drivers.", "思うよ / バスの運転手が足りないんだって。", "Taiga") +
 S("Yeah, / that's why self-driving buses are used. / Instead of a bus driver, / a staff member rides the bus.", "そう、 / だから自動運転バスが使われるの。 / 運転手の代わりに、 / 係の人がバスに乗るの。", "Chiaki") +
 S("The staff member is on the bus / for emergencies. / If something happens, / such as an earthquake, / the staff member will control the bus / by using something like a video game controller.", "係の人はバスに乗っているの / 非常事態のために。 / 何かが起きたら、 / 地震のような、 / 係の人がバスを動かすの / ゲームのコントローラーのようなものを使って。", "Chiaki") +
 S("In the future, / when self-driving technology is fully developed, / drivers or staff members won't need to be on the bus. / However, / it may take time / to develop such self-driving technology.", "将来、 / 自動運転の技術が完全にできたら、 / 運転手も係の人もバスに乗らなくてよくなるの。 / でも、 / 時間がかかるかもしれない / そんな自動運転の技術を作るには。", "Chiaki") +
 S("By the way, / where are the self-driving buses running?", "ところで、 / 自動運転バスはどこを走っているの？", "Taiga") +
 S("They are running in areas / with a large elderly population. / Some people say / they are happy to have a bus stop near their homes. / The buses are needed for their daily lives.", "地域を走っているの / お年寄りが多い。 / 言う人もいるよ / 家の近くにバス停があってうれしいって。 / バスは毎日の生活に必要なの。", "Chiaki") +
 para("本文4：Lisa の考え（リニア中央新幹線）") +
 S("I did a little research / on the Linear Chuo Shinkansen.", "少し調べたよ / リニア中央新幹線について。", "Lisa") +
 S("I heard about it on the news. / It's faster than the Shinkansen, isn't it? / But we already have the Shinkansen, / and it's useful.", "ニュースで聞いたよ。 / 新幹線より速いんだよね？ / でも、もう新幹線があるし、 / 便利だよ。", "Taiga") +
 S("Yes, it is. / [[6:【 A 】]]", "うん、そうだね。 / 【A】", "Chiaki") +
 S("[[6:Well, the Tokaido Shinkansen already runs]] / [[6:through Tokyo, Nagoya, and Osaka.]] / [[6:But developing the Linear Chuo Shinkansen]] / [[6:will bring faster and more stable passenger transport]] / between those big cities.", "ええと、東海道新幹線はもう走っているよね / 東京・名古屋・大阪を。 / でもリニア中央新幹線を作ると / もっと速くて安定した旅客輸送ができるの / それらの大都市の間で。", "Lisa") +
 S("Some people say / that it will take only forty minutes / to get to Nagoya from Tokyo / by the Linear Chuo Shinkansen.", "言う人もいるよ / たった40分しかかからないって / 東京から名古屋へ行くのに / リニア中央新幹線で。", "Lisa") +
 S("Oh, I see. / [[6:Now I understand {{why it is needed}}.]] / Creating new kinds of public transportation / can really make our lives easier.", "ああ、なるほど。 / なぜ必要なのか、やっとわかったよ。 / 新しい種類の公共交通機関を作ることは / 私たちの生活を本当に楽にできるね。", "Chiaki") +
 S("Each new kind of public transportation / has its own purpose. / I hope / that new kinds of public transportation will be developed / to support different areas / and the people who use them.", "新しい公共交通機関には1つ1つ / それぞれの目的があるんだね。 / 願っているよ / 新しい種類の公共交通機関が作られることを / いろいろな地域を支えるために / そして使う人々を。", "Taiga") +
 '<div class="note2">〔注〕LRT 次世代型路面電車／streetcar 路面電車／noise 騒音／step 段差／public transportation 公共交通機関／self-driving bus 自動運転バス／do research on ～ ～について調べる／operation 営業／extend ～ ～を延長する／population 人口／LRT service area LRT が運行している地域／change 変化／technology 科学技術／look forward to ～ ～を楽しみに待つ／emergency 非常事態／fully 完全に／elderly 年配の／Linear Chuo Shinkansen リニア中央新幹線／fast and stable passenger transport 高速で安定的な旅客輸送／purpose 目的</div>')

q1 = qcard(4, "問1", "4点", "do it がさす内容を日本語で書く",
 prob("下線部 <span class='en'>Let's do it.</span> の do it は、どのようなことをさしていますか。日本語で書きなさい。") +
 askline("Taiga が「<b>それをしよう</b>」と言った「それ」は何か。") +
 link(1, [("Let's do it.", "それをしよう", "Why don't we do research on new kinds of public transportation?", "新しい種類の公共交通機関について調べない？", "←直前", "下線部", "本文")]) +
 bub("do it は<b>直前の提案</b>（Why don't we ～?＝～しない？）の <b>do research on ～</b> をさす。research＝調べること、public transportation＝公共交通機関。") +
 grp(ans("新しい種類の公共交通機関について調べること。"),
     touan("この形で書けば4点", "<span class='fill'>新しい種類の公共交通機関について調べること。</span>（文の終わりは「～こと。」）")) +
 gen([("LRT に乗ること", "新しい公共交通機関について調べること", "直前の文は Lisa の提案"), ("公共交通機関について調べること", "「新しい種類の」まで書く", "大事な言葉がぬけると減点"), ("調べましょう", "～調べること。", "「何をさすか」には「～こと」で答える")]))

q2 = qcard(4, "問2", "3点", "本文2と合う文の続きを選ぶ",
 prob("本文2の内容と合うように、次の英語に続く最も適切なものを、ア～エの中から一つ選びなさい。<br><span class='en'>Taiga said that the LRT<br>ア began operation because the population of Utsunomiya City grew.<br>イ was designed only for tourists coming to Utsunomiya City.<br>ウ has about twenty stops, and people can easily go to the station or famous places.<br>エ was made for students at the new elementary school.</span>") +
 askline("Taiga が LRT について言ったことに合うのはどれか。") +
 link(2, [("has about twenty stops … easily go to the station or famous places", "約20の停留所、駅や有名な場所へ楽に行ける", "set up about twenty stops … easier … to go to Utsunomiya Station or other famous places", "約20か所の停留所 … 宇都宮駅や有名な場所へ行くのが楽に", "＝", "選択肢ウ", "本文")]) +
 bub("選択肢のキーワード（twenty stops / station / famous places）を本文でさがすと、<b>同じ語が並んだ文</b>がある。easier（より楽に）→ easily（楽に）の言いかえ。") +
 ans("ウ") +
 ox([("ア", "人口が増えたので営業を始めた", "×", "逆", "LRT の計画を聞いて人が住むようになった（原因と結果が逆）"),
     ("イ", "観光客のためだけに作られた", "×", "ない", "only for tourists とは言っていない"),
     ("ウ", "約20の停留所があり、駅や有名な場所へ楽に行ける", "○", "○", "about twenty stops … easier to go to …"),
     ("エ", "新しい小学校の生徒のために作られた", "×", "ない", "小学校は開校した話だけ")]) +
 miss("ア：because の向きに注意。人口が増えたのは LRT の<b>計画が発表された</b>から。"))

q3 = qcard(4, "問3", "4点", "年表の年を計算する",
 prob("本文2の内容と合うように、次の年表内の①と②にあてはまる数字の組み合わせとして正しいものを、ア～エの中から一つ選びなさい。<br>"
      "① 宇都宮市の人口が増え始める。　② 新しい小学校が開校する。　2023 LRT が開業する。　2030頃 LRT の延長部分の運行が始まる予定。<br>"
      "ア ①2016 ②2021　イ ①2018 ②2020　ウ ①2016 ②2020　エ ①2018 ②2021") +
 askline("① 人口が<b>増え始めた</b>年　② 小学校が<b>開校した</b>年 を計算する。") +
 link(3, [("① 人口が増え始める", "", "continued to grow for three years until 2018", "2018年までの3年間増え続けた", "→", "年表", "本文"),
          ("② 新しい小学校が開校する", "", "two years before the LRT began operation（2023）", "LRT 開業（2023年）の2年前", "→", "年表", "本文")]) +
 steps([("① until 2018 ＝ 2018年まで。3年間 → <b>2016・2017・2018</b> → 増え始めたのは<b>2016年</b>（LRT の計画発表と同じ年）。", ""),
        ("② LRT 開業は2023年。その <b>two years before</b>（2年前）→ 2023 − 2 ＝ <b>2021年</b>。", "")], cap="計算のしかた") +
 ans("ア") +
 miss("① 2018 − 3 ＝ 2015 としない。「3年間」は 2016・2017・2018 の3つ。本文の「2016年に計画を発表」とも合う。"))

q4 = qcard(4, "問4", "4点", "語を並べかえる（間接疑問）",
 prob("〔 change / lives / will / how / our 〕内のすべての語を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>I'm looking forward to seeing〔　　　　〕in the future.</span>") +
 askline("「将来、<b>私たちの生活がどう変わるのか</b>を見るのが楽しみ」の文にする。") +
 steps([("seeing（見ること）の目的語に「どう～か」→ <b>how</b> から始める。", chunks([("how", "① どのように", 4), ("our lives", "② 私たちの生活が", 1), ("will change", "③ 変わるのか", 2)])),
        "how のあとは<b>ふつうの文の順</b>（主語 → 動詞）：our lives ＋ will change。",
        "疑問文の順（how will our lives change）にしない。"]) +
 grp(ans("how our lives will change"),
     touan("この形で書けば4点", "I'm looking forward to seeing（ <span class='fill'>how our lives will change</span> ）in the future.")) +
 miss("× how will our lives change（文の途中に入る疑問詞のあとは「主語＋動詞」の順）"))

q5 = qcard(4, "問5", "3点", "本文3と合う文を1つ選ぶ",
 prob("本文3の内容と合うものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア People in some areas of Japan can already use self-driving buses.<br>イ In some areas of Japan, self-driving buses are used because the area is not large.<br>ウ Self-driving buses will be developed because of many elderly people's help.<br>エ Elderly people will drive buses because there are not enough bus drivers.</span>") +
 askline("ア〜エに1つずつ ○× をつける。") +
 link(5, [("can already use self-driving buses", "もう自動運転バスを使える", "They are already used in some areas.", "もういくつかの地域で使われている", "＝", "選択肢ア", "本文")]) +
 bub("「使われている（are used）」を、人が主語の「<b>使える（can use）</b>」に言いかえている。") +
 ans("ア") +
 ox([("ア", "日本のいくつかの地域ではもう自動運転バスを使える", "○", "○", "already used in some areas"),
     ("イ", "地域が広くないので使われている", "×", "ない", "理由は運転手が足りないから"),
     ("ウ", "お年寄りの助けで開発される", "×", "ない", "そうは言っていない"),
     ("エ", "運転手が足りないのでお年寄りが運転する", "×", "人", "運転手の代わりに乗るのは係の人")]) +
 miss("エ：not enough bus drivers は本文にあるが、運転するのはお年寄りではない。"))

q6 = qcard(4, "問6", "3点", "空欄に入る質問を選ぶ",
 prob("空欄 A にあてはまる最も適切なものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア Which is the Linear Chuo Shinkansen?　イ How does the Linear Chuo Shinkansen run?<br>ウ Where is the Linear Chuo Shinkansen in Japan?　エ Why is the Linear Chuo Shinkansen necessary?</span>") +
 askline("Chiaki の質問【A】に、Lisa が何を答えているか。") +
 link(6, [("【 A 】（Chiaki の質問）", "", "But developing … will bring faster and more stable passenger transport", "でもリニアを作ると、もっと速くて安定した輸送ができる", "→答え", "空欄", "Lisa"),
          ("【 A 】", "", "Now I understand why it is needed.", "なぜ必要なのかわかった", "→", "空欄", "Chiaki")]) +
 bub("Taiga「もう新幹線があって便利」→ Chiaki「<b>なぜ</b>リニアが<b>必要</b>なの？」→ Lisa が<b>理由</b>を答える → Chiaki「<b>なぜ必要なのか</b>わかった」。necessary＝needed。") +
 ans("エ") +
 ox([("ア", "どれがリニア中央新幹線？", "×", "話", "Lisa は「どれか」を答えていない"), ("イ", "リニアはどうやって走るの？", "×", "話", "走るしくみの話はない"),
     ("ウ", "リニアは日本のどこにあるの？", "×", "話", "場所を聞く文ではない"), ("エ", "なぜリニアは必要なの？", "○", "○", "why it is needed（必要な理由）")]) +
 miss("Tokyo, Nagoya, Osaka が出てくるからウ（どこ）、にしない。Chiaki の最後の言葉 <b>why it is needed</b> が決め手。"))

q7 = qcard(4, "問7", "4点", "会話の（　）に3語以上の英語を書く",
 prob("次は、後日の Lisa と Taiga の会話です。自然な流れになるように、（　）に適切な3語以上の英語を書きなさい。<br>"
      "<span class='en'>Lisa: We enjoyed talking about new kinds of public transportation in Japan a few days ago.<br>"
      "Taiga: Yes. Which new kinds of public transportation（　　　）to take?<br>"
      "Lisa: The Linear Chuo Shinkansen! I want to take it someday.</span>") +
 askline("Lisa の答え「<b>乗りたい</b>（I want to take it）」に合う質問を作る。") +
 link(7, [("Which … （　）to take?", "どの交通機関に（　）乗る？", "I want to take it someday.", "いつか乗りたい", "←答え", "質問", "Lisa の答え")]) +
 kata(["Which new kinds of public transportation ___do you want___ to take?"],
      [("do you want（to take）", "あなたは（乗り）たいですか"), ("would you like（to take）", "あなたは（乗り）たいですか（ていねい）")],
      note="答えが I want to ～ なので、質問も want を使う。Which ～ のあとは疑問文の順（do you want）。") +
 grp(ans("do you want", "would you like も可"),
     touan("この形で書けば4点", "Which new kinds of public transportation（ <span class='fill'>do you want</span> ）to take?　<span class='wc'>do(1) you(2) want(3)＝3語</span>")) +
 gen([("you want", "do you want", "疑問文なので do が必要（2語では足りない）"), ("do you want to", "do you want", "後ろに to take がもうある"), ("are you want", "do you want", "want は一般動詞 → do")]))

D4 = dict(n=4, title="新しい公共交通機関についての会話", pt="25点", head=ASK4 + W4 + P4, qs=[q1, q2, q3, q4, q5, q6, q7])
