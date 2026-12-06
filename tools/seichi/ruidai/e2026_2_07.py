# -*- coding: utf-8 -*-
# 類題プリント 2026年度 第2回 英語 大問G（長文読解：物語）
from etool import *

META = EMETA(2026, 2, "G", "長文読解（物語）")
U = "長文読解"

QA1 = QA(1, "一文を入れる位置は「すぐ後ろの文」とつながるか", "入れる文のキーワードに印",
         PSG("", ["Mai wanted to join the school concert. 〔ア〕 She practiced the piano every day. 〔イ〕 "
                  "Her fingers hurt, but she didn't stop. 〔ウ〕 On the day of the concert, she played very well."]),
         [("", "次の一文が入る位置を選びなさい。<br>Sometimes she practiced for three hours."
               + CH("〔ア〕", "〔イ〕", "〔ウ〕", cols=4))], space=8)
AA1 = AP(U, "A 型の確認①", "一文を入れる位置は「すぐ後ろの文」とつながるか", "Sometimes she practiced for three hours. が入る位置", "②　〔イ〕",
  [("入れる文の話題", "「ときどき3時間練習した」→ **練習**の話。"),
   ("前と後ろの両方とつながる所", ["前：She practiced the piano every day.（毎日練習した）→ 入れる文 → 後ろ：Her fingers hurt（指が痛くなった）。",
                                   "毎日練習 → 3時間も練習 → 指が痛い、と自然につながる。"])],
  miss=[("〔ア〕に入れる", "まだ練習の話が始まっていない")])

QA2 = QA(2, "省略された語は前の文から探す", "前の文の同じ形を見る",
         PSG("", ["\"Are you tired?\" asked my mother. \"No, I'm <u>not</u>. I can walk more.\""]),
         [("", "下線部 not のあとに省略されている一語を選びなさい。" + CH("hungry", "tired", "sad", "busy", cols=4))], space=8)
AA2 = AP(U, "A 型の確認②", "省略された語は前の文から探す", "No, I'm not (　).", "②　tired",
  [("質問と答えをそろえる", "Are you **tired**? → No, I'm not **tired**. 答えでは、質問と同じ語をくり返さずに省く。")],
  miss=[("意味だけで busy などを選ぶ", "省略された語は必ず前の文にある")])

PASS = PSG("", [
 "Riku was a junior high school student. He loved cooking, but he was shy and didn't like to talk in front of people. "
 "One day, his teacher said, \"There is a cooking contest next month. Teams of two will cook a dish and talk about it to the judges. "
 "Why don't you try it, Riku?\" (A) <u>Riku's heart began to beat fast.</u> He wanted to cook, but he was afraid of talking.",
 "His classmate Hana said, \"Let's join together! I'm not a good cook, but I like talking.\" Riku smiled and said, \"OK. Let's try.\"",
 "They decided to make a lunch box with vegetables from their town. 〔ア〕 Every day after school, they cooked in the school kitchen. "
 "Riku taught Hana how to cut vegetables, and Hana wrote down the recipe in her notebook. 〔イ〕 "
 "They also visited a farmer and asked him about the vegetables. 〔ウ〕 Riku was happy because their lunch box was getting better and better. "
 "〔エ〕 His face turned red, and he couldn't say a word. Hana said, \"Don't worry. You can just talk about the food you love.\" 〔オ〕",
 "On the day of the contest, Hana talked first. Then it was Riku's turn. He looked at the lunch box and remembered the farmer's smile. "
 "He began to talk slowly. He talked about the vegetables, the farmer, and the hard work. When he finished, the judges clapped. "
 "Their team didn't win first prize, but they won a special prize. The judges said, \"Your speech was (B).\"",
 "After the contest, Hana asked, \"Are you still afraid of talking in front of people?\" Riku answered, \"No, I'm <u>(C) not</u>. "
 "I just need to talk about something I love.\" The next year, Riku joined the cooking club, and he started to teach cooking to new members."],
 note="〔注〕shy はずかしがりの／judge 審査員／beat （心臓が）打つ／recipe 作り方／turn red 赤くなる／turn 順番／clap 拍手する／prize 賞")
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS
items = [
 RQ(U, "(1)", "心臓がどきどきした理由", "下線部(A)のようになった理由として最も適切なものを選びなさい。",
    ["料理が上手ではなかったから", "人の前で話すのがこわかったから", "コンテストに出たくなかったから", "先生がこわかったから"], 2,
    "下線部のすぐ後ろ：He wanted to cook, **but he was afraid of talking**.（料理はしたいが、話すのがこわかった）。第1段落にも didn't like to talk in front of people。",
    [("", "料理が大好き（loved cooking）"), ("", "afraid of talking"), ("", "料理はしたかった（wanted to cook）"), ("", "書いていない")]),
 RQ(U, "(2)", "行動に当てはまらないもの", "Riku と Hana の行動として<b>当てはまらない</b>ものを選びなさい。",
    ["町の野菜を使ったお弁当を作ることに決めた", "放課後、毎日学校の調理室で料理をした", "農家の人をたずねて野菜について聞いた", "料理の本を買って作り方を覚えた"], 4,
    "第3段落の行動を全部探す：お弁当に決めた・毎日調理室で料理・リクがハナに切り方を教えた・ハナがノートに書いた・農家をたずねた。**本を買った話はない**。",
    [("", "decided to make a lunch box with vegetables from their town"), ("", "Every day after school, they cooked"), ("", "visited a farmer"), ("", "書いていない（作り方はハナがノートに書いた）")]),
 RQ(U, "(3)", "一文が入る位置", "次の一文が入る位置として最も適切なものを選びなさい。<br>But when they practiced their speech, Riku got very nervous.",
    ["〔ア〕", "〔イ〕", "〔ウ〕", "〔エ〕", "〔オ〕"], 4,
    "入れる文「でもスピーチを練習すると、リクはとても緊張した」。すぐ後ろが「顔が赤くなり、ひと言も言えなかった」→ 〔エ〕。前の文（お弁当がよくなってうれしい）と **But** で反対の内容になる。",
    [("", "まだ練習を始めていない"), ("", "料理の話が続いている"), ("", "まだ料理の話"), ("", "後ろ「顔が赤くなった」とつながる"), ("", "ハナがはげましたあと")], cols=4),
 RQ(U, "(4)", "空所(B)", "空所(B)に入る最も適切な語（句）を選びなさい。", ["too short", "wonderful", "not good", "boring"], 2,
    "前：審査員が拍手した・特別賞をとった → ほめる言葉。",
    [("短すぎる", "ほめ言葉ではない"), ("すばらしい", "拍手・特別賞と合う"), ("よくない", "ほめ言葉ではない"), ("つまらない", "ほめ言葉ではない")], cols=4),
 RQ(U, "(5)", "省略された一語", "下線部(C)の文末には省略されている一語がある。最も適切なものを選びなさい。", ["afraid", "nervous", "happy", "shy"], 1,
    "質問：Are you still **afraid** of talking …? → 答え：No, I'm not (**afraid**). 質問と同じ語が省かれる。",
    [("こわい", "質問と同じ語"), ("緊張して", "質問にない語"), ("うれしい", "質問にない語"), ("はずかしがりの", "質問にない語")], cols=4),
 RQ(U, "(6)", "次の年にしたこと", "Riku は次の年、何をしましたか。",
    ["He won first prize in the contest.", "He joined the cooking club and taught new members.", "He visited the farmer again.", "He became a judge of the contest."], 2,
    "最後の文：The next year, Riku **joined the cooking club**, and he started to **teach cooking to new members**.",
    [("コンテストで1位になった", "1位ではなく特別賞（前の年）"), ("料理部に入り、新しい部員に教えた", "○"), ("農家をまた訪れた", "書いていない"), ("審査員になった", "書いていない")], cols=1),
]
JP = ["リクは中学生だった。料理が大好きだったが、はずかしがりで人の前で話すのが好きではなかった。ある日、先生が言った。「来月、料理コンテストがあるよ。2人1組で料理を作り、審査員にその料理について話すんだ。やってみたらどうだい、リク？」リクの心臓はどきどきし始めた。料理はしたかったが、話すのがこわかったのだ。",
      "クラスメートのハナが言った。「いっしょに出よう！私は料理は上手じゃないけど、話すのは好きなの。」リクはほほえんで言った。「いいよ。やってみよう。」",
      "2人は町の野菜を使ったお弁当を作ることにした。毎日放課後、学校の調理室で料理をした。リクはハナに野菜の切り方を教え、ハナは作り方をノートに書いた。2人は農家の人もたずね、野菜について話を聞いた。お弁当がどんどんよくなっていったので、リクはうれしかった。（でもスピーチの練習をすると、リクはとても緊張した。）顔が赤くなり、ひと言も言えなかった。ハナは言った。「心配しないで。大好きな食べもののことを話せばいいんだよ。」",
      "コンテストの日、ハナが最初に話した。それからリクの番になった。リクはお弁当を見て、農家の人の笑顔を思い出した。ゆっくり話し始めた。野菜のこと、農家の人のこと、がんばったことを話した。話し終えると、審査員が拍手した。2人のチームは1位にはならなかったが、特別賞をとった。審査員は「あなたのスピーチはすばらしかった」と言った。",
      "コンテストのあと、ハナがたずねた。「まだ人の前で話すのがこわい？」リクは答えた。「ううん、こわくないよ。大好きなことについて話せばいいんだ。」次の年、リクは料理部に入り、新しい部員に料理を教え始めた。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（物語）", LEAD, items, JP, None)
