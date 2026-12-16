# -*- coding: utf-8 -*-
from tk import *

PM = [("本文①", "書道部の Naoto・Kimmy・Ayako。ALT のスミス先生がオーストラリアに帰る → プレゼントをあげよう。色紙【A】。<b>ほかの部員に話そう</b>（理由）"),
      ("本文②", "スミス先生の自己紹介シート（一番好き：日本のポップソング、趣味【B】、やってみたい：書道と剣道）。興味のあるものを（並べかえ）。Naoto「花は？」→ Kimmy「国の外へ持ち出す規則があるかも」"),
      ("本文③", "Ayako「歌を歌うのは？」→ Kimmy「<b>私はピアノがひける</b>」。Naoto「写真のアルバムは？」Kimmy「書道の作品も」"),
      ("本文④", "案は3つ（歌・アルバム・書道）。時間がない → 色紙と<b>もう1つ</b>。Ayako「I think we should【C】」")]

HEAD = daimon(4, "書道部の3人の会話（ALT へのプレゼント）", "29点",
    "書道部の Naoto・Kimmy・Ayako が、オーストラリアに帰る ALT のスミス先生へのプレゼントを相談する。色紙＋もう1つを、歌・写真のアルバム・書道の作品から選ぶ。"
    "<br>本文は①〜④に分かれている。<b>問題に「本文②」などと書いてあれば、そこだけ読む</b>。",
    [("問1", "空欄 A に入る文を選ぶ", "3点", 3), ("問2", "理由を日本語で書く", "4点", 3), ("問3", "語の並べかえ（give 人 物）", "4点", 1), ("問4", "シートの B を選ぶ", "3点", 3),
     ("問5", "Naoto said that に続く文", "3点", 2), ("問6", "本文③と合う文", "4点", 2), ("問7", "プレゼントを選んで2文以上", "4点", 2), ("問8", "（　）に4語以上", "4点", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問4 問1", "空欄 A に入る文を選ぶ", "3点") +
 mondai("空欄 A にあてはまる最も適切なものを選びなさい。<br><span class='en'>ア I don't believe it.　イ That sounds good.　ウ Don't worry about it.　エ I'll give it to you.</span>") +
 yaru("Kimmy の「色紙にメッセージを書こう」への<b>返事</b>を選ぶ。") +
 dougu("選択肢の意味", dt(["", "英語", "意味"], [["ア", "I don't believe it.", "信じられない"], ["イ", "That sounds good.", "<b>それはいいね</b>"], ["ウ", "Don't worry about it.", "心配しないで"], ["エ", "I'll give it to you.", "あなたにあげる"]])) +
 first("【A】の<b>すぐあと</b>の文を読む。", "空欄のあとに、返事の理由が書いてある。") +
 step(1, "前とあと", pmap(PM, 0) +
  wg("Let's write messages for him|on shikishi.", "先生へのメッセージを書こう|色紙に", "色紙に先生へのメッセージを書こう。", spk="Kimmy") +
  wg("【 A 】|It's a popular present|and easy to make.", "|人気のプレゼント|そして作るのが簡単", "人気のプレゼントだし、作るのも簡単。", spk="Ayako") +
  "<p>あとに<b>ほめる理由</b> → 賛成の返事 → <b>イ</b>。</p>") +
 kotae("イ") +
 machi(["ウにする。→ 心配の話は出ていない。"]))

q2 = (qhead("大問4 問2", "理由を日本語で書く", "4点") +
 mondai("本文①で、Ayako は、自分たちの考えを他の部員たちに伝えようとするのはなぜだと述べていますか。日本語で書きなさい。") +
 yaru("Ayako の <b>Let's tell the other members</b> のあとの <b>I think ～</b> を日本語にする。") +
 dougu("help 人 ～", dt(["英語", "意味"], [["help us choose ～", "私たちが～を選ぶのを<b>手伝う</b>"], ["a good present", "いいプレゼント"]])) +
 first("本文①で <b>other members</b> に線を引く。", "問題の「他の部員たち」と同じ言葉。") +
 step(1, "Let's tell のあと", pmap(PM, 0) +
  wg("Let's tell|^the other members of our club|about our ideas.", "話そう|部のほかの部員に|私たちの考えを", "部のほかの部員に私たちの考えを話そう。", spk="Ayako") +
  wg("I think|they will|!help us choose|!a good present.", "思う|みんなは～だろう|私たちが選ぶのを手伝う|いいプレゼントを", "みんながいいプレゼントを選ぶのを手伝ってくれると思う。")) +
 kotae("（他の部員たちが）よいプレゼントを選ぶのを手伝ってくれると思うから。", ["他の部員たちが、自分たちがよいプレゼントを選ぶのを手伝ってくれると思うから。"]) +
 machi(["「部員が選んでくれるから」と書く。→ help us choose は「選ぶのを<b>手伝う</b>」。", "「〜から。」で終わらない。→ 理由は「〜から。」で書く。"]))

q3 = (qhead("大問4 問3", "語を並べかえる（give 人 物）", "4点") +
 mondai("〔 is ／ he ／ him ／ interested ／ something 〕を並べかえなさい。<br><span class='en'>It's better to give〔　　　　　〕in.</span>") +
 yaru("「先生に、<b>先生が興味のあるもの</b>をあげるほうがいい」の文にする。") +
 dougu("2つの形", dt(["形", "意味"], [["give ＋ <b>人</b> ＋ <b>物</b>", "人に物をあげる"], ["something ＋ he is interested in", "彼が興味をもっている<b>もの</b>"]]) +
  tiles([("give", "あげる", 0), ("him", "先生に", 1, "①"), ("something", "ものを", 2, "②"), ("he is interested in", "先生が興味のある", 4, "③")])) +
 first("give のすぐあとに <b>him</b>（人）を置く。", "give のあとは「人 → 物」の順。") +
 step(1, "マスに入れる", boxes([("give", "", "fix"), ("him", "彼に", "a"), ("something", "もの", "a"), ("he", "彼が", "a"), ("is", "", "a"), ("interested", "興味がある", "a"), ("in.", "", "fix")])) +
 kotae("him something he is interested", ["It's better to give〔 <span class='r'>him something he is interested</span> 〕in."]) +
 machi(["give something him と書く。→ 人（him）が先。", "he is interested something と書く。→ something が先、in は最後。"]))

q4 = (qhead("大問4 問4", "自己紹介シートの B を選ぶ", "3点") +
 mondai("Self-Introduction Sheet の空欄 B（趣味）にあてはまるものを選びなさい。<br><span class='en'>ア Collecting pens　イ Cooking　ウ Traveling　エ Taking care of flowers</span>") +
 yaru("シートを見た Naoto が<b>何をあげようと言ったか</b>から、趣味を決める。") +
 dougu("目じるし", dt(["英語", "意味"], [["Based on this sheet,", "このシートに基づけば（シートを見て考えると）"], ["Taking care of flowers", "花の世話"]])) +
 first("本文②で <b>Based on this sheet</b> をさがす。", "シートから考えた、という合図。") +
 step(1, "Naoto の提案", pmap(PM, 1) +
  wg("*Based on this sheet,|how about giving him|!flowers, too?", "このシートに基づけば|先生にあげるのはどう|花も", "シートを見ると、花もあげるのはどう？", spk="Naoto") +
  "<p>シートに花の話がある → 趣味は<b>花の世話</b> → <b>エ</b>。</p>") +
 kotae("エ") +
 machi(["ウ（旅行）にする。→ シートを見て「花」と言っている。"]))

q5 = (qhead("大問4 問5", "Naoto said that に続く文を選ぶ", "3点") +
 mondai("本文②の内容と合うように、<span class='en'>Naoto said that</span> に続くものを選びなさい。<br>"
        "<span class='en'>ア flowers were good as a present, but Kimmy didn't agree with that idea.<br>イ something that was too large or heavy was not bad as a present.<br>"
        "ウ he needed Mr. Smith's self-introduction sheet, so he asked Ayako to find it at her house.<br>エ the self-introduction sheet was easy to read, so Ayako thought it was very useful to study English.</span>") +
 yaru("Naoto が<b>言ったこと</b>と、それへの返事を本文②でたしかめる。") +
 dougu("選択肢の意味", dt(["", "意味"], [["ア", "花がプレゼントにいいと言ったが、Kimmy は賛成しなかった"], ["イ", "大きすぎ・重すぎるものも悪くない"], ["ウ", "シートが必要で Ayako に家でさがすようたのんだ"], ["エ", "シートは読みやすく、Ayako は英語の勉強に役立つと思った"]])) +
 first("Naoto の「花」の提案と、Kimmy の返事を読む。", "ア〜エで Naoto の話にいちばん多く出てくるのが花。") +
 step(1, "花の提案と反対", pmap(PM, 1) +
  wg("how about giving him|!flowers, too?|I'm sure he'll like them.", "あげるのはどう|花も|きっと気に入る", "花もあげるのはどう？きっと気に入るよ。", spk="Naoto") +
  wg("!I don't think|that's a good idea.", "思わない|それがいい考えだと", "それはいい考えではないと思う。", spk="Kimmy") +
  ox([("ア", "花がいいと言い、Kimmy は反対", "○", "○", "本文と同じ"), ("イ", "大きい・重いものも悪くない", "×", "逆", "大きい・重いものはだめ（Kimmy が言った）"),
      ("ウ", "Ayako に家でさがすようたのんだ", "×", "ない", "部員がシートをくれた"), ("エ", "英語の勉強に役立つ", "×", "ない", "そんな話はない")])) +
 kotae("ア") +
 machi(["イにする。→ 本文の言葉（too large or heavy）を使っているが、言った人も内容も逆。"]))

q6 = (qhead("大問4 問6", "本文③と合う文を選ぶ", "4点") +
 mondai("本文③の内容と合うものを選びなさい。<br><span class='en'>ア Naoto thinks it is difficult to take good pictures.　イ Ayako has a lot of pictures she collected with Mr. Smith.<br>"
        "ウ Mr. Smith has never listened to Japanese pop songs.　エ Kimmy will play the piano if they sing songs for Mr. Smith.</span>") +
 yaru("ア〜エの<b>人の名前</b>に丸をつけて、その人が本文③で言ったことと比べる。") +
 dougu("選択肢の意味", dt(["", "意味"], [["ア", "Naoto はいい写真をとるのは難しいと思っている"], ["イ", "Ayako は先生と集めた写真をたくさん持っている"], ["ウ", "スミス先生は日本のポップソングを聞いたことがない"], ["エ", "歌を歌うなら、Kimmy がピアノをひく"]])) +
 first("エの <b>piano</b> を本文③でさがす。", "本文③で piano が出るのは1か所だけ。") +
 step(1, "Kimmy のせりふ", pmap(PM, 2) +
  wg("Well,|!I can play the piano,|*so|!I will play the piano|for the songs.", "ええと|私はピアノがひける|だから|ピアノをひくね|歌のために", "私はピアノがひけるから、歌のためにピアノをひくね。", spk="Kimmy") +
  ox([("ア", "写真をとるのは難しい", "×", "ない", "そんな話はない"), ("イ", "先生と集めた写真がたくさん", "×", "ない", "これから集める"),
      ("ウ", "ポップソングを聞いたことがない", "×", "逆", "一番好きなもの"), ("エ", "歌うなら Kimmy がピアノ", "○", "○", "本文と同じ")])) +
 kotae("エ") +
 machi(["ウにする。→ シートに「一番好き：日本のポップソング」。聞いたことがないはずがない。"]))

q7 = (qhead("大問4 問7", "プレゼントを1つ選んで2文以上で書く", "4点") +
 mondai("空欄 C について、本文④の3つのプレゼントの案から1つ選び、<span class='en'>I think we should</span> に続けて2文以上の英文を書きなさい。1文目は選んだプレゼント、2文目以降はその理由が伝わるように書く。") +
 yaru("① 3つ（歌・写真のアルバム・書道の作品）から1つ選ぶ　② 2文目に<b>理由</b>。") +
 dougu("そのまま使える文", dt(["選ぶもの", "1文目", "2文目（理由）"], [
     ["書道の作品", "I think we should <b>give him calligraphy works.</b>", "He wants to try calligraphy, so he will be happy."],
     ["歌", "I think we should <b>sing songs for him.</b>", "He likes Japanese pop songs the best."],
     ["アルバム", "I think we should <b>give him a photo album.</b>", "He can remember his time with us when he sees it."]]) +
  "<p>理由は<b>自己紹介シート</b>（一番好き・やってみたい）を使うと書きやすい。</p>") +
 first("シートを見て、理由が書きやすいものを選ぶ。", "シートの英語をそのまま理由に使える（calligraphy・Japanese pop songs）。") +
 step(1, "マスに入れる（書道の例）", boxes([("I think we should", "", "fix"), ("give", "あげる", "a"), ("him", "彼に", "a"), ("calligraphy", "書道の", "a"), ("works.", "作品", "a")]) +
  boxes([("He", "彼は", "a"), ("wants", "したい", "a"), ("to", "", "a"), ("try", "やってみる", "a"), ("calligraphy.", "書道を", "a")])) +
 kotae("下の答案の形", ["I think we should give him calligraphy works.", "He wants to try calligraphy. He will be happy to get our works."]) +
 machi(["I think we should singing songs. → should のあとは元の形（sing）。", "花を選ぶ。→ 3つの案から選ぶ（花は反対された）。", "1文だけ書く。→ 理由の文を入れて2文以上。"]))

q8 = (qhead("大問4 問8", "会話の（　）に4語以上の英語を書く", "4点") +
 mondai("後日の Naoto と Kimmy の会話です。（　）に適切な4語以上の英語を書きなさい。<br>"
        "<span class='en'>Naoto: Finally, we are ready. Let's give him our presents.<br>Kimmy: I hope he will like them.（　　　）them to him?<br>Naoto: How about this Friday afternoon? I think he will be at school.</span>") +
 yaru("返事が「<b>今週の金曜日の午後</b>はどう？」→ 質問は「<b>いつ</b>わたそうか」。") +
 dougu("返事から質問を決める", dt(["返事", "質問のはじめ"], [["How about this Friday afternoon?（日時）", "<b>When</b>（いつ）"], ["at school（場所）", "Where（どこで）"]]) + "<p>疑問文は When ＋ <b>should we</b> ＋ 元の形。</p>") +
 first("（　）の<b>あとの返事</b>を読む。", "返事が日時なら、質問は When。") +
 step(1, "マスに入れる", boxes([("When", "いつ", "a"), ("should", "～すべき", "a"), ("we", "私たちは", "a"), ("give", "わたす", "a"), ("them to him?", "", "fix")])) +
 kotae("When should we give", ["（ <span class='r'>When should we give</span> ）them to him?"], note="When can we give なども正解") +
 machi(["Where should we give → 返事は日時。When。", "When we should give → 疑問文は should we の順。", "When should we gave → should のあとは元の形。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7, q8]
