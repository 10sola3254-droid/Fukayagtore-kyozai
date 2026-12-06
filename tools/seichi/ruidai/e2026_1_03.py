# -*- coding: utf-8 -*-
# 類題プリント 2026年度 第1回 英語 大問C（電話の会話文：適文選択）
from etool import *

META = EMETA(2026, 1, "C", "電話の会話文（適文選択）")
U = "会話文"

QA1 = QA(1, "（　）の次の返事を読む", "次の人の言葉がヒント",
         "（　）に入る文を〔　〕から選びなさい。",
         [("(1)", "A: Hello. This is Ken. (　)<br>B: Sorry, he's out now. He'll be back at five.<br>〔ア Can I speak to Tom?　イ How are you?〕"),
          ("(2)", "A: I can't come to the party tomorrow.<br>B: (　)<br>A: I have to go to the dentist.<br>〔ア Why not?　イ Where is it?〕")], space=10)
AA1 = AP(U, "A 型の確認①", "（　）の次の返事を読む", "(1) B「ごめん、彼は今出かけている」　(2) A「歯医者に行かなければならない」",
  "(1) ア　(2) ア",
  [("（　）の次の返事に線を引く",
    TABLE(["", "次の返事", "だから（　）は"], [["(1)", "彼は今いない・5時に戻る", "Can I speak to Tom?（トムをお願いします）"],
                                             ["(2)", "歯医者に行かなければならない（理由）", "Why not?（どうして来られないの？）"]])),
   ("型", ["会話の（　）は、**次の人の返事**から逆に考える。返事が「理由」なら、（　）は Why …? の質問。"])],
  miss=[("(1) で How are you? を選ぶ", "返事が「彼はいない」なので、人を呼び出す文")])

QA2 = QA(2, "決まった言い方と返事の組", "組で覚える",
         "次の文への返事として合うものを〔　〕から選びなさい。",
         [("(1)", "Shall I take a message?　〔ア Yes, please.　イ Yes, I shall.〕"),
          ("(2)", "Could you tell her to call me back?　〔ア Sure. I'll tell her.　イ No, I couldn't.〕"),
          ("(3)", "May I speak to Mr. Brown?　〔ア Speaking.　イ Yes, you may speak.〕")], space=10)
AA2 = AP(U, "A 型の確認②", "電話の決まった言い方と返事の組", "Shall I 〜? / Could you 〜? / May I speak to 〜?",
  "(1) ア　(2) ア　(3) ア",
  [("組で覚える",
    TABLE(["言い方", "意味", "返事"],
          [["Shall I take a message?", "伝言しましょうか", "**Yes, please.**（お願いします）"],
           ["Could you tell her to 〜?", "〜するよう彼女に伝えてくれますか", "**Sure.** / **Of course.**"],
           ["May I speak to 〜?", "〜さんをお願いします", "**Speaking.**（私です）／ Hold on, please.（お待ちください）"],
           ["This is 〜 (calling).", "（電話で）こちらは〜です", "—"]]))],
  miss=[("Shall I 〜? に Yes, I shall. と答える", "Shall I 〜?（〜しましょうか）には Yes, please. / No, thank you.")])

CSEL = ["Can I leave a message?", "Is Mike there?", "Did you call me yesterday?", "How long will it take?",
        "Would you like him to call you back?", "But he will come home before dinner.", "I'll tell him as soon as he comes back.",
        "I'm sorry to hear that."]
TALK = [("Mrs. Smith", "Hello. This is the Smith residence."),
        ("Yuki", "Hello, Mrs. Smith. This is Yuki, Mike's classmate. ( 13 )"),
        ("Mrs. Smith", "Oh, hi, Yuki. I'm afraid he isn't here right now. He went to the library with his sister. ( 14 )"),
        ("Yuki", "I see. Actually, Mike and I were going to study together at my house tomorrow, but I have to change the plan."),
        ("Mrs. Smith", "Oh, really? What's the matter?"),
        ("Yuki", "My grandfather is going to visit us tomorrow, so I have to stay with my family all day."),
        ("Mrs. Smith", "I understand. ( 15 )"),
        ("Yuki", "Yes, please. I'd like to talk about another day for our study."),
        ("Mrs. Smith", "All right. ( 16 )"),
        ("Yuki", "Thank you. And ( 17 )"),
        ("Mrs. Smith", "Of course. What is it?"),
        ("Yuki", "Please tell him to bring my notebook on Monday. I lent it to him last week."),
        ("Mrs. Smith", "OK. I'll tell him that, too. Goodbye, Yuki."),
        ("Yuki", "Goodbye.")]
LEAD = ("次の電話の会話文を読んで、( 13 )〜( 17 )に入る最も適切なものを、下の①〜⑧から1つずつ選びなさい。"
        + PSG("", TALK, note="〔注〕residence 住まい・家／lend（過去形 lent）貸す", talk=True) + CH(*CSEL, cols=1))
QB1 = QB("電話の会話文（適文選択）", LEAD, [("", "( 13 )［　　］　( 14 )［　　］　( 15 )［　　］　( 16 )［　　］　( 17 )［　　］")], space=6)

JP = ["スミスさん：もしもし。スミスです。", "ユキ：もしもし、スミスさん。マイクのクラスメートのユキです。（13）",
      "スミスさん：あら、ユキ。あいにく、マイクは今いないの。妹と図書館に行ったのよ。（14）",
      "ユキ：そうですか。実は、マイクと私は明日、私の家でいっしょに勉強する予定だったのですが、予定を変えなければならないんです。",
      "スミスさん：あら、そうなの？どうしたの？", "ユキ：明日、祖父が家に来るので、一日じゅう家族といなければならないんです。",
      "スミスさん：わかったわ。（15）", "ユキ：はい、お願いします。勉強する別の日について話したいんです。",
      "スミスさん：いいわよ。（16）", "ユキ：ありがとうございます。それと、（17）", "スミスさん：もちろん。何かしら？",
      "ユキ：月曜日に私のノートを持ってくるようにマイクに伝えてください。先週、彼に貸したんです。",
      "スミスさん：わかったわ。それも伝えるわね。さようなら、ユキ。", "ユキ：さようなら。"]
SEL_JP = ("①伝言を残してもいいですか　②マイクはいますか　③昨日私に電話した？　④どのくらい時間がかかる？　"
          "⑤彼から折り返し電話させましょうか　⑥でも夕食前には帰ってくるわ　⑦帰ってきたらすぐに伝えるわね　⑧それはお気の毒に")
B = [PG(U, "B 類題", "会話の訳と選択肢の意味", "電話の会話（スミスさんとユキ）", "(13) ②　(14) ⑥　(15) ⑤　(16) ⑦　(17) ①",
        blocks=[ST("会話の訳", JT(JP)), ST("選択肢の意味", P(SEL_JP))]),
     AP(U, "B 類題(13)", "電話をかけた人の最初のお願い", "ユキ：This is Yuki, Mike's classmate. ( 13 )　スミスさん：I'm afraid he isn't here right now.",
        "②　Is Mike there?",
        [("次の返事を見る", "スミスさんの返事「あいにく、彼は**今いない**の」→ ユキは「マイクはいますか」とたずねた。")],
        rows=[("①", "伝言を残してもいいですか", False, "まだマイクがいないと知らない"), ("②", "マイクはいますか", True, "返事「今いない」と合う"),
              ("③", "昨日電話した？", False, "話に合わない")], cont=False),
     AP(U, "B 類題(14)", "「今いない」に続く言葉", "スミスさん：He went to the library with his sister. ( 14 )", "⑥　But he will come home before dinner.",
        [("前の文とのつながり", "「今いない・図書館に行った」→ **But**（でも）→「夕食前には帰ってくる」。相手を安心させる言葉。")],
        rows=[("④", "どのくらい時間がかかる？", False, "何の時間かわからない"), ("⑥", "でも夕食前には帰ってくるわ", True, "いない → でも帰る"),
              ("⑧", "それはお気の毒に", False, "悪い知らせを聞いたときの言葉")], cont=True),
     AP(U, "B 類題(15)", "Yes, please. と答える申し出", "スミスさん：I understand. ( 15 )　ユキ：Yes, please. I'd like to talk about another day …",
        "⑤　Would you like him to call you back?",
        [("次の返事を見る", "ユキが **Yes, please.**（お願いします）＋「別の日について話したい」→ 「彼から電話させましょうか」という申し出。"),
         ("Would you like 人 to 〜?", "「（人）に〜してほしいですか」＝ 〜させましょうか。Shall I 〜? と同じように Yes, please. で答える。")],
        rows=[("①", "伝言を残してもいいですか", False, "電話を受けた人は言わない"), ("⑤", "折り返し電話させましょうか", True, "Yes, please. と合う"),
              ("⑧", "それはお気の毒に", False, "Yes, please. と合わない")],
        miss=[("祖父が来る話に⑧「お気の毒に」", "祖父が来るのは悪い知らせではない。次の Yes, please. とも合わない")], cont=True),
     AP(U, "B 類題(16)", "「お願いします」に続く約束", "スミスさん：All right. ( 16 )　ユキ：Thank you.", "⑦　I'll tell him as soon as he comes back.",
        [("流れ", "「電話させましょうか」「お願いします」→「いいわよ。**帰ってきたらすぐに伝える**わね」→ ユキが Thank you.")],
        rows=[("⑤", "折り返し電話させましょうか", False, "もう頼まれたあと"), ("⑦", "帰ってきたらすぐ伝えるわね", True, "約束 → お礼")], cont=True),
     AP(U, "B 類題(17)", "もう1つのお願い", "ユキ：Thank you. And ( 17 )　スミスさん：Of course. What is it?", "①　Can I leave a message?",
        [("次の返事を見る", "スミスさん「もちろん。**何かしら？**」→ ユキはもう1つのお願いをした。そのあとユキが伝言（ノートを持ってきて）を言っている。")],
        rows=[("①", "伝言を残してもいいですか", True, "「何かしら？」→ 伝言の中身が続く"), ("③", "昨日私に電話した？", False, "Of course. What is it? と合わない"),
              ("④", "どのくらい時間がかかる？", False, "話に合わない")], cont=True)]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
