# -*- coding: utf-8 -*-
from common import *

def s(en_, ja):
    return sl(en_, ja, label="")

ASK = asklist([
    (1, "Buckingham Palace is … に続くもの", "第1段落：どんな建物か", "(1)"),
    (2, "本文に<b>書かれていない</b>もの", "第2段落：建物の歴史", "(2)"),
    (3, "The palace … に続くもの", "第3段落：部屋の数", "(3)"),
    (4, "Now, … に続くもの", "第4段落：今の宮殿", "(4)"),
])

W = words([
    ("palace", "<b>パ</b>レス", "宮殿"), ("one of the most ～", "<b>ワ</b>ン オヴ", "最も～なものの1つ"),
    ("architecture", "<b>ア</b>ーキテクチャ", "建築"), ("the United Kingdom", "ユ<b>ナ</b>イティド <b>キ</b>ングダム", "イギリス"),
    ("be known as ～", "<b>ノ</b>ウン", "～として知られる"), ("at first", "アト <b>ファ</b>ースト", "はじめは"),
    ("royal", "<b>ロ</b>イアル", "王の・王室の"), ("design", "ディ<b>ザ</b>イン", "設計する"),
    ("century", "<b>セ</b>ンチュリィ", "世紀（100年）"), ("its own ～", "イッツ <b>オ</b>ウン", "それ専用の～"),
    ("in total", "イン <b>ト</b>ウタル", "全部で"), ("be held", "<b>ヘ</b>ルド", "開かれる"),
    ("leader", "<b>リ</b>ーダァ", "指導者"), ("more than ～", "モア <b>ザ</b>ン", "～より多く"),
    ("look after ～", "<b>ル</b>ック <b>ア</b>フタァ", "～の世話をする"), ("public", "<b>パ</b>ブリック", "一般の人びとの"),
    ("crowded", "ク<b>ラ</b>ウディド", "こんでいる"), ("complete", "コンプ<b>リ</b>ート", "終える"),
])

P = passage("本文（バッキンガム宮殿）",
 para("第1段落：どんな建物か") +
 s("[[1:Buckingham Palace is / one of the most famous buildings / in the world.]]", "バッキンガム宮殿は / 最も有名な建物の1つだ / 世界で。") +
 s("It is in London, / and it has interesting architecture.", "それはロンドンにあり、 / おもしろい建築（つくり）をしている。") +
 s("It is also the home / of the King and Queen of the United Kingdom.", "それは家でもある / イギリスの国王と王妃の。") +
 para("第2段落：建物の歴史") +
 s("[[2:Built in 1703, / Buckingham Palace was known / as Buckingham House / at first.]]", "1703年に建てられ、 / バッキンガム宮殿は知られていた / バッキンガム・ハウスとして / はじめは。") +
 s("At that time, / it was not a royal building.", "そのころ、 / それは王室の建物ではなかった。") +
 s("That changed / when King George III bought it / in 1761, / but he didn't live there.", "それが変わった / 国王ジョージ3世がそれを買ったときに / 1761年に、 / でも彼はそこに住まなかった。") +
 s("Today's palace was designed / by John Nash / in the early 19th century.", "今の宮殿は設計された / ジョン・ナッシュによって / 19世紀のはじめに。") +
 s("In 1837, / Queen Victoria was the first queen / to make it her home.", "1837年、 / ヴィクトリア女王は最初の女王になった / そこを自分の家にした。") +
 para("第3段落：小さな町のような宮殿") +
 s("The palace is like a small town.", "宮殿は小さな町のようだ。") +
 s("It has its own police station, post office, movie theater, pool, and tennis court.", "専用の警察署、郵便局、映画館、プール、テニスコートがある。") +
 s("[[3:In total, / Buckingham Palace has 775 rooms.]]", "全部で、 / バッキンガム宮殿には775の部屋がある。") +
 s("[[3:It has 78 bathrooms / and 19 state rooms.]]", "78の浴室と / 19の公式の間（State rooms）がある。") +
 s("State rooms are the famous rooms / we often see in pictures.", "公式の間は有名な部屋だ / 私たちが写真でよく見る。") +
 s("Important events are held there, / sometimes with world leaders.", "大切な行事がそこで開かれる、 / ときには世界の指導者たちと。") +
 para("第4段落：今の宮殿") +
 s("[[4:Now, / more than one thousand people / work at the palace.]]", "今、 / 1,000人より多くの人が / 宮殿で働いている。") +
 s("Some of the jobs are very strange.", "仕事の中には、とても変わったものもある。") +
 s("[[4:There is a special person / who looks after the palace's 350 clocks.]]", "特別な人が1人いる / 宮殿の350個の時計の世話をする。") +
 s("[[4:From late July to late September, / when the King and Queen are on holiday, / the state rooms are open / to public tours.]]", "7月の終わりから9月の終わりまで、 / 国王と王妃が休暇のとき、 / 公式の間は開かれる / 一般の見学ツアーに。") +
 s("[[4:However, / it is often crowded, / and it takes three hours / to complete the visit.]]", "しかし、 / よくこんでいて、 / 3時間かかる / 見学を終えるのに。"))

q1 = qcard(1, "(1)", "", "どんな建物か",
 prob("本文の内容と一致するように、書き出しに続く最も適切なものを1つ選びなさい。<br>Buckingham Palace is" + chl("ア　the most famous building in the world.", "イ　not famous for its interesting architecture.", "ウ　one of many famous buildings in the world.", "エ　famous because it is in London city.")) +
 askline("第1段落の1文目。<b>one of ～</b>（～の1つ）があるかないかで意味が変わる。") +
 link(1, [("one of many famous buildings", "たくさんある有名な建物の1つ", "one of the most famous buildings", "最も有名な建物の1つ", "＝", "選択肢の言葉", "本文の言葉")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("ウ　one of many famous buildings in the world.") +
 ox([("ア", "世界で<b>いちばん</b>有名な建物だ", "×", "言いすぎ", "one of がない。「いちばん」とは書かれていない"),
     ("イ", "おもしろい建築で有名ではない", "×", "逆", "it has interesting architecture"),
     ("ウ", "世界の多くの有名な建物の1つだ", "○", "○", "one of the most famous buildings"),
     ("エ", "ロンドンにあるから有名だ", "×", "ない", "ロンドンにあるとは書いてあるが、<b>理由</b>ではない")]) +
 miss("ア と ウ のちがいは one of だけ。<b>one of the ＋ 最上級 ＋ 複数形</b> ＝「最も～なものの<b>1つ</b>」。"))

q2 = qcard(2, "(2)", "", "本文に書かれていないもの",
 prob("The story did NOT say," + chl("ア　Buckingham Palace has always been called Buckingham Palace.", "イ　King George III bought the building in the 18th century.", "ウ　Queen Victoria was the first queen to live in the palace.", "エ　Mr. Nash designed Buckingham Palace as we see it today.")) +
 askline("<b>NOT</b> に注意。本文に<b>書かれていない</b>ものを選ぶ → 書かれているもの3つを消す。") +
 tbl(["年", "できごと", "合う選択肢"], [
     ["1703年", "建てられた。はじめの名前は <b>Buckingham House</b>", "ア とちがう"],
     ["1761年", "国王ジョージ3世が買った（1701〜1800年＝<b>18世紀</b>）", "イ ○"],
     ["19世紀はじめ", "ジョン・ナッシュが今の宮殿を設計した", "エ ○"],
     ["1837年", "ヴィクトリア女王が、住んだ最初の女王になった", "ウ ○"]]) +
 ans("ア　Buckingham Palace has always been called Buckingham Palace.") +
 ox([("ア", "ずっとバッキンガム宮殿とよばれてきた", "○", "答え", "はじめは Buckingham <b>House</b> → 本文と合わない"),
     ("イ", "ジョージ3世が18世紀に買った", "×", "本文にある", "bought it in 1761"),
     ("ウ", "ヴィクトリア女王が宮殿に住んだ最初の女王", "×", "本文にある", "the first queen to make it her home"),
     ("エ", "ナッシュ氏が今の形の宮殿を設計した", "×", "本文にある", "Today's palace was designed by John Nash")], head=("", "選択肢の意味", "", "", "本文")) +
 miss("1761年は「17」世紀ではない。<b>世紀 ＝ 上2けた ＋ 1</b>（1761年 → 18世紀、1837年 → 19世紀）。"))

q3 = qcard(3, "(3)", "", "部屋の数",
 prob("The palace" + chl("ア　has exactly 872 rooms in total.", "イ　has more rooms than a small town.", "ウ　has pictures of famous state rooms.", "エ　has almost 80 bathrooms.")) +
 askline("第3段落の数字を整理する。<b>In total</b>（全部で）がついている数はどれ？") +
 tbl(["本文", "数", "意味"], [
     [">In total … 775 rooms", "<b>775</b>", "部屋は<b>全部で</b>775"],
     [">78 bathrooms", "<b>78</b>", "775のうち、浴室が78（<b>ほぼ80</b>）"],
     ["19 state rooms", "19", "775のうち、公式の間が19"]]) +
 ans("エ　has almost 80 bathrooms.") +
 ox([("ア", "全部でちょうど872の部屋がある", "×", "数", "775＋78＋19＝872 と<b>たしてはいけない</b>。775 が全部の数"),
     ("イ", "小さな町より多くの部屋がある", "×", "ない", "like a small town（小さな町の<b>ようだ</b>）と言っているだけ"),
     ("ウ", "有名な公式の間の写真がある", "×", "ない", "写真で<b>よく見る</b>部屋、という意味"),
     ("エ", "ほぼ80の浴室がある", "○", "○", "78 bathrooms")]) +
 miss("almost ＝「ほとんど・もう少しで」。almost 80 は 80 に少し足りない数（78・79）。"))

q4 = qcard(4, "(4)", "", "今の宮殿",
 prob("Now," + chl("ア　the King and Queen are late for their holiday.", "イ　almost one thousand people work at the palace.", "ウ　350 people look after the palace clocks.", "エ　palace tours are popular and take time to complete.")) +
 askline("第4段落。<b>more than</b>（～より多く）と <b>almost</b>（もう少しで）のちがい、350 が<b>何の数</b>かに注意。") +
 link(4, [("popular", "人気がある", "it is often crowded", "よくこんでいる", "＝", "選択肢の言葉", "本文の言葉"),
          ("take time to complete", "終えるのに時間がかかる", "it takes three hours to complete the visit", "見学を終えるのに3時間かかる", "＝", "", "")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("エ　palace tours are popular and take time to complete.") +
 ox([("ア", "国王と王妃は休暇におくれている", "×", "一部", "<b>late</b> July（7月の<b>終わり</b>）の late を使ったひっかけ"),
     ("イ", "もう少しで1,000人の人が働いている", "×", "逆", "<b>more than</b> one thousand（1,000人<b>より多い</b>）"),
     ("ウ", "350人が時計の世話をしている", "×", "数", "350 は<b>時計</b>の数。世話をするのは a special person（1人）"),
     ("エ", "宮殿のツアーは人気があり、終えるのに時間がかかる", "○", "○", "often crowded ／ three hours")]) +
 miss("「人気がある」と本文に書いていなくても、<b>こんでいる</b>＝人がたくさん来る＝人気がある、と言いかえている。"))

D2 = {"n": 2, "title": "長文読解（バッキンガム宮殿）", "pt": "", "head": INTROL + ASK + W + P, "qs": [q1, q2, q3, q4]}
