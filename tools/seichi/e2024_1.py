# -*- coding: utf-8 -*-
# 2024年度 正智深谷 単願・第1回 英語
from seigen import sl, table, oxtable, cards, mk
from e2026_1 import ch, three

META = dict(year=2024, kai="第1回（単願）", subj="英語", chip="中3 英語",
    lead="この1冊だけで、本番の問題と答えの理由がわかるようにしています。英文はかたまりごとに区切り、すぐ下にその部分の日本語訳をつけました。答えの根拠は<span class='mk'>薄い黄色のマーカー</span>、答えの語は<span class='r'>赤</span>で示しています。",
    lead2="例題（本番の問題）の解説を読んだら、すぐ下の「練習」を解きましょう。練習の答えは点線の下にあります。解いてから見ること。")
MADE = "※練習用に作成した問題です。"
def P(q, hint, a, exp): return dict(q=q, hint=hint, a=a, exp=exp, made=MADE)
def Q(no, ttl, ask, prob, fig, ans, steps, terms, miss, prac):
    return dict(no=no, ttl=ttl, ask=ask, prob=prob, fig=fig, ans=ans, steps=steps, terms=terms, miss=miss, prac=prac)
def bq(no, ttl, ask, en, choices, ans, fig, steps, terms, miss, prac):
    return Q(no, ttl, ask, f"{en}{ch(choices)}", fig, ans, steps, terms, miss, prac)

A = dict(id="大問A", title="発音（下線部の発音が同じもの）", qs=[
 Q("(1)", "food の oo と同じ音", "f<u>oo</u>d（フード・長いウー）と同じ音。", "f<u>oo</u>d　① c<u>oo</u>k　② l<u>oo</u>k　③ n<u>oo</u>n　④ b<u>oo</u>k",
   table(["語", "読み", "oo", ""], [["food", "フード", "ウー（長い）", ""], ["① cook", "クック", "ウ（短い）", "x:×"], ["② look", "ルック", "ウ", "x:×"], ["③ noon", "ヌーン", "ウー", "o:○"], ["④ book", "ブック", "ウ", "x:×"]]), "③", ["food は長い「ウー」。", "noon も「ウー」→ ③。"], ["noon…正午"], ["× book・cook・look は短い「ウ」"],
   P("下線部の発音が m<u>oo</u>n と同じものは？　① s<u>oo</u>n　② g<u>oo</u>d　③ f<u>oo</u>t", "moon＝ムーン。", "①", "soon＝スーン。")),
 Q("(2)", "library の i と同じ音", "l<u>i</u>brary（ライブラリ）の i と同じ音。", "l<u>i</u>brary　① v<u>i</u>sit　② s<u>i</u>t　③ wr<u>i</u>te　④ l<u>i</u>ttle",
   table(["語", "読み", "i", ""], [["library", "ライブラリ", "アイ", ""], ["① visit", "ヴィズィット", "イ", "x:×"], ["② sit", "スィット", "イ", "x:×"], ["③ write", "ライト", "アイ", "o:○"], ["④ little", "リトル", "イ", "x:×"]]), "③", ["library＝アイ。write＝ライト → ③。"], ["write…書く"], ["× little → イ"],
   P("下線部の発音が t<u>i</u>me と同じものは？　① f<u>i</u>ve　② f<u>i</u>sh　③ b<u>i</u>g", "time＝タイム。", "①", "five＝ファイヴ。")),
])

B = dict(id="大問B", title="適語（句）選択", qs=[
 bq("(1)", "during ＋ 名詞", "「夏休みの間に中国を訪れた」。", "Last year, I visited China (　) the summer vacation.", "① while　② during　③ if　④ that", "② during", table(["語", "後ろ"], [["{{during}}", "{{名詞（the summer vacation）}}"], ["while", "主語＋動詞"]]), ["後ろが名詞のかたまり → during。"], ["during…〜の間に"], ["× while → 後ろに文が必要"], P("I slept (　) the movie.　① during　② while", "後ろは名詞。", "① during", "")),
 bq("(2)", "enjoy 〜ing", "「友達とテニスをして楽しんだ」。", "He enjoyed (　) tennis with his friend.", "① to play　② played　③ has played　④ playing", "④ playing", cards(["enjoyed", "{{playing}}"], "c1"), ["enjoy のあと → 〜ing。"], ["enjoy 〜ing"], ["× to play → enjoy to 〜 とは言わない"], P("We enjoyed (　) songs.　① singing　② to sing", "", "① singing", "")),
 bq("(3)", "最上級 of all", "「私たちみんなの中でいちばん一生けんめい勉強した」。", "He studied hardest (　) us all.", "① in　② of　③ that　④ as", "② of", table(["後ろ", "前置詞"], [["複数・all", "{{of}}"], ["場所・集団", "in"]]), ["us all（みんな）→ of。"], ["of all…すべての中で"], ["× in → in my class など場所・集団"], P("Ken is the tallest (　) the five.　① of　② in", "数・複数。", "① of", "")),
 bq("(4)", "名詞を前から説明する 〜ing", "「踊っているあの男の子」。", "Do you know that (　) boy?", "① dancing　② to dance　③ danced　④ is danced", "① dancing", cards(["that", "{{dancing}}", "boy"], "c1"), ["1語で名詞を説明 → 名詞の前に 〜ing。"], ["dancing boy…踊っている男の子"], ["× danced → 「踊られた」になる"], P("Look at the (　) baby.　① sleeping　② slept", "眠っている赤ちゃん。", "① sleeping", "")),
 bq("(5)", "Must I 〜? — No, you need not.", "答えが「いいえ、その必要はありません」になる質問。", "“(　) I clean the room now?” — “No, you need not.”", "① May　② Will　③ Must　④ Can", "③ Must", table(["質問", "No の答え"], [["{{Must I 〜?}}", "{{No, you need not. / don't have to.}}"], ["May I 〜?", "No, you may not."]]), ["need not（必要ない）で答える質問 → Must。"], ["must…しなければならない"], ["× May → No, you may not."], P("“(　) I go now?” “No, you don't have to.”　① Must　② May", "", "① Must", "")),
])

C = dict(id="大問C", title="書きかえ（同じ意味の文）", qs=[
 bq("(1)", "could ＝ was able to", "could play と同じ意味。", "He could play the piano well when he was young.<br>He (　) play the piano well when he was young.", "① was able to　② had to　③ did　④ might", "① was able to", cards(["could"], "c1") + '<span class="arrow">＝</span>' + cards(["{{was able to}}"], "c2"), ["can ＝ be able to、could ＝ was able to。"], ["be able to…〜できる"], ["× had to → 〜しなければならなかった"], P("She can swim. ＝ She (　) swim.　① is able to　② has to", "", "① is able to", "")),
 bq("(2)", "the way to ＝ how to get to", "「駅への道」＝「駅への行き方」。", "Will you tell me the way to the station?<br>Will you tell me (　) get to the station?", "① what to　② where to　③ how to　④ when to", "③ how to", cards(["the way to"], "c1") + '<span class="arrow">＝</span>' + cards(["{{how to}} get to"], "c2"), ["how to 〜＝〜のしかた。"], ["how to…〜のしかた"], ["× where to → どこへ〜すべきか"], P("Tell me how to cook it. ＝ Tell me (　) to cook it.　① the way　② what", "", "① the way", "")),
 bq("(3)", "whose roof ＝ with a roof", "「屋根が青い家」＝「青い屋根のある家」。", "He lived in a house whose roof is blue.<br>He lived in a house (　) a blue roof.", "① in　② on　③ for　④ with", "④ with", cards(["a house", "{{with}}", "a blue roof"], "c1"), ["with ＝ 〜のある・〜を持った。"], ["with…〜のある"], ["× in"], P("a girl whose hair is long ＝ a girl (　) long hair　① with　② on", "", "① with", "")),
 bq("(4)", "not as 〜 as ＝ 比較級 than", "「私の時計は彼の時計ほど高くない」＝「彼の時計は私のより高い」。", "My watch is not as expensive as his watch.<br>His watch is (　) my watch.", "① as expensive as　② more expensive than　③ the most expensive in　④ not as expensive as", "② more expensive than",
    cards(["My watch < His watch"], "c1") + '<br>' + cards(["His watch is {{more expensive than}} mine"], "c2"), ["主語が入れかわる → 比較級。", "expensive → more expensive than。"], ["not as 〜 as…ほど〜ない"], ["× as expensive as → 同じになってしまう"], P("Tom isn't as tall as Ken. ＝ Ken is (　) Tom.　① taller than　② as tall as", "", "① taller than", "")),
 bq("(5)", "tell 人 to 〜", "「ボブは私に『ドアを閉めて』と言った」。", "Bob said to me, “Close the door.”<br>Bob told me (　) the door.", "① close　② closing　③ closed　④ to close", "④ to close", cards(["told me", "{{to close}}"], "c1"), ["命令文の言いかえ → tell 人 to 〜。"], ["tell 人 to 〜…人に〜するように言う"], ["× close → to が必要"], P("Mom said to me, “Study.” ＝ Mom told me (　).　① to study　② study", "", "① to study", "")),
])

DSEL = "① That's good to hear.　② No, thank you.　③ What can I do?　④ Can I help you?　⑤ You got it.　⑥ What happened to you?　⑦ What about food?　⑧ What time is the airplane leaving?"
D_PASS = ('<div class="passage"><div class="cap">本文（空港の会話）とスラッシュ訳</div>'
 + sl("The airplane can't fly today / because of the typhoon.", "今日は飛行機が飛べません / 台風のため", "A")
 + sl("Oh, that's not good! / ( 13 )", "ああ、困った / {{どうすればいい？}}", "B")
 + sl("I really need to go tomorrow. / ( 14 )", "どうしても明日行かないと / {{飛行機は何時に出る？}}", "B")
 + sl("The next airplane goes up in the sky / at 10 in the morning.", "次の飛行機は飛び立ちます / 朝10時に", "A")
 + sl("( 15 ) / I put you on the 10 a.m. airplane.", "{{わかりました}} / 10時の便に入れました", "A")
 + sl("( 16 ) / I'm hungry.", "{{食事は？}} / おなかがすいた", "B")
 + sl("We will give you a meal ticket.", "食事券をさしあげます", "A")
 + sl("( 17 ) / Thank you for helping me.", "{{それはよかった}} / 助けてくれてありがとう", "B") + '</div>')
def dq(no, ttl, ask, around, ans, fig, steps, terms, miss, prac):
    return Q(no, ttl, ask, f"{around}<br><span class='small'>{DSEL}</span>", fig, ans, steps, terms, miss, prac)

D = dict(id="大問D", title="会話文（飛行機の欠航）", passage=D_PASS, qs=[
 dq("13", "困ったときの質問", "「困った！（13）」", "B：Oh, that's not good! ( 13 )<br>A：We have two choices for you.", "③ What can I do?", three("何を聞いた？", "Aが[[two choices]]（2つの選択肢）を説明", "どうすればいい？ → ③"), ["Aは選択肢を説明 → Bは「どうすればいい？」→ ③。"], ["choice…選択肢"], ["× ⑥ → 何があったかはもう聞いた"], P("A: The train stopped.<br>B: Oh no! (　)<br>A: You can take a bus.　① What can I do?　② That's good.", "", "①", "")),
 dq("14", "出発時刻をたずねる", "「明日どうしても行きたい。（14）」", "B：I really need to go tomorrow. ( 14 )<br>A：The next airplane goes up in the sky at 10 in the morning.", "⑧ What time is the airplane leaving?", three("何を聞いた？", "Aが[[at 10 in the morning]]（時刻）を答えた", "何時に出る？ → ⑧"), ["答えが時刻 → What time 〜? → ⑧。"], ["leave…出発する"], ["× ⑦ → 食事の話はあと"], P("A: (　)<br>B: At 3 p.m.　① What time does the bus leave?　② Where is it?", "", "①", "")),
 dq("15", "わかりました", "「10時の便に入れて」への返事。", "B：Please put me on the airplane for 10 a.m. tomorrow.<br>A：( 15 ) I put you on the 10 a.m. airplane for tomorrow.", "⑤ You got it.", three("何と答えた？", "たのまれて → [[I put you on …]]（入れました）", "わかりました → ⑤"), ["たのみを引き受ける → You got it. → ⑤。"], ["You got it.…了解・承知しました"], ["× ② → 断っていない"], P("A: A coffee, please.<br>B: (　) Here you are.　① You got it.　② No, thank you.", "", "①", "")),
 dq("16", "食事は？", "「（16）おなかがすいた」", "B：( 16 ) I'm hungry.<br>A：We will give you a meal ticket.", "⑦ What about food?", three("何と言った？", "[[I'm hungry]]／Aが[[meal ticket]]", "食事は？ → ⑦"), ["おなかがすいた → 食事は？ → ⑦。"], ["meal…食事"], ["× ④ → お店の人の言葉"], P("A: (　) I'm thirsty.　① What about drinks?　② What time is it?", "", "①", "")),
 dq("17", "それはよかった", "食事券がもらえると聞いて。", "A：You can use it to get free food at the hotel.<br>B：( 17 ) Thank you for helping me.", "① That's good to hear.", three("何と言った？", "無料で食事 → [[Thank you]]", "それはよかった → ①"), ["良い知らせへの返事 → ①。"], ["That's good to hear.…それを聞いてよかった"], ["× ② No, thank you. → 断ってしまう"], P("A: You won the prize!<br>B: (　)　① That's good to hear!　② What can I do?", "", "①", "")),
])

def eq(no, jp, en, words, ans, fig, steps, terms, miss, prac):
    return Q(no, jp, f"「{jp}」で、（　）の中の4番目の語（句）。", f"{jp}<br>{en}<br>{words}", fig, ans, steps, terms, miss, prac)

E = dict(id="大問E", title="並べかえ（4番目の語）", intro='<div class="intro"><div class="cap">並べかえの手順</div>①文の種類 → ②主語 → ③動詞のかたまり → ④何を・だれに → ⑤時・場所 → ⑥残りの語。</div>', qs=[
 eq("(1)", "私は彼女が手に何を持っているのか分かりませんでした。", "I (　) in her hands.", "① know　② had　③ didn't　④ she　⑤ what", "④ she", cards(["③ didn't", "① know"], "c1") + cards(["⑤ what", "{{④ she}}", "② had"], "c2"), ["I didn't know ＋ what she had（間接疑問）。", "4番目は she。"], ["間接疑問…疑問詞＋主語＋動詞"], ["× what did she have"], P("彼がどこに行ったか知らない。<br>I don't know (① went ② he ③ where). 2番目は？", "where he went。", "② he", "")),
 eq("(2)", "どんな本が一番好きですか。", "What (　) like best?", "① you　② do　③ books　④ of　⑤ kind", "② do", cards(["⑤ kind", "④ of", "③ books"], "c1") + cards(["{{② do}}", "① you"], "c2"), ["What kind of books（どんな種類の本）＋ do you like。", "4番目は do。"], ["what kind of 〜…どんな種類の〜"], ["× What books kind"], P("どんなスポーツが好き？<br>What (① sports ② kind ③ of ④ do) you like? 3番目は？", "kind of sports do。", "① sports", "")),
 eq("(3)", "ミルクはバターやチーズを作るのに使われる。", "Milk (　) and cheese.", "① butter　② for　③ is　④ making　⑤ used", "④ making", cards(["③ is", "⑤ used"], "c1") + cards(["② for", "{{④ making}}", "① butter"], "c2"), ["受け身 is used ＋ for 〜ing（〜するために）。", "4番目は making。"], ["be used for 〜ing…〜するのに使われる"], ["× for make → 前置詞のあとは 〜ing"], P("このナイフは肉を切るのに使われる。<br>This knife (① used ② is ③ for ④ cutting) meat. 3番目は？", "", "③ for", "")),
 eq("(4)", "出て行くときにドアは開けたままにしておいてくれませんか。", "Will you (　) go out?", "① you　② the door　③ when　④ open　⑤ keep", "③ when", cards(["⑤ keep", "② the door", "④ open"], "c1") + cards(["{{③ when}}", "① you"], "c2"), ["keep ＋ もの ＋ 状態（open）。", "when you go out。4番目は when。"], ["keep A B…AをBのままにする"], ["× keep open the door"], P("窓を閉めたままにしておいて。<br>Please (① closed ② keep ③ the window). 2番目は？", "keep the window closed。", "③ the window", "")),
 eq("(5)", "私が買いたかった本はお店にありませんでした。", "(　) was not in the bookstore.", "① to　② wanted　③ buy　④ the book　⑤ I", "① to", cards(["④ The book"], "c1") + '<span class="arrow">←</span>' + cards(["⑤ I", "② wanted", "{{① to}}", "③ buy"], "c2"), ["主語：The book ← I wanted to buy。", "4番目は to。"], ["関係代名詞の省略"], ["× I wanted the book to buy"], P("私が読みたかった本 ＝ the book (① to ② I ③ wanted ④ read) 3番目は？", "", "① to", "")),
])

F_PASS = ('<div class="passage"><div class="cap">本文の要点とスラッシュ訳（トラ）</div>'
 + sl("Tigers are carnivores. [A] / This means / that they eat meat. [B]", "トラは肉食動物だ [A] / これは〜という意味 / 肉を食べる [B]")
 + sl("Their favorite meals include / deer, wild pigs, and other large animals. / [D] / [[This is about the weight of a medium-sized dog.]]", "好きな食べ物には〜がふくまれる / シカ、イノシシなど大きな動物 / [D] / これは中型犬の重さくらいだ")
 + sl("We need to remember / that every animal, including the tiger, / plays an important part in ( イ ).", "覚えておく必要がある / トラをふくむどの動物も / （イ）で大切な役わりをする")
 + sl("[[we need to work hard to protect them]]. / We can do this / by making sure their homes are safe", "トラを守るためにがんばる必要がある / これは〜によってできる / すみかを安全にすること")
 + sl("[[People have been hunting tigers]] / [[and taking over their homes]]", "人々はトラをかり続け / すみかをうばってきた") + '</div>')

F = dict(id="大問F", title="長文読解（説明文：トラ）", passage=F_PASS, qs=[
 Q("(1)", "文を入れる位置", "They can eat up to 50 pounds of meat at once. の位置。", "…Their favorite meals include deer, wild pigs, and other large animals. [D] This is about the weight of a medium-sized dog.<br>① A　② B　③ C　④ D",
   three("どこ？", "[D]のあと：[[This is about the weight of a medium-sized dog]]", "This＝50ポンド → D ④"), "④ [D]", ["This（これ）＝重さ → 前に重さの文が必要。", "50ポンドの肉 → [D]。"], ["pound…ポンド（重さ）"], ["× [B] → This の内容（重さ）とつながらない"], P("[A] He has a big dog. [B] It is as heavy as a child.「It weighs 30 kg.」はどこ？", "It is as heavy… の前。", "[B]", "")),
 Q("(2)", "文の並べかえ", "［ア］に入る4文の順番。", "ア For instance, the Siberian tiger has a thick fur … イ Each type is special … ウ On the other hand, the Bengal tiger has a lighter coat … エ There are different types of tigers …<br>① イ→ア→エ→ウ ② エ→ア→イ→ウ ③ イ→ウ→エ→ア ④ エ→イ→ア→ウ ⑤ ア→ウ→エ→イ ⑥ ア→イ→ウ→エ",
   cards(["エ 種類がある"], "c1") + '<span class="arrow">→</span>' + cards(["イ それぞれ特別"], "c2") + '<span class="arrow">→</span>' + cards(["ア たとえばシベリア"], "c3") + '<span class="arrow">→</span>' + cards(["ウ 一方ベンガル"], "c4"), "④", ["話題の紹介（エ）→ まとめ（イ）→ 例（For instance：ア）→ 対比（On the other hand：ウ）。"], ["for instance…たとえば"], ["× On the other hand を先に"], P("ア For example, dogs.　イ Some animals live with people.　ウ On the other hand, lions don't.　正しい順は？", "", "イ→ア→ウ", "")),
 Q("(3)", "空欄(イ)", "「どの動物も（イ）で大切な役わりをする」。", "every animal … plays an important part in (イ). Tigers help control the population of other animals and help the health of the environment<br>① keeping the balance of nature ② seeing the world as it is ③ finding a new way to survive ④ living with humans in peace",
   three("何に大切？", "[[control the population]]／[[health of the environment]]", "自然のバランス → ①"), "①", ["次の文：数を調整し、環境を健康に保つ。", "→ 自然のバランスを保つ ①。"], ["balance…つり合い"], ["× ④ → 人との共存は書いていない"], P("Bees help flowers grow. They play an important part in (　).　① nature　② cars", "", "① nature", "")),
 Q("(4)", "this の内容", "下線部(ウ) this。", "we need to work hard to protect them. We can do this by making sure their homes are safe …<br>① トラを捕まえる ② トラを保護すること ③ 数を制限 ④ 生態を知る",
   three("this＝？", "[[protect them]]（トラを守る）", "→ ②"), "②", ["直前の文の protect them。", "→ ②。"], ["protect…守る"], ["× ③ → 書いていない"], P("We should save water. We can do this by turning off the tap.　this＝？　① 水を節約すること", "", "①", "")),
 Q("(5)", "本文と合うもの", "本文の内容と一致するもの。", "① All tigers have the same stripe pattern. ② Tigers are in danger because people hunt them and destroy their homes. ③ Tigers are the biggest animal in the world. ④ Tigers like to live in large groups …",
   oxtable([["①", "同じしま", "×", "no two tigers have the same pattern"], ["②", "人がかり、すみかをこわす", "○", "[[hunting tigers and taking over their homes]]"], ["③", "世界最大の動物", "×", "ネコ科で最大"], ["④", "群れで生活", "×", "solitary（ひとりで）"]]), "②", ["○×表。→ ②。"], ["endangered…絶滅の危機"], ["× ③ → cat family の中で最大"], P("（本文）Pandas are in danger because forests are cut down.　合うのは？　① 森が切られて危険", "", "①", "")),
])

G_PASS = ('<div class="passage"><div class="cap">本文の要点とスラッシュ訳（夢）</div>'
 + sl("In REM sleep, / our brain is very ( イ ). / It's almost as busy / as when we're awake!", "レム睡眠では / 脳はとても（イ） / ほとんど同じくらいいそがしい / 起きているときと")
 + sl("Some people think / that dreams might be like ( ウ ). / If you dream about giving a speech, / [[it could help you feel less nervous]] / when you actually do it.", "〜と考える人もいる / 夢は（ウ）のようなもの / スピーチの夢を見ると / 緊張が少なくなるかもしれない / 実際にするとき")
 + sl("( エ ), / one artist was looking for / a special design", "（エ） / ある芸術家がさがしていた / 特別なデザインを")
 + sl("When she woke up, / [[she remembered dreaming about the design]]", "目がさめると / そのデザインの夢を見たことを思い出した") + '</div>')

G = dict(id="大問G", title="長文読解（説明文：夢）", passage=G_PASS, qs=[
 Q("(1)", "文の並べかえ", "［ア］に入る4文の順番。", "ア This is the stage when most dreams happen.　イ First, when we sleep, our brain doesn't turn off …　ウ Also, we have different stages of sleep, and one of them is called “REM sleep.”　エ REM stands for Rapid Eye Movement …<br>① イ→ア→エ→ウ ② ウ→エ→イ→ア ③ イ→ウ→エ→ア ④ ウ→イ→ア→エ ⑤ イ→エ→ウ→ア ⑥ ウ→ア→エ→イ",
   cards(["イ First"], "c1") + '<span class="arrow">→</span>' + cards(["ウ Also（REM）"], "c2") + '<span class="arrow">→</span>' + cards(["エ REMとは"], "c3") + '<span class="arrow">→</span>' + cards(["ア 夢が起こる段階"], "c4"), "③", ["First → Also の順。", "REM が出てから説明（エ）→ This is the stage（ア）。"], ["stand for…〜の略"], ["× エを先に → REM がまだ出ていない"], P("ア Then, add milk.　イ First, boil water.　ウ Finally, drink it.　正しい順は？", "", "イ→ア→ウ", "")),
 Q("(2)", "空欄(イ)", "「レム睡眠では脳はとても（イ）」。", "In REM sleep, our brain is very (イ). It's almost as busy as when we're awake!<br>① active ② strong ③ quiet ④ free", three("脳のようすは？", "[[almost as busy as when we're awake]]", "活発 → active ①"), "① active", ["次の文「起きているときと同じくらいいそがしい」→ active。"], ["active…活発な"], ["× ③ quiet → 反対"], P("The children were very (　). They ran and jumped.　① active　② quiet", "", "① active", "")),
 Q("(3)", "空欄(ウ)", "「夢は（ウ）のようなものかもしれない」。", "dreams might be like (ウ). If you dream about giving a speech, it could help you feel less nervous when you actually do it.<br>① books for children ② tests at school ③ help of others ④ practice for real life",
   three("何のようなもの？", "スピーチの夢 → [[実際にするとき緊張しない]]", "本番の練習 → ④"), "④", ["夢でスピーチ → 本番が楽 → 練習 → ④。"], ["practice…練習"], ["× ② → テストの話ではない"], P("Playing games can be like (　). You learn to think fast.　① training　② sleeping", "", "① training", "")),
 Q("(4)", "空欄(エ)", "「（エ）、ある芸術家が…」。", "Others believe dreams can help us solve problems … (エ), one artist was looking for a special design …<br>① However ② So ③ For example ④ Also", three("つなぎは？", "前：問題解決に役立つ → 後：[[芸術家の具体例]]", "たとえば → ③"), "③ For example", ["後ろは前の具体例 → For example。"], ["for example…たとえば"], ["× ① However → 反対ではない"], P("Some fruits are sour. (　), lemons are very sour.　① For example　② However", "", "①", "")),
 Q("(5)", "本文と合うもの", "本文の内容と一致するもの。", "① 意志の力で変えられる ② 過去の経験にのみ基づく ③ 夢は現実の世界で抱えている問題の解決に役立つことがある ④ 現実とは全く関係がない",
   oxtable([["①", "意志で変えられる", "×", "書いていない"], ["②", "過去の経験のみ", "×", "記憶と想像"], ["③", "問題の解決に役立つ", "○", "[[dreams can help us solve problems]]"], ["④", "現実と無関係", "×", "現実の練習にもなる"]]), "③", ["○×表。→ ③。"], ["solve…解決する"], ["× ② → memories and imagination（想像も）"], P("（本文）Sleep helps us remember things.　合うのは？　① 睡眠は記憶に役立つ", "", "①", "")),
])

H_PASS = ('<div class="passage"><div class="cap">本文の要点とスラッシュ訳（スーザンとマーク）</div>'
 + sl("It was a year ago / that Susan, 34, became blind. / [[Due to a medical error]] / she was suddenly thrown into a world of darkness", "1年前だった / 34歳のスーザンが失明したのは / 医療ミスのために / 突然暗やみの世界に投げこまれた")
 + sl("Finally, Susan thought ( イ ). / But now she was too scared / to take the bus.", "ついにスーザンは（イ）と思った / でも今はこわすぎて / バスに乗れなかった")
 + sl("he would ride the bus with her / until she got the hang of it.", "彼はいっしょにバスに乗る / 彼女がそれに慣れるまで")
 + sl("After that, / Mark would take a taxi / back to his office. [B]", "そのあと / マークはタクシーで / 会社にもどった [B]")
 + sl("Susan … asked again, ( エ )", "スーザンはもう一度たずねた（エ）")
 + sl("He makes sure / you cross the street safely / and he watches you ( オ ).", "彼は確かめている / あなたが安全に道をわたるのを / そして（オ）まで見ている") + '</div>')

H = dict(id="大問H", title="長文読解（物語：スーザンとマーク）", passage=H_PASS, qs=[
 Q("(1)", "失明した理由", "下線部(ア)の理由。", "① ストレス ② 医療ミス ③ 交通事故 ④ 病気", three("なぜ？", "[[Due to a medical error]]", "医療ミス → ②"), "②", ["due to ＝ 〜のために。→ ②。"], ["due to…〜が原因で"], ["× ④ → 病気ではない"], P("The game was stopped due to rain.　理由は？　① 雨", "", "①", "")),
 Q("(2)", "空欄(イ)", "「ついにスーザンは（イ）と思った。でもバスに乗るのがこわかった」。", "Finally, Susan thought (イ). But now she was too scared to take the bus. Mark offered to drive her to work each day.<br>① she was happy to ride the bus ② she wanted to stay home ③ she wanted him to come with her ④ she was ready to return to her job",
   three("何と思った？", "そのあと[[drive her to work]]（仕事へ送る）", "仕事にもどる準備ができた → ④"), "④", ["そのあと仕事へ送る話 → 仕事にもどる準備 → ④。"], ["be ready to 〜…〜する準備ができている"], ["× ① → バスはこわかった"], P("Finally, Ken thought he was ready to play again. But his leg still hurt.　合うのは？　① 試合にもどる準備ができたと思った", "", "①", "")),
 Q("(3)", "it の内容", "下線部(ウ) got the hang of it の it。", "he would ride the bus with her until she got the hang of it.<br>① バスに乗車すること ② 仕事に復帰 ③ 車で送ってもらう ④ 新しい職場", three("it＝？", "[[ride the bus]]", "バスに乗ること → ①"), "①", ["get the hang of 〜＝〜のこつをつかむ。", "it＝バスに乗ること → ①。"], ["get the hang of…こつをつかむ"], ["× ② → 仕事のこつではない"], P("I practiced skating until I got the hang of it.　it＝？　① スケート", "", "①", "")),
 Q("(4)", "文を入れる位置", "This cost more money and was more tiring than driving her. の位置。", "Each morning they made the journey together. [A] After that, Mark would take a taxi back to his office. [B] But Mark knew Susan would soon be able to ride the bus on her own. [C] … [D]<br>① A ② B ③ C ④ D",
   three("どこ？", "This＝[[taxi back to his office]]（お金がかかり、疲れる）", "→ [B] ②"), "② [B]", ["This（お金・疲れ）＝タクシーで会社にもどること。", "→ [B]。"], ["tiring…疲れる"], ["× [A] → まだタクシーの話が出ていない"], P("[A] He walked to school. [B] 「This took an hour.」はどこ？", "This＝歩いたこと。", "[B]", "")),
 Q("(5)", "空欄(エ)", "スーザンがもう一度たずねた言葉。", "Susan didn't know what he was talking about, so she asked again, (エ)<br>① What do you do? ② What do you think? ③ What do you mean? ④ What do you want?", three("何と聞いた？", "[[didn't know what he was talking about]]", "どういう意味？ → ③"), "③", ["何の話かわからない → どういう意味？ → ③。"], ["mean…意味する"], ["× ① → 職業をたずねる"], P("I don't understand. (　)　① What do you mean?　② What do you do?", "", "①", "")),
 Q("(6)", "空欄(オ)", "「彼は（オ）まで見ている」。", "He makes sure you cross the street safely and he watches you (オ).<br>① until you go back home ② until you get off the bus ③ until you get on the bus ④ until you enter your office building",
   three("いつまで見る？", "バスを降りて[[道をわたった]]あと", "職場に入るまで → ④"), "④", ["道をわたる → その先の職場に入るまで。", "→ ④。"], ["until…〜まで"], ["× ② → バスを降りたあとも見ている"], P("Mom watched me until I went into the school.　いつまで？　① 学校に入るまで", "", "①", "")),
 Q("(7)", "一致しないもの", "本文の内容と一致しないもの。", "① could not see Mark, but she knew he was always with her. ② For two weeks, Mark went with Susan on the bus, wearing his uniform. ③ love and support can help us … ④ Finally, Susan got so nervous that she could not take the bus alone to her work. ⑤ Mark taught Susan how to know where she was on the bus.",
   oxtable([["①", "いつもいっしょと感じた", "○", "felt Mark's presence"], ["②", "2週間制服で付き添い", "○", "for two weeks … uniform"], ["③", "愛と支え", "○", "全体のテーマ"], ["④", "一人でバスに乗れなかった", "×", "[[She was going to work all on her own!]]"], ["⑤", "場所の知り方を教えた", "○", "rely on her hearing"]]), "④", ["○×表。", "一人で通勤できた → ④が一致しない。"], ["on her own…ひとりで"], ["× 「一致しない」を見落とす"], P("（本文）At last, Ken rode his bike alone.　一致しないのは？　① ケンは一人で乗れなかった", "", "①", "")),
])

DAIMON = [A, B, C, D, E, F, G, H]
