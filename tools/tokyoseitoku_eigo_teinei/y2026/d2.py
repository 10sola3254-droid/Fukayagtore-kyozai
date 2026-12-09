# -*- coding: utf-8 -*-
from ts import *

PM = [("本文", "来年の春、新入生はクラブに入れる。フェアで先生や部員に会える。クラブに入ると友達・チームワーク・技術"),
      ("日付の表", "4/10 フェアの日　4/17 しめ切り・最初の集まり　6/15 中間チェック　9/20 文化祭"),
      ("クラブの表", "サッカー部・科学部・茶道部・音楽部・英会話部（主な活動と特ちょう）")]

DATES = [["April 10", "Club Fair Day – students visit all clubs and ask questions.", "フェアの日：全部のクラブを訪れて質問する"],
         ["April 17", "Application Deadline – students must choose at least one club and hand in their form to their home-room teacher.", "しめ切り：1つ以上選び、申込書を学級担任に出す"],
         ["April 17", "First Club Meeting – students meet other members and start activities.", "最初の集まり：部員に会い、活動を始める"],
         ["June 15", "Mid-Year Check – teachers confirm that students are happy with their clubs.", "中間チェック：先生が、満足しているか確かめる"],
         ["September 20", "Cultural Festival – many clubs perform or show their activities.", "文化祭：多くのクラブが実演・発表"]]
CLUBS = [["Football Club（サッカー部）", "Big city tournament in the summer", "夏の大きな市の大会"],
         ["Science Club（科学部）", "Chance to visit a university", "大学を訪れる機会"],
         ["Tea Ceremony（茶道部）", "Perform at the school cultural festival", "文化祭で実演する"],
         ["Music Club（音楽部）", "End-of-year concert", "年末のコンサート"],
         ["English Club（英会話部）", "Chat with foreign guests", "外国からの客とおしゃべり"]]

def dates(on):
    return tb(["日付", "英語", "意味"], DATES, on, only=True)

def clubs(on):
    return tb(["クラブ", "Special Point（特ちょう）", "意味"], CLUBS, on)

HEAD = head(2, "案内文（School Club Fair）",
    "高校の<b>クラブ紹介フェア</b>のお知らせ。前半は<b>本文</b>（クラブに入るとよいこと）、後半は<b>日付の表</b>と<b>クラブの表</b>。表の問題は、<b>さがす英語を決めて行を見つける</b>だけ。",
    [("(1)", "( ① ) 人とクラブをつなぐ語", 2), ("(2)", "( ② ) help ＋ 人 ＋ 動詞", 2), ("(3)", "大学を見学したい人のクラブ", 3), ("(4)", "4月10日の予定", 3),
     ("(5)", "申込書をだれに出すか", 3), ("(6)", "部員に初めて会う日", 3), ("(7)", "文化祭で実演するクラブ（英語の質問）", 3)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "") + "<p><b>(3)〜(7) は表だけで答えが出る。</b>本文は (1)(2) だけ。</p>"))

q1 = card(2, 1, "( ① ) 人とクラブをつなぐ語を選ぶ",
 "文中の ( ① ) に最も適する語を次のア～エの中から1つ選び、記号で答えなさい。<br>" + en("… students can meet teachers and members ( ① ) various clubs.") + ch("ア from", "イ to", "ウ by", "エ on"),
 "「先生や部員」と「様々なクラブ」を、意味が通るようにつなぐ。",
 ("人 ＋ from ～ ＝ ～から来た人", tiles([("a student", "生徒", 1), ("from", "～から来た", 4), ("Japan", "日本", 2)]) + "<p>a student from Japan ＝ 日本から来た生徒。</p>"),
 ("4つを1つずつ入れて、日本語にしてみる。", "意味が通るのは1つだけ。"),
 [("( ① ) の前後を1語ずつ", wg("students|can meet|^teachers and members|!( ① )|^various clubs", "生徒は|会える|先生や部員に|？|様々なクラブ", "生徒は、様々なクラブ（から来た）先生や部員に会える。")),
  ("入れてみる", ox([("ア", "from：クラブ<b>から来た</b>部員", "○", "○", "意味が通る"), ("イ", "to：クラブへの部員", "×", "話", "意味が通らない"),
                   ("ウ", "by：クラブによって部員", "×", "話", "意味が通らない"), ("エ", "on：クラブの上の部員", "×", "話", "意味が通らない")]))],
 "ア　from", ["members of ～（～の部員）と考えて、似ている on や by を選ぶ。→ 選択肢に of はない。「～から来た」の from。"])

q2 = card(2, 2, "( ② ) help ＋ 人 ＋ 動詞",
 "文中の ( ② ) に最も適する語を次のア～エの中から1つ選び、記号で答えなさい。<br>" + en("Joining a club ( ② ) students make new friends, practice teamwork, and learn skills.") + ch("ア lets", "イ helps", "ウ makes", "エ teaches"),
 "クラブに入ることは、生徒が友達を作るのを（どうする）か。<b>意味</b>で選ぶ。",
 ("動詞 ＋ 人 ＋ 動詞の原形", dt(["形", "意味"], [["<b>help</b> 人 ～", "人が～するのを<span class='r'>手伝う・助けになる</span>"], ["let 人 ～", "人に～させてあげる（許す）"], ["make 人 ～", "人にむりに～させる"]]) +
  "<p>teach はこの形を作れない。</p>"),
 ("文を「だれが・どうする・だれに・何を」に分ける。", "主語は Joining a club（クラブに入ること）。ここが「物」なのがヒント。"),
 [("文を1語ずつ", wg("^Joining a club|!( ② )|students|make new friends,|practice teamwork,|and learn skills.", "クラブに入ることは|？|生徒が|新しい友達を作る|チームワークを練習する|技術を学ぶ",
      "クラブに入ることは、生徒が友達を作ったり、技術を学んだりするのを（助ける）。")),
  ("意味でしぼる", ox([("ア", "lets：作らせてあげる", "×", "話", "「許す」の意味になる"), ("イ", "helps：作るのを助ける", "○", "○", "よいことの文に合う"),
                     ("ウ", "makes：むりに作らせる", "×", "話", "「むりに」の意味になる"), ("エ", "teaches", "×", "話", "この形を作れない")]))],
 "イ　helps", ["すぐ後ろの make につられて makes を選ぶ。→ 主語が「クラブに入ること」。助けになる → helps。"])

q3 = card(2, 3, "大学を見学したい人のクラブ",
 "大学を見学したいと考えている生徒にあうクラブはどこですか。次のア～エの中から1つ選び、記号で答えなさい。" + ch("ア サッカー部", "イ 吹奏楽部", "ウ 英会話部", "エ 科学部"),
 "「大学」＝ <b>university</b>。クラブの表で university がある行をさがす。",
 ("さがす英語を先に決める", dt(["日本語", "英語"], [["大学", "<b>university</b>（ユーニヴァースィティ）"], ["見学する・訪れる", "visit"]])),
 ("クラブの表の右の列（Special Point）を、上から指でたどる。", "表の問題は、さがす英語のある<b>行</b>を見つければ終わり。"),
 [("クラブの表", clubs([1]) + wg("Chance|to visit|^a university", "機会|訪れる|大学を", "大学を訪れる機会（科学部の行）"))],
 "エ　科学部", ["Music Club を「吹奏楽部」だと思い、イにする。→ 音楽部は年末のコンサート。大学は出てこない。"])

q4 = card(2, 4, "4月10日の予定を選ぶ",
 "2026年4月10日に予定されていることは何ですか。次のア～エの中から1つ選び、記号で答えなさい。<br>ア 新入生が顧問の先生に会う。　イ 新入生がチームワークや技術を習得する。<br>ウ 新入生がクラブを訪れて質問する。　エ 先生が新入生の様子を確認する。",
 "日付の表で <b>April 10</b>（4月10日）の行だけを読む。",
 ("月の名前", dt(["4月", "6月", "9月"], [["April", "June", "September"]])),
 ("日付の表の左の列で April 10 をさがす。", "1つの日付には1つの行。その行の英語だけ読めばよい。"),
 [("April 10 の行", dates([0]) + wg("students|^visit|all clubs|and|^ask questions.", "生徒は|訪れる|全部のクラブを|そして|質問する", "生徒は全部のクラブを訪れて質問する。")),
  ("選択肢を消す", ox([("ア", "顧問の先生に会う", "×", "ない", "teacher はない"), ("イ", "チームワークを習得", "×", "時", "クラブに入ってからのこと"),
                     ("ウ", "クラブを訪れて質問する", "○", "○", "visit all clubs and ask questions"), ("エ", "先生が様子を確認", "×", "時", "6月15日の行")]))],
 "ウ", ["エは表にあるが、日付が6月15日。→ 選択肢の中身が表にあっても、<b>日付</b>が合うかを確かめる。"])

q5 = card(2, 5, "申込書をだれに出すかを選ぶ",
 "新入生は申込書を4月17日までに誰に提出する必要がありますか。次のア～エの中から1つ選び、記号で答えなさい。" + ch("ア 自分の両親", "イ クラブの部長", "ウ 学級担任", "エ 顧問の先生"),
 "しめ切り（Deadline）の行で、「<b>だれに</b>」＝ <b>to のあと</b>を読む。",
 ("hand in ～ to 人 ＝ ～を人に提出する", tiles([("hand in", "提出する", 1), ("their form", "申込書を", 2), ("to", "～に", 4), ("their home-room teacher", "学級担任", 4, "だれに")])),
 ("April 17 の行のうち、Application Deadline（しめ切り）の行を見る。", "April 17 は2行ある。しめ切りの行に「出す」が書いてある。"),
 [("しめ切りの行", dates([1]) + wg("^hand in|their form|*to|!their home-room teacher", "提出する|申込書を|～に|学級担任", "申込書を学級担任に出す。")),
  ("home-room teacher ＝ 学級担任", "<p>home-room（ホームルーム）＝ 自分のクラス。そのクラスの先生 ＝ <span class='r'>学級担任</span>。</p>")],
 "ウ　学級担任", ["クラブのことだから「顧問の先生」と考える。→ 本文に書いてある人だけを選ぶ。"])

q6 = card(2, 6, "部員に初めて会う日を選ぶ",
 "新入生がクラブの部員に初めて会い、活動を始めるのはいつですか。次のア～エの中から1つ選び、記号で答えなさい。" + ch("ア 4月17日", "イ 6月15日", "ウ 新入生が決められる。", "エ 部活により異なる。"),
 "「部員に会う」＝ <b>meet other members</b> がある行の日付を見る。",
 ("さがす英語", dt(["日本語", "英語"], [["部員に会う", "meet other members"], ["活動を始める", "start activities"]])),
 ("日付の表の英語の列で meet をさがす。", "見つけた行の左の日付が答え。"),
 [("見つけた行", dates([2]) + wg("First Club Meeting|students|^meet other members|and|^start activities.", "最初のクラブの集まり|生徒は|ほかの部員に会う|そして|活動を始める", "最初の集まり：部員に会って活動を始める。")),
  ("日付を読む", "<p>この行の日付は <b>April 17</b> → <span class='r'>4月17日</span>。しめ切りと同じ日。</p>")],
 "ア　4月17日", ["4月17日はしめ切りの日だから、ちがうと思う。→ 同じ日に予定が2つある。"])

q7 = card(2, 7, "文化祭で実演するクラブ（英語の質問）",
 en("Which club performs at the school cultural festival?") + "<br>" + en("ア Football Club.　イ Tea Ceremony Club.　ウ Music Club.　エ English Club."),
 "質問を日本語にして、クラブの表で <b>perform</b> と <b>cultural festival</b> をさがす。",
 ("Which club ～? ＝ どのクラブが～？", "<p>答えは<b>クラブの名前</b>。</p>"),
 ("質問を1語ずつ日本語にする。", "質問の言葉と同じ言葉が、表の1つの行にある。"),
 [("質問を1語ずつ", wg("Which club|^performs|at the school|^cultural festival?", "どのクラブが|実演する|学校の～で|文化祭", "どのクラブが学校の文化祭で実演しますか。")),
  ("クラブの表", clubs([2]) + "<p>Perform at the school cultural festival は <b>Tea Ceremony（茶道部）</b>の行。</p>")],
 "イ　Tea Ceremony Club.", ["「演奏する」と考えて音楽部（ウ）にする。→ 音楽部は End-of-year concert（年末のコンサート）。"])

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7]
