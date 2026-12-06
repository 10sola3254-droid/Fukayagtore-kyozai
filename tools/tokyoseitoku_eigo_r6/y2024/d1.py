# -*- coding: utf-8 -*-
from common import *

ASK1 = asklist([
    (1, "ハルトが最初に考えていた計画", "At first（最初は）"),
    (2, "ハルトが最初の計画を変えた理由", "However（しかし）のあと"),
    (3, "ハルトが東京国立博物館について述べていたこと", "博物館のあとの It の文"),
    (4, "ハルトによると東京タワーの特別なところ", "Tokyo Tower のあとの文"),
    (5, "エマが提案したこと", "エマのメールの But のあと"),
    (6, "エマが秋葉原に興味を持った理由", "秋葉原のあとの文"),
    (7, "2人とも訪れようと考えている場所", "2人のメールの両方に出る場所"),
    (8, "旅行の計画は今どうなっているか", "メールの最後 Let's decide soon."),
])

W1 = words([
    ("adventure", "アドヴェンチャア", "冒険"), ("at first", "アット ファースト", "最初は"), ("ride", "ライド", "乗り物"),
    ("however", "ハウエヴァ", "しかし"), ("national museum", "ナショナル ミューズィアム", "国立博物館"), ("sword", "ソード", "刀"),
    ("history", "ヒストリィ", "歴史"), ("whole", "ホウル", "全体の"), ("from the top", "", "てっぺんから"),
    ("look forward to ～", "ルック フォーワード", "～を楽しみに待つ"), ("be famous for ～", "フェイマス", "～で有名だ"), ("electronics store", "イレクトラニクス", "電気店"),
    ("colorful", "カラフル", "色とりどりの"), ("item", "アイテム", "品物・グッズ"), ("from above", "フラム アバヴ", "上から"),
    ("amusement park", "アミューズメント パーク", "遊園地"), ("historical", "ヒストリカル", "歴史的な"), ("decide", "ディサイド", "決める"),
])

def m(n, who, en_, ja):
    return sl(en_, ja, spk=f"{who}{n}")

P1 = passage("本文（ハルトとエマのEメール）",
 sl("Haruto, a student from Tokyo, / is excited about Emma's visit from France / next month.", "東京の学生ハルトは / エマがフランスから来るのを楽しみにしています / 来月。") +
 sl("They are sending emails each other / to plan where to go in Tokyo.", "2人はメールを送り合っています / 東京でどこに行くか計画するために。") +
 para("ハルトのメール　Subject: Planning Our Tokyo Adventure!（件名：東京の冒険を計画しよう！）") +
 m("❶", "ハルト", "Hi Emma, / I hope you're doing well!", "こんにちはエマ、 / 元気だといいな！") +
 sl("I'm excited about your visit to Tokyo / next month.", "君が東京に来るのが楽しみだよ / 来月。") +
 sl("I've been thinking a lot / about where we should go.", "ずっとたくさん考えているんだ / どこに行くべきか。") +
 sl("[[1:At first, I thought about taking you]] / [[1:to Tokyo Disneyland.]]", "最初は、君を連れていこうと思った / 東京ディズニーランドに。") +
 sl("It's fun / with many kinds of rides, shows, and characters.", "楽しいよ / いろいろな乗り物やショー、キャラクターがあって。") +
 sl("[[2:However, I think]] / [[2:you've already been to Disneyland Paris]] / and might want to see something different / in Tokyo.", "でも、思うんだ / 君はもうパリのディズニーランドに行ったことがあって / 何かちがうものを見たいかもしれないって / 東京では。") +
 m("❷", "ハルト", "So, / how about the Tokyo National Museum?", "だから、 / 東京国立博物館はどう？") +
 sl("[[3:It has amazing Japanese art,]] / [[3:samurai swords, and old kimonos.]]", "すばらしい日本の美術品があるよ、 / 侍の刀や昔の着物も。") +
 sl("[[3:We can learn a lot about Japanese history]] / there.", "日本の歴史についてたくさん学べる / そこで。") +
 sl("And also, / I have another idea – / [[4:Tokyo Tower!]]", "それと、 / もう1つアイデアがある / 東京タワー！") +
 sl("[[4:It's a big red tower,]] / [[4:like the Eiffel Tower in your country.]]", "大きな赤い塔なんだ、 / 君の国のエッフェル塔のような。") +
 sl("[[4:We can see the whole city from the top]] / and take great photos.", "てっぺんから町全体が見えて / すてきな写真がとれるよ。") +
 m("❸", "ハルト", "I'm not sure / which is best.", "わからないんだ / どれがいちばんか。") +
 sl("What do you think? / I'm looking forward to hearing from you. / Best, Haruto", "どう思う？ / 返事を楽しみにしているよ。 / ハルトより") +
 para("エマのメール　Subject: Re: Planning Our Tokyo Adventure!（件名：Re：東京の冒険を計画しよう！）") +
 m("❶", "エマ", "Hello Haruto, / Thank you for your email!", "こんにちはハルト、 / メールありがとう！") +
 sl("I'm getting excited / about my trip.", "わくわくしてきたよ / 旅行のことで。") +
 sl("Disneyland sounds fun, / but, as you think, / I've already been to Disneyland in Paris.", "ディズニーランドは楽しそうだけど、 / あなたが思うとおり、 / パリのディズニーランドにはもう行ったことがあるの。") +
 sl("[[7:The museum and Tokyo Tower sound amazing]] / [[7:and I'd love to visit them.]]", "博物館と東京タワーはすばらしそう / ぜひ行きたいな。") +
 sl("[[5:But my friend told me about Akihabara.]]", "でも、友達が秋葉原のことを教えてくれたの。") +
 sl("[[5:It's famous for anime, manga, and electronics stores.]]", "アニメ、マンガ、電気店で有名なんだって。") +
 sl("It would be so cool / to look around all the colorful shops / [[6:and buy some anime items!]]", "とてもすてきだろうな / 色とりどりのお店を全部見て回って / アニメグッズを買うのは！") +
 m("❷", "エマ", "However, / [[7:if you think Tokyo Tower is a better idea,]] / [[7:I'm happy with that too.]]", "でも、 / 東京タワーのほうがいいと思うなら / それでもうれしい。") +
 sl("We must be moved / to see Tokyo from above.", "きっと感動するよ / 上から東京を見たら。") +
 sl("[[8:Let's make a plan]] / [[8:that we both will enjoy.]]", "計画を立てよう / 2人とも楽しめる。") +
 sl("I can't wait to see you in Tokyo! / [[8:Let's decide soon.]] / Cheers, Emma", "東京で会うのが待ちきれない！ / 早く決めよう。 / エマより") +
 note("〔注〕sword 刀／whole 全体の／electronics store 電気店／from above 上から／ride 乗り物"),
 how="英文はスラッシュ（／）で区切り、下に訳。❶❷…は段落の番号。色のついたところが答えの根拠（問の色と同じ）。")

def Q(n, ttl, jq, chs, body):
    return qcard(n, f"({n})", "", ttl, prob(jq + "次のア～エの中から1つ選び、記号で答えなさい。<br>" + en(chs)) + body)

q1 = Q(1, "At first（最初は）のあとを読む", "ハルトが最初に考えていた計画は何ですか。",
 "ア Visiting traditional Japanese shops　イ Going to an amusement park<br>ウ Visiting a Japanese temple　エ Walking around the streets in Tokyo",
 askline("ハルトが<b>最初に</b>考えた計画。「最初は」＝ <b>At first</b>。") +
 link(1, [("an amusement park", "遊園地", "At first, I thought about taking you to Tokyo Disneyland.", "最初は、東京ディズニーランドに連れていこうと思った")]) +
 bub("本文はディズニーランド、選択肢は「遊園地」。乗り物やショーがある ＝ amusement park と<b>言いかえ</b>ている。") +
 ans("イ") +
 ox([("ア", "日本の伝統的な店に行く", "×", "ない", "shops はエマの秋葉原の話"),
     ("イ", "遊園地に行く", "○", "○", "At first … Tokyo Disneyland"),
     ("ウ", "日本のお寺に行く", "×", "ない", "temple は出てこない"),
     ("エ", "東京の通りを歩きまわる", "×", "ない", "本文にない")]) +
 miss("At first は「最初は（あとで考えが変わる）」の合図。このあと However で変わる。"))

q2 = Q(2, "However（しかし）のあとに理由がある", "ハルトが最初に考えていた計画を変えた理由は何ですか。",
 "ア Because he thinks Emma is not interested in his plan.<br>イ Because the place is too crowded.<br>ウ Because Emma likes old kimonos.<br>エ Because he thinks Emma has already visited the place in Paris.",
 askline("計画を<b>変えた理由</b>。考えが変わる合図 <b>However</b>（しかし）のあと。") +
 link(2, [("has already visited the place in Paris", "パリでもうその場所を訪れた", "you've already been to Disneyland Paris", "君はもうパリのディズニーランドに行ったことがある")]) +
 bub("have been to ～ ＝「～に行ったことがある」＝ have visited。") +
 ans("エ") +
 ox([("ア", "エマが計画に興味がない", "×", "ない", "エマの気持ちは書いていない"),
     ("イ", "その場所が混みすぎている", "×", "ない", "crowded は出てこない"),
     ("ウ", "エマが昔の着物が好き", "×", "ちがう", "着物は博物館の説明"),
     ("エ", "エマがパリのその場所にもう行ったと思うから", "○", "○", "you've already been to Disneyland Paris")]))

q3 = Q(3, "It（＝博物館）の文を集める", "ハルトが東京国立博物館について述べていたことは何ですか。",
 "ア It displays Japanese art and historical items.　イ It's the largest museum in Tokyo.<br>ウ It has a lot of modern art collections.　エ It's famous for anime and manga.",
 askline("Tokyo National Museum のあとの <b>It</b>（＝博物館）の文。") +
 link(3, [("Japanese art", "日本の美術品", "It has amazing Japanese art", "すばらしい日本の美術品がある"),
          ("historical items", "歴史的な品", "samurai swords, and old kimonos … Japanese history", "侍の刀、昔の着物 … 日本の歴史")]) +
 bub("historical ＝ 歴史的な（history 歴史）。刀や昔の着物は「歴史的な品」。") +
 ans("ア") +
 ox([("ア", "日本の美術品と歴史的な品を展示している", "○", "○", "Japanese art, samurai swords, and old kimonos"),
     ("イ", "東京でいちばん大きい博物館", "×", "ない", "largest は出てこない"),
     ("ウ", "現代美術がたくさんある", "×", "逆", "old kimonos（昔の物）"),
     ("エ", "アニメとマンガで有名", "×", "ちがう", "秋葉原の説明")]))

q4 = Q(4, "Tokyo Tower のあとの文を集める", "ハルトによると東京タワーの特別なところは何ですか。",
 "ア It looks like the Eiffel Tower and you can see city views.<br>イ There are a variety of Japanese art and historical items.<br>ウ You can learn a lot about its history.<br>エ It has a space for showing good photos.",
 askline("<b>Tokyo Tower!</b> のあとの2文。") +
 link(4, [("looks like the Eiffel Tower", "エッフェル塔に似ている", "like the Eiffel Tower in your country", "君の国のエッフェル塔のような"),
          ("you can see city views", "町の景色が見える", "We can see the whole city from the top", "てっぺんから町全体が見える")]) +
 ans("ア") +
 ox([("ア", "エッフェル塔に似ていて、町の景色が見える", "○", "○", "like the Eiffel Tower … see the whole city"),
     ("イ", "日本の美術品や歴史的な品がある", "×", "ちがう", "博物館の説明"),
     ("ウ", "その歴史をたくさん学べる", "×", "ちがう", "博物館の説明（Japanese history）"),
     ("エ", "よい写真をかざる場所がある", "×", "ちがう", "写真は「とれる」と言っているだけ")]) +
 miss("イ・ウは博物館の話。どの場所の説明かを確かめる。"))

q5 = Q(5, "エマの新しい提案は But のあと", "エマが旅行に関して提案したことは何ですか。",
 "ア Going to an amusement park　イ Visiting the historical area of Tokyo<br>ウ Visiting both the museum and Tokyo Tower　エ Going to the famous area for anime and electronics",
 askline("エマが<b>新しく</b>出した案（ハルトの案にないもの）。") +
 link(5, [("the famous area for anime and electronics", "アニメと電気製品で有名な地域", "Akihabara … famous for anime, manga, and electronics stores", "秋葉原 … アニメ・マンガ・電気店で有名")]) +
 ans("エ") +
 ox([("ア", "遊園地に行く", "×", "逆", "ディズニーランドはもう行った"),
     ("イ", "東京の歴史的な地域に行く", "×", "ない", "本文にない"),
     ("ウ", "博物館と東京タワーの両方に行く", "×", "人", "ハルトが出した案"),
     ("エ", "アニメと電気製品で有名な地域に行く", "○", "○", "But my friend told me about Akihabara")]) +
 miss("ウはエマも「行きたい」と言っているが、ハルトの案。エマが「提案した」のは But のあとの秋葉原。"))

q6 = Q(6, "エマが秋葉原でしたいこと", "エマが秋葉原に興味を持った理由は何ですか。",
 "ア Because it has many books with bright colors.　イ Because it's the center of art and music.<br>ウ Because she wants to buy anime items.　エ Because her parents advised her to visit the place.",
 askline("エマが秋葉原で<b>したいこと</b>。秋葉原のあとの文。") +
 link(6, [("buy anime items", "アニメグッズを買う", "It would be so cool to … buy some anime items!", "アニメグッズを買うのはとてもすてき！")]) +
 ans("ウ") +
 ox([("ア", "色あざやかな本がたくさんある", "×", "ちがう", "colorful なのは shops（店）"),
     ("イ", "美術と音楽の中心", "×", "ない", "本文にない"),
     ("ウ", "アニメグッズを買いたい", "○", "○", "buy some anime items"),
     ("エ", "親にすすめられた", "×", "人", "教えてくれたのは my friend（友達）")]) +
 miss("colorful につられてアを選ばない。カラフルなのは shops（店）。"))

q7 = Q(7, "2人のメールの両方に出てくる場所", "ハルトとエマの両方が訪れようと考えている場所はどこですか。",
 "ア Tokyo Skytree　イ Tokyo Tower　ウ Tokyo Adventure　エ the Eiffel Tower",
 askline("ハルト<b>も</b>エマ<b>も</b>行こうと考えている場所。") +
 tbl(("場所", "ハルト", "エマ"), [("ディズニーランド", "最初は考えた → やめた", "もう行った"), ("博物館", "○ 提案", "○ 行きたい"),
     (">東京タワー", "○ 提案", "○ 行きたい・「それでもいい」"), ("秋葉原", "書いていない", "○ 行きたい")]) +
 bub("博物館は選択肢にない。両方が考えていて、選択肢にあるのは <b>Tokyo Tower</b>。") +
 ans("イ") +
 ox([("ア", "東京スカイツリー", "×", "ない", "出てこない"),
     ("イ", "東京タワー", "○", "○", "ハルト❷ ＋ エマ❶❷"),
     ("ウ", "Tokyo Adventure", "×", "ちがう", "メールの件名の言葉"),
     ("エ", "エッフェル塔", "×", "ちがう", "パリの塔（たとえで出ただけ）")], head=("", "選択肢", "", "×の理由 ／ 本文のどこ")))

q8 = Q(8, "計画は「決まった」のか「まだ考え中」か", "メールのやりとりから、旅行の計画は今、どうなっていると考えられますか。",
 "ア They have decided to visit Tokyo Disneyland.<br>イ They are planning to go to the Tokyo National Museum.<br>ウ They are thinking about some places, like Tokyo Tower and Akihabara.<br>エ They have decided to visit only Akihabara.",
 askline("計画は<b>もう決まった</b>のか、<b>まだ考え中</b>か。") +
 link(8, [("are thinking about some places", "いくつかの場所を考えている", "Let's make a plan that we both will enjoy. … Let's decide soon.", "2人とも楽しめる計画を立てよう。…早く決めよう")]) +
 bub("Let's decide soon ＝「早く決めよう」→ <b>まだ決まっていない</b>。have decided（もう決めた）の選択肢は×。") +
 ans("ウ") +
 ox([("ア", "ディズニーランドに行くと決めた", "×", "逆", "まだ決まっていない／ディズニーはやめた"),
     ("イ", "博物館に行く予定", "×", "一部", "博物館だけで、秋葉原などの話がぬけている"),
     ("ウ", "東京タワーや秋葉原などを考えている", "○", "○", "Let's decide soon"),
     ("エ", "秋葉原だけに行くと決めた", "×", "逆", "まだ決まっていない")]))

D1 = dict(n=1, title="Eメール（ハルトとエマの東京観光の計画）", pt="", head=ASK1 + W1 + P1, qs=[q1, q2, q3, q4, q5, q6, q7, q8])
