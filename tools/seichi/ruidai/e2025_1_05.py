# -*- coding: utf-8 -*-
# 類題プリント 2025年度 第1回 英語 大問E（長文読解：説明文）
from etool import *

META = EMETA(2025, 1, "E", "長文読解（説明文）")
U = "長文読解"

QA1 = QA(1, "「目的」は to 〜・so that 〜 を探す", "to 〜（〜するために）に印",
         PSG("", ["The town put new signs along the river. They were put there to tell people about the danger of floods "
                  "and to show the way to safe places."]),
         [("", "看板を置いた目的として適切なものを<b>2つ</b>選びなさい。"
               + CH("川をきれいにするため", "洪水の危険を知らせるため", "観光客をふやすため", "安全な場所への道を示すため", cols=2))], space=8)
AA1 = AP(U, "A 型の確認①", "「目的」は to 〜 を探す", "看板を置いた目的（2つ）", "②と④",
  [("to 〜 に印をつける", "They were put there **to tell** people about the danger of floods and **to show** the way to safe places."),
   ("to 〜 の数だけ目的がある", "to tell 〜（危険を知らせるため）と to show 〜（道を示すため）の **2つ**。")],
  miss=[("ありそうな目的（①③）を選ぶ", "本文に書いてある to 〜 だけを選ぶ")])

QA2 = QA(2, "such 〜・this 〜 が指す内容は前の文", "前の文をまとめる",
         PSG("", ["Some visitors leave their trash on the mountain. Others walk off the trail and step on rare plants. "
                  "Because of <u>such problems</u>, the city made new rules."]),
         [("", "下線部が指すものとして最も適切なものを選びなさい。"
               + CH("ごみを捨てたり、道をはずれて植物をふんだりすること", "山に新しい道を作ること", "めずらしい植物が増えること", "市が新しいルールを作ること", cols=1))], space=8)
AA2 = AP(U, "A 型の確認②", "such 〜・this 〜 が指す内容は前の文", "such problems が指すもの", "①",
  [("such ＝「そのような」→ 前に書いた内容をまとめる言葉", "前の2文：ごみを置いていく／道をはずれてめずらしい植物をふむ → **such problems**（そのような問題）。")],
  miss=[("後ろの「新しいルール」を選ぶ", "such 〜 は前の内容を指す")])

PASS = PSG("", [
 "Mt. Fuji is the highest mountain in Japan. It is 3,776 meters high. In 2013, it became a World Heritage Site. "
 "Thanks to its beautiful shape, it has been in many paintings and poems for a long time. "
 "Climbing Mt. Fuji is usually allowed only in summer, from July to early September. Every summer, a lot of people from Japan and other countries come to climb it.",
 "Today, it is very (ア) on the most popular trail, the Yoshida Trail. On some days, there are so many climbers that they have to wait in long lines near the top. "
 "Also, some people try to climb all night without resting, and some come in light clothes and shoes. These climbers often get sick or hurt on the mountain.",
 "In 2024, Yamanashi Prefecture made (イ) <u>a new gate</u> on the Yoshida Trail because of (ウ) <u>such problems</u>. "
 "Now climbers must pay 2,000 yen to go through it, and only 4,000 people can pass in a day. "
 "The gate is closed in the evening, so people cannot start climbing at night. The gate was made to keep climbers safe and to stop too many people from climbing at the same time.",
 "Some people say that the fee is too expensive. But many climbers think that the new rules are good for the mountain and for them. "
 "Mt. Fuji is a treasure for everyone, and we must protect it for the future."],
 note="〔注〕World Heritage Site 世界遺産／poem 詩／trail 登山道／gate ゲート・門／prefecture 県／fee 料金／treasure 宝")
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS

Q2_OPTS = ["登山者を安全に守るため", "山の木を増やすため", "同時に登る人が多くなりすぎないようにするため",
           "外国人だけを入れるため", "夜にライトアップするため", "富士山の高さをはかるため"]
q2 = ("(2)", "下線部(イ)が作られた目的として適切なものを<b>2つ</b>選びなさい。" + CH(*Q2_OPTS, cols=2))
a2 = AP(U, "B 類題(2)", "ゲートの目的（2つ）", "下線部(イ)が作られた目的として適切なものを2つ選びなさい。" + "　".join(f"{NUM[i]} {o}" for i, o in enumerate(Q2_OPTS)),
        "①と③",
        [("本文のどこを見るか", "第3段落の最後：The gate was made **to keep climbers safe** and **to stop too many people from climbing at the same time**."),
         ("to 〜 が2つ → 目的が2つ", "to keep climbers safe（登山者を安全に）＝①、to stop too many people … at the same time（同時に登る人が多すぎないように）＝③。")],
        rows=[("①", "登山者を安全に守るため", True, "to keep climbers safe"), ("②", "山の木を増やすため", False, "書いていない"),
              ("③", "同時に登る人が多くなりすぎないように", True, "to stop too many people …"), ("④", "外国人だけを入れるため", False, "書いていない"),
              ("⑤", "夜にライトアップするため", False, "夜はゲートが閉まる"), ("⑥", "富士山の高さをはかるため", False, "書いていない")], cont=True)
items = [
 RQ(U, "(1)", "空所(ア)　どんな様子？", "空所(ア)に入る最も適切な語を選びなさい。", ["quiet", "crowded", "cold", "dark"], 2,
    "(ア)のあと：there are **so many climbers** that they have to wait in long lines（登山者が多すぎて長い列で待つ）→ **混んでいる**。",
    [("静かな", "人が多い話と合わない"), ("混んでいる", "長い列と合う"), ("寒い", "後ろの文と関係ない"), ("暗い", "後ろの文と関係ない")], cols=4),
 (q2, a2),
 RQ(U, "(3)", "such problems が指すもの", "下線部(ウ)が指すものとして最も適切なものを選びなさい。",
    ["登山者が多すぎて列ができ、休まずに登ったり軽い服装で来たりして具合が悪くなる人がいること", "富士山が世界遺産になったこと",
     "ゲートを通るのにお金がかかること", "夏にしか登れないこと"], 1,
    "such ＝「そのような」→ **前の第2段落**の内容：長い列・夜通し休まず登る人・軽い服装の人・具合が悪くなったりけがをしたりする。",
    [("", "第2段落の内容"), ("", "第1段落。問題ではない"), ("", "問題のあとに作られたルール"), ("", "問題として書かれていない")]),
 RQ(U, "(4)", "本文と一致しないもの", "本文の内容と<b>一致しない</b>ものを選びなさい。",
    ["富士山は2013年に世界遺産になった。", "富士山にはふつう夏の間だけ登ることができる。", "ゲートは夜も開いているので、夜に登り始めることができる。", "料金が高すぎると言う人もいる。"], 3,
    "第3段落：The gate is **closed in the evening**, so people **cannot** start climbing at night.（夜は閉まる）",
    [("", "In 2013, it became a World Heritage Site"), ("", "only in summer"), ("", "closed in the evening と反対"), ("", "Some people say that the fee is too expensive")], pos=4),
]
JP = ["富士山は日本でいちばん高い山だ。高さは3,776メートルある。2013年に世界遺産になった。形が美しいおかげで、昔から多くの絵や詩にえがかれてきた。富士山に登ることは、ふつう7月から9月の初めまでの夏の間だけ許されている。毎年夏、日本や外国からたくさんの人が登りに来る。",
      "今、いちばん人気のある登山道の吉田ルートはとても混んでいる。登山者があまりに多いので、頂上の近くで長い列になって待たなければならない日もある。また、休まずに一晩中登ろうとする人や、軽い服とくつで来る人もいる。こうした登山者は山の上で具合が悪くなったりけがをしたりすることが多い。",
      "2024年、山梨県はそのような問題のため、吉田ルートに新しいゲートを作った。今では登山者はゲートを通るのに2,000円をはらわなければならず、1日に4,000人しか通れない。ゲートは夕方に閉まるので、夜に登り始めることはできない。ゲートは、登山者を安全に守るため、そして同時に登る人が多くなりすぎないようにするために作られた。",
      "料金が高すぎると言う人もいる。しかし多くの登山者は、新しいルールは山にとっても自分たちにとってもよいと考えている。富士山はみんなの宝であり、私たちは未来のためにそれを守らなければならない。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（説明文）", LEAD, items, JP, None)
