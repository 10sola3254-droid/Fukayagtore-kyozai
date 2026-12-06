# -*- coding: utf-8 -*-
"""古文：人物と話の組み立て → 1文ずつ（原文／現代語訳）＋覚えたい古文単語（公立「国語見本」の大問4と同じ形）"""
import html
from kobun_data import DATA
import glob, os, importlib
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kd20*.py'))):
    DATA.update(importlib.import_module(os.path.basename(_f)[:-3]).DATA)

CSS_NOTE = 'build.py の CSS に入っている（.kh .ks .kw など）'

def _box(col, h, b):
    return f'<div class="pb" style="border-color:{col}"><div class="h" style="background:{col}">{h}</div><div class="b">{b}</div></div>'

def chunks(s): return ' <span class="ksl">／</span> '.join(html.escape(c) for c in s.split('／'))

def kobun_pages(dai, title, key):
    D = DATA[key]
    cols = ['#C62828', '#1E6FD9', '#EF8C00', '#2E7D32', '#7B1FA2', '#00838F']
    h = f'<div class="kh">大問{dai}　{html.escape(title)}　人物と話の組み立て</div><div class="grp"><div class="t">人物と話の組み立て</div>'
    rows = D['intro']
    k = 0
    for a, b in rows:
        ca = cols[k % len(cols)]; cb = cols[(k + 1) % len(cols)]; k += 2
        h += f'<div class="pbox">{_box(ca, a[0], a[1])}<div class="pa">→</div>{_box(cb, b[0], b[1])}</div>'
    h += '</div>'
    h += f'<div class="kata"><b class="h">古文の型</b>　{D["kata"]}</div>'
    h += ('<div style="break-before:page"></div>'
          f'<div class="kh">大問{dai}　古文を1文ずつ読もう（原文 ／ 現代語訳）</div>'
          '<div class="klead">赤い <b style="color:#D02020">／</b> で区切った所が、原文と現代語訳で同じ場所です。黄色＝原文、青＝現代語訳。緑の表は「覚えたい古文単語」です。'
          '<b>まず全部読んでから</b>問題に進もう。（　）は言葉をおぎなったところです。</div>')
    for i, (g, y, ws) in enumerate(D['S'], 1):
        h += (f'<div class="kblk"><table class="ks"><tr><td class="kno" rowspan="2">{i}</td><td class="klb">原文</td><td class="kgen">{chunks(g)}</td></tr>'
              f'<tr><td class="klb">訳</td><td class="kyaku">{chunks(y)}</td></tr></table>')
        if ws:
            h += '<table class="kw"><tr><td class="kwk" colspan="2">覚えたい古文単語</td></tr>' + ''.join(
                f'<tr><td class="kwk">{html.escape(a)}</td><td>{html.escape(b)}</td></tr>' for a, b in ws) + '</table>'
        h += '</div>'
    return h

CSS = """
.kh { font-size:13.5pt; color:#fff; background:#1F3A5F; padding:1.5mm 3mm; margin:0 0 2mm; font-weight:bold; border-radius:1.5mm; }
.klead { font-size:9.5pt; line-height:1.5; margin:0 0 2.5mm; }
table.ks { border-collapse:collapse; width:100%; margin:0; break-inside:avoid; }
table.ks td { vertical-align:top; padding:0.8mm 1.5mm; }
td.kno { width:7mm; color:#fff; background:#1F3A5F; font-weight:bold; text-align:center; font-size:11pt; }
td.klb { width:9mm; font-size:8.5pt; font-weight:bold; color:#555; }
td.kgen { font-size:12.5pt; font-weight:bold; line-height:1.55; background:#FDF6DC; }
td.kyaku { font-size:11pt; line-height:1.55; color:#1F3A5F; background:#EEF4FB; }
span.ksl { color:#D02020; font-weight:bold; }
.kblk { break-inside:avoid; margin:0 0 2.6mm; }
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
.kata { border:1pt solid #1F3A5F; background:#F4F7FB; border-radius:1.5mm; padding:1.5mm 3mm; font-size:10.5pt; line-height:1.6; }
.kata b.h { color:#1F3A5F; }
"""
