# 大問二 古文（伊曽保物語）：公立 r7 の見本と同じ「人物と話の組み立て」と「1文ずつ（原文／現代語訳）」
import html
S = [
 ("あるとき、／狐餌食をもとめかねて、／ここかしこさまよふところに、／烏肉をくはへて／木の上に居れり。",
  "あるとき、／狐がえさを見つけられないで、／あちらこちらをさまよっていたところ、／烏が肉をくわえて／木の上にいた。",
  [("もとめかぬ（求めかぬ）", "さがしても見つけられない"), ("ここかしこ", "あちらこちら"), ("くはふ（くはへ）", "口にくわえる　※読みは「くわえ」"), ("居れり（をれり）", "いた")]),
 ("狐心に思ふやう、／われこの肉を／取らまほしく覚えて、／烏のゐける木のもとに／立ち寄り、",
  "狐が心に思うには、／この肉を／奪いたいと思われて、／烏のいる木の根もとに／近寄り、",
  [("思ふやう", "思うことには"), ("まほし", "〜したい（願望）"), ("覚ゆ（おぼゆ）", "思われる・感じる"), ("ゐる（ゐける）", "いる・とまっている")]),
 ("「いかに、御辺。／御身は万の鳥の中に／すぐれてうつくしく／見えさせおはします。",
  "「もし、あなた。／あなたはたくさんの鳥の中で／すぐれて立派に／お見えになります。",
  [("いかに", "もし（呼びかけ）"), ("御辺（ごへん）・御身（おんみ）", "あなた"), ("万（よろづ）", "たくさん"), ("おはします", "いらっしゃる（うやまう言い方）")]),
 ("しかりと言へども、／少し事足り給はぬこととては、／御声の鼻声にこそ侍れ。",
  "そうは言っても、／少し不足なさっていることとしては、／お声が鼻声でございます。",
  [("しかり", "そうだ"), ("〜と言へども", "〜と言っても"), ("給ふ（たまふ）", "お〜になる（うやまう言い方）"), ("侍り（はべり）", "〜でございます（ていねいな言い方）"), ("こそ〜侍れ", "強める形（係り結び）")]),
 ("ただし、／このほど世上に申せしは、／『御声もことの外によく渡らせ給ふ。』など／申してこそ候へ。",
  "ただし、／近ごろ世間で申し上げていたことは、／『お声もことのほかすばらしい』などと／申していました。",
  [("このほど", "近ごろ"), ("世上（せじやう）", "世間"), ("ことの外（ほか）", "思いのほか・とても"), ("候ふ（さうらふ）", "〜ます（ていねいな言い方）")]),
 ("あはれ、／一節聞かまほしうこそ侍れ。」／と申しければ、",
  "ああ、／一曲聞きたくございます」／と申したところ、",
  [("あはれ", "ああ（心が動いたときの言葉）"), ("一節（ひとふし）", "一曲"), ("〜ければ", "〜したところ")]),
 ("烏この儀を／真と心得て、／さらば声を出ださんとて／口をはたけけるひまに、／つひに肉を落としぬ。",
  "烏はこのことを／本当だと思って、／それならば声を出そうと／口を開けた間に、／とうとう肉を落とした。",
  [("儀（ぎ）", "こと"), ("真（まこと）", "本当"), ("心得（こころう）", "思う・わかる"), ("さらば", "それならば"), ("〜んとて", "〜しようとして"), ("ひま", "すき・あいだ"), ("つひに", "とうとう")]),
 ("狐これを取つて／逃げ去りぬ。",
  "狐はこれを取って／逃げ去った。",
  [("〜ぬ", "〜た・〜てしまった")]),
 ("そのごとく、／人いかに褒むるといふとも、／いささか真と／思ふべからず。",
  "そのように、／人がどんなに褒めても、／少しも本当だと／思ってはいけない。",
  [("そのごとく", "そのように（ここから教え）"), ("いかに", "どんなに"), ("〜といふとも", "〜としても"), ("いささか（〜ず）", "少しも（〜ない）"), ("べからず", "〜してはいけない")]),
 ("もしこのことを／少しも信ぜば、／慢気出来せんこと／疑ひなし。",
  "もしこのことを／少しでも信じたら、／おごり高ぶる心が起こるのは／まちがいない。",
  [("〜ば（信ぜば）", "もし〜ならば"), ("慢気（まんき）", "おごり高ぶる心"), ("出来す（しゅったいす）", "起こる"), ("疑ひなし", "まちがいない")]),
 ("人の褒めんときは、／謹んで／なほへりくだるべし。",
  "人が褒めるときは、／かしこまって／いっそう控えめにするのがよい。",
  [("謹む（つつしむ）", "かしこまる・ひかえる"), ("なほ", "いっそう"), ("へりくだる", "ひかえめにする"), ("べし", "〜するのがよい")]),
]

CSS = """
.kh { font-size:14pt; color:#fff; background:#1F3A5F; padding:1.5mm 3mm; margin:0 0 2mm; font-weight:bold; }
.klead { font-size:10pt; line-height:1.5; margin:0 0 3mm; }
table.ks { border-collapse:collapse; width:100%; margin:0; break-inside:avoid; }
table.ks td { vertical-align:top; padding:0.8mm 1.2mm; }
td.kno { width:6mm; color:#fff; background:#1F3A5F; font-weight:bold; text-align:center; font-size:11pt; }
td.klb { width:8mm; font-size:8.5pt; font-weight:bold; color:#555; }
td.kgen { font-size:12.5pt; font-weight:bold; line-height:1.55; background:#FDF6DC; }
td.kyaku { font-size:11pt; line-height:1.55; color:#1F3A5F; background:#EEF4FB; }
span.ksl { color:#D02020; font-weight:bold; }
.kblk { break-inside:avoid; margin:0 0 3mm; }
table.kw { border-collapse:collapse; width:100%; margin:0.6mm 0 0; }
table.kw td { font-size:9pt; padding:0.3mm 1.5mm; border-bottom:0.5pt solid #ccc; line-height:1.35; }
td.kwk { width:55mm; font-weight:bold; color:#2E7D32; }
.pbox { display:flex; align-items:center; gap:2mm; margin:1.5mm 0; }
.pb { flex:1; border:1.4pt solid; border-radius:1.5mm; overflow:hidden; font-size:10.5pt; }
.pb .h { color:#fff; font-weight:bold; font-size:9.5pt; padding:0.3mm 2mm; }
.pb .b { padding:1mm 2mm; line-height:1.45; }
.pa { font-size:15pt; color:#555; }
.grp { border:1.4pt solid #2E7D32; border-radius:2mm; padding:1.5mm 2.5mm; margin:0 0 3mm; }
.grp .t { color:#2E7D32; font-weight:bold; font-size:11pt; }
.kata { border:1pt solid #1F3A5F; background:#F4F7FB; border-radius:1.5mm; padding:1.5mm 3mm; font-size:10.5pt; line-height:1.55; }
.kata b.h { color:#1F3A5F; }
"""

def _box(col, h, b):
    return f'<div class="pb" style="border-color:{col}"><div class="h" style="background:{col}">{h}</div><div class="b">{b}</div></div>'

def intro():
    R, B, O, G = '#C62828', '#1E6FD9', '#EF8C00', '#7B1FA2'
    rows = [
        (_box(R, '狐', 'えさがなく、烏がくわえている<b>肉がほしい</b>'), _box(B, '烏', '肉をくわえて<b>木の上</b>にいる')),
        (_box(O, '狐のことば（「　」の中）', '「あなたは美しい。でも声が鼻声。<br>世間ではよい声と言う。<b>一曲聞きたい</b>」'), _box(R, 'けっか', '烏が歌おうと<b>口を開けて肉を落とし</b>、狐が取って逃げた')),
        (_box(G, 'そのごとく（ここから教え）', '人がどんなにほめても、<b>本当だと思ってはいけない</b>'), _box(G, '教え（さいごの一文）', 'ほめられたら、かしこまって<b>いっそうひかえめに</b>するのがよい')),
    ]
    h = '<div class="kh">大問二　古文（『伊曽保物語』）</div><div class="grp"><div class="t">人物と話の組み立て</div>'
    h += ''.join(f'<div class="pbox">{a}<div class="pa">→</div>{b}</div>' for a, b in rows) + '</div>'
    h += ('<div class="kata"><b class="h">古文の型</b>　①かぎかっこでだれが話しているかを区切る（「いかに、御辺。……侍れ。」＝狐が烏に言ったことば）'
          '　②主語がないときは、前に動いた人が主語　③語頭以外の「は・ひ・ふ・へ・ほ」→「わ・い・う・え・お」'
          '　④たとえ話のあとの「そのごとく（そのように）」から後が、作者の言いたい教え</div>')
    return h

def chunks(s): return ' <span class="ksl">／</span> '.join(html.escape(c) for c in s.split('／'))

def sentences():
    h = ('<div class="kh">大問二　古文を1文ずつ読もう（原文 ／ 現代語訳）</div>'
         '<div class="klead">赤い <b>／</b> で区切った所が、原文と現代語訳で同じ場所です。黄色＝原文、青＝現代語訳。緑の表は「覚えたい古文単語」です。まず全部読んでから問題に進もう。</div>')
    for i, (g, y, ws) in enumerate(S, 1):
        h += (f'<div class="kblk"><table class="ks"><tr><td class="kno" rowspan="2">{i}</td><td class="klb">原文</td><td class="kgen">{chunks(g)}</td></tr>'
              f'<tr><td class="klb">訳</td><td class="kyaku">{chunks(y)}</td></tr></table>')
        h += '<table class="kw"><tr><td class="kwk" colspan="2">覚えたい古文単語</td></tr>' + ''.join(
            f'<tr><td class="kwk">{html.escape(a)}</td><td>{html.escape(b)}</td></tr>' for a, b in ws) + '</table></div>'
    return h
