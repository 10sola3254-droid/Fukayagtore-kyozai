# -*- coding: utf-8 -*-
from tk import *

PM = [("本文1", "伊藤先生：来月けやき市へ校外学習。<b>9時に公園集合 → 3時までに公園にもどる</b>。チェックポイントの場所を班で選んでほしい（並べかえ）。タクシー×、3,000円まで"),
      ("本文2", "Ken：さくら草タワー（展望デッキ・プラネタリウム）。Yui：両方だといくら？【A】円。（望むこと全部）は難しい。Emma：<b>学生割引でもまだ高い</b>"),
      ("本文3", "Yui：科学博物館（バス10分）。キャンパスを歩きたい（<b>大学に行ったことがないから</b>）。Emma：伝統的な建物。Ken：動物園は広い。Yui：動物園は遠い"),
      ("本文4", "Emma：工芸センターで扇子づくり（10時と2時、約2時間）。公園から近い？ → <b>バスに乗らないといけない</b>")]

TB = ('<table class="dt"><tr><th>年れい</th><th>展望デッキ または プラネタリウム</th><th>セット（両方）</th></tr>'
      '<tr><td>大人（13才以上）</td><td>1,500円</td><td><b>2,700円</b></td></tr><tr><td>子ども（6〜12才）</td><td>800円</td><td>1,300円</td></tr><tr><td>6才未満</td><td>500円</td><td>700円</td></tr>'
      '<tr><td colspan="3">60才をこえる人は200円引き。　<span class="hl">学生は10パーセント引き。</span></td></tr></table>')

HEAD = daimon(2, "校外学習の行き先を決める話し合い", "28点",
    "伊藤先生が<b>校外学習</b>（けやき市）の説明をして、Ken・Yui・Emma が班で<b>チェックポイントの場所</b>を話し合う。学力検査の大問4と同じ場面だが、問題がちがう。"
    "<br><b>問題には「本文1」「本文3」と場所が書いてある。</b>その本文だけ読めばよい。",
    [("問1", "語の並べかえ（want you to ～）", "4点", 2), ("問2", "本文1と合う文を選ぶ", "3点", 3), ("問3", "料金表から A を計算", "3点", 2), ("問4", "日本語に合う3語", "4点", 2),
     ("問5", "なぜ？ 英語で答える", "4点", 2), ("問6", "合う文の続きを選ぶ ⑴⑵", "各3点", 3), ("問7", "会話の（　）に3語以上", "4点", 2)],
    first_=True, extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問2 問1", "語を並べかえる（want 人 to ～）", "4点") +
 mondai("〔 to / to / you / place / want / visit / choose / which 〕を並べかえなさい。<br><span class='en'>Today, I〔　　　　　　〕as a check point in a group discussion.</span>") +
 yaru("「みなさんに、<b>どの場所を訪れるか選んでほしい</b>」の文にする。") +
 dougu("2つの形", tiles([("want you", "あなたたちに", 1, "①"), ("to choose", "選んでほしい", 4, "②"), ("which place", "どの場所を", 2, "③"), ("to visit", "訪れるか", 3, "④")]) +
  dt(["形", "意味"], [["want ＋ 人 ＋ to ＋ 動詞", "人に～してほしい"], ["which ＋ 名詞 ＋ to ＋ 動詞", "どの～を…するか"]])) +
 first("I のあとに <b>want</b> を置く。", "I のすぐあとは動詞。want しかない。") +
 step(1, "マスに入れる", boxes([("I", "", "fix"), ("want", "", "a"), ("you", "あなたたちに", "a"), ("to", "", "a"), ("choose", "選んでほしい", "a"), ("which", "どの", "a"), ("place", "場所を", "a"), ("to", "", "a"), ("visit", "訪れるか", "a")])) +
 kotae("want you to choose which place to visit", ["Today, I〔 <span class='r'>want you to choose which place to visit</span> 〕as a check point …"]) +
 machi(["want to choose you と書く。→「あなたを選びたい」になる。", "which to visit place と書く。→ which のすぐあとに place。"]))

q2 = (qhead("大問2 問2", "本文1と合う文を選ぶ", "3点") +
 mondai("本文1の内容と合うものを選びなさい。<br><span class='small'>ア 生徒は当日、同じ公園に2回来なければならない。　イ 生徒は宿題として、表の場所について調べなければならない。<br>"
        "ウ 生徒は話し合いで、公園で何を買うかを決める。　エ 生徒は伊藤先生が教室でくれる1日バス券を使う。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("ア〜エを本文1とくらべて×を消す。アの「2回」は、本文の<b>集合</b>と<b>もどる</b>を数えて確かめる。") +
 dougu("言葉", dt(["英語", "意味"], [["meet at ～", "～に集合する"], ["come back to ～", "～にもどる"], ["twice", "2回"]])) +
 first("本文1で <b>park</b> をさがす。", "アの the same park（同じ公園）を確かめる。") +
 step(1, "本文1", pmap(PM, 0) +
  wg("we will|!meet at Keyaki West Park|at 9 a.m.", "私たちは|けやき西公園に集合する|午前9時に", "午前9時にけやき西公園に集合します。", spk="Mr. Ito") +
  wg("Each group will start there|!and come back to the park|by 3 p.m.", "各班はそこから出発し|公園にもどる|午後3時までに", "午後3時までに公園にもどります。") +
  "<p>集合（1回）＋もどる（2回）→ <b>同じ公園に2回</b> → ア。</p>") +
 step(2, "ほかを消す", ox([("ア", "同じ公園に2回", "○", "○", "集合ともどる"), ("イ", "宿題で調べる", "×", "ない", "言っていない"), ("ウ", "公園で買う物", "×", "話", "話し合うのは行き先"), ("エ", "1日バス券", "×", "ない", "出てこない")])) +
 kotae("ア") +
 machi(["本文に twice がないので×にする。→ 集合ともどるを数えて自分で判断する。"]))

q3 = (qhead("大問2 問3", "料金表から A を計算する", "3点") +
 mondai("空欄 A にあてはまるものを選びなさい。ア 1,500　イ 2,430　ウ 2,700　エ 2,970" + TB) +
 yaru("中学生が<b>両方</b>（セット）に入るときの値段を計算する。") +
 dougu("料金表の読み方", "<p>中学生は13才以上 → <b>大人</b>の行。学生は<b>10％引き</b>（料金表の下）。</p>") +
 first("本文2で <b>both</b>（両方）をさがす。", "1つだけか両方かで、使う列がちがう。") +
 step(1, "本文2", wg("How much is a ticket|for|^both|the observation deck and the planetarium?", "チケットはいくら？|～の|両方|展望デッキとプラネタリウム", "両方のチケットはいくら？", spk="Yui")) +
 step(2, "計算する", dt(["", "計算"], [["大人のセット", "2,700円"], ["10％", "2,700 ÷ 10 ＝ 270円"], ["学生", "2,700 − 270 ＝ <b class='r'>2,430円</b>"]])) +
 kotae("イ") +
 machi(["ウ（2,700円）にする。→ 学生は10％引き。Emma の「学生割引があっても」がヒント。"]))

q4 = (qhead("大問2 問4", "「私たちが望むことをすべて」を3語で", "4点") +
 mondai("下線部が「私たちが望むことをすべてすることは難しい。」という意味になるように、（　）に適切な3語の英語を書きなさい。<br><span class='en'>It's difficult to do（　　　　）.</span>") +
 yaru("「<b>私たちが望むことすべて</b>」を3語にする。") +
 dougu("everything ＋ だれが ＋ する", tiles([("everything", "すべてのこと", 1, "①"), ("we", "私たちが", 2, "②"), ("want", "望む", 4, "③")]) +
  "<p>everything のうしろに「だれが＋する」を続けると、「<b>～が…するすべてのこと</b>」。</p>") +
 first("「すべて」→ everything を1語目にする。", "3語なので、残りは「私たちが望む」の2語。") +
 step(1, "マスに入れる", boxes([("It's difficult to do", "", "fix"), ("everything", "すべて", "a"), ("we", "私たちが", "a"), ("want", "望む", "a"), (".", "", "fix")])) +
 kotae("everything we want", ["It's difficult to do（ <span class='r'>everything we want</span> ）."]) +
 machi(["what we want と書く。→「すべて」が入っていない。", "everything we wants と書く。→ we のあとは want。"]))

q5 = (qhead("大問2 問5", "なぜ？ 英語で答える", "4点") +
 mondai("<span class='en'>Why does Yui want to walk around the campus?</span>") +
 yaru("ユイがキャンパスを歩きたい<b>理由</b>を、<b>because</b> のあとから写す。") +
 dougu("答え方", dt(["質問", "答え"], [["Why ～?", "<b>Because</b> ＋ だれが ＋ どうする."], ["本文の I（ユイ）", "答えでは <b>she</b>（have → <b>has</b>）"]])) +
 first("本文3で <b>walk around the campus</b> をさがす。", "質問と同じ言葉の文のうしろに because がある。") +
 step(1, "本文3", pmap(PM, 2) +
  wg("Also,|I want to|^walk around the campus|*because|!I have never been to|!a university campus.", "それに|～したい|キャンパスを歩き回る|なぜなら|行ったことがない|大学のキャンパスに",
     "大学のキャンパスに行ったことがないので、キャンパスを歩き回りたい。", spk="Yui")) +
 step(2, "I → she にかえる", boxes([("Because", "", "a"), ("she", "彼女は", "a"), ("has", "", "a"), ("never", "一度も～ない", "a"), ("been", "行った", "a"), ("to", "", "a"), ("a", "", "a"), ("university", "大学", "a"), ("campus.", "キャンパス", "a")])) +
 kotae("Because she has never been to a university campus.", ["<span class='r'>Because she has never been to a university campus.</span>"]) +
 machi(["Because I have … と書く。→ ユイのことなので she has。"]))

q6 = (qhead("大問2 問6", "合う文の続きを選ぶ ⑴⑵", "各3点（6点）") +
 mondai("<span class='small'>⑴ 話し合いによると、ア 動物園は動物と植物の歴史を展示している。　イ 工芸センターへはバスに乗って行かなければならない。　ウ ユイは2時間で作り終えられないか心配している。　エ 扇子が高いので Ken は Emma の案に反対している。<br>"
        "⑵ 話し合いで Emma が心配しているのは、ア 券は安いが動物園が公園から遠すぎること。　イ 教室をのがすと2時間待つこと。　ウ 両方行くと割引されること。　エ 学生割引があってもセット券がまだ高いこと。</span>",
        "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("⑴は本文全体、⑵は<b>Emma の言葉</b>だけを見る。") +
 dougu("人のひっかけ", "<p>「Emma is worried」→ <b>Emma のせりふ</b>の中だけでさがす。ほかの人が言ったことは×。</p>") +
 first("⑴イの bus を本文4でさがす。", "選択肢の言葉がそのまま本文にある。") +
 step(1, "⑴ 本文4", pmap(PM, 3) +
  wg("Is it near Keyaki West Park?", "けやき西公園から近い？", "", spk="Yui") + wg("No,|!we have to take a bus.", "いいえ|バスに乗らないといけない", "いいえ、バスに乗らないといけない。", spk="Emma") +
  ox([("ア", "動物園が歴史を展示", "×", "話", "歴史は博物館"), ("イ", "工芸センターへはバス", "○", "○", "上の文"), ("ウ", "ユイが2時間を心配", "×", "ない", "言っていない"), ("エ", "Ken が反対", "×", "ない", "言っていない")])) +
 step(2, "⑵ 本文2の Emma", pmap(PM, 1) +
  wg("*Though|we get a student discount,|!it's still expensive.", "～だけれど|学生割引がある|まだ高い", "学生割引があっても、まだ高い。", spk="Emma") +
  ox([("ア", "動物園が遠い", "×", "人", "言ったのは Yui"), ("イ", "2時間待つ", "×", "ない", "言っていない"), ("ウ", "割引される", "×", "話", "心配ではない"), ("エ", "まだ高い", "○", "○", "上の文")])) +
 kotae("⑴ イ　⑵ エ") +
 machi(["⑵アにする。→ 動物園が遠いと言ったのは<b>ユイ</b>。"]))

q7 = (qhead("大問2 問7", "会話の（　）に3語以上の英語を書く", "4点") +
 mondai("<span class='en'>Mr. Ito: Good.（　　　　）place to the other students in your group?<br>Emma: I did. Everyone agreed with my idea.</span>") +
 yaru("エマの答え「<b>I did.</b>」から、先生は <b>Did you ～?</b> と聞いたとわかる。「みんなにその場所を説明した？」を書く。") +
 dougu("答えから質問を決める", dt(["答え", "質問の始まり"], [["I did.（しました）", "<b>Did you</b> ＋ 動詞の元の形 ～?"]]) +
  tiles([("Did you", "～した？", 0), ("explain", "説明する", 4), ("the", "その", 1), ("place", "場所を", 0)])) +
 first("I did. を見て、Did you を最初に置く。", "答えの形と質問の形はセット。") +
 step(1, "マスに入れる", boxes([("Did", "", "a"), ("you", "", "a"), ("explain", "説明する", "a"), ("the", "その", "a"), ("place to the other students …?", "", "fix")])) +
 kotae("Did you explain the", ["（ <span class='r'>Did you explain the</span> ）place to the other students in your group?"], note="Did you introduce the なども正解") +
 machi(["Did you explained と書く。→ Did のあとは元の形。", "Do you と書く。→ 答えが I did.（過去）なので Did。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7]
