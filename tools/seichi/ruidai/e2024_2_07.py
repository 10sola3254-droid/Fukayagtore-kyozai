# -*- coding: utf-8 -*-
# 類題プリント 2024年度 第2回 英語 大問G（長文読解：人物の話）
from etool import *

META = EMETA(2024, 2, "G", "長文読解（人物の話）")
U = "長文読解"

QA1 = QA(1, "「そのとき起こったこと」は時の言葉でくぎる", "when・then・suddenly に印",
         PSG("", ["Yesterday I was reading in the library. Suddenly, the lights went out. Some children started to cry, "
                  "and a librarian came with a flashlight. Then the lights came back."]),
         [("", "明かりが消えたときに起こったこととして<b>当てはまらないもの</b>を選びなさい。" + CH("子どもが泣き出した", "図書館の人が懐中電灯を持って来た", "みんなで外に出た", "そのあと明かりがもどった", cols=2))], space=8)
AA1 = AP(U, "A 型の確認①", "時の言葉でくぎって○×", "明かりが消えたときのこと", "③",
  [("時の流れを書き出す", TABLE(["順", "本文", "選択肢"], [["1", "Suddenly, the lights went out.", "（きっかけ）"], ["2", "Some children started to cry", "① ○"],
                                                       ["3", "a librarian came with a flashlight", "② ○"], ["4", "Then the lights came back.", "④ ○"]])),
   ("のこり", "③「外に出た」は書いていない → 答え。")],
  miss=[("ありそうなことを○にする", "本文に書いてあることだけが○")])

QA2 = QA(2, "「気持ち」は せりふ と 行動 から", "気持ちの言葉・表情に印",
         PSG("", ["When Lisa got her test back, she looked at it for a long time. Then she smiled and said, \"I did it! All my hard work was worth it.\""]),
         [("", "このときの Lisa の気持ちとして最も適切なものを選びなさい。" + CH("がっかりした", "うれしく、努力してよかったと思った", "おこっていた", "ねむかった", cols=2))], space=8)
AA2 = AP(U, "A 型の確認②", "気持ちはせりふと行動から", "テストを返されたときの Lisa", "②",
  [("手がかりを集める", TABLE(["本文", "わかること"], [["she **smiled**", "うれしい"], ["\"**I did it!**\"", "やった！"], ["hard work was **worth it**", "努力したかいがあった"]]))],
  miss=[("「長い間見ていた」だけで①にする", "そのあとの smiled・I did it! まで読む")])

PASS = PSG("", [
 "Daniel Ross was a 52-year-old bus driver in a small town. One cold morning in January, he was driving his bus along the river. "
 "(ア) <u>Suddenly, he saw something terrible.</u> A little boy was in the river. The boy was shouting for help, and his dog was running up and down by the water. "
 "A woman on the bridge was screaming, but nobody went into the water.",
 "Daniel stopped the bus at once. He said to the passengers, \"Please call 119!\" Then (イ) <u>he ran to the river.</u> "
 "He took off his heavy coat and jumped into the icy water. The river was deep and fast. He swam to the boy, held him tightly, "
 "and slowly swam back. A young man on the bank held out a long stick, and Daniel caught it.",
 "When Daniel and the boy came out of the water, (ウ) <u>the people around them began to clap and cheer.</u> "
 "The boy was cold and scared, but he was not hurt. A few minutes later, an ambulance arrived. "
 "Daniel was shaking, but he smiled and said to the boy, \"You're safe now.\"",
 "The news spread quickly. (エ) <u>Many people praised Daniel.</u> His picture was in the newspaper, and a TV station came to talk with him. "
 "The mayor of the town gave him a prize. The boy's parents visited him with a big cake and a letter from the boy. "
 "The bus company even gave him a week off.",
 "But Daniel always said the same thing. \"I'm not a hero. I just did what anyone should do. I have a son, too.\" "
 "That evening, he went home and hugged his own son for a long time. (オ) <u>He felt tired, but very happy that the boy was alive.</u>"],
 note="〔注〕passenger 乗客／icy 氷のように冷たい／bank 岸／stick 棒／clap 拍手する／cheer 歓声をあげる／ambulance 救急車／"
      "shake ふるえる／praise ほめる／mayor 市長・町長／prize 賞／hug だきしめる")
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS
items = [
 RQ(U, "(1)", "下線部(ア)　そのとき起こったこと：当てはまらないもの", "下線部(ア)について、そのときに起こったこととして<b>当てはまらないもの</b>を選びなさい。",
    ["小さな男の子が川の中で助けを求めていた", "男の子の犬が水のそばを走り回っていた", "橋の上の女性がさけんでいた", "何人かの人が川に飛びこんだ"], 4,
    "第1段落の最後：**nobody went into the water**（だれも水に入らなかった）→ ④は反対。",
    [("", "shouting for help"), ("", "running up and down by the water"), ("", "A woman on the bridge was screaming"), ("", "nobody went into the water → 反対＝答え")], cont=False, pos=2),
 RQ(U, "(2)", "下線部(イ)　ダニエルの行動：当てはまらないもの", "下線部(イ)について、そのあとの Daniel の行動として<b>当てはまらないもの</b>を選びなさい。",
    ["重いコートをぬいだ", "冷たい川に飛びこんだ", "男の子をしっかりとかかえて泳いでもどった", "長い棒を岸の若い男性にわたした"], 4,
    "第2段落：長い棒を差し出したのは **A young man on the bank**（岸の若い男性）で、Daniel はそれを**つかんだ**（caught it）。④は逆。",
    [("", "took off his heavy coat"), ("", "jumped into the icy water"), ("", "held him tightly, and slowly swam back"), ("", "棒を出したのは若い男性 → 答え")], pos=3),
 RQ(U, "(3)", "下線部(ウ)　拍手と歓声の理由", "下線部(ウ)について、その理由として最も適切なものを選びなさい。",
    ["救急車がすぐに来たから", "Daniel が男の子を助けて、2人とも川から出てきたから", "男の子の犬が泳いで出てきたから", "バスが動き出したから"], 2,
    "下線部の直前：**When Daniel and the boy came out of the water** → 2人が無事に川から上がったので、まわりの人が拍手した。",
    [("", "救急車は数分あと"), ("", "○ 直前の When 〜"), ("", "書いていない"), ("", "書いていない")], pos=1),
 RQ(U, "(4)", "下線部(エ)　ほめられた結果：当てはまらないもの", "下線部(エ)について、その結果として<b>当てはまらないもの</b>を選びなさい。",
    ["写真が新聞にのった", "町長から賞をもらった", "男の子の両親がケーキと手紙を持って来た", "バス会社から新しいバスをもらった"], 4,
    "第4段落：バス会社がくれたのは **a week off**（1週間の休み）。新しいバスではない。",
    [("", "His picture was in the newspaper"), ("", "The mayor 〜 gave him a prize"), ("", "with a big cake and a letter"), ("", "a week off → 答え")], pos=4),
 RQ(U, "(5)", "下線部(オ)　その日の気持ち", "下線部(オ)について、この日の Daniel の気持ちとして最も適切なものを選びなさい。",
    ["有名になって、ほこらしかった", "つかれていたが、男の子が生きていてとてもうれしかった", "川に入ったことを後悔していた", "賞がもらえなくて残念だった"], 2,
    "下線部をそのまま訳す：He felt **tired**, but very **happy that the boy was alive**. 前の段落の「私はヒーローではない」とも合う（有名になったことをほこってはいない）。",
    [("", "I'm not a hero → 合わない"), ("", "○ 下線部そのもの"), ("", "書いていない"), ("", "賞はもらっている")], pos=3),
]
JP = ["ダニエル・ロスは小さな町の52歳のバス運転手だった。1月のある寒い朝、彼は川ぞいにバスを運転していた。とつぜん、彼はおそろしいものを見た。小さな男の子が川の中にいたのだ。男の子は助けを求めてさけんでいて、男の子の犬が水のそばを行ったり来たり走っていた。橋の上の女性が悲鳴をあげていたが、だれも水に入らなかった。",
      "ダニエルはすぐにバスを止めた。彼は乗客に「119番に電話してください！」と言った。それから彼は川へ走った。重いコートをぬぎ、氷のように冷たい水に飛びこんだ。川は深く、流れが速かった。彼は男の子のところまで泳ぎ、しっかりとかかえて、ゆっくり泳いでもどった。岸にいた若い男性が長い棒を差し出し、ダニエルはそれをつかんだ。",
      "ダニエルと男の子が水から出てくると、まわりの人たちは拍手し、歓声をあげ始めた。男の子は寒くておびえていたが、けがはなかった。数分後、救急車が着いた。ダニエルはふるえていたが、ほほえんで男の子に「もう安全だよ」と言った。",
      "ニュースはすぐに広まった。多くの人がダニエルをほめた。彼の写真は新聞にのり、テレビ局が彼の話を聞きに来た。町長は彼に賞をおくった。男の子の両親は大きなケーキと男の子からの手紙を持って彼をたずねた。バス会社は彼に1週間の休みまでくれた。",
      "しかしダニエルはいつも同じことを言った。「私はヒーローではありません。だれでもするべきことをしただけです。私にも息子がいるんです。」その晩、彼は家に帰り、自分の息子を長い間だきしめた。彼はつかれていたが、男の子が生きていたことがとてもうれしかった。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（人物の話）", LEAD, items, JP, None)
