# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("3問とも同じやり方", dt(["順番", "やること"], [["①", "2つの文を<b>上下に並べる</b>"], ["②", "<b>同じ所</b>を消して、<b>変わった所</b>だけ見る"], ["③", "変わった所の「<b>意味</b>」と「<b>形</b>」を考えて、1語を入れる"]]))

HEAD = head(5, "書きかえ（ほぼ同じ意味の文）",
    "上の文と下の文が<b>ほぼ同じ意味</b>になるように、（　）に1語を書く。",
    [("(1)", "難しい ⇔ 簡単（主語が入れかわる）", 2), ("(2)", "AもBも両方", 3), ("(3)", "surprising ⇔ surprised", 2)], extra=HOW)

q1 = card(5, 1, "主語が入れかわったら反対の意味",
 en("Riding a horse is more difficult than riding a bicycle.<br>Riding a bicycle is（　　）than riding a horse."),
 "「馬」と「自転車」が<b>入れかわった</b>。同じ意味にするには、<b>反対の意味</b>の語を入れる。",
 ("反対の語 ＋ er", dt(["語", "意味", "～より（比較級）"], [["difficult", "難しい", "more difficult"], ["easy", "簡単な", "<span class='r'>easier</span>（y → i ＋ er）"]])),
 ("2つの文の主語を見る。", "主語が入れかわったことに気づくのが一番大事。"),
 [("2つの文を上下に", two(wg("^Riding a horse|is more difficult|than|^riding a bicycle.", "馬に乗ること|より難しい|～より|自転車に乗ること"),
                       wg("^Riding a bicycle|is|!(　　)|than|^riding a horse.", "自転車に乗ること|～だ|？|～より|馬に乗ること"))),
  ("反対にする", "<p>馬は自転車より<b>難しい</b> ＝ 自転車は馬より<b>簡単だ</b>。easy → <span class='r'>easier</span>。</p>")],
 "easier", ["more easy・easyer と書く。→ easy は y を i にかえて er。"], toan=["Riding a bicycle is（ <span class='r'>easier</span> ）than riding a horse."])

q2 = card(5, 2, "AもBも両方（both A and B）",
 en("Emma enjoys jogging in the morning, and Alex does, too.<br>（　　）Emma and Alex like jogging in the morning."),
 "上の文は「エマも、アレックスも」。それを1つの主語にする語を入れる。",
 ("both A and B ＝ AもBも両方", tiles([("Both", "両方とも", 4), ("Emma", "A", 1), ("and", "と", 0), ("Alex", "B", 1)])),
 ("上の文の does, too（～もそうだ）を見る。", "2人とも同じ → both。"),
 [("2つの文を上下に", two(wg("^Emma|enjoys jogging|and|^Alex|*does, too.", "エマは|ジョギングを楽しむ|そして|アレックスは|～もそうだ"),
                       wg("!(　　)|^Emma and Alex|like jogging", "？|エマとアレックス|ジョギングが好き"))),
  ("文の最初は大文字", "<p>both → <span class='r'>Both</span>。</p>")],
 "Both", ["both と小文字で書く。→ 文の最初は大文字。"], toan=["（ <span class='r'>Both</span> ）Emma and Alex like jogging in the morning."])

q3 = card(5, 3, "surprising ⇔ surprised",
 en("It is surprising to hear that Saki won the first prize.<br>We are（　　）to hear that Saki won the first prize."),
 "主語が It（こと）から <b>We（人）</b>に変わった。人が「おどろいている」形を入れる。",
 ("ing と ed の使い分け", dt(["形", "意味", "主語"], [["surprising", "（人を）おどろかせるような", "こと・もの（It）"], ["<span class='r'>surprised</span>", "<span class='r'>（人が）おどろいている</span>", "<span class='r'>人（We）</span>"]])),
 ("2つの文の主語（It と We）を見る。", "主語が「人」なら ed の形。"),
 [("2つの文を上下に", two(wg("^It|is|*surprising|to hear …", "それは（こと）|～だ|おどろくべき|…と聞くことは"), wg("^We|are|!(　　)|to hear …", "私たちは（人）|～だ|？|…と聞いて"))),
  ("人 → ed", "<p>We are <span class='r'>surprised</span>（私たちはおどろいている）。excited・interested も同じ。</p>")],
 "surprised", ["surprising のまま書く。→ 人が主語なら surprised。"], toan=["We are（ <span class='r'>surprised</span> ）to hear that Saki won the first prize."])

CARDS = [HEAD, q1, q2, q3]
