# -*- coding: utf-8 -*-
from tk import *

PM = [("第1段落", "昨夜、ニュージーランドとオーストラリアのラグビーの試合をテレビで見た。1年に何回か試合。ブレディスローカップは日本で2回開かれた"),
      ("第2段落", "ハカ（ニュージーランドの伝統の踊り）。卒業式やスポーツの試合など、いろいろな行事で見られる"),
      ("第3段落", "質問：スポーツを見るのとするのと、どちらが好き？")]

HEAD = daimon(5, "Ms. Moore のスピーチ（ラグビー）", "12点",
    "ALT の Ms. Moore が、昨夜テレビで見た<b>ラグビーの試合</b>（ニュージーランド対オーストラリア）と、<b>ハカ</b>という踊りについて話す。最後に質問「スポーツを見るのとするのと、どちらが好き？」",
    [("問1", "（　）に入る1語を本文からぬき出す", "3点", 3), ("問2", "本文と合う文を選ぶ（日本語の選択肢）", "3点", 3), ("問3", "自分の考えを3文以上で書く", "6点", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "") + "<p>問3（6点）は、本文が読めなくても<b>型だけで書ける</b>。先に問3をやってもよい。</p>"))

q1 = (qhead("大問5 問1", "（　）に入る1語を本文からぬき出す", "3点") +
 mondai("本文の内容に合うように、（　）にあてはまる最も適切な1語を、本文中から抜き出して書きなさい。<br><span class='en'>Ms. Moore watched an international rugby match（　）New Zealand and Australia.</span>") +
 yaru("問題の文と<b>ほぼ同じ文</b>を本文でさがし、match と New Zealand の<b>間の1語</b>を写す。") +
 dougu("between A and B（A と B の間の）",
  tiles([("match", "試合", 0), ("between", "～の間の", 4), ("New Zealand", "A", 1), ("and", "と", 0), ("Australia", "B", 2)])) +
 first("本文で <b>rugby match</b> をさがす。", "問題の文と同じ言葉が第1段落にある。") +
 step(1, "第1段落", pmap(PM, 0) +
  wg("I|^watched|^the rugby match|!between|^New Zealand and Australia|on TV.", "私は|見た|ラグビーの試合|～の間の|ニュージーランドとオーストラリア|テレビで", "ニュージーランドとオーストラリアの試合をテレビで見た。")) +
 kotae("between", ["Ms. Moore watched an international rugby match（ <span class='r'>between</span> ）New Zealand and Australia."]) +
 machi(["with・of と書く。→ ぬき出しは本文の語をそのまま写す。"]))

q2 = (qhead("大問5 問2", "本文と合う文を選ぶ（日本語の選択肢）", "3点") +
 mondai("本文の内容と合うものを選びなさい。<br>ア Ms. Moore は、昨夜スタジアムでラグビーの国際試合を観戦した。<br>イ Bledisloe Cup は日本で行われたことがある。<br>"
        "ウ Haka は、スポーツの国際試合のみでみられる伝統的な踊りである。<br>エ New Zealand と Australia のラグビーの試合は毎年一回行われる。") +
 yaru("選択肢の日本語のキーワードを英語にして本文をさがし、×を消していく。") +
 dougu("キーワードを英語に",
  dt(["日本語", "英語"], [["スタジアムで", "at stadiums"], ["テレビで", "on TV"], ["日本で行われた", "held in Japan"], ["2回", "twice"], ["1年に何回か", "several times a year"]])) +
 first("本文で <b>Japan</b> をさがす。", "イの「日本」がそのまま英語である。") +
 step(1, "第1段落", pmap(PM, 0) +
  wg("It|!was held|^in Japan|!twice.", "それは|開かれた|日本で|2回", "ブレディスローカップは日本で2回開かれた。")) +
 step(2, "選択肢を消す",
  ox([("ア", "スタジアムで観戦", "×", "ない", "on TV（テレビで）見た"), ("イ", "日本で行われたことがある", "○", "○", "上の文"),
      ("ウ", "国際試合<b>のみ</b>", "×", "一部", "卒業式やほかの行事でも見られる"), ("エ", "毎年<b>一回</b>", "×", "ない", "several times a year（1年に何回か）")])) +
 kotae("イ") +
 machi(["アにする。→ stadiums は本文にあるが、Ms. Moore は<b>テレビ</b>で見た。", "ウにする。→「のみ」がつく選択肢は要注意。"]))

q3 = (qhead("大問5 問3", "自分の考えを3文以上で書く", "6点") +
 mondai("スポーツを<b>みること</b>と<b>すること</b>のどちらが好きかについて、空欄 A に3文以上の英文を書きなさい。<br>"
        "〔条件〕① 1文目は、どちらが好きかを <b>I like</b> に続けて書く。② 2文目以降は、その理由が伝わるように、2文以上で書く。") +
 yaru("① どちらが好きか（1文）＋ ② 理由（2文）＝ <b>3文</b>。型に入れるだけ。") +
 dougu("6点をとる型（3文）",
  dt(["文", "型", "ポイント"], [["1文目", "I like <b>watching sports</b> better.<br>I like <b>playing sports</b> better.", "本文の言葉をそのまま使う"],
     ["2文目", "<b>理由1</b> .", "～できる・～だ"], ["3文目", "<b>Also, 理由2</b> .", "Also＝また"]])) +
 first("理由を<b>英語で2つ書けるほう</b>を選ぶ（本当の気持ちでなくてよい）。", "採点されるのは英語の正しさ。") +
 step(1, "1文目",
  boxes([("I like", "", "fix"), ("playing", "すること", "a"), ("sports", "スポーツ", "a"), ("better.", "より好き", "a")])) +
 step(2, "2文目・3文目",
  dt(["立場", "そのまま使える文", "意味"], [["する", "Playing sports is good for my health.", "スポーツをするのは体によい。"], ["する", "Also, I can make friends on my team.", "また、チームで友達ができる。"],
     ["見る", "I can see great plays by famous players.", "有名な選手のすごいプレーが見られる。"], ["見る", "Also, I can enjoy cheering with my family.", "また、家族と応援を楽しめる。"]])) +
 kotae("下の答案の形（3文）", ["I like <span class='r'>playing sports better</span>.", "<span class='r'>Playing sports is good for my health.</span>", "<span class='r'>Also, I can make friends on my team.</span>"]) +
 machi(["I like play sports と書く。→ like のあとは playing（ing の形）。", "理由が1文だけ。→ Also, ～ で2つ目を足して、合計3文。"]))

CARDS = [HEAD, q1, q2, q3]
