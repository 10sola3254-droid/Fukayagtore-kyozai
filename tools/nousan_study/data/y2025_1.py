# -*- coding: utf-8 -*-
"""2025年度 第1回"""
from zu import *

S3 = [
    ("She doesn't know / {{when my birthday is}}.", "彼女は知らない / 私の誕生日がいつかを。"),
    ("English is a subject / {{which}} I like the best.", "英語は教科だ / 私がいちばん好きな。"),
    ("A very big fish {{was caught}} / in that river / yesterday.", "とても大きな魚がつかまえられた / あの川で / 昨日。"),
    ("You need to pay {{attention}} / to the teacher's advice.", "あなたは注意をはらう必要がある / 先生の助言に。"),
    ("The person {{taking}} pictures / is Daniel.", "写真をとっている人は / ダニエルだ。"),
]
W3 = [("birthday", "バースデイ", "誕生日"), ("subject", "サブジェクト", "教科"), ("like ～ the best", "ベスト", "～がいちばん好き"), ("catch - caught - caught", "コート", "つかまえる"),
      ("river", "リヴァ", "川"), ("pay attention to ～", "アテンション", "～に注意をはらう"), ("advice", "アドヴァイス", "助言"), ("take pictures", "ピクチャズ", "写真をとる")]

ZU = {
 (3, 1): zukai(
    cap("ふつうの疑問文は <b>is が前</b>") +
    blocks([("When", "疑問詞", "r"), ("is", "動詞", "o"), ("my birthday", "主語", "b"), ("?", "", "w")]),
    cap("文の中に入ると、<b>疑問詞 ＋ 主語 ＋ 動詞</b>（ふつうの順番）にもどる") +
    blocks([("She doesn't know", "彼女は知らない", "w"), ("when", "疑問詞", "r"), ("my birthday", "主語", "b"), ("is", "動詞", "o")]),
    say("know・tell・ask の後ろの when ～ は「いつ～か」。is は最後。", "🔄")),
 (3, 2): zukai(
    cap("a subject（<b>もの</b>）を後ろから説明する") +
    arrow("a subject（もの）", "which I like the best", "どんな教科？"),
    table(["前の名詞", "使う語", "例"], [["🧑 人", "who", "a girl who …"], ["📘 もの・動物", "{{which}}", "a subject {{which}} …"], ["🧑＋の", "whose", "a boy whose …（～の）"]]),
    say("もの（subject）の説明 → which")),
 (3, 3): zukai(
    cap("魚は つかまえる？ つかまえ<b>られる</b>？") +
    vs(("🎣", "人が catch する", "する側", ""), ("🐟", "魚は catch される", "される側 → 受け身", "○")),
    blocks([("A big fish", "主語（される側）", "b"), ("was", "be動詞（過去）", "o"), ("caught", "過去分詞", "r"), ("yesterday", "昨日", "g")]),
    say("受け身 ＝ be動詞 ＋ 過去分詞（catch - caught - {{caught}}）")),
 (3, 4): zukai(
    cap("pay ＝ 「はらう」。何をはらう？") +
    vs(("💴", "pay money", "お金をはらう", ""), ("👂", "pay {{attention}} to ～", "～に注意をはらう（よく聞く・見る）", "○")),
    blocks([("pay", "はらう", "g"), ("attention", "注意を", "r"), ("to", "～に", "y"), ("the teacher's advice", "先生の助言", "o")]),
    say("pay attention to ～ は1つのかたまりで覚える")),
 (3, 5): zukai(
    cap("The person を<b>後ろから</b>説明する") +
    arrow("The person（人）", "taking pictures", "何をしている人？"),
    blocks([("The person taking pictures", "主語のかたまり", "b"), ("is", "～だ", "g"), ("Daniel", "ダニエル", "o")]),
    vs(("📸", "taking pictures", "写真をとっている（～している）", "○"), ("🖼", "taken pictures", "とられた（～された）", "")),
    say("人 ＋ ～ing ＝「～している人」")),
 (4, 1): zukai(
    cap("前と後ろは<b>反対</b>の内容") +
    vs(("💸", "お金はあまりない", "", ""), ("🤝", "いつも他人を先に考えた", "", "")),
    blocks([("Although", "～だけれども", "r"), ("Kate did not have …", "文1", "b"), (",", "", "w"), ("she always thought …", "文2", "o")], "○") +
    blocks([("But", "しかし", "g"), ("Kate did not have …", "文1", "b"), (",", "", "w"), ("she …", "文2", "o")], "×"),
    say("文のはじめで2つの文をつなぐのは Although。But は2つ目の文の前。", "🔗")),
 (4, 4): zukai(
    cap("to ＋ 動詞 は3つの使い方。<b>どこにあるか</b>で見分ける") +
    vs(("🟰", "～すること", "want ／ plan の後ろ<br>planning <b>to travel</b>", "○"), ("👈", "～するための", "名詞のすぐ後ろ<br>something <b>to drink</b>", ""), ("🎯", "～するために", "動作の目的<br>went <b>to buy</b>", "")),
    blocks([("He wanted", "望んだ", "b"), ("to show", "示すこと", "r")]) + blocks([("He is planning", "計画している", "b"), ("to travel", "旅行すること", "r")]),
    say("want to ～・plan to ～ は「～すること」")),
 (4, 5): zukai(
    cap("「唯一の人」を who で説明 → さらに「～時に」を when でつける") +
    arrow("the only one", "who helped me", "どんな人？") + arrow("helped me", "when I had nothing", "いつ？"),
    slots([("who", "6", "（説明）"), ("helped", "2", "助けた"), ("me", "4", "私を"), ("when", "5", "～時に"), ("I", "3", "私が"), ("had", "1", "持っていた")], cap_="最後の nothing は（　）の外") +
    say("3番目＝me（4）、5番目＝I（3）→ 4－3", "🎯")),
}

CHK = [
 ("熟語・連語", "pay attention to ～ の意味は？", "～に注意をはらう", ["～にお金をはらう", "～に手紙を書く", "～を忘れる"], "You need to pay attention to the teacher's advice.", "先生の助言に注意をはらう必要がある。", ""),
 ("熟語・連語", "take pictures の意味は？", "写真をとる", ["絵をかく", "写真を見る", "絵を運ぶ"], "The person taking pictures is Daniel.", "写真をとっている人はダニエルだ。", ""),
 ("熟語・連語", "like ～ the best の意味は？", "～がいちばん好き", ["～がとても上手", "～が少し好き", "～がきらい"], "English is a subject which I like the best.", "英語は私がいちばん好きな教科だ。", ""),
 ("熟語・連語", "Although の意味は？", "～だけれども", ["もし～なら", "～なので", "～のあとで"], "Although Kate did not have a lot of money, she always thought about others first.", "ケイトはあまりお金がなかったけれど、いつも他人を先に考えた。", "文のはじめに置いて2つの文をつなぐ"),
 ("熟語・連語", "the only one の意味は？", "唯一の人（ただ1人）", ["最初の人", "最後の人", "1人ずつ"], "You were the only one who helped me.", "私を助けてくれたのはあなただけだった。", ""),
 ("文法", "She doesn't know (　).", "when my birthday is", ["when is my birthday", "is my birthday when", "my birthday when is"], "She doesn't know when my birthday is.", "彼女は私の誕生日がいつか知らない。", "文の中では 疑問詞＋主語＋動詞"),
 ("文法", "English is a subject (　) I like the best.", "which", ["who", "whom", "whose"], "English is a subject which I like the best.", "英語は私がいちばん好きな教科だ。", "もの → which"),
 ("文法", "A big fish (　) in that river yesterday.", "was caught", ["caught", "catches", "was catching"], "A very big fish was caught in that river yesterday.", "昨日あの川でとても大きな魚がつかまえられた。", "受け身 ＝ be ＋ 過去分詞"),
 ("文法", "The person (　) pictures is Daniel.", "taking", ["taken", "takes", "took"], "The person taking pictures is Daniel.", "写真をとっている人はダニエルだ。", "人 ＋ ～ing ＝ ～している人"),
 ("文法", "He is planning to travel. の to travel の意味は？", "旅行すること", ["旅行するために", "旅行するための", "旅行して"], "He is planning to travel around the world.", "彼は世界一周旅行を計画している。", "plan to ～ ＝ ～することを計画する"),
 ("文法", "the only one (　) helped me", "who", ["which", "what", "when"], "You were the only one who helped me when I had nothing.", "何もなかったときに助けてくれたのはあなただけだった。", "人の説明は who"),
]
