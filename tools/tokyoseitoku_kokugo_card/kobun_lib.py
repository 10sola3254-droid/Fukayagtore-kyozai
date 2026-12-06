# 古文ページの共通部品（公立 r7 の見本と同じ形）
import html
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

R, B, O, G = '#C62828', '#1E6FD9', '#EF8C00', '#7B1FA2'
def intro(title, rows, kata):
    """rows: [((色, 見出し, 本文), (色, 見出し, 本文)), ...]  kata: 古文の型（HTML）"""
    rows = [(_box(*a), _box(*b)) for a, b in rows]
    h = f'<div class="kh">{title}</div><div class="grp"><div class="t">人物と話の組み立て</div>'
    h += ''.join(f'<div class="pbox">{a}<div class="pa">→</div>{b}</div>' for a, b in rows) + '</div>'
    h += f'<div class="kata"><b class="h">古文の型</b>　{kata}</div>'
    return h

def chunks(s): return ' <span class="ksl">／</span> '.join(html.escape(c) for c in s.split('／'))

def sentences(S, dai='大問二'):
    h = (f'<div class="kh">{dai}　古文を1文ずつ読もう（原文 ／ 現代語訳）</div>'
         '<div class="klead">赤い <b>／</b> で区切った所が、原文と現代語訳で同じ場所です。黄色＝原文、青＝現代語訳。緑の表は「覚えたい古文単語」です。まず全部読んでから問題に進もう。</div>')
    for i, (g, y, ws) in enumerate(S, 1):
        h += (f'<div class="kblk"><table class="ks"><tr><td class="kno" rowspan="2">{i}</td><td class="klb">原文</td><td class="kgen">{chunks(g)}</td></tr>'
              f'<tr><td class="klb">訳</td><td class="kyaku">{chunks(y)}</td></tr></table>')
        h += '<table class="kw"><tr><td class="kwk" colspan="2">覚えたい古文単語</td></tr>' + ''.join(
            f'<tr><td class="kwk">{html.escape(a)}</td><td>{html.escape(b)}</td></tr>' for a, b in ws) + '</table></div>'
    return h
