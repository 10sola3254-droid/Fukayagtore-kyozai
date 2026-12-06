# -*- coding: utf-8 -*-
from core import *

ASK4 = asklist([
    (1, "キャッシュレス決済をもっと使うべきだと思うか（40語以上50語程度）", "立場＋理由2つを型に入れる"),
])

W4 = words([
    ("cashless payment", "キャッシュレス ペイメント", "キャッシュレス決済"), ("credit card", "クレディット カード", "クレジットカード"), ("electronic money", "イレクトラニック", "電子マネー"),
    ("pay", "ペイ", "支払う"), ("quickly", "クウィックリィ", "すばやく"), ("coin", "コイン", "硬貨"),
    ("carry", "キャリィ", "持ち歩く"), ("lose", "ルーズ", "なくす"), ("spend too much", "スペンド", "使いすぎる"),
    ("check", "チェック", "確かめる"), ("convenient", "コンヴィーニエント", "便利な"), ("more often", "オフン", "もっとよく"),
])

P4 = passage("問題の英文",
 sl("Some people buy things with money.", "お金で物を買う人もいます。") +
 sl("However, / these days, / many people use cashless payments, / such as credit cards or electronic money.", "しかし、 / 最近は、 / 多くの人がキャッシュレス決済を使います、 / クレジットカードや電子マネーのような。") +
 sl("Cashless payments include / IC cards and prepaid cards.", "キャッシュレス決済にはふくまれます / IC カードやプリペイドカードも。") +
 sl("[[1:Do you think / people should use that way to pay]] / [[1:more often?]]", "あなたは思いますか / 人々はその支払い方を使うべきだと / もっとよく。"))

q1 = qcard(4, "大問4", "10点", "自分の考えを40語以上50語程度で書く",
 prob("下線部の質問（Do you think people should use that way to pay more often?）に対するあなたの考えを、その理由が伝わるように、40語以上50語程度の英語で書きなさい。符号（, . ? ! など）は語数に含めません。英文の数は問いません。") +
 askline("「キャッシュレス決済をもっと使うべきか」に <b>Yes／No</b> で答え、<b>理由</b>を書く。40〜50語。") +
 kata(["① ___Yes, I do. / No, I don't.___ I think people ___should / should not___ use cashless payments more often.",
       "② First, ___理由1___ .　③ Second, ___理由2___ .",
       "④ So, ___①をもう一度___ ."],
      [("First, we can pay quickly at shops.", "第一に、店ですばやく支払えます。〔Yes〕"),
       ("Second, we don't have to carry a lot of coins.", "第二に、たくさんの硬貨を持ち歩かなくてよいです。〔Yes〕"),
       ("First, we may spend too much money.", "第一に、お金を使いすぎるかもしれません。〔No〕"),
       ("Second, some shops don't accept cashless payments.", "第二に、キャッシュレス決済を使えない店もあります。〔No〕")],
      note="Do you think ～? には Yes, I do. ／ No, I don't. で答え始める。理由は書きやすい方でよい。") +
 steps([("立場を決める → 「Yes」（理由を2つ書きやすい）。", chunks([("Yes, I do.", "はい", 4), ("I think", "私は思う", 1), ("people should use cashless payments", "人々はキャッシュレス決済を使うべき", 2)])),
        "理由を日本語で2つメモ → ① 支払いがはやい　② 硬貨を持ち歩かなくてよい。",
        "型に入れて英語にし、語数を数える（40語に足りなければ、最後に So, … を足す）。"]) +
 touan("答え（例）　この形で書けば10点",
  "Yes, I do. <span class='wc'>(3)</span> I think people should use cashless payments more often. <span class='wc'>(9)</span> First, we can pay quickly, so we don't have to wait for a long time at shops. <span class='wc'>(17)</span> "
  "Second, we don't have to carry a lot of coins. <span class='wc'>(10)</span> So, cashless payments are very convenient. <span class='wc'>(6)</span><br><span class='wc'>合計45語（40語以上50語程度）</span>") +
 gen([("Yes.（だけ）", "Yes, I do.", "Do you think ～? の答え方"),
      ("理由が1つで30語", "理由を2つ", "First, ～. Second, ～. で40語をこえる"),
      ("we don't have to carrying", "we don't have to carry", "have to のあとは元の形"),
      ("people should uses", "people should use", "should のあとは元の形")]))

D4 = dict(n=4, title="英作文（自分の考えを書く）", pt="10点", head=ASK4 + W4 + P4, qs=[q1])
