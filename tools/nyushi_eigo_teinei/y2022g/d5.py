# -*- coding: utf-8 -*-
from tk import *

PM = [("前半", "先月、母と古い映画をテレビで見た。<b>母のお気に入り（favorite）</b>。SF 映画でタイムマシンが出る"),
      ("中ほど", "その夜、弟は早く寝たので母が録画 → 次の日、弟にも見せた"),
      ("後半", "弟とぼくは母と同じくらいその映画が好き。<b>それ以来、何度も見ている</b>"),
      ("最後", "ぼくの夢は医者。<b>きみの将来の夢は？</b>")]

HEAD = daimon(5, "Danny からのメール（将来の夢）", "12点",
    "アメリカの友達 Danny からのメール。母と古い SF 映画（タイムマシンが出る）を見て、弟と自分も大好きになった。最後に「きみの将来の夢は？」と聞いている → 返事のメールで夢を書く。",
    [("問1", "（　）に入る1語を本文からぬき出す", "3点", 3), ("問2", "本文と合う文を選ぶ（日本語）", "3点", 3), ("問3", "将来の夢を3文以上で書く", "6点", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問5 問1", "（　）に入る1語を本文からぬき出す", "3点") +
 mondai("<span class='en'>After Danny and his brother watched the old movie, it became their（　　）movie.</span>", "Danny と弟がその古い映画を見たあと、それは2人の（　）映画になった。") +
 yaru("movie の前に置ける1語を、本文の <b>the old movie was her ～</b> から見つける。") +
 dougu("目じるし", dt(["英語", "意味"], [["favorite", "お気に入りの"], ["as much as ～", "～と同じくらい"]])) +
 first("本文で <b>movie</b> の近くの「好き」の言葉をさがす。", "2人も母と同じくらい好き → 母と同じ言葉が入る。") +
 step(1, "母のお気に入り", pmap(PM, 0) + wg("She said|that the old movie|was her|!favorite.", "母は言った|その古い映画は|母の～だと|お気に入り", "母はその古い映画がお気に入りだと言った。")) +
 step(2, "2人も同じくらい好き", pmap(PM, 2) + wg("My brother and I|like the movie|*as much as|our mother likes it.", "弟とぼくは|その映画が好き|～と同じくらい|母が好きなの", "弟とぼくは母と同じくらいその映画が好き。") +
  boxes([("their", "", "fix"), ("favorite", "お気に入りの", "a"), ("movie.", "", "fix")])) +
 kotae("favorite", ["it became their（ <span class='r'>favorite</span> ）movie."]) +
 machi(["old と書く。→「古い映画になった」では意味が通らない。", "loved と書く。→ 本文の1語をそのままぬき出す。"]))

q2 = (qhead("大問5 問2", "本文と合う文を選ぶ（日本語）", "3点") +
 mondai("本文の内容と合うものを選びなさい。<br>ア Danny は、このメールを書くまでに何度もその映画を見た。<br>イ Danny の母は科学者なので、タイムマシンを作りたいと考えている。<br>"
        "ウ Danny は先月初めて、Danny の弟にその映画を見せてもらった。<br>エ Danny は、弟と一緒に見るまで、その映画を見たことがなかった。") +
 yaru("ア〜エの<b>だれが・いつ</b>を本文とくらべて消す。") +
 dougu("できごとの順番", dt(["いつ", "だれが", "何をした"], [["先月", "Danny と母", "映画を見た"], ["その夜", "母", "弟のために録画"], ["次の日", "母", "弟に見せた"], ["それ以来", "Danny と弟", "<b>何度も見ている</b>"]])) +
 first("アの「何度も」を本文でさがす（many times）。", "選択肢の言葉が本文にそのままあれば、たしかめやすい。") +
 step(1, "何度も見ている", pmap(PM, 2) + wg("We have watched it|!many times|since then.", "ぼくたちはそれを見ている|何度も|それ以来", "それ以来、何度も見ている。") +
  ox([("ア", "何度もその映画を見た", "○", "○", "many times"), ("イ", "母は科学者", "×", "ない", "科学者は映画の中の人"),
      ("ウ", "弟に見せてもらった", "×", "人", "見せたのは母。Danny は母と見た"), ("エ", "弟と見るまで見たことがない", "×", "時", "先月、母と見た")])) +
 kotae("ア") +
 machi(["ウにする。→ 見せたのは母、見たのは弟。だれ が入れかわっている。"]))

q3 = (qhead("大問5 問3", "将来の夢を3文以上で書く", "6点") +
 mondai("下線部（What is your dream for the future?）について、あなたの将来の夢を、Danny に伝わるように、3文以上の英文で書きなさい。") +
 yaru("① <b>My dream is to be ～.</b>　② なぜか　③ 何をしたいか、の3文を型に入れる。") +
 dougu("3文の型", dt(["文", "型", "例"], [["① 夢", "My dream is <b>to be</b> ～.", "My dream is to be a teacher."], ["② 理由", "I like ～.／I want to ～.", "I like teaching my friends."], ["③ したいこと", "I want to ～.", "I want to help students."]]) +
  "<p>「医者」a doctor、「先生」a teacher、「料理人」a cook、「保育士」a nursery school teacher など。</p>") +
 first("自分が<b>英語で言える仕事</b>を1つ選ぶ。", "本当の夢でなくてよい。書ける仕事で書く。") +
 step(1, "マスに入れる（先生の例）", boxes([("My", "", "a"), ("dream", "夢", "a"), ("is", "", "a"), ("to", "", "a"), ("be", "なる", "a"), ("a", "", "a"), ("teacher.", "先生", "a")]) +
  "<p>2文目・3文目：I like teaching my friends. ／ I want to help students who don't like studying.</p>") +
 kotae("下の答案の形", ["My dream is to be a teacher.", "I like teaching my friends at school.", "I want to help students who don't like studying."]) +
 machi(["My dream is teacher. → to be a teacher（先生に<b>なること</b>）。", "2文しか書かない。→ 3文以上。", "a をつけ忘れる。→ a teacher、a doctor。"]))

CARDS = [HEAD, q1, q2, q3]
