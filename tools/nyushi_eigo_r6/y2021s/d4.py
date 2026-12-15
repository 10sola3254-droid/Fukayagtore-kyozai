# -*- coding: utf-8 -*-
from core import *

ASK4 = asklist([
    (1, "小学生はもっと自然の中で過ごすべきか（40語以上50語程度）", "下線部の質問 What do you think about this?（this＝小学生はもっと自然の中で過ごすべき）"),
])

W4 = words([
    ("nature", "ネイチャァ", "自然"), ("activity", "アクティヴィティ", "活動"), ("organization", "オーガニゼイション", "団体"),
    ("chance", "チャンス", "機会"), ("spend time", "スペンド", "時間を過ごす"), ("hold", "ホウルド", "開く・開催する"),
    ("outdoor", "アウトドア", "屋外の"), ("public facilities", "パブリック ファスィリティズ", "公共施設"), ("observation", "アブザヴェイション", "観察"),
    ("farming", "ファーミング", "農業"), ("elementary school", "エレメンタリィ", "小学校"), ("agree", "アグリー", "賛成する"),
])

P4 = passage("本文（考えを書くための英文）",
 sl("Many people think / that it is good to do many activities in nature.", "多くの人は思っています / 自然の中でいろいろな活動をするのはよいことだと。") +
 sl("So, many organizations give children chances / to spend time in nature.", "だから、多くの団体が子どもたちに機会をあたえています / 自然の中で過ごす。") +
 sl("For example, / schools hold many outdoor events / to take children to places / like mountains, rivers, lakes, or the sea.", "たとえば、 / 学校はたくさんの野外行事を開きます / 子どもたちを場所に連れて行くために / 山・川・湖・海のような。") +
 sl("Museums or other public facilities also hold events / such as nature observation classes / or farming activity classes.", "博物館やほかの公共施設も行事を開きます / 自然観察教室や / 農業体験教室のような。") +
 sl("Children can do a lot of different activities in nature.", "子どもたちは自然の中でいろいろな活動ができます。") +
 sl("[[1:Some people say / that elementary school children / should spend more time in nature.]]", "言う人もいます / 小学生は / もっと自然の中で過ごすべきだと。") +
 sl("[[1:What do you think about this?]]", "あなたはこれについてどう思いますか。") +
 '<div class="note2">〔注〕nature 自然／organization 団体／public facilities 公共施設／observation 観察／farming 農業</div>')

q1 = qcard(4, "英作文", "10点", "小学生は自然の中でもっと過ごすべきか 40〜50語で書く",
 prob("下線部の質問に対するあなたの考えを、その理由が伝わるように、<b>40語以上50語程度</b>の英語で書きなさい。（符号は語数に含めない。英文の数は問わない。）") +
 askline("① 賛成か反対か → ② 理由 → ③ 例（For example）→ ④ まとめ。この順で書くと40語をこえる。") +
 kata(["① I ___agree／don't agree___ with this idea.　（意見）",
       "② ___理由___ .",
       "③ For example, ___くわしく（したこと・できること）___ .",
       "④ So, ___まとめ___ ."],
      [("I agree with this idea.", "私はこの考えに賛成です。"),
       ("Children can learn many things by doing activities in nature.", "子どもは自然の中で活動して多くのことを学べます。"),
       ("For example, if they go camping, they can cook with their friends.", "たとえばキャンプに行けば、友達と料理ができます。"),
       ("They will learn that working together is important.", "協力することが大切だと学ぶでしょう。"),
       ("I don't agree. Children also need time to study and play with friends at home.", "反対です。勉強したり家で友達と遊んだりする時間も必要です。")],
      note="賛成なら「自然の中で<b>何が学べるか・どんな体験ができるか</b>」、反対なら「<b>ほかに大切な時間</b>（勉強・安全）」を理由にすると書きやすい。自分の体験（When I was an elementary school student, …）を入れると語数がかせげる。") +
 touan("答え（例）　この形で書けば10点", "<span class='fill'>I agree with this. Activities in nature are fun, and children learn many things by doing them. For example, if they go camping, they will enjoy looking at beautiful views, fishing or cooking with their friends. By experiencing these activities, children will learn that working together is very important.</span>"
       "<br><span class='wc'>（48語。符号は数えない）</span>") +
 gen([("I am agree.", "I agree.", "agree は動詞。am はいらない"),
      ("理由がない", "理由を書く", "〔条件〕は「理由が伝わるように」"),
      ("Children can learns", "can learn", "can のあとは原形"),
      ("30語くらいで終わる", "40語以上", "For example ／ Also で1文足す")]))

D4 = dict(n=4, title="英作文（小学生と自然の中の活動）", pt="10点", head=ASK4 + W4 + P4, qs=[q1])
