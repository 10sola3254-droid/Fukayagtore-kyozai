# -*- coding: utf-8 -*-
from ts import *

PM = [("ハルト❶", "最初は東京ディズニーランドと思った。でも、エマはパリのディズニーランドにもう行ったことがあるはず"),
      ("ハルト❷", "東京国立博物館（日本の美術・刀・着物、歴史を学べる）と、東京タワー（エッフェル塔のような赤い塔・町全体が見える）"),
      ("ハルト❸", "どれがいちばんかわからない。どう思う？"),
      ("エマ❶", "博物館と東京タワーに行きたい。でも友達が秋葉原（アニメ・マンガ・電気店）を教えてくれた。アニメグッズを買いたい"),
      ("エマ❷", "東京タワーのほうがよければ、それでもいい。2人とも楽しめる計画を。早く決めよう")]

HEAD = head(1, "Eメール（ハルトとエマの東京観光の計画）",
    "フランスから来月来る<b>エマ</b>と、東京の<b>ハルト</b>が、東京でどこに行くかメールで相談している。候補は<b>ディズニーランド・博物館・東京タワー・秋葉原</b>。まだ決まっていない。",
    [("(1)", "ハルトが最初に考えた計画", 3), ("(2)", "計画を変えた理由", 2), ("(3)", "博物館について", 3), ("(4)", "東京タワーの特別なところ", 3),
     ("(5)", "エマが提案したこと", 2), ("(6)", "秋葉原に興味を持った理由", 3), ("(7)", "2人とも行きたい場所", 2), ("(8)", "計画は今どうなっているか", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "") + "<p>問題を読んだら、この地図で<b>だれのメールのどこを見るか</b>を決める。</p>"))

MON = "次のア～エの中から1つ選び、記号で答えなさい。<br>"

q1 = card(1, 1, "ハルトが最初に考えた計画",
 "ハルトが最初に考えていた計画は何ですか。" + MON + en("ア Visiting traditional Japanese shops　イ Going to an amusement park<br>ウ Visiting a Japanese temple　エ Walking around the streets in Tokyo"),
 "「最初は」＝ <b>At first</b> を本文でさがす。",
 ("目じるしの言葉", dt(["英語", "意味", "あとに来るもの"], [["At first", "最初は", "最初の考え（あとで変わる）"], ["However", "しかし", "変わった考え・理由"]])),
 ("ハルトのメール❶で At first をさがす。", "問題の「最初に」と同じ意味の言葉。"),
 [("At first の文を1語ずつ", pmap(PM, 0) +
   wg("*At first,|I thought about|taking you|!to Tokyo Disneyland.", "最初は|～について考えた|君を連れていくこと|東京ディズニーランドに", "最初は、君を東京ディズニーランドに連れていこうと思った。")),
  ("言いかえ", tiles([("Tokyo Disneyland", "本文", 1), ("＝", "", 0), ("an amusement park", "選択肢：遊園地", 4)]) +
   ox([("ア", "伝統的な店", "×", "ない", ""), ("イ", "遊園地に行く", "○", "○", "ディズニーランド ＝ 遊園地"), ("ウ", "お寺", "×", "ない", ""), ("エ", "町を歩く", "×", "ない", "")]))],
 "イ", ["本文に Disneyland がないので選べない。→ 遊園地（amusement park）と<b>言いかえ</b>ている。"])

q2 = card(1, 2, "計画を変えた理由",
 "ハルトが最初に考えていた計画を変えた理由は何ですか。" + MON + en("ア Because he thinks Emma is not interested in his plan.<br>イ Because the place is too crowded.<br>ウ Because Emma likes old kimonos.<br>エ Because he thinks Emma has already visited the place in Paris."),
 "考えが変わる合図 <b>However</b>（しかし）のあとを読む。",
 ("have been to ～ ＝ ～に行ったことがある", tiles([("have been to", "行ったことがある", 1), ("＝", "", 0), ("have visited", "訪れたことがある", 1)])),
 ("At first の次の文の However をさがす。", "However のあとに「やめた理由」がある。"),
 [("However の文を1語ずつ", pmap(PM, 0) +
   wg("*However,|I think|you've already been to|!Disneyland Paris", "しかし|～と思う|君はもう行ったことがある|パリのディズニーランドに", "でも、君はもうパリのディズニーランドに行ったことがあると思う。")),
  ("選択肢を消す", ox([("ア", "エマが興味がない", "×", "ない", "そうは書いていない"), ("イ", "混みすぎている", "×", "ない", "crowded はない"),
                     ("ウ", "エマは昔の着物が好き", "×", "話", "着物は博物館の説明"), ("エ", "パリでもう行ったことがある", "○", "○", "have been to")]))],
 "エ", ["kimonos が本文にあるのでウにする。→ それは博物館の説明。理由ではない。"])

q3 = card(1, 3, "博物館について述べていたこと",
 "ハルトが東京国立博物館について述べていたことは何ですか。" + MON + en("ア It displays Japanese art and historical items.　イ It's the largest museum in Tokyo.<br>ウ It has a lot of modern art collections.　エ It's famous for anime and manga."),
 "Tokyo National Museum のすぐあとの <b>It（＝博物館）</b>の文を読む。",
 ("選択肢の言葉", dt(["英語", "意味"], [["display", "展示する"], ["historical items", "歴史的な品"], ["modern art", "現代の美術"]])),
 ("ハルトのメール❷で museum をさがし、次の It の文を読む。", "It は前に出た博物館のこと。"),
 [("It の文を1語ずつ", pmap(PM, 1) +
   wg("It has|amazing|!Japanese art,|!samurai swords,|and old kimonos.", "それはある|すばらしい|日本の美術品|侍の刀|そして昔の着物", "すばらしい日本の美術品、刀、昔の着物がある。") +
   wg("We can learn|a lot about|!Japanese history|there.", "学べる|たくさん|日本の歴史を|そこで", "そこで日本の歴史をたくさん学べる。")),
  ("選択肢を消す", ox([("ア", "日本の美術と歴史的な品を展示", "○", "○", "刀・着物 ＝ 歴史的な品"), ("イ", "東京でいちばん大きい", "×", "ない", "largest はない"),
                     ("ウ", "現代の美術がたくさん", "×", "逆", "昔の物"), ("エ", "アニメとマンガで有名", "×", "話", "秋葉原の説明")]))],
 "ア", ["エの anime は秋葉原の説明。→ どの場所の説明かを確かめる。"])

q4 = card(1, 4, "東京タワーの特別なところ",
 "ハルトによると東京タワーの特別なところは何ですか。" + MON + en("ア It looks like the Eiffel Tower and you can see city views.<br>イ There are a variety of Japanese art and historical items.<br>ウ You can learn a lot about its history.<br>エ It has a space for showing good photos."),
 "<b>Tokyo Tower!</b> のすぐあとの2文を読む。",
 ("like ～ ＝ ～のような", tiles([("like", "～のような", 4), ("the Eiffel Tower", "エッフェル塔", 1)]) + "<p>look like ～ ＝ ～のように見える・～に似ている。</p>"),
 ("ハルトのメール❷で Tokyo Tower をさがす。", "そのあとの2文が東京タワーの説明。"),
 [("2文を1語ずつ", pmap(PM, 1) +
   wg("It's|a big red tower,|!like the Eiffel Tower|in your country.", "それは～だ|大きな赤い塔|エッフェル塔のような|君の国の", "君の国のエッフェル塔のような、大きな赤い塔。") +
   wg("We can see|!the whole city|from the top", "見える|町全体が|てっぺんから", "てっぺんから町全体が見える。")),
  ("選択肢を消す", ox([("ア", "エッフェル塔に似ていて町が見える", "○", "○", "2文とも合う"), ("イ", "美術と歴史的な品", "×", "話", "博物館"), ("ウ", "歴史を学べる", "×", "話", "博物館"), ("エ", "写真を見せる場所", "×", "ない", "写真は「とれる」")]))],
 "ア", ["イ・ウは博物館の説明。→ 場所ごとに分けて読む。"])

q5 = card(1, 5, "エマが提案したこと",
 "エマが旅行に関して提案したことは何ですか。" + MON + en("ア Going to an amusement park　イ Visiting the historical area of Tokyo<br>ウ Visiting both the museum and Tokyo Tower　エ Going to the famous area for anime and electronics"),
 "エマのメールの <b>But</b>（でも）のあと ＝ エマが<b>新しく出した案</b>。",
 ("目じるしの言葉", dt(["英語", "意味", "あとに来るもの"], [["But", "でも", "新しい考え・ちがう話"], ["be famous for ～", "～で有名だ", "有名な物"]])),
 ("エマのメール❶で But をさがす。", "ハルトの案にない「新しい場所」が But のあとに出てくる。"),
 [("But の文を1語ずつ", pmap(PM, 3) +
   wg("*But|my friend|told me about|!Akihabara.", "でも|友達が|～について教えてくれた|秋葉原", "でも、友達が秋葉原のことを教えてくれた。") +
   wg("It's|famous for|^anime, manga,|^and electronics stores.", "それは～だ|～で有名|アニメ・マンガ|そして電気店", "アニメ・マンガ・電気店で有名。")),
  ("選択肢を消す", ox([("ア", "遊園地", "×", "逆", "もう行った"), ("イ", "歴史的な地域", "×", "ない", ""), ("ウ", "博物館と東京タワー", "×", "人", "ハルトの案"), ("エ", "アニメと電気製品で有名な地域", "○", "○", "秋葉原")]))],
 "エ", ["ウにする。→ 博物館と東京タワーは<b>ハルト</b>の案。エマが出したのは秋葉原。"])

q6 = card(1, 6, "秋葉原に興味を持った理由",
 "エマが秋葉原に興味を持った理由は何ですか。" + MON + en("ア Because it has many books with bright colors.　イ Because it's the center of art and music.<br>ウ Because she wants to buy anime items.　エ Because her parents advised her to visit the place."),
 "秋葉原のあとの文で、エマが<b>したいこと</b>を読む。",
 ("It would be so cool to ～ ＝ ～したらとてもすてきだろう", "<p>「～したい」という気持ちを表す言い方。to のあとが、したいこと。</p>"),
 ("秋葉原の説明の次の文を読む。", "したいことが、興味を持った理由。"),
 [("文を1語ずつ", pmap(PM, 3) +
   wg("It would be so cool|to look around|all the colorful shops|and|!buy some anime items!", "とてもすてきだろう|見て回るのは|色とりどりの店を全部|そして|アニメグッズを買う", "色とりどりの店を見て回って、アニメグッズを買えたらすてき！")),
  ("選択肢を消す", ox([("ア", "色あざやかな本がたくさん", "×", "話", "colorful なのは店"), ("イ", "美術と音楽の中心", "×", "ない", ""), ("ウ", "アニメグッズを買いたい", "○", "○", "buy some anime items"), ("エ", "両親がすすめた", "×", "人", "教えたのは友達")]))],
 "ウ", ["colorful につられてアにする。→ カラフルなのは shops（店）。本ではない。"])

q7 = card(1, 7, "2人とも行きたい場所",
 "ハルトとエマの両方が訪れようと考えている場所はどこですか。" + MON + en("ア Tokyo Skytree　イ Tokyo Tower　ウ Tokyo Adventure　エ the Eiffel Tower"),
 "場所ごとに、ハルトとエマが<b>どう思っているか</b>を表にする。",
 ("表にまとめる", tb(["場所", "ハルト", "エマ"], [["ディズニーランド", "やめた", "もう行った"], ["博物館", "○", "○"], ["<span class='r'>東京タワー</span>", "○", "○"], ["秋葉原", "書いていない", "○"]], on=[2])),
 ("エマのメールで、ハルトの案について言っている文をさがす。", "エマが「行きたい」と言った場所が、2人とも行きたい場所。"),
 [("エマの返事を1語ずつ", pmap(PM, 3) +
   wg("^The museum and Tokyo Tower|sound amazing|and|I'd love to visit them.", "博物館と東京タワーは|すばらしそう|そして|ぜひ行きたい", "博物館と東京タワーはすばらしそう。ぜひ行きたい。")),
  ("選択肢とくらべる", "<p>博物館は選択肢にない。選択肢にあるのは <span class='r'>Tokyo Tower</span>。Skytree・Tokyo Adventure（メールの件名）・エッフェル塔（パリ）は×。</p>")],
 "イ", ["件名の Tokyo Adventure（ウ）にする。→ 件名で、場所の名前ではない。"])

q8 = card(1, 8, "計画は今どうなっているか",
 "メールのやりとりから、旅行の計画は今、どうなっていると考えられますか。" + MON + en("ア They have decided to visit Tokyo Disneyland.<br>イ They are planning to go to the Tokyo National Museum.<br>ウ They are thinking about some places, like Tokyo Tower and Akihabara.<br>エ They have decided to visit only Akihabara."),
 "計画は<b>もう決まった</b>のか、<b>まだ考え中</b>か。メールの最後を読む。",
 ("決まった？ まだ？", dt(["英語", "意味"], [["have decided", "もう決めた"], ["are thinking about", "考えているところ"], ["Let's decide soon.", "早く決めよう（＝まだ決まっていない）"]])),
 ("エマのメールのいちばん最後を読む。", "最後の一言で、今どうなっているかがわかる。"),
 [("最後の文", pmap(PM, 4) +
   wg("Let's make a plan|that we both will enjoy.", "計画を立てよう|2人とも楽しめる") +
   wg("*Let's decide|soon.", "決めよう|早く", "早く決めよう。") + "<p>→ まだ<b>決まっていない</b>。have decided（もう決めた）のア・エは×。</p>"),
  ("選択肢を消す", ox([("ア", "ディズニーランドに決めた", "×", "逆", "まだ決めていない"), ("イ", "博物館に行く予定", "×", "一部", "博物館だけではない"),
                     ("ウ", "東京タワーや秋葉原などを考え中", "○", "○", "Let's decide soon"), ("エ", "秋葉原だけに決めた", "×", "逆", "まだ決めていない")]))],
 "ウ", ["have decided（もう決めた）を見落とす。→ Let's decide soon ＝ まだ決まっていない。"])

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7, q8]
