# -*- coding: utf-8 -*-
"""DS＝書く問題のまちがいの選択肢、OS＝並べかえの英文（スラッシュ訳）、W＝大問3〜5で覚える単語、CHK＝覚えるチェッカー（熟語・連語・文法）"""
J, G = "熟語・連語", "文法"
DS = {(1, 2): ["one", "best", "last"], (3, 1): ["sell", "selling", "selled"], (3, 2): ["faster", "slow", "slowest"], (3, 3): ["week", "day", "mouth"], (3, 4): ["with", "both", "each"]}
OS = {(1, 7): ("John advised me / to try something new.", "ジョンは私にすすめた / 何か新しいことをやってみるように。"),
      (4, 1): ("The movie theater was filled / with young people.", "その映画館はいっぱいだった / 若者たちで。"), (4, 2): ("That game is more interesting / than this one.", "あのゲームはもっと面白い / このゲームより。"),
      (4, 3): ("This is the car / she bought yesterday.", "これは車です / 彼女が昨日買った。"), (4, 4): ("This book tells you / how to study math.", "この本はあなたに教える / 数学の勉強のしかたを。")}
W = {3: [("sell", "売る（sell – sold – sold）"), ("runner", "走る人"), ("cherry tree", "桜の木"), ("bloom", "（花が）さく"), ("together", "いっしょに")], 4: [("movie theater", "映画館"), ("interesting", "面白い"), ("buy", "買う（buy – bought – bought）")],
     5: [("science report", "理科のレポート"), ("cloudy", "くもりの"), ("at least", "少なくとも"), ("topic", "テーマ・話題"), ("to be honest", "正直に言うと"), ("complete", "仕上げる"), ("rock", "岩石"), ("on time", "時間どおりに"), ("pencil case", "筆箱")]}
CHK = [
 (J, "be proud of ～ の意味は？", "～をほこりに思う", ["～をはずかしく思う", "～をおそれる", "～をまねる"], "My parents were also proud of me.", "両親も私をほこりに思っていた。", ""),
 (J, "be covered with ～ の意味は？", "～でおおわれている", ["～で作られている", "～をさがしている", "～からはなれている"], "There was a backyard which was covered with grass.", "しばふでおおわれた裏庭があった。", ""),
 (J, "to tell the truth の意味は？", "本当のことを言うと", ["うそをつくと", "話を変えると", "声を大きくすると"], "To tell the truth, I didn't want to go.", "本当のことを言うと、行きたくなかった。", "truth ＝ 真実"),
 (J, "instead of ～ の意味は？", "～の代わりに", ["～のおかげで", "～といっしょに", "～のあとで"], "Instead of saying that, I said I was excited.", "そう言う代わりに、楽しみだと言った。", ""),
 (J, "in turn の意味は？", "順番に", ["急に", "全員で", "反対に"], "He called the students' names in turn.", "先生は生徒の名前を順番によんだ。", "turn ＝ 番"),
 (J, "find out ～ の意味は？", "～がわかる", ["～をなくす", "～を外に出す", "～をかくす"], "I found out what they meant.", "私は、それがどういう意味なのかわかった。", ""),
 (J, "at least の意味は？", "少なくとも", ["最後に", "多くても", "ついに"], "At least you finished it.", "少なくとも、きみは終わらせたんだ。", ""),
 (J, "How about you? の意味は？", "あなたはどう？", ["お元気ですか？", "あなたはだれ？", "どうやって？"], "How about you? What topic did you choose?", "あなたはどう？どんなテーマを選んだの？", "How are you? は「元気ですか」"),
 (J, "I'm not sure. の意味は？", "どうかな（自信がない）", ["もちろん", "ぜったいそうだ", "いやだ"], "I'm not sure. It was hard.", "どうかな。大変だったの。", "sure ＝ 自信がある"),
 (G, "John advised me (　) something new.", "to try", ["try", "trying", "tried"], "John advised me to try something new.", "ジョンは私に、何か新しいことをやってみるようにすすめた。", "advise ＋ 人 ＋ to ～"),
 (G, "Books are (　) at that shop.　「売られている」", "sold", ["sell", "selling", "selled"], "Books are sold at that shop.", "あの店で本が売られている。", "be動詞 ＋ 過去分詞 ＝ ～される"),
 (G, "That game is (　) than this one.", "more interesting", ["interestinger", "most interesting", "interesting"], "That game is more interesting than this one.", "あのゲームはこのゲームより面白い。", "長い言葉は more をつける"),
 (G, "This is the car (　) yesterday.　「彼女が買った」", "she bought", ["bought she", "she buys it", "is she bought"], "This is the car she bought yesterday.", "これは彼女が昨日買った車です。", "説明はうしろにつける"),
 (G, "This book tells you (　) study math.　「勉強のしかた」", "how to", ["how", "what to", "to how"], "This book tells you how to study math.", "この本を読めば数学の勉強方法がわかる。", "how to ～ ＝ ～のしかた"),
 (G, "People wanted more (　) shoes.　「はきごこちのよい」", "comfortable", ["uncomfortable", "comfort", "comfortably"], "They wanted more comfortable shoes.", "人びとは、もっとはきごこちのよいくつをほしがった。", "un がつくと反対の意味"),
]
