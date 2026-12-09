# -*- coding: utf-8 -*-
# 2026年度 正智深谷 単願・第1回 英語　大問E〜G（長文）
from sg import *

# ---------------- 大問E グランドキャニオン ----------------
E_PASS = passage("本文（グランドキャニオン）",
 para("第1段落：グランドキャニオンとは") +
 sl("The (ア) [[1:Grand Canyon is the largest canyon]] / [[1:in the world]].", "グランドキャニオンは最も大きな峡谷だ / 世界で。") +
 sl("It is a huge hole / in the ground / that is [[1:over 300 kilometers long]].", "それは巨大な穴だ / 地面にある / 長さが300キロメートル以上ある。") +
 sl("It is over one and a half kilometers deep / as well.", "深さも1.5キロメートル以上ある / さらに。") +
 sl("It is in the United States, / in the state of Arizona.", "それはアメリカにある、 / アリゾナ州に。") +
 sl("Today / [[1:the Grand Canyon is a national park]].", "現在、 / グランドキャニオンは国立公園だ。") +
 sl("Many people like to visit it. / In fact, / [[1:around 5 million people visit it every year!]]", "多くの人がそこを訪れるのが好きだ。 / 実際、 / 毎年約500万人が訪れる！") +
 para("第2段落：グランドキャニオンでできること") +
 sl("There are (イ) many things to do / at the Grand Canyon.", "（イ）たくさんのすることがある / グランドキャニオンには。") +
 sl("Many people like / [[2:to look into the canyon from the south side]] / because the view is beautiful.", "多くの人が好きだ / 南側から峡谷をのぞきこむのが / 景色が美しいので。") +
 sl("[[2:Hiking near or into the canyon]] / is also popular.", "峡谷の近くや中のハイキングも / 人気だ。") +
 sl("People also enjoy [[2:riding horses]].", "人々は乗馬も楽しむ。") +
 sl("You can get on a small horse / and ride down / into the canyon.", "小さな馬に乗って / 下っていける / 峡谷の中へ。") +
 sl("There is a river / at the bottom of it.", "川がある / その底には。") +
 sl("It (ウ) [[3:takes two days]] / [[3:to ride]] all the way down to the river / and then back to the top of the canyon.", "2日（ウ）かかる / 川までずっと下りて / それから峡谷の上まで戻るのに。") +
 sl("[[2:Camping]] is also popular. / There are many camping places / near the canyon.", "キャンプも人気だ。 / キャンプ場がたくさんある / 峡谷の近くに。") +
 sl("Some people even [[2:ride a small boat]] / down the river / at the bottom of the canyon.", "小さなボートに乗る人さえいる / 川を下って / 峡谷の底の。") +
 para("第3段落：川が峡谷をつくった") +
 sl("In fact, / the river made the canyon.", "実は、 / 川が峡谷をつくった。") +
 sl("The Colorado River / cut through the rocks / and shaped the canyon.", "コロラド川が / 岩を削り / 峡谷の形をつくった。") +
 sl("This took millions of years. / Some of the rocks in the canyon / are very old.", "これには何百万年もかかった。 / 峡谷の岩のいくつかは / とても古い。") +
 sl("(エ) Scientists say / [[4:that one part of the canyon]] / [[4:is 2 billion years old]].", "（エ）科学者たちは言う / 峡谷の一部は / 20億年前のものだと。") +
 sl("That is one-third / of the age of the Earth!", "それは3分の1だ / 地球の年齢の！") +
 para("第4段落：峡谷の歴史") +
 sl("Before the Europeans came to America, / the canyon was home / to Native Americans.", "ヨーロッパ人がアメリカに来る前、 / 峡谷はすみかだった / アメリカ先住民の。") +
 sl("[[5:Native American people called the place]] / “(オ) Kaibab.”", "アメリカ先住民はその場所を呼んだ / 「（オ）カイバブ」と。") +
 sl("[[5:It means “Mountain Lying Down.”]]", "それは「横たわる山」という意味だ。") +
 sl("The Spanish first visited the canyon / in the 1500s.", "スペイン人が初めて峡谷を訪れた / 1500年代に。") +
 sl("In the 1900s / lovers of nature / made the canyon popular / for visitors.", "1900年代に / 自然を愛する人たちが / 峡谷を人気の場所にした / 観光客にとって。") +
 sl("Today, / the Grand Canyon is a protected park.", "現在、 / グランドキャニオンは保護された公園だ。") +
 note("〔注〕canyon 峡谷／bottom 底／billion 10億／Native Americans アメリカ先住民"))

E = Dai("E", "長文読解（説明文：グランドキャニオン）",
 asklist([(1, "(ア) グランドキャニオンに「当てはまらない」もの", "第1段落の数字（300km・500万人）"),
          (2, "(イ) できることに「当てはまらない」もの", "第2段落の「〜も人気」を全部"),
          (3, "(ウ) takes の意味", "It takes ＋ 時間 ＋ to 〜"),
          (4, "(エ) 科学者が言っていること", "say that のあと"),
          (5, "(オ) Kaibab の説明", "It means 〜")]) +
 words([("canyon", "キャニオン", "峡谷"), ("huge", "ヒュージ", "巨大な"), ("kilometer", "キロミタ", "キロメートル"), ("deep", "ディープ", "深い"),
        ("national park", "ナショナル パーク", "国立公園"), ("million", "ミリオン", "100万"), ("view", "ヴュー", "景色"), ("popular", "パピュラ", "人気がある"),
        ("bottom", "バタム", "底"), ("shape", "シェイプ", "形をつくる"), ("billion", "ビリオン", "10億"), ("one-third", "ワン サード", "3分の1"),
        ("mean", "ミーン", "意味する"), ("lie down", "ライ ダウン", "横たわる"), ("protected", "プロテクティド", "保護された")]) + E_PASS,
 [
 R(1, "グランドキャニオンに当てはまらないもの",
   "下線部(ア)の説明として<b>当てはまらない</b>ものを選びなさい。" + CH("① 世界で最も大きな峡谷である", "② 300kmを超える長さである", "③ 国立公園に指定されている", "④ 近年、観光客が減少している"),
   "「当てはまらない」＝本文と合わないもの。<b>問題文の「ない」に線を引く</b>。",
   link(1, [("観光客が減少", "選択肢④", "around 5 million people visit it every year", "毎年約500万人が訪れる", "⇔", "選択肢の言葉", "本文の言葉")]),
   "④", [("①", "世界で最も大きな峡谷", "○", "○", "the largest canyon in the world"),
          ("②", "300km以上の長さ", "○", "○", "over 300 kilometers long"),
          ("③", "国立公園", "○", "○", "a national park"),
          ("④", "観光客が減っている", "×", "ない", "「毎年500万人」。減っているとは書いていない")],
   "「当てはまるもの」を選んでしまうミスが多い。①②③は本文どおり → 残る④が答え。", pick="④"),
 R(2, "できることに当てはまらないもの",
   "下線部(イ)の説明として<b>当てはまらない</b>ものを選びなさい。" + CH("① 峡谷の南側からの景色を楽しむこと", "② 峡谷の周りや中をハイキングすること", "③ 峡谷を流れる川で魚釣りをすること", "④ 峡谷で馬に乗って楽しむこと"),
   "第2段落の「できること」にないもの。",
   flow("南側からのぞく", "ハイキング", "乗馬", "キャンプ", "ボートで川下り") + '<div class="small">本文に出てくる「できること」はこの5つ。<b>魚釣り（fishing）はない</b>。</div>',
   "③", [("①", "南側からの景色", "○", "○", "look into the canyon from the south side"),
          ("②", "ハイキング", "○", "○", "Hiking near or into the canyon"),
          ("③", "川で魚釣り", "×", "ない", "川でするのはボート。魚釣りは書いていない"),
          ("④", "乗馬", "○", "○", "riding horses")],
   "「川」が本文にあるので③を○にしやすい。川でするのは <b>ボート</b>。", pick="③"),
 R(3, "takes の意味",
   "下線部(ウ) takes の意味として最も適切なものを選びなさい。" + CH("① 手に取る", "② 必要とする", "③ 連れて行く", "④ 調べる"),
   "It takes two days to ride … の takes の意味。",
   chunks([("It", "", 0), ("takes", "かかる", 4), ("two days", "2日", 1), ("to ride …", "〜するのに", 2)]) +
   tbl(["take の使い方", "意味"], [["take a pen", "手に取る"], ["take him to the park", "連れて行く"], ["It takes ＋ <b>時間</b> ＋ to 〜", "{{（時間が）かかる＝必要とする}}"]]),
   "②", [("①", "手に取る", "×", "意味が合わない", "後ろが「2日（時間）」"),
          ("②", "必要とする", "○", "○", "2日かかる ＝ 2日を必要とする"),
          ("③", "連れて行く", "×", "意味が合わない", "後ろに人がいない"),
          ("④", "調べる", "×", "意味が合わない", "")],
   "take ＝「取る」だけで覚えていると①を選ぶ。<b>後ろが時間</b>なら「かかる」。"),
 R(4, "科学者が言っていること",
   "下線部(エ)の人々が言っていることとして最も適切なものを選びなさい。" + CH("① 峡谷は、比較的新しくできた場所もある", "② 峡谷は、数百年後に消えてしまう", "③ 峡谷は、3分の1が崩れてなくなった", "④ 峡谷は、一部20億年前にできた"),
   "Scientists say that 〜 の that のあと。",
   link(4, [("科学者が言っていること", "", "one part of the canyon is 2 billion years old", "峡谷の一部は20億年前のもの", "＝", "問題の言葉", "本文の言葉")]),
   "④", [("①", "新しくできた場所もある", "×", "逆", "とても古い（very old）"),
          ("②", "数百年後に消える", "×", "ない", ""),
          ("③", "3分の1が崩れた", "×", "一部", "3分の1は「地球の年齢の」3分の1"),
          ("④", "一部は20億年前にできた", "○", "○", "2 billion years old")],
   "one-third（3分の1）につられて③を選ばない。billion ＝ 10億 → 2 billion ＝ 20億。"),
 R(5, "Kaibab の説明",
   "下線部(オ)の説明として最も適切なものを選びなさい。" + CH("① ヨーロッパ人が名づけた峡谷の名前である", "② スペイン人が呼んだ峡谷の呼び名である", "③ 山の神が宿る場所という意味の言葉である", "④ 横たわっている山という意味を持っている"),
   "Kaibab のすぐ後ろの説明。",
   link(5, [("Kaibab", "カイバブ", "It means “Mountain Lying Down.”", "「横たわる山」という意味だ", "＝", "問題の言葉", "本文の言葉")]),
   "④", [("①", "ヨーロッパ人が名づけた", "×", "人", "呼んだのはアメリカ先住民"),
          ("②", "スペイン人が呼んだ", "×", "人", "スペイン人は「初めて訪れた」だけ"),
          ("③", "山の神が宿る場所", "×", "ない", ""),
          ("④", "横たわっている山という意味", "○", "○", "It means “Mountain Lying Down.”")],
   "すぐ後ろの文 The Spanish … につられて②にしない。"),
 ])

# ---------------- 大問F 自動運転スーツケース ----------------
F_PASS = passage("本文（自動運転スーツケース）",
 para("第1段落：新しい発明") +
 sl("Traveling with [[1:( ア ) suitcases]] / can be hard.", "（ア）スーツケースを持って旅行するのは / 大変なことがある。") +
 sl("Many people have to carry them / through airports, train stations, and city streets.", "多くの人がそれを運ばなければならない / 空港や駅や街の通りで。") +
 sl("Now, / a new invention / is making travel easier / — (イ) the self-driving suitcase.", "今、 / 新しい発明が / 旅行を楽にしている / ―（イ）自動運転スーツケースだ。") +
 sl("It has small electric motors and wheels, / and (ウ) it can move by itself, / [[2:so you don't have to pull it.]]", "それには小さな電動モーターと車輪があり、 / （ウ）自分で動ける / だから引っぱる必要がない。") +
 sl("Most of these suitcases / can follow their owner / [[3:by using cameras and sensors]].", "これらのスーツケースのほとんどは / 持ち主について行ける / カメラとセンサーを使って。") +
 sl("They can “see” you / and follow you / at a safe distance, / and some can even avoid people and objects / in their way.", "それらはあなたを「見て」 / ついて行ける / 安全な距離で、 / 人や物をよけられるものさえある / 進む道の。") +
 para("第2段落：使い方と便利な機能") +
 sl("To use a self-driving suitcase, / you usually connect it / to your smartphone.", "自動運転スーツケースを使うには、 / ふつうはつなぐ / スマートフォンに。") +
 sl("An app controls the suitcase, / so you can tell it / to follow you, stop, or go to a certain place.", "アプリがスーツケースを操作するので、 / 指示できる / ついて来る・止まる・決まった場所へ行く、と。") +
 sl("Many suitcases can travel / at a speed of about 6 kilometers per hour, / which is similar to walking speed.", "多くのスーツケースは移動できる / 時速約6キロで、 / それは歩く速さと同じくらいだ。") +
 sl("These suitcases also have / other smart features.", "これらのスーツケースは持っている / ほかの賢い機能も。") +
 sl("Some have GPS, / so you can find them / if they get lost.", "GPSがついているものもあり、 / 見つけることができる / なくなったときに。") +
 sl("Others have a lock / that opens with your fingerprint.", "かぎがついているものもある / 指紋で開く。") +
 sl("Some even have a USB port / to charge your phone.", "USB差しこみ口があるものさえある / 電話を充電するための。") +
 para("第3段落：問題点") +
 sl("However, / self-driving suitcases are still new, / and there are (エ) some problems.", "しかし、 / 自動運転スーツケースはまだ新しく、 / （エ）いくつかの問題がある。") +
 sl("[[4:They are often expensive]], / and the battery must be charged / before use.", "値段が高いことが多く、 / バッテリーを充電しなければならない / 使う前に。") +
 sl("In some airports, / (オ) they are not allowed on certain flights / [[5:because of battery rules]].", "一部の空港では、 / （オ）特定の便では許可されない / バッテリーの規則のために。") +
 sl("Also, / they may not work well / on rough or crowded roads.", "また、 / うまく動かないかもしれない / でこぼこ道や混んだ道では。") +
 para("第4段落：これから") +
 sl("Even with these problems, / many travelers are excited / about the idea.", "こうした問題があっても、 / 多くの旅行者がわくわくしている / このアイデアに。") +
 sl("[[1:Carrying heavy bags is tiring]], / and a suitcase that moves by itself / sounds like a great helper.", "重いかばんを運ぶのは疲れるし、 / 自分で動くスーツケースは / すばらしい助っ人に思える。") +
 sl("In the future, / we may see more self-driving suitcases / in airports and cities / around the world.", "将来、 / もっと多くの自動運転スーツケースを見るかもしれない / 空港や都市で / 世界中の。") +
 note("feature 機能／fingerprint 指紋／charge 充電する／rough でこぼこの／crowded 混んだ"))

F = Dai("F", "長文読解（説明文：自動運転スーツケース）",
 asklist([(1, "( ア ) どんなスーツケースだと大変？", "最後の段落 heavy bags"),
          (2, "(イ) いちばんの利点", "so you don't have to 〜"),
          (3, "(ウ) 自分で動ける（ついて行ける）理由", "by using 〜"),
          (4, "(エ) 問題点の具体例", "some problems のすぐ後ろ"),
          (5, "(オ) 許可されない理由", "because of 〜"),
          (6, "文章全体のタイトル", "段落ごとの内容")]) +
 words([("invention", "インヴェンション", "発明（品）"), ("self-driving", "セルフ ドライヴィング", "自動運転の"), ("electric", "イレクトリク", "電気の"),
        ("wheel", "ウィール", "車輪"), ("by itself", "バイ イットセルフ", "自分で・ひとりでに"), ("pull", "プル", "引っぱる"),
        ("owner", "オウナー", "持ち主"), ("sensor", "センサー", "センサー（感じとる装置）"), ("distance", "ディスタンス", "距離"),
        ("avoid", "アヴォイド", "よける"), ("connect", "コネクト", "つなぐ"), ("similar to ～", "スィミラ トゥ", "～と似ている"),
        ("expensive", "イクスペンスィヴ", "値段が高い"), ("allow", "アラウ", "許可する"), ("because of ～", "ビコーズ オヴ", "～のために（理由）"),
        ("tiring", "タイアリング", "疲れさせる")]) + F_PASS,
 [
 R(1, "空所(ア)　どんなスーツケース？",
   "空所(ア)に入る最も適切な語を選びなさい。" + CH("① light", "② heavy", "③ bright", "④ dark"),
   "「（ア）スーツケースを持って旅行するのは大変」の（ア）。",
   link(1, [("( ア ) suitcases … can be hard", "（ア）スーツケースは大変", "Carrying heavy bags is tiring", "重いかばんを運ぶのは疲れる（最後の段落）", "＝", "問題の言葉", "本文の言葉")]),
   "②　heavy", [("①", "light　軽い", "×", "逆", "軽いなら大変ではない"),
                 ("②", "heavy　重い", "○", "○", "heavy bags is tiring"),
                 ("③", "bright　明るい", "×", "ない", ""),
                 ("④", "dark　暗い", "×", "ない", "")],
   "空所の答えが、ずっと後ろの段落にあることもある。最後まで読んで heavy を見つける。"),
 R(2, "自動運転スーツケースの主な利点",
   "下線部(イ)の主な利点を選びなさい。" + CH("① 自動で荷物を詰めることができる", "② 引っ張らなくても動く", "③ 飛行機のチケットを予約できる", "④ 自動で軽くなる"),
   "このスーツケースのいちばん良いところ。",
   link(2, [("主な利点", "", "it can move by itself, so you don't have to pull it", "自分で動ける、だから引っぱらなくてよい", "＝", "問題の言葉", "本文の言葉")]),
   "②", [("①", "自動で荷物を詰める", "×", "ない", ""),
          ("②", "引っ張らなくても動く", "○", "○", "you don't have to pull it"),
          ("③", "チケットを予約できる", "×", "ない", ""),
          ("④", "自動で軽くなる", "×", "ない", "")],
   bub_="so（だから）のあとが「良いこと」。don't have to 〜 ＝ 〜しなくてよい。"),
 R(3, "自分で動ける理由",
   "下線部(ウ)のようにできる理由を選びなさい。" + CH("① GPSのみを使っているため", "② カメラとセンサーを使っているため", "③ 音声のみを使っているため", "④ スマートフォンのライトを使っているため"),
   "どうやって自分で動き、ついて行けるのか。",
   link(3, [("自分で動ける理由", "", "by using cameras and sensors", "カメラとセンサーを使って", "＝", "問題の言葉", "本文の言葉")]),
   "②", [("①", "GPSのみ", "×", "一部", "GPS は「なくしたとき見つける」機能"),
          ("②", "カメラとセンサー", "○", "○", "by using cameras and sensors"),
          ("③", "音声のみ", "×", "ない", ""),
          ("④", "スマホのライト", "×", "ない", "スマホは「つなぐ」もの")],
   "GPS も本文に出てくるが、目的がちがう（なくしたときに見つける）。"),
 R(4, "「いくつかの問題」の具体例",
   "下線部(エ)の具体例として書かれているものを選びなさい。" + CH("① 価格が高い", "② 重量がある", "③ 機内手荷物になる", "④ 防水でない"),
   "some problems のすぐ後ろに並ぶ問題点。",
   link(4, [("問題の具体例", "", "They are often expensive", "値段が高いことが多い", "＝", "問題の言葉", "本文の言葉")]) +
   '<div class="small">問題点：①値段が高い　②使う前に充電が必要　③バッテリーの規則で乗れない便がある　④でこぼこ道・混んだ道に弱い</div>',
   "①", [("①", "価格が高い", "○", "○", "expensive"),
          ("②", "重い", "×", "ない", "問題点に「重い」はない"),
          ("③", "機内手荷物になる", "×", "ない", ""),
          ("④", "防水でない", "×", "ない", "")],
   "heavy は第1・第4段落の「ふつうのかばん」の話。問題点ではない。"),
 R(5, "許可されない理由",
   "下線部(オ)の理由を選びなさい。" + CH("① 規定サイズを超えているから", "② バッテリーの規定があるから", "③ 形が定まっていないから", "④ 大きな音がでるから"),
   "特定の便で許可されない理由。",
   link(5, [("許可されない理由", "", "because of battery rules", "バッテリーの規則のために", "＝", "問題の言葉", "本文の言葉")]),
   "②", [("①", "サイズが大きすぎる", "×", "ない", ""),
          ("②", "バッテリーの規定", "○", "○", "because of battery rules"),
          ("③", "形が定まっていない", "×", "ない", ""),
          ("④", "大きな音", "×", "ない", "")],
   bub_="because of 〜 ＝「〜のために」。すぐ後ろが理由。"),
 R(6, "本文のタイトル",
   "本文のタイトルとして最も適切なものを選びなさい。" + CH("① A Useful Invention for New Travel", "② Airplane Safety Rules", "③ How to Use a Smartphone", "④ A Campaign to Make Luggage Lighter"),
   "文章<b>全体</b>に合うタイトル。",
   tbl(["段落", "内容"], [["1", "新しい発明 ＝ 自動運転スーツケース"], ["2", "使い方・便利な機能"], ["3", "問題点"], ["4", "旅行者の期待・これから"]]),
   "①", [("①", "新しい旅行のための便利な発明", "○", "全体", "全部の段落に合う"),
          ("②", "飛行機の安全の規則", "×", "一部", "第3段落の一部だけ"),
          ("③", "スマートフォンの使い方", "×", "一部", "第2段落の一部だけ"),
          ("④", "荷物を軽くする運動", "×", "ない", "")],
   "一部に出てきた言葉（飛行機・スマホ）でタイトルを選ばない。"),
 ])

# ---------------- 大問G トムと有名な松葉づえ ----------------
G_PASS = passage("本文（トムと有名な松葉づえ）",
 para("場面1：試合中に足を骨折") +
 sl("It is a winter afternoon / in Los Angeles.", "冬の午後だ / ロサンゼルスの。") +
 sl("Tom is playing / in a football game.", "トムは出ている / フットボールの試合に。") +
 sl("He likes football, / but … / Suddenly, / somebody pushes Tom.", "彼はフットボールが好きだ、 / でも… / 突然、 / だれかがトムを押す。") +
 sl("He falls / and breaks his leg!", "彼は倒れて / 足を骨折する！") +
 sl("“Aaaagh!” Tom shouts. / “My leg!”", "「うわあ！」とトムは叫ぶ。 / 「足が！」") +
 sl("The game stops. / Two men come / and take Tom away.", "試合が止まる。 / 2人の男性が来て / トムを運んで行く。") +
 sl("“It's not your lucky day, Tom,” / one man says.", "「今日はついてないな、トム」 / と1人が言う。") +
 para("場面2：映画館へ行く") +
 sl("A week later, / Tom is reading / a Los Angeles newspaper.", "1週間後、 / トムは読んでいる / ロサンゼルスの新聞を。") +
 sl("“Laurel Rowe's new movie / opens this evening,” / he thinks.", "「ローレル・ロウの新しい映画が / 今夜公開される」 / と彼は思う。") +
 sl("“She's beautiful. / She's my favorite movie star. / Maybe I can get her autograph.", "「彼女は美しい。 / いちばん好きな映画スターだ。 / サインがもらえるかもしれない。") +
 sl("But my leg—” / He looks at his leg.", "でも、足が―」 / 彼は自分の足を見る。") +
 sl("“I'm going!” he thinks. / “Why not? / I can get [[1:( ア )]] / to the movie theater.”", "「行くぞ！」と彼は思う。 / 「いいじゃないか。 / （ア）で行ける / 映画館まで。」") +
 sl("That evening, / Tom goes to Mann's movie theater.", "その晩、 / トムはマンズ映画館へ行く。") +
 sl("There is a crowd of fans / in the street.", "ファンの人だかりがある / 通りに。") +
 sl("[[2:They are waiting for the famous movie stars.]]", "彼らは有名な映画スターを待っている。") +
 sl("[[1:Tom's taxi stops]] / at the movie theater.", "トムのタクシーが止まる / 映画館の前に。") +
 sl("(イ) “Is this man famous?” / the crowd asks.", "（イ）「この男の人は有名人？」 / と人だかりがたずねる。") +
 sl("“You're not famous!” / the fans shout.", "「有名人じゃない！」 / とファンが叫ぶ。") +
 para("場面3：映画スターが転ぶ") +
 sl("Now a long car arrives / at the movie theater.", "そこへ長い車が着く / 映画館に。") +
 sl("It stops, / and a door opens.", "それが止まり、 / ドアが開く。") +
 sl("“It's them!” somebody shouts. / “It's Hugo White and Laurel Rowe!” / the fans shout.", "「あの人たちだ！」とだれかが叫ぶ。 / 「ヒューゴ・ホワイトとローレル・ロウだ！」 / とファンが叫ぶ。") +
 sl("Reporters run / and take photos.", "記者たちが走ってきて / 写真をとる。") +
 sl("The crowd moves, / and people push Tom.", "人だかりが動き、 / 人々がトムを押す。") +
 sl("“Stop! You're pushing me!” / Tom shouts / at the people behind him.", "「やめて！押さないで！」 / とトムは叫ぶ / 後ろの人たちに。") +
 sl("“I can't—” / But the people in the crowd / don't hear him.", "「僕は…」 / でも人だかりの人々には / 彼の声が聞こえない。") +
 sl("They are talking / about their favorite movie star.", "彼らは話している / 大好きな映画スターのことを。") +
 sl("The famous Laurel Rowe! / “She's very beautiful,” they say.", "有名なローレル・ロウ！ / 「とてもきれい」と彼らは言う。") +
 sl("“Hi, Laurel! We love you! / Can we have an autograph?”", "「ローレル！大好き！ / サインをもらえますか？」") +
 sl("“Stop! You're pushing me!” / Tom shouts again, / but the people in the crowd / don't hear him.", "「やめて！押さないで！」 / とトムはまた叫ぶ / が、人だかりの人々には / 聞こえない。") +
 sl("Tom falls. / [[4:Laurel Rowe's foot hits Tom's crutch]] / —and suddenly / [[4:she is falling, too!]]", "トムは倒れる。 / ローレル・ロウの足がトムの松葉づえに当たる / ―そして突然、 / 彼女も倒れる！") +
 sl("“Aaaagh!” she shouts. / “Oh, no!” Tom says.", "「きゃあ！」と彼女は叫ぶ。 / 「ああ、しまった！」とトムは言う。") +
 sl("The famous movie star falls! / “Oh, my hair!” she shouts. / “And where's my shoe?”", "有名な映画スターが転ぶ！ / 「ああ、髪が！」と彼女は叫ぶ。 / 「それに靴はどこ？」") +
 sl("The reporters are taking photos. / [[4:She is very angry.]]", "記者たちは写真をとっている。 / 彼女はとても怒っている。") +
 sl("“You!” she shouts. / “You—You—!” / the movie star shouts at Tom.", "「あなた！」と彼女は叫ぶ。 / 「あなた…あなた…！」 / と映画スターはトムに叫ぶ。") +
 sl("“I'm sorry,” Tom says. / “Are you OK?”", "「ごめんなさい」とトムは言う。 / 「大丈夫ですか？」") +
 sl("“I'm not OK!” / she shouts at him. / “Look at my dress! / My expensive dress!”", "「大丈夫じゃないわ！」 / と彼女は彼に叫ぶ。 / 「ドレスを見て！ / 私の高いドレスを！」") +
 sl("“I'm sorry,” / Tom says again.", "「ごめんなさい」と / トムはまた言う。") +
 sl("This is her big night / —the first night of her new movie— / and people are laughing at her!", "今夜は彼女の大事な夜だ / ―新しい映画の初日の夜― / なのに人々が彼女を笑っている！") +
 sl("[[3:She takes Tom's crutch]] / —and [[4:she hits]] (ウ) [[3:him]] [[4:with it.]]", "彼女はトムの松葉づえを取る / ―そしてそれで（ウ）彼をたたく。") +
 sl("“No, Laurel, stop it!” / Hugo White shouts.", "「だめだ、ローレル、やめろ！」 / とヒューゴ・ホワイトが叫ぶ。") +
 sl("He and a policeman stop her / and take the crutch.", "彼と警察官が彼女を止めて / 松葉づえを取り上げる。") +
 sl("The reporters take photos. / The angry movie star walks away.", "記者たちは写真をとる。 / 怒った映画スターは歩いて行ってしまう。") +
 para("場面4：新聞にのる") +
 sl("The next morning, / Tom opens the newspaper / in his apartment.", "翌朝、 / トムは新聞を開く / 自分のアパートで。") +
 sl("“Oh, no! / It's a picture of me! / And (エ) here's the story / of Laurel Rowe and me / at the movie theater.”", "「ええっ！ / 僕の写真だ！ / それに（エ）ここに話がのっている / ローレル・ロウと僕の / 映画館での。」") +
 sl("Tom goes to the football game / on Saturday.", "トムはフットボールの試合に行く / 土曜日に。") +
 sl("Some people in the crowd / remember his face / from the picture in the newspaper.", "観客の何人かは / 彼の顔を覚えている / 新聞の写真で。") +
 sl("“Look! / It's the man with the crutch!” / a boy shouts. / “He's famous!”", "「見て！ / 松葉づえの人だ！」 / と男の子が叫ぶ。 / 「有名人だ！」") +
 sl("“The crutch is famous!” / a woman shouts. / “I want it. / I'm a big Laurel Rowe fan.”", "「その松葉づえが有名なのよ！」 / と女の人が叫ぶ。 / 「それがほしい。 / 私はローレル・ロウの大ファンなの。」") +
 para("場面5：オークション") +
 sl("After the game that day, / there is an auction.", "その日の試合のあと、 / オークションがある。") +
 sl("The football fans give money / for footballs, football shirts, and hats.", "フットボールファンがお金を出す / ボールやシャツや帽子に。") +
 sl("[[6:The money is for a children's hospital.]]", "そのお金は子ども病院のためのものだ。") +
 sl("A man buys the football shirt / for ninety-five dollars.", "ある男性がフットボールシャツを買う / 95ドルで。") +
 sl("Suddenly, / (オ) Tom has an idea.", "突然、 / （オ）トムはアイデアを思いつく。") +
 sl("“[[5:Who wants this famous crutch?]]” / he shouts. / “The Laurel Rowe Crutch!”", "「この有名な松葉づえがほしい人は？」 / と彼は叫ぶ。 / 「ローレル・ロウの松葉づえだよ！」") +
 sl("People laugh, / but there are Laurel Rowe fans / in the crowd.", "人々は笑う、 / でもローレル・ロウのファンがいる / 観客の中に。") +
 sl("“Three hundred dollars!” / “Four hundred!” / “Five hundred!”", "「300ドル！」 / 「400！」 / 「500！」") +
 sl("“Good idea, Tom!” / his friends say.", "「いい考えだ、トム！」 / と友達が言う。") +
 sl("“Look at this money / for the children's hospital!” / Tom says.", "「このお金を見て / 子ども病院のための！」 / とトムは言う。") +
 sl("“How's your leg?” / a friend asks him. / “Can you walk on it?”", "「足はどう？」 / と友達がたずねる。 / 「歩ける？」") +
 sl("“No, I can't. / But it's OK,” / Tom says. / He laughs.", "「いや、歩けない。 / でも大丈夫」 / とトムは言う。 / 彼は笑う。") +
 sl("“[[6:It was a lucky break!]]”", "「ラッキーな骨折（思いがけない幸運）だったよ！」") +
 note("〔注〕autograph（有名人の）サイン／crutch 松葉づえ（杖）／auction オークション（いちばん高い値をつけた人が買う）／break 骨折・幸運"))

G = Dai("G", "長文読解（物語：トムと有名な松葉づえ）",
 asklist([(1, "( ア ) 映画館まで何で行く？", "少しあとの Tom's taxi"),
          (2, "(イ) 「この人は有名？」と聞かれた理由", "ファンはだれを待っている？"),
          (3, "(ウ) him はだれ？", "直前の「トムの松葉づえを取る」"),
          (4, "(エ) 新聞にのった話", "場面3で起きたことの順番"),
          (5, "(オ) トムのアイデア", "すぐ後ろのせりふ"),
          (6, "本文の内容に合うもの", "最後の a lucky break")]) +
 words([("suddenly", "サドゥンリ", "突然"), ("push", "プッシュ", "押す"), ("fall", "フォール", "倒れる"), ("break one's leg", "ブレイク", "足を骨折する"),
        ("newspaper", "ニューズペイパ", "新聞"), ("autograph", "オートグラフ", "（有名人の）サイン"), ("movie theater", "ムーヴィ スィアタ", "映画館"),
        ("crowd", "クラウド", "人だかり・観客"), ("wait for ～", "ウェイト フォー", "～を待つ"), ("reporter", "リポータ", "記者"),
        ("crutch", "クラッチ", "松葉づえ"), ("angry", "アングリ", "怒った"), ("expensive", "イクスペンスィヴ", "値段が高い"),
        ("laugh at ～", "ラフ アット", "～を笑う"), ("auction", "オークション", "オークション"), ("hospital", "ハスピトゥル", "病院")]) + G_PASS,
 [
 R(1, "空所(ア)　何で行く？",
   "空所(ア)に入る最も適切なものを選びなさい。" + CH("① a train", "② a taxi", "③ a present", "④ a crutch"),
   "「（ア）で映画館まで行ける」の（ア）。",
   link(1, [("I can get ( ア ) to the movie theater", "（ア）で映画館まで行ける", "Tom's taxi stops at the movie theater", "トムのタクシーが映画館に止まる", "＝", "問題の言葉", "本文の言葉")]),
   "②　a taxi", [("①", "電車", "×", "ない", ""),
                  ("②", "タクシー", "○", "○", "Tom's taxi stops"),
                  ("③", "プレゼント", "×", "意味が合わない", "乗り物ではない"),
                  ("④", "松葉づえ", "×", "意味が合わない", "足のために使う物")],
   "空所のあとを読み進めると答えが出てくる。get a taxi ＝ タクシーをつかまえる。"),
 R(2, "「この人は有名？」と聞かれた理由",
   "下線部(イ)のように群衆がたずねた理由を選びなさい。" + CH("① Tomが地元で有名なサッカーチームの選手であると群衆が気づいたから", "② Tomが豪華な衣装を身につけて堂々と話し始めたから", "③ Tomがタクシーで到着したために、映画俳優かもしれないと思われたから", "④ Tomが映画館の前でタクシーを止めたために、群衆が驚いたから"),
   "群衆が「この男の人は有名人？」と思ったわけ。",
   flow("ファンが<b>映画スター</b>を待っている", "そこへトムの<b>タクシー</b>が止まる", "「スターが乗っている？」") +
   link(2, [("有名？とたずねた理由", "", "They are waiting for the famous movie stars.", "有名な映画スターを待っている", "＋", "問題の言葉", "本文の言葉")]),
   "③", [("①", "サッカー選手と気づいた", "×", "逆", "「有名じゃない！」と言っている"),
          ("②", "豪華な衣装で話し始めた", "×", "ない", ""),
          ("③", "タクシーで着いたので俳優かもと思った", "○", "○", "スターを待つ所にタクシー"),
          ("④", "タクシーを止めたので驚いた", "×", "一部", "驚いたのではなく「有名人か」と思った")],
   "④は「タクシー」が合っているので選びやすい。理由は「驚いた」ではなく「スターかもと思った」。"),
 R(3, "him はだれ？",
   "下線部(ウ) him が指すものを選びなさい。" + CH("① Tom", "② Hugo White", "③ a policeman", "④ a reporter"),
   "「彼女は松葉づえで <b>him</b> をたたいた」の him。",
   chunks([("She", "ローレル", 1), ("takes", "取る", 0), ("Tom's crutch", "トムの松葉づえを", 3), ("and she hits", "そしてたたく", 0), ("him", "＝ Tom", 4), ("with it", "それで", 0)]),
   "①　Tom", [("①", "トム", "○", "○", "トムの松葉づえで、トムをたたいた"),
               ("②", "ヒューゴ・ホワイト", "×", "人", "止めに入った人"),
               ("③", "警察官", "×", "人", "あとで止めた人"),
               ("④", "記者", "×", "人", "写真をとっていた人")],
   "him のあとに出てくる Hugo White を選ばない。代名詞は<b>前</b>の人をさがす。"),
 R(4, "新聞にのった話",
   "下線部(エ)の内容として最も適切なものを選びなさい。" + CH("① Tomの杖につまずいて転倒したLaurelが怒って、Tomを杖でたたいた話", "② Laurelの杖を折ってしまったTomが、再び誤ってLaurelを靴で踏みつけた話", "③ Tomの杖を届けたLaurelが、Tomを足で蹴ってしまった話", "④ Laurelの杖を見つけたことで、Tomが表彰された話"),
   "映画館で、ローレルとトムに何があったか。",
   flow("ローレルの足がトムの<b>松葉づえ</b>に当たる", "ローレルが<b>転ぶ</b>", "ローレルが<b>怒る</b>", "松葉づえでトムを<b>たたく</b>"),
   "①", [("①", "トムの杖でつまずき、怒ってトムをたたいた", "○", "○", "場面3の流れどおり"),
          ("②", "ローレルの杖を折った", "×", "人", "杖はトムのもの。折れてもいない"),
          ("③", "杖を届けた・足で蹴った", "×", "逆", "杖でたたいた"),
          ("④", "表彰された", "×", "ない", "")],
   "杖（松葉づえ）を持っていたのは<b>トム</b>。②③④は持ち主がおかしい。"),
 R(5, "トムのアイデア",
   "下線部(オ)の内容として最も適切なものを選びなさい。" + CH("① オークションで、かわいらしいLaurelの洋服を売ること", "② オークションで、友人が持っていたボールを売ること", "③ オークションで、レポーターが撮った貴重な写真を売ること", "④ オークションで、有名になった自分の杖を売ること"),
   "トムが思いついたアイデア。",
   link(5, [("Tom has an idea", "アイデアを思いつく", "Who wants this famous crutch?", "この有名な松葉づえがほしい人は？", "→", "問題の言葉", "すぐ後ろのせりふ")]),
   "④", [("①", "ローレルの洋服を売る", "×", "ない", ""),
          ("②", "友人のボールを売る", "×", "ない", ""),
          ("③", "記者の写真を売る", "×", "ない", "写真は新聞にのっただけ"),
          ("④", "有名になった自分の杖を売る", "○", "○", "this famous crutch")],
   bub_="had an idea（アイデアを思いついた）のすぐ後ろのせりふが、アイデアの中身。"),
 R(6, "本文の内容に合うもの",
   "本文の内容に合うものを選びなさい。" + CH("① TomはLaurelのサインをもらうために映画館へ行き、サインをもらうことができた", "② Tomはロサンゼルスに本拠地のあるフットボールチームで、プレーすることを夢見ていた", "③ TomはLaurelとの一件で有名になり、それがきっかけで幸せなことにつながった", "④ Tomは病院に寄付するためのお金を稼ぐため、プロ選手になる決心をした"),
   "選択肢を1つずつ本文とくらべる。",
   flow("骨折", "映画館で事件", "新聞にのって有名に", "松葉づえが高く売れる", "子ども病院へのお金に", "{{lucky break}}"),
   "③", [("①", "サインをもらえた", "×", "逆", "ローレルは怒ってたたいた"),
          ("②", "チームでのプレーを夢見ていた", "×", "ない", ""),
          ("③", "有名になり、幸せなことにつながった", "○", "○", "It was a lucky break!"),
          ("④", "プロ選手になる決心", "×", "ない", "松葉づえを売っただけ")],
   "①「サインがもらえるかも」と<b>思っただけ</b>。もらえてはいない。"),
 ])
