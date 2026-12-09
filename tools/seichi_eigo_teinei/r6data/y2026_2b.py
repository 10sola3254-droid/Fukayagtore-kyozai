# -*- coding: utf-8 -*-
# 2026年度 正智深谷 第2回 英語　大問E〜G（長文）
from sg import *

# ---------------- 大問E お礼のメール ----------------
E_PASS = passage("本文（アユミのお礼のメール）",
 '<div class="small" style="margin:0.5mm 0 1mm">From（差出人）：Ayumi Kobayashi　To（あて先）：Mr. and Mrs. Johnson（ジョンソン夫妻）　Date：August 10　Subject（件名）：Thank You for the Wonderful Weekend（すてきな週末をありがとう）</div>' +
 para("第1段落：お礼の気持ち") +
 sl("Dear Mr. and Mrs. Johnson,", "ジョンソンご夫妻へ") +
 sl("I hope you are doing well.", "お元気でお過ごしのことと思います。") +
 sl("I am writing to thank you / for the wonderful weekend / I spent at your house.", "お礼を言いたくて書いています / すてきな週末の / お宅で過ごした。") +
 sl("It was a very special experience for me, / and I learned many new things.", "私にとってとても特別な経験で、 / 新しいことをたくさん学びました。") +
 sl("I also had a great chance / to practice English, / and it made me feel more confident / and motivated to study more.", "すばらしい機会もありました / 英語を練習する、 / それで自信がつき / もっと勉強しようという気持ちになりました。") +
 para("第2段落：土曜日（ハイキング）") +
 sl("On Saturday, / [[1:I really enjoyed the hiking trip.]]", "土曜日は、 / ハイキングがとても楽しかったです。") +
 sl("The weather was nice, / and the mountain trail / was beautiful and peaceful.", "天気が良く、 / 山道は / 美しくおだやかでした。") +
 sl("When we reached the top, / the view was amazing.", "頂上に着いたとき、 / 景色はすばらしかったです。") +
 sl("[[5:I took many pictures]] / to remember the moment / and share with my family and friends in Japan.", "写真をたくさんとりました / その時を覚えておくため、 / そして日本の家族や友達に見せるために。") +
 sl("Thank you very much / for preparing lunch.", "本当にありがとうございました / お昼ご飯を用意してくださって。") +
 sl("The sandwiches were delicious, / and I was surprised / by the homemade bread.", "サンドイッチはおいしく、 / おどろきました / 手作りのパンに。") +
 sl("It was my first time / eating bread made at home, / and I liked it very much.", "初めてでした / 家で作ったパンを食べるのは、 / とても気に入りました。") +
 sl("It had a soft texture / and a nice smell.", "やわらかい食感で / 良いにおいがしました。") +
 para("第3段落：日曜日（科学博物館）") +
 sl("On Sunday, / I had fun / at the science museum.", "日曜日は、 / 楽しみました / 科学博物館で。") +
 sl("The robot exhibition / was very interesting and exciting.", "ロボット展は / とてもおもしろくてわくわくしました。") +
 sl("[[2:I was amazed to see]] / [[2:how robots can help people in daily life]], / such as cleaning, cooking, and even talking.", "見ておどろきました / ロボットが毎日の生活でどう人を助けられるかを、 / そうじや料理、話すことまで。") +
 sl("[[2:I also learned about new inventions]] / and how science is changing our world / in many ways.", "新しい発明についても学びました / そして科学がどう世界を変えているかも / いろいろな面で。") +
 sl("[[3:Talking with your son, Alex,]] / was also a great experience.", "息子さんのアレックスと話したことも / すばらしい経験でした。") +
 sl("He was very friendly / and [[3:helped me learn]] / [[3:many new English words and phrases.]]", "彼はとても親切で / 学ぶのを手伝ってくれました / 新しい英語の単語や言い回しをたくさん。") +
 sl("I enjoyed our conversation / and felt happy / that [[5:I could understand and speak more than before.]]", "会話を楽しみ、 / うれしく思いました / 前より理解できて話せたことを。") +
 para("第4段落：もう一度お礼") +
 sl("Thank you again [[4:( 　 ) your kindness]] / and warm welcome.", "親切に（　）もう一度お礼を言います / そして温かく迎えてくださって。") +
 sl("I felt comfortable and relaxed / during my stay.", "居心地が良くくつろげました / 滞在中。") +
 sl("Please say hello to Alex / for me.", "アレックスによろしく伝えてください / 私から。") +
 sl("I hope I can visit you again someday / and learn even more.", "いつかまた訪ねたいです / そしてもっと学びたいです。") +
 sl("This weekend gave me / a lot of good memories, / and I will never forget it.", "この週末は私にくれました / たくさんの良い思い出を、 / 決して忘れません。") +
 sl("Sincerely, / Ayumi Kobayashi", "心をこめて / 小林アユミ"))

E = Dai("E", "長文読解（お礼のメール）",
 asklist([(1, "アユミは先週末に何をした？（英問）", "土曜日の段落 hiking trip"),
          (2, "ロボット展を楽しんだ理由（英問）", "I was amazed / learned"),
          (3, "Alex はだれだと考えられる？（英問）", "your son, Alex"),
          (4, "Thank you again (　) your kindness", "Thank you ＋ ？ ＋ 理由"),
          (5, "本文と一致するもの", "曜日・写真・パン・英語")]) +
 words([("spend（spent）", "スペンド", "過ごす（過ごした）"), ("experience", "イクスピアリエンス", "経験"), ("confident", "カンフィデント", "自信がある"),
        ("motivated", "モウティヴェイティド", "やる気がある"), ("trail", "トレイル", "山道"), ("reach", "リーチ", "着く"), ("prepare", "プリペア", "用意する"),
        ("homemade", "ホウムメイド", "手作りの"), ("texture", "テクスチャ", "食感・手ざわり"), ("exhibition", "エクスィビション", "展示会"),
        ("be amazed", "アメイズド", "おどろく"), ("daily life", "デイリ ライフ", "毎日の生活"), ("invention", "インヴェンション", "発明"),
        ("phrase", "フレイズ", "言い回し"), ("kindness", "カインドネス", "親切"), ("comfortable", "カンフォタブル", "居心地が良い")]) + E_PASS,
 [
 R(1, "先週末にしたこと",
   "What did Ayumi do last weekend?" + CH("① She made bread.", "② She drew many pictures.", "③ She cooked sandwiches.", "④ She went to the mountain."),
   "アユミは先週末に何をしたか。",
   link(1, [("She went to the mountain.", "山へ行った", "I really enjoyed the hiking trip … the mountain trail", "ハイキング・山道", "＝", "選択肢の言葉", "本文の言葉")]),
   "④", [("①", "パンを作った", "×", "人", "パンを作ったのはジョンソンさん（homemade）"),
          ("②", "絵をたくさんかいた", "×", "一部", "pictures は「写真」。took many pictures"),
          ("③", "サンドイッチを作った", "×", "人", "用意したのはジョンソンさん"),
          ("④", "山へ行った", "○", "○", "hiking trip・mountain trail・the top")],
   "②の drew pictures（絵をかいた）と本文の took pictures（写真をとった）はちがう。"),
 R(2, "ロボット展を楽しんだ理由",
   "Why did Ayumi enjoy the robot exhibition?" + CH("① She loves robot animation.", "② She is interested in technology.", "③ She talks about Alex.", "④ She taught many English words."),
   "アユミがロボット展を楽しんだ理由。",
   link(2, [("She is interested in technology.", "技術に興味がある", "I was amazed to see how robots can help … I also learned about new inventions", "ロボットの働きにおどろき、新しい発明を学んだ", "＝", "選択肢の言葉", "本文の言葉")]),
   "②", [("①", "ロボットのアニメが大好き", "×", "ない", "アニメの話はない"),
          ("②", "技術に興味がある", "○", "○", "robots・inventions・science"),
          ("③", "アレックスについて話す", "×", "話", "ロボット展の理由ではない"),
          ("④", "英単語をたくさん教えた", "×", "人", "教えたのはアレックス")],
   "technology（技術）という言葉は本文にない。robots・inventions・science を<b>まとめた言葉</b>が technology。"),
 R(3, "Alex はだれ？",
   "Who is Alex likely to be?" + CH("① He is Ayumi's host brother.", "② He doesn't speak English.", "③ He doesn't have friends.", "④ He knows many Japanese words and phrases."),
   "Alex はアユミにとってだれだと考えられるか。",
   link(3, [("Ayumi's host brother", "アユミのホストブラザー", "your son, Alex", "（ジョンソン夫妻の）息子のアレックス", "＝", "選択肢の言葉", "本文の言葉")]),
   "①", [("①", "アユミのホストブラザー", "○", "○", "泊まった家の息子 ＝ ホストブラザー"),
          ("②", "英語を話さない", "×", "逆", "英単語を教えてくれた"),
          ("③", "友達がいない", "×", "ない", "very friendly（とても親切）"),
          ("④", "日本語の単語をたくさん知っている", "×", "逆", "教えたのは English words")],
   bub_="アユミはジョンソン家に泊まった。その家の<b>息子</b> ＝ アユミから見ると host brother（ホームステイ先の兄弟）。"),
 R(4, "Thank you for 〜",
   "Thank you again (　) your kindness and warm welcome." + CH("① for", "② what", "③ of", "④ in"),
   "Thank you と「理由（親切）」をつなぐ語。",
   chunks([("Thank you", "ありがとう", 1), ("for", "〜のことで", 4), ("your kindness", "あなたの親切", 2)]) +
   '<div class="small">本文の中にも同じ形がある：Thank you very much <b>for</b> preparing lunch.</div>',
   "①　for", [("①", "for", "○", "合う", "Thank you for 〜"),
               ("②", "what", "×", "形が合わない", ""),
               ("③", "of", "×", "形が合わない", ""),
               ("④", "in", "×", "形が合わない", "")],
   "答えのヒントが同じ本文の中にあることも多い（第2段落の Thank you … for preparing lunch）。"),
 R(5, "本文と一致するもの",
   "本文の内容と一致しているものを選びなさい。" + CH("① Ayumi visited the Johnsons on a weekday.", "② Ayumi enjoyed the hiking trip and took many pictures.", "③ Ayumi didn't like the sandwiches because they were made with homemade bread.", "④ Ayumi had trouble speaking English during her visit."),
   "選択肢を1つずつ本文とくらべる。",
   link(5, [("enjoyed the hiking trip and took many pictures", "ハイキングを楽しみ写真をとった", "I really enjoyed the hiking trip … I took many pictures", "", "＝", "選択肢の言葉", "本文の言葉")]),
   "②", [("①", "平日に訪ねた", "×", "時", "土曜日・日曜日 ＝ 週末（weekend）"),
          ("②", "ハイキングを楽しみ、写真をたくさんとった", "○", "○", ""),
          ("③", "手作りパンなのでサンドイッチがきらい", "×", "逆", "delicious・liked it very much"),
          ("④", "英語を話すのに苦労した", "×", "逆", "前より理解できて話せた")],
   "weekday（平日）と weekend（週末）を見まちがえない。"),
 ])

# ---------------- 大問F ラグビーワールドカップ ----------------
F_PASS = passage("本文（ラグビーワールドカップ）",
 para("第1段落：ラグビーワールドカップとは") +
 sl("The Rugby World Cup / is one of the biggest sporting events / in the world!", "ラグビーワールドカップは / 最も大きなスポーツ大会の1つだ / 世界で！") +
 sl("It takes place / every four years, / and it's a chance / for the best rugby teams from different countries / to compete against each other.", "それは開かれる / 4年ごとに、 / そしてそれは機会だ / いろいろな国の最も強いチームが / 競い合う。") +
 sl("[[1:The latest World Cup was held in France]], / and it was a great success.", "最近のワールドカップはフランスで開かれ、 / 大成功だった。") +
 sl("Many people watched the matches on TV / and supported their favorite teams.", "多くの人がテレビで試合を見て / 好きなチームを応援した。") +
 para("第2段落：参加したチーム") +
 sl("Many countries participated / in the tournament.", "多くの国が参加した / 大会に。") +
 sl("Teams from places like / New Zealand, South Africa, England, and Australia / were all there, / and they played some amazing games.", "〜のような所のチームが / ニュージーランド、南アフリカ、イングランド、オーストラリア / みんなそこにいて、 / すばらしい試合をした。") +
 sl("The competition was very tough, / and every team wanted to win.", "競争はとても厳しく、 / どのチームも勝ちたかった。") +
 para("第3段落：予想外の結果") +
 sl("[[2:One of the most exciting things]] / about the Rugby World Cup / [[2:is the unexpected results.]]", "最もわくわくすることの1つは / ラグビーワールドカップについて / 予想外の結果だ。") +
 sl("Sometimes, / a team that isn't expected to win / can beat a strong team.", "ときどき、 / 勝つと思われていないチームが / 強いチームを負かすことがある。") +
 sl("For example, / in the past, / Japan played very well / and surprised many people.", "たとえば、 / 以前、 / 日本はとても良い試合をして / 多くの人をおどろかせた。") +
 sl("Even if they didn't always win, / they played with a lot of heart / and showed the world / their passion for rugby.", "いつも勝ったわけではなくても、 / 心をこめてプレーし / 世界に見せた / ラグビーへの情熱を。") +
 para("第4段落：試合のようす（下線部）") +
 sl("The matches were filled / with exciting moments.", "試合は満ちていた / わくわくする瞬間に。") +
 sl("[[3:Players ran fast, passed the ball, and tackled each other.]]", "選手は速く走り、ボールをパスし、タックルし合った。") +
 sl("[[3:The crowds cheered loudly]] / for every try and tackle.", "観客は大声で応援した / トライやタックルのたびに。") +
 sl("It was great fun / to watch!", "とても楽しかった / 見ていて！") +
 sl("The final match was the most important game, / and the two best teams / played for the championship there.", "決勝戦が最も大事な試合で、 / 最も強い2チームが / そこで優勝をかけて戦った。") +
 sl("The game was close and very exciting, / and [[3:the winning team celebrated with their fans.]]", "試合は接戦でとてもわくわくし、 / 勝ったチームはファンと一緒に喜び合った。") +
 para("第5段落：勝つことだけではない") +
 sl("The Rugby World Cup / [[4:is not just about winning.]]", "ラグビーワールドカップは / 勝つことだけではない。") +
 sl("[[4:It's also about respect and friendship.]]", "尊敬と友情でもある。") +
 sl("Players from different countries / met and became friends.", "いろいろな国の選手が / 出会い、友達になった。") +
 sl("They played fair / and supported each other.", "彼らは正々堂々とプレーし / 支え合った。") +
 sl("The fans also had a good time, / cheering for their teams / and enjoying the atmosphere.", "ファンも楽しい時間を過ごした、 / チームを応援し / ふんいきを楽しんで。") +
 sl("It's the great event / that brings people together / from all over the world.", "それはすばらしい大会だ / 人々を1つにする / 世界中から。") +
 sl("[[5:It shows how exciting rugby is]], / and ( 　 )", "それはラグビーがどれほどわくわくするかを見せ、 / そして（　）") +
 note("compete 競う／participate 参加する／tough 厳しい／unexpected 予想外の／passion 情熱／tackle タックル（する）／championship 優勝／atmosphere ふんいき"))

F = Dai("F", "長文読解（説明文：ラグビーワールドカップ）",
 asklist([(1, "最近の大会が開かれた国", "The latest World Cup was held in 〜"),
          (2, "最もおもしろいことの1つ", "One of the most exciting things"),
          (3, "下線部に「当てはまらない」もの", "第4段落を選択肢と1つずつ"),
          (4, "勝つことのほかに大切なこと", "not just about winning"),
          (5, "最後の（　）", "全体の流れ・ワールドカップ"),
          (6, "タイトル", "全体で言いたいこと")]) +
 words([("take place", "テイク プレイス", "開かれる"), ("every four years", "エヴリ フォー イヤズ", "4年ごとに"), ("compete", "コンピート", "競う"),
        ("latest", "レイテスト", "最近の・最新の"), ("be held", "ヘルド", "開かれる"), ("success", "サクセス", "成功"),
        ("participate", "パーティスィペイト", "参加する"), ("tournament", "トゥアナメント", "大会"), ("tough", "タフ", "厳しい"),
        ("unexpected", "アニクスペクティド", "予想外の"), ("beat", "ビート", "負かす"), ("passion", "パッション", "情熱"),
        ("cheer", "チア", "応援する"), ("championship", "チャンピオンシップ", "優勝"), ("respect", "リスペクト", "尊敬"),
        ("friendship", "フレンドシップ", "友情"), ("atmosphere", "アトモスフィア", "ふんいき"), ("look forward to ～", "ルック フォーワド", "～を楽しみに待つ")]) + F_PASS,
 [
 R(1, "最近の大会が開かれた国",
   "最近のラグビーワールドカップが行われたのはどこか。" + CH("① イングランド", "② フランス", "③ ニュージーランド", "④ 南アフリカ"),
   "いちばん最近の大会の開催国。",
   link(1, [("最近の大会が行われた国", "", "The latest World Cup was held in France", "最近のワールドカップはフランスで開かれた", "＝", "問題の言葉", "本文の言葉")]),
   "②", [("①", "イングランド", "×", "一部", "参加したチームの国"),
          ("②", "フランス", "○", "○", "was held in France"),
          ("③", "ニュージーランド", "×", "一部", "参加したチームの国"),
          ("④", "南アフリカ", "×", "一部", "参加したチームの国")],
   "第2段落の国名は「参加したチーム」。開かれた国ではない。"),
 R(2, "最もおもしろいことの1つ",
   "ラグビーワールドカップで最も面白いことのひとつとして挙げられていることは何か。" + CH("① 強豪国が必ず勝ちあがること", "② 4年に一度開催されること", "③ 日本が世界に強さを示したこと", "④ 予想外の結果があること"),
   "問題文の「最も面白いことのひとつ」と同じ英語をさがす。",
   link(2, [("最も面白いことのひとつ", "", "One of the most exciting things … is the unexpected results", "最もわくわくすることの1つは予想外の結果", "＝", "問題の言葉", "本文の言葉")]),
   "④", [("①", "強豪国が必ず勝つ", "×", "逆", "弱いチームが勝つこともある"),
          ("②", "4年に一度", "×", "一部", "本当だが「最も面白いこと」ではない"),
          ("③", "日本が強さを示した", "×", "一部", "予想外の結果の「例」"),
          ("④", "予想外の結果がある", "○", "○", "the unexpected results")],
   "③は For example（たとえば）のあとの「例」。聞かれているのは例ではなく、まとめの言葉。"),
 R(3, "下線部に当てはまらないもの",
   "下線部の内容に<b>当てはまらないもの</b>を選びなさい。" + CH("① 選手が走り、ボールをパスし、タックルすること", "② 観客が大声で応援すること", "③ 決勝はせまい場所でおこなわれること", "④ 優勝したチームがファンに祝福されること"),
   "第4段落（下線部）に書かれて<b>いない</b>もの。",
   flow("走る・パス・タックル", "観客が大声で応援", "決勝で2チームが戦う", "勝ったチームがファンと喜ぶ") + '<div class="small">「せまい場所」は<b>どこにもない</b>。close は「接戦の」という意味（「近い・せまい」ではない）。</div>',
   "③", [("①", "走る・パス・タックル", "○", "○", "Players ran fast, passed the ball, and tackled"),
          ("②", "観客が大声で応援", "○", "○", "The crowds cheered loudly"),
          ("③", "決勝はせまい場所", "×", "ない", "The game was close ＝ 接戦だった"),
          ("④", "優勝チームがファンと祝う", "○", "○", "the winning team celebrated with their fans")],
   "close を「せまい・近い」と読むと③を○にしてしまう。試合が close ＝ <b>接戦</b>。", pick="③"),
 R(4, "勝つことのほかに大切なこと",
   "ラグビーワールドカップにおいて、勝つことのほかに大切なことは何か。" + CH("① Making money", "② Traveling to new places", "③ Respect and friendship", "④ Learning new languages"),
   "「勝つことだけではない」のすぐあと。",
   link(4, [("勝つことのほかに", "", "is not just about winning. It's also about respect and friendship.", "勝つことだけではない。尊敬と友情でもある", "＝", "問題の言葉", "本文の言葉")]),
   "③", [("①", "お金をかせぐこと", "×", "ない", ""),
          ("②", "新しい場所へ旅すること", "×", "ない", ""),
          ("③", "尊敬と友情", "○", "○", "respect and friendship"),
          ("④", "新しい言葉を学ぶこと", "×", "ない", "")],
   bub_="not just A ／ also B ＝「A だけでなく B も」。also のあとが答え。"),
 R(5, "最後の（　）",
   "（　）に当てはまるのは次のどれか。" + CH("① everyone respects their old friends!", "② everyone is looking forward to the next World Cup!", "③ everyone can become rugby player!", "④ everyone supports their favorite teams only for winning!"),
   "「ラグビーがどれほどわくわくするかを見せ、そして（　）」の（　）。",
   link(5, [("It shows how exciting rugby is, and ( )", "ラグビーがどんなにわくわくするか → そして", "everyone is looking forward to the next World Cup!", "みんな次の大会を楽しみにしている", "→", "本文の言葉", "選択肢")]),
   "②", [("①", "みんな昔の友達を尊敬する", "×", "ない", "old friends の話はない"),
          ("②", "みんな次のワールドカップを楽しみにしている", "○", "○", "わくわく → 次も楽しみ"),
          ("③", "だれでもラグビー選手になれる", "×", "ない", ""),
          ("④", "勝つためだけに応援する", "×", "逆", "not just about winning")],
   "④は第5段落「勝つことだけではない」と逆。only for winning に注意。"),
 R(6, "本文のタイトル",
   "本文のタイトルとして最もふさわしいものを選びなさい。" + CH("① The Spirit of the Rugby World Cup", "② The History of the Rugby World Cup", "③ The Strongest Team in the Rugby World Cup", "④ The Rules of the Rugby World Cup"),
   "文章<b>全体</b>で言いたいこと。",
   tbl(["段落", "内容"], [["1・2", "大会の説明・参加国"], ["3", "予想外の結果・日本の情熱"], ["4", "試合のわくわく"], ["5", "{{勝つことだけでなく尊敬と友情}}"]]),
   "①", [("①", "ラグビーワールドカップの精神", "○", "全体", "情熱・尊敬・友情"),
          ("②", "ラグビーワールドカップの歴史", "×", "ない", "歴史は書いていない"),
          ("③", "最強のチーム", "×", "ない", "どこが強いかの話ではない"),
          ("④", "ルール", "×", "ない", "ルールの説明はない")],
   "spirit ＝ 精神・心。最後の段落（筆者がいちばん言いたいこと）に合うタイトルを選ぶ。"),
 ])

# ---------------- 大問G ジュディと科学コンテスト ----------------
G_PASS = passage("本文（ジュディと科学コンテスト）",
 para("第1段落：はずかしがりのジュディ") +
 sl("Judy was a quiet and shy high school student / who loved science.", "ジュディは静かではずかしがりの高校生だった / 科学が大好きな。") +
 sl("She spent hours / reading books about space, animals, and amazing inventions.", "何時間も過ごした / 宇宙や動物やすばらしい発明の本を読んで。") +
 sl("Her dream was to become a scientist / and discover something new / that could help people.", "彼女の夢は科学者になって / 何か新しいものを見つけることだった / 人の役に立つ。") +
 sl("However, / there was one big problem / —[[1:she didn't like speaking in front of others.]]", "しかし、 / 1つ大きな問題があった / ―人前で話すのが好きではなかった。") +
 sl("Even answering questions in class / made her nervous, / and she tried not to speak in public.", "授業で質問に答えることさえ / 彼女を緊張させ、 / 人前で話さないようにしていた。") +
 para("第2段落：コンテストのお知らせ") +
 sl("One day, / her science teacher made an announcement.", "ある日、 / 理科の先生がお知らせをした。") +
 sl("“Next month, / we'll hold a school science contest,” she said. / “You can work alone / or with a partner.”", "「来月、 / 学校の科学コンテストを開きます」と先生は言った。 / 「1人でも / パートナーと一緒でもいいです。」") +
 sl("(A) <u>Judy's heart started to beat faster.</u>", "（A）ジュディの心臓はどきどきし始めた。") +
 sl("She really wanted to join the contest, / but [[1:the idea of standing in front of an audience]] / [[1:made her feel nervous.]]", "コンテストにとても出たかった / が、観客の前に立つと考えると / 緊張した。") +
 sl("Just as she was thinking about giving up, / her best friend Meg turned to her and said, / “Let's do it together!", "ちょうどあきらめようと考えていたとき、 / 親友のメグがふり向いて言った、 / 「一緒にやろうよ！") +
 sl("We can make a great team, / and I'll help you / with the presentation.”", "いいチームになれるよ、 / それに手伝うよ / 発表を。」") +
 para("第3段落：研究") +
 sl("They decided to study / how plants grow / in different environments.", "2人は研究することにした / 植物がどう育つかを / ちがう環境で。") +
 sl("[[2:They planted seeds in three conditions]]: / natural sunlight, shade, and artificial light.", "3つの条件で種をまいた： / 自然の日光、日かげ、人工の光。") +
 sl("[[2:Every day, they measured the height of the plants]] / [[2:and took notes.]]", "毎日、植物の高さを測り / メモをとった。") +
 sl("After two weeks, / they had collected enough data / to write a report and create a poster.", "2週間後、 / 十分なデータを集めていた / レポートを書きポスターを作るのに。") +
 para("第4段落：発表の練習") +
 sl("〔ア〕 Judy enjoyed the research part.", "〔ア〕 ジュディは研究の部分は楽しんだ。") +
 sl("〔イ〕 She worked hard to organize the results / and [[2:helped to design a colorful poster.]]", "〔イ〕 結果をまとめるのをがんばり / カラフルなポスター作りを手伝った。") +
 sl("〔ウ〕 [[3:Her hands were cold, / and her voice was shaky.]]", "〔ウ〕 手は冷たく、 / 声はふるえていた。") +
 sl("“I can't speak in front of everyone,” / she said, / looking down.", "「みんなの前で話せない」 / と彼女は言った、 / 下を向いて。") +
 sl("〔エ〕 Meg gently smiled and said, / “You know this topic / better than anyone.", "〔エ〕 メグはやさしくほほえんで言った、 / 「このテーマのことを知っている / だれよりもよく。") +
 sl("Just imagine / you're explaining it to me.", "ただ想像して / 私に説明しているって。") +
 sl("You don't have to be perfect / —just be yourself.” 〔オ〕", "完ぺきでなくていい / ―ありのままでいいよ。」〔オ〕") +
 para("第5段落：コンテストの日") +
 sl("On the day of the contest, / Judy felt nervous / as she stood in front of the audience.", "コンテストの日、 / ジュディは緊張した / 観客の前に立ったとき。") +
 sl("Her hands were shaking, / and her heart was beating fast.", "手はふるえ、 / 心臓はどきどきしていた。") +
 sl("She saw students whispering, / teachers watching, / and parents smiling.", "生徒たちがささやき、 / 先生たちが見つめ、 / 親たちがほほえんでいるのが見えた。") +
 sl("Meg began the presentation with confidence / and introduced their project. / Then it was Judy's turn.", "メグは自信をもって発表を始め / 研究を紹介した。 / それからジュディの番になった。") +
 sl("She took a deep breath / and looked at the poster.", "彼女は深呼吸して / ポスターを見た。") +
 sl("To her surprise, / the words came naturally.", "おどろいたことに、 / 言葉が自然に出てきた。") +
 sl("She explained the experiment clearly, / showed the results, / and even answered questions from the judges.", "実験をはっきり説明し、 / 結果を見せ、 / 審査員の質問にも答えた。") +
 sl("Her voice grew stronger / with each sentence.", "声は強くなっていった / 1文ごとに。") +
 sl("When she finished, / the audience clapped loudly.", "終わると、 / 観客は大きな拍手をした。") +
 sl("Judy smiled, / feeling proud and relieved.", "ジュディはほほえんだ、 / ほこらしく、ほっとして。") +
 para("第6段落：結果と気づき") +
 sl("Later that afternoon, / the winners were announced. / [[4:Judy and Meg won second prize.]]", "その日の午後、 / 入賞者が発表された。 / ジュディとメグは2位になった。") +
 sl("Judy couldn't believe it. / “I did it,” she said with joy. / “I actually spoke in front of everyone!”", "ジュディは信じられなかった。 / 「やったわ」とうれしそうに言った。 / 「本当にみんなの前で話せた！」") +
 sl("Her teacher came over and said, / “You were [[4:( B )]]. / [[4:You should be proud of yourself.]]”", "先生がやって来て言った、 / 「あなたは（B）でした。 / 自分をほこりに思っていいですよ。」") +
 sl("At that moment, / Judy realized something very important:", "そのとき、 / ジュディはとても大切なことに気づいた：") +
 sl("[[5:confidence doesn't mean never being afraid]] / —(C) <u>it means trying, even when you are.</u>", "自信とは決してこわがらないことではない / ―（C）こわいときでも挑戦することだ。") +
 sl("From that day on, / Judy joined more school events, / [[6:helped younger students with their science projects]], / and began to believe in herself / more and more.", "その日から、 / ジュディはもっと学校行事に参加し、 / 年下の生徒の科学の研究を手伝い、 / 自分を信じ始めた / ますます。") +
 sl("Her dream of becoming a scientist / no longer felt far away. / It felt real / —and possible.", "科学者になる夢は / もう遠く感じなかった。 / 本物に感じた / ―そしてかなうものに。") +
 note("shy はずかしがりの／nervous 緊張して／audience 観客／environment 環境／condition 条件／artificial 人工の／measure 測る／freeze（froze）固まる／relieved ほっとした"))

G = Dai("G", "長文読解（物語：ジュディと科学コンテスト）",
 asklist([(1, "下線部(A) どきどきした理由（英語の選択肢）", "直後の but 〜 made her feel nervous"),
          (2, "ジュディとメグの行動に「当てはまらない」もの", "第3・4段落の行動"),
          (3, "「でも発表の練習で固まった」が入る位置", "練習で固まった ＝ 手が冷たい・声がふるえる"),
          (4, "空所（B）", "2位・ほこりに思っていい"),
          (5, "下線部(C)で省略された一語", "前半の never being afraid"),
          (6, "コンテストのあとにしたこと", "From that day on")]) +
 words([("shy", "シャイ", "はずかしがりの"), ("discover", "ディスカヴァ", "発見する"), ("nervous", "ナーヴァス", "緊張して"),
        ("in public", "イン パブリク", "人前で"), ("announcement", "アナウンスメント", "お知らせ"), ("beat", "ビート", "（心臓が）打つ"),
        ("audience", "オーディエンス", "観客・聞き手"), ("give up", "ギヴ アップ", "あきらめる"), ("presentation", "プレゼンテイション", "発表"),
        ("environment", "インヴァイロンメント", "環境"), ("measure", "メジャ", "測る"), ("organize", "オーガナイズ", "まとめる"),
        ("freeze（froze）", "フリーズ", "固まる（固まった）"), ("shaky", "シェイキ", "ふるえる"), ("judge", "ジャッジ", "審査員"),
        ("relieved", "リリーヴド", "ほっとした"), ("prize", "プライズ", "賞"), ("confidence", "カンフィデンス", "自信")]) + G_PASS,
 [
 R(1, "どきどきした理由",
   "下線部(A)のようになった理由を表す最も適切なものを選びなさい。" + CH("① The teacher told her not to work so hard.", "② She was afraid of speaking in front of others.", "③ She didn't want to have a partner.", "④ The teacher didn't understand her feeling."),
   "ジュディの心臓がどきどきし始めた理由。",
   link(1, [("She was afraid of speaking in front of others.", "人前で話すのがこわかった", "the idea of standing in front of an audience made her feel nervous", "観客の前に立つと考えると緊張した", "＝", "選択肢の言葉", "本文の言葉")]),
   "②", [("①", "先生にがんばりすぎるなと言われた", "×", "ない", ""),
          ("②", "人前で話すのがこわかった", "○", "○", "she didn't like speaking in front of others"),
          ("③", "パートナーがほしくなかった", "×", "逆", "メグと組んだ"),
          ("④", "先生が気持ちをわかってくれなかった", "×", "ない", "")],
   bub_="下線部の<b>すぐ後ろ</b>の but 〜 made her feel nervous（緊張させた）が理由。第1段落にも同じことが書いてある。"),
 R(2, "行動に当てはまらないもの",
   "Judy と Meg の行動として<b>当てはまらないもの</b>を選びなさい。" + CH("① JudyとMegは、種をまいて3つの異なる条件で育てた", "② JudyとMegは、毎日植物の高さを測ってメモをとった", "③ Judyは、実験結果をまとめてポスターをつくった", "④ Megは、緊張して人前で話すことができなかった"),
   "本文と<b>合わない</b>行動。",
   link(2, [("Megは緊張して話せなかった", "選択肢④", "Meg began the presentation with confidence", "メグは自信をもって発表を始めた", "⇔", "選択肢の言葉", "本文の言葉")]),
   "④", [("①", "3つの条件で育てた", "○", "○", "planted seeds in three conditions"),
          ("②", "毎日高さを測ってメモ", "○", "○", "measured the height … took notes"),
          ("③", "結果をまとめてポスター", "○", "○", "organize the results … design a colorful poster"),
          ("④", "メグが緊張して話せなかった", "×", "人", "緊張したのはジュディ。メグは自信をもって発表")],
   "緊張していたのは<b>ジュディ</b>。人をとりかえた選択肢に注意。", pick="④"),
 R(3, "一文が入る位置",
   "次の一文が入る位置として最も適切なものを選びなさい。<br>But when it was time to practice the presentation, she froze." + CH("① 〔ア〕", "② 〔イ〕", "③ 〔ウ〕", "④ 〔エ〕", "⑤ 〔オ〕"),
   "「でも発表を練習する時になると、彼女は固まってしまった」が入る場所。",
   flow("研究は楽しい", "ポスターもがんばった", "<b>But</b> 発表練習で固まった", "手が冷たい・声がふるえる") +
   link(3, [("But … she froze.", "でも固まった", "Her hands were cold, and her voice was shaky.", "手が冷たく声がふるえていた", "→", "入れる文", "すぐ後ろ")]),
   "③　〔ウ〕", [("①", "〔ア〕 研究を楽しんだの前", "×", "話に合わない", "まだ発表の話ではない"),
                ("②", "〔イ〕 ポスター作りの前", "×", "話に合わない", "But の前後が反対にならない"),
                ("③", "〔ウ〕 手が冷たいの前", "○", "順", "良いこと → But → 固まる → 手が冷たい"),
                ("④", "〔エ〕 メグのはげましの前", "×", "時がちがう", "もう話せないと言ったあと"),
                ("⑤", "〔オ〕 段落の最後", "×", "時がちがう", "メグがはげましたあと")],
   "But（でも）の前は<b>良いこと</b>、後ろは<b>困ったこと</b>。研究・ポスター（良い）→ 発表で固まる（困る）。"),
 R(4, "空所（B）",
   "空欄（B）に入る最も適した語（句）を選びなさい。" + CH("① good enough", "② fantastic", "③ not too bad", "④ tired"),
   "2位になったジュディに先生がかけた言葉。",
   link(4, [("You were ( B ).", "あなたは（B）でした", "You should be proud of yourself.", "自分をほこりに思っていい", "→", "問題の言葉", "すぐ後ろ")]),
   "②　fantastic", [("①", "good enough　まあまあ良かった", "×", "意味が合わない", "ほめ方が弱い"),
                    ("②", "fantastic　すばらしかった", "○", "○", "ほこりに思っていい → 強くほめる"),
                    ("③", "not too bad　悪くはなかった", "×", "意味が合わない", "ほめ方が弱い"),
                    ("④", "tired　疲れていた", "×", "意味が合わない", "")],
   "good enough（十分良い）・not too bad（悪くない）はプラスだが弱い。「ほこりに思っていい」と合うのは fantastic。"),
 R(5, "省略された一語",
   "下線部(C)の文末には省略されている一語がある。最も適切なものを選びなさい。" + CH("① afraid", "② mean", "③ never", "④ proud"),
   "it means trying, even when you are ＿＿. の ＿＿。",
   chunks([("confidence doesn't mean never being", "決してこわがらないことではない", 1), ("afraid", "", 4)]) + '<br>' +
   chunks([("it means trying, even when you are", "こわいときでも挑戦すること", 2), ("( afraid )", "省略", 4)]),
   "①　afraid", [("①", "afraid", "○", "○", "前半の being afraid のくり返し"),
                  ("②", "mean", "×", "形が合わない", "you are mean は「いじわる」"),
                  ("③", "never", "×", "形が合わない", "you are never で終われない"),
                  ("④", "proud", "×", "意味が合わない", "「ほこらしいときでも挑戦」はおかしい")],
   bub_="英語では、前に出た言葉のくり返しを省略することが多い。前半の <b>afraid</b> が後ろで省略されている。"),
 R(6, "コンテストのあとにしたこと",
   "Judy はコンテストのあと、何をしましたか。" + CH("① She became a teacher.", "② She helped younger students with science.", "③ She moved to another school.", "④ She stopped studying science."),
   "From that day on（その日から）のあと。",
   link(6, [("She helped younger students with science.", "年下の生徒の科学を手伝った", "helped younger students with their science projects", "年下の生徒の科学の研究を手伝った", "＝", "選択肢の言葉", "本文の言葉")]),
   "②", [("①", "先生になった", "×", "ない", "夢は科学者"),
          ("②", "年下の生徒の科学を手伝った", "○", "○", ""),
          ("③", "転校した", "×", "ない", ""),
          ("④", "科学の勉強をやめた", "×", "逆", "科学者の夢が現実に感じた")],
   "物語の最後の段落に「そのあとどうなったか」が書いてある。"),
 ])
