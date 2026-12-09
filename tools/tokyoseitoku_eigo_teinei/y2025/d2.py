# -*- coding: utf-8 -*-
from ts import *

PM = [("本文", "2025年、いろいろな国への海外研修旅行。（①）旅行に特別なもの。2〜4週間（②）。費用は旅行による"),
      ("旅行の表", "中国・フランス・オーストラリア・ブラジル・南アフリカ（期間・見どころ・費用）"),
      ("☆日付", "1/15 考え始める　2/1 選ぶ　3/1・4/1 支払い（2回）　5/15 荷物　6/1〜5 出発")]

TRIPS = [["China 中国", "2", "Visit Beijing and the Great Wall of China（北京と万里の長城）"],
         ["France フランス", "2.5", "See famous art and climb the Eiffel Tower（美術・エッフェル塔）"],
         ["Australia オーストラリア", "3", "Stay on a sheep farm, and go to Ayers Rock（羊の農場・エアーズロック）"],
         ["Brazil ブラジル", "3.5", "Spend 3 weeks in the Amazon Jungle（アマゾンのジャングル）"],
         ["South Africa 南アフリカ", "4", "Help at a safari park with large animals like elephants and rhinos（大型動物のサファリパーク）"]]
DATES = [["Start Thinking About a Trip　By January 15", "どの旅行か考え始める（1月15日まで）"],
         ["Choose Your Trip　By February 1", "旅行を選んで学校に伝える（2月1日まで）"],
         ["Payment Dates　First (50%) March 1 ／ Final (50%) April 1", "2回に分けて支払う（pay in two parts）"],
         ["Pack Your Bags　By May 15", "服・くつ・パスポートなどを全部つめる（5月15日まで）"],
         ["Flights and Leaving　Between June 1 and June 5", "6月の第1週に出発"]]

def trips(on, only=False):
    return tb(["国", "週", "Program Highlights（見どころ）"], TRIPS, on, only)

def dates(on):
    return tb(["☆の項目と日付", "意味"], DATES, on, only=True)

HEAD = head(2, "案内文（2025年 高校の海外研修旅行）",
    "高校の<b>海外研修旅行</b>の案内。5つの国から選べる。<b>旅行の表</b>（国・期間・見どころ）と<b>☆大事な日付</b>（選ぶ日・支払い・荷物・出発）がある。",
    [("(1)", "( ① ) trip の前の語", 2), ("(2)", "( ② ) 2〜4週間（　）", 2), ("(3)", "大型動物の世話をする国", 3), ("(4)", "フランスの期間", 3),
     ("(5)", "いつまでに選ぶか", 3), ("(6)", "支払いは何回か（英語の質問）", 3), ("(7)", "荷物をつめる最後の日（英語の質問）", 3)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "") + "<p><b>(3)〜(7) は表だけで答えが出る。</b>さがす英語を決めて、その行だけ読む。</p>"))

q1 = card(2, 1, "( ① ) trip の前の語を選ぶ",
 "文中の（ ① ）に入る語（句）を次のア～エの中から1つ選び、記号で答えなさい。<br>" + en("( ① ) trip offers something special to see and do.") + ch("ア All", "イ A lot of", "ウ Each", "エ Many"),
 "（　）のあとの <b>trip</b> に <b>s がない</b>ことを見て、「1つ」の名詞の前に置ける語を選ぶ。",
 ("1つ（単数）の前か、たくさん（複数）の前か", dt(["語", "意味", "あとの名詞"], [["<span class='r'>Each</span>", "<span class='r'>それぞれの</span>", "<span class='r'>trip（s なし）</span>"], ["All", "全部の", "trips（s あり）"], ["A lot of", "たくさんの", "trips（s あり）"], ["Many", "たくさんの", "trips（s あり）"]])),
 ("trip と offers のおしりに s があるか見る。", "trip に s がない ＝ 1つ。それに合う語は1つだけ。"),
 [("文を1語ずつ", wg("!( ① )|^trip|offers|something special|to see and do.", "？|旅行は|提供する|特別なもの|見たりしたりする", "（それぞれの）旅行は、見たりしたりする特別なものがある。")),
  ("s で決める", "<p>trip（s なし）→ <span class='r'>Each</span> trip。All・A lot of・Many なら trips になるはず。</p>")],
 "ウ　Each", ["意味だけで All や Many にする。→ trip に s がないので Each。"])

q2 = card(2, 2, "( ② ) 2〜4週間（　）",
 "文中の（ ② ）に入る語を次のア～エの中から1つ選び、記号で答えなさい。<br>" + en("The trips ( ② ) 2 to 4 weeks, and the cost depends on the trip.") + ch("ア last", "イ begin", "ウ from", "エ until"),
 "主語 The trips のあとに<b>動詞がない</b>。（　）には動詞が入る。",
 ("last ＝ （期間が）続く", dt(["語", "意味", "動詞？"], [["<span class='r'>last</span>", "<span class='r'>続く</span>", "<span class='r'>○</span>"], ["begin", "始まる", "○"], ["from", "～から", "×"], ["until", "～まで", "×"]]) + "<p>last は「最後の」のほかに、動詞で「続く」の意味がある。</p>"),
 ("文を「だれが・どうする」に分ける。", "「どうする」（動詞）がないことに気づけば、from・until は消える。"),
 [("文を1語ずつ", wg("^The trips|!( ② )|2 to 4 weeks,", "旅行は|？|2〜4週間", "旅行は2〜4週間（続く）。")),
  ("2つにしぼる", ox([("ア", "last：2〜4週間続く", "○", "○", "意味が通る"), ("イ", "begin：2〜4週間が始まる", "×", "話", "意味が通らない"),
                     ("ウ", "from", "×", "形", "動詞でない"), ("エ", "until", "×", "形", "動詞でない")]))],
 "ア　last", ["last は「最後の」だけと思ってすてる。→ 動詞の last ＝ 続く。"])

q3 = card(2, 3, "大型動物の世話をする国",
 "大型動物の世話をするプログラムを提供しているのはどこですか。次のア～エの中から1つ選び、記号で答えなさい。" + ch("ア Australia", "イ China", "ウ South Africa", "エ Amazon Jungle"),
 "「大型動物」＝ <b>large animals</b>。旅行の表の見どころの列でさがす。",
 ("さがす英語", dt(["日本語", "英語"], [["大型の", "large"], ["動物", "animals"], ["手伝う・世話する", "help"]])),
 ("表の右の列（Program Highlights）を上から指でたどる。", "large animals がある行は1つだけ。"),
 [("旅行の表", trips([4]) + wg("^Help|at a safari park|with|^large animals|like elephants and rhinos", "手伝う|サファリパークで|～がいる|大型動物|ゾウやサイのような", "ゾウやサイのような大型動物がいるサファリパークで手伝う。"))],
 "ウ　South Africa", ["アマゾンには動物がいそう、と想像でエにする。→ 表に書いてあることで決める。"])

q4 = card(2, 4, "フランスの期間",
 "フランスへの留学期間はどれくらいですか。次のア～エの中から1つ選び、記号で答えなさい。<br>" + en("ア Less than two weeks　イ More than three weeks　ウ Four weeks　エ Two and a half weeks"),
 "旅行の表で <b>France の行</b>の <b>週（Length）</b>の数字を読む。",
 ("数の言い方", dt(["英語", "意味"], [["two and a half", "2と半分（2.5）"], ["less than ～", "～より少ない"], ["more than ～", "～より多い"]])),
 ("表で France の行を見つける。", "行が決まれば、数字は1つ。"),
 [("France の行", trips([1], True) + "<p>2.5週間 ＝ <span class='r'>two and a half weeks</span>。</p>"),
  ("選択肢を消す", ox([("ア", "2週間より少ない", "×", "逆", "2.5 は2より多い"), ("イ", "3週間より多い", "×", "逆", "2.5 は3より少ない"),
                     ("ウ", "4週間", "×", "ちがう", "南アフリカの行"), ("エ", "2週間と半分", "○", "○", "2.5")]))],
 "エ", ["a half（半分）がわからずアにする。→ two and a half ＝ 2.5。"])

q5 = card(2, 5, "いつまでに選ぶか",
 "生徒たちはいつまでに留学先を選ばなくてはなりませんか。次のア～エの中から1つ選び、記号で答えなさい。<br>ア 2025年1月15日　イ 2025年2月1日　ウ 2025年3月1日　エ 2025年5月15日",
 "「選ぶ」＝ <b>choose</b> がある☆の行の日付を読む。",
 ("by ＋ 日付 ＝ ～までに", dt(["英語", "意味"], [["choose", "選ぶ"], ["By February 1", "2月1日までに"], ["must", "しなければならない"]])),
 ("☆の行の見出しで Choose をさがす。", "見出しの英語に、問題の言葉がある。"),
 [("Choose の行", dates([1]) + wg("Students|*must|^choose|their trip", "生徒は|しなければならない|選ぶ|旅行を", "生徒は旅行を選ばなければならない。")),
  ("ほかの日付は？", dt(["日付", "何の日"], [["1月15日", "考え始める"], ["<span class='r'>2月1日</span>", "<span class='r'>選ぶ</span>"], ["3月1日", "1回目の支払い"], ["5月15日", "荷物"]]))],
 "イ", ["1月15日にする。→ それは「考え<b>始める</b>」日。"])

q6 = card(2, 6, "支払いは何回か（英語の質問）",
 "次の質問に対する正しい答えを、ア～エの中から1つ選び、記号で答えなさい。<br>" + en("Question: How many payments do students need to make?<br>ア Two payments.　イ March 1, 2025 and April 1, 2025.<br>ウ To confirm their spot on the trip.　エ Each payment is 50%."),
 "<b>How many</b> ～? ＝「いくつ？」→ 答えは<b>数</b>。",
 ("質問の最初の言葉で、答えの形が決まる", dt(["質問", "答えの形"], [["How many ～?", "<span class='r'>数（Two ～）</span>"], ["When ～?", "日付"], ["Why ～?", "理由・目的（To ～）"]])),
 ("質問の How many に印をつける。", "数で答えている選択肢は1つだけ。"),
 [("質問を1語ずつ", wg("^How many|^payments|do students|need to make?", "いくつの|支払い|生徒は|する必要がある？", "生徒は何回支払う必要がありますか。")),
  ("支払いの行", dates([2]) + wg("pay|*in two parts", "支払う|2回に分けて", "2回に分けて支払う。")),
  ("答えの形で消す", ox([("ア", "2回", "○", "○", "数"), ("イ", "3月1日と4月1日", "×", "答えの形", "日付"), ("ウ", "席を確定するため", "×", "答えの形", "目的"), ("エ", "1回50％", "×", "答えの形", "割合")]))],
 "ア　Two payments.", ["日付が2つあるからとイにする。→ How many には数で答える。"])

q7 = card(2, 7, "荷物をつめる最後の日（英語の質問）",
 "次の質問に対する正しい答えを、ア～エの中から1つ選び、記号で答えなさい。<br>" + en("Question: What is the last date students should pack their luggage and be ready for the trip?<br>ア Clothes, shoes, passports, and personal items.　イ May 15, 2025.<br>ウ Between June 1 and June 5, 2025.　エ After the exact flight dates are shared."),
 "the last date（<b>最後の日</b>）→ 答えは<b>日付</b>。pack（つめる）がある☆の行を見る。",
 ("さがす英語", dt(["英語", "意味"], [["the last date", "最後の日"], ["pack", "（荷物を）つめる"], ["luggage", "荷物"]])),
 ("質問の pack を☆の行でさがす。", "Pack Your Bags の行に日付がある。"),
 [("質問を1語ずつ", wg("What is|^the last date|students should|^pack|their luggage", "何ですか|最後の日|生徒が～するべき|つめる|荷物を", "荷物をつめておく最後の日はいつですか。")),
  ("Pack の行", dates([3])),
  ("選択肢を消す", ox([("ア", "服・くつ・パスポート", "×", "答えの形", "つめる物"), ("イ", "2025年5月15日", "○", "○", "Pack Your Bags"), ("ウ", "6月1日〜5日", "×", "時", "出発の日"), ("エ", "便の日がわかったあと", "×", "時", "出発の行")]))],
 "イ　May 15, 2025.", ["6月を「旅行の前の日」と考えてウにする。→ ウは出発の日。荷物は5月15日まで。"])

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7]
