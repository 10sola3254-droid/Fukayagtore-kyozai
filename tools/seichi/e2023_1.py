# -*- coding: utf-8 -*-
# 2023年度 正智深谷 単願・第1回 英語
from seigen import sl, table, oxtable, cards, mk
from e2026_1 import ch, three

META = dict(year=2023, kai="第1回（単願）", subj="英語", chip="中3 英語",
    lead="この1冊だけで、本番の問題と答えの理由がわかるようにしています。英文はかたまりごとに区切り、すぐ下にその部分の日本語訳をつけました。答えの根拠は<span class='mk'>薄い黄色のマーカー</span>、答えの語は<span class='r'>赤</span>で示しています。",
    lead2="例題（本番の問題）の解説を読んだら、すぐ下の「練習」を解きましょう。練習の答えは点線の下にあります。解いてから見ること。")
MADE = "※練習用に作成した問題です。"
def P(q, hint, a, exp): return dict(q=q, hint=hint, a=a, exp=exp, made=MADE)
def Q(no, ttl, ask, prob, fig, ans, steps, terms, miss, prac):
    return dict(no=no, ttl=ttl, ask=ask, prob=prob, fig=fig, ans=ans, steps=steps, terms=terms, miss=miss, prac=prac)
def bq(no, ttl, ask, en, choices, ans, fig, steps, terms, miss, prac):
    return Q(no, ttl, ask, f"{en}{ch(choices)}", fig, ans, steps, terms, miss, prac)
def vocab(rows):
    return '<div class="cap" style="margin-top:1mm">重要語句（読み）</div>' + table(["英語", "読み", "意味"], rows)

A = dict(id="大問A", title="発音（いちばん強く読む母音が異なる語）", qs=[
 Q("(1)", "family の a", "f<u>a</u>mily（ファミリー・「ア」と「エ」の間の音）と異なるもの。", "f<u>a</u>mily　① Africa　② understand　③ animal　④ favorite",
   table(["語", "読み", "強く読む母音", ""], [["family", "<b>ファ</b>ミリー", "æ（アとエの間）", ""], ["① Africa", "<b>ア</b>フリカ", "æ", "o:同"], ["② understand", "アンダス<b>タ</b>ンド", "æ", "o:同"], ["③ animal", "<b>ア</b>ニマル", "æ", "o:同"], ["④ favorite", "<b>フェイ</b>ヴァリット", "エイ", "x:異"]]), "④", ["声に出して読みくらべる。", "favorite だけ「エイ」→ ④。"], ["favorite…お気に入りの"], ["× つづりの a だけで決める"],
   P("下線部の発音がほかと異なるものは？　① c<u>a</u>t　② n<u>a</u>me　③ h<u>a</u>t", "", "② name", "name＝ネイム（エイ）。")),
 Q("(2)", "difficult の i", "d<u>i</u>fficult（ディフィカルト・「イ」）と異なるもの。", "d<u>i</u>fficult　① signal　② silent　③ midnight　④ village",
   table(["語", "読み", "強く読む母音", ""], [["difficult", "<b>ディ</b>フィカルト", "イ", ""], ["① signal", "<b>スィ</b>グナル", "イ", "o:同"], ["② silent", "<b>サイ</b>レント", "アイ", "x:異"], ["③ midnight", "<b>ミッ</b>ドナイト", "イ", "o:同"], ["④ village", "<b>ヴィ</b>レッジ", "イ", "o:同"]]), "②", ["silent だけ「アイ」→ ②。"], ["silent…静かな"], ["× ③ → midnight の強く読むところは mid（イ）"],
   P("下線部の発音がほかと異なるものは？　① s<u>i</u>t　② r<u>i</u>de　③ b<u>i</u>g", "", "② ride", "ride＝ライド（アイ）。")),
])

B = dict(id="大問B", title="適語（句）選択", qs=[
 bq("(1)", "Don't be 〜", "「学校に遅れてはいけない」。", "Don't (　) late for school.", "① is　② are　③ am　④ be", "④ be", cards(["Don't", "{{be}}（原形）", "late"], "c1"), ["否定の命令文 → Don't ＋ 動詞の原形。", "be 動詞の原形は be。"], ["be late for 〜…〜に遅れる"], ["× ② are → 命令文は原形"], P("Don't (　) noisy.　① be　② are", "", "① be", "")),
 bq("(2)", "受け身の疑問文", "「その女性は昨日店で見られましたか」。", "(　) the woman seen at the store yesterday?", "① Was　② Were　③ Did　④ Does", "① Was", cards(["{{Was}}", "the woman", "seen（過去分詞）"], "c1"), ["seen（過去分詞）→ 受け身 be ＋ 過去分詞。", "yesterday・単数 → Was。"], ["受け身…〜される"], ["× ③ Did → Did のあとは原形（see）"], P("(　) this letter written by Ken?　① Was　② Did", "", "① Was", "")),
 bq("(3)", "名詞を後ろから説明する 〜ing", "「メアリーと話している男性は先生だ」。", "The man (　) with Mary is my teacher.", "① talk　② talks　③ talking　④ talked", "③ talking", cards(["The man"], "c1") + '<span class="arrow">←</span>' + cards(["{{talking}} with Mary"], "c2"), ["動詞は is。The man を説明する → 〜ing。"], ["現在分詞…〜している"], ["× ② talks → 動詞が2つになる"], P("The girl (　) the piano is Yumi.　① playing　② plays", "", "① playing", "")),
 bq("(4)", "比較級 better", "「米よりパンが好きだ」。", "I like bread (　) than rice.", "① most　② best　③ well　④ better", "④ better", table(["like 〜", "形"], [["〜より好き", "{{like A better than B}}"], ["いちばん好き", "like A the best"]]), ["than がある → 比較級 better。"], ["better…よりよく"], ["× ② best → than と組まない"], P("I like summer (　) than winter.　① better　② best", "", "① better", "")),
 bq("(5)", "decide to 〜", "「彼は留学することに決めた」。", "He decided (　) abroad.", "① to study　② studied　③ studying　④ study", "① to study", cards(["decided", "{{to study}}"], "c1"), ["decide のあと → to 〜。"], ["abroad…外国に"], ["× ③ studying → decide 〜ing とは言わない"], P("She decided (　) a doctor.　① to become　② becoming", "", "① to become", "")),
])

C = dict(id="大問C", title="書きかえ（同じ意味の文）", qs=[
 bq("(1)", "How about 〜ing? ＝ Why don't you 〜?", "「明日野球をするのはどう？」。", "How about playing baseball tomorrow?<br>(　) don't you play baseball tomorrow?", "① How　② Why　③ What　④ Shall", "② Why", cards(["How about 〜ing?"], "c1") + '<span class="arrow">＝</span>' + cards(["{{Why}} don't you 〜?"], "c2"), ["さそう・提案 → Why don't you 〜?"], ["Why don't you 〜?…〜したらどう？"], ["× ① How don't you → この形はない"], P("How about going out? ＝ (　) don't we go out?　① Why　② What", "", "① Why", "")),
 bq("(2)", "as 〜 as possible ＝ as 〜 as 主語 could", "「できるだけ遠くへ投げた」。", "He threw the ball as far as possible.<br>He threw the ball as far as he (　).", "① could　② can　③ does　④ did", "① could", cards(["as far as possible"], "c1") + '<span class="arrow">＝</span>' + cards(["as far as he {{could}}"], "c2"), ["threw は過去 → can の過去形 could。"], ["as 〜 as possible…できるだけ〜"], ["× ② can → 時制を合わせる"], P("I ran as fast as possible. ＝ I ran as fast as I (　).　① could　② can", "", "① could", "")),
 bq("(3)", "with ＝ whose", "「赤い屋根の家」＝「屋根が赤い家」。", "He lived in a house with a red roof.<br>He lived in a house (　) roof is red.", "① who　② which　③ what　④ whose", "④ whose", cards(["a house", "{{whose}} roof"], "c1"), ["家の屋根（所有）→ whose。"], ["whose…その〜が"], ["× ② which → 後ろに主語が欠けた文が来る"], P("a dog with long ears ＝ a dog (　) ears are long　① whose　② which", "", "① whose", "")),
 bq("(4)", "too 〜 to ＝ so 〜 that … can't", "「年を取りすぎて働けない」。", "She is too old to work.<br>She is (　) old that she can't work.", "① much　② well　③ so　④ very", "③ so", cards(["too 〜 to …"], "c1") + '<span class="arrow">＝</span>' + cards(["{{so}} 〜 that ＋ can't"], "c2"), ["that と組む → so。"], ["so 〜 that …"], ["× ④ very → that と組まない"], P("It was too hot to sleep. ＝ It was (　) hot that I couldn't sleep.　① so　② very", "", "① so", "")),
 bq("(5)", "say to ＋ 疑問文 → ask", "「メアリーはどこに住んでいるのかたずねた」。", "Ken said to me, “Where does Mary live?”<br>Ken (　) me where Mary lived.", "① said　② talked　③ told　④ asked", "④ asked", cards(["said to me “疑問文”"], "c1") + '<span class="arrow">→</span>' + cards(["{{asked}} me where 〜"], "c2"), ["質問している → ask（たずねる）。"], ["ask 人 〜…人に〜をたずねる"], ["× ③ told → 質問のときは ask"], P("She said to me, “What is this?” ＝ She (　) me what that was.　① asked　② told", "", "① asked", "")),
])

D = dict(id="大問D", title="会話文（返事を選ぶ）", qs=[
 bq("(1)", "Did she?（そうなの？）", "「母が誕生日にくれた」「（　）」「うん、母は本にくわしい」。", "B：Well, my mother gave it to me for my birthday.<br>A：(　)<br>B：Yes. She knows a lot about books.", "① Oh, is it?　② You're welcome.　③ I hope so.　④ Did she?", "④ Did she?", three("つながりは？", "my mother [[gave]]（過去・一般動詞）→ Yes. と答える", "Did she? → ④"), ["あいづちは前の文の動詞に合わせる。", "gave（過去）・主語 she → Did she?"], ["あいづち…「そうなの？」"], ["× ① Oh, is it? → be 動詞の文へのあいづち"], P("A: My brother went to Kyoto.<br>B: (　)　① Did he?　② Is he?", "", "① Did he?", "")),
 bq("(2)", "How about you?", "「本が好きなの。（　）」「僕もだよ」。", "B：Yes, very much. I like reading books. (　)<br>A：Me too.", "① How about you?　② How are you now?　③ How did you come to the library?　④ How do you like the book?", "① How about you?", three("つながりは？", "Aが[[Me too.]]（僕もだよ）", "あなたは？ → ①"), ["相手に同じことを聞き返す → How about you?"], ["How about you?…あなたはどう？"], ["× ④ → 本の感想を聞いていない"], P("A: I like cats. (　)<br>B: I like dogs.　① How about you?　② How are you?", "", "①", "")),
 bq("(3)", "Sure. Go ahead.", "「伝言をお願いできますか」への返事。", "A：Can I leave a message for her?<br>B：(　)", "① I can't wait that long.　② I'm sorry it isn't.　③ Sure. Go ahead.　④ Have a nice day.", "③ Sure. Go ahead.", three("何をたのまれた？", "[[Can I leave a message?]]（伝言してもいい？）", "どうぞ → ③"), ["許可を求められた → Sure. Go ahead.（どうぞ）"], ["leave a message…伝言を残す"], ["× ④ → 別れのあいさつ"], P("A: Can I use your pen?<br>B: (　)　① Sure. Go ahead.　② Have a nice day.", "", "①", "")),
 bq("(4)", "Could you speak more slowly?", "「待って。（　）」「ごめん、速すぎた？」。", "A：Please wait. (　)<br>B：Oh, sorry. Did I speak too fast?", "① Can you tell me the way?　② Can you see that white building?　③ Would you like to go there?　④ Could you speak more slowly?", "④", three("つながりは？", "Bが[[Did I speak too fast?]]", "ゆっくり話して → ④"), ["直後の返事から考える。"], ["Could you 〜?…〜していただけますか"], ["× ① → もう道を教えている最中"], P("A: (　)<br>B: Sorry. I'll speak louder.　① Could you speak louder?　② Can I help you?", "", "①", "")),
 bq("(5)", "Could you help me with 〜?", "「宿題をまったくしていない」「（　）」「だめ。自分でやりなさい」。", "A：I haven't done my homework at all yet.<br>A：(　)<br>B：No. You must do your homework yourself.", "① What's wrong with you?　② Could you help me with my homework?　③ Do you want me to do that?　④ Can I help you?", "②", three("つながりは？", "Bが[[You must do your homework yourself.]]", "手伝って？とたのんだ → ②"), ["help ＋ 人 ＋ with 〜＝人の〜を手伝う。"], ["help 人 with 〜"], ["× ④ Can I help you? → 手伝う側のことば"], P("A: (　)<br>B: Sure. Which box?　① Could you help me with this box?　② What's wrong?", "", "①", "")),
])

def eq(no, jp, en, words, ans, fig, steps, terms, miss, prac):
    return Q(no, jp, f"「{jp}」で、（　）の中の4番目の語（句）。", f"{jp}<br>{en}<br>{words}", fig, ans, steps, terms, miss, prac)

E = dict(id="大問E", title="並べかえ（4番目の語）", intro='<div class="intro"><div class="cap">並べかえの手順</div>①文の種類 → ②主語 → ③動詞のかたまり → ④何を・だれに → ⑤時・場所 → ⑥残りの語。</div>', qs=[
 eq("(1)", "あなたにお会いして嬉しいです。", "I (　).", "① meet　② am　③ to　④ you　⑤ glad", "① meet", cards(["② am", "⑤ glad"], "c1") + cards(["③ to", "{{① meet}}", "④ you"], "c2"), ["I am glad（うれしい）＋ to meet you（会えて）。", "4番目は meet。"], ["glad to 〜…〜してうれしい"], ["× I am glad you to meet"], P("それを聞いて悲しい。<br>I am (① to ② sad ③ hear) that. 2番目は？", "sad to hear。", "① to", "")),
 eq("(2)", "あなたにコーヒーを持ってきてあげましょうか。", "(　) coffee?", "① bring　② I　③ you　④ shall　⑤ a cup of", "③ you", cards(["④ Shall", "② I", "① bring"], "c1") + cards(["{{③ you}}", "⑤ a cup of"], "c2"), ["Shall I 〜?（〜しましょうか）。", "bring ＋ 人 ＋ もの。4番目は you。"], ["Shall I 〜?…〜しましょうか"], ["× bring a cup of you"], P("窓を開けましょうか。<br>(① I ② open ③ shall) the window? 2番目は？", "Shall I open。", "① I", "")),
 eq("(3)", "彼はアメリカへは一度も行ったことがありません。", "He (　).", "① never　② America　③ has　④ to　⑤ been", "④ to", cards(["③ has", "① never", "⑤ been"], "c1") + cards(["{{④ to}}", "② America"], "c2"), ["経験の現在完了 has never been to 〜。", "4番目は to。"], ["have been to 〜…〜に行ったことがある"], ["× has never gone to → been を使う"], P("私は京都に行ったことがある。<br>I (① been ② have ③ to) Kyoto. 2番目は？", "have been to。", "① been", "")),
 eq("(4)", "この話は本当だと思います。", "I (　).", "① this story　② believe　③ true　④ that　⑤ is", "⑤ is", cards(["② believe", "④ that"], "c1") + cards(["① this story", "{{⑤ is}}", "③ true"], "c2"), ["I believe that ＋ 文（this story is true）。", "4番目は is。"], ["believe that 〜…〜だと思う・信じる"], ["× believe this story that"], P("彼は来ると思う。<br>I (① he ② think ③ will ④ that) come. 3番目は？", "think that he will。", "① he", "")),
 eq("(5)", "これは私が昨日買った帽子です。", "This (　) yesterday.", "① the　② bought　③ is　④ I　⑤ hat", "④ I", cards(["③ is", "① the", "⑤ hat"], "c1") + '<span class="arrow">←</span>' + cards(["{{④ I}}", "② bought"], "c2"), ["This is the hat（これは帽子）← I bought（私が買った）。", "4番目は I。"], ["目的格の関係代名詞の省略"], ["× This is I bought the hat"], P("これは彼が書いた本です。<br>This is (① book ② the ③ he ④ wrote). 3番目は？", "the book he wrote。", "③ he", "")),
])

F_PASS = ('<div class="passage"><div class="cap">本文の要点とスラッシュ訳（砂漠）</div>'
 + sl("About a quarter of the Sahara Desert / [[has mountains]]. / The biggest of these / is Emi Koussi", "サハラ砂漠の約4分の1には / 山がある / これらの中で最大のものは / エミクーシ山だ")
 + sl("Rocks are a very important part / of many deserts. / ( イ ), much of the Gobi / is just rocks", "岩はとても大切な部分だ / 多くの砂漠の / （イ）、ゴビ砂漠の大半は / 岩だけだ")
 + sl("( ウ ), / there is nothing but very, very small rocks / — and this is sand.", "（ウ） / とても小さい石しかない / ― そしてこれが砂だ")
 + sl("[[Wind not only makes sand dunes]] / but it can also [[move them across the desert]].", "風は砂丘をつくるだけでなく / 砂漠をこえて移動させる")
 + sl("When the sand moves, / it sometimes makes a singing noise!", "砂が動くとき / 歌うような音を立てることもある")
 + sl("You can find water [[in an oasis]]. / [D]", "オアシスで水を見つけられる / [D]")
 + '<div class="small">※本文最後の “many famous oasis” は、正しくは複数形 oases（オウエイスィーズ）。</div>'
 + vocab([["desert", "デザート", "砂漠"], ["quarter", "クウォータ", "4分の1"], ["dune", "デューン", "砂丘"], ["evaporate", "イヴァポレイト", "蒸発する"], ["oasis", "オウエイスィス", "オアシス"]]) + '</div>')

F = dict(id="大問F", title="長文読解（説明文：砂漠）", passage=F_PASS, qs=[
 Q("(1)", "these の指すもの", "下線部(ア) these。", "About a quarter of the Sahara Desert has mountains. The biggest of these is Emi Koussi…<br>① deserts ② hills ③ ravines ④ mountains", three("直前の複数名詞", "…has [[mountains]]. The biggest of these is [[Emi Koussi]]（山の名前）", "→ ④"), "④", ["these は前の複数名詞。", "エミクーシは山 → mountains → ④。"], ["these…これら"], ["× ① deserts → エミクーシは砂漠ではない"], P("I have three dogs. The biggest of these is Pochi.　these＝？　① dogs", "", "① dogs", "")),
 Q("(2)", "（イ）（ウ）の語句", "組み合わせ。", "① For example / In addition ② For example / In the end ③ On the other hand / In addition ④ On the other hand / In the end",
   table(["空欄", "前後の関係", "語句"], [["イ", "岩が大切 → ゴビ砂漠は岩だけ（例）", "{{For example}}"], ["ウ", "岩がだんだん小さくなる → 最後に砂", "{{In the end}}"]]), "②", ["イ：具体例 → For example。", "ウ：最後に → In the end → ②。"], ["in the end…最後に"], ["× In addition → 「さらに」"], P("I tried many times. (　), I passed the test.　① In the end　② For example", "", "① In the end", "")),
 Q("(3)", "文の並べかえ", "［エ］に入る4文の順番。", "ア The Namib Desert … has one of the tallest dunes イ These dunes can sometimes be very big. ウ Its height is at 380 meters or more. エ The desert wind often moves the sand into hills, called dunes.<br>① イ→ア→エ→ウ ② エ→ア→イ→ウ ③ イ→ウ→エ→ア ④ エ→イ→ア→ウ ⑤ ア→ウ→エ→イ ⑥ ア→イ→ウ→エ",
   cards(["エ 砂丘とは"], "c1") + '<span class="arrow">→</span>' + cards(["イ These dunes"], "c2") + '<span class="arrow">→</span>' + cards(["ア ナミブ砂漠"], "c3") + '<span class="arrow">→</span>' + cards(["ウ Its height"], "c1"), "④", ["dunes をはじめて説明するエが最初。", "These dunes（イ）→ 例のナミブ砂漠（ア）→ Its（ウ）→ ④。"], ["指示語・代名詞をヒントに"], ["× イが最初 → These が何を指すかわからない"], P("ア Its name is Pochi.　イ I have a dog.　正しい順は？", "", "イ→ア", "")),
 Q("(4)", "文を入れる位置", "The water there often comes up from rivers deep under the desert. の位置。", "…not all water in the desert evaporates quickly. [C] You can find water in an oasis. [D] The people of the desert…<br>① A ② B ③ C ④ D", three("there＝どこ？", "[[in an oasis]] の直後", "→ ④ D"), "④", ["there（そこ）は前の場所を指す。", "an oasis の直後 → [D]。"], ["come up…わき出る"], ["× [C] → there が指す場所がまだない"], P("I went to a lake. [A] The water there was clear. [B]　「The water there」の位置として正しいのは？", "", "lake の後（[A]の位置）", "")),
 Q("(5)", "一致しないもの", "本文の内容と一致しないもの。", "① Sometimes you can hear a singing noise from a sand dune. ② The Gobi Desert has a lot of rocks but no sand. ③ Wind can move sand dunes across a desert. ④ There are no deserts in the world where there is no sand.",
   oxtable([["①", "砂丘から歌うような音", "○", "makes a singing noise"], ["②", "ゴビは岩だけで砂がない", "×", "砂がないとは書いていない"], ["③", "風が砂丘を動かす", "○", "[[move them across the desert]]"], ["④", "砂のない砂漠はない", "○", "deserts all over the world に砂"]]), "②", ["本文にない内容 → 一致しない → ②。"], ["no sand…砂がまったくない"], ["× ④ → 二重否定に注意（砂はどの砂漠にもある）"], P("（本文）Ken likes apples. 一致しないのは？　① Ken likes apples.　② Ken doesn't like apples.", "", "②", "")),
])

G_PASS = ('<div class="passage"><div class="cap">本文の要点とスラッシュ訳（皇帝ペンギン）</div>'
 + sl("The emperor penguin is famous / for its long ( ア ) / through the cold of Antarctica.", "皇帝ペンギンは有名だ / 長い（ア）で / 南極の寒さの中の")
 + sl("The birds must walk carefully / ( イ ) their short legs", "注意深く歩かなければならない / 短い足（イ）")
 + sl("[[the mothers soon have to walk back to the ocean]] / to get food.", "母親はすぐに海へ歩いてもどらなければならない / 食べ物を得るために")
 + sl("[[During this period]], / female penguins can lose / up to one-third of their weight.", "この期間中 / メスは失うこともある / 体重の3分の1まで")
 + sl("( オ ), the father must leave immediately", "（オ）、父親はすぐに去らなければならない")
 + sl("[[the father and mother in turn care for their chicks]]", "父親と母親は交代でひなの世話をする")
 + vocab([["emperor", "エンペラー", "皇帝"], ["march", "マーチ", "行進"], ["colony", "コロニー", "営巣地"], ["weight", "ウェイト", "体重"], ["in turn", "イン ターン", "交代で"]]) + '</div>')

G = dict(id="大問G", title="長文読解（説明文：皇帝ペンギン）", passage=G_PASS, qs=[
 Q("(1)", "空欄（ア）", "「長い（ア）で有名」。", "① histories ② lines ③ marches ④ lives", three("次の内容", "陸地を[[70キロメートル]]歩いて移動する", "長い行進 → ③ marches"), "③", ["長い距離を歩く → 行進（march）。"], ["march…行進"], ["× ④ lives → 寿命の話ではない"], P("The soldiers made a long (　).　① march　② history", "", "① march", "")),
 Q("(2)", "（イ）（ウ）に共通の語", "短い足（イ）、おなか（ウ）。", "walk carefully (イ) their short legs / slide themselves (ウ) their stomachs<br>① in ② by ③ for ④ on", table(["表現", "意味"], [["{{on}} 〜's legs", "足で（立って）"], ["{{on}} 〜's stomach", "腹ばいで"]]), "④", ["体のある部分を地面につけて → on。"], ["on one's stomach…腹ばいで"], ["× ② by → 手段（by bus）"], P("He was lying (　) his back.　① on　② in", "あおむけで。", "① on", "")),
 Q("(3)", "During this period", "this period の具体的な説明。", "① 海から営巣地へ ② 営巣地へ移動し、産卵を終えて海へ戻るまでの期間中 ③ 卵を守っている ④ 海で泳ぐ", three("直前", "70km歩いて営巣地へ → 産卵 → [[母親は海へ歩いてもどる]]", "→ ②"), "②", ["メスの体重がへる期間＝移動・産卵・海へもどるまで。", "→ ②。"], ["period…期間"], ["× ③ → 卵を守るのはオス"], P("（本文）I studied hard for a week. During this period, I slept little.　this period＝？　① 1週間勉強した期間", "", "①", "")),
 Q("(4)", "空欄（オ）", "「初めて家族がそろう。（オ）、父親はすぐに去る」。", "① However ② So ③ For example ④ Also", three("前後の関係", "家族がそろう ⇔ [[父親はすぐに去る]]", "反対 → ① However"), "①", ["前後が反対の内容 → However（しかし）。"], ["however…しかし"], ["× ② So → 理由・結果ではない"], P("It was raining. (　), we played soccer.　① However　② So", "", "① However", "")),
 Q("(5)", "一致するもの（2つ）", "本文と一致するものを2つ。", "① 陸地のえさ ② 海と陸の両方 ③ 歩く方が得意 ④ すぐにえさのとり方 ⑤ 雄と雌はひなが産まれた後、交替でひなの世話をする ⑥ 雌は卵を産んだ後、食べ物を得るために海へ移動する",
   oxtable([["①", "陸地のえさ", "×", "えさは海"], ["②", "海と陸の両方", "×", "陸のえさの記述なし"], ["③", "歩く方が得意", "×", "記述なし"], ["④", "すぐにえさのとり方", "×", "5か月ごろ"], ["⑤", "交代で世話", "○", "[[in turn care for]]"], ["⑥", "産卵後に海へ", "○", "[[walk back to the ocean]]"]]), "⑤・⑥", ["1つずつ本文と照らす。", "→ ⑤・⑥。"], ["in turn…交代で"], ["× ④ → about five months old で自分で食べる"], P("（本文）The parents feed the baby in turn.　合うのは？　① 両親が交代で食べ物をあげる", "", "①", "")),
])

H_PASS = ('<div class="passage"><div class="cap">本文の要点とスラッシュ訳（ジェイミーの奇跡）</div>'
 + sl("Before their babies were even born, / [[they named them Emily and Jamie]].", "赤ちゃんが生まれる前に / エミリーとジェイミーと名づけた")
 + sl("She said / that [[she wanted to try to give birth naturally]], / and the staff agreed to help her do that.", "彼女は言った / 自然分娩を試みたいと / スタッフはそうする手助けに同意した")
 + sl("Emily gave a loud scream / … but Jamie was ( イ ).", "エミリーは大きな産声をあげた / が、ジェイミーは（イ）")
 + sl("Kate asked her husband ( ウ ), / so that both of them could hold him close / and [[he could feel the warmth of their skin]].", "ケイトは夫に（ウ）とたのんだ / 2人で彼をだきしめられるように / 肌のぬくもりを感じられるように")
 + sl("They told a nurse / that [[they could live with the baby's death]], / but they wanted the doctor to explain it.", "看護師に言った / 赤ちゃんの死を受け入れられる / でも医師に説明してほしいと")
 + sl("The doctor … kept / shaking his head and saying, / “[[I don't believe it]]”", "医師は〜し続けた / 首をふって言い / 「信じられない」")
 + vocab([["twins", "トゥインズ", "双子"], ["naturally", "ナチュラリー", "自然に"], ["warmth", "ウォームス", "温かさ"], ["breathe", "ブリーズ", "呼吸する"], ["alive", "アライヴ", "生きている"]]) + '</div>')

H = dict(id="大問H", title="長文読解（ノンフィクション：ジェイミー）", passage=H_PASS, qs=[
 Q("(1)", "do that", "下線部(ア)の具体的な説明。", "① 帝王切開 ② 自然分娩で子供を産むこと ③ 双子を産む ④ 治療", three("同じ文の前半", "[[give birth naturally]]（自然に産む）", "do that＝それをする → ②"), "②", ["do that は前の動詞のかたまりのくり返しをさける言い方。", "→ ②。"], ["give birth…産む"], ["× ① → 帝王切開は医師の提案で、ケイトは別の方法を望んだ"], P("I want to swim. My mother let me do that.　do that＝？　① 泳ぐこと", "", "①", "")),
 Q("(2)", "空欄（イ）", "「エミリーは大きな声をあげたが、ジェイミーは（イ）」。", "① small ② alone ③ quiet ④ lively", three("but の前後", "[[loud scream]]（大きな叫び声）⇔ but", "反対 → 静か → ③"), "③", ["but のあとは反対の内容。", "→ ③ quiet。"], ["quiet…静かな"], ["× ④ lively → 元気な（同じ方向）"], P("Ken is noisy, but his brother is (　).　① quiet　② loud", "", "① quiet", "")),
 Q("(3)", "空欄（ウ）", "夫にたのんだこと。", "① to pick up the baby ② to take off his shirt ③ to stay with the baby ④ to call a doctor", three("so that 以下", "[[feel the warmth of their skin]]（肌のぬくもり）", "シャツをぬぐ → ②"), "②", ["肌のぬくもりを感じさせるため → シャツをぬぐ。"], ["take off…ぬぐ"], ["× ① → ケイトがもうだいている"], P("It was hot, so I (　) my coat.　① took off　② put on", "", "① took off", "")),
 Q("(4)", "医師が来たがらない理由", "理由。", "① Emily の治療 ② 医師はJamieが生き返ることはありえないと考えていたから ③ 受け入れている ④ 家族の時間", three("あとの場面", "生きているとわかって[[I don't believe it]]（信じられない）", "生き返るとは思っていなかった → ②"), "②", ["医師は「信じられない」と言い続けた。", "→ ②。"], ["believe…信じる"], ["× ③ → 夫婦は作り話をして呼んだ"], P("（本文）He said, “I can't believe it!” when he saw the snow in May.　わかることは？　① 5月に雪がふるとは思わなかった", "", "①", "")),
 Q("(5)", "they の指すもの", "下線部(オ) they。", "The parents waited until the twins were old enough to tell them the story. When they did, …<br>① the parents ② the twins ③ people ④ the family", three("直前の文の主語", "[[The parents]] waited … to tell them the story", "話したのは両親 → ①"), "①", ["When they did＝When the parents told the story。", "→ ①。"], ["代名詞は前の名詞を指す"], ["× ② → the twins は話を聞いた側"], P("My parents told me the news. When they did, I cried.　they＝？　① my parents", "", "①", "")),
 Q("(6)", "一致するもの", "本文の内容と一致するもの。", "① 生まれた直後に名前 ② Kate wanted the doctor to tell her why her baby died. ③ The doctor didn't believe that Jamie was alive until he came back to the room and listened to him crying. ④ 物心つく前に話した",
   oxtable([["①", "生まれた直後に名づけ", "×", "生まれる前"], ["②", "死んだ理由を知りたい", "×", "医師を呼ぶための作り話"], ["③", "泣き声を聞くまで信じない", "○", "[[I don't believe it]]"], ["④", "わかる年齢になる前に話した", "×", "old enough になるまで待った"]]), "③", ["○×表で確かめる。→ ③。"], ["until…〜まで"], ["× ① → before … born"], P("（本文）I didn't know the truth until he told me.　合うのは？　① 彼に言われて初めて知った", "", "①", "")),
])

DAIMON = [A, B, C, D, E, F, G, H]
