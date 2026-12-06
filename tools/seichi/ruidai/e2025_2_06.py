# -*- coding: utf-8 -*-
# 類題プリント 2025年度 第2回 英語 大問F（長文読解：説明文・歴史）
from etool import *

META = EMETA(2025, 2, "F", "長文読解（説明文）")
U = "長文読解"

QA1 = QA(1, "空所に入る「質問の文」は、すぐ後ろの答えから決める", "後ろの文が答え",
         PSG("", ["Every year, many people visit this old castle. (　) It was built about 400 years ago by a famous lord."]),
         [("", "（　）に入るものとして最も適切なものを選びなさい。"
               + CH("When was it built?", "Who lives there now?", "How many people work there?", "Why is it closed?", cols=2))], space=8)
AA1 = AP(U, "A 型の確認①", "空所に入る質問は後ろの答えから決める", "（　）のすぐ後ろ：It was built about 400 years ago …", "①",
  [("後ろの文が答えになる質問", "It was built **about 400 years ago**（約400年前に建てられた）→ 時をたずねる **When** was it built?")],
  miss=[("後ろの文を読まずに選ぶ", "書き手が自分で質問して、すぐ答える形。後ろの文が答え")])

QA2 = QA(2, "this・that が指す内容は「前の文全体」のことが多い", "前の文を日本語にまとめる",
         PSG("", ["In some countries, people stopped fighting during the Olympic Games. <u>This</u> showed that sports can bring peace."]),
         [("", "下線部 This が指す内容を選びなさい。"
               + CH("オリンピックの間、戦いをやめたこと", "オリンピックが開かれたこと", "スポーツをすること", "国がたくさんあること", cols=2))], space=8)
AA2 = AP(U, "A 型の確認②", "this が指す内容は前の文全体", "This が指す内容", "①",
  [("前の文をまとめる", "前の文：people **stopped fighting during the Olympic Games**（オリンピックの間、戦いをやめた）→ This。"),
   ("入れてたしかめる", "「オリンピックの間、戦いをやめたことは、スポーツが平和をもたらすことを示した」→ 意味が通る。")],
  miss=[("1語だけ（the Olympic Games）を指すと考える", "this は前の文の内容全体を指すことが多い")])

PASS = PSG("", [
 "When the Olympic Games start, a big fire burns in the stadium. This is the Olympic flame. (1) "
 "It comes from Olympia in Greece, the home of the ancient Olympic Games. A few months before the Games, people light the flame there with the sun's light and a special mirror.",
 "Then the flame travels to the city of the Games. Many runners carry it, one by one. This is called the torch relay. "
 "The first torch relay was held for (2) <u>the 1936 Olympic Games</u> in Berlin, Germany. More than 3,000 runners carried the flame from Greece to Berlin.",
 "(3) <u>The flame is not just a fire.</u> It is a sign of peace and friendship. Sometimes the last runner has a special message. "
 "For example, at the 1964 Tokyo Olympics, the last runner was (4) <u>Sakai Yoshinori</u>. He was a student born in Hiroshima Prefecture on August 6, 1945, "
 "the day the atomic bomb was dropped on Hiroshima. Many people felt that (5) <u>this</u> sent a strong message of peace to the world.",
 "Today, people in many countries look forward to the torch relay. For the Tokyo Olympics, the relay was stopped for a year because of COVID-19, "
 "but it started again in 2021. Through the flame, people around the world share the hope that sports can bring us together."],
 note="〔注〕flame 炎／ancient 古代の／light（火を）つける／torch たいまつ／relay リレー／sign しるし／atomic bomb 原子爆弾")
LEAD = "次の英文を読んで、あとの問いに答えなさい。" + PASS
items = [
 RQ(U, "(1)", "空所(1)　どんな質問？", "空欄(1)に入るものとして最も適切なものを選びなさい。",
    ["Who carries it?", "Where does it come from?", "How long does it burn?", "Why is it so big?"], 2,
    "空所のすぐ後ろ：It comes **from Olympia in Greece**（ギリシャのオリンピアから来る）→ 場所をたずねる **Where** does it come from?",
    [("だれが運ぶの？", "後ろが運ぶ人の話ではない"), ("どこから来るの？", "後ろの答えと合う"), ("どのくらい燃えるの？", "後ろが時間の話ではない"), ("なぜ大きいの？", "後ろが理由ではない")], cols=2),
 RQ(U, "(2)", "下線部(2)　1936年ベルリン大会", "下線部(2)についての説明として、本文の内容に合致するものを選びなさい。",
    ["初めて聖火リレーが行われた", "聖火が初めて鏡でつけられなかった", "東京で開かれた", "新型コロナで1年延期された"], 1,
    "第2段落：**The first torch relay** was held for the 1936 Olympic Games in Berlin.",
    [("", "第2段落と合う"), ("", "書いていない"), ("", "ドイツのベルリン"), ("", "東京大会のこと")], pos=4),
 RQ(U, "(3)", "下線部(3)の意味", "下線部(3)の意味として最も適切なものを選びなさい。",
    ["聖火はただの火ではない。", "聖火は火ではない。", "聖火だけが火である。", "聖火はすぐに消える火だ。"], 1,
    "**not just** 〜 ＝「ただの〜ではない」。すぐ後ろ：It is a sign of peace and friendship.（平和と友情のしるしだ）",
    [("", "not just ＝ ただの〜ではない"), ("", "just を読み落とした形"), ("", "意味が合わない"), ("", "書いていない")], pos=3),
 RQ(U, "(4)", "下線部(4)　坂井義則", "下線部(4)についての説明として本文の内容に合致するものを選びなさい。",
    ["1936年のベルリン大会で最初に聖火を運んだ", "広島に原爆が落とされた日に広島県で生まれた学生だった", "ギリシャで聖火をつけた人だった", "東京大会で金メダルをとった選手だった"], 2,
    "第3段落：He was a student **born in Hiroshima Prefecture on August 6, 1945, the day the atomic bomb was dropped** on Hiroshima.",
    [("", "1936年の話は第2段落。坂井さんではない"), ("", "第3段落と合う"), ("", "書いていない"), ("", "書いていない（最終走者）")]),
 RQ(U, "(5)", "this が指すもの", "下線部(5) this の指示する内容として最も適切なものを選びなさい。",
    ["原爆が落とされた日に広島県で生まれた人が、東京大会の最終走者だったこと", "聖火がギリシャでつけられること", "3,000人以上が聖火を運んだこと", "聖火リレーが1年止まったこと"], 1,
    "前の2文：最終走者は坂井義則 ＋ 原爆の日に広島県で生まれた学生 → **そのこと**が平和の強いメッセージを送った。",
    [("", "前の2文の内容"), ("", "第1段落の話"), ("", "第2段落の話"), ("", "第4段落の話")]),
 RQ(U, "(6)", "本文と合致するもの", "本文の内容と合致するものを選びなさい。",
    ["聖火はオリンピックが始まる日にギリシャでつけられる", "聖火リレーでは1人の走者がすべての道のりを運ぶ",
     "聖火は平和と友情のしるしである", "東京大会の聖火リレーは一度も止まらなかった"], 3,
    "第3段落：It is **a sign of peace and friendship**.",
    [("", "**A few months before** the Games（数か月前）"), ("", "Many runners carry it, one by one（1人ずつ多くの人が）"), ("", "第3段落と合う"), ("", "stopped for a year（1年止まった）")]),
]
JP = ["オリンピックが始まると、スタジアムで大きな火が燃える。これがオリンピックの聖火だ。それはどこから来るのだろうか。古代オリンピックのふるさと、ギリシャのオリンピアから来るのだ。大会の数か月前に、人々はそこで太陽の光と特別な鏡を使って火をつける。",
      "それから聖火は大会の開かれる都市へ旅をする。多くの走者が1人ずつ運ぶ。これは聖火リレーとよばれる。最初の聖火リレーは、ドイツのベルリンで開かれた1936年のオリンピックのために行われた。3,000人以上の走者が、ギリシャからベルリンまで聖火を運んだ。",
      "聖火はただの火ではない。平和と友情のしるしなのだ。ときには最終走者が特別なメッセージを持つことがある。たとえば、1964年の東京オリンピックの最終走者は坂井義則だった。彼は、広島に原子爆弾が落とされた日、1945年8月6日に広島県で生まれた学生だった。多くの人が、このことが世界に平和の強いメッセージを送ったと感じた。",
      "今日、多くの国の人々が聖火リレーを楽しみにしている。東京オリンピックでは、新型コロナウイルスのためにリレーが1年止まったが、2021年に再び始まった。聖火を通して、世界中の人々は、スポーツが私たちを1つにできるという希望を分かち合っている。"]
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2)] + READ(U, "長文読解（説明文）", LEAD, items, JP, None)
