# -*- coding: utf-8 -*-
from core import *

ASK4 = asklist([
    (1, "将来もっと多くの人が中古品を買うと思うか（40語以上50語程度）", "立場＋理由2つを型に入れる"),
])

W4 = words([
    ("used", "ユーズド", "中古の"), ("clothes", "クロウズ", "服"), ("goods", "グッズ", "品物"),
    ("online store", "アンライン ストア", "ネットの店"), ("on the other hand", "アザァ ハンド", "一方で"), ("cheap", "チープ", "安い"),
    ("save money", "セイヴ マニィ", "お金を節約する"), ("throw away", "スロウ アウェイ", "捨てる"), ("environment", "インヴァイロンメント", "環境"),
    ("quality", "クワリティ", "品質"), ("clean", "クリーン", "きれいな"), ("in the future", "フューチャァ", "将来"),
])

P4 = passage("問題の英文",
 sl("Today, / many people buy used things / such as books or clothes.", "今日、 / 多くの人が中古品を買います / 本や服のような。") +
 sl("You can buy those kinds of goods / at some shops or online stores.", "そのような品物は買えます / 店やネットの店で。") +
 sl("On the other hand, / some people like to buy new things.", "一方で、 / 新しい物を買うのが好きな人もいます。") +
 sl("[[1:Do you think / more people will buy used things]] / [[1:in the future?]]", "あなたは思いますか / もっと多くの人が中古品を買うと / 将来。"))

q1 = qcard(4, "大問4", "10点", "自分の考えを40語以上50語程度で書く",
 prob("下線部の質問（Do you think more people will buy used things in the future?）に対するあなたの考えを、その理由が伝わるように、40語以上50語程度の英語で書きなさい。符号（, . ? ! など）は語数に含めません。英文の数は問いません。") +
 askline("「将来もっと多くの人が中古品を買うか」に <b>Yes／No</b> で答え、<b>理由</b>を書く。40〜50語。") +
 kata(["① ___Yes, I do. / No, I don't.___ I think more people ___will / will not___ buy used things.",
       "② First, ___理由1___ .　③ Second, ___理由2___ .",
       "④ So, ___①をもう一度___ ."],
      [("First, used things are cheaper than new ones.", "第一に、中古品は新品より安いです。〔Yes〕"),
       ("Second, buying used things is good for the environment.", "第二に、中古品を買うことは環境によいです。〔Yes〕"),
       ("First, new things are clean and beautiful.", "第一に、新品はきれいで美しいです。〔No〕"),
       ("Second, some people don't want to use things other people used.", "第二に、ほかの人が使った物を使いたくない人もいます。〔No〕")],
      note="Do you think ～? には Yes, I do. ／ No, I don't. で答え始める。理由は書きやすい方でよい。") +
 steps([("立場を決める → 「Yes」（理由を2つ書きやすい）。", chunks([("Yes, I do.", "はい", 4), ("I think", "私は思う", 1), ("more people will buy used things", "もっと多くの人が中古品を買う", 2)])),
        "理由を日本語で2つメモ → ① 安い（お金を節約できる）　② 環境によい（捨てる物が減る）。",
        "型に入れて英語にし、語数を数える（40語に足りなければ、最後に So, … を足す）。"]) +
 touan("答え（例）　この形で書けば10点",
  "Yes, I do. <span class='wc'>(3)</span> I think more people will buy used things. <span class='wc'>(8)</span> First, used things are cheaper than new ones, so we can save money. <span class='wc'>(13)</span> "
  "Second, buying used things is good for the environment because we throw away fewer things. <span class='wc'>(15)</span> So, I think used things will be more popular. <span class='wc'>(9)</span><br><span class='wc'>合計48語（40語以上50語程度）</span>") +
 gen([("Yes.（だけ）", "Yes, I do.", "Do you think ～? の答え方"),
      ("理由が1つで30語", "理由を2つ", "First, ～. Second, ～. で40語をこえる"),
      ("use things（中古品）", "used things", "「中古の」は used（d がいる）"),
      ("cheap than", "cheaper than", "比べるときは er ＋ than")]))

D4 = dict(n=4, title="英作文（自分の考えを書く）", pt="10点", head=ASK4 + W4 + P4, qs=[q1])
