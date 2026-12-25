# -*- coding: utf-8 -*-
from common import *

def s(en_, ja):
    return sl(en_, ja, label="")

ASK = asklist([
    (1, "Edinburgh Castle … に続くもの", "第1段落：城の歴史", "(1)"),
    (2, "To enter the castle, … に続くもの", "第2段落：入場料", "(2)"),
    (3, "Mons Meg … に続くもの", "第3段落：1時の大砲", "(3)"),
    (4, "本文に<b>書かれていない</b>もの", "第4段落：城への道と観光客", "(4)"),
])

W = words([
    ("capital city", "<b>キャ</b>ピタル <b>スィ</b>ティ", "首都"), ("castle", "<b>キャ</b>スル", "城"),
    ("Scottish", "ス<b>カ</b>ティッシュ", "スコットランドの"), ("war", "<b>ウォ</b>ー", "戦争"),
    ("rebuild", "リー<b>ビ</b>ルド", "建て直す（過去分詞 rebuilt）"), ("improve", "インプ<b>ル</b>ーヴ", "よくする"),
    ("tourist", "<b>トゥ</b>アリスト", "観光客"), ("million", "<b>ミ</b>リオン", "100万"),
    ("hill", "<b>ヒ</b>ル", "丘"), ("cost", "<b>コ</b>スト", "（お金が）かかる"),
    ("enter", "<b>エ</b>ンタァ", "入る"), ("free", "フ<b>リ</b>ー", "無料の"),
    ("gun", "<b>ガ</b>ン", "大砲"), ("loud noise", "<b>ラ</b>ウド <b>ノ</b>イズ", "大きな音"),
    ("queen", "ク<b>ウィ</b>ーン", "女王"), ("tradition", "トラ<b>ディ</b>ション", "伝統"),
    ("continue", "コン<b>ティ</b>ニュー", "続く"), ("although ～", "オール<b>ゾ</b>ウ", "～だけれども"),
    ("visitor", "<b>ヴィ</b>ズィタァ", "訪れる人"), ("dish", "<b>ディ</b>ッシュ", "料理"),
])

P = passage("本文（エディンバラ城）",
 para("第1段落：城の歴史") +
 s("In the center of Edinburgh, / Scotland's capital city, / there is a large castle.", "エディンバラの中心に、 / スコットランドの首都の、 / 大きな城がある。") +
 s("[[1:It is called Edinburgh Castle, / and the Scottish people started to build it / over 900 years ago.]]", "それはエディンバラ城とよばれ、 / スコットランドの人びとが建て始めた / 900年以上前に。") +
 s("[[1:Many wars happened there, / and some parts of it / have been rebuilt and improved.]]", "多くの戦争がそこで起こり、 / その一部は / 建て直され、よくされてきた。") +
 s("[[4:Now, / it is popular with tourists, / and over one million people / visit it every year.]]", "今、 / それは観光客に人気があり、 / 100万人をこえる人が / 毎年訪れる。") +
 para("第2段落：入場料") +
 s("The castle is on a hill, / so you can see it / from anywhere in the city.", "城は丘の上にある、 / だから見える / 市内のどこからでも。") +
 s("[[2:It costs ¥3,000 / to enter the castle, / but on some special holidays, / it is free.]]", "3,000円かかる / 城に入るには、 / でも特別な祝日には、 / 無料だ。") +
 s("There is so much to see and do / at the castle / that people want to go / again and again.", "見るものやすることがとても多いので / 城には / 人びとは行きたくなる / 何度も。") +
 para("第3段落：1時の大砲") +
 s("One of the most important things at the castle / is the 'one o'clock gun'.", "城で最も大切なものの1つは / 「1時の大砲」だ。") +
 s("[[3:It is a large gun / that makes a loud noise / at one o'clock in the afternoon / every day.]]", "それは大きな大砲だ / 大きな音を出す / 午後1時に / 毎日。") +
 s("It is called Mons Meg, / which was the name / of an old queen of Scotland.", "それはモンス・メグとよばれている、 / それは名前だった / スコットランドの昔の女王の。") +
 s("When people in the city hear it, / they will know / what time it is.", "市内の人はそれを聞くと、 / わかる / 今何時なのかが。") +
 s("[[3:It is a very old tradition / which still continues today, / although most people have watches and smartphones.]]", "それはとても古い伝統だ / 今も続いている、 / ほとんどの人が腕時計やスマートフォンを持っているけれども。") +
 para("第4段落：城への道と観光客") +
 s("[[4:The road to the castle / is called the Royal Mile,]] / and there are many shops and restaurants / for people to enjoy.", "城への道は / ロイヤル・マイルとよばれ、 / たくさんの店やレストランがある / 人びとが楽しめる。") +
 s("[[4:Visitors from around the world / come to the city / to see the beautiful castle, / and to eat traditional Scottish dishes / like haggis.]]", "世界中から訪れる人が / この街に来る / 美しい城を見るために、 / そしてスコットランドの伝統料理を食べるために / ハギスのような。") +
 s("[[4:The UK has many castles, / but Edinburgh Castle is one of the best.]]", "イギリスにはたくさんの城がある、 / でもエディンバラ城は最もすばらしいものの1つだ。"))

q1 = qcard(1, "(1)", "", "城の歴史",
 prob("本文の内容と一致するように、書き出しに続く最も適切なものを1つ選びなさい。<br>Edinburgh Castle" + chl("ア　is not open for tourists these days.", "イ　has changed over 900 years.", "ウ　was built by one million people.", "エ　has never been part of a war.")) +
 askline("第1段落。<b>900年</b>と<b>100万人</b>はそれぞれ何の数字？") +
 link(1, [("has changed", "変わってきた", "have been rebuilt and improved", "建て直され、よくされてきた", "＝", "選択肢の言葉", "本文の言葉")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("イ　has changed over 900 years.") +
 ox([("ア", "このごろは観光客に公開されていない", "×", "逆", "popular with tourists（観光客に人気）"),
     ("イ", "900年以上の間に変わってきた", "○", "○", "over 900 years ago ／ rebuilt and improved"),
     ("ウ", "100万人によって建てられた", "×", "数", "100万人は毎年<b>訪れる</b>人の数"),
     ("エ", "一度も戦争にまきこまれたことがない", "×", "逆", "Many wars happened there.")]) +
 miss("「変わった」と本文に書いていなくても、<b>建て直した・よくした</b>＝変わった、と言いかえている。"))

q2 = qcard(2, "(2)", "", "入場料",
 prob("To enter the castle," + chl("ア　visitors do not have to pay ¥3,000 on a special holiday.", "イ　visitors never have to pay because it's always a special holiday.", "ウ　visitors have to pay some extra money on special holidays.", "エ　visitors have to pay ¥3,000 especially on special holidays.")) +
 askline("入場料の決まりを、<b>ふつうの日</b>と<b>特別な祝日</b>に分ける。") +
 tbl(["いつ", "入場料"], [["ふつうの日", "¥3,000"], [">特別な祝日（some special holidays）", "<b>free ＝ 無料</b>（はらわなくてよい）"]]) +
 link(2, [("do not have to pay", "はらわなくてよい", "it is free", "無料だ", "＝", "選択肢の言葉", "本文の言葉")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("ア　visitors do not have to pay ¥3,000 on a special holiday.") +
 ox([("ア", "特別な祝日には3,000円をはらわなくてよい", "○", "○", "on some special holidays, it is free"),
     ("イ", "いつも特別な祝日なので、決してはらわなくてよい", "×", "言いすぎ", "always ではなく <b>some</b>（いくつかの）祝日だけ"),
     ("ウ", "特別な祝日には追加のお金をはらう", "×", "逆", "無料になる"),
     ("エ", "特に特別な祝日には3,000円をはらう", "×", "逆", "無料になる")]) +
 miss("free は「自由な・ひまな」のほかに「<b>無料の</b>」。don't have to ～ ＝「～しなくてよい」。"))

q3 = qcard(3, "(3)", "", "1時の大砲（モンス・メグ）",
 prob("Mons Meg" + chl("ア　is not used now because we have smartphones.", "イ　is the oldest gun of the queen of Scotland.", "ウ　is a gun that is only used in the morning.", "エ　is a gun that makes a loud noise every day.")) +
 askline("第3段落。大砲は<b>いつ</b>音を出す？　<b>今も</b>続いている？") +
 ans("エ　is a gun that makes a loud noise every day.") +
 ox([("ア", "スマートフォンがあるので今は使われていない", "×", "逆", "still continues today（今も続いている）"),
     ("イ", "スコットランドの女王のいちばん古い大砲だ", "×", "ない", "女王の<b>名前</b>がついているだけ"),
     ("ウ", "午前中だけ使われる大砲だ", "×", "時", "at one o'clock <b>in the afternoon</b>（午後1時）"),
     ("エ", "毎日大きな音を出す大砲だ", "○", "○", "makes a loud noise … every day")]) +
 miss("ア は本文の smartphones を使ったひっかけ。<b>although</b> ～（～だけれども）の文は「スマホがある<b>けれど</b>、今も続いている」という意味。"))

q4 = qcard(4, "(4)", "", "本文に書かれていないもの",
 prob("The passage did NOT say" + chl("ア　Edinburgh Castle is a good example of a British castle.", "イ　the castle is at the end of the Royal Mile.", "ウ　tourists only come to Edinburgh to eat haggis.", "エ　the castle is popular with people from different countries.")) +
 askline("<b>NOT</b> に注意。本文に<b>書かれていない</b>ものを選ぶ → 書かれているもの3つを消す。") +
 ans("ウ　tourists only come to Edinburgh to eat haggis.") +
 ox([("ア", "エディンバラ城はイギリスの城のよい例だ", "×", "本文にある", "The UK has many castles, but Edinburgh Castle is one of the best."),
     ("イ", "城はロイヤル・マイルの先にある", "×", "本文にある", "The road to the castle is called the Royal Mile"),
     ("ウ", "観光客はハギスを食べるためだけに来る", "○", "答え", "<b>城を見るため</b>と料理を食べるための2つ。only ではない"),
     ("エ", "城はいろいろな国の人に人気がある", "×", "本文にある", "Visitors from around the world")], head=("", "選択肢の意味", "", "本文")) +
 miss("NOT の問題は、○×が<b>ふだんと逆</b>。本文と合わないものが答えになる。only（～だけ）の入った選択肢は言いすぎのことが多い。"))

D2 = {"n": 2, "title": "長文読解（エディンバラ城）", "pt": "", "head": INTROL + ASK + W + P, "qs": [q1, q2, q3, q4]}
