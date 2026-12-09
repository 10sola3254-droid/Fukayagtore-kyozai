# -*- coding: utf-8 -*-
from nt import *
import nt
s = Src(nt.KEY, 5)

HEAD = daimon2(5, "長文（説明文：AI）",
    "今のAIは、昔のコンピューターと大きくちがい、<b>例（データ）から学んでパターンを見つける</b>。大切な言葉に注目する「<b>アテンション</b>」というしくみがある。"
    "でもAIは人間のように理解したり考えたりはしない。だから<b>道具として使い、自分でも考える</b>ことが大切、という説明文。",
    [("問1", "下線部と同じ意味の英文", 2), ("問2", "attention のはたらき", 3), ("問3", "It が指すもの", 2), ("問4", "並べかえ（3番目と5番目）", 2),
     ("問5", "AIの「考える」とは", 2), ("問6", "（㋕）道具として使い、～としてではなく", 2), ("問7", "本文と合う英文", 3)],
    extra=dougu("本文の地図（日本語で）", pm(s) + "<p>説明文は、段落ごとに話が1つ。地図で段落をえらんでから読む。</p>"))

q1 = (qhead("大問5 問1", "下線部と同じ意味の英文", "") + mondai(s.prob(1)) +
 yaru("下線部「今のAIは、昔のコンピューターと<b>大きくちがう</b>」と同じ意味の文を選ぶ。") +
 dougu("「ちがう」と「同じ」の言葉", dt(["英語", "意味"], [["very different", "大きくちがう"], ["<span class='r'>big differences</span>", "<span class='r'>大きなちがい</span>"], ["the same ／ almost the same", "同じ／ほとんど同じ"], ["not … different", "ちがわない（＝同じ）"]])) +
 first("①〜④が「ちがう」か「同じ」かだけを見る。", "下線部は「ちがう」。「同じ」の意味の選択肢は全部×。") +
 step(1, "下線部", pm(s, 0) + sen(s.S("But modern AI"), "^1", "でも、今のAI（人工知能）の技術は、昔のコンピューターの技術と大きくちがう。")) +
 step(2, "「同じ」を消す", oxs(s, 1)) +
 kotae("④", note="大きなちがいがある") +
 machi(["② にする。→ different があっても、前に <b>not</b>（ちがわない＝同じ）。not を見落とさない。"]))

q2 = (qhead("大問5 問2", "attention のはたらき", "") + mondai(s.prob(2)) +
 yaru("attention（アテンション）が<b>何をするしくみか</b>を選ぶ。") +
 dougu("むずかしい語は、すぐ後ろの文が説明している", "<p>It helps AI ～（それはAIが～するのを助ける）の文が、attention の説明になっている。</p>") +
 first("下線部のすぐ次の文を読む。", "It（それ）＝ attention。何を助けるかが書いてある。") +
 step(1, "次の文", pm(s, 2) + sen(s.S("One of the most important tools"), "^1", "AIのいちばん大切な道具の1つは、アテンションとよばれる。") +
  sen(s.S("It helps AI focus"), "!0 !1", "それは、AIが大切な言葉や情報の一部に集中するのを助ける。") +
  "<p>focus on important words（大切な言葉に集中する）＝ ③「大切な言葉などに注目する」。</p>") +
 step(2, "選択肢を消す", oxs(s, 2)) +
 kotae("③", note="大切な言葉などに注目する仕組み") +
 machi(["② 感情をもって読む にする。→ 第5段落に It does not have feelings（感情はない）とある。"]))

q3 = (qhead("大問5 問3", "It が指すもの", "") + mondai(s.prob(3)) +
 yaru("「<b>それ</b>はキーワードに集中して、よい答えを出す」の「それ」を選ぶ。") +
 dougu("段落の話の中心（主語）を見る", "<p>第4段落は、はじめから最後まで <b>Attention</b>（＝ the tool）の話。It に入れて意味が通るか確かめる。</p>") +
 first("第4段落の最初の文の主語を見る。", "Attention helps AI ～ で始まっている。") +
 step(1, "段落の最初の文と下線部", pm(s, 3) + sen(s.S("helps AI / by paying attention"), "!0 ^2") +
  sen(s.S("It focuses on the keywords"), "*0 ^0", "それはキーワードに集中し、できるだけよい答えを出す。") +
  "<p>paying attention to keywords ＝ focuses on the keywords（言いかえ）→ It ＝ Attention。</p>") +
 step(2, "It に入れて読む", oxs(s, 3)) +
 kotae("②　Attention", note="アテンション") +
 machi(["すぐ前の the sentence（文）にする。→ 文はキーワードに集中しない。It に入れて読む。"]))

q4 = (qhead("大問5 問4", "並べかえ（3番目と5番目）", "") + mondai(s.prob(4)) +
 yaru("日本文「AIは<b>人間がするように</b>は物事を<b>理解しない</b>」に合わせて7語を並べ、3番目と5番目を答える。") +
 dougu("like ＝「～のように」", tiles([("like", "～のように", 3), ("humans", "人間が", 2), ("do", "する（文の外）", 0)]) +
  "<p>like は「好き」だけでなく、<b>「～のように」</b>の意味もある。like humans do ＝ 人間がするように。</p>") +
 first("骨組み「AIは物事を理解しない」を作る。", "does not understand（理解しない）で3語がまとまる。") +
 step(1, "骨組み", tiles([("AI", "1", 1), ("does not", "2・5 しない", 4), ("understand", "7 理解する", 4), ("things", "6 物事を", 2)])) +
 step(2, "全部並べてから数える",
  boxes([("AI", "1", "a"), ("does", "2", "a"), ("not", "5", "a"), ("understand", "7", "a"), ("things", "6", "a"), ("like", "4", "a"), ("humans", "3", "a"), ("do.", "", "fix")]) +
  "<p>3番目 ＝ <span class='r'>not（5）</span>、5番目 ＝ <span class='r'>things（6）</span> → 5－6。</p>") +
 kotae("④　5－6", ["But AI does not understand things like humans do."]) +
 machi(["like を「好き」と考えて、does not like にする。→ understand（理解する）が動詞。like は「～のように」。"]))

q5 = (qhead("大問5 問5", "AIの「考える」とは", "") + mondai(s.prob(5)) +
 yaru("AIは人のように「考えている」のではない。<b>では何をしているのか</b>を選ぶ。") +
 dougu("not の文は「かわりに何？」をさがす", "<p>「～ではない」の文の近くに、「<b>本当は～だ</b>」が書いてある。</p>") +
 first("下線部の<b>すぐ前の文</b>を読む。", "AI works by ～（AIは～によって動く）がある。") +
 step(1, "すぐ前の文と下線部", pm(s, 4) + sen(s.S("AI works by finding"), "!1", "AIは、統計のパターンを見つけることで動いている。") +
  sen(s.S("It is not"), "*0", "人がするように「考えている」のではない。")) +
 step(2, "選択肢を消す", oxs(s, 5)) +
 kotae("②", note="考えるより、パターンを見つけて動いている") +
 machi(["④「人間のように自由に考える」にする。→ 本文は <b>not</b> thinking like a person（人のように考えていない）。逆。"]))

q6 = (qhead("大問5 問6", "（㋕）道具として使い、～としてではなく", "") + mondai(s.prob(6)) +
 yaru("「AIを<b>道具</b>として使うべきで、（㋕）としてではない」の（㋕）を選ぶ。") +
 dougu("後ろの文がヒント", "<p>AIを「何」のかわりにしてはいけないか → 後ろの文に「<b>自分の判断</b>を使う」「<b>自分で考える</b>」とある。考えるのは<b>脳</b>。</p>") +
 first("（㋕）の次の2つの文を読む。", "「自分で考えなければならない」とある。") +
 step(1, "（㋕）と後ろの文", pm(s, 5) + sen(s.S("We should use it as a tool"), "^0 !1") +
  sen(s.S("AI can help with tasks"), "!2", "AIは書くことや情報さがしを手伝えるが、自分の判断も使わなければならない。") +
  sen(s.S("We must check"), "!1", "AIの仕事を確かめ、自分でよく考えなければならない。")) +
 step(2, "選択肢を消す", oxs(s, 6)) +
 kotae("①　a brain", note="脳") +
 machi(["③ the data にする。→ データはAIが学ぶもの。「考える」のは自分の頭（脳）。"]))

q7 = (qhead("大問5 問7", "本文と合う英文", "") + mondai(s.prob(7)) +
 yaru("①〜④を日本語にして、本文とくらべて<b>×を消していく</b>。") +
 dougu("言いかえに気づく", dt(["本文", "選択肢④"], [["more common（もっと広まる）", "used more often（もっとよく使われる）"], ["more useful（もっと役に立つ）", "more helpful（もっと役に立つ）"]])) +
 first("④の in the future（将来）を本文でさがす。", "最後の段落のはじめにある。") +
 step(1, "最後の段落", pm(s, 6) + sen(s.S("In the future"), "^0 !1", "将来、AIはもっと広まり、もっと役に立つようになる。")) +
 step(2, "全部の選択肢を消す", oxs(s, 7)) +
 kotae("④") +
 machi(["③「すべての決定をAIにまかせる」にする。→ 本文は humans must guide it（人が導くべき）。逆。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7]
