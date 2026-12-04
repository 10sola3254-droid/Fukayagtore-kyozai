# -*- coding: utf-8 -*-
# 2024年度 正智深谷 第2回 英語
from seigen import sl, table, oxtable, cards, mk
from e2026_1 import ch, three

META = dict(year=2024, kai="第2回", subj="英語", chip="中3 英語",
    lead="この1冊だけで、本番の問題と答えの理由がわかるようにしています。英文はかたまりごとに区切り、すぐ下にその部分の日本語訳をつけました。答えの根拠は<span class='mk'>薄い黄色のマーカー</span>、答えの語は<span class='r'>赤</span>で示しています。第2回は公式の解説がないため、解答をもとに解説を作りました。",
    lead2="例題（本番の問題）の解説を読んだら、すぐ下の「練習」を解きましょう。練習の答えは点線の下にあります。解いてから見ること。")
MADE = "※練習用に作成した問題です。"
def P(q, hint, a, exp): return dict(q=q, hint=hint, a=a, exp=exp, made=MADE)
def Q(no, ttl, ask, prob, fig, ans, steps, terms, miss, prac):
    return dict(no=no, ttl=ttl, ask=ask, prob=prob, fig=fig, ans=ans, steps=steps, terms=terms, miss=miss, prac=prac)
def bq(no, ttl, ask, en, choices, ans, fig, steps, terms, miss, prac):
    return Q(no, ttl, ask, f"{en}{ch(choices)}", fig, ans, steps, terms, miss, prac)

A = dict(id="大問A", title="いちばん強く読む語", qs=[
 Q("(1)", "新しい情報を強く読む", "「遠いよ。（電車に乗るべきだ）」でいちばん強く読む語。", "A：How can I go there?<br>B：It's so far. <u>You</u>① <u>should</u>② <u>take</u>③ a <u>train</u>④.",
   three("Aが知りたいことは？", "[[どうやって行くか]]（交通手段）", "答えの中心＝train → ④"), "④ train", ["質問 How（どうやって）の答えになる語を強く読む。", "手段＝train → ④。"], ["強く読む語…相手が知りたい新しい情報"], ["× ① You → 主語はふつう強く読まない"],
   P("A: How did you come here?<br>B: I came by bus.　いちばん強く読む語は？　① I　② came　③ bus", "How の答え。", "③ bus", "手段 bus が新しい情報。")),
 Q("(2)", "聞き返しの you", "「くつだよ。あなたは何を買うの？」でいちばん強く読む語。", "A：What are you going to buy at this store?<br>B：A pair of shoes. <u>What</u>① are <u>you</u>② <u>going</u>③ to <u>buy</u>④?",
   three("だれに聞き返す？", "同じ質問を[[相手（あなた）]]に返す", "「あなたは？」→ you ② を強く"), "② you", ["Aと同じ質問を、今度はAに聞いている。", "ちがうのは「あなた」→ you を強く読む。"], ["聞き返し…How about you? と同じ働き"], ["× ④ buy → 質問の中身は同じなので強めない"],
   P("A: Where do you live?<br>B: In Fukaya. Where do you live?　Bの2文目でいちばん強く読む語は？　① Where　② you　③ live", "", "② you", "「あなたは？」と聞き返している。")),
])

B = dict(id="大問B", title="適語（句）選択", qs=[
 bq("(1)", "sometimes と三単現", "「トムはひまなとき、ときどきテニスをする」。", "Tom sometimes (　) tennis when he is not busy.", "① plays　② played　③ has played　④ is playing", "① plays", table(["ヒント", "形"], [["sometimes（習慣）・is（現在）", "現在形"], ["主語 Tom（3人称単数）", "{{plays}}"]]), ["習慣 → 現在形。Tom → s をつける → ①。"], ["sometimes…ときどき"], ["× ④ is playing → 今している最中"], P("My mother often (　) cookies.　① makes　② make", "", "① makes", "")),
 bq("(2)", "時刻の at", "「学校は8時30分に始まる」。", "Our school begins (　) eight thirty.", "① at　② from　③ on　④ over", "① at", table(["前置詞", "使う場面"], [["{{at}}", "{{時刻}}（at 8:30）"], ["on", "曜日・日付"], ["in", "月・年・季節"]]), ["時刻 → at。"], ["begin…始まる"], ["× ② from → 日本語の「〜から」につられない"], P("The movie starts (　) seven.　① at　② on", "", "① at", "")),
 bq("(3)", "所有格 my", "「私の学校の近くに大きな公園がある」。", "There is a big park near (　) school.", "① I　② my　③ me　④ mine", "② my", table(["形", "語"], [["〜は", "I"], ["{{〜の}}", "{{my}}"], ["〜を・に", "me"], ["〜のもの", "mine"]]), ["school の前 →「私の」→ my。"], ["所有格…名詞の前に置く"], ["× ④ mine → 後ろに名詞を置けない"], P("This is (　) bag.　① her　② hers", "", "① her", "")),
 bq("(4)", "助動詞 ＋ 原形", "「彼は英語で手紙を書かなければならない」。", "He must (　) a letter in English.", "① write　② writes　③ wrote　④ written", "① write", cards(["must", "{{write}}（原形）"], "c1"), ["助動詞のあと → 動詞の原形。"], ["must…〜しなければならない"], ["× ② writes → 主語が He でも助動詞のあとは原形"], P("She can (　) the piano.　① play　② plays", "", "① play", "")),
 bq("(5)", "too 〜 to …", "「太郎は幼すぎて学校に行けない」。", "Taro is too young (　) go to school.", "① to　② for　③ in　④ with", "① to", cards(["too young", "{{to}} go"], "c1"), ["too 〜 to …＝〜すぎて…できない。"], ["too 〜 to …"], ["× ② for → for のあとは名詞"], P("This bag is too heavy (　) carry.　① to　② for", "", "① to", "")),
])

C = dict(id="大問C", title="書きかえ（同じ意味の文）", qs=[
 bq("(1)", "There are ＝ has", "「1週間には7日ある」＝「1週間は7日をもつ」。", "There are 7 days in a week.<br>A week (　) 7 days.", "① has　② are　③ have　④ does", "① has", cards(["There are 〜 in A"], "c1") + '<span class="arrow">＝</span>' + cards(["A {{has}} 〜"], "c2"), ["A week は単数 → has。"], ["have…もっている・ある"], ["× ③ have → 主語は単数"], P("There are 12 months in a year. ＝ A year (　) 12 months.　① has　② have", "", "① has", "")),
 bq("(2)", "比較の書きかえ", "「夏ほど暑い季節はない」＝「夏はいちばん暑い季節」。", "No other season is as hot as summer.<br>Summer is the (　) season.", "① hot　② hotter　③ hottest　④ very hot", "③ hottest", cards(["No other 〜 as hot as"], "c1") + '<span class="arrow">＝</span>' + cards(["the {{hottest}}"], "c2"), ["the のあと → 最上級。hot → hottest（t を重ねる）。"], ["最上級…いちばん〜"], ["× ② hotter → 比較級には than が必要"], P("No other boy is as tall as Ken. ＝ Ken is the (　) boy.　① tallest　② taller", "", "① tallest", "")),
 bq("(3)", "both A and B", "「健も守もとても速く走る」。", "Ken runs very fast. Mamoru runs very fast, too.<br>(　) Ken and Mamoru run very fast.", "① Between　② Both　③ Each　④ Every", "② Both", cards(["{{Both}} A and B"], "c1"), ["both A and B＝AもBも（両方）。"], ["both…両方"], ["× ① Between → between A and B は「AとBの間」"], P("(　) Yuki and Aki like cats.　① Both　② Each", "", "① Both", "")),
 bq("(4)", "be able to ＝ can", "「彼女はその質問に答えられる」。", "She is able to answer the question.<br>She (　) answer the question.", "① may　② can　③ shall　④ will", "② can", cards(["is able to"], "c1") + '<span class="arrow">＝</span>' + cards(["{{can}}"], "c2"), ["be able to ＝ can（できる）。"], ["be able to…〜できる"], ["× ① may → 〜かもしれない"], P("I am able to swim. ＝ I (　) swim.　① can　② must", "", "① can", "")),
 bq("(5)", "how to 〜", "「兄は電話を使える」＝「使い方を知っている」。", "My brother can use the telephone.<br>My brother knows (　) to use the telephone.", "① when　② how　③ what　④ where", "② how", cards(["knows", "{{how}} to use"], "c1"), ["how to 〜＝〜のしかた。"], ["how to…〜のしかた"], ["× ③ what to → 何を〜すべきか"], P("She can cook curry. ＝ She knows (　) to cook curry.　① how　② where", "", "① how", "")),
])

D = dict(id="大問D", title="会話文（返事を選ぶ）", qs=[
 bq("(1)", "How do you like 〜?", "「深谷はどう？」への返事。", "A：How do you like Fukaya?<br>B：(　)", "① I like it very much.　② I came by train.　③ Yes, I do.　④ No, I don't.", "① I like it very much.", three("何を聞いた？", "How do you like 〜?＝[[〜はどう？（感想）]]", "感想で答える → ①"), ["How で聞かれたら Yes / No では答えない。", "感想 → ①。"], ["How do you like 〜?…〜はどうですか"], ["× ③ Yes, I do. → Do you 〜? への答え"], P("A: How do you like this song?<br>B: (　)　① It's great.　② Yes, I do.", "", "① It's great.", "")),
 bq("(2)", "How are you feeling?", "「気分はどう？」「（　）でもまだ熱がある」。", "A：How are you feeling?<br>B：(　) But I still have a fever.", "① I'm afraid not.　② Of course not.　③ Certainly.　④ Better.", "④ Better.", three("つながりは？", "（　）[[But]] まだ熱がある", "「よくなった」＋でも → ④"), ["But の前後は反対の内容。", "よくなった（Better）、でもまだ熱がある → ④。"], ["fever…熱"], ["× ① I'm afraid not. → 質問の形に合わない"], P("A: How's your cold?<br>B: (　) But I still cough.　① Better.　② Certainly.", "", "① Better.", "")),
 bq("(3)", "May I 〜? — Sure.", "「質問してもいい？」「（　）何ですか」。", "A：May I ask you any questions?<br>B：(　) What are they?", "① No, you mustn't.　② Yes, you are.　③ No, thank you.　④ Sure.", "④ Sure.", three("つながりは？", "（　）[[What are they?]]（どんな質問？）", "OK している → ④ Sure."), ["質問の中身を聞いている → 許可した。", "→ ④。"], ["Sure.…いいですよ"], ["× ② Yes, you are. → Are you 〜? への答え"], P("A: May I sit here?<br>B: (　) Please.　① Sure.　② No, thank you.", "", "① Sure.", "")),
 bq("(4)", "That's too bad.", "「かぜをひいたみたい」への返事。", "A：I'm afraid I have a cold.<br>B：(　)", "① You're wrong.　② No, I'm not.　③ You're welcome.　④ That's too bad.", "④ That's too bad.", three("どんな知らせ？", "かぜをひいた（[[よくない知らせ]]）", "それはお気の毒に → ④"), ["よくない知らせへの返事 → That's too bad.。"], ["That's too bad.…それはお気の毒に"], ["× ③ → Thank you. への返事"], P("A: I lost my wallet.<br>B: (　)　① That's too bad.　② You're welcome.", "", "① That's too bad.", "")),
 bq("(5)", "I'm coming.", "「テッド！朝ごはんよ！」「はい、お母さん。（　）」。", "A：Ted! Breakfast is ready!<br>B：Yes, Mom. (　)", "① I'm coming.　② I'll be here soon.　③ I'll start soon.　④ I'm going.", "① I'm coming.", table(["英語", "意味"], [["{{I'm coming.}}", "{{（相手のところへ）今行くよ}}"], ["I'm going.", "（ここから）出かけるよ"]]), ["呼ばれて相手のところへ行く → come。", "→ ①。"], ["come…話し相手のところへ行く"], ["× ④ I'm going. → 日本語の「行く」につられない"], P("A: Ken, dinner is ready!<br>B: OK. (　)　① I'm coming.　② I'm going.", "", "① I'm coming.", "")),
])

def vocab(rows):
    return '<div class="cap" style="margin-top:1mm">重要語句（読み）</div>' + table(["英語", "読み", "意味"], rows)

def eq(no, jp, en, words, ans, fig, steps, terms, miss, prac):
    return Q(no, jp, f"「{jp}」で、（　）の中の4番目の語（句）。", f"{jp}<br>{en}<br>{words}", fig, ans, steps, terms, miss, prac)

E = dict(id="大問E", title="並べかえ（4番目の語）", intro='<div class="intro"><div class="cap">並べかえの手順</div>①文の種類 → ②主語 → ③動詞のかたまり → ④何を・だれに → ⑤時・場所 → ⑥残りの語。</div>', qs=[
 eq("(1)", "駅へ行く道を教えてくれませんか。", "(　) to the station?", "① you　② me　③ tell　④ would　⑤ the way", "② me", cards(["④ Would", "① you", "③ tell"], "c1") + cards(["{{② me}}", "⑤ the way"], "c2"), ["Would you 〜?（〜してくれませんか）。", "tell ＋ 人 ＋ もの → tell me the way。4番目は me。"], ["Would you 〜?…ていねいなお願い"], ["× tell the way me → 人が先"], P("写真を見せてくれませんか。<br>(① you ② show ③ would ④ me) the pictures? 4番目は？", "Would you show me。", "④ me", "")),
 eq("(2)", "その知らせを聞いて私はうれしくなった。", "(　).", "① the　② news　③ me　④ made　⑤ happy", "③ me", cards(["① The", "② news", "④ made"], "c1") + cards(["{{③ me}}", "⑤ happy"], "c2"), ["主語は「その知らせ」→ The news made。", "make ＋ 人 ＋ 状態 → made me happy。4番目は me。"], ["make A B…AをBにする"], ["× I made the news happy"], P("その映画は私を悲しくさせた。<br>The movie (① me ② made ③ sad). 2番目は？", "made me sad。", "① me", "")),
 eq("(3)", "あなたは日本に住んでどのくらいになりますか。", "(　) in Japan?", "① lived　② long　③ how　④ you　⑤ have", "④ you", cards(["③ How", "② long"], "c1") + cards(["⑤ have", "{{④ you}}", "① lived"], "c2"), ["期間 → How long。", "現在完了の疑問文 have you lived。4番目は you。"], ["How long have you 〜?…どのくらい〜していますか"], ["× How long you have lived"], P("どのくらい英語を勉強していますか。<br>How long (① you ② studied ③ have) English? 2番目は？", "have you studied。", "① you", "")),
 eq("(4)", "健は英語を話すのが得意です。", "Ken (　) English.", "① good　② of　③ is　④ a　⑤ speaker", "⑤ speaker", cards(["③ is", "④ a", "① good"], "c1") + cards(["{{⑤ speaker}}", "② of"], "c2"), ["「得意」＝a good speaker of English（英語の上手な話し手）。", "4番目は speaker。"], ["a good 〜er…〜するのが上手な人"], ["× is good of speaker"], P("彼女は泳ぐのが得意だ。<br>She is (① swimmer ② good ③ a). 3番目は？", "a good swimmer。", "① swimmer", "")),
 eq("(5)", "向こうで野球をしている男の子は弟です。", "The (　) is my brother.", "① playing　② over　③ boy　④ there　⑤ baseball", "② over", cards(["③ boy"], "c1") + '<span class="arrow">←</span>' + cards(["① playing", "⑤ baseball", "{{② over}}", "④ there"], "c2"), ["主語：The boy ← playing baseball over there（後ろから説明）。", "4番目は over。"], ["〜ing の後置修飾"], ["× The playing boy baseball"], P("木の下で本を読んでいる女の子 ＝ the girl (① reading ② under ③ a book) the tree. 3番目は？", "", "② under", "")),
])

F_PASS = ('<div class="passage"><div class="cap">本文の要点とスラッシュ訳（太平洋ゴミベルト）</div>'
 + sl("The garbage gathers / [[almost directly in the center]] of the ocean.", "ゴミは集まる / 海のほぼ真ん中に（直接）")
 + sl("[[about 50% of the 80,000 tons]] of garbage / is fishing nets / The rest is / plastic measuring 5 cm or more.", "8万トンのゴミの約50％は / 漁網だ / 残りは / 5cm以上のプラスチック")
 + sl("The majority of the plastic garbage is / [[plastic bottles]] and other items / thrown away on beaches and in rivers.", "プラスチックゴミの大半は / ペットボトルなど / 浜や川に捨てられたもの")
 + sl("If plastic enters the body of a seabird, / [[it will damage the bird's stomach]] / and other inner parts.", "プラスチックが海鳥の体に入ると / 胃をいためる / ほかの内臓も")
 + sl("Regardless of the size, / [[the properties of plastic will not change]] / even after hundreds of years.", "大きさに関係なく / プラスチックの性質は変わらない / 何百年たっても")
 + sl("Microplastics are so small / that [[if you try to remove them, / you will also remove the plankton]].", "マイクロプラスチックはとても小さい / 取り除こうとすると / プランクトンも取り除いてしまう")
 + sl("We should / [[never throw trash into the ocean or rivers]]. / And we must try to consume / as few things as possible", "私たちは〜すべきだ / 海や川にゴミを捨てない / そして消費するように / できるだけ少なく") + vocab([["garbage", "ガービッジ", "ゴミ"], ["current", "カーレント", "海流"], ["equipment", "イクウィップメント", "道具"], ["harmful", "ハームフル", "有害な"], ["remove", "リムーヴ", "取り除く"], ["consume", "コンスーム", "消費する"]]) + '</div>')

F = dict(id="大問F", title="長文読解（説明文：太平洋ゴミベルト）", passage=F_PASS, qs=[
 Q("(1)", "当てはまらないもの", "太平洋ゴミベルトの説明として当てはまらないもの。", "① 海流や風でゴミが集まった ② 太平洋の中心に間接的にゴミが集まった ③ 世界のあちこちに似た地帯 ④ 最大で日本の約4倍",
   three("本文は？", "[[almost directly in the center]]（ほぼ直接、真ん中に）", "「間接的に」がちがう → ②"), "②", ["directly＝直接に。", "②の「間接的に」は反対 → ②。"], ["directly…直接に"], ["× ④ → four times the size of Japan で合っている"], P("The birds fly directly to the island.　directly の意味は？　① 直接に　② ゆっくり", "", "① 直接に", "")),
 Q("(2)", "当てはまらないもの", "Scientific Reports の内容として当てはまらないもの。", "① 約50％は網・道具、残りは5cm以上のプラ ② 沈没船・津波由来の道具 ③ ゴミの大半はレジ袋や家庭用ゴミ袋 ④ プラゴミの大半はペットボトルなど",
   three("大半は？", "[[plastic bottles]] and other items", "レジ袋とは書いていない → ③"), "③", ["プラスチックの大半はペットボトルなど。", "レジ袋・ゴミ袋は出てこない → ③。"], ["majority…大部分"], ["× ④ → 本文と同じ"], P("The majority of students walk to school.　意味は？　① 生徒の大部分が歩いて通う　② 少しの生徒が歩く", "", "①", "")),
 Q("(3)", "海のゴミ", "最も適切なもの。", "① 水鳥に入ってもあまり害にならない ② プラスチックが水鳥の体内に入ると、胃や他の内臓に損害を与える可能性がある ③ 1960年に約90％ ④ 現在ほぼ100％",
   oxtable([["①", "あまり害にならない", "×", "especially harmful"], ["②", "胃・内臓をいためる", "○", "[[damage the bird's stomach]]"], ["③", "1960年に90％", "×", "1960年は5％、今は90％"], ["④", "現在ほぼ100％", "×", "100％は2050年の予測"]]), "②", ["数字は年と組み合わせて確かめる。", "→ ②。"], ["harmful…有害な"], ["× ④ → 「by 2050（2050年までに）」の話"], P("In 2000, 10% of people had phones. Now 90% do.　2000年は？　① 10％　② 90％", "", "① 10％", "")),
 Q("(4)", "当てはまらないもの", "マイクロプラスチックの説明として当てはまらないもの。", "① 波や日光で小さくなった ② 何百年か後に少しずつ変化していく ③ 水銀などを吸収 ④ 人間や生態系に悪影響の可能性",
   three("本文は？", "[[will not change even after hundreds of years]]", "「変化していく」は反対 → ②"), "②", ["not change（変わらない）。", "②は反対 → ②。"], ["property…性質"], ["× ③ → absorbs mercury で合っている"], P("Gold will not change color.　意味は？　① 金は色が変わらない　② 色が変わる", "", "①", "")),
 Q("(5)", "片づけられない理由", "マイクロプラスチックを片づけるのがほぼ不可能な理由。", "① 国内生産量 ② 専門家の指摘 ③ 経済的発展 ④ あまりに小さいので、水中のプランクトンごと除去してしまう可能性があるから",
   three("直後の文", "so small that [[you will also remove the plankton]]", "→ ④"), "④", ["傍線部のすぐ後ろが理由。", "→ ④。"], ["so 〜 that …＝とても〜なので…"], ["× ① → 「国内」ではなく worldwide"], P("The box is so heavy that I can't carry it.　理由は？　① とても重い　② 小さい", "", "① とても重い", "")),
 Q("(6)", "本文と合うもの", "本文の内容に合うもの。", "① 環境団体が一定の成果 ② 我々はゴミを海や川に捨てず、ゴミを出さないように努力すべきである ③ 努力もむなしく ④ 分別",
   three("筆者の主張", "[[never throw trash into the ocean or rivers]]／consume as few things as possible", "→ ②"), "②", ["最後の段落 What we should do is simple. のあと。", "→ ②。"], ["consume…消費する"], ["× ① → 成果があったとは書いていない"], P("（本文）We should turn off lights. 合うのは？　① 電気を消すべき　② つけておくべき", "", "①", "")),
])

G_PASS = ('<div class="passage"><div class="cap">本文の要点とスラッシュ訳（地下鉄の英雄）</div>'
 + sl("a young college student / [[suddenly began to shake]], / then he fell to the floor.", "若い大学生が / 突然震えだし / 床に倒れた")
 + sl("Wesley and two other women / [[tried to help]] the young man", "ウェズリーとほかの2人の女性が / 若者を助けようとした")
 + sl("he stood up, / then suddenly [[fell over backward — right onto the train tracks]].", "彼は立ち上がり / 突然後ろに倒れた ― 線路の上に")
 + sl("He asked one of the women / to watch his daughters, / and jumped down onto the tracks.", "女性の1人に頼んだ / 娘たちを見ていてと / そして線路に飛び降りた")
 + sl("he pushed the student / into [[the low space between the tracks]], / and then lay on top of him.", "学生を押しこんだ / レールの間の低いすき間に / そして上にふせた")
 + sl("“[[We're OK down here!]]” / The crowd … burst into cheers.", "「下はだいじょうぶ！」 / 人々は歓声をあげた")
 + sl("the school … offered / to teach [[Wesley's daughters]] for free.", "（学生の）学校は申し出た / ウェズリーの娘たちを無料で教えると")
 + sl("Wesley simply headed off to work. / [[He was happy to have done the right thing.]]", "ウェズリーはそのまま仕事へ向かった / 正しいことをしてうれしかった") + vocab([["subway", "サブウェイ", "地下鉄"], ["track", "トラック", "線路"], ["platform", "プラットフォーム", "ホーム"], ["cheer", "チア", "歓声"], ["praise", "プレイズ", "称賛"], ["for free", "フォー フリー", "無料で"]]) + '</div>')

G = dict(id="大問G", title="長文読解（物語：地下鉄の救助）", passage=G_PASS, qs=[
 Q("(1)", "当てはまらないもの", "電車を待っている間に起こったこととして当てはまらないもの。", "① 大学生が震えだし床に倒れた ② Wesleyと2人の女性が助けようとした ③ よろよろ立ち、後ろに倒れた ④ Wesleyと若い大学生はまさに線路上に降りるところだった",
   oxtable([["①", "震えて倒れた", "○", "began to shake … fell"], ["②", "3人で助けた", "○", "tried to help"], ["③", "後ろに倒れた", "○", "fell over backward"], ["④", "2人で線路に降りるところ", "×", "学生は倒れて落ちた"]]), "④", ["学生は自分から降りたのではなく、倒れて落ちた → ④。"], ["backward…後ろへ"], ["× ③ → 本文どおり"], P("He fell onto the tracks.　意味は？　① 線路に落ちた　② 線路に降りた", "", "①", "")),
 Q("(2)", "当てはまらないもの", "Wesley acted quickly の行動として当てはまらないもの。", "① 娘を女性に預けて飛び降りた ② ホームに戻そうとした ③ 腕や足を押さえた ④ ホームと線路の間の狭い場所に押し込めた",
   three("押しこんだ場所", "[[the low space between the tracks]]（レールとレールの間）", "「ホームと線路の間」ではない → ④"), "④", ["between the tracks＝レールの間。", "→ ④がちがう。"], ["track…線路（レール）"], ["× ② → had hoped to lift … onto the platform で合う"], P("between the two houses の意味は？　① 2つの家の間　② 家の上", "", "①", "")),
 Q("(3)", "歓声の理由", "人々が歓声をあげた理由。", "① 女性たち ② 娘たち ③ 友人 ④ Wesleyと若い大学生が助かったから", three("直前", "電車の下から[[We're OK down here!]]", "下にいた2人＝ウェズリーと学生 → ④"), "④", ["電車の下にいたのは2人の男性。", "→ ④。"], ["burst into cheers…歓声をあげる"], ["× ② → 娘たちはホームにいた"], P("“We're safe!” と言ったのは？（電車の下にいたのは A と B）　① A と B　② 駅員", "", "①", "")),
 Q("(4)", "当てはまらないもの", "称賛の結果として当てはまらないもの。", "① 1万ドルの小切手 ② 1年間無料で地下鉄 ③ 1週間ディズニーワールド ④ Wesleyは無償で大学教育を受けられる",
   three("だれが教わる？", "to teach [[Wesley's daughters]] for free", "Wesley 本人ではない → ④"), "④", ["無料で教わるのは娘たち。", "→ ④。"], ["for free…無料で"], ["× ① → $10,000 で合っている"], P("The school taught his son for free.　無料で教わったのは？　① 息子　② 彼", "", "① 息子", "")),
 Q("(5)", "その日の心情", "この日の Wesley の心情。", "① 帰宅してほっと ② 驚きで一杯 ③ わくわく ④ 正しいと思うことをして、晴れ晴れとした気持ち", three("最後の文", "[[He was happy to have done the right thing.]]", "→ ④"), "④", ["最後の文がそのまま答え。", "→ ④。"], ["the right thing…正しいこと"], ["× ① → 家ではなく仕事へ行った"], P("She was happy to help the old man.　気持ちは？　① 助けてうれしい　② 悲しい", "", "①", "")),
])

H_PASS = ('<div class="passage"><div class="cap">本文の要点とスラッシュ訳（白いバラ）</div>'
 + sl("“[[This is going to take forever.]]” / … I have to wait in line forever", "「これはずっと時間がかかるぞ」 / 列にずっと並ばなければならない")
 + sl("“[[Kelly is gone.]] / Daddy says / that [[Mommy is also going soon]]”", "「ケリーは死んでしまった / パパが言うには / ママももうすぐ行ってしまう」")
 + sl("I added some of my money to his / without him seeing", "私は自分のお金を彼のお金に加えた / 彼に見られないように")
 + sl("[[a drunk driver had hit a car]] / carrying a young woman and a little girl.", "飲酒運転の車がぶつかった / 若い女性と小さな女の子が乗った車に")
 + sl("I couldn't stop myself / from [[buying a bunch of white roses]] / and going to the funeral home", "自分をおさえられなかった / 白いバラの花束を買って / 葬儀場へ行くのを")
 + sl("the young woman was holding / a beautiful white rose / The little boy was sitting in the front row, / crying", "若い女性は持っていた / 美しい白いバラを / 少年は最前列にすわって / 泣いていた") + vocab([["forever", "フォレヴァー", "ずっと"], ["wallet", "ウォレット", "さいふ"], ["drunk", "ドランク", "酒に酔った"], ["funeral", "フューネラル", "葬儀"], ["a bunch of", "ア バンチ オヴ", "〜の束"], ["row", "ロウ", "列"]]) + '</div>')

H = dict(id="大問H", title="長文読解（物語：白いバラ）", passage=H_PASS, qs=[
 Q("(1)", "クリスマス前日", "この日の説明。", "① 贈り物を買うのにかなりの時間がかかる ② デパートが良い ③ 大きな駐車場が便利 ④ 大金", three("「私」の考え", "[[This is going to take forever.]]", "とても時間がかかる → ①"), "①", ["take forever＝ずっと時間がかかる。", "→ ①。"], ["forever…永遠に"], ["× ③ → 駐車場所を見つけるのが大変、と言っている"], P("It takes a long time.　意味は？　① 長い時間がかかる　② 短い", "", "①", "")),
 Q("(2)", "サンタが届けられない理由", "理由。", "① 引っ越した ② 遊びに行った ③ Kellyは死んでしまっていたから ④ 出かけた", three("次の文", "[[Kelly is gone.]]（いなくなった＝亡くなった）／ママも[[take the doll with her]]", "→ ③"), "③", ["be gone＝いなくなった。ママが人形を持って行く → 天国。", "→ ③。"], ["be gone…いなくなった（亡くなった）"], ["× ④ → 「出かけた」なら届けられる"], P("My grandfather is gone. の意味としてあり得るのは？　① 亡くなった　② 来た", "", "①", "")),
 Q("(3)", "心臓が止まりそう", "理由。", "① 母親も死にそうだと聞いたから ② 心臓が弱い ③ 父親に驚かされた ④ 少年が遠くへ", three("直前", "[[Mommy is also going soon]]", "→ ①"), "①", ["直前の少年の言葉。", "ママももうすぐ（天国へ）行く → ①。"], ["My heart nearly stopped.…心臓が止まりそうだった（とてもおどろいた）"], ["× ② → 体の話ではない"], P("（本文）He said his dog died. My heart nearly stopped.　理由は？　① 犬が死んだと聞いた", "", "①", "")),
 Q("(4)", "お金を出した目的", "目的。", "① 母親に ② 人形を買うお金を少年にあげるため ③ 妹に ④ 父親に", three("その後", "お金を加える → [[There was enough for the doll]]", "→ ②"), "②", ["少年はお金が足りず人形を買えなかった。", "→ ②。"], ["wallet…さいふ"], ["× ③ → バラは少年が自分で買う"], P("I gave her some money for the book.　目的は？　① 本を買うため　② 花", "", "①", "")),
 Q("(5)", "2日後に知ったこと", "最も適切なもの。", "① 母親の運転 ② 飲酒運転の車が原因となり、若い女性と小さな女の子が亡くなったこと ③ 父親の運転 ④ 父親と妹", three("新聞", "[[a drunk driver had hit a car]] → 女の子はすぐ、母親は数日後に亡くなった", "→ ②"), "②", ["drunk driver＝飲酒運転の人。", "→ ②。"], ["drunk…酒に酔った"], ["× ① → 母親は運転していない"], P("a drunk driver の意味は？　① 酒に酔った運転手　② 眠い運転手", "", "①", "")),
 Q("(6)", "本文と合うもの", "本文の内容に合うもの。", "① 女の子が白いバラ ② 泣き崩れる少年の母親 ③ 最前列で泣く父親 ④ 著者は一束の白いバラを持って少年の母親の葬儀場に向かった",
   oxtable([["①", "女の子が白いバラ", "×", "持っていたのは若い女性（母親）"], ["②", "泣く母親", "×", "母親は亡くなった"], ["③", "最前列の父親", "×", "最前列は少年"], ["④", "白いバラを買って葬儀場へ", "○", "[[buying a bunch of white roses]]"]]), "④", ["人物をまちがえないように確かめる。", "→ ④。"], ["funeral…葬儀"], ["× ③ → front row にいたのは little boy"], P("（本文）The boy sat in the front row.　最前列にいたのは？　① 少年　② 父親", "", "① 少年", "")),
])

DAIMON = [A, B, C, D, E, F, G, H]
