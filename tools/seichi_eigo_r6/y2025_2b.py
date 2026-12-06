# -*- coding: utf-8 -*-
# 2025年度 正智深谷 第2回 英語　大問E〜G（長文）
from sg import *

# ---------------- 大問E 熱帯雨林 ----------------
E_PASS = passage("本文（熱帯雨林）",
 para("第1段落：まだ知らないことが多い") +
 sl("Many kinds of plants and animals / live in the rainforests, / [[5:but we only know about a small number of them.]]", "多くの種類の植物や動物が / 熱帯雨林に住んでいる、 / でも私たちはそのうちの少しのことしか知らない。") +
 sl("We can learn more, / but we must hurry.", "もっと学ぶことはできる、 / でも急がなければならない。") +
 para("第2段落：薬") +
 sl("People who live in the rainforests / have always used plants / <u>to make medicines</u>.", "熱帯雨林に住む人々は / ずっと植物を使ってきた / 薬を作るために。") +
 sl("[[1:Today, all over the world,]] / [[1:people use medicines]] / [[1:that are made from rainforest plants.]]", "今日、世界中で、 / 人々は薬を使っている / 熱帯雨林の植物から作られた。") +
 sl("[[1:The medicine for malaria]] / [[1:comes from the tree of Peru.]]", "マラリアの薬は / ペルーの木から来ている。") +
 sl("From the leaves of the beautiful flower / in Madagascar, / scientists make a medicine / for a dangerous disease.", "美しい花の葉から / マダガスカルの、 / 科学者は薬を作る / 危険な病気のための。") +
 sl("[[1:Many new medicines are waiting]] / in the rainforests / [[1:and scientists are trying to find them.]]", "多くの新しい薬が待っている / 熱帯雨林で / そして科学者はそれらを見つけようとしている。") +
 sl("If we destroy the rainforests, / we will never find them.", "もし熱帯雨林をこわしたら、 / それらは決して見つからない。") +
 para("第3段落：食べもの") +
 sl("More than 3,000 kinds of fruits / grow in the rainforests / and many of them are good to eat.", "3,000種類以上の果物が / 熱帯雨林で育ち / その多くは食べるのに良い。") +
 sl("[[5:About 2,000 of them]] / [[5:are only eaten by the people of the rainforests,]] / but there are still many rainforest plants / that people eat all over the world, / for example coffee, tea, chocolate, and rice.", "そのうち約2,000種類は / 熱帯雨林の人々にしか食べられていない、 / でもそれでもたくさんの熱帯雨林の植物がある / 世界中で人々が食べる、 / たとえばコーヒー、茶、チョコレート、米だ。") +
 para("第4段落：トウモロコシ") +
 sl("<u>Corn</u> is one of the most eaten rainforest plants.", "トウモロコシは最もよく食べられる熱帯雨林の植物の1つだ。") +
 sl("In 1970, / a disease killed half the corn / in the United States, / so scientists began to look for / new kind of corn / in the rainforests.", "1970年、 / 病気がトウモロコシの半分を枯らした / アメリカで、 / それで科学者はさがし始めた / 新しい種類のトウモロコシを / 熱帯雨林で。") +
 sl("[[2:In 1987, / in the Mexican rainforest,]] / [[2:they found a new kind]] / [[2:which is stronger than others.]]", "1987年、 / メキシコの熱帯雨林で、 / 彼らは新しい種類を見つけた / ほかより強い。") +
 para("第5段落：バナナ") +
 sl("Bananas too / are in danger from disease.", "バナナも / 病気の危険にさらされている。") +
 sl("In the 1950s, / a disease killed bananas / in many countries.", "1950年代、 / 病気がバナナを枯らした / 多くの国で。") +
 sl("People then planted / a new kind of banana / from the forests of China.", "人々はそれから植えた / 新しい種類のバナナを / 中国の森からの。") +
 sl("But now / <u>[[3:a new disease is travelling across the world.]]</u>", "しかし今、 / 新しい病気が世界中に広まっている。") +
 sl("Again, / scientists have to look for / another kind of banana / in the rainforests.", "再び、 / 科学者はさがさなければならない / 別の種類のバナナを / 熱帯雨林で。") +
 para("第6段落：天気") +
 sl("[[5:The trees of the rainforest]] / [[5:are important for the earth's weather too;]] / water from their large leaves / goes up into the sky / and makes heavy clouds.", "熱帯雨林の木は / 地球の天気にとっても大切だ。 / その大きな葉からの水が / 空に上がり / 厚い雲を作る。") +
 sl("The clouds then give rain back / to the rainforests, / and some clouds move to other parts of the earth / and give rain there.", "雲はそれから雨を返す / 熱帯雨林に、 / そしていくつかの雲は地球のほかの場所に動き / そこに雨を降らせる。") +
 sl("The clouds also protect the earth / from the sun.", "雲はまた地球を守る / 太陽から。") +
 para("第7段落：急がなければ") +
 sl("Today, / the earth is slowly getting hotter, / and in some places / changes in the weather mean / that life is much more difficult / for millions of people.", "今日、 / 地球はゆっくり暑くなっていて、 / ある場所では / 天気の変化が意味している / 生活がずっと難しくなることを / 何百万人もの人にとって。") +
 sl("[[4:We need to learn more]] / [[4:about the earth's weather]] / [[4:while ( 4 ).]]", "もっと学ぶ必要がある / 地球の天気について / （4）の間に。") +
 note("〔注〕rainforest 熱帯雨林／medicine 薬／malaria マラリア（病気）／Peru ペルー／Madagascar マダガスカル／disease 病気／destroy こわす／corn トウモロコシ"))

E = Dai("E", "長文読解（説明文：熱帯雨林）",
 asklist([(1, "下線部(1) 薬についての説明", "Today, all over the world 〜"),
          (2, "下線部(2) トウモロコシについての説明", "In 1987, in the Mexican rainforest 〜"),
          (3, "下線部(3) の意味", "travel ＝ 広まる"),
          (4, "空所 while ( 4 )", "急がなければならない理由"),
          (5, "本文と合致するもの", "天気の段落")]) +
 words([("rainforest", "レインフォレスト", "熱帯雨林"), ("a small number of ～", "ナンバ", "少しの～"), ("hurry", "ハーリ", "急ぐ"),
        ("medicine", "メディスン", "薬"), ("be made from ～", "メイド フロム", "～から作られる"), ("disease", "ディズィーズ", "病気"),
        ("scientist", "サイエンティスト", "科学者"), ("destroy", "ディストロイ", "こわす"), ("corn", "コーン", "トウモロコシ"),
        ("look for ～", "ルック フォ", "～をさがす"), ("in danger", "デインジャ", "危険で"), ("plant", "プラント", "植える・植物"),
        ("travel", "トラヴェル", "旅する・広まる"), ("weather", "ウェザ", "天気"), ("protect A from B", "プロテクト", "B から A を守る"),
        ("get hotter", "ハタ", "より暑くなる"), ("million", "ミリョン", "100万"), ("while ～", "ワイル", "～する間に")]) + E_PASS,
 [
 R(1, "下線部(1)　薬について",
   "下線部(1)についての説明として本文の内容に合致するものを選びなさい。" + CH("① 世界中で熱帯雨林の植物から作られた薬が使われている。", "② マラリアの薬はマダガスカルに生えている植物から作られる。", "③ 熱帯雨林では危険な病気がまん延しやすい。", "④ 世界中の多くの科学者が、熱帯雨林で薬が開発されるのを待っている。"),
   "薬について、本文と合うもの。すぐ後ろの文を読む。",
   link(1, [("世界中で熱帯雨林の植物から作られた薬", "選択肢①", "all over the world, people use medicines that are made from rainforest plants", "世界中で熱帯雨林の植物から作られた薬を使う", "＝", "選択肢の言葉", "本文の言葉")]),
   "①", [("①", "世界中で熱帯雨林の植物の薬を使う", "○", "○", "all over the world … made from rainforest plants"),
          ("②", "マラリアの薬はマダガスカルの植物", "×", "一部", "マラリアはペルーの木。マダガスカルは別の病気"),
          ("③", "熱帯雨林では病気が広まりやすい", "×", "ない", ""),
          ("④", "科学者が薬の開発を待っている", "×", "逆", "待っているのは薬。科学者はさがしている")],
   "④は Many new medicines are waiting（<b>薬が</b>待っている）を読みかえた引っかけ。科学者は待たずに<b>さがしている</b>。"),
 R(2, "下線部(2)　トウモロコシについて",
   "下線部(2)についての説明として本文の内容に合致するものを選びなさい。" + CH("① アメリカ合衆国でおよそ半分の品種が開発された。", "② メキシコで発見された品種は他のものよりも病気に強かった。", "③ 原産地はメキシコで、1987年以降、急速に世界中に普及した。", "④ 科学者たちはより多くの収穫が見込める品種を探し続けなければならない。"),
   "トウモロコシ（corn）の段落と合うもの。",
   link(2, [("メキシコで発見された品種は他より強い", "選択肢②", "In 1987, in the Mexican rainforest, they found a new kind which is stronger than others.", "1987年、メキシコの熱帯雨林で、ほかより強い新しい種類を見つけた", "＝", "選択肢の言葉", "本文の言葉")]) +
   flow("1970年 アメリカで病気 → 半分が枯れる", "熱帯雨林で新しい種類をさがす", "1987年 メキシコで<b>強い種類</b>を発見"),
   "②", [("①", "アメリカで半分の品種が開発", "×", "一部", "half は「病気で半分が枯れた」"),
          ("②", "メキシコの品種は病気に強い", "○", "○", "stronger than others"),
          ("③", "原産地はメキシコ・世界中に普及", "×", "ない", ""),
          ("④", "収穫の多い品種を探し続ける", "×", "ない", "探し続けるのはバナナの話")],
   "half（半分）は「枯れた量」。開発された数ではない。"),
 R(3, "下線部(3)の意味",
   "下線部(3) a new disease is travelling across the world の意味として最も適切なものを選びなさい。" + CH("① 新しい病気は人々が旅行することで世界に広まっていく。", "② 新しい病気が世界中に広まっている。", "③ 新たな問題は、人々が世界中を旅行することだ。", "④ 色々なところに旅に出かけると、病気にかかりやすくなってしまう。"),
   "a new disease is travelling across the world を正しく訳したもの。",
   chunks([("a new disease", "新しい病気が", 1), ("is travelling", "広まっている", 4), ("across the world", "世界中に", 2)]),
   "②", [("①", "人々が旅行することで広まる", "×", "ない", "人の旅行の話はしていない"),
          ("②", "新しい病気が世界中に広まっている", "○", "○", "主語は disease"),
          ("③", "問題は人々の旅行", "×", "人", "travel しているのは病気"),
          ("④", "旅に出ると病気にかかりやすい", "×", "ない", "")],
   bub_="主語は <b>a new disease</b>（病気）。病気が travel する ＝ 病気が<b>広まる</b>。"),
 R(4, "空所(4)　〜の間に",
   "空欄(4)に入るものとして最も適切なものを選びなさい。" + CH("① scientists are trying to find new ways to get oil.", "② fruits are cheaper than meat.", "③ we still have the rainforests.", "④ rainforests are destroying the earth's environment."),
   "「（4）の間に、地球の天気についてもっと学ぶ必要がある」の（4）。",
   link(4, [("while ( 4 )", "（4）の間に", "We can learn more, but we must hurry. / If we destroy the rainforests, we will never find them.", "急がなければ・こわしたら見つからない", "→", "問題の言葉", "本文の言葉")]),
   "③", [("①", "科学者が石油を得る方法をさがす", "×", "ない", "石油の話はない"),
          ("②", "果物は肉より安い", "×", "ない", ""),
          ("③", "まだ熱帯雨林がある", "○", "全体", "なくなる前に学ぶ → 急ぐ"),
          ("④", "熱帯雨林が環境をこわしている", "×", "逆", "熱帯雨林は地球を守っている")],
   bub_="while ＝「〜の<b>間に</b>」。<b>熱帯雨林がまだある間に</b>学ぼう ＝ 第1段落の we must hurry とつながる。"),
 R(5, "本文と合致するもの",
   "本文の内容と合致するものを選びなさい。" + CH("① 熱帯雨林に住む多くの生物について、私たちは十分な知識をもっている。", "② 熱帯雨林の植物は、建築にも広く利用されている。", "③ 熱帯雨林で取れる食用の植物のほとんどが世界中で食べられている。", "④ 熱帯雨林は地球の気候に関して重要な役割を担っている。"),
   "本文と合うもの。",
   link(5, [("地球の気候に重要な役割", "選択肢④", "The trees of the rainforest are important for the earth's weather too", "熱帯雨林の木は地球の天気にとっても大切", "＝", "選択肢の言葉", "本文の言葉")]),
   "④", [("①", "十分な知識がある", "×", "逆", "only know about a small number"),
          ("②", "建築にも利用", "×", "ない", ""),
          ("③", "ほとんどが世界中で食べられる", "×", "逆", "約2,000種は熱帯雨林の人だけが食べる"),
          ("④", "気候に重要な役割", "○", "○", "important for the earth's weather")],
   "③は「3,000種のうち約2,000種は熱帯雨林の人<b>だけ</b>」→ ほとんどは世界では食べられていない。"),
 ])

# ---------------- 大問F オリンピックの歴史 ----------------
F_PASS = passage("本文（オリンピックの歴史の中の出来事）",
 para("第1段落：1988年ソウル、100m決勝") +
 sl("Eight athletes ran / in the final of the men's 100 meters / at the 1988 Seoul Olympics.", "8人の選手が走った / 男子100メートルの決勝で / 1988年ソウルオリンピックの。") +
 sl("But most of the 90,000 people / in the stadium that day / [[1:were only watching two men:]] / Canadian Ben Johnson / and American Carl Lewis.", "しかし9万人のほとんどは / その日競技場にいた / 2人だけを見ていた。 / カナダのベン・ジョンソンと / アメリカのカール・ルイスだ。") +
 sl("[[1:They were the most famous sprinters]] / [[1:in the world.]]", "彼らは最も有名な短距離選手だった / 世界で。") +
 sl("While the runners got ready, / people around the world / watched and waited. / ( 1 )", "選手が準備をする間、 / 世界中の人々が / 見守り、待った。 / （1）") +
 sl("[[1:When Ben Johnson finished first,]] / people all over Canada celebrated.", "ベン・ジョンソンが1位でゴールすると、 / カナダ中の人々が祝った。") +
 sl("But forty-eight hours later, / the IOC (International Olympic Committee) said / [[6:that there were steroids in Ben Johnson's blood,]] / and took away his medal.", "しかし48時間後、 / IOC（国際オリンピック委員会）は言った / ベン・ジョンソンの血液にステロイド（薬物）があったと、 / そして彼のメダルを取り上げた。") +
 para("第2段落：ずるをした人") +
 sl("Most Olympic athletes compete well, / but there have always been some people / who try to cheat.", "ほとんどのオリンピック選手は正々堂々と競う、 / しかしいつも何人かはいた / ずるをしようとする人が。") +
 sl("Perhaps the Olympics' funniest cheat / was an American, / <u>Fred Lorz</u>.", "たぶんオリンピックで一番おかしなずるは / アメリカ人の、 / フレッド・ローツだ。") +
 sl("[[2:He competed in the 1904 marathon]] / — [[2:he travelled 17 kilometers in a car!]]", "彼は1904年のマラソンに出た / — 彼は車で17キロ移動した！") +
 para("第3段落：アトランタの爆弾") +
 sl("But <u>[[3:cheating is not the only problem]]</u> / in the long history of the Olympics.", "しかし、ずるだけが問題なのではない / オリンピックの長い歴史の中で。") +
 sl("At the Atlanta Olympics in 1996, / an American man put a bomb / in a park / which was at the center of the Atlanta Games.", "1996年のアトランタオリンピックで、 / アメリカ人の男が爆弾をしかけた / 公園に / アトランタ大会の中心にあった。") +
 sl("There were very big crowds / in the park at the time.", "とても多くの人がいた / そのとき公園には。") +
 sl("But luckily, / a man called Richard Jewell / [[6:found the bomb]] / and told people to run away.", "しかし幸い、 / リチャード・ジュエルという男性が / 爆弾を見つけ / 人々に逃げるよう言った。") +
 para("第4段落：戦争") +
 sl("[[4:In Ancient Greece, / all fighting and wars stopped / for the Olympics,]] / but <u>this</u> has not happened / in modern times.", "古代ギリシャでは、 / すべての戦いと戦争が止まった / オリンピックのために、 / しかしこのことは起きていない / 現代では。") +
 sl("In 1916, 1940, and 1944, / there were no Olympic Games / because of the First and Second World Wars.", "1916年、1940年、1944年には、 / オリンピックがなかった / 第一次・第二次世界大戦のために。") +
 para("第5段落：1936年ベルリンとジェシー・オーエンス") +
 sl("One of the greatest Olympic stories / comes from <u>the 1936 Olympic Games</u> / opened by Adolf Hitler / in Berlin.", "オリンピックの最もすばらしい話の1つは / 1936年のオリンピックから来ている / アドルフ・ヒトラーが開いた / ベルリンで。") +
 sl("Hitler thought / that white Germans were the world's best people, / and the world's best athletes, / and he thought / that other people were no good.", "ヒトラーは考えた / 白人のドイツ人が世界で一番すぐれた人々で、 / 世界で一番すぐれた選手だと、 / そして考えた / ほかの人々はだめだと。") +
 sl("At the Berlin Olympics, / Hitler wanted white Germans / to win many of the events.", "ベルリンオリンピックで、 / ヒトラーは白人のドイツ人に望んだ / 多くの種目で勝つことを。") +
 sl("He wanted the world to think / that his ideas were right.", "彼は世界に思ってほしかった / 自分の考えが正しいと。") +
 sl("But the star of that Games / was [[5:a black American sprinter and long jumper]] / called Jesse Owens.", "しかしその大会のスターは / アメリカの黒人の短距離・走り幅とびの選手だった / ジェシー・オーエンスという。") +
 sl("[[5:Jesse Owens won four gold medals in Berlin,]] / and many people / who watched his races and jumps / [[6:knew that Hitler's racist ideas were wrong.]]", "ジェシー・オーエンスはベルリンで4つの金メダルを取った、 / そして多くの人は / 彼の走りと跳躍を見た / ヒトラーの人種差別の考えはまちがっているとわかった。") +
 sl("People have not forgotten Jesse Owens: / today, / near the old Olympic stadium in Berlin, / you can walk down Jesse Owens Street.", "人々はジェシー・オーエンスを忘れていない。 / 今日、 / ベルリンの古いオリンピック競技場の近くで、 / ジェシー・オーエンス通りを歩くことができる。") +
 note("〔注〕athlete 選手／final 決勝／sprinter 短距離選手／celebrate 祝う／steroid ステロイド（禁止された薬）／cheat ずるをする・ずるをした人／bomb 爆弾／crowd 人ごみ／Ancient Greece 古代ギリシャ／racist 人種差別の"))

F = Dai("F", "長文読解（説明文：オリンピックの歴史）",
 asklist([(1, "空所( 1 ) 世界中が待っていたこと", "有名な2人・次の文「1位でゴール」"),
          (2, "下線部(2) フレッド・ローツ", "すぐ後ろの — のあと"),
          (3, "下線部(3) の意味", "not the only 〜"),
          (4, "下線部(4) this が指すもの", "直前の内容"),
          (5, "下線部(5) 1936年ベルリン大会", "Jesse Owens"),
          (6, "本文と合致するもの", "各選択肢の人名で本文をさがす")]) +
 words([("athlete", "アスリート", "選手"), ("final", "ファイナル", "決勝"), ("stadium", "ステイディアム", "競技場"),
        ("sprinter", "スプリンタ", "短距離選手"), ("get ready", "ゲット レディ", "準備する"), ("celebrate", "セレブレイト", "祝う"),
        ("take away ～", "テイク アウェイ", "～を取り上げる"), ("compete", "コンピート", "競う"), ("cheat", "チート", "ずるをする"),
        ("bomb", "バム", "爆弾"), ("crowd", "クラウド", "人ごみ"), ("luckily", "ラキリ", "幸いにも"),
        ("run away", "ラン アウェイ", "逃げる"), ("modern times", "マダン", "現代"), ("event", "イヴェント", "種目"),
        ("racist", "レイスィスト", "人種差別の"), ("forget", "フォゲット", "忘れる")]) + F_PASS,
 [
 R(1, "空所(1)　世界が待っていたこと",
   "空欄(1)に入るものとして最も適切なものを選びなさい。" + CH("① Who was the best?", "② Who were they?", "③ How did they practice?", "④ What were they waiting for?"),
   "世界中の人が見守り、待っていたあとの（1）。",
   link(1, [("( 1 )", "人々の気持ち", "were only watching two men … the most famous sprinters", "有名な2人だけを見ていた", "→", "（　）", "前の文"),
            ("( 1 )", "その答え", "When Ben Johnson finished first", "ベン・ジョンソンが1位でゴール", "→", "（　）", "次の文")]),
   "①　Who was the best?", [("①", "だれが一番速いのか？", "○", "○", "次の文で「1位」が答えになる"),
                              ("②", "彼らはだれなのか？", "×", "話に合わない", "有名な2人なのでみんな知っている"),
                              ("③", "どう練習したのか？", "×", "話に合わない", ""),
                              ("④", "何を待っていたのか？", "×", "話に合わない", "待っていたのはレースの結果")],
   bub_="有名な2人のどちらが勝つ？ → 次の文で<b>答え（ベン・ジョンソンが1位）</b>が出る。"),
 R(2, "下線部(2)　フレッド・ローツ",
   "下線部(2) Fred Lorz についての説明として本文の内容に合致するものを選びなさい。" + CH("① ステロイドを使用してマラソンのレースに参加した。", "② ソウル・オリンピックに参加し、マラソンのレースに参加した。", "③ マラソンのレース中に車に乗って移動した。", "④ マラソンのレースの前に他の選手にお金を送った。"),
   "フレッド・ローツがした「ずる」。すぐ後ろの文。",
   link(2, [("マラソン中に車で移動", "選択肢③", "He competed in the 1904 marathon — he travelled 17 kilometers in a car!", "1904年のマラソンに出て、車で17キロ移動した", "＝", "選択肢の言葉", "本文の言葉")]),
   "③", [("①", "ステロイドを使った", "×", "人", "ステロイドはベン・ジョンソン"),
          ("②", "ソウル・オリンピックのマラソン", "×", "時", "1904年の大会"),
          ("③", "レース中に車で移動", "○", "○", "travelled 17 kilometers in a car"),
          ("④", "選手にお金を送った", "×", "ない", "")],
   "①は別の人（ベン・ジョンソン）の話。<b>だれの話か</b>を確かめる。"),
 R(3, "下線部(3)の意味",
   "下線部(3) cheating is not the only problem の意味として最も適切なものを選びなさい。" + CH("① 不正行為だけが問題なのではない。", "② 不正行為はまったく問題ではない。", "③ 不正行為は唯一問題ないことだ。", "④ 不正行為をすることだけが難しいのではない。"),
   "not the only 〜 の意味。",
   chunks([("cheating", "不正行為は", 1), ("is not", "〜ではない", 4), ("the only problem", "ただ1つの問題", 2)]) +
   flow("ずる（第2段落）", "<b>ずるだけが問題ではない</b>", "ほかの問題：爆弾（第3段落）・戦争（第4段落）"),
   "①", [("①", "不正行為だけが問題なのではない", "○", "○", "not the only ＝ 〜だけではない"),
          ("②", "まったく問題ではない", "×", "意味が合わない", "not at all のような意味になる"),
          ("③", "唯一問題ないこと", "×", "意味が合わない", ""),
          ("④", "することだけが難しいのではない", "×", "意味が合わない", "problem ≠ 難しい")],
   bub_="not the only 〜 ＝「〜<b>だけ</b>ではない」。このあと「ほかの問題」（爆弾）の話が続く。"),
 R(4, "this が指すもの",
   "下線部(4) this の指示する内容として最も適切なものを選びなさい。" + CH("① オリンピックで不正行為が行われること。", "② オリンピックの会場でテロが起こること。", "③ オリンピックに世界中の選手が参加すること。", "④ オリンピックの期間中、戦いが停止されること。"),
   "this（このこと）＝ 同じ文の前半。",
   link(4, [("this", "このこと", "all fighting and wars stopped for the Olympics", "オリンピックのためにすべての戦いと戦争が止まった", "＝", "問題の言葉", "直前の内容")]) +
   flow("古代ギリシャ：戦争が止まった", "but <b>this</b> は現代では起きていない", "1916・1940・1944年は戦争で中止"),
   "④", [("①", "不正行為", "×", "話に合わない", "前の段落の話"),
          ("②", "テロが起こる", "×", "話に合わない", "前の段落の話"),
          ("③", "世界中の選手が参加", "×", "ない", ""),
          ("④", "期間中、戦いが止まる", "○", "○", "all fighting and wars stopped")],
   "次の文（戦争でオリンピックがなかった）とも合う。<b>this はすぐ前</b>を指す。"),
 R(5, "下線部(5)　1936年ベルリン大会",
   "下線部(5) the 1936 Olympic Games についての説明として、本文の内容に合致するものを選びなさい。" + CH("① Adolf Hitler が選手として参加した。", "② 多くのドイツ人が参加し大活躍した。", "③ 人種差別のため、多くの選手が参加を拒否された。", "④ アメリカの陸上選手が4つの競技で金メダルを獲得した。"),
   "ベルリン大会について本文と合うもの。",
   link(5, [("アメリカの陸上選手が4つの金メダル", "選択肢④", "a black American sprinter and long jumper … won four gold medals in Berlin", "アメリカの短距離・幅とび選手が4つの金メダル", "＝", "選択肢の言葉", "本文の言葉")]),
   "④", [("①", "ヒトラーが選手として参加", "×", "ない", "ヒトラーは大会を開いた人"),
          ("②", "ドイツ人が大活躍", "×", "逆", "勝ってほしいと思っただけ。スターはオーエンス"),
          ("③", "人種差別で参加を拒否", "×", "ない", ""),
          ("④", "アメリカの選手が4つの金", "○", "○", "won four gold medals")],
   "②は「ヒトラーが<b>望んだ</b>こと」（wanted）。実際に起きたことではない。"),
 R(6, "本文と合致するもの",
   "本文の内容と合致するものを選びなさい。" + CH("① 1988年のソウル・オリンピックでは、9万人の観客が見守る中、2人の短距離走選手のみが決勝のレースを走った。", "② Ben Johnson がオリンピックのレースで優勝したとき、結果に疑問を持ったカナダの人々は彼に血液検査を要求した。", "③ Richard Jewell はテロリストの犯行を阻止するために会場に潜入していた警察官だった。", "④ ベルリン・オリンピックの結果は、Adolf Hitler の人種差別的な考えを否定するものだった。"),
   "本文と合うもの。人名で本文の場所をさがす。",
   link(6, [("ヒトラーの考えを否定", "選択肢④", "many people … knew that Hitler's racist ideas were wrong", "多くの人がヒトラーの人種差別の考えはまちがいだとわかった", "＝", "選択肢の言葉", "本文の言葉")]),
   "④", [("①", "2人だけが決勝を走った", "×", "一部", "走ったのは8人。2人だけを<b>見ていた</b>"),
          ("②", "カナダの人が血液検査を要求", "×", "人", "カナダの人は祝った。調べたのは IOC"),
          ("③", "ジュエルは潜入した警察官", "×", "ない", "爆弾を見つけた男性としか書いていない"),
          ("④", "ヒトラーの考えを否定", "○", "○", "racist ideas were wrong")],
   "①は Eight athletes ran（8人が走った）と、only watching two men（2人だけを見ていた）をまぜた引っかけ。"),
 ])

# ---------------- 大問G ソニーとナン ----------------
G_PASS = passage("本文（ソニーとナン）",
 para("場面1：ソニーの新しい計画") +
 sl("Sonny had a new plan, / but he did not know / if his wife Nan would agree to it.", "ソニーには新しい計画があった、 / でも彼はわからなかった / 妻のナンがそれに賛成するかどうか。") +
 sl("He was building a house / for themselves.", "彼は家を建てていた / 自分たちのために。") +
 sl("And one day / Sonny decided / that his ex-wife Tanya and her children / should have it.", "そしてある日、 / ソニーは決めた / 前の妻のタニヤとその子どもたちが / それを持つべきだと。") +
 sl("“Nan,” Sonny said to her quietly, / “<u>I am going to give our new house / to Tanya and the children.</u>”", "「ナン」とソニーは静かに言った、 / 「ぼくたちの新しい家をあげるつもりだ / タニヤと子どもたちに。」") +
 sl("“What!” shouted Nan. / “Why?”", "「何ですって！」とナンはさけんだ。 / 「どうして？」") +
 sl("“[[1:It is good for the children,]]” said Sonny, / “[[1:it would be good for the children.]]", "「子どもたちのためになるんだ」とソニーは言った、 / 「子どもたちのためになる。") +
 sl("I don't want our children / to live and die like dogs / on the streets.", "子どもたちにさせたくない / 犬のように生きて死ぬことを / 路上で。") +
 sl("[[1:I want them to have a place to live, Nan.]] / I want them to study / and have a better life.”", "住む場所を持ってほしいんだ、ナン。 / 勉強して / より良い生活をしてほしい。」") +
 sl("“But what about us? / Where are we going to live?”", "「でも私たちはどうなるの？ / どこに住むの？」") +
 sl("“We will build another one,” / Sonny said.", "「もう1軒建てよう」と / ソニーは言った。") +
 sl("“You are asking me a hard thing, Sonny,” / Nan said quietly.", "「むずかしいことを頼むのね、ソニー」と / ナンは静かに言った。") +
 sl("Sonny was a good man, / and Nan trusted him.", "ソニーは良い人で、 / ナンは彼を信じていた。") +
 sl("But <u>she could not understand / why he still cared about his ex-wife Tanya.</u>", "しかし彼女は理解できなかった / なぜ彼がまだ前の妻タニヤを気にかけるのか。") +
 sl("[[2:Tanya ruined his life]] / — [[2:she went with other men,]] / [[2:and she kicked him out on the street.]] / [[2:And then she sold all his things.]]", "タニヤは彼の人生をめちゃくちゃにした / — ほかの男たちと出ていき、 / 彼を路上に追い出した。 / そして彼の物を全部売った。") +
 para("場面2：ナンの思い出（初めて会った日）") +
 sl("Nan remembered the day / when she first met Sonny.", "ナンはその日を思い出した / 初めてソニーに会った日を。") +
 sl("He was just a street man. / He was so dirty then. / [[4:There was hunger in his face.]]", "彼はただの路上生活者だった。 / そのときとても汚れていた。 / 顔に空腹が表れていた。") +
 sl("She watched him from her shop / for a while, / then called out to him.", "彼女は店から彼を見ていた / しばらく、 / それから彼に声をかけた。") +
 sl("“Old man, come here. / You hungry?”", "「おじさん、こっちにおいで。 / おなかすいてる？」") +
 sl("“[[3:Yes, Ma'am.]]”", "「はい、奥さま。」") +
 sl("<u>What kind of a street man was this</u>, / she thought.", "これはどういう路上生活者なんだろう、 / と彼女は思った。") +
 sl("[[3:Nobody ever called her Ma'am.]]", "だれも彼女を奥さまと呼んだことはなかった。") +
 sl("That wasn't a word people said / to women who sold fruit / on street corners.", "それは人々が言う言葉ではなかった / 果物を売る女性に / 街角で。") +
 sl("They usually called out “old girl”, / or something worse.", "ふつうは「おばさん」と呼んだ、 / あるいはもっとひどい言い方で。") +
 sl("[[3:It felt good to be called Ma'am.]]", "奥さまと呼ばれるのは気分がよかった。") +
 sl("She gave some of her fruit to him.", "彼女は果物をいくつか彼にあげた。") +
 sl("“Thank you, Miss,” he said. / “I'm very grateful.”", "「ありがとう、お嬢さん」と彼は言った。 / 「とても感謝しています。」") +
 para("場面3：その後") +
 sl("He came by every day after that, / and every day / she gave him some fruit.", "そのあと彼は毎日立ち寄り、 / 毎日 / 彼女は果物をあげた。") +
 sl("Then one day / she took him to the church / on Harbor Street.", "それからある日 / 彼女は彼を教会に連れていった / ハーバー通りの。") +
 sl("They helped street people. / They agreed to help him / and took him in.", "そこは路上生活者を助けていた。 / 彼を助けることを引き受け / 受け入れてくれた。") +
 para("場面4：2か月後") +
 sl("Two months later / a clean, tidy man / in a light brown suit / stopped by her stall / and said, / “How are you, Madam?”", "2か月後、 / 清潔できちんとした男性が / 明るい茶色のスーツを着た / 彼女の店に立ち寄り / 言った、 / 「お元気ですか、奥さま？」") +
 sl("He gave a big smile. / “Here's something for you,” he said, / and held out two 1,000-dollar bills.", "彼はにっこり笑った。 / 「これをあなたに」と言って、 / 1,000ドル札を2枚差し出した。") +
 sl("“Thank you. ( A )” Nan said, / “but why are you giving me so much money? ( B )”", "「ありがとう。（A）」とナンは言った、 / 「でもどうしてこんなにたくさんのお金をくれるの？（B）」") +
 sl("“You helped me when I needed,” he said quietly. / “You brought me back to life.”", "「困っていたときに助けてくれました」と彼は静かに言った。 / 「あなたが私を生き返らせてくれたんです。」") +
 sl("Nan stared at him. / She still didn't understand.", "ナンは彼をじっと見た。 / まだわからなかった。") +
 sl("“[[5:I was that old guy on the streets,]]” he explained. / “And you gave me food every day.”", "「私はあの路上のおじさんです」と彼は説明した。 / 「そしてあなたは毎日食べ物をくれた。」") +
 sl("“[[5:What!]] ( C )” said Nan.", "「何ですって！（C）」とナンは言った。") +
 sl("“[[5:Yes, thanks to you.]] / I now have a job / with the town council. / I drive the garbage truck.”", "「はい、あなたのおかげで。 / 今は仕事があります / 町役場の。 / ごみ収集車を運転しています。」") +
 sl("Nan smiled happily. / She went on smiling / for the next year and a half. / She felt young again, / and full of hope.", "ナンはうれしそうにほほえんだ。 / ほほえみ続けた / それから1年半。 / また若くなったように感じ、 / 希望でいっぱいだった。") +
 para("場面5：ナンの答え") +
 sl("She and Sonny started living together, / and now they were planning / to get married / and have a home of their own.", "彼女とソニーは一緒に住み始め、 / そして今、計画していた / 結婚して / 自分たちの家を持つことを。") +
 sl("And now / he is planning to give the house / to his ex-wife.", "そして今 / 彼はその家をあげようとしている / 前の妻に。") +
 sl("[[6:She decided to give it up, / because she trusted him.]]", "彼女はあきらめることにした、 / 彼を信じていたから。") +
 sl("“Okay, go on,” she said to Sonny, / “[[6:and we will work together / to build our own again.]] ( D )”", "「わかった、そうして」と彼女はソニーに言った、 / 「そして一緒に働きましょう / また自分たちの家を建てるために。（D）」") +
 sl("Sonny put his long arms / around Nan's body.", "ソニーは長い腕を回した / ナンの体に。") +
 sl("He understood ( 4 )", "彼はわかった（4）") +
 sl("He put his mouth close to her ear / and said: / “Thank you.”", "彼は口を彼女の耳に近づけ / 言った。 / 「ありがとう。」") +
 note("〔注〕ex-wife 前の妻／ruin めちゃくちゃにする／kick 〜 out 追い出す／Ma'am・Madam 奥さま（ていねいな呼び方）／grateful 感謝している／stall 売店／bill お札／council 議会・役場／garbage ごみ"))

G = Dai("G", "長文読解（物語：ソニーとナン）",
 asklist([(1, "下線部(1) 家をあげる理由", "すぐ後ろのソニーの言葉"),
          (2, "下線部(2) ナンが理解できなかった理由", "すぐ後ろのタニヤがしたこと"),
          (3, "下線部(3) ナンがそう思った理由", "Ma'am（奥さま）"),
          (4, "初めて会った日のこと", "場面2だけを見る"),
          (5, "「元気になってうれしい」が入る位置", "あのおじさんだと知ったとき"),
          (6, "空所( 4 ) ソニーがわかったこと", "she trusted him")]) +
 words([("agree to ～", "アグリー", "～に賛成する"), ("ex-wife", "エクスワイフ", "前の妻"), ("quietly", "クワイエトリ", "静かに"),
        ("shout", "シャウト", "さけぶ"), ("trust", "トラスト", "信じる"), ("care about ～", "ケア アバウト", "～を気にかける"),
        ("ruin", "ルーイン", "めちゃくちゃにする"), ("hunger", "ハンガ", "空腹"), ("call out to ～", "コール アウト", "～に声をかける"),
        ("Ma'am", "マム", "奥さま"), ("grateful", "グレイトフル", "感謝している"), ("take ～ in", "テイク イン", "～を受け入れる"),
        ("tidy", "タイディ", "きちんとした"), ("stall", "ストール", "売店"), ("stare at ～", "ステア", "～をじっと見る"),
        ("thanks to ～", "サンクス トゥ", "～のおかげで"), ("get married", "マリド", "結婚する"), ("give ～ up", "ギヴ アップ", "～をあきらめる")]) + G_PASS,
 [
 R(1, "下線部(1)　家をあげる理由",
   "下線部(1)のように Sonny が述べた理由として最も適切なものを選びなさい。" + CH("① 子どもたちのためになるから。", "② 子どもたちが犬を飼いたがっているから。", "③ 不幸な犬に住む場所をあげたいから。", "④ もう一つ別の新しい家を建てるから。"),
   "「新しい家をタニヤと子どもたちにあげる」理由。ナンの Why? への答え。",
   link(1, [("理由", "Why? への答え", "It is good for the children … I want them to have a place to live", "子どもたちのためになる・住む場所を持ってほしい", "＝", "問題の言葉", "本文の言葉")]),
   "①", [("①", "子どもたちのためになる", "○", "○", "It is good for the children"),
          ("②", "子どもが犬を飼いたい", "×", "ない", "dogs は「犬のように」のたとえ"),
          ("③", "不幸な犬に住む場所を", "×", "ない", "住む場所をあげたいのは子どもたち"),
          ("④", "別の家を建てるから", "×", "話に合わない", "「どこに住むの？」への答えで、理由ではない")],
   "like dogs ＝「犬<b>のように</b>」。本物の犬の話ではない。"),
 R(2, "下線部(2)　理解できなかった理由",
   "下線部(2)のように Nan が考えた理由として最も適切なものを選びなさい。" + CH("① Sonny は良い人で、信用できるから。", "② Sonny は前妻からひどい仕打ちを受けていたから。", "③ Nan は自分の所持品をすべて売ってしまったから。", "④ Nan は違う人と結婚するつもりだったから。"),
   "「なぜまだタニヤを気にかけるのか理解できない」理由。すぐ後ろの文。",
   link(2, [("前妻からひどい仕打ち", "選択肢②", "Tanya ruined his life — she went with other men, she kicked him out … she sold all his things", "タニヤは彼の人生をめちゃくちゃにした（出ていく・追い出す・物を売る）", "＝", "選択肢の言葉", "本文の言葉")]),
   "②", [("①", "良い人で信用できる", "×", "話に合わない", "本文にはあるが「理解できない」理由ではない"),
          ("②", "前妻からひどい仕打ち", "○", "○", "Tanya ruined his life"),
          ("③", "ナンが所持品を売った", "×", "人", "売ったのはタニヤ"),
          ("④", "ナンは違う人と結婚するつもり", "×", "ない", "")],
   bub_="ひどいことをされた相手に、なぜまだ家をあげるの？ → だから<b>理解できない</b>。"),
 R(3, "下線部(3)　そう思った理由",
   "下線部(3)のように Nan が考えた理由として最も適切なものを選びなさい。" + CH("① Sonny がとても汚い身なりをしていたから。", "② Sonny 以外に彼女に話しかけてくれる人はいなかったから。", "③ Sonny が丁寧な言葉で話しかけてきたから。", "④ Sonny は道端でフルーツを売っていたから。"),
   "「これはどういう路上生活者なんだろう」と思った理由。",
   link(3, [("丁寧な言葉で話しかけた", "選択肢③", "Yes, Ma'am. / Nobody ever called her Ma'am.", "「はい、奥さま」／だれも奥さまと呼んだことがなかった", "＝", "選択肢の言葉", "本文の言葉")]),
   "③", [("①", "汚い身なり", "×", "話に合わない", "路上生活者ならふつう。おどろいた理由ではない"),
          ("②", "ほかに話しかける人はいない", "×", "ない", ""),
          ("③", "丁寧な言葉で話しかけた", "○", "○", "Ma'am（奥さま）と呼んだ"),
          ("④", "ソニーがフルーツを売っていた", "×", "人", "売っていたのはナン")],
   "Ma'am は女性へのていねいな呼び方。ふだんは「おばさん」などと呼ばれていたので、おどろいた。"),
 R(4, "初めて会った日のこと",
   "Sonny と Nan が出会った日について述べたものとして最も適切なものを選びなさい。" + CH("① Sonny はお腹を空かせているようだった。", "② Nan は Sonny に毎日フルーツをあげると約束した。", "③ Sonny は地域の教会に保護された。", "④ Sonny はライトブラウンのスーツを着ていた。"),
   "<b>出会った日</b>のことだけ。あとの日の話とまぜない。",
   link(4, [("お腹を空かせているようだった", "選択肢①", "There was hunger in his face. / You hungry?", "顔に空腹が表れていた／おなかすいてる？", "＝", "選択肢の言葉", "本文の言葉")]) +
   flow("<b>出会った日</b>：空腹・果物をあげた", "そのあと毎日：果物", "ある日：教会へ", "2か月後：茶色のスーツ"),
   "①", [("①", "お腹を空かせていた", "○", "○", "hunger in his face"),
          ("②", "毎日あげると約束", "×", "ない", "毎日あげたが、約束はしていない"),
          ("③", "教会に保護された", "×", "時", "one day（別の日）のこと"),
          ("④", "茶色のスーツ", "×", "時", "2か月後のこと")],
   "③④は本文にあるが<b>出会った日ではない</b>。時の順番を図で確かめる。"),
 R(5, "1文を入れる位置",
   "次の一文が入る位置として最も適切なものを選びなさい。<br>I am happy to see that you are alright now." + CH("① (A)", "② (B)", "③ (C)", "④ (D)"),
   "「あなたが<b>今は元気</b>なのを見てうれしい」が入る場所。",
   link(5, [("you are alright now", "今は元気", "I was that old guy on the streets … What! ( C ) … Yes, thanks to you.", "あの路上のおじさんだとわかった直後", "＝", "入れる文", "（C）の前後")]) +
   flow("(A)(B)：まだだれかわからない", "あのおじさんだと説明", "<b>(C) 今は元気でうれしい</b>", "Yes, thanks to you."),
   "③　(C)", [("①", "(A)", "×", "話に合わない", "まだだれかわかっていない"),
              ("②", "(B)", "×", "話に合わない", "このあと Nan stared … didn't understand"),
              ("③", "(C)", "○", "順", "わかった → 元気でよかった → あなたのおかげ"),
              ("④", "(D)", "×", "話に合わない", "家の話の場面")],
   bub_="次の Yes, <b>thanks to you</b>（はい、あなたのおかげで）は「元気になってよかった」への返事。"),
 R(6, "空所(4)　ソニーがわかったこと",
   "空欄( 4 )に入るものとして最も適切なものを選びなさい。" + CH("① that he was the best man in the world and she couldn't live with him.", "② that he should put off his plan and find a new place to live.", "③ that she wouldn't work with him and he should work alone.", "④ that she trusted him and she was strong enough to wait."),
   "ナンを抱きしめたソニーが「わかった」こと。",
   link(6, [("she trusted him", "彼を信じている", "She decided to give it up, because she trusted him.", "あきらめることにした、彼を信じていたから", "＝", "選択肢の言葉", "本文の言葉"),
            ("strong enough to wait", "待てる強さ", "we will work together to build our own again", "また一緒に建てよう（待つ）", "＝", "選択肢の言葉", "本文の言葉")]),
   "④", [("①", "一緒に暮らせない", "×", "逆", "一緒に働こうと言っている"),
          ("②", "計画を延期すべき", "×", "逆", "go on（そうして）と言った"),
          ("③", "一緒に働かない", "×", "逆", "work together"),
          ("④", "彼を信じ、待てる強さがある", "○", "○", "trusted him・build our own again")],
   "①②③はどれもナンの言葉と<b>反対</b>。最後の Thank you. とつながるのは④。"),
 ])
