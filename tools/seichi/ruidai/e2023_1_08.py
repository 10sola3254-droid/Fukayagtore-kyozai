# -*- coding: utf-8 -*-
# 類題プリント 2023年度 第1回 英語 大問H（長文読解：物語）
from etool import *

META = EMETA(2023, 1, "H", "長文読解（物語）")
U = "長文読解"

QA1 = QA(1, "do that・do so は「前の文の動詞のかたまり」", "前の文の want to 〜・try to 〜 に印",
         PSG("", ["Taku wanted to swim across the river. His father told him <u>not to do that</u> because the water was too fast."]),
         [("", "下線部 do that の内容として最も適切なものを選びなさい。" + CH("川を泳いでわたること", "川で魚をつること", "父と話すこと", "水を飲むこと", cols=2))], space=8)
AA1 = AP(U, "A 型の確認①", "do that は前の文の動詞のかたまり", "do that の内容", "①",
  [("前の文の動詞のかたまり", "Taku wanted **to swim across the river**.（川を泳いでわたりたかった）"),
   ("入れてたしかめる", "父は（川を泳いでわたること）をしないように言った。水の流れが速すぎたから → 意味が通る。")],
  miss=[("「川」だけで②を選ぶ", "do that ＝ 動詞をふくむ「〜すること」")])

QA2 = QA(2, "空所の形容詞は「あとの文の説明」で決める", "空所のあとの文がヒント",
         PSG("", ["After the party, the room was very ( 　 ). Everyone went home, and I could hear only the clock."]),
         [("", "( 　 )に入る語を選びなさい。" + CH("busy", "quiet", "loud", "hot", cols=4))], space=8)
AA2 = AP(U, "A 型の確認②", "空所の形容詞は後ろの説明から", "パーティーのあとの部屋", "②　quiet",
  [("後ろの文を見る", "みんな帰った・**時計の音しか聞こえない** → とても**静かな**。"),
   ("型", "空所に形容詞が入るときは、すぐあとの文が「どんな様子か」をくわしく説明していることが多い。")],
  miss=[("「パーティー」から busy・loud を選ぶ", "パーティーの**あと**の様子")])

PASS = PSG("", [
 "Lily lived with her parents and her old dog, Max, in a small town near the mountains. One night in July, there was a big storm. "
 "Max was afraid of thunder, and he ran out of the house. In the morning, he was gone.",
 "Lily wanted to make posters with Max's picture and put them up around the town. Her parents agreed to help her (ア) <u>do that</u>. "
 "They made fifty posters and put them on walls and in shops. ",
 "A week passed, and nobody called. The house was very ( イ ) without Max. Lily didn't hear his happy barking in the morning anymore. "
 "Then Lily had an idea. She asked her father ( ウ ), because Max loved walking on a trail there every Sunday. "
 "\"It's too far for an old dog,\" her father said. But he saw Lily's face and said, \"OK. Let's go.\" "
 "Before they left, he called the police for help, but (エ) <u>the police did not come</u>. "
 "They were very busy because the storm had broken many roads and houses.",
 "On the mountain, they walked for hours and called Max's name again and again. Near an old hut, an old couple came out of their house. "
 "(オ) <u>They</u> said that they had given water to a brown dog the day before, but he ran into the forest. "
 "Lily and her father walked into the forest. Soon, Lily heard a weak bark. Max was lying under a tree. His leg was hurt, and he was very thin, but he was alive.",
 "Lily held Max in her arms and cried. Max licked her face. That night, Max slept next to Lily's bed again. "
 "\"I knew you would wait for me,\" Lily said to him."],
 note="〔注〕thunder かみなり／poster ポスター／put up はる／bark ほえ声・ほえる／trail 山道／hut 小屋／couple 夫婦／lie 横たわる／lick なめる")
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS
items = [
 RQ(U, "(1)", "下線部(ア) do that の内容", "下線部(ア)を具体的に説明したものとして、最も適切なものを選びなさい。",
    ["新しい犬をさがすこと。", "マックスの写真を入れたポスターを作り、町にはること。", "警察に電話すること。", "山へ行くこと。"], 2,
    "前の文：Lily wanted **to make posters with Max's picture and put them up around the town**. → 両親はそれを手伝うことに同意した。",
    [("", "書いていない"), ("", "○ 前の文の want to 〜"), ("", "第3段落の話"), ("", "第3段落の話")], cont=False, pos=3),
 RQ(U, "(2)", "空所(イ)", "空欄( イ )に入る最も適切な語を選びなさい。", ["quiet", "crowded", "lively", "bright"], 1,
    "すぐあと：マックスの**楽しそうなほえ声がもう聞こえない** → マックスがいない家は**静か**。",
    [("静かな", "○"), ("混んでいる", "合わない"), ("にぎやかな", "反対"), ("明るい", "音の話と合わない")], cols=4, pos=4),
 RQ(U, "(3)", "空所(ウ)", "空欄( ウ )に入る最も適切な語句を選びなさい。",
    ["to buy a new dog", "to make more posters", "to take her to the mountain", "to call the police"], 3,
    "すぐあと：**because Max loved walking on a trail there**（マックスはそこの山道を歩くのが好きだったから）→ there ＝ 山。父の It's too far（遠すぎる）・OK. Let's go. とも合う。",
    [("", "書いていない"), ("", "there と合わない"), ("", "○ 山へ連れて行って"), ("", "there と合わない")], cols=1, pos=2),
 RQ(U, "(4)", "警察が来なかった理由", "下線部(エ)の理由として、最も適切なものを選びなさい。",
    ["警察は犬をさがす仕事をしないから。", "あらしでこわれた道や家のことでとても忙しかったから。", "ポスターがあればすぐ見つかると思ったから。", "リリーの家が遠かったから。"], 2,
    "すぐあとの文：They were very busy **because the storm had broken many roads and houses**.",
    [("", "書いていない"), ("", "○ すぐあとの文"), ("", "書いていない"), ("", "書いていない")], pos=1),
 RQ(U, "(5)", "下線部(オ) They が指すもの", "下線部(オ) They が指すものとして、最も適切な語(句)を選びなさい。",
    ["Lily and her father", "the police", "the posters", "an old couple"], 4,
    "すぐ前の文：**an old couple** came out of their house. → 「その夫婦は、きのう茶色の犬に水をあげたと言った」。",
    [("", "2人は話を聞いている側"), ("", "警察は来なかった"), ("", "ポスターは話さない"), ("", "○ すぐ前の文の複数の人")], cols=2),
 RQ(U, "(6)", "本文と一致するもの", "本文の内容と一致するものとして、最も適切なものを選びなさい。",
    ["Many people called Lily after they saw the posters.", "Max ran out of the house because he was afraid of thunder.",
     "Lily's mother went to the mountain with Lily.", "The police found Max near the old hut."], 2,
    "第1段落：Max was **afraid of thunder**, and he **ran out of the house**.",
    [("ポスターを見て多くの人が電話した", "nobody called → 反対"), ("かみなりがこわくて家を飛び出した", "○ 第1段落"), ("母が山へ行った", "father と行った"), ("警察が見つけた", "リリーが見つけた")], pos=1),
]
JP = ["リリーは山の近くの小さな町で、両親と年老いた犬のマックスとくらしていた。7月のある夜、大きなあらしが来た。マックスはかみなりがこわくて、家から飛び出した。朝になると、マックスはいなくなっていた。",
      "リリーはマックスの写真を入れたポスターを作って、町のあちこちにはりたかった。両親はそれを手伝うことにした。3人は50枚のポスターを作り、かべや店にはった。",
      "1週間がすぎたが、だれからも電話はなかった。マックスのいない家はとても静かだった。リリーは朝、マックスの楽しそうなほえ声をもう聞くことはなかった。そのとき、リリーはあることを思いついた。父に山へ連れて行ってほしいとたのんだのだ。マックスは毎週日曜日、そこの山道を歩くのが大好きだったからだ。「年をとった犬には遠すぎるよ」と父は言った。でもリリーの顔を見て、「わかった。行こう」と言った。出かける前に父は警察に助けをたのんだが、警察は来なかった。あらしで多くの道や家がこわれ、とても忙しかったのだ。",
      "山で、2人は何時間も歩き、何度もマックスの名前を呼んだ。古い小屋の近くで、年配の夫婦が家から出てきた。夫婦は、きのう茶色の犬に水をあげたけれど、その犬は森の中へ走っていってしまったと言った。リリーと父は森へ入っていった。まもなく、リリーは弱いほえ声を聞いた。マックスが木の下に横たわっていた。足をけがしていて、とてもやせていたが、生きていた。",
      "リリーはマックスをだきしめて泣いた。マックスはリリーの顔をなめた。その夜、マックスはまたリリーのベッドのとなりでねむった。「待っていてくれるってわかってたよ」とリリーはマックスに言った。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（物語）", LEAD, items, JP, None)
