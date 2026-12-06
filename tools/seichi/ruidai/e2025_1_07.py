# -*- coding: utf-8 -*-
# 類題プリント 2025年度 第1回 英語 大問G（長文読解：物語）
from etool import *

META = EMETA(2025, 1, "G", "長文読解（物語）")
U = "長文読解"

QA1 = QA(1, "文を並べる順番は「時の言葉」と「代名詞」で決める", "First・Then・At last・it に印",
         "次の4つの文を正しい順番に並べなさい。<br>ア Then she put it in the oven.　イ First, Yumi mixed flour, eggs, and milk.　ウ At last, a delicious cake was ready.　エ After thirty minutes, she took it out.",
         [("", "正しい順番：［　］→［　］→［　］→［　］")], space=8)
AA1 = AP(U, "A 型の確認①", "文を並べる順番は「時の言葉」と「代名詞」で決める", "ケーキ作りの4つの文の順番", "イ → ア → エ → ウ",
  [("時の言葉に印", TABLE(["文", "時の言葉", "順番"], [["イ", "**First**（まず）", "1"], ["ア", "**Then**（それから）", "2"], ["エ", "**After thirty minutes**（30分後）", "3"], ["ウ", "**At last**（ついに）", "4"]])),
   ("代名詞でたしかめる", "ア・エの **it** は、イで混ぜたもの（生地）。イより前には来ない。")],
  miss=[("At last を最初にする", "At last は「最後に・ついに」。いちばん最後")])

QA2 = QA(2, "How ＋ 形容詞 ＋ 主語 ＋ 動詞!（なんて〜なんだ）", "前後の気持ちを見る",
         "（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "Look at the stars! How (　) they are!　〔beautiful・terrible〕"),
          ("(2)", "I lost my wallet. How (　) I am!　〔lucky・unlucky〕")], space=8)
AA2 = AP(U, "A 型の確認②", "How ＋ 形容詞 ＋ 主語 ＋ 動詞!", "(1) 星を見て！　(2) さいふをなくした", "(1) beautiful　(2) unlucky",
  [("感嘆文の形", "How ＋ **形容詞** ＋ 主語 ＋ 動詞!（なんて〜なんだろう）"),
   ("前の文の気持ちから選ぶ", "(1) 星を見て → よい気持ち → beautiful（美しい）　(2) さいふをなくした → いやな気持ち → unlucky（運が悪い）")],
  miss=[("形だけで選ぶ", "どちらも形容詞。前の文の気持ちで決める")])

PASS = PSG("", [
 "Long ago, a kind old man lived alone in a small house near a village. He had a special flower in his garden. "
 "(ア) <u>The flower</u> was white, and in autumn it shone like the moon at night. "
 "Children in the village often came to see it, and the old man was happy to share it with them.",
 "The old man liked to tell the children how he got the flower. 〔ウ〕",
 "One evening, the lord of the land came to the village. When he saw the flower, he said, \"How (　イ　) this flower is!\" "
 "He thought, \"Such a wonderful flower should be in my castle, not in a poor man's garden.\" So (エ) <u>he took the flower to his castle</u>.",
 "On the way to the castle, a small bird flew to the lord and said, \"(　オ　) It shines only when it is loved by many people.\" "
 "But the lord did not listen to the bird.",
 "The lord put the flower in a big room in his castle. He wanted to show it to other lords. But that night, the flower did not shine. "
 "The next night and the night after that, it was dark, too. The lord got angry and called his gardener, but the gardener could not do anything.",
 "At last, the lord remembered the bird's words. He took the flower back to the old man's garden. "
 "The children came and sang songs for it. Then the flower began to shine again. The lord said to the old man, \"I'm sorry. "
 "I understand now. Beautiful things become more beautiful when we share them.\" After that, the lord often came to the village to see the flower with the children."],
 note="〔注〕shine（過去形 shone）光る／share 分け合う／lord 領主・殿様／castle 城／gardener 庭師")
LEAD = ("次の英文を読んで、あとの問いに答えなさい。" + PASS
        + '<div class="psg" style="font-size:11pt">〔ウ〕に入る4つの文<br>ア After a week, a small green leaf came out of the ground.<br>'
          'イ At last, it grew into a beautiful flower that shone like the moon.<br>ウ One autumn night, he found a strange seed in his garden.<br>'
          'エ He planted it and gave it water every day.</div>')
items = [
 RQ(U, "(1)", "(ア) The flower はどんな花？", "下線部(ア)の説明として正しいものを選びなさい。",
    ["一年中、昼も夜も光る赤い花", "秋になると、夜に月のように光る白い花", "春だけ、金色の実がなる花", "子どもたちが村から持ってきた花"], 2,
    "下線部の文：The flower was **white**, and **in autumn** it shone **like the moon at night**.",
    [("", "white・in autumn・at night と合わない"), ("", "下線部の文と同じ"), ("", "実の話はない"), ("", "子どもは見に来ただけ")]),
 RQ(U, "(2)", "空所(イ)　How ＿ this flower is!", "空所(イ)に入る最も適切な語を選びなさい。", ["dangerous", "small", "terrible", "wonderful"], 4,
    "すぐ後ろ：Such a **wonderful** flower should be in my castle（こんなにすばらしい花は…）→ 領主はほめている。",
    [("危険な", "ほめ言葉ではない"), ("小さい", "後ろの wonderful と合わない"), ("ひどい", "ほめ言葉ではない"), ("すばらしい", "後ろの文と同じ語")], cols=4),
 RQ(U, "(3)", "〔ウ〕4つの文の順番", "〔ウ〕に入る4つの文の順番として最も適切なものを選びなさい。",
    ["ア-イ-ウ-エ", "ウ-エ-ア-イ", "エ-ウ-ア-イ", "ウ-ア-エ-イ", "エ-ア-ウ-イ", "ア-エ-ウ-イ"], 2,
    "ウ「ある秋の夜、ふしぎな種を見つけた」→ エ「それ（種）を植えて毎日水をやった」→ ア「1週間後、小さな葉が出た」→ イ「**At last**（ついに）月のように光る花になった」。",
    [("", "ア（葉が出た）が最初は変"), ("", "種 → 植える → 葉 → 花"), ("", "見つける前に植えられない"), ("", "植える前に葉は出ない"), ("", "見つける前に植えられない"), ("", "葉が最初は変")], cols=2),
 RQ(U, "(4)", "(エ) 城へ持っていった理由", "下線部(エ)の理由として最も適切なものを選びなさい。",
    ["花が病気になったので、庭師に見せようと思ったから", "おじいさんが花をいらないと言ったから",
     "すばらしい花は貧しい男の庭ではなく、自分の城にあるべきだと思ったから", "子どもたちが花をこわしそうだったから"], 3,
    "直前：He thought, \"Such a wonderful flower **should be in my castle, not in a poor man's garden**.\" **So** he took …",
    [("", "書いていない"), ("", "書いていない"), ("", "So の前の文"), ("", "書いていない")]),
 RQ(U, "(5)", "空所(オ)　鳥の忠告", "空所(オ)に入る最も適切なものを選びなさい。",
    ["The flower will shine forever.", "The flower will grow bigger in your castle.", "The flower won't shine in your castle.", "The flower will fly away."], 3,
    "鳥の言葉の続き：It shines **only when it is loved by many people**（多くの人に愛されるときだけ光る）＋ あとで城では本当に光らなかった。",
    [("永遠に光る", "城では光らなかった"), ("城でもっと大きくなる", "書いていない"), ("城では光らない", "続きの言葉・その後の話と合う"), ("飛んでいく", "書いていない")]),
 RQ(U, "(6)", "本文と一致しないもの", "本文の内容と<b>一致しない</b>ものを選びなさい。",
    ["The old man was happy to share the flower with the children.", "The lord listened to the bird and left the flower in the garden.",
     "The flower did not shine in the lord's castle.", "The flower began to shine again when the children sang songs for it."], 2,
    "第4段落：But the lord **did not listen** to the bird.（鳥の言うことを聞かなかった）",
    [("", "第1段落 happy to share it"), ("", "did not listen と反対"), ("", "the flower did not shine"), ("", "the children … sang songs … began to shine again")], pos=1),
]
JP = ["昔、やさしいおじいさんが村の近くの小さな家に1人で住んでいた。庭には特別な花があった。その花は白く、秋になると夜に月のように光った。村の子どもたちがよく見に来て、おじいさんは子どもたちと花を分け合えるのがうれしかった。",
      "おじいさんは、どうやってその花を手に入れたかを子どもたちに話すのが好きだった。（ある秋の夜、庭でふしぎな種を見つけた。それを植えて毎日水をやった。1週間後、小さな緑の葉が土から出てきた。ついに、それは月のように光る美しい花に育った。）",
      "ある夕方、その土地の領主が村にやって来た。花を見ると「この花はなんてすばらしいのだろう！」と言った。領主は「こんなにすばらしい花は、貧しい男の庭ではなく、私の城にあるべきだ」と思った。そこで領主は花を城へ持っていった。",
      "城へ行く途中、小さな鳥が領主のところへ飛んできて言った。「その花はあなたの城では光りません。多くの人に愛されるときだけ光るのです。」しかし領主は鳥の言うことを聞かなかった。",
      "領主は城の大きな部屋に花を置いた。ほかの領主たちに見せたかったのだ。しかしその夜、花は光らなかった。次の夜もその次の夜も、暗いままだった。領主はおこって庭師を呼んだが、庭師にも何もできなかった。",
      "ついに領主は鳥の言葉を思い出した。花をおじいさんの庭にもどした。子どもたちが来て花のために歌を歌った。すると花はまた光り始めた。領主はおじいさんに言った。「すまなかった。今わかったよ。美しいものは、分け合うともっと美しくなるのだね。」それから領主は、子どもたちといっしょに花を見に、よく村へ来るようになった。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（物語）", LEAD, items, JP, None)
