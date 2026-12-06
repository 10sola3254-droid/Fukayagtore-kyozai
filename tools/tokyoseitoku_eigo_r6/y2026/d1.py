# -*- coding: utf-8 -*-
from core import *

LEAD = ('<div class="lead"><b>このプリントの使い方</b>　まず何も見ないで問題を解く。そのあと、大問ごとに<b>「この大問で聞かれること」→「単語」→「本文（スラッシュ訳）」</b>の順に読み、'
        '問ごとのカードで答え合わせをする。本文の<span class="mk" style="background:#FFF2A3">色のついたところ</span>が答えの根拠で、色は問の色と同じ。'
        '選択肢は全部に○×と「×の理由」をつけてある。<span class="small">配点は学校が公表していないので、のせていません。</span></div>')

ASK1 = asklist([
    (1, "( ① ) に入る語：famous（　）its snow monkeys", "famous とセットになる語"),
    (2, "下線部 These monkeys are special の理由", "下線部のすぐ後ろの because"),
    (3, "最初にパークを知って、訪問を提案したのはだれ", "suggested（提案した）の主語"),
    (4, "パーク内で許可されていること", "案内のルール1〜4（permitted）"),
    (5, "スミスさん一家の入場料の合計", "家族の年れい ＋ 料金表"),
    (6, "( ② ) 一家が楽しんだこと", "ルールでしてよいこと"),
    (7, "( ③ ) Can I give her some food? への答え", "ルール3（食べ物）"),
    (8, "( ④ ) 何周年のお祭りか", "1964年・2023年・Next year"),
])

W1 = words([
    ("be located in ～", "ロケイティド", "～にある"), ("forest", "フォレスト", "森"), ("since ～", "スィンス", "～から（ずっと）"),
    ("be famous for ～", "フェイマス", "～で有名だ"), ("bathe", "ベイズ", "入浴する"), ("hot spring", "ホット スプリング", "温泉"),
    ("surround", "サラウンド", "囲む"), ("observe", "オブザーヴ", "観察する"), ("habitat", "ハビタット", "生息地・すみか"),
    ("suggest", "サジェスト", "提案する"), ("entrance", "エントランス", "入り口"), ("scare", "スケア", "こわがらせる"),
    ("permit", "パーミット", "許可する"), ("admission", "アドミッション", "入場"), ("celebrate", "セレブレイト", "祝う"),
    ("anniversary", "アニヴァーサリィ", "～周年記念"), ("protect", "プロテクト", "守る"), ("precious", "プレシャス", "大切な"),
])

RULES = ('<table class="ox" style="margin:0.8mm 0 1mm"><tr><th colspan="2">【Points to remember when observing Snow Monkeys】（スノーモンキーを観察するときに覚えておくこと）</th></tr>'
 '<tr><td class="sym">1</td><td><span class="en">Keep as much distance as possible between yourself and the monkeys, and [[4:do not touch or scare them]]. [[6:You can\'t enter the spa area.]]</span><br><span class="small">猿とはできるだけ距離をとり、<b>さわったりこわがらせたりしない</b>。<b>温泉エリアには入れない</b>。</span></td></tr>'
 '<tr><td class="sym">2</td><td><span class="en">[[4:Do not bring dogs, cats, or other pets]] inside the park with you.</span><br><span class="small">犬・猫などのペットをパークに連れてこない。</span></td></tr>'
 '<tr><td class="sym">3</td><td><span class="en">[[7:Do not show or give any food to the monkeys.]]</span><br><span class="small">猿に食べ物を見せたり、あげたりしない。</span></td></tr>'
 '<tr><td class="sym">4</td><td><span class="en">[[4:Photography (camera and video) is permitted]], but do not bring your camera or mobile phone too close to the monkeys.</span><br><span class="small"><b>撮影（カメラ・ビデオ）は許可されている</b>が、カメラやスマホを猿に近づけすぎない。</span></td></tr></table>')
RULES = mk(RULES)

FEE = mk('<table class="ox" style="margin:0.4mm 0 1mm"><tr><th>Entrance fee（入場料）</th><th>General admission（一般）</th><th>Group admission（団体 20名以上）</th></tr>'
 '<tr><td>[[5:Adults (age 18 and older)]]　大人（18歳以上）</td><td>[[5:800 yen]]</td><td>680 yen</td></tr>'
 '<tr><td>[[5:Children (age 6 and older)]]　子ども（6歳以上）</td><td>400 yen</td><td>340 yen</td></tr></table>')

P1 = passage("本文（地獄谷スノーモンキーパーク）",
 para("第1段落：雪の中で温泉に入る猿で有名なパーク") +
 sl("There is a wonderful place / called Jigokudani Snow Monkey Park / in Japan.", "すばらしい場所があります / 地獄谷スノーモンキーパークと呼ばれる / 日本に。") +
 sl("This park is located / in a deep beautiful forest.", "このパークはあります / 深く美しい森の中に。") +
 sl("[[8:Since it opened in 1964]], / the park has been [[1:famous ( ① ) its snow monkeys]].", "1964年に開園してから、 / パークはスノーモンキー（で）有名です。") +
 sl("<u>These monkeys are special</u> / [[2:because they are the only monkeys in the world]] / [[2:that live in the snow / and bathe in the hot springs.]]",
    "これらの猿は特別です / なぜなら世界で唯一の猿だからです / 雪の中に住み / 温泉に入る。") +
 sl("The park is not surrounded / by the fence like a zoo, / so we can observe monkeys / in their natural habitat.", "パークは囲まれていません / 動物園のようなさくで / だから猿を観察できます / 自然の生息地で。") +
 sl("It is a very peaceful / and beautiful sight.", "それはとてもおだやかで / 美しい光景です。") +
 para("第2段落：イギリスから来たスミス一家") +
 sl("[[8:One day in the winter 2023]], / a family from England / visited the park.", "2023年の冬のある日、 / イギリスから来た家族が / パークを訪れました。") +
 sl("[[3:Emma Smith had heard of the park]] / [[3:and suggested]] / to her husband Oliver / that they visit the place / with their [[5:five-year-old]] son Liam.",
    "エマ・スミスはパークのことを聞いていて / 提案しました / 夫のオリバーに / その場所を訪れようと / 5歳の息子リアムといっしょに。") +
 sl("At the entrance of the park, / they saw many visitors from abroad / and the information of the park / was written in English.", "パークの入り口で / 外国からの多くの客を見かけ / パークの案内は / 英語で書かれていました。") +
 sl("It showed as follows.", "それには次のように書かれていました。") +
 RULES + FEE +
 para("第3段落：猿を見て楽しむ") +
 sl("They saw wild monkeys / bathing in the hot springs / just like human beings.", "一家は野生の猿を見ました / 温泉に入っている / まるで人間のように。") +
 sl("And they enjoyed [[6:( ② )]].", "そして彼らは（②）を楽しみました。") +
 sl("There was a new-born baby monkey, / and her name was Sakura.", "生まれたばかりの赤ちゃん猿がいて、 / 名前はサクラでした。") +
 sl("Liam said, / \"The baby monkey over there / is so cute! / [[7:Can I give her some food?]]\"", "リアムは言いました / 「あそこの赤ちゃん猿は / とてもかわいい！ / 食べ物をあげてもいい？」") +
 sl("Then Oliver answered, / \"[[7:( ③ )]].\"", "するとオリバーは答えました / 「（③）」") +
 sl("After spending some time / watching the monkeys, / the family decided / to try out the hot springs themselves.", "しばらく時間を過ごしたあと / 猿を見て / 家族は決めました / 自分たちも温泉に入ってみることに。") +
 para("第4段落：近くの温泉で見つけたポスター") +
 sl("They visited a nearby Japanese spa / and enjoyed the warm water.", "一家は近くの日本の温泉に行き / 温かいお湯を楽しみました。") +
 sl("Then Oliver found a poster on the wall / and said, / \"[[8:Next year]] Jigokudani Snow Monkey Park / will hold a big festival / to celebrate [[8:( ④ ) anniversary]].\"",
    "そしてオリバーはかべにポスターを見つけて / 言いました / 「来年、地獄谷スノーモンキーパークは / 大きなお祭りを開く / （④）周年を祝うために。」") +
 sl("\"Oh, nice! / Let's visit the park again!\", / Emma and Liam said in a loud voice / and smiled.", "「わあ、いいね！ / またパークに来よう！」と / エマとリアムは大きな声で言って / ほほえみました。") +
 para("第5段落：野生動物を守る大切さ") +
 sl("They had a wonderful time in Japan / and also learned about the importance / of protecting the wild animals / and their habitat.", "一家は日本ですばらしい時間を過ごし / 大切さも学びました / 野生動物を守ることの / そしてそのすみかを（守ることの）。") +
 sl("They realized / that the snow monkeys were a precious part of nature / and should be protected / for the future generations to enjoy.", "彼らは気づきました / スノーモンキーは自然の大切な一部で / 守られるべきだと / 未来の世代が楽しめるように。") +
 '<div class="note2">〔注〕bathe 入浴する／observe 観察する／habitat 生息地／permit 許可する／admission 入場</div>')

q1 = qcard(1, "(1)", "", "( ① ) に入る語を選ぶ（be famous for ～）",
 prob("文中の ( ① ) に入る単語を次のア～エの中から1つ選び、記号で答えなさい。<br><span class='en'>… the park has been famous ( ① ) its snow monkeys.</span><br><span class='ch'>ア at</span><span class='ch'>イ by</span><span class='ch'>ウ for</span><span class='ch'>エ in</span>") +
 askline("famous（有名な）とセットになって「<b>～で</b>有名だ」を作る語。") +
 link(1, [("famous ( ① ) its snow monkeys", "スノーモンキー（で）有名", "be famous for ～", "～で有名だ（セットで覚える）", "→", "問題の言葉", "使う形")]) +
 bub("前置詞は<b>前の語とのセット</b>で決まる。famous のあとに「何で有名か」を置くときは <b>for</b>。") +
 ans("ウ　for") +
 ox([("ア", "at　～で（場所・時刻）", "×", "famous とセットにならない", ""),
     ("イ", "by　～によって", "×", "famous とセットにならない", ""),
     ("ウ", "for　（famous for で）～で有名", "○", "○", "be famous for ～"),
     ("エ", "in　～の中で", "×", "famous とセットにならない", "")], head=("", "選択肢の意味", "", "理由")) +
 miss("日本語の「～で」につられて in や at を選ばない。famous のあとは for。"))

q2 = qcard(2, "(2)", "", "下線部の理由を because から見つける",
 prob("下線部（These monkeys are special）についてこのパークの猿が特別な理由を次のア～エの中から1つ選び、記号で答えなさい。<br>ア 周りをフェンスで囲まれており、野生の猿を安全に見学できるから。<br>イ ここの猿は性格が温和で、めったに争いごとが起きないから。<br>ウ 雪山の中に生息し、湧き出る温泉につかる猿はここにしかいないから。<br>エ 人間によく調教されており、雪を使って様々な芸ができるから。") +
 askline("猿が<b>特別な理由</b>。理由は because（なぜなら）のあとに書いてある。") +
 link(2, [("特別な理由", "なぜ special？", "because they are the only monkeys in the world that live in the snow and bathe in the hot springs", "雪の中に住み、温泉に入る、世界で唯一の猿だから")]) +
 bub("下線部のすぐ後ろに because がある。that live … は「どんな猿か」の説明。") +
 ans("ウ") +
 ox([("ア", "フェンスで囲まれている", "×", "逆", "The park is not surrounded by the fence（囲まれていない）"),
     ("イ", "性格がおだやか", "×", "ない", "性格の話は出てこない"),
     ("ウ", "雪山に住み温泉につかる猿はここだけ", "○", "○", "the only monkeys … live in the snow and bathe in the hot springs"),
     ("エ", "芸ができる", "×", "ない", "芸の話は出てこない")]) +
 miss("アの「フェンス」は本文に fence があるのでつられやすい。not surrounded（囲まれていない）なので逆。"))

q3 = qcard(3, "(3)", "", "「だれが」提案したかは主語で決める",
 prob("最初にこのパークのことを知って訪問しようと提案したのは誰でしたか。次のア～エの中から1つ選び、記号で答えなさい。<br><span class='ch'>ア Emma</span><span class='ch'>イ Liam</span><span class='ch'>ウ Oliver</span><span class='ch'>エ Sakura</span>") +
 askline("「<b>提案した</b>（suggested）」の<b>主語</b>はだれか。") +
 link(3, [("知って、提案した", "だれ？", "Emma Smith had heard of the park and suggested", "エマ・スミスはパークのことを聞いていて、提案した")]) +
 steps([("suggested の前にいる人をさがす。", chunks([("Emma Smith", "だれが", 4), ("had heard of the park", "パークのことを聞いていた", 1), ("and suggested", "そして提案した", 1), ("to her husband Oliver", "夫のオリバーに", 0)])),
        "to Oliver は「オリバー<b>に</b>」。オリバーは提案を<b>された</b>人。"], cap="答えの見つけ方") +
 ans("ア　Emma") +
 ox([("ア", "Emma（母）", "○", "○", "Emma Smith … suggested"),
     ("イ", "Liam（5歳の息子）", "×", "人", "いっしょに連れて行かれた子ども"),
     ("ウ", "Oliver（夫）", "×", "人", "to her husband Oliver ＝ 提案された人"),
     ("エ", "Sakura（赤ちゃん猿）", "×", "人", "猿の名前")]) +
 miss("suggested のすぐ後ろにある Oliver を選ばない。suggest to 人 ＝ 人に提案する。"))

q4 = qcard(4, "(4)", "", "ルールを「だめ」と「よい」に分ける",
 prob("パーク内で許可されていることについて、正しいものを1つ選び、記号で答えなさい。<br>ア パークで販売されている猿専用の食べ物を買って与えることができる。<br>イ 犬や猫などのペットは、一匹のみ一緒に入場することができる。<br>ウ 猿を怖がらせないように注意し、優しくなでることができる。<br>エ 猿から距離を十分にとり、カメラやビデオで撮影することができる。") +
 askline("「許可されている」＝ <b>is permitted</b>。案内のルール1〜4のうち「してよい」こと。") +
 link(4, [("許可されている", "してよいこと", "Photography (camera and video) is permitted", "撮影（カメラ・ビデオ）は許可されている")]) +
 bub("Do not ～. と You can't ～. は「<b>～してはいけない</b>」。ルールの中で「してよい」はルール4の撮影だけ。") +
 ans("エ") +
 ox([("ア", "食べ物を買って与える", "×", "逆", "ルール3 Do not show or give any food"),
     ("イ", "ペット一匹ならよい", "×", "逆", "ルール2 Do not bring dogs, cats, or other pets"),
     ("ウ", "優しくなでる", "×", "逆", "ルール1 do not touch"),
     ("エ", "距離をとって撮影する", "○", "○", "ルール1 Keep … distance ＋ ルール4 is permitted")]) +
 miss("イの「一匹のみ」のように、条件をつけた選択肢にまどわされない。ルール2はペットを全部禁止。"))

q5 = qcard(5, "(5)", "", "家族の年れいと料金表で計算する",
 prob("スミスさん一家の入場料は全部でいくらでしたか。次のア～エの中から1つ選び、記号で答えなさい。<br><span class='ch'>ア 1,360円</span><span class='ch'>イ 1,600円</span><span class='ch'>ウ 1,700円</span><span class='ch'>エ 2,000円</span>") +
 askline("家族<b>3人</b>それぞれの料金を、料金表の<b>条件（年れい）</b>で決めて合計する。") +
 link(5, [("スミスさん一家", "だれが何歳？", "Emma … her husband Oliver … their five-year-old son Liam", "エマ（大人）・オリバー（大人）・5歳のリアム"),
          ("料金の条件", "何歳から？", "Adults (age 18 and older) / Children (age 6 and older)", "大人は18歳以上／子どもは6歳以上")]) +
 steps(["<b>and older</b> ＝「～歳以上」。子どもの料金は6歳以上なので、<b>5歳のリアムはどちらにも入らない → 0円</b>（学校の解説も「入場無料」）。",
        "3人なので団体（20名以上）ではなく<b>一般</b>の料金。",
        "800円（エマ）＋ 800円（オリバー）＋ 0円（リアム）＝ <b>1,600円</b>"], cap="計算のしかた") +
 ans("イ　1,600円") +
 ox([("ア", "1,360円", "×", "団体料金", "680 ＋ 680 は20名以上の料金"),
     ("イ", "1,600円", "○", "○", "800 ＋ 800 ＋ 0"),
     ("ウ", "1,700円", "×", "計算が合わない", ""),
     ("エ", "2,000円", "×", "子どもを数えた", "800 ＋ 800 ＋ 400（5歳は6歳以上に入らない）")], head=("", "金額", "", "理由")) +
 miss("リアムを子ども料金400円にして2,000円にしない。age 6 and older（6歳以上）の条件を必ず見る。"))

q6 = qcard(6, "(6)", "", "( ② ) 楽しんだことをルールで決める",
 prob("文中の ( ② ) に最も適するものを次のア～エの中から1つ選び、記号で答えなさい。<br><span class='en'>ア the hot springs with Snow Monkeys<br>イ taking apples from trees with Snow Monkeys<br>ウ holding Snow Monkeys in their arms<br>エ taking pictures of Snow Monkeys</span>") +
 askline("パークで一家が楽しんだこと。パークでは<b>ルールで許されたこと</b>しかできない。") +
 link(6, [("they enjoyed ( ② )", "（②）を楽しんだ", "Photography (camera and video) is permitted", "撮影は許可されている（ルール4）")]) +
 bub("(4) で読んだルールをそのまま使う。温泉エリアに入る・猿をだく は禁止なので×。") +
 ans("エ") +
 ox([("ア", "猿といっしょに温泉", "×", "逆", "ルール1 You can't enter the spa area."),
     ("イ", "猿と木からりんごをとること", "×", "ない", "本文に出てこない"),
     ("ウ", "猿を腕にだくこと", "×", "逆", "ルール1 do not touch them"),
     ("エ", "猿の写真をとること", "○", "○", "ルール4 Photography … is permitted")]) +
 miss("直前の文が温泉の話なのでアを選びやすい。一家が温泉に入ったのは第4段落の、パークの外の温泉（a nearby Japanese spa）。"))

q7 = qcard(7, "(7)", "", "( ③ ) Can I ～? への答えをルールで決める",
 prob("文中の ( ③ ) に最も適するものを次のア～エの中から1つ選び、記号で答えなさい。<br><span class='en'>ア Yes, that's a good idea　　イ No, you can't do that<br>ウ Yes, bananas and apples are better　　エ No, I've already given her a lot</span>") +
 askline("リアムの「<b>食べ物をあげてもいい？</b>」に、お父さんは何と答えたか。") +
 link(7, [("Can I give her some food?", "食べ物をあげてもいい？", "Do not show or give any food to the monkeys.", "猿に食べ物を見せたりあげたりしない（ルール3）")]) +
 bub("Can I ～? は「～してもいい？」。ルール3で食べ物は禁止 → 答えは <b>No</b>。No の2つは、あとの文まで読んでくらべる。") +
 ans("イ　No, you can't do that") +
 ox([("ア", "うん、いい考えだね", "×", "逆", "ルール3で禁止"),
     ("イ", "だめ、それはできないよ", "○", "○", "ルール3 Do not … give any food"),
     ("ウ", "うん、バナナとりんごのほうがいいよ", "×", "逆", "ルール3で禁止"),
     ("エ", "いや、もうたくさんあげたよ", "×", "逆", "あげたことになり、ルールに反する")]) +
 miss("No で始まればよい、とエを選ばない。エは「もうたくさんあげた」＝あげてしまっている。"))

q8 = qcard(8, "(8)", "", "( ④ ) 年を集めて何周年かを計算する",
 prob("文中の ( ④ ) に最も適するものを次のア～エの中から1つ選び、記号で答えなさい。<br><span class='en'>… will hold a big festival to celebrate ( ④ ) anniversary.</span><br><span class='ch'>ア 60th</span><span class='ch'>イ 70th</span><span class='ch'>ウ 80th</span><span class='ch'>エ 90th</span>") +
 askline("anniversary ＝「～周年」。開園から<b>お祭りの年</b>までが何年かを計算する。") +
 link(8, [("開園した年", "", "Since it opened in 1964", "1964年（第1段落）"),
          ("今の年", "", "One day in the winter 2023", "2023年（第2段落）"),
          ("お祭りの年", "", "Next year … will hold a big festival", "来年 ＝ 2024年")]) +
 steps(["Next year はオリバーが話している<b>2023年から見た来年</b> → 2024年。",
        "2024 − 1964 ＝ <b>60</b> → 60周年 ＝ 60th"], cap="計算のしかた") +
 ans("ア　60th") +
 ox([("ア", "60周年", "○", "○", "2024 − 1964 ＝ 60"),
     ("イ", "70周年", "×", "計算が合わない", ""), ("ウ", "80周年", "×", "計算が合わない", ""), ("エ", "90周年", "×", "計算が合わない", "")], head=("", "選択肢の意味", "", "理由")) +
 miss("2023 − 1964 ＝ 59 で止めない。Next year（来年）を足して2024年で計算する。"))

D1 = dict(n=1, title="長文読解（地獄谷スノーモンキーパーク）", pt="", head=LEAD + ASK1 + W1 + P1, qs=[q1, q2, q3, q4, q5, q6, q7, q8])
