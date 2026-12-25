# -*- coding: utf-8 -*-
from common import *

def s(en_, ja):
    return sl(en_, ja, label="")

ASK = asklist([
    (1, "The Everglades … に続くもの", "第1段落：どんな場所か", "(1)"),
    (2, "In the past … に続くもの", "第2段落：昔のようす", "(2)"),
    (3, "本文に<b>書かれていない</b>もの", "第3段落：開発と反対", "(3)"),
    (4, "Now, … に続くもの", "第4段落：国立公園になった今", "(4)"),
])

W = words([
    ("national park", "<b>ナ</b>ショナル <b>パ</b>ーク", "国立公園"), ("area", "<b>エ</b>アリア", "地域"),
    ("swamp", "ス<b>ワ</b>ンプ", "沼"), ("few people", "<b>フュ</b>ー <b>ピ</b>ープル", "ほとんど人が～ない"),
    ("support", "サ<b>ポ</b>ート", "支える"), ("environment", "イン<b>ヴァ</b>イロンメント", "環境"),
    ("Native Americans", "<b>ネ</b>イティヴ ア<b>メ</b>リカンズ", "アメリカ先住民"), ("translate", "トランス<b>レ</b>イト", "訳す"),
    ("century", "<b>セ</b>ンチュリィ", "世紀"), ("travel through ～", "ト<b>ラ</b>ヴェル ス<b>ル</b>ー", "～を通って進む"),
    ("developer", "ディ<b>ヴェ</b>ロパァ", "開発業者"), ("disagree with ～", "ディサグ<b>リ</b>ー", "～に反対する"),
    ("produce", "プロ<b>デュ</b>ース", "生み出す"), ("oxygen", "<b>ア</b>クスィヂェン", "酸素"),
    ("destroy", "ディスト<b>ロ</b>イ", "こわす"), ("president", "プ<b>レ</b>ズィデント", "大統領"),
    ("announce", "ア<b>ナ</b>ウンス", "発表する"), ("as well as ～", "アズ <b>ウェ</b>ル アズ", "～と同じように・～だけでなく"),
    ("attraction", "アト<b>ラ</b>クション", "人を引きつけるもの"), ("unique", "ユー<b>ニ</b>ーク", "めずらしい・独特の"),
])

P = passage("本文（エバーグレーズ国立公園）",
 para("第1段落：どんな場所か") +
 s("The Everglades National Park / is an area of land / in the south of Florida, America.", "エバーグレーズ国立公園は / 土地だ / アメリカのフロリダ州の南部にある。") +
 s("[[1:It is mostly swamp and rivers, / so few people live there.]]", "そこはほとんどが沼と川だ、 / だから住んでいる人はほとんどいない。") +
 s("[[1:It is an important place / which supports a healthy environment, / especially for the people of Florida.]]", "そこは大切な場所だ / 健康によい環境を支える、 / 特にフロリダの人びとにとって。") +
 para("第2段落：昔のようす") +
 s("[[2:Hundreds of years ago, / many Native Americans lived / in the Everglades.]]", "何百年も前、 / 多くのアメリカ先住民が住んでいた / エバーグレーズに。") +
 s("They had a different name for it: / <i>Pa-hay-Okee</i>. / Translated into English / it means 'Grassy Water'.", "彼らはそこを別の名前でよんでいた。 / パ・ヘイ・オキーだ。 / 英語に訳すと / 「草の生えた水」という意味だ。") +
 s("[[2:They traveled along the rivers / in small boats / and caught fish to eat.]]", "彼らは川にそって移動し / 小さな船で / 食べるための魚をとった。") +
 s("In the 18th century, / people from Europe came to the Everglades, / but their large boats / could not travel through the water.", "18世紀に、 / ヨーロッパから人びとがエバーグレーズに来た、 / でも彼らの大きな船は / その水の中を進めなかった。") +
 para("第3段落：開発と反対") +
 s("[[3:During the early 1900s, / land developers wanted to use the area / to build new houses,]] / [[3:but many local people disagreed / with the idea.]]", "1900年代のはじめ、 / 土地の開発業者はその地域を使いたがった / 新しい家を建てるために、 / でも地元の多くの人が反対した / その考えに。") +
 s("[[3:The Everglades has so many trees and plants / that produce a lot of oxygen (O<sub>2</sub>).]]", "エバーグレーズにはとても多くの木や植物がある / たくさんの酸素（O<sub>2</sub>）を生み出す。") +
 s("If the trees and plants were destroyed, / the air in Florida / would not be so clean.", "もし木や植物がこわされたら、 / フロリダの空気は / こんなにきれいではないだろう。") +
 para("第4段落：国立公園になった今") +
 s("In 1947, / President Harry Truman announced / that the area should become a National Park.", "1947年、 / ハリー・トルーマン大統領は発表した / その地域を国立公園にするべきだと。") +
 s("[[3:This means / nobody could use the land / for building houses or roads.]]", "これは意味する / だれもその土地を使えないことを / 家や道路を作るために。") +
 s("[[4:It is still an important area / for local people, / as well as a big attraction for tourists.]]", "そこは今も大切な地域だ / 地元の人にとって、 / 観光客を大いに引きつける場所であるのと同じように。") +
 s("You can see unique plants and animals / in this special place, / which is like no other.", "めずらしい植物や動物を見られる / この特別な場所で、 / そこはほかのどことも似ていない。"))

q1 = qcard(1, "(1)", "", "どんな場所か",
 prob("本文の内容と一致するように、書き出しに続く最も適切なものを1つ選びなさい。<br>The Everglades" + chl("ア　is a popular place to live in Florida.", "イ　could not be made of swamps or rivers.", "ウ　helps to make a healthy environment.", "エ　are found in most states in America.")) +
 askline("第1段落。エバーグレーズは<b>どこ</b>にあり、<b>どんな役目</b>をしている？") +
 link(1, [("helps to make a healthy environment", "健康によい環境を作る助けをする", "supports a healthy environment", "健康によい環境を支える", "＝", "選択肢の言葉", "本文の言葉")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("ウ　helps to make a healthy environment.") +
 ox([("ア", "フロリダで住むのに人気の場所だ", "×", "逆", "<b>few</b> people live there（住む人はほとんどいない）"),
     ("イ", "沼や川でできているはずがない", "×", "逆", "It is mostly swamp and rivers"),
     ("ウ", "健康によい環境を作る助けをしている", "○", "○", "supports a healthy environment"),
     ("エ", "アメリカのほとんどの州にある", "×", "ない", "in the south of Florida（フロリダの南部）")]) +
 miss("<b>few</b> people は「少しの人がいる」ではなく「<b>ほとんどいない</b>」。a few（少しいる）と区別する。"))

q2 = qcard(2, "(2)", "", "昔のようす",
 prob("In the past" + chl("ア　Native Americans came from Europe.", "イ　the water had no grass in it, only fish.", "ウ　the rivers were large enough for European boats.", "エ　it was a good place for Native Americans to live.")) +
 askline("第2段落。<b>先住民</b>と<b>ヨーロッパの人</b>を分けて読む。") +
 tbl(["だれ", "船", "どうだった"], [
     [">アメリカ先住民", "small boats（小さな船）", "<b>多くの人が住み</b>、川を移動し、魚をとって食べた"],
     ["ヨーロッパの人（18世紀）", "large boats（大きな船）", "水の中を<b>進めなかった</b>"]]) +
 ans("エ　it was a good place for Native Americans to live.") +
 ox([("ア", "先住民はヨーロッパから来た", "×", "人", "ヨーロッパから来たのは別の人びと"),
     ("イ", "水の中に草はなく、魚だけだった", "×", "逆", "名前の意味は Grassy Water（草の生えた水）"),
     ("ウ", "川はヨーロッパの船にも十分大きかった", "×", "逆", "could not travel through the water"),
     ("エ", "先住民が住むのによい場所だった", "○", "○", "many Native Americans lived … caught fish to eat")]) +
 miss("「よい場所」と本文に書いていなくても、<b>多くの人が住み、食べ物（魚）もとれた</b>ことから読み取る。"))

q3 = qcard(3, "(3)", "", "本文に書かれていないもの",
 prob("The story did NOT say," + chl("ア　houses must be built in the Everglades.", "イ　developers had to stop using the land.", "ウ　local people wanted to protect the area.", "エ　the Everglades helps to improve air quality.")) +
 askline("<b>NOT</b> に注意。本文に<b>書かれていない</b>ものを選ぶ → 書かれているもの3つを消す。") +
 ans("ア　houses must be built in the Everglades.") +
 ox([("ア", "エバーグレーズに家を建てなければならない", "○", "答え", "業者は建て<b>たがった</b>だけ。「建てなければならない」とは書いていない"),
     ("イ", "開発業者は土地を使うのをやめなければならなかった", "×", "本文にある", "nobody could use the land for building houses or roads"),
     ("ウ", "地元の人はその地域を守りたかった", "×", "本文にある", "many local people disagreed with the idea"),
     ("エ", "エバーグレーズは空気をきれいにするのに役立つ", "×", "本文にある", "produce a lot of oxygen ／ the air … clean")], head=("", "選択肢の意味", "", "本文")) +
 miss("want to ～（～したい）と must ～（～しなければならない）はちがう。NOT の問題は、○×が<b>ふだんと逆</b>。"))

q4 = qcard(4, "(4)", "", "国立公園になった今",
 prob("Now," + chl("ア　many houses and roads are built there.", "イ　the Everglades is a popular place to visit.", "ウ　Harry Truman wants to see unique animals.", "エ　it is just like any other place in America.")) +
 askline("第4段落。国立公園になって、今はどんな場所？") +
 link(4, [("a popular place to visit", "訪れるのに人気の場所", "a big attraction for tourists", "観光客を大いに引きつける場所", "＝", "選択肢の言葉", "本文の言葉")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("イ　the Everglades is a popular place to visit.") +
 ox([("ア", "多くの家や道路がそこに作られている", "×", "逆", "nobody could use the land for building houses or roads"),
     ("イ", "エバーグレーズは訪れるのに人気の場所だ", "○", "○", "a big attraction for tourists"),
     ("ウ", "ハリー・トルーマンはめずらしい動物を見たがっている", "×", "ない", "1947年に国立公園にすると発表した人"),
     ("エ", "アメリカのほかのどの場所ともそっくりだ", "×", "逆", "like <b>no</b> other（ほかのどことも似ていない）")]) +
 miss("(1)の ア「<b>住む</b>のに人気」は×、(4)の イ「<b>訪れる</b>のに人気」は○。live と visit のちがいを見落とさない。"))

D2 = {"n": 2, "title": "長文読解（エバーグレーズ国立公園）", "pt": "", "head": INTROL + ASK + W + P, "qs": [q1, q2, q3, q4]}
