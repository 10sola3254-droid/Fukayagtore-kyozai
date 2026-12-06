# -*- coding: utf-8 -*-
from common import *

ASK5 = asklist([
    (1, "play baseball well → are（　）baseball players", "「上手に」→「上手な」"),
    (2, "like to fish → am（　）of fishing", "be ○ of ～ ＝ ～が好き"),
    (3, "～, so … → … （　）～", "理由と結果の順番が入れかわる"),
])

INTRO5 = ('<div class="lead"><b>この大問の解き方</b>　次の各組の英文がほぼ同じ内容になるように、（　）に適切な語を入れる。'
          '① 2つの文を<b>上下に並べ</b>、変わった所に印をつける　② 変わった所の「<b>意味</b>」と「<b>形</b>」の両方を考える。</div>')

q1 = qcard(1, "(1)", "", "well（上手に）→ good（上手な）",
 prob("<span class='en'>They play baseball well.<br>They are（　　）baseball players.</span>") +
 askline("「上手に野球をする」を「<b>上手な</b>野球選手だ」に言いかえる語。") +
 steps([("2つの文を並べ、変わった所を見つける。",
         chunks([("They", "彼らは", 0), ("play", "する", 0), ("baseball", "野球を", 0), ("well", "上手に", 3)]) + "<br>" +
         chunks([("They", "彼らは", 0), ("are", "～である", 0), ("(　　)", "？", 4), ("baseball players", "野球選手", 1)])),
        "空所の後ろは baseball players（<b>人</b>）。人の前に置いて「上手な」と説明する語は <b>good</b>。"]) +
 ox([("", "well　上手に", "", "動作を説明", "play baseball well"), ("", "good　上手な", "", "人・ものを説明", "good baseball players")],
    head=("", "語", "", "使い方")) +
 grp(ans("good"), touan("この形で書けば正解", "They are（ <span class='fill'>good</span> ）baseball players.<br><span class='wc'>彼らは上手な野球選手だ</span>")) +
 miss("well をそのまま入れない。（　）の後ろが名詞（players）なので good。"))

q2 = qcard(2, "(2)", "", "like ～ ＝ be fond of ～",
 prob("<span class='en'>I like to fish in the sea.<br>I am（　　）of fishing in the sea.</span>") +
 askline("「好きだ」を〈am ＋（　）＋ of〉の形で言う語。") +
 steps([("2つの文を並べ、変わった所を見つける。",
         chunks([("I", "私は", 0), ("like to fish", "釣りをするのが好き", 3), ("in the sea", "海で", 0)]) + "<br>" +
         chunks([("I", "私は", 0), ("am (　　) of fishing", "釣りをするのが好き", 4), ("in the sea", "海で", 0)])),
        "〈be ＋ ○ ＋ of ～〉で「～が好きだ」になるのは <b>be fond of ～</b>。",
        "of のあとなので fish が fishing（ing の形）に変わっている。"]) +
 grp(ans("fond"), touan("この形で書けば正解", "I am（ <span class='fill'>fond</span> ）of fishing in the sea.<br><span class='wc'>私は海で釣りをするのが好きだ</span>")) +
 miss("× fun ／ × found（つづりに注意）。fond ＝ フォンド。"))

q3 = qcard(3, "(3)", "", "理由, so 結果 ＝ 結果 because 理由",
 prob("<span class='en'>I didn't have a dictionary, so I didn't understand this word.<br>I didn't understand this word（　　）I didn't have a dictionary.</span>") +
 askline("<b>理由</b>（辞書がなかった）の前に置いて「なぜなら～だから」を表す語。") +
 steps([("2つの文を並べ、順番が入れかわったことに気づく。",
         chunks([("I didn't have a dictionary,", "理由：辞書がなかった", 2), ("so", "だから", 3), ("I didn't understand this word", "結果：わからなかった", 1)]) + "<br>" +
         chunks([("I didn't understand this word", "結果：わからなかった", 1), ("(　　)", "？", 4), ("I didn't have a dictionary", "理由：辞書がなかった", 2)])),
        "so のあとは<b>結果</b>、because のあとは<b>理由</b>。空所のあとは理由なので because。"]) +
 grp(ans("because", "since・as・for も正解"), touan("この形で書けば正解", "I didn't understand this word（ <span class='fill'>because</span> ）I didn't have a dictionary.<br><span class='wc'>辞書がなかったので、この単語がわからなかった</span>")) +
 miss("so をそのまま入れない。so のあとは「結果」。順番が入れかわったら because。"))

D5 = dict(n=5, title="書きかえ（ほぼ同じ意味の文）", pt="", head=ASK5 + INTRO5, qs=[q1, q2, q3])
