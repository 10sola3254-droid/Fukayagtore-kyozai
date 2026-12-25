# -*- coding: utf-8 -*-
from common import *

def s(en_, ja):
    return sl(en_, ja, label="")

ASK = asklist([
    (1, "In Japan, … に続くもの", "第1段落：日本のペット", "(1)"),
    (2, "Most dogs … に続くもの", "第2段落：犬と健康", "(2)"),
    (3, "Good owners … に続くもの", "第3段落：飼い主がすること", "(3)"),
    (4, "Nowadays, … に続くもの", "第4段落：昔と今", "(4)"),
])

W = words([
    ("these days", "<b>ズィ</b>ーズ <b>デ</b>イズ", "このごろ"), ("benefit", "<b>ベ</b>ネフィット", "よいこと・利点"),
    ("in fact", "イン <b>ファ</b>クト", "じっさい"), ("almost", "<b>オ</b>ールモウスト", "ほとんど・もう少しで"),
    ("own", "<b>オ</b>ウン", "飼う・持つ"), ("experience", "イクス<b>ピ</b>アリエンス", "経験"),
    ("healthy", "<b>ヘ</b>ルスィ", "健康な"), ("daily", "<b>デ</b>イリィ", "毎日の"),
    ("exercise", "<b>エ</b>クササイズ", "運動（する）"), ("conversation", "カンヴァ<b>セ</b>イション", "会話"),
    ("mental health", "<b>メ</b>ンタル <b>ヘ</b>ルス", "心の健康"), ("owner", "<b>オ</b>ウナァ", "飼い主"),
    ("feed", "<b>フィ</b>ード", "えさを与える"), ("groom", "グ<b>ル</b>ーム", "身づくろいする"),
    ("expensive", "イクス<b>ペ</b>ンスィヴ", "お金がかかる"), ("in addition", "イン ア<b>ディ</b>ション", "さらに"),
    ("manners", "<b>マ</b>ナァズ", "しつけ・行儀"), ("nowadays", "<b>ナ</b>ウアデイズ", "今では"),
    ("as part of ～", "アズ <b>パ</b>ート オヴ", "～の一員として"), ("without ～", "ウィ<b>ザ</b>ウト", "～なしで"),
])

P = passage("本文（犬を飼うこと）",
 para("第1段落：日本のペット") +
 s("[[1:These days, / a lot of people in Japan / have pets.]]", "このごろ、 / 日本の多くの人が / ペットを飼っている。") +
 s("A pet can give us / many benefits.", "ペットは私たちにくれる / 多くのよいことを。") +
 s("[[1:In fact, in 2025, / almost 20% of families / have a pet dog.]]", "じっさい、2025年には、 / ほぼ20％の家庭が / ペットの犬を飼っている。") +
 s("On the street and in parks, / we often see dogs of all sizes / taking a walk.", "道や公園で、 / いろいろな大きさの犬をよく見る / さんぽしている。") +
 s("[[1:Owning a dog / can be a wonderful experience, / because it can become your best friend.]]", "犬を飼うことは / すばらしい経験になる、 / いちばんの友だちになれるからだ。") +
 para("第2段落：犬と健康") +
 s("A dog can keep you healthy.", "犬はあなたを健康にしてくれる。") +
 s("[[2:Dogs need daily walks / to exercise and play.]]", "犬には毎日のさんぽが必要だ / 運動したり遊んだりするために。") +
 s("This means / that you have to walk with your dog / and exercise, too.", "これは意味する / あなたも犬と歩いて / 運動しなければならないことを。") +
 s("While walking, / you can meet other people / and enjoy conversations.", "歩いている間に、 / ほかの人に会い / 会話を楽しめる。") +
 s("These things are good / for your body and mental health.", "これらのことはよい / 体と心の健康に。") +
 para("第3段落：飼い主がすること") +
 s("Dog owners also have / some important things to do.", "犬の飼い主には～もある / するべき大切なこと。") +
 s("[[3:You have to feed and groom your dog, / which can be expensive.]]", "犬にえさを与え、身づくろいをしなければならない、 / それにはお金がかかることがある。") +
 s("In addition, / sometimes you need to take your dog / to a trainer / to learn good manners.", "さらに、 / ときには犬を連れていく必要がある / トレーナーのところへ / よいしつけを身につけさせるために。") +
 s("This can take time, / but it is important / to teach them to be friendly.", "時間がかかることもある、 / でも大切だ / 犬に人なつこくなるよう教えることは。") +
 para("第4段落：昔と今") +
 s("Thirty years ago, / dogs were usually kept / outside the house.", "30年前、 / 犬はたいてい飼われていた / 家の外で。") +
 s("[[4:Nowadays, / many people keep their dogs inside / as part of their family.]]", "今では、 / 多くの人が犬を家の中で飼っている / 家族の一員として。") +
 s("Pet shops have also changed.", "ペットショップも変わった。") +
 s("[[4:You can buy anything for your dog: / T-shirts, shoes, hats, / and even raincoats.]]", "犬のためのものは何でも買える。 / Tシャツ、くつ、ぼうし、 / レインコートまでも。") +
 s("This shows / that dogs are very important to us.", "これは示している / 犬が私たちにとってとても大切だということを。") +
 s("We cannot live / without our four-legged friends.", "私たちは生きていけない / 4本足の友だちなしでは。"))

q1 = qcard(1, "(1)", "", "日本のペット",
 prob("本文の内容と一致するように、書き出しに続く最も適切なものを1つ選びなさい。<br>In Japan," + chl("ア　20% of people don't like dogs.", "イ　many people enjoy owning dogs.", "ウ　only dogs give us many benefits.", "エ　there were 20 dog families in 2025.")) +
 askline("第1段落。<b>20％</b>は何の数字？　<b>only</b>（～だけ）と書いてある？") +
 link(1, [("many people enjoy owning dogs", "多くの人が犬を飼うことを楽しんでいる", "almost 20% of families have a pet dog ／ a wonderful experience", "ほぼ20％の家庭が犬を飼う／すばらしい経験", "＝", "選択肢の言葉", "本文の言葉")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("イ　many people enjoy owning dogs.") +
 ox([("ア", "20％の人は犬が好きではない", "×", "ない", "20％は犬を<b>飼っている</b>家庭の割合"),
     ("イ", "多くの人が犬を飼うことを楽しんでいる", "○", "○", "a lot of people … have pets ／ a wonderful experience"),
     ("ウ", "犬だけが多くのよいことをくれる", "×", "言いすぎ", "<b>A pet</b> can give us many benefits（ペット全体の話）"),
     ("エ", "2025年に犬を飼う家庭は20あった", "×", "数", "20 ではなく 20<b>％</b>")]) +
 miss("数字はそのまま使われていても、<b>％がぬけている</b>・<b>何の数字かがちがう</b>ことがある。"))

q2 = qcard(2, "(2)", "", "犬と健康",
 prob("Most dogs" + chl("ア　need to exercise and play every day.", "イ　need conversations about health.", "ウ　need to keep their owner healthy.", "エ　need a good body for their conversation.")) +
 askline("主語は <b>Most dogs</b>（ほとんどの犬）。本文で「犬」に必要なものは何？　「飼い主」の話と分ける。") +
 link(2, [("every day", "毎日", "daily", "毎日の", "＝", "選択肢の言葉", "本文の言葉")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("ア　need to exercise and play every day.") +
 ox([("ア", "毎日、運動して遊ぶ必要がある", "○", "○", "Dogs need daily walks to exercise and play."),
     ("イ", "健康についての会話が必要だ", "×", "人", "会話を楽しむのは<b>飼い主</b>"),
     ("ウ", "飼い主を健康にする必要がある", "×", "ない", "犬は健康に<b>してくれる</b>（can keep you healthy）。必要があるとは書いていない"),
     ("エ", "会話のためによい体が必要だ", "×", "ない", "")]) +
 miss("ウ は本文の言葉（keep ～ healthy）が入っているのでえらびやすい。<b>need to ～（～する必要がある）</b>と can（～できる）のちがいに注意。"))

q3 = qcard(3, "(3)", "", "飼い主がすること",
 prob("Good owners" + chl("ア　should go to see a doctor to stay very healthy.", "イ　should prepare money to take care of their dog.", "ウ　should take time to learn good manners.", "エ　should spend time with a friendly trainer.")) +
 askline("第3段落。飼い主が<b>しなければならないこと</b>と、それに<b>かかるもの</b>（お金・時間）を整理する。") +
 tbl(["飼い主がすること", "かかるもの"], [
     [">feed and groom your dog（えさ・身づくろい）", "<b>expensive</b> ＝ <b>お金</b>がかかる"],
     ["take your dog to a trainer（トレーナーへ連れていく）", "take time ＝ 時間がかかる"]]) +
 link(3, [("prepare money", "お金を用意する", "which can be expensive", "お金がかかることがある", "＝", "選択肢の言葉", "本文の言葉"),
          ("take care of their dog", "犬の世話をする", "feed and groom your dog", "えさを与え、身づくろいをする", "＝", "", "")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("イ　should prepare money to take care of their dog.") +
 ox([("ア", "健康でいるために医者に行くべきだ", "×", "ない", "医者の話はない"),
     ("イ", "犬の世話のためにお金を用意すべきだ", "○", "○", "feed and groom … can be expensive"),
     ("ウ", "よいしつけを身につけるために時間をかけるべきだ", "×", "人", "しつけを身につけるのは<b>犬</b>"),
     ("エ", "人なつこいトレーナーとすごすべきだ", "×", "人", "friendly になるのは<b>犬</b>（teach them to be friendly）")]) +
 miss("ウ・エ は本文の言葉（good manners・friendly・trainer）をならべかえたひっかけ。<b>だれが</b>しつけを身につけるのかを確かめる。"))

q4 = qcard(4, "(4)", "", "昔と今",
 prob("Nowadays," + chl("ア　most people keep their dogs outside the house.", "イ　only four-legged friends can wear big raincoats.", "ウ　dogs can buy T-shirts and other clothes for people.", "エ　pet shops sell a lot of interesting things for dogs.")) +
 askline("<b>Nowadays</b>（今では）。30年前と今を分けて読む。") +
 tbl(["", "犬を飼う場所", "ペットショップ"], [
     ["30年前", "outside the house（家の<b>外</b>）", "―"],
     [">今", "inside（家の<b>中</b>）、家族の一員", "犬のための物が<b>何でも</b>買える"]]) +
 ans("エ　pet shops sell a lot of interesting things for dogs.") +
 ox([("ア", "ほとんどの人が犬を家の外で飼っている", "×", "時", "外で飼っていたのは<b>30年前</b>"),
     ("イ", "4本足の友だちだけが大きなレインコートを着られる", "×", "ない", ""),
     ("ウ", "犬が人のためにTシャツなどを買える", "×", "逆", "<b>人</b>が<b>犬</b>のために買う"),
     ("エ", "ペットショップは犬のためのおもしろい物をたくさん売っている", "○", "○", "You can buy anything for your dog")]) +
 miss("ウ は You can buy ～ for your dog の「買う人」と「もらう相手」を入れかえたひっかけ。"))

D2 = {"n": 2, "title": "長文読解（犬を飼うこと）", "pt": "", "head": INTROL + ASK + W + P, "qs": [q1, q2, q3, q4]}
