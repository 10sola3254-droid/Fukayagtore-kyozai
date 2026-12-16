# -*- coding: utf-8 -*-
from tk import *

PM = [("本文1", "書道部の Naoto・Kimmy・Ayako。ALT のスミス先生が帰国 → プレゼントを。色紙はいいね。ほかに（　）？ → <b>みんなに話そう</b>（並べかえ）"),
      ("本文2", "スミス先生の自己紹介シート（英語の学び方のアドバイス【A】）。Ayako「<b>先生の助言が役に立った</b>」。Naoto「花は？」→ Kimmy「国の外へ持ち出す規則がある」"),
      ("本文3", "歌：<b>Kimmy が福田先生に音楽室を使わせてもらうようたのむ</b>。アルバム：<b>Kimmy が担任の岸先生にカメラを借りられる</b>。書道の作品も"),
      ("本文4", "時間が足りない → 色紙ともう1つ。Ayako「アルバムがいちばん」→ Kimmy「あとで岸先生に会いに行くね」")]

HEAD = daimon(2, "書道部の3人の会話（ALT へのプレゼント）", "28点",
    "書道部の Naoto・Kimmy・Ayako が、オーストラリアに帰る ALT のスミス先生へのプレゼントを相談する。色紙＋もう1つを、歌・写真のアルバム・書道の作品から選び、<b>アルバム</b>に決まる。"
    "<br>本文は1〜4に分かれている。<b>問題に「本文2」などと書いてあれば、そこだけ読む</b>。",
    [("問1", "（　）に4語（ほかに何か作る？）", "3点", 2), ("問2", "語句の並べかえ（help 人 ～）", "4点", 1), ("問3", "アドバイスを2文以上で書く", "4点", 2), ("問4", "本文3と合う文", "3点", 3),
     ("問5", "なぜ岸先生に会いに行く？ 英語で答える", "4点", 2), ("問6", "英文の続きを選ぶ (1)(2)", "各3点", 3), ("問7", "会話の（　）に英語を書く", "4点", 1)],
    first_=True,
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問2 問1", "（　）に4語の英語を書く", "3点") +
 mondai("本文1の会話が成り立つように、<span class='en'>Should we（　　）him?</span> の（　）に適切な4語の英語を書きなさい。") +
 yaru("（　）の<b>あとの返事</b>「色紙と<b>もう1つ何か</b>あげよう」から、質問の中身を決める。") +
 dougu("4語の材料", dt(["英語", "意味"], [["make", "作る"], ["something else", "<b>何かほかのもの</b>（else は something のうしろ）"], ["for him", "彼のために"]])) +
 first("返事の <b>one more thing</b>（もう1つ）に線を引く。", "返事が「もう1つ」なら、質問は「ほかに何か～？」。") +
 step(1, "質問と返事", pmap(PM, 0) +
  wg("That sounds good.|Should we|【　　　】|him?", "いいね|～すべき？|（　）|彼に", "色紙はいいね。先生に（　）すべき？", spk="Ayako") +
  wg("We should give him shikishi|!and one more thing,|but I cannot think of any good ideas.", "色紙をあげるべき|ともう1つ何か|でもいい考えが思いつかない", "色紙ともう1つあげよう。でも思いつかない。", spk="Naoto")) +
 step(2, "マスに入れる", boxes([("Should we", "", "fix"), ("make", "作る", "a"), ("something", "何か", "a"), ("else", "ほかの", "a"), ("for", "～のために", "a"), ("him?", "", "fix")])) +
 kotae("make something else for", ["Should we（ <span class='r'>make something else for</span> ）him?"]) +
 machi(["make else something for → else は something のうしろ。", "3語や5語で書く。→ ちょうど4語。"]))

q2 = (qhead("大問2 問2", "語句を並べかえる（help 人 ～）", "4点") +
 mondai("〔 him ／ us ／ everyone ／ present for ／ help ／ will ／ choose ／ a good 〕を並べかえなさい。<br><span class='en'>Let's tell the other members of our club about our ideas. I think〔　　　　　〕.</span>") +
 yaru("「<b>みんなが</b>、私たちがいいプレゼントを選ぶのを<b>手伝ってくれる</b>と思う」の文にする。") +
 dougu("help ＋ 人 ＋ 動詞の元の形", tiles([("everyone will", "みんなは～だろう", 0, "①"), ("help us", "私たちを手伝う", 1, "②"), ("choose", "選ぶのを", 2, "③"), ("a good present", "いいプレゼントを", 4, "④"), ("for him", "彼のための", 3, "⑤")]) +
  "<p>help us choose ＝ 私たちが選ぶのを手伝う（to はつけない）。</p>") +
 first("主語 <b>everyone</b>（みんな）を最初に置く。", "I think のあとは「だれが ＋ どうする」。部員みんなが手伝う。") +
 step(1, "マスに入れる", boxes([("I think", "", "fix"), ("everyone", "みんな", "a"), ("will", "", "a"), ("help", "手伝う", "a"), ("us", "私たち", "a"), ("choose", "選ぶ", "a"), ("a good", "いい", "a"), ("present for", "プレゼント", "a"), ("him", "彼", "a")])) +
 kotae("everyone will help us choose a good present for him", ["I think〔 <span class='r'>everyone will help us choose a good present for him</span> 〕."]) +
 machi(["help him choose → 選ぶのは私たち（us）。him は最後の for him。", "will helps → will のあとは元の形。"]))

q3 = (qhead("大問2 問3", "スミス先生のアドバイスを2文以上で書く", "4点") +
 mondai("Self-Introduction Sheet の空欄 A には、Mr. Smith から生徒への<b>英語を学ぶためのアドバイス</b>が入ります。あなたならどのようなアドバイスを書きますか。<span class='en'>I think you should</span> に続けて、2文以上の英文を書きなさい。1文目はアドバイスを1つ、2文目以降はその理由が伝わるように書く。") +
 yaru("① 英語が上手になる<b>やり方</b>を1つ　② <b>なぜ</b>それがいいか、の2文。") +
 dougu("そのまま使える文", dt(["1文目（アドバイス）", "2文目（理由）"], [
     ["I think you should <b>talk to people in English.</b>", "By doing this, your English will get better."],
     ["I think you should <b>read English books every day.</b>", "You can learn many new words."],
     ["I think you should <b>listen to English songs.</b>", "It is fun, and you can learn English easily."]]) +
  "<p>should のあとは<b>元の形</b>。Ayako の英語が上手になった話（His advice really helped me.）につながるアドバイスにする。</p>") +
 first("自分が英語で書ける<b>やり方</b>を1つ決める。", "動詞1つ（talk・read・listen）で書けるものが、まちがえにくい。") +
 step(1, "マスに入れる（例）", boxes([("I think you should", "", "fix"), ("read", "読む", "a"), ("English", "英語の", "a"), ("books", "本を", "a"), ("every", "毎", "a"), ("day.", "日", "a")]) +
  boxes([("You", "あなたは", "a"), ("can", "できる", "a"), ("learn", "学ぶ", "a"), ("many", "多くの", "a"), ("new", "新しい", "a"), ("words.", "単語", "a")])) +
 kotae("下の答案の形", ["I think you should read English books every day.", "You can learn many new words."]) +
 machi(["I think you should reading → should のあとは元の形。", "英語と関係ないアドバイス → 英語の学び方を書く。", "1文だけ → 理由の文を足して2文以上。"]))

q4 = (qhead("大問2 問4", "本文3と合う文を選ぶ", "3点") +
 mondai("本文3の内容と合うものを選びなさい。<br><span class='en'>ア Kimmy thinks it is difficult to take a good photo Mr. Smith will like.<br>イ Naoto will ask Mr. Kishi to take pictures because he doesn't have enough pictures for the album.<br>"
        "ウ Ayako wants to practice singing songs, so she told Kimmy to play the piano for practice.<br>エ Kimmy will ask their music teacher to let them use the music classroom if they need.</span>") +
 yaru("ア〜エの<b>人の名前</b>と<b>する人・たのむ人</b>を本文3とくらべる。") +
 dougu("選択肢の意味と、むずかしい形", dt(["", "意味"], [["ア", "Kimmy はいい写真をとるのは難しいと思っている"], ["イ", "Naoto が岸先生に写真をとってとたのむ"], ["ウ", "Ayako が Kimmy に練習でピアノをひいてと言った"], ["エ", "必要なら Kimmy が音楽の先生に、音楽室を使わせてとたのむ"]]) +
  "<p>let ＋ 人 ＋ 動詞 ＝ 人に～させる（使わせる）</p>") +
 first("エの <b>music teacher</b> と <b>music classroom</b> を本文3でさがす。", "本文3で音楽室の話は1か所だけ。") +
 step(1, "Kimmy のせりふ", pmap(PM, 2) +
  wg("I think we can use|!the music classroom|if we ask|!our music teacher, Ms. Fukuda.", "使えると思う|音楽室を|たのめば|音楽の福田先生に", "福田先生にたのめば、音楽室が使えると思う。", spk="Kimmy") +
  wg("If we choose to sing songs for him,|!I'll ask her.", "歌うことに決めたら|私がたのむね", "歌うことに決めたら、私がたのむね。", spk="Kimmy") +
  ox([("ア", "いい写真は難しい", "×", "ない", "そんな話はない"), ("イ", "Naoto が岸先生にたのむ", "×", "人", "カメラを借りるのは Kimmy"),
      ("ウ", "Ayako が Kimmy にピアノを", "×", "ない", "ピアノの話は本文3にない"), ("エ", "Kimmy が音楽の先生にたのむ", "○", "○", "本文と同じ")])) +
 kotae("エ") +
 machi(["イにする。→ 岸先生の名前は出るが、カメラを借りるのは Kimmy。"]))

q5 = (qhead("大問2 問5", "なぜ岸先生に会いに行く？ 英語で答える", "4点") +
 mondai("<span class='en'>Why will Kimmy go to see her homeroom teacher, Mr. Kishi, after choosing the present for Mr. Smith?</span>", "プレゼントを選んだあと、Kimmy はなぜ担任の岸先生に会いに行くのですか。") +
 yaru("アルバムに決まった → Kimmy が<b>岸先生から何を借りると言っていたか</b>を、Because she ～ で書く。") +
 dougu("答え方", dt(["本文の言葉", "答えでは"], [["I（Kimmy）", "<b>she</b>"], ["I can borrow a camera", "she <b>wants to</b> borrow a camera"]])) +
 first("本文3・4で <b>Mr. Kishi</b> に線を引く。", "岸先生が出るのは2か所。カメラの話と、会いに行く話。") +
 step(1, "カメラを借りる", pmap([PM[2], PM[3]], {0, 1}) +
  wg("If we make a photo album,|I can|!borrow a camera|from my homeroom teacher, Mr. Kishi,|to take new pictures.", "アルバムを作るなら|できる|カメラを借りる|担任の岸先生から|新しい写真をとるために", "アルバムを作るなら、新しい写真をとるために岸先生からカメラを借りられる。", spk="Kimmy") +
  wg("I think|!a photo album|is the best idea", "思う|アルバムが|いちばんいい考え", "アルバムがいちばんいいと思う。", spk="Ayako") +
  wg("OK,|I'll go to see Mr. Kishi later.", "わかった|あとで岸先生に会いに行くね", "じゃあ、あとで岸先生に会いに行くね。", spk="Kimmy")) +
 kotae("Because she wants to borrow a camera (from him to take new pictures).", ["Because she wants to borrow a camera from him to take new pictures."]) +
 machi(["Because I can borrow … → Kimmy のことなので she。", "To take pictures. だけ → 「カメラを借りる」を書く。"]))

q6 = (qhead("大問2 問6", "英文の続きを選ぶ (1)(2)", "各3点（6点）") +
 mondai("本文1～4の内容と合うように、(1)、(2) に続くものを選びなさい。<br>"
        "<span class='en'>(1) Naoto thinks the presents should be shikishi and one of the other three ideas because<br>"
        "ア he cannot think of any good ideas right now.　イ it would take too much time to prepare all three presents for Mr. Smith.<br>ウ he has to tell all the club members about his idea.　エ choosing only one of the four presents is enough for Mr. Smith.<br>"
        "(2) During the discussion,<br>ア Naoto came up with the idea of flowers as a present, but Kimmy didn't agree with his idea.<br>"
        "イ Kimmy thought Mr. Smith could make good calligraphy works based on the information written on his self-introduction sheet.<br>ウ Naoto brought Mr. Smith's self-introduction sheet, so Mr. Smith could remember Japan.<br>エ Ayako said calligraphy works from all the club members would be a good present.</span>") +
 yaru("(1) 「色紙＋1つ」にした<b>理由</b>（本文4）　(2) 話し合いで<b>本当にあったこと</b>。") +
 dougu("選択肢の意味", dt(["", "(1) の意味", "(2) の意味"], [["ア", "今いい考えが思いつかない", "Naoto が花を提案、Kimmy は反対"], ["イ", "3つ全部用意すると時間がかかりすぎる", "Kimmy は先生がいい書道作品を作れると思った"], ["ウ", "部員全員に話さないといけない", "Naoto がシートを持ってきたので先生は日本を思い出せた"], ["エ", "4つのうち1つで十分", "Ayako は全員の書道作品がいいと言った"]])) +
 first("(1) は本文4の <b>don't have enough time</b> をさがす。", "理由の言葉（時間が足りない）が本文4にある。") +
 step(1, "(1) 時間が足りない", pmap(PM, 3) +
  wg("We don't have enough time|to prepare all of them.|!We should give him the shikishi and one more present.", "時間が足りない|全部準備するには|色紙ともう1つにしよう", "全部準備する時間はないから、色紙ともう1つにしよう。", spk="Naoto") + "<p>→ <b>イ</b>。アは本文1のせりふで、別の場面。</p>") +
 step(2, "(2) 花の提案と反対", pmap(PM, 1) +
  wg("how about giving him|!flowers, too?", "あげるのはどう|花も", "花もあげるのはどう？", spk="Naoto") + wg("!I don't think|that's a good idea.", "思わない|いい考えだと", "いい考えではないと思う。", spk="Kimmy") + "<p>→ <b>ア</b>。</p>") +
 kotae("(1) イ　(2) ア") +
 machi(["(1) をアにする。→ 本文1の言葉。色紙＋1つに決めた理由は「時間が足りない」。"]))

q7 = (qhead("大問2 問7", "会話の（　）に英語を書く", "4点") +
 mondai("後日の Kimmy と Naoto の会話です。（　）に適切な英語を書きなさい。<br><span class='en'>Kimmy: Hey, don't you have（　　　）at the school festival two years ago? I'm sure Mr. Smith was with us at that time. Didn't Mr. Kishi let you use a camera then?<br>"
        "Naoto: Oh, I remember! After the school festival, Mr. Kishi gave me <u>some of them</u>. I'll look for them at home.</span>") +
 yaru("Naoto の返事の <b>some of them</b>（それらのいくつか）が何かを考える → <b>あなたがとった写真</b>。") +
 dougu("写真を説明する形", dt(["英語", "意味"], [["the pictures", "写真"], ["the pictures <b>you took</b>", "あなたが<b>とった</b>写真（2年前 → 過去形）"]])) +
 first("返事の <b>some of them</b> と <b>look for them</b> に線を引く。", "them（それら）が（　）に入るもの。家でさがせるもの＝写真。") +
 step(1, "マスに入れる", boxes([("don't you have", "", "fix"), ("the", "", "a"), ("pictures", "写真", "a"), ("you", "あなたが", "a"), ("took", "とった", "a"), ("at the school festival", "", "fix")])) +
 kotae("the pictures you took", ["don't you have（ <span class='r'>the pictures you took</span> ）at the school festival two years ago?"], note="pictures you took なども正解") +
 machi(["pictures you take → 2年前のこと。過去形 took。", "a camera → カメラを「いくつか」もらうのは変。写真。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7]
