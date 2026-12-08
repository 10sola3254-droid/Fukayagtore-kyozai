# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "My family（　）in London five years ago", "five years ago ＝ はっきりした過去", "1"),
    (2, "The shoes（　）look expensive ― あなたがはいているくつ", "名詞 ＋ 主語 ＋ 動詞", "2"),
    (3, "祖母の息子は私の（　）", "家族の関係を図にする", "3"),
    (4, "Where was my key（　）? ― 見つけられた", "was ＋ ？", "4"),
    (5, "as（　）as you can ― できるだけ速く", "as ～ as の間はもとの形", "5"),
])

q1 = qcard(1, "1", "", "ago → 過去形",
 prob("My family (　　) in London five years ago." + ch("① have lived", "② live", "③ lived", "④ lives")) +
 askline("five years <b>ago</b>（5年前）＝ はっきりした過去。") +
 ans("③　lived") +
 ox([("①", "have lived", "×", "形が合わない", "現在完了は ago と使えない"), ("②", "live", "×", "時がちがう", "現在の形"),
     ("③", "lived", "○", "○", "ago ＝ 過去形"), ("④", "lives", "×", "時がちがう", "現在の形")], head=("", "選択肢", "", "理由")) +
 miss("「住んでいた」から現在完了を選ばない。ago ／ yesterday ／ last ～ があれば過去形。"))

q2 = qcard(2, "2", "", "名詞 ＋ 主語 ＋ 動詞（あなたが～している…）",
 prob("The shoes (　　) look expensive." + chl("① are wearing", "② that are wearing", "③ that you are worn", "④ you are wearing")) +
 askline("「<b>あなたがはいている</b>くつは高そうに見える」。文の動詞は look がもうある。") +
 chunks([("The shoes", "くつは", 1), ("you are wearing", "あなたがはいている", 4), ("look expensive", "高そうに見える", 2)]) +
 ans("④　you are wearing") +
 ox([("①", "are wearing", "×", "形が合わない", "くつが（何かを）はいていることになる／動詞が2つ"), ("②", "that are wearing", "×", "形が合わない", "くつが「はいている」側になる"),
     ("③", "that you are worn", "×", "形が合わない", "you are worn ＝ あなたがはかれる（受け身）"), ("④", "you are wearing", "○", "○", "名詞 ＋ 主語 ＋ 動詞（that が省略）")], head=("", "選択肢", "", "理由")) +
 miss("はいているのは「あなた」。くつ（the shoes）の後ろに〈you ＋ 動詞〉を置いて説明する。"))

q3 = qcard(3, "3", "", "祖母の息子 ＝ おじ",
 prob("John is my grandmother's son. He is my (　　)." + ch("① aunt", "② brother", "③ child", "④ uncle")) +
 askline("祖母の<b>息子</b>（男）は、私から見て何か。") +
 steps(["祖母の息子 ＝ 父か、父の兄弟（男）。選択肢に father がないので → <b>おじ</b>。", "John は男の名前 → aunt（おば）ではなく <b>uncle</b>（おじ）。"], cap="家族の関係") +
 ans("④　uncle") +
 ox([("①", "aunt おば", "×", "形が合わない", "女性"), ("②", "brother 兄弟", "×", "関係がちがう", "兄弟は親の息子"),
     ("③", "child 子ども", "×", "関係がちがう", "祖母の子は親の世代"), ("④", "uncle おじ", "○", "○", "祖母の息子（男）")], head=("", "選択肢の意味", "", "理由")) +
 miss("aunt（おば）と uncle（おじ）、niece（めい）と nephew（おい）をセットで覚える。"))

q4 = qcard(4, "4", "", "受け身の疑問文（was ＋ 過去分詞）",
 prob("Where was my key (　　)?" + ch("① find", "② finding", "③ found", "④ to find")) +
 askline("「私のかぎはどこで<b>見つけられた</b>のか」。主語は my key（もの）。") +
 steps(["前に be動詞 <b>was</b> → 進行形（was ～ing）か受け身（was ＋ 過去分詞）。",
        "かぎは「見つける」側ではなく「<b>見つけられる</b>」側 → 受け身 <b>found</b>。"], cap="2つの手がかり") +
 ans("③　found") +
 ox([("①", "find", "×", "形が合わない", "was find とは言わない"), ("②", "finding", "×", "形が合わない", "かぎが何かを見つけていたことになる"),
     ("③", "found（過去分詞）", "○", "○", "was found ＝ 見つけられた"), ("④", "to find", "×", "形が合わない", "")], head=("", "選択肢", "", "理由")) +
 miss("疑問文になっても受け身の形（was ＋ 過去分詞）は同じ。Where は最初に出ているだけ。"))

q5 = qcard(5, "5", "", "as ～ as you can（できるだけ～）",
 prob("Please walk as (　　) as you can." + ch("① fast", "② faster", "③ more slowly", "④ slower")) +
 askline("as ～ as you can ＝「<b>できるだけ</b>～」。as と as の間の形。") +
 bub("as と as の間には <b>-er や more をつけない、もとの形</b>が入る。") +
 ans("①　fast") +
 ox([("①", "fast（もとの形）", "○", "○", "as fast as you can ＝ できるだけ速く"), ("②", "faster（比較級）", "×", "形が合わない", "比較級は than とセット"),
     ("③", "more slowly（比較級）", "×", "形が合わない", ""), ("④", "slower（比較級）", "×", "形が合わない", "")], head=("", "選択肢", "", "理由")) +
 miss("as ～ as の間に比較級（-er ／ more）は入らない。選択肢でもとの形は① fast だけ。"))

D3 = dict(n=3, title="適語（句）選択", pt="", head=ASK + INTRO3, qs=[q1, q2, q3, q4, q5])
