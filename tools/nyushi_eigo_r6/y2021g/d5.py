# -*- coding: utf-8 -*-
from core import *

ASK5 = asklist([
    (1, "Emily wanted to know more about her father's（　）to Osaka. に入る1語を本文からぬき出す", "I was very interested in his trip there"),
    (2, "本文と合う文を1つ選ぶ（日本語の選択肢）", "だれと・何日・何をしたか"),
    (3, "行きたい所と、そこでしたいことを3文以上で書く（I would like to ～）", "決まった型に入れる"),
])

W5 = words([
    ("photo", "フォウトウ", "写真"), ("old friend", "オウルド フレンド", "昔からの友達"), ("in front of ～", "フラント", "～の前に"),
    ("castle", "キャスル", "城"), ("trip", "トリップ", "旅行"), ("stay", "ステイ", "滞在する"),
    ("August", "オーガスト", "8月"), ("show 人 around ～", "ショウ アラウンド", "人に～を案内する"), ("shrine", "シュライン", "神社"),
    ("take 人 to ～", "テイク", "人を～に連れて行く"), ("all over the world", "オール オウヴァ", "世界中"), ("abroad", "アブロード", "外国の・外国に"),
])

P5 = passage("本文（Emily からのメール）",
 sl("Hi! How are you?", "こんにちは！元気？") +
 sl("Last week, / I was looking at some photos.", "先週、 / 何枚かの写真を見ていたの。") +
 sl("My father took them / when he went to Osaka / to see his old friend.", "父がとった写真よ / 大阪に行ったときに / 昔からの友達に会いに。") +
 sl("In one of them, / he was standing in front of a large castle.", "その1枚では、 / 父は大きなお城の前に立っていた。") +
 sl("In another photo, / he was eating Japanese food.", "別の写真では、 / 日本の食べ物を食べていたわ。") +
 sl("[[1:I was very interested in {{his trip}} there, / so I asked him about it.]]", "私は父のそこへの旅行にとても興味があったので、 / 父にそれについて聞いたの。") +
 sl("[[2:He said / he stayed in Osaka {{for five days}} / in August two years ago.]]", "父は言ったわ / 大阪に5日間滞在したと / 2年前の8月に。") +
 sl("It was his first time in Japan.", "日本は初めてだったそうよ。") +
 sl("The castle in the photo is Osaka Castle.", "写真のお城は大阪城よ。") +
 sl("[[2:My father went there with his friend,]] / and he was very glad to see the castle.", "父は友達とそこに行って、 / お城を見てとても喜んだの。") +
 sl("His friend showed him around the castle, / and took him to a beautiful shrine.", "友達は父にお城を案内して、 / きれいな神社に連れて行ってくれた。") +
 sl("Then, / they ate takoyaki and okonomiyaki / at a famous restaurant in Osaka.", "それから、 / たこ焼きとお好み焼きを食べたの / 大阪の有名なお店で。") +
 sl("When my father and I were looking at the photos, / he said, / \"I'll take you to Osaka next time.\"", "父と私が写真を見ていたとき、 / 父は言ったわ、 / 「次はおまえを大阪に連れて行くよ」って。") +
 sl("I want to go to many countries all over the world. / Japan is one of them.", "私は世界中のたくさんの国に行きたいの。 / 日本はその1つよ。") +
 sl("Are you interested in any cities or countries abroad? / [[3:Where do you want to go in the future?]]", "あなたは外国の町や国に興味がある？ / 将来どこに行きたい？"))

q1 = qcard(5, "問1", "3点", "（　）に入る1語を本文からぬき出す",
 prob("本文の内容に合うように、次の英文の（　）にあてはまる最も適切な1語を、本文中から抜き出して書きなさい。<br><span class='en'>Emily wanted to know more about her father's（　　）to Osaka.</span>") +
 askline("「エミリーは父の大阪への<b>（　）</b>についてもっと知りたかった」。father's のあとなので<b>名詞</b>。") +
 link(1, [("wanted to know more about her father's（　）", "父の（　）をもっと知りたかった", "I was very interested in his trip there, so I asked him about it.", "父のそこへの旅行にとても興味があったので聞いた", "＝", "問題", "本文")]) +
 bub("his <b>trip</b> there（父のそこ＝大阪への<b>旅行</b>）→ her father's <b>trip</b> to Osaka。") +
 grp(ans("trip"), touan("この形で書けば3点", "her father's（ <span class='fill'>trip</span> ）to Osaka.")) +
 gen([("friend", "trip", "「友達についてもっと知りたい」ではない"), ("photos", "trip", "photos to Osaka では意味が通らない。1語・単数の名詞")]))

q2 = qcard(5, "問2", "3点", "本文と合う文を1つ選ぶ",
 prob("本文の内容と合うものを、次のア～エの中から一つ選びなさい。<br>ア Emily と彼女の父は、2年前に一緒に大阪へ行った。<br>イ Emily の父は、5日間大阪に滞在した。<br>ウ Emily の父は、一人で大阪城周辺を散策した。<br>エ Emily は、彼女の父にたこ焼きとお好み焼きをつくった。") +
 askline("ア〜エに1つずつ ○× をつける。") +
 link(2, [("5日間大阪に滞在した", "", "he stayed in Osaka for five days", "大阪に5日間滞在した", "＝", "選択肢イ", "本文")]) +
 ans("イ") +
 ox([("ア", "Emily と父が2年前に一緒に大阪へ", "×", "話", "父は友達に会いに行った。Emily は「次は連れて行く」と言われた"),
     ("イ", "父は5日間大阪に滞在した", "○", "○", "for five days"),
     ("ウ", "父は一人で大阪城のまわりを散策", "×", "逆", "友達と行き、案内してもらった"),
     ("エ", "Emily がたこ焼き・お好み焼きを作った", "×", "話", "父と友達が有名なお店で食べた")]) +
 miss("ア・ウは<b>だれと</b>がずれている。父は「友達（his friend）」と行った。"))

q3 = qcard(5, "問3", "6点", "行きたい所と、したいことを3文以上で書く",
 prob("下線部について、あなたは、将来あなたが海外に行くならどこに行きたいかについて、Emily に英語でメールを書きます。〔条件〕に従い、Emily に伝わるように、A に3文以上の英文を書いて、メールを完成させなさい。<br>"
      "〔条件〕① 1文目は、どこに行きたいかということを、I would like to に続けて書きなさい。② 2文目以降は、①について具体的にそこでどのようなことをしたいかを、2文以上で書きなさい。<br>"
      "<span class='en'>Hi, Emily. How are you doing?【 A 】Talk to you soon!</span>") +
 askline("① I would like to <b>go to</b> ＋（国・町）.　② そこで<b>したいこと</b>を2文以上（I want to ～）。") +
 kata(["① I would like to ___go to Australia___ .",
       "② I want to ___see koalas___ there.",
       "③ I also want to ___swim in the beautiful sea___ ."],
      [("I would like to go to America.", "私はアメリカに行きたいです。"),
       ("I want to watch a baseball game there.", "そこで野球の試合を見たいです。"),
       ("I also want to talk with many people in English.", "たくさんの人と英語で話したいです。")],
      note="I would like to のあとは<b>動詞の原形</b>（go to ～）。2文目からは「そこで何をしたいか」を I want to ～ / I also want to ～ で2つ書く。") +
 touan("答え（例）　この形で書けば6点", "<span class='fill'>I would like to go to Australia.</span><br>"
       "<span class='fill'>I want to see koalas and kangaroos there.</span><br>"
       "<span class='fill'>I also want to swim in the beautiful sea.</span>") +
 gen([("I would like to Australia.", "go to Australia", "to のあとは動詞の原形（go）"),
      ("I would like to go Australia.", "go to Australia", "go のあとに to"),
      ("2文だけ", "3文以上", "行きたい所の文＋したいことの文2つ"),
      ("I want to go there because …", "したいこと", "条件②は理由ではなく「そこで何をしたいか」")]))

D5 = dict(n=5, title="Emily からのメール（父の大阪旅行）", pt="12点", head=ASK5 + W5 + P5, qs=[q1, q2, q3])
