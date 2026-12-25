# -*- coding: utf-8 -*-
from common import *

def s(en_, ja):
    return sl(en_, ja, label="")

ASK = asklist([
    (1, "Nohgaku … に続くもの", "第1段落：能楽とは何か", "(1)"),
    (2, "Noh plays … に続くもの", "第2段落：能の特ちょう", "(2)"),
    (3, "Kyogen plays … に続くもの", "第3段落：狂言の特ちょう", "(3)"),
    (4, "本文に<b>書かれていない</b>もの", "能と狂言のちがいの表", "(4)"),
])

W = words([
    ("performing arts", "パ<b>フォ</b>ーミング <b>アー</b>ツ", "舞台芸術・芸能"), ("perform", "パ<b>フォ</b>ーム", "演じる・上演する"),
    ("performance", "パ<b>フォ</b>ーマンス", "上演・演技"), ("theater", "<b>スィ</b>アタァ", "劇場"),
    ("period", "<b>ピ</b>アリオド", "時代・期間"), ("difference", "<b>ディ</b>ファレンス", "ちがい"),
    ("play", "プ<b>レ</b>イ", "劇（名詞）"), ("serious", "<b>スィ</b>アリアス", "まじめな・重々しい"),
    ("ghost", "<b>ゴ</b>ウスト", "ゆうれい"), ("historical", "ヒス<b>ト</b>ーリカル", "歴史上の"),
    ("mask", "<b>マ</b>スク", "面・マスク"), ("costume", "<b>カ</b>ステューム", "衣装"),
    ("through ～", "ス<b>ルー</b>", "～を通して"), ("mysterious", "ミス<b>ティ</b>アリアス", "ふしぎな・神秘的な"),
    ("moreover", "モー<b>ロ</b>ウヴァ", "そのうえ"), ("in contrast", "イン <b>カ</b>ントラスト", "それに対して"),
    ("overact", "オウヴァ<b>ラ</b>クト", "大げさに演じる"), ("audience", "<b>オ</b>ーディエンス", "観客"),
    ("unlike ～", "アン<b>ラ</b>イク", "～とちがって"), ("comedy", "<b>カ</b>メディ", "喜劇・コメディ"),
])

P = passage("本文（能と狂言）",
 para("第1段落：能楽とは") +
 s("Noh and kyogen / are Japanese performing arts.", "能と狂言は / 日本の舞台芸術だ。") +
 s("[[1:They are often performed together / in a program called 'nohgaku'.]]", "それらはよくいっしょに演じられる / 「能楽」とよばれる演目の中で。") +
 s("[[1:You can see these performances / at special theaters,]] / and they have a long history.", "これらの上演は見ることができる / 特別な劇場で、 / そして長い歴史がある。") +
 s("[[1:They first started / over 650 years ago, / in the Muromachi period.]]", "それらは最初に始まった / 650年以上<b>前</b>に、 / 室町時代に。") +
 para("第2段落：能（Noh）") +
 s("Noh and kyogen / have some differences.", "能と狂言には / いくつかちがいがある。") +
 s("Noh plays are very serious.", "能の劇はとてもまじめだ。") +
 s("[[3:The stories are often about / ghosts, gods, and historical heroes.]]", "話はよく～についてのものだ / ゆうれい、神、歴史上の英雄。") +
 s("[[2:The actors wear / beautiful masks and costumes.]]", "役者は身に着ける / 美しい面と衣装を。") +
 s("[[4:They don't talk,]] / [[2:but they tell their stories / through singing and dancing.]]", "彼らは話さない、 / しかし物語を伝える / 歌とおどりを通して。") +
 s("[[2:These stories are often / sad and mysterious.]]", "これらの話はよく / 悲しくて神秘的だ。") +
 s("[[4:Moreover, / the actors move very slowly,]] / [[2:so a Noh play can take a long time / to perform.]]", "そのうえ、 / 役者はとてもゆっくり動く、 / だから能の劇は長い時間がかかることがある / 演じるのに。") +
 para("第3段落：狂言（kyogen）") +
 s("[[3:In contrast, / kyogen plays are funny and short.]]", "それに対して、 / 狂言の劇はおもしろくて短い。") +
 s("[[3:The stories are / about people's daily lives.]]", "話は / 人々の毎日の生活についてだ。") +
 s("The actors wear interesting costumes / [[4:and don't use masks.]]", "役者はおもしろい衣装を着て、 / 面は使わない。") +
 s("There are a lot of conversations, / [[3:and they overact / to make the audience laugh.]]", "会話がたくさんあり、 / 彼らは大げさに演じる / 観客を笑わせるために。") +
 s("Unlike serious Noh, / [[3:kyogen is a kind of comedy,]] / and the plays are easy to understand.", "まじめな能とはちがって、 / 狂言は一種の喜劇で、 / 劇はわかりやすい。") +
 para("第4段落：なぜいっしょに演じるのか") +
 s("Some people ask / [[4:why Noh and kyogen are performed / on the same stage.]]", "たずねる人もいる / なぜ能と狂言が演じられるのかと / 同じ舞台で。") +
 s("It is said that / because Noh is a serious play, / the audience may feel a little tired.", "～といわれている / 能はまじめな劇なので、 / 観客は少しつかれるかもしれない。") +
 s("Watching kyogen / helps them to feel excited.", "狂言を見ることは / 観客がわくわくするのを助ける。") +
 s("People enjoy / seeing both performances together.", "人々は楽しむ / 両方の上演をいっしょに見るのを。") +
 s("It's an important part / of Japanese culture.", "それは大切な一部だ / 日本の文化の。") +
 note("（注）costumes 衣装　audience 観客"))

K = tbl(["くらべる所", "能（Noh）", "狂言（kyogen）"], [
    ["ふんいき", "まじめ・悲しい・神秘的", "おもしろい（喜劇）"], ["話の中身", "ゆうれい・神・歴史上の英雄", "人々の毎日の生活"],
    ["面（mask）", "<b>つける</b>", "<b>つけない</b>（顔が見える）"], ["伝え方", "話さない。歌とおどり", "会話が多い。大げさな演技"], ["長さ", "<b>長い</b>（ゆっくり動く）", "<b>短い</b>"]])

q1 = qcard(1, "(1)", "", "能楽とは何か",
 prob("Nohgaku" + chl("ア　is played in a movie theater.", "イ　began in the year 650.", "ウ　has two types of plays.", "エ　is like art in a museum.")) +
 askline("第1段落。能楽 ＝ 能と狂言を<b>いっしょに</b>演じるプログラム。") +
 link(1, [("two types of plays", "2種類の劇", "Noh and kyogen … performed together", "能と狂言がいっしょに演じられる", "＝", "選択肢の言葉", "本文の言葉")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("ウ　has two types of plays.") +
 ox([("ア", "映画館で演じられる", "×", "一部", "at <b>special</b> theaters（特別な劇場）"),
     ("イ", "650年に始まった", "×", "時", "over 650 years <b>ago</b>（650年以上<b>前</b>）、室町時代"),
     ("ウ", "2種類の劇がある", "○", "○", "Noh and kyogen"),
     ("エ", "美術館の芸術のようだ", "×", "ない", "performing arts ＝ 舞台芸術")]) +
 miss("650 という数字だけで イ を選ばない。<b>years ago</b>（～年前）と <b>in the year</b>（～年に）はちがう。"))

q2 = qcard(2, "(2)", "", "能（Noh）の特ちょう",
 prob("Noh plays" + chl("ア　have funny costumes and actors without masks.", "イ　show the characters' feelings through singing.", "ウ　are always sad and make many people laugh.", "エ　are not usually as long as kyogen performances.")) +
 askline("第2段落。能と狂言のちがいを表にすると、すぐ見くらべられる。") + K +
 ans("イ　show the characters' feelings through singing.") +
 ox([("ア", "おかしな衣装で、役者は面をつけない", "×", "逆", "面をつけないのは狂言"),
     ("イ", "歌を通して登場人物の気持ちを表す", "○", "○", "tell their stories through singing and dancing"),
     ("ウ", "<b>いつも</b>悲しく、多くの人を笑わせる", "×", "一部", "笑わせるのは狂言。always とも書いていない（often）"),
     ("エ", "ふつう狂言ほど長くない", "×", "逆", "能は長い時間がかかる。短いのは狂言")]) +
 miss("not as long as ～ ＝「～<b>ほど長くない</b>」（＝～より短い）。「同じ長さではない」と訳さない。"))

q3 = qcard(3, "(3)", "", "狂言（kyogen）の特ちょう",
 prob("Kyogen plays" + chl("ア　are about mysteries.", "イ　take a long time.", "ウ　have funny stories.", "エ　have stories about gods.")) +
 askline("第3段落。In contrast（それに対して）の後ろが狂言の説明。") +
 link(3, [("have funny stories", "おもしろい話がある", "funny and short ／ a kind of comedy", "おもしろくて短い ／ 一種の喜劇", "＝", "選択肢の言葉", "本文の言葉")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("ウ　have funny stories.") +
 ox([("ア", "なぞ・神秘についてのものだ", "×", "逆", "mysterious なのは能"), ("イ", "長い時間がかかる", "×", "逆", "kyogen plays are funny and <b>short</b>"),
     ("ウ", "おもしろい話がある", "○", "○", "funny ／ comedy"), ("エ", "神についての話がある", "×", "逆", "神の話は能。狂言は毎日の生活")]) +
 miss("×の選択肢は全部「<b>能</b>の特ちょう」。どちらの説明かを取りちがえないようにする。"))

q4 = qcard(4, "(4)", "", "本文に書かれて「いない」ものをえらぶ",
 prob("The story did NOT say that" + chl("ア　Noh and kyogen are in the same performance.", "イ　in Noh, actors talk a lot and dance very hard.", "ウ　in kyogen, you can see the actors' faces.", "エ　it takes less time to see kyogen than Noh.")) +
 askline("<b>NOT</b> に注意。本文に<b>書いていないもの</b>が答え。書いてある3つを消す。") +
 ans("イ　in Noh, actors talk a lot and dance very hard.") +
 ox([("ア", "能と狂言は同じ公演の中にある", "×", "書いてある", "performed together ／ on the same stage"),
     ("イ", "能では、役者はたくさん話し、とてもはげしくおどる", "○", "書いていない", "They <b>don't talk</b> ／ move very <b>slowly</b>"),
     ("ウ", "狂言では、役者の顔が見える", "×", "書いてある", "don't use masks（面を使わない ＝ 顔が見える）"),
     ("エ", "狂言を見るほうが、能より時間がかからない", "×", "書いてある", "kyogen ＝ short ／ Noh ＝ a long time")],
    head=("", "選択肢の意味", "", "本文にあるか ／ 本文のどこ")) +
 miss("ウ の「顔が見える」は、そのままの言葉では出てこない。「面を使わない」の<b>言いかえ</b>だと気づく。"))

D2 = {"n": 2, "title": "長文読解（能と狂言）", "pt": "", "head": INTROL + ASK + W + P, "qs": [q1, q2, q3, q4]}
