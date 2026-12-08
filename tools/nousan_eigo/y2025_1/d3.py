# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "She doesn't know（　）― 文の中の疑問文", "疑問詞のあとの語順", "1"),
    (2, "a subject（　）I like ― 教科を説明", "前の名詞が<b>もの</b>か<b>人</b>か", "2"),
    (3, "A very big fish（　）― 魚はつかまえられた", "主語が「する」側か「される」側か", "3"),
    (4, "pay（　）to ～ ― 注意をはらう", "pay とセットの語", "4"),
    (5, "The person（　）pictures ― 写真をとっている人", "名詞の後ろから説明する形", "5"),
])

q1 = qcard(1, "1", "", "文の中の疑問文（疑問詞 ＋ 主語 ＋ 動詞）",
 prob("She doesn't know (　　)." + ch("① is my birthday when", "② my birthday when is", "③ when is my birthday", "④ when my birthday is")) +
 askline("「私の誕生日が<b>いつか</b>」を、文の中に入れたときの語順。") +
 steps([("ふつうの疑問文：When <b>is</b> my birthday?（いつが私の誕生日？）", chunks([("When", "いつ", 3), ("is", "動詞", 2), ("my birthday", "主語", 1)])),
        ("文の中に入ると <b>疑問詞 ＋ 主語 ＋ 動詞</b> の順になる（? もつかない）", chunks([("when", "いつ", 3), ("my birthday", "主語", 1), ("is", "動詞", 2)]))]) +
 ans("④　when my birthday is") +
 ox([("①", "is my birthday when", "×", "語順がちがう", "疑問詞が最初に来ていない"), ("②", "my birthday when is", "×", "語順がちがう", "疑問詞が最初に来ていない"),
     ("③", "when is my birthday", "×", "語順がちがう", "ふつうの疑問文の順のまま"), ("④", "when my birthday is", "○", "○", "疑問詞 ＋ 主語 ＋ 動詞")], head=("", "選択肢", "", "理由")) +
 miss("③はよく見る形なので選びやすい。know などの後ろに入ったら「主語 ＋ 動詞」の順にもどす。"))

q2 = qcard(2, "2", "", "もの ＋ which（関係代名詞）",
 prob("English is a subject (　　) I like the best." + ch("① which", "② who", "③ whom", "④ whose")) +
 askline("a subject（教科＝<b>もの</b>）を、後ろの I like the best で説明するつなぎの語。") +
 chunks([("a subject", "教科（もの）", 1), ("which", "それを", 4), ("I like the best", "私がいちばん好きな", 2)]) +
 ans("①　which") +
 ox([("①", "which（もの）", "○", "○", "a subject はもの"), ("②", "who（人）", "×", "人ではない", "教科は人ではない"),
     ("③", "whom（人を）", "×", "人ではない", "教科は人ではない"), ("④", "whose（だれの）", "×", "形が合わない", "後ろに名詞が来る形（whose name など）")], head=("", "選択肢", "", "理由")) +
 miss("（　）の前の名詞が<b>もの・動物</b>なら which（that）、<b>人</b>なら who（that）。"))

q3 = qcard(3, "3", "", "受け身（be動詞 ＋ 過去分詞）",
 prob("A very big fish (　　) in that river yesterday." + ch("① catches", "② caught", "③ was catching", "④ was caught")) +
 askline("魚は「つかまえる」側か「<b>つかまえられる</b>」側か。") +
 steps(["主語は A very big fish（魚）。魚は人に<b>つかまえられた</b> → 受け身 ＝ be動詞 ＋ 過去分詞。",
        "yesterday → 過去 → <b>was caught</b>（catch － caught － caught）"], cap="2つの手がかり") +
 ans("④　was caught") +
 ox([("①", "catches つかまえる", "×", "形が合わない", "魚がつかまえることになる／yesterday と合わない"), ("②", "caught つかまえた", "×", "形が合わない", "魚が（何かを）つかまえたことになる"),
     ("③", "was catching つかまえていた", "×", "形が合わない", "魚がつかまえていたことになる"), ("④", "was caught つかまえられた", "○", "○", "受け身の過去")], head=("", "選択肢の意味", "", "理由")) +
 miss("主語が「する」のか「される」のかを先に決める。魚・手紙・建物などが主語なら受け身が多い。"))

q4 = qcard(4, "4", "", "pay attention to ～（～に注意をはらう）",
 prob("You need to pay (　　) to the teacher's advice." + ch("① attention", "② money", "③ respect", "④ time")) +
 askline("先生のアドバイスに「<b>注意をはらう</b>」。pay とセットの語。") +
 ans("①　attention") +
 ox([("①", "attention 注意", "○", "○", "pay attention to ～ ＝ ～に注意をはらう"), ("②", "money お金", "×", "意味が合わない", "アドバイスにお金ははらわない"),
     ("③", "respect 尊敬", "×", "意味が合わない", "アドバイスは「注意して聞く」もの。尊敬をはらう相手ではない"), ("④", "time 時間", "×", "意味が合わない", "")], head=("", "選択肢の意味", "", "理由")) +
 miss("pay は「はらう」でも、お金だけではない。pay attention to はセットで覚える。"))

q5 = qcard(5, "5", "", "名詞 ＋ ～ing（～している…）",
 prob("The person (　　) pictures is Daniel." + ch("① taken", "② takes", "③ taking", "④ took")) +
 askline("「写真を<b>とっている</b>人はダニエルだ」。文の動詞は is がもうある。") +
 steps([("文の骨組みは The person … is Daniel.（その人はダニエルだ）。動詞 is がもうあるので、（　）には動詞の形は入らない。", None),
        ("「写真をとっている人」＝ 人の後ろに <b>taking pictures</b> をつける。", chunks([("The person", "人", 1), ("taking pictures", "写真をとっている", 4), ("is Daniel", "ダニエルだ", 0)]))]) +
 ans("③　taking") +
 ox([("①", "taken とられた", "×", "形が合わない", "人が写真に「とられた」になる"), ("②", "takes とる", "×", "形が合わない", "動詞が is と2つになる"),
     ("③", "taking とっている", "○", "○", "The person taking pictures"), ("④", "took とった", "×", "形が合わない", "動詞が is と2つになる")], head=("", "選択肢の意味", "", "理由")) +
 miss("1つの文に動詞は1つ。is があるので takes ／ took は入らない。"))

D3 = dict(n=3, title="適語（句）選択", pt="", head=ASK + INTRO3, qs=[q1, q2, q3, q4, q5])
