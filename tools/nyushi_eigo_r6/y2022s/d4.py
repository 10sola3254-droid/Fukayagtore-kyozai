# -*- coding: utf-8 -*-
from core import *

ASK4 = asklist([
    (1, "調べ学習で図書館やコンピュータなどをどう使うか（40語以上50語程度）", "下線部の質問 How will you use things, such as the library or computers for your research?"),
])

W4 = words([
    ("speech", "スピーチ", "スピーチ"), ("presentation", "プレゼンテイション", "発表"), ("effective", "イフェクティヴ", "効果的な"),
    ("deepen", "ディープン", "深める"), ("understanding", "アンダスタンディング", "理解"), ("discover", "ディスカヴァ", "発見する"),
    ("research", "リサーチ", "調査・調べること"), ("library", "ライブラリ", "図書館"), ("tablet computer", "タブレット", "タブレット型コンピュータ"),
    ("information", "インフォメイション", "情報"), ("correct", "コレクト", "正しい"), ("check", "チェック", "確かめる"),
])

P4 = passage("本文（考えを書くための英文）",
 sl("Making a speech or presentation / is effective to deepen your understanding.", "スピーチや発表をすることは / 理解を深めるのに効果的です。") +
 sl("When you make a speech or presentation, / you may discover some things / that you want to learn more about.", "スピーチや発表をするとき、 / 何かを発見するかもしれません / もっと知りたいことを。") +
 sl("To learn more, / you will need to do research.", "もっと知るためには、 / 調べる必要があるでしょう。") +
 sl("For example, / you can do this in many ways at school.", "たとえば、 / 学校ではいろいろな方法でこれができます。") +
 sl("The school library and the tablet computers / can also help you.", "学校の図書館やタブレット型コンピュータも / 助けてくれます。") +
 sl("[[1:How will you use things, / such as the library or computers / for your research?]]", "あなたはものをどのように使いますか、 / 図書館やコンピュータのような / 調べるために。"))

q1 = qcard(1, "英作文", "10点", "調べるときに何をどう使うか 40〜50語で書く",
 prob("下線部の質問に対するあなたの考えを、その理由が伝わるように、<b>40語以上50語程度</b>の英語で書きなさい。（符号は語数に含めない。英文の数は問わない。）") +
 askline("① 何を使って調べるか → ② その理由（くわしく）→ ③ もう1つの使い方や注意 → ④ まとめ。この順で書くと40語をこえる。") +
 kata(["① I will use ___the library／the Internet___ for my research.　（意見）",
       "② ___理由___ . For example, ___くわしく___ .",
       "③ ___Also／But___ , ___もう1つのこと___ .",
       "④ So, ___まとめ___ ."],
      [("I will use the school library for my research.", "私は調べるのに学校の図書館を使います。"),
       ("There are many books, and the information in books is usually correct.", "本がたくさんあり、本の情報はたいてい正しいです。"),
       ("I can also ask the librarian which book is good.", "司書の先生にどの本がよいかたずねることもできます。"),
       ("First, I will collect information on the Internet with a tablet computer.", "まずタブレットでインターネットで情報を集めます。"),
       ("But some information may be wrong, so I will check it in books.", "でもまちがった情報もあるので、本で確かめます。")],
      note="「図書館」か「コンピュータ」のどちらかに決めると書きやすい。両方使うなら<b>使う順番</b>（First … Then …）で書く。理由は「<b>そうすると何ができるか</b>」。") +
 touan("答え（例）　この形で書けば10点", "<span class='fill'>First, I will collect information using the Internet. There is a lot of information on the Internet. But there may be some wrong things, so I will go to the library and check it in books. It is important to collect correct information.</span>"
       "<br><span class='wc'>（42語。符号は数えない）</span>") +
 gen([("I will use library.", "the library", "the をつける"),
      ("理由がない", "理由を書く", "〔条件〕は「理由が伝わるように」"),
      ("There is many books.", "There are", "books は複数 → are"),
      ("30語くらいで終わる", "40語以上", "For example ／ Also で1文足す")]))

D4 = dict(n=4, title="英作文（調べ学習で使うもの）", pt="10点", head=ASK4 + W4 + P4, qs=[q1])
