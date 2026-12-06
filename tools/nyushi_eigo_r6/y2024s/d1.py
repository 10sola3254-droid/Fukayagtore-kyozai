# -*- coding: utf-8 -*-
from core import *

ASK1 = asklist([
    (1, "会話を聞いて、質問に合う絵を選ぶ（各2点）", "質問の主語（Tom／Lisa）と、最後に決まったこと", "No.1〜3"),
    (4, "場面を聞いて、掲示・せりふを選ぶ（各2点）", "最後の文（He realizes …／but it looks …）", "No.4・5"),
    (6, "ALT のジョーンズ先生の話を聞いて、質問3つに答える（各3点）", "now の文、ask 人 to ～、最後のまとめ", "No.6"),
    (7, "Kenta と Emily の会話を聞いて、英語で答える（各3点）", "答えの文の（　）の前後。my・I を her・she などに言いかえる", "No.7"),
])

W1 = words([
    ("homework", "ホウムワーク", "宿題"), ("field trip", "フィールド トリップ", "遠足・校外学習"), ("weather report", "ウェザァ リポート", "天気予報"),
    ("raincoat", "レインコウト", "レインコート"), ("across the street from ～", "アクロス", "～から通りをわたった向かい"), ("traditional", "トラディショナル", "伝統的な"),
    ("thirsty", "サースティ", "のどがかわいた"), ("sign", "サイン", "掲示"), ("entrance", "エントランス", "入口"),
    ("look for ～", "ルック フォー", "～をさがす"), ("bigger", "ビガァ", "より大きい"), ("improve", "インプルーヴ", "上達する"),
    ("quiet", "クワイエット", "静かな・だまった"), ("shrine", "シュライン", "神社"), ("tourist", "トゥアリスト", "観光客"),
    ("keep ～ing", "キープ", "～し続ける"), ("because of ～", "ビコーズ オヴ", "～のために"), ("nature", "ネイチャァ", "自然"),
])

HOW1 = ('<div class="lead"><b>このプリントの使い方（大問1）</b>　放送台本は、英文の上に<span class="b">発音（カタカナ）</span>、下に日本語訳をのせています。'
        '<span class="mk" style="background:#FFF2A3">色のついたところ</span>が答えの根拠、<span class="r">赤い太字</span>が答えになる語です。音声はGトレの「リスニング台本（音声つき）」で聞けます。</div>')

no1 = qcard(1, "No.1", "2点", "会話を聞いて、絵を選ぶ（すること）",
 prob("Listen to each talk, and choose the best answer for each question.（会話と質問を聞いて、合う絵を A〜D から選ぶ）" + pic("y24g-no1.png", "115mm")) +
 pre("絵の4つを英語にしておく：A watch TV　B run in the park　C play on a swing（ぶらんこ）　D do homework") +
 lis("放送台本（No.1）",
  sl("Good morning, Tom. / Where is Dad?", "おはよう、トム。 / お父さんはどこ？", "グッ モーニング タム / ウェア イズ ダッド", "A") +
  sl("He is out now. / I think / he is running in the park. / He left ten minutes ago.", "今は出かけているよ。 / 思うよ / 公園で走っていると。 / 10分前に出たよ。", "ヒー イズ アウト ナウ / アイ スィンク / ヒー イズ ラニング イン ザ パーク / ヒー レフト テン ミニッツ アゴウ", "Tom") +
  hint("公園で走っているのはお父さん。トムではない。") +
  sl("Good for him. / Well, I'm going to watch TV now. / Do you want to watch, too?", "えらいね。 / じゃあ、今からテレビを見るね。 / あなたも見たい？", "グッ フォー ヒム / ウェル アイム ゴナ ワッチ ティーヴィー ナウ / ドゥ ユー ワナ ワッチ トゥー", "A") +
  sl("No. / [[1:I'm going to {{do my homework}}]] / [[1:in my room,]] / so I can't.", "ううん。 / 宿題をするつもり / 自分の部屋で、 / だから見られない。", "ノウ / アイム ゴナ ドゥ マイ ホウムワーク / イン マイ ルーム / ソウ アイ キャント", "Tom") +
  sl("Question: / What is Tom going to do now?", "質問： / トムは今から何をするつもりですか。", "クウェスチョン / ワット イズ タム ゴウイング トゥ ドゥ ナウ", "質問")) +
 link(1, [("What is Tom going to do now?", "トムは今から何をする？", "I'm going to do my homework", "宿題をするつもり", "→", "質問", "放送")]) +
 bub("動作が3つ出る：走る＝<b>お父さん</b>、テレビ＝<b>話し相手</b>、宿題＝<b>トム</b>。質問の主語 Tom の動作を選ぶ。") +
 ans("D") + pic("y24g-no1a.png", "95mm") +
 miss("running や watch TV が聞こえても、<b>だれの動作か</b>を確かめる。"))

no2 = qcard(1, "No.2", "2点", "会話を聞いて、絵を選ぶ（持ち物）",
 prob("会話と質問を聞いて、合う絵を A〜D から選ぶ。" + pic("y24g-no2.png", "115mm")) +
 pre("絵の4つを英語にしておく：A socks（くつした）　B raincoat（レインコート）　C umbrella（かさ）　D cap（ぼうし）") +
 lis("放送台本（No.2）",
  sl("Lisa, / I can't wait for our field trip / tomorrow.", "リサ、 / 遠足が待ちきれない / 明日の。", "リーサ / アイ キャーン ウェイト フォー アワ フィールド トリップ / トゥマロウ", "A") +
  sl("But the weather report says / it will rain tomorrow. / So we must remember / [[2:to bring a {{raincoat}}.]]", "でも天気予報によると / 明日は雨だって。 / だから忘れずに～しないとね / レインコートを持ってくること。", "バット ザ ウェザァ リポート セズ / イット ウィル レイン トゥマロウ / ソウ ウィ マスト リメンバァ / トゥブリンガ レインコウト", "Lisa") +
  sl("I will not forget it.", "忘れないよ。", "アイ ウィル ナット フォゲリット", "A") +
  sl("Good, / see you tomorrow.", "よかった、 / また明日ね。", "グッド / スィー ユー トゥマロウ", "Lisa") +
  sl("Question: / What does Lisa say / they should bring for the field trip?", "質問： / リサは何と言っていますか / 遠足に持っていくべきものとして。", "クウェスチョン / ワット ダズ リーサ セイ / ゼイ シュッド ブリング フォー ザ フィールド トリップ", "質問")) +
 link(2, [("they should bring", "持っていくべきもの", "remember to bring a raincoat", "忘れずにレインコートを持ってくる", "→", "質問", "放送")]) +
 bub("rain（雨）と聞こえたら、かさ（C）とレインコート（B）の2つが候補。<b>bring のあと</b>の語 raincoat で決める。") +
 ans("B") + pic("y24g-no2a.png", "95mm") +
 miss("「雨」→「かさ」と決めつけない。umbrella とは一度も言っていない。"))

no3 = qcard(1, "No.3", "2点", "会話を聞いて、地図の場所を選ぶ（店）",
 prob("会話と質問を聞いて、2人が行く場所を地図の A〜D から選ぶ。" + pic("y24g-no3.png", "100mm")) +
 pre("地図の目印を英語にしておく：お寺＝temple　動物園＝zoo　公園＝park") +
 lis("放送台本（No.3）",
  sl("It's time for lunch. / Do you know any good restaurants / around here?", "お昼の時間だね。 / いいレストランを知ってる？ / このあたりで。", "イッツ タイム フォー ランチ / ドゥ ユー ノウ エニィ グッド レストランツ / アラウンド ヒア", "A") +
  sl("Yes. / The restaurant across the street from the temple / is famous for traditional Japanese food.", "うん。 / お寺から通りをわたった向かいのレストランは / 伝統的な和食で有名だよ。", "イエス / ザ レストラント アクロス ザ ストリート フラム ザ テンプル / イズ フェイマス フォー トラディショナル ジャパニーズ フード", "B") +
  sl("There are two popular Italian restaurants / around the park. / Also, there is a cafe / near the zoo. / It has good sandwiches.", "人気のイタリア料理店が2つある / 公園のまわりに。 / それにカフェもある / 動物園の近くに。 / サンドイッチがおいしいよ。", "ゼア アー トゥー パピュラァ イタリャン レストランツ / アラウンド ザ パーク / オールソウ ゼア イズ ア キャフェイ / ニア ザ ズー / イット ハズ グッド サンウィッチズ", "B") +
  hint("店が3つ出る。まだ行き先は決まっていない。") +
  sl("Well, / [[3:how about going to the restaurant]] / [[3:{{across the street from the temple}}?]] / I want to eat some Japanese food.", "じゃあ、 / そのレストランに行くのはどう？ / お寺から通りをわたった向かいの。 / 和食が食べたいな。", "ウェル / ハワバウト ゴウイング トゥ ザ レストラント / アクロス ザ ストリーフロム ザ テンプル / アイ ワントゥ イート サム ジャパニーズ フード", "A") +
  sl("OK. / Let's go.", "いいよ。 / 行こう。", "オウケイ / レッツ ゴウ", "B") +
  sl("Question: / Where are they planning to go?", "質問： / 2人はどこに行く予定ですか。", "クウェスチョン / ウェア アー ゼイ プラニング トゥ ゴウ", "質問")) +
 link(3, [("Where … planning to go?", "どこに行く予定？", "how about going to the restaurant across the street from the temple?", "お寺の向かいのレストランはどう？", "→", "質問", "放送")]) +
 bub("最初の B の説明では3つの店が出るだけ。<b>how about ～?</b>（～はどう？）で行き先が決まる。across the street from the temple ＝ お寺から<b>通りをわたった向かい</b>。") +
 ans("A") + pic("y24g-no3a.png", "100mm") +
 miss("最初に出た店で決めない。最後の <b>how about ～? → OK.</b> で決まった店が答え。"))

no4 = qcard(1, "No.4", "2点", "場面を聞いて、掲示の内容を選ぶ",
 prob("Listen to each situation, and choose the best answer for each question.（場面を聞いて、掲示に書いてあることを選ぶ）<br><span class='en'>A Do not eat or drink.　B Please stand up.<br>C Take off your shoes.　D Do not enter.</span>") +
 pre("選択肢4つを先に訳しておく：A 飲食禁止　B 立ってください　C くつをぬいでください　D 立ち入り禁止") +
 lis("放送台本（No.4）",
  sl("John is at an art museum.", "ジョンは美術館にいます。", "ヂャン イズ アット アン アート ミューズィアム", "放送") +
  sl("He gets hungry and thirsty, / but he remembers a sign / by the entrance.", "おなかがすいて、のどがかわきます、 / でも掲示を思い出します / 入口のそばの。", "ヒー ゲッツ ハングリィ アンド サースティ / バット ヒー リメンバァズ ア サイン / バイ ズィ エントランス") +
  sl("[[4:He realizes]] / [[4:he {{should not eat or drink}} here.]]", "彼は気づきます / ここでは飲食してはいけないと。", "ヒー リーアライズィズ / ヒー シュッナット イート オア ドリンク ヒア") +
  sl("Question: / What does the sign show?", "質問： / その掲示は何を示していますか。", "クウェスチョン / ワット ダズ ザ サイン ショウ", "質問")) +
 link(4, [("What does the sign show?", "掲示は何を示している？", "he should not eat or drink here", "ここでは飲食してはいけない", "→", "質問", "放送")]) +
 bub("should not eat or drink（飲食してはいけない）＝ <b>Do not eat or drink.</b>（命令文の言いかえ）") +
 ans("A") +
 ox([("A", "飲食禁止", "○", "○", "should not eat or drink"), ("B", "立ってください", "×", "話", "話に出ない"),
     ("C", "くつをぬいでください", "×", "話", "話に出ない"), ("D", "立ち入り禁止", "×", "ない", "美術館には入っている")]) +
 miss("entrance（入口）が聞こえたから D、にしない。「入ってはいけない」とは言っていない。"))

no5 = qcard(1, "No.5", "2点", "場面を聞いて、その人のせりふを選ぶ（店で）",
 prob("<span class='en'>A OK. It's red.　B Do you know what color it is?<br>C Do you have a bigger one?　D What a big T-shirt!</span>") +
 pre("選択肢4つを先に訳しておく：A わかりました。赤です。　B 何色か知っていますか？　C もっと大きいのはありますか？　D なんて大きいTシャツ！") +
 lis("放送台本（No.5）",
  sl("Julia is looking for a present / for her father / at a shop.", "ジュリアはプレゼントをさがしています / お父さんへの / お店で。", "ヂューリャ イズ ルッキング フォー ア プレズント / フォー ハー ファーザァ / アット ア シャップ", "放送") +
  sl("Next Sunday is his birthday.", "次の日曜日がお父さんの誕生日です。", "ネクスト サンデイ イズ ヒズ バースデイ") +
  sl("She finds a nice blue T-shirt, / [[5:but it looks {{too small}}.]]", "すてきな青いTシャツを見つけます、 / でも小さすぎるようです。", "シー ファインズ ア ナイス ブルー ティーシャート / バット イッルックス トゥー スモール") +
  sl("Question: / What will Julia say / to the staff?", "質問： / ジュリアは何と言うでしょうか / 店員に。", "クウェスチョン / ワット ウィル ヂューリャ セイ / トゥ ザ スタッフ", "質問")) +
 link(5, [("say to the staff", "店員に何と言う？", "but it looks too small", "でも小さすぎるようだ", "→", "質問", "放送")]) +
 bub("<b>but のあと</b>が大事。小さすぎる → 「<b>もっと大きいの</b>（a bigger one）はありますか？」とたずねる。") +
 ans("C") +
 ox([("A", "わかりました。赤です。", "×", "人", "店員が言うせりふ。色は blue"), ("B", "何色か知っていますか？", "×", "ない", "色はもう青とわかっている"),
     ("C", "もっと大きいのはありますか？", "○", "○", "too small → a bigger one"), ("D", "なんて大きいTシャツ！", "×", "逆", "Tシャツは小さすぎる")]) +
 miss("D の big につられない。Tシャツは too <b>small</b>（小さすぎる）。"))

JONES = ("Listen to Mr. Jones. He's an ALT at a junior high school. Choose the best answer for questions 1, 2 and 3.<br>"
 "<span class='en'>(1) A Because the students try to be quiet in English class.　B Because today is the last day of English class with the students.　C Because the students have tried to talk to Mr. Jones in English.　D Because he can still remember his first class.<br>"
 "(2) A She asked Chika to carry the bag.　B She asked Chika to use English.　C She asked Chika to talk about Chinese history.　D She asked Chika to take a picture.<br>"
 "(3) A Mr. Jones uses an example to talk about Kyoto.　B English will help the students in the future.　C It's important to talk with people about language.　D Mr. Jones wants the students to think about his Japanese friend.</span>")

SCRIPT6 = lis("放送台本（No.6・ジョーンズ先生の話）",
  sl("Today is our last day / of English class.", "今日は最後の日です / 英語の授業の。", "トゥデイ イズ アワ ラスト デイ / オヴ イングリッシュ クラス", "Jones") +
  sl("Your English has improved a lot, / and I really enjoyed my English classes / with all of you.", "みなさんの英語はとても上達しました、 / 英語の授業は本当に楽しかったです / みなさんとの。", "ユア イングリッシュ ハズ インプルーヴド ア ラット / アンド アイ リーアリィ エンヂョイド マイ イングリッシュ クラスィズ / ウィズ オール オヴ ユー") +
  sl("I still remember / our first English class / two years ago.", "今でも覚えています / 最初の英語の授業を / 2年前の。", "アイ スティル リメンバァ / アワ ファースト イングリッシュ クラス / トゥー イヤァズ アゴウ") +
  sl("Most of you were quiet / when I asked you something / in English.", "ほとんどの人はだまっていました / 何かたずねたとき / 英語で。", "モウスト オヴ ユー ワァ クワイエット / ウェン アイ アスクト ユー サムスィング / イン イングリッシュ") +
  hint("quiet（だまっていた）は2年前のこと。") +
  sl("[[1:{{Now}},]] / [[1:you {{try to talk to me in English}}.]] / [[1:That makes me happy.]]", "今では、 / 英語で私に話しかけようとします。 / それが私をうれしくさせます。", "ナウ / ユー トライ トゥ トークトゥミー イン イングリッシュ / ザット メイクスミー ハピィ", label="Q") +
  sl("Well, / let me tell you / how English is useful / for communication.", "では、 / 話させてください / 英語がどれだけ役立つか / コミュニケーションに。", "ウェル / レット ミー テル ユー / ハウ イングリッシュ イズ ユースフル / フォー コミューニケイション") +
  sl("This is a story about Chika, / my Japanese friend.", "これはチカの話です、 / 私の日本人の友達の。", "ズィス イズ ア ストーリィ アバウト チカ / マイ ヂャパニーズ フレンド") +
  sl("When she visited a shrine in Kyoto, / [[2:a tourist asked her]] / [[2:{{to take a picture}}]] / in Chinese.", "彼女が京都の神社を訪れたとき、 / 観光客が彼女に頼みました / 写真をとるように / 中国語で。", "ウェン シー ヴィズィティッド ア シュライン イン キョウト / ア トゥアリスト アスクター / トゥ テイカ ピクチャァ / イン チャイニーズ", label="Q") +
  sl("Chika couldn't speak Chinese, / so she talked with her / in English.", "チカは中国語が話せなかったので、 / その人と話しました / 英語で。", "チカ クドゥント スピーク チャイニーズ / ソウ シー トークト ウィズ ハー / イン イングリッシュ") +
  hint("英語で話したのはチカが自分で決めたこと（頼まれたことではない）。") +
  sl("After that, / they talked to each other / in simple English.", "そのあと、 / 2人は話し合いました / かんたんな英語で。", "アフタァ ザット / ゼイ トークト トゥ イーチ アザァ / イン スィンプル イングリッシュ") +
  sl("Chika thought / the English she learned at school / is useful / for communicating with people / from other countries.", "チカは思いました / 学校で習った英語は / 役立つと / 人とコミュニケーションをとるのに / 外国の。", "チカ ソート / ズィ イングリッシュ シー ラーンド アット スクール / イズ ユースフル / フォー コミューニケイティング ウィズ ピープル / フラム アザァ カントリィズ") +
  sl("Please remember this. / It's wonderful / to talk with people / from different countries.", "このことを覚えていてください。 / すばらしいことです / 人と話すのは / いろいろな国の。", "プリーズ リメンバァ ズィス / イッツ ワンダフル / トゥ トーク ウィズ ピープル / フラム ディファレント カントリィズ") +
  sl("Please keep learning English. / [[3:It will {{help you in the future}}.]] / Thank you.", "英語を学び続けてください。 / 将来みなさんの役に立ちます。 / ありがとう。", "プリーズ キープ ラーニング イングリッシュ / イット ウィル ヘルピュー イン ザ フューチャァ / サンキュー", label="Q") +
  sl("Question 1: / Why is Mr. Jones happy now?", "質問1： / ジョーンズ先生は今なぜうれしいのですか。", "クウェスチョン ワン / ワイ イズ ミスタァ ヂョウンズ ハピィ ナウ", "質問") +
  sl("Question 2: / What did a tourist ask Chika to do / at the shrine in Kyoto?", "質問2： / 観光客はチカに何をするよう頼みましたか / 京都の神社で。", "クウェスチョン トゥー / ワット ディド ア トゥアリスト アスク チカ トゥ ドゥ / アット ザ シュライン イン キョウト") +
  sl("Question 3: / Which is true / about Mr. Jones' speech?", "質問3： / どれが正しいですか / ジョーンズ先生のスピーチについて。", "クウェスチョン スリー / ウィッチ イズ トゥルー / アバウト ミスタァ ヂョウンズィズ スピーチ"))

no6 = qcard(1, "No.6", "各3点", "先生の話を聞いて、3つの質問に答える",
 prob(JONES) +
 pre("選択肢を先に読んで、(1)は<b>うれしい理由</b>、(2)は<b>頼まれたこと</b>、(3)は<b>話の内容</b>が聞かれると予想しておく（質問は最後に流れる）。") +
 SCRIPT6 +
 '<div class="two">' +
 link(1, [("Q1 Why … happy now?", "今なぜうれしい？", "Now, you try to talk to me in English.", "今では英語で話しかけようとする", "→", "質問", "放送")], cap="(1) now の文。quiet は2年前") +
 link(2, [("Q2 What did a tourist ask Chika to do?", "何をするよう頼んだ？", "a tourist asked her to take a picture", "写真をとるように頼んだ", "→", "質問", "放送")], cap="(2) ask 人 to ～ の to のあと") +
 '</div>' +
 link(3, [("Q3 Which is true about the speech?", "スピーチについて正しいのは？", "Please keep learning English. It will help you in the future.", "英語を学び続けて。将来役に立つ", "→", "質問", "放送")], cap="(3) 最後のまとめ") +
 ans("(1) C　(2) D　(3) B") +
 ox([("(1) A", "授業で静かにしようとする", "×", "時", "quiet は2年前のようす"), ("(1) B", "今日が最後の授業だから", "×", "話", "最後の日なのは本当だが、うれしい理由ではない"), ("(1) C", "英語で先生に話しかけようとしてきた", "○", "○", "Now, you try to talk to me in English"), ("(1) D", "最初の授業を覚えているから", "×", "話", "覚えているのは2年前のようす"),
     ("(2) A", "バッグを運ぶよう頼んだ", "×", "ない", "話に出ない"), ("(2) B", "英語を使うよう頼んだ", "×", "人", "英語で話したのはチカが自分で決めた"), ("(2) C", "中国の歴史を話すよう頼んだ", "×", "ない", "話に出ない"), ("(2) D", "写真をとるよう頼んだ", "○", "○", "asked her to take a picture"),
     ("(3) A", "京都の話をするために例を使う", "×", "一部", "例は英語が役立つことを話すため"), ("(3) B", "英語は将来役に立つ", "○", "○", "It will help you in the future"), ("(3) C", "言語について話すことが大切", "×", "一部", "大切なのは外国の人と話すこと"), ("(3) D", "日本人の友達のことを考えてほしい", "×", "話", "考えてほしいのは英語を学び続けること")]) +
 miss("(2) B：英語で話したのは頼まれたことではない。<b>asked her to のあと</b>だけを聞く。"))

KENTA = ("Listen to the talk between Kenta and Emily, a student from the U.S., and read the questions. Then write the answer in English.<br>"
 "<span class='en'>(1) When did Kenta leave Aichi? → He left Aichi（　　　）.<br>"
 "(2) What did Emily ask Kenta about his friendship with Shinji? → She asked him（　　　）have been friends.<br>"
 "(3) Why is Emily going to Tokyo next Saturday? → Because the（　　　）to buy are not sold in her city.</span>")

SCRIPT7 = lis("放送台本（No.7・Kenta と Emily の会話）",
  sl("Hi, Kenta. / You look happy.", "こんにちは、ケンタ。 / うれしそうね。", "ハイ ケンタ / ユー ルック ハピィ", "Emily") +
  sl("Hi, Emily. / My friend, Shinji, / is coming from Aichi / to see me / next Saturday.", "やあ、エミリー。 / 友達のシンジが / 愛知から来るんだ / ぼくに会いに / 次の土曜日に。", "ハイ エミリィ / マイ フレンド シンヂ / イズ カミング フラム アイチ / トゥ スィー ミー / ネクスト サタデイ", "Kenta") +
  sl("That's great. / Did you live in Aichi?", "いいね。 / 愛知に住んでいたの？", "ザッツ グレイト / ディッヂュー リヴ イン アイチ", "Emily") +
  sl("Yes. / But, because of my father's job, / [[1:my family left Aichi]] / [[1:{{two years}} ago.]]", "うん。 / でも父の仕事のため、 / 家族は愛知を出たんだ / 2年前に。", "イエス / バット ビコーズ オヴ マイ ファーザァズ ヂャブ / マイ ファミリィ レフタイチ / トゥー イヤァズ アゴウ", "Kenta", label="Q") +
  sl("I see. / [[2:{{How long}} have you been friends]] / [[2:with him?]]", "そうなんだ。 / どのくらい友達なの / 彼と？", "アイ スィー / ハウ ロング ハヴ ユー ビーン フレンズ / ウィズ ヒム", "Emily", label="Q") +
  sl("For five years. / When I was ten years old, / I joined one of the baseball teams there. / Shinji was on the same team.", "5年間だよ。 / 10才のとき、 / そこで野球チームの1つに入ったんだ。 / シンジも同じチームだった。", "フォー ファイヴ イヤァズ / ウェン アイ ワズ テン イヤァズ オウルド / アイ ヂョインド ワン オヴ ザ ベイスボール ティームズ ゼア / シンヂ ワズ オン ザ セイム ティーム", "Kenta") +
  hint("five years は友達でいる期間。(1) の答えとまぜない。") +
  sl("Does he still play baseball?", "彼は今も野球をしているの？", "ダズィー スティル プレイ ベイスボール", "Emily") +
  sl("Yes, he does. / He is a member of the baseball club / at his school. / We will play baseball together / in the park.", "うん。 / 野球部に入っているよ / 学校の。 / いっしょに野球をするんだ / 公園で。", "イエス ヒー ダズ / ヒー イズ ア メンバァ オヴ ザ ベイスボール クラブ / アット ヒズ スクール / ウィ ウィル プレイ ベイスボール トゥゲザァ / イン ザ パーク", "Kenta") +
  sl("Do you have any plans / for next Saturday, Emily?", "何か予定ある？ / 次の土曜日、エミリー。", "ドゥ ユー ハヴ エニィ プランズ / フォー ネクスト サタデイ エミリィ", "Kenta") +
  sl("Yes. / I'm going to some bookstores / in Tokyo.", "うん。 / 本屋さんに行くの / 東京の。", "イエス / アイム ゴウイング トゥ サム ブックストアズ / イン トウキョウ", "Emily") +
  sl("[[3:I have been looking for some English {{books}}]] / about nature in Japan, / [[3:but I {{couldn't find them}}]] / [[3:at the bookstores in this city.]]", "英語の本をずっとさがしているの / 日本の自然についての、 / でも見つからなかった / この町の本屋では。", "アイ ハヴ ビーン ルッキン フォー サム イングリッシュ ブックス / アバウト ネイチャァ イン ヂャパン / バット アイ クドゥン ファインデム / アット ザ ブックストアズ イン ズィス スィティ", "Emily", label="Q") +
  sl("I hope / you can find the books / you want.", "～だといいね / 本が見つかる / ほしい。", "アイ ホウプ / ユー キャン ファインド ザ ブックス / ユー ワント", "Kenta") +
  sl("Thanks. / Oh, the next class starts / in a few minutes. / See you, Kenta.", "ありがとう。 / あ、次の授業が始まる / あと数分で。 / またね、ケンタ。", "サンクス / オウ ザ ネクスト クラス スターツ / イン ア フュー ミニッツ / スィー ユー ケンタ", "Emily") +
  hint("No.7 は、質問は放送されない（問題用紙の質問を先に読んでおく）。"))

no7 = qcard(1, "No.7", "各3点", "会話を聞いて、英語で答える",
 prob(KENTA) +
 pre("答えの文の<b>（　）の前後</b>を先に読む：(1) left Aichi（　）→ <b>いつ</b>（ago まで書く）　(2) asked him（　）have been friends → <b>どのくらい</b>（how long ＋ 主語）　(3) the（　）to buy → <b>買いたい物</b>") +
 SCRIPT7 +
 link(1, [("He left Aichi（ いつ ）.", "", "my family left Aichi two years ago", "2年前に愛知を出た", "→", "答えの文", "放送")], cap="(1) 答えの文に ago がないので two years ago まで書く") +
 link(2, [("She asked him（　）have been friends.", "どのくらい友達か", "How long have you been friends with him?", "彼とどのくらい友達なの？", "→", "答えの文", "放送")], cap="(2) 文の中では how long ＋ 主語 ＋ 動詞。you → they（ケンタとシンジ）") +
 link(3, [("the（　）to buy are not sold in her city", "買いたい＿＿がこの町で売っていない", "looking for some English books … couldn't find them at the bookstores in this city", "英語の本をさがしているが、この町の本屋になかった", "→", "答えの文", "放送")], cap="(3) books ＋ she wants（彼女がほしい）→ to buy につなぐ") +
 grp(ans("(1) two years ago　(2) how long they　(3) books she wants"),
     touan("この形で書けば各3点", "(1) He left Aichi（ <span class='fill'>two years ago</span> ）.<br>(2) She asked him（ <span class='fill'>how long they</span> ）have been friends.<br>(3) Because the（ <span class='fill'>books she wants</span> ）to buy are not sold in her city.")) +
 gen([("(1) two years", "two years ago", "答えの文に ago がない"), ("(2) how long have they", "how long they", "文の中では疑問文の順にしない"), ("(3) books she want", "books she wants", "主語 she → wants")]))

D1 = dict(n=1, title="放送を聞いて答える問題", pt="28点", head=ASK1 + W1 + HOW1, qs=[no1, no2, no3, no4, no5, no6, no7])
