# -*- coding: utf-8 -*-
# 2023年度 正智深谷 単願・第1回 英語　大問F〜H（長文）
from sg import *

ORD = lambda *o: "<br>" + "　".join(o)

# ---------------- 大問F 砂漠 ----------------
F_PASS = passage("本文（砂漠）",
 para("第1段落：砂漠の山と谷") +
 sl("When people think of a desert, / they often think of a place / with no hills or mountains.", "人は砂漠を思いうかべるとき、 / よく場所を思いうかべる / 丘も山もない。") +
 sl("But across many of the world's deserts / you can find tall mountains / and open ravines.", "しかし世界の多くの砂漠には / 高い山がある / そして開けた峡谷も。") +
 sl("[[1:About a quarter of the Sahara Desert / has mountains.]]", "サハラ砂漠の約4分の1には / 山がある。") +
 sl("[[1:The biggest of <u>these</u>]] / is Emi Koussi in Chad / at 3,445 meters.", "これらの中で一番大きいのは / チャドのエミ・クーシで / 3,445メートルだ。") +
 sl("For part of the year, / you can see snow on it.", "1年のうちのある時期は、 / その上に雪が見える。") +
 sl("Visitors to the Mojave Desert in California / can find beautiful yellow and orange ravines.", "カリフォルニアのモハーベ砂漠を訪れる人は / 美しい黄色とオレンジの峡谷を見つけられる。") +
 sl("When there is a lot of rain there, / the water goes into small fast rivers.", "そこでたくさん雨が降ると、 / 水は小さな速い川に流れこむ。") +
 sl("Over many years, / these rivers make deep ravines / in the rocks.", "長い年月をかけて、 / これらの川が深い峡谷を作る / 岩の中に。") +
 para("第2段落：岩と砂") +
 sl("Rocks are a very important part / of many deserts.", "岩はとても大切な部分だ / 多くの砂漠の。") +
 sl("( イ ), / [[2:much of the Gobi, / the world's third biggest desert, / is just rocks,]] / with not many plants or trees.", "（イ）、 / ゴビ砂漠の多くは、 / 世界で3番目に大きい砂漠だが、 / 岩だけだ、 / 植物や木もあまりない。") +
 sl("And of course, / we cannot forget sand.", "そしてもちろん、 / 砂を忘れることはできない。") +
 sl("[[5:You can find it / in deserts all over the world.]]", "砂は見られる / 世界中の砂漠で。") +
 sl("But what is sand / and where does it come from?", "でも砂とは何で / どこから来るのだろう？") +
 sl("[[2:Over thousands of years, / the weather in the desert / slowly breaks rocks / into smaller and smaller rocks.]]", "何千年もかけて、 / 砂漠の天気が / ゆっくり岩をくだく / どんどん小さな岩に。") +
 sl("( ウ ), / [[2:there is nothing but very, very small rocks]] / — and this is sand.", "（ウ）、 / とてもとても小さな岩だけになる / — そしてこれが砂だ。") +
 '<div class="lead" style="text-align:center">〔 エ 〕（4つの文が入る）</div>' +
 para("第3段落：動く砂丘") +
 sl("[[5:Wind not only makes sand dunes / but it can also move them / across the desert.]]", "風は砂丘を作るだけでなく / 動かすこともできる / 砂漠を横切って。") +
 sl("Over time, / the wind blows sand / from the front part of the dune / to the back.", "時間をかけて、 / 風は砂を吹き飛ばす / 砂丘の前の部分から / うしろへ。") +
 sl("Because of this / a dune can move / between 20 and 30 meters every year.", "このために / 砂丘は動くことがある / 毎年20〜30メートル。") +
 sl("[[5:When the sand moves, / it sometimes makes a singing noise!]]", "砂が動くと、 / 歌うような音を出すことがある！") +
 para("第4段落：塩とオアシス") +
 sl("In some deserts / there are places with a lot of salt.", "ある砂漠には / 塩がたくさんある場所がある。") +
 sl("When it rains, / the salt comes out of the rocks / and goes into the water. 【A】", "雨が降ると、 / 塩が岩から出て / 水に入る。【A】") +
 sl("The water then quickly evaporates / in the hot temperatures, / but leaves the salt on the desert. 【B】", "水はそれからすぐに蒸発する / 暑い気温で、 / でも塩は砂漠に残す。【B】") +
 sl("But not all water in the desert / evaporates quickly. 【C】", "しかし砂漠のすべての水が / すぐに蒸発するわけではない。【C】") +
 sl("[[4:You can find water in an oasis.]] 【D】", "オアシスで水を見つけることができる。【D】") +
 sl("The people of the desert / sometimes walk or drive for a long time / to find an oasis.", "砂漠の人々は / ときどき長い時間歩いたり車で行ったりする / オアシスを見つけるために。") +
 sl("There are many famous oasis / in the east of the Sahara in Egypt.", "有名なオアシスがたくさんある / エジプトのサハラの東部に。") +
 note("〔注〕desert 砂漠／ravine 峡谷／quarter 4分の1／dune 砂丘／evaporate 蒸発する／oasis オアシス"))

F = Dai("F", "長文読解（説明文：砂漠）",
 asklist([(1, "下線部(ア) these が指すもの", "直前の文の名詞"),
          (2, "空所(イ)・(ウ)の組み合わせ", "例？ 最後に？"),
          (3, "〔エ〕4つの文の順番", "dunes とは → 大きい → 例 → 高さ"),
          (4, "「水は川から来る」の位置", "there ＝ オアシス"),
          (5, "本文と「一致しない」もの", "ゴビ砂漠には砂がない？")]) +
 words([("desert", "デザト", "砂漠"), ("hill", "ヒル", "丘"), ("ravine", "ラヴィーン", "峡谷"),
        ("a quarter of ～", "クウォータ", "～の4分の1"), ("visitor", "ヴィズィタ", "訪れる人"), ("rock", "ラック", "岩"),
        ("sand", "サンド", "砂"), ("break A into B", "ブレイク", "A をくだいて B にする"), ("nothing but ～", "ナスィング バット", "～だけ"),
        ("dune", "デューン", "砂丘"), ("blow", "ブロウ", "（風が）吹き飛ばす"), ("salt", "ソールト", "塩"),
        ("evaporate", "イヴァポレイト", "蒸発する"), ("temperature", "テンパラチャ", "気温"), ("oasis", "オウエイスィス", "オアシス")]) + F_PASS,
 [
 R(1, "these が指すもの",
   "下線部(ア) these が指すものとして、最も適切な語を選びなさい。" + CH("① deserts", "② hills", "③ ravines", "④ mountains"),
   "The biggest of these（これらの中で一番大きいもの）の these。",
   link(1, [("these", "これら", "About a quarter of the Sahara Desert has mountains.", "サハラ砂漠の約4分の1には<b>山</b>がある", "＝", "問題の言葉", "直前の文")]),
   "④　mountains", [("①", "deserts　砂漠", "×", "話に合わない", ""),
                     ("②", "hills　丘", "×", "話に合わない", ""),
                     ("③", "ravines　峡谷", "×", "話に合わない", "峡谷は3,445メートルの高さにならない"),
                     ("④", "mountains　山", "○", "○", "一番大きい山 ＝ エミ・クーシ 3,445m")],
   bub_="these は<b>直前の複数の名詞</b>。3,445メートル・雪が見える → 山。"),
 R(2, "空所(イ)・(ウ)の組み合わせ",
   "（イ）・（ウ）に入る語句として、最も適切な組み合わせを選びなさい。" + ORD("① (イ) For example　(ウ) In addition", "② (イ) For example　(ウ) In the end", "③ (イ) On the other hand　(ウ) In addition", "④ (イ) On the other hand　(ウ) In the end"),
   "（イ）と（ウ）の前後の関係。",
   link(2, [("( イ )", "前：岩は大切 → 後ろ：ゴビ砂漠は岩だけ", "For example", "たとえば（例）", "→", "前後の関係", "入る語"),
            ("( ウ )", "前：何千年もかけて小さくなる → 後ろ：とても小さな岩だけ＝砂", "In the end", "最後には（結果）", "→", "前後の関係", "入る語")]),
   "②", [("①", "例 ／ さらに", "×", "一部", "（ウ）は追加ではなく最後の結果"),
          ("②", "例 ／ 最後には", "○", "○", "ゴビは岩の例・くだけた結果が砂"),
          ("③", "一方 ／ さらに", "×", "意味が合わない", "反対の話ではない"),
          ("④", "一方 ／ 最後には", "×", "一部", "（イ）が反対ではない")],
   "over thousands of years（何千年もかけて）→ <b>In the end</b>（最後には）。時間が流れたあとの結果。"),
 R(3, "〔エ〕4つの文の順番",
   "〔エ〕には次の4つの文が入る。その最も適切な順番を選びなさい。<br>ア The Namib Desert in Africa has one of the tallest dunes in the world.<br>イ These dunes can sometimes be very big.<br>ウ Its height is at 380 meters or more.<br>エ The desert wind often moves the sand into hills, called dunes." +
   ORD("① イ→ア→エ→ウ", "② エ→ア→イ→ウ", "③ イ→ウ→エ→ア", "④ エ→イ→ア→ウ", "⑤ ア→ウ→エ→イ", "⑥ ア→イ→ウ→エ"),
   "dunes（砂丘）という言葉の<b>説明</b>が最初に来る。",
   tbl(["文", "意味", "手がかり"], [["エ", "風が砂を丘にする。それを dunes（砂丘）という", "{{dunes の説明}}（最初）"], ["イ", "<b>これらの</b>砂丘はとても大きくなることがある", "These dunes ＝ エの dunes"],
                                ["ア", "ナミブ砂漠には世界で最も高い砂丘の1つがある", "大きい砂丘の例"], ["ウ", "<b>その</b>高さは380m以上", "Its ＝ アの砂丘"]]) +
   flow("エ 砂丘とは", "イ 大きくなる", "ア 例：ナミブ砂漠", "ウ その高さ380m"),
   "④　エ→イ→ア→ウ", [("①", "イ→ア→エ→ウ", "×", "順", "These dunes が最初では何かわからない"),
                         ("②", "エ→ア→イ→ウ", "×", "順", "ウの Its がイ（複数）をさしてしまう"),
                         ("④", "エ→イ→ア→ウ", "○", "順", "説明 → 大きい → 例 → その高さ"),
                         ("⑥", "ア→イ→ウ→エ", "×", "順", "説明が最後になる")],
   "These（これらの）・Its（その）は<b>前に出たもの</b>をさす。さすものの<b>すぐ後ろ</b>に置く。"),
 R(4, "1文を入れる位置",
   "次の文は本文中の【A】〜【D】のどこに補うのが適切か。【A】は①、【B】は②、【C】は③、【D】は④。<br>The water there often comes up from rivers deep under the desert.",
   "「<b>そこの</b>水は、砂漠の地下深くの川からわいてくることが多い」が入る場所。",
   link(4, [("The water there", "そこの水", "You can find water in an oasis.", "オアシスで水を見つけられる", "＝", "入れる文", "【D】の直前")]) +
   flow("すべての水がすぐ蒸発するわけではない", "オアシスに水がある", "【D】<b>そこの水</b>は地下の川から"),
   "④　【D】", [("①", "【A】", "×", "話に合わない", "塩の話の途中"),
                ("②", "【B】", "×", "話に合わない", "水はすぐ蒸発する話"),
                ("③", "【C】", "×", "話に合わない", "オアシスがまだ出ていない"),
                ("④", "【D】", "○", "順", "there ＝ オアシス")],
   "there（そこ）がさす<b>場所</b>が直前にあるかを確かめる。"),
 R(5, "本文と一致しないもの",
   "本文の内容と<b>一致しないもの</b>を選びなさい。" + CH("① Sometimes you can hear a singing noise from a sand dune.", "② The Gobi Desert has a lot of rocks but no sand.", "③ Wind can move sand dunes across a desert.", "④ There are no deserts in the world where there is no sand."),
   "本文と<b>合わない</b>もの。",
   link(5, [("ゴビ砂漠には砂がない", "選択肢②", "much of the Gobi … is just rocks / You can find it (sand) in deserts all over the world.", "ゴビの<b>多く</b>は岩だけ／砂は世界中の砂漠にある", "⇔", "選択肢の言葉", "本文の言葉")]),
   "②", [("①", "砂丘から歌うような音", "○", "○", "makes a singing noise"),
          ("②", "ゴビは岩が多く<b>砂はない</b>", "×", "一部", "much of（多く）は岩。全部ではない"),
          ("③", "風が砂丘を動かす", "○", "○", "move them across the desert"),
          ("④", "砂のない砂漠はない", "○", "○", "in deserts all over the world")],
   "much of 〜 は「〜の<b>多く</b>」。全部ではないので「砂がない」は言いすぎ。", pick="②"),
 ])

# ---------------- 大問G 皇帝ペンギン ----------------
G_PASS = passage("本文（皇帝ペンギンの長い旅）",
 para("第1段落：夏と旅のはじまり") +
 sl("[[1:The emperor penguin is famous / for its long ( ア ) / through the cold of Antarctica.]]", "皇帝ペンギンは有名だ / 長い（ア）で / 南極大陸の寒さの中を通る。") +
 sl("Emperor penguins spend the summer / [[5:swimming in the ocean / in search of food.]]", "皇帝ペンギンは夏を過ごす / 海で泳いで / 食べ物をさがして。") +
 sl("[[1:When summer ends, / the penguins have to travel seventy kilometers inland]] / to find a safe place / to mate and lay eggs.", "夏が終わると、 / ペンギンは内陸へ70キロ移動しなければならない / 安全な場所を見つけるために / つがいになり卵を産む。") +
 para("第2段落：氷の上を歩く") +
 sl("The trip is long and cold.", "その旅は長くて寒い。") +
 sl("[[2:The birds must walk carefully ( イ ) their short legs]] / through icy areas.", "鳥たちは短い足（イ）注意深く歩かなければならない / 氷の場所を通って。") +
 sl("[[2:When their feet get tired, / they slide themselves ( ウ ) their stomachs]] / across the ice.", "足がつかれると、 / おなか（ウ）すべる / 氷の上を。") +
 sl("Once they arrive at the colony, / mating begins / and the mothers produce eggs.", "繁殖地に着くと、 / つがいになり / 母親が卵を産む。") +
 sl("[[3:But the mothers soon have to walk back / to the ocean / to get food.]]", "しかし母親はすぐに歩いて戻らなければならない / 海へ / 食べ物を得るために。") +
 sl("[[3:After the mothers have gone to the ocean, / the male penguins protect the eggs.]]", "母親が海へ行ったあと、 / オスのペンギンが卵を守る。") +
 para("第3段落：やせる母親") +
 sl("<u>During this period</u>, / female penguins can lose / up to one-third of their weight.", "この期間に、 / メスのペンギンは失うことがある / 体重の3分の1まで。") +
 sl("When they reach the ocean, / they eat for weeks / to gain weight, / and they must also get food / for their chicks.", "海に着くと、 / 何週間も食べる / 体重を増やすために、 / そして食べ物も手に入れなければならない / ひなのために。") +
 para("第4段落：家族がそろう") +
 sl("Two months later, / the females return to the colony.", "2か月後、 / メスは繁殖地に戻る。") +
 sl("[[4:Many of the chicks have hatched, / and for the first time / the family is united.]]", "ひなの多くはかえっていて、 / 初めて / 家族がそろう。") +
 sl("( オ ), / [[4:the father must leave immediately / to get food in the ocean.]]", "（オ）、 / 父親はすぐに出発しなければならない / 海で食べ物を得るために。") +
 sl("[[5:Then the father and mother in turn / care for their chicks]] / and bring back food from the sea.", "それから父親と母親は交代で / ひなの世話をし / 海から食べ物を持って帰る。") +
 sl("When the chicks have grown big enough / and are about five months old, / they must begin to feed themselves / and make their first trip to the ocean.", "ひなが十分大きくなり / 約5か月になると、 / 自分で食べ物をとり始め / 初めて海へ旅をしなければならない。") +
 note("〔注〕emperor penguin 皇帝ペンギン／Antarctica 南極大陸／inland 内陸へ／mate つがいになる／colony 繁殖地／male オスの／female メスの／hatch かえる／immediately すぐに／in turn 交代で"))

G = Dai("G", "長文読解（説明文：皇帝ペンギン）",
 asklist([(1, "空所( ア ) 長い何？", "70キロ歩いて移動"),
          (2, "空所(イ)・(ウ)に共通する語", "足で・おなかで"),
          (3, "下線部(エ) この期間", "直前の段落"),
          (4, "空所( オ )", "家族がそろう ⇔ すぐ出発"),
          (5, "本文と一致するもの（2つ）", "海で食べ物・交代で世話")]) +
 words([("be famous for ～", "フェイマス", "～で有名だ"), ("march", "マーチ", "行進"), ("in search of ～", "サーチ", "～をさがして"),
        ("inland", "インランド", "内陸へ"), ("lay eggs", "レイ", "卵を産む"), ("carefully", "ケアフリ", "注意深く"),
        ("slide", "スライド", "すべる"), ("stomach", "スタマック", "おなか"), ("produce", "プロデュース", "産む・作る"),
        ("male / female", "メイル / フィーメイル", "オス / メス"), ("weight", "ウェイト", "体重"), ("chick", "チック", "ひな"),
        ("hatch", "ハッチ", "（卵が）かえる"), ("unite", "ユーナイト", "ひとつになる"), ("in turn", "イン ターン", "交代で"),
        ("feed oneself", "フィード", "自分で食べる")]) + G_PASS,
 [
 R(1, "空所(ア)　長い何？",
   "空欄(ア)に入る最も適切な語を選びなさい。" + CH("① histories", "② lines", "③ marches", "④ lives"),
   "「皇帝ペンギンは南極の寒さの中を通る長い（ア）で有名だ」の（ア）。",
   link(1, [("long ( ア ) through the cold", "寒さの中を通る長い（ア）", "the penguins have to travel seventy kilometers inland", "内陸へ70キロ移動しなければならない", "＝", "問題の言葉", "本文の言葉")]),
   "③　marches", [("①", "histories　歴史", "×", "意味が合わない", ""),
                   ("②", "lines　線・列", "×", "意味が合わない", ""),
                   ("③", "marches　行進", "○", "○", "70キロを歩いて移動"),
                   ("④", "lives　命・生活", "×", "意味が合わない", "through the cold（寒さを通って）と合わない")],
   bub_="through（〜を通って）＝ 移動。70キロを<b>みんなで歩く</b> → march（行進）。"),
 R(2, "空所(イ)・(ウ)の共通語",
   "（イ）・（ウ）に共通して入る最も適切な語を選びなさい。" + CH("① in", "② by", "③ for", "④ on"),
   "「短い足（イ）歩く」「おなか（ウ）すべる」。",
   tbl(["英語", "意味"], [["walk {{on}} their short legs", "短い足<b>で</b>（足の上に乗って）歩く"], ["slide {{on}} their stomachs", "おなか<b>で</b>（おなかの上に乗って）すべる"]]),
   "④　on", [("①", "in", "×", "形が合わない", ""),
              ("②", "by", "×", "形が合わない", "by は手段（by bus）で体の部分には使わない"),
              ("③", "for", "×", "形が合わない", ""),
              ("④", "on", "○", "○", "体の部分に<b>のって</b>")],
   "on は「<b>〜の上に</b>（ふれて）」。足やおなかの上に体をのせて動くイメージ。"),
 R(3, "下線部(エ)　この期間",
   "下線部(エ) During this period を具体的に説明したものとして、最も適切なものを選びなさい。" + CH("① 海から営巣地へ戻るまでの期間中", "② 営巣地へ移動し、産卵を終えて海へ戻るまでの期間中", "③ 産卵を終え、卵を守っている期間中", "④ 食べ物を求めて海で泳いで過ごす期間中"),
   "メスが体重の3分の1を失う「この期間」。直前の段落。",
   link(3, [("this period", "この期間", "travel seventy kilometers inland … the mothers produce eggs … soon have to walk back to the ocean", "内陸へ70キロ → 卵を産む → 歩いて海へ戻る", "＝", "問題の言葉", "直前の段落")]) +
   flow("海から内陸へ70キロ", "卵を産む", "海へ歩いて戻る", "<b>ここまでで</b>体重の1/3を失う", "海で何週間も食べる"),
   "②", [("①", "海から営巣地へ戻るまで", "×", "一部", "まだ卵を産んでいない"),
          ("②", "営巣地へ移動し、産卵して海へ戻るまで", "○", "○", "行き・産卵・帰り"),
          ("③", "卵を守っている期間", "×", "人", "卵を守るのはオス"),
          ("④", "海で泳いで過ごす期間", "×", "逆", "海では食べて体重を増やす")],
   "この期間のあと「海に着くと何週間も食べる」→ 食べられなかったのは<b>海に着くまで</b>。"),
 R(4, "空所(オ)",
   "空欄(オ)に入る最も適切な語(句)を選びなさい。" + CH("① However", "② So", "③ For example", "④ Also"),
   "（オ）の前と後ろの関係。",
   link(4, [("前", "", "for the first time the family is united", "初めて家族がそろう", "⇔", "", ""),
            ("後ろ", "", "the father must leave immediately", "父親はすぐに出発しなければならない", "", "", "")]),
   "①　However", [("①", "However　しかし", "○", "○", "そろった ⇔ すぐ別れる"),
                   ("②", "So　だから", "×", "意味が合わない", ""),
                   ("③", "For example　たとえば", "×", "意味が合わない", ""),
                   ("④", "Also　また", "×", "意味が合わない", "")],
   "「やっとそろった」のに「すぐ出発」→ <b>予想と反対</b> → However。"),
 R(5, "本文と一致するもの（2つ）",
   "本文の内容と一致するものとして、最も適切なものを<b>2つ</b>選びなさい。〈順不同〉" + CH("① 皇帝ペンギンは陸地のえさを求めて南極大陸を移動する。", "② 皇帝ペンギンは海と陸の両方で食べ物を見つけることができる。", "③ 皇帝ペンギンは泳ぐより歩くほうが得意である。", "④ 皇帝ペンギンのひなは卵からかえってからすぐにえさのとり方を学ぶ。", "⑤ 皇帝ペンギンの雄と雌はひなが産まれた後、交替でひなの世話をする。", "⑥ 皇帝ペンギンの雌は卵を産んだ後、食べ物を得るために海へ移動する。"),
   "本文と合うものを<b>2つ</b>。",
   link(5, [("交替でひなの世話", "選択肢⑤", "the father and mother in turn care for their chicks", "父と母が交代でひなの世話をする", "＝", "選択肢の言葉", "本文の言葉"),
            ("雌は産卵後、海へ", "選択肢⑥", "the mothers soon have to walk back to the ocean to get food", "母親はすぐに食べ物を得るため海へ戻る", "＝", "選択肢の言葉", "本文の言葉")]),
   "⑤・⑥", [("①", "陸地のえさを求めて移動", "×", "ない", "移動は卵を産むため"),
             ("②", "海と陸の両方で食べ物", "×", "ない", "食べ物は海（in search of food）"),
             ("③", "泳ぐより歩くのが得意", "×", "ない", ""),
             ("④", "かえってすぐえさのとり方を学ぶ", "×", "時", "約5か月になってから"),
             ("⑤", "雄と雌が交替で世話", "○", "○", "in turn care for"),
             ("⑥", "雌は産卵後、海へ", "○", "○", "walk back to the ocean to get food")],
   "答えが<b>2つ</b>の問題。④の「すぐに」は本文の about five months old と合わない。"),
 ])

# ---------------- 大問H 生き返った赤ちゃん ----------------
H_PASS = passage("本文（生き返った赤ちゃん）",
 para("場面1：ふたごの誕生") +
 sl("Kate and David in Australia / were looking forward / to becoming parents of twins.", "オーストラリアのケイトとデイビッドは / 楽しみにしていた / ふたごの親になることを。") +
 sl("[[6:Before their babies were even born, / they named them Emily and Jamie.]]", "赤ちゃんが生まれる前から、 / 2人はエミリーとジェイミーと名前をつけていた。") +
 sl("Kate was only 6-and-a-half months pregnant / when she started having problems.", "ケイトはまだ妊娠6か月半だった / 問題が起き始めたとき。") +
 sl("Doctors told her / that she needed to have a C-section / right away.", "医師は彼女に言った / 帝王切開が必要だと / すぐに。") +
 sl("[[1:She said that she wanted to try / to give birth naturally,]] / and the staff agreed to help her / <u>do that</u>.", "彼女は〜してみたいと言った / 自然に産むことを、 / そしてスタッフは手伝うことに同意した / そうするのを。") +
 sl("Jamie was born first, / and then Emily, / each in their own birth sacs.", "ジェイミーが先に生まれ、 / それからエミリーが、 / それぞれ自分の胎のうに入って。") +
 sl("[[2:Emily gave a loud scream]] / when she was pulled from the sac, / but Jamie was ( イ ).", "エミリーは大きな泣き声をあげた / 胎のうから出されたとき、 / でもジェイミーは（イ）だった。") +
 sl("The medical team worked on Jamie / for 20 minutes.", "医療チームはジェイミーの処置をした / 20分間。") +
 sl("At that point, / [[2:Jamie had no movement, / no sounds of breathing / and no response to touch.]]", "その時点で、 / ジェイミーは動きも、 / 呼吸の音も / さわっても反応もなかった。") +
 para("場面2：「助かりませんでした」") +
 sl("The doctor finally turned to Kate / and asked her / if she had a name picked out for her son.", "医師はついにケイトのほうを向き / たずねた / 息子さんに名前を決めていたかと。") +
 sl("She told the doctor yes, / his name was Jamie.", "彼女ははいと答えた、 / 名前はジェイミーだと。") +
 sl("[[4:The doctor said, / “Jamie didn't make it. / We've lost him.”]]", "医師は言った、 / 「ジェイミーは助かりませんでした。 / 亡くなりました。」") +
 sl("Emily was taken to the intensive care unit / for premature babies.", "エミリーは集中治療室に運ばれた / 早く生まれた赤ちゃんのための。") +
 sl("The doctor sat down at the edge of Kate's bed, / still holding Jamie, / who was now wrapped in a blanket.", "医師はケイトのベッドのはしに座った、 / ジェイミーをだいたまま、 / 毛布にくるまれた。") +
 sl("The doctor began talking to Kate, / but she was not listening / to a word he said.", "医師はケイトに話し始めた、 / でも彼女は聞いていなかった / 彼の言うことを1語も。") +
 para("場面3：はだでだきしめる") +
 sl("“I don't want him wrapped in that blanket / by himself / while he passes away,” / she thought.", "「あの毛布にくるまれたままにしたくない / ひとりで / 死んでいく間に」と / 彼女は思った。") +
 sl("She took the tiny child away from the doctor / and said / that they wanted some time alone / with the baby.", "彼女は小さな子を医師から受け取り / 言った / 夫婦だけの時間がほしいと / 赤ちゃんと。") +
 sl("The doctor left the room.", "医師は部屋を出た。") +
 sl("Then Kate asked her husband ( ウ ), / [[3:so that both of them could hold him close / and he could feel the warmth of their skin.]]", "それからケイトは夫に（ウ）頼んだ、 / 2人で彼をしっかりだきしめられるように / そして彼が2人のはだのぬくもりを感じられるように。") +
 sl("After all, / he had just spent months / inside the warmth of his mother's body, / hearing her heart beat.", "なんといっても、 / 彼は何か月も過ごしたばかりだった / 母親の体のぬくもりの中で、 / 心臓の音を聞きながら。") +
 sl("His mother and father held him close / and spoke to him, / telling him he had a sister / and making him promises about the future.", "母と父は彼をしっかりだきしめ / 話しかけた、 / お姉さん（妹）がいることを伝え / 将来の約束をした。") +
 para("場面4：小さな動き") +
 sl("After about five minutes, / Jamie began to move a little.", "約5分後、 / ジェイミーが少し動き始めた。") +
 sl("[[4:A doctor who was passing / told the couple / that these small movements were part of dying.]]", "通りかかった医師が / 夫婦に言った / この小さな動きは死んでいく過程の一部だと。") +
 sl("Kate said later, / “If he was on his way out of the world, / we wanted him to know / who his parents were / and to know that we loved him / before he died.”", "ケイトはあとで言った、 / 「もしあの子がこの世を去ろうとしているなら、 / 知ってほしかった / 親がだれなのかを / そして愛していることを / 死ぬ前に。」") +
 sl("They were trying / to make his last moments happy ones.", "2人は〜しようとしていた / 最期の時間を幸せなものにしようと。") +
 para("場面5：医師を呼ぶ") +
 sl("Then those moments began to turn into hours.", "そしてその時間は何時間にもなり始めた。") +
 sl("Kate was sure / that Jamie was breathing.", "ケイトは確信した / ジェイミーが息をしていると。") +
 sl("Then they saw him / grab David's finger.", "それから2人は見た / 彼がデイビッドの指をつかむのを。") +
 sl("They tried to call a doctor back to the room, / but <u>the doctors did not want to come</u>.", "2人は医師を部屋に呼び戻そうとした、 / でも医師たちは来たがらなかった。") +
 sl("So, they made up a story.", "そこで、2人は話をでっちあげた。") +
 sl("[[6:They told a nurse / that they could live with the baby's death, / but they wanted the doctor to explain it.]]", "看護師に言った / 赤ちゃんの死は受け入れられる、 / でも医師に説明してほしいと。") +
 sl("The nurse called him back into the room.", "看護師は医師を部屋に呼び戻した。") +
 para("場面6：生きていた！") +
 sl("[[6:When the doctor lifted Jamie / from his mother's chest, / the boy gave a weak cry, like a kitten.]] / He was alive!", "医師がジェイミーを持ち上げると / 母親の胸から、 / 男の子は子ネコのような弱い泣き声をあげた。 / 生きていた！") +
 sl("[[6:The doctor listened to Jamie's heart]] / [[6:and just kept shaking his head / and saying, / “I don't believe it, / I don't believe it.”]]", "医師はジェイミーの心臓の音を聞き / ただ首を振り続け / 言い続けた、 / 「信じられない、 / 信じられない。」") +
 para("場面7：5年後") +
 sl("Jamie and Emily are now 5.", "ジェイミーとエミリーは今5歳だ。") +
 sl("“Nobody can tell / he had such a different start,” / his mother said.", "「だれにもわからないでしょう / あの子がそんなにちがう始まりだったなんて」と / 母親は言った。") +
 sl("[[5:The parents waited until the twins were old enough / to tell them the story.]]", "両親はふたごが十分大きくなるまで待った / その話をするのに。") +
 sl("When <u>they</u> did, / Emily burst into tears / and just kept hugging Jamie.", "彼らがそうすると、 / エミリーはわっと泣き出し / ジェイミーをだきしめ続けた。") +
 sl("Today, / Jamie and Emily love to tell people / that Jamie was once dead / but is now alive.", "今、 / ジェイミーとエミリーは人に話すのが大好きだ / ジェイミーは一度死んだけど / 今は生きていると。") +
 note("〔注〕twins ふたご／pregnant 妊娠している／C-section 帝王切開／give birth 出産する／birth sac 胎のう／make it 助かる／intensive care unit 集中治療室／premature 早く生まれた／grab つかむ／make up a story 話をでっちあげる"))

H = Dai("H", "長文読解（実話：生き返った赤ちゃん）",
 asklist([(1, "下線部(ア) do that の内容", "直前の wanted to try to 〜"),
          (2, "空所( イ ) ジェイミーはどうだった？", "エミリーは大声 ⇔ でも"),
          (3, "空所( ウ ) 夫に頼んだこと", "はだのぬくもり"),
          (4, "下線部(エ) 医師が来なかった理由", "医師の言葉"),
          (5, "下線部(オ) they が指すもの", "直前の文の主語"),
          (6, "本文と一致するもの", "医師がもどった場面")]) +
 words([("look forward to ～ing", "ルック フォーワド", "～を楽しみにする"), ("twins", "トウィンズ", "ふたご"), ("name", "ネイム", "名前をつける"),
        ("right away", "ライト アウェイ", "すぐに"), ("naturally", "ナチュラリ", "自然に"), ("scream", "スクリーム", "さけび声"),
        ("breathe", "ブリーズ", "呼吸する"), ("response", "リスパンス", "反応"), ("make it", "メイク イット", "助かる"),
        ("wrap", "ラップ", "くるむ"), ("pass away", "パス アウェイ", "亡くなる"), ("warmth", "ウォームス", "ぬくもり"),
        ("grab", "グラブ", "つかむ"), ("make up a story", "メイク アップ", "話をでっちあげる"), ("explain", "イクスプレイン", "説明する"),
        ("alive", "アライヴ", "生きている"), ("burst into tears", "バースト", "わっと泣き出す"), ("hug", "ハグ", "だきしめる")]) + H_PASS,
 [
 R(1, "下線部(ア) do that の内容",
   "下線部(ア)を具体的に説明したものとして、最も適切なものを選びなさい。" + CH("① 帝王切開を受けること。", "② 自然分娩で子供を産むこと。", "③ 双子を産むこと。", "④ 治療を受けること。"),
   "スタッフが手伝うことにした do that（そうすること）。",
   link(1, [("do that", "そうする", "she wanted to try to give birth naturally", "自然に産んでみたい", "＝", "問題の言葉", "同じ文の前半")]),
   "②", [("①", "帝王切開を受ける", "×", "逆", "医師の案。ケイトは自然に産みたかった"),
          ("②", "自然分娩で産む", "○", "○", "give birth naturally"),
          ("③", "双子を産む", "×", "一部", "ふたごなのは決まっていること"),
          ("④", "治療を受ける", "×", "ない", "")],
   bub_="do that は<b>直前の動詞のかたまり</b>（give birth naturally）を受ける。"),
 R(2, "空所(イ)",
   "空欄(イ)に入る最も適切な語を選びなさい。" + CH("① small", "② alone", "③ quiet", "④ lively"),
   "「エミリーは大きな泣き声をあげた、<b>でも</b>ジェイミーは（イ）だった」の（イ）。",
   link(2, [("but Jamie was ( イ )", "でもジェイミーは（イ）", "Emily gave a loud scream ⇔ no movement, no sounds of breathing", "エミリーは大声 ⇔ 動きも呼吸の音もない", "⇔", "問題の言葉", "本文の言葉")]),
   "③　quiet", [("①", "small　小さい", "×", "話に合わない", "大声 ⇔ 小さい は合わない"),
                 ("②", "alone　ひとりで", "×", "話に合わない", ""),
                 ("③", "quiet　静かな", "○", "○", "loud（大声）の反対"),
                 ("④", "lively　元気な", "×", "逆", "")],
   "but の前後は反対。<b>loud scream（大声）⇔ quiet（静か）</b>。"),
 R(3, "空所(ウ)",
   "空欄(ウ)に入る最も適切な語句を選びなさい。" + CH("① to pick up the baby", "② to take off his shirt", "③ to stay with the baby", "④ to call a doctor"),
   "ケイトが夫に頼んだこと。目的は「2人で<b>はだのぬくもり</b>を感じさせる」こと。",
   link(3, [("asked her husband ( ウ )", "夫に（ウ）頼んだ", "so that … he could feel the warmth of their skin", "赤ちゃんが2人の<b>はだ</b>のぬくもりを感じられるように", "→", "問題の言葉", "後ろ（目的）")]),
   "②", [("①", "赤ちゃんをだき上げる", "×", "話に合わない", "もうケイトがだいている"),
          ("②", "シャツをぬぐ", "○", "○", "はだ（skin）でふれるため"),
          ("③", "赤ちゃんと一緒にいる", "×", "話に合わない", "もう一緒にいる"),
          ("④", "医師を呼ぶ", "×", "逆", "2人だけになりたかった")],
   bub_="so that 〜 ＝「〜する<b>ために</b>」。<b>はだ（skin）</b>が決め手。"),
 R(4, "医師が来なかった理由",
   "下線部(エ)の理由として、最も適切なものを選びなさい。" + CH("① 医師は Emily の治療に専念していて忙しかったから。", "② 医師は Jamie が生き返ることはありえないと考えていたから。", "③ 医師は Kate が Jamie の死を既に受け入れてくれていると思っていたから。", "④ 医師は Jamie の最期の瞬間を家族の時間にしてもらいたいと考えていたから。"),
   "医師たちが来たがらなかった理由。",
   link(4, [("来たがらない", "", "Jamie didn't make it. We've lost him. / these small movements were part of dying", "助からなかった／小さな動きは死んでいく過程", "→", "問題の言葉", "医師の言葉")]),
   "②", [("①", "エミリーの治療で忙しい", "×", "ない", ""),
          ("②", "生き返ることはありえないと思った", "○", "○", "亡くなったと言っていた"),
          ("③", "死を受け入れていると思った", "×", "一部", "それは2人がでっちあげた話"),
          ("④", "家族の時間にしてほしい", "×", "一部", "そう書かれてはいない")],
   "このあと医師は「<b>信じられない</b>」と言い続けた → 生き返るとは<b>思っていなかった</b>。"),
 R(5, "they が指すもの",
   "下線部(オ) they が指すものとして、最も適切な語(句)を選びなさい。" + CH("① the parents", "② the twins", "③ people", "④ the family"),
   "When they did（彼らがそうしたとき）の they。",
   link(5, [("they did", "彼らがそうした", "The parents waited until the twins were old enough to tell them the story.", "<b>両親</b>はふたごに話をするのを待った", "＝", "問題の言葉", "直前の文")]),
   "①　the parents", [("①", "the parents　両親", "○", "○", "話をしたのは両親"),
                       ("②", "the twins　ふたご", "×", "人", "話を聞いた側"),
                       ("③", "people　人々", "×", "話に合わない", ""),
                       ("④", "the family　家族", "×", "話に合わない", "")],
   "did ＝ told them the story（話をした）。話を<b>した</b>のはだれ？と考える。"),
 R(6, "本文と一致するもの",
   "本文の内容と一致するものとして、最も適切なものを選びなさい。" + CH("① The parents named their babies Emily and Jamie soon after they were born.", "② Kate wanted the doctor to tell her why her baby died.", "③ The doctor didn't believe that Jamie was alive until he came back to the room and listened to him crying.", "④ The parents told Jamie that he was once dead but alive before he became old enough to know better."),
   "本文と合うもの。",
   link(6, [("戻って泣き声を聞くまで信じなかった", "選択肢③", "When the doctor lifted Jamie … gave a weak cry … “I don't believe it”", "医師が持ち上げると弱い泣き声 …「信じられない」", "＝", "選択肢の言葉", "本文の言葉")]),
   "③", [("①", "生まれてすぐ名前をつけた", "×", "時", "生まれる<b>前</b>につけた"),
          ("②", "なぜ死んだか医師に説明してほしかった", "×", "ない", "医師を呼ぶためのでっちあげ"),
          ("③", "戻って泣き声を聞くまで信じなかった", "○", "○", "weak cry・I don't believe it"),
          ("④", "大きくなる前に話した", "×", "逆", "大きくなるまで待った")],
   "②は本文に書いてあるが、<b>うその話（made up a story）</b>。ケイトの本当の気持ちではない。"),
 ])
