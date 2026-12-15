# -*- coding: utf-8 -*-
"""類題プリント（大問別）の組版。形（ひろ 2026-12-06）：
A 型の確認（1つの型につき2問）→ 次のページから A の答えと解説
B 本番と同じ形の類題1セット → 次のページから B の答えと解説
部品は ../nyushi_sugaku2026_r4/lib.py（くわしい解説 r4〜r9 と同じ見た目）を使う。"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'nyushi_sugaku2026_r4'))
from lib import *          # noqa
import build as _b         # CSS

CSS2 = r'''
.ttl { border-bottom: 3px solid #1f4e79; margin-bottom: 3mm; padding-bottom: 1mm; display:flex; align-items:flex-end; gap:4mm; }
.ttl .t1 { font-size: 17pt; white-space: nowrap; font-weight: bold; color: #1f4e79; }
.ttl .t2 { font-size: 10pt; color: #333; }
.sec { color: #fff; font-weight: bold; font-size: 14pt; padding: 1.2mm 4mm; margin: 0 0 2.5mm; border-radius: 1.2mm; }
.sec.a { background: #2e7d32; } .sec.b { background: #1f4e79; } .sec.ans { background: #c00000; }
.sec small { font-size: 10.5pt; font-weight: normal; margin-left: 3mm; }
.kgrp { border: 1.5px solid #2e7d32; border-radius: 2mm; margin-bottom: 2.5mm; overflow: hidden; }
.kgrp .kh { background: #e8f5e9; color: #1b5e20; font-weight: bold; font-size: 12.5pt; padding: 0.8mm 3mm; }
.kgrp .kh .kn { background:#2e7d32; color:#fff; padding:0 2mm; border-radius:1mm; margin-right:2mm; }
.kgrp .kb { display: flex; }
.kgrp .cell { flex: 1; padding: 1.5mm 3mm; border-right: 1px dashed #9e9e9e; min-width: 0; }
.kgrp .cell:last-child { border-right: none; }
.cell .q { font-size: 12pt; line-height: 1.65; }
.cell .qn { font-weight: bold; color: #2e7d32; margin-right: 1.5mm; }
.space { border-top: 1px dotted #bbb; margin-top: 1mm; color: #aaa; font-size: 8.5pt; }
.bq { border-bottom: 1px solid #ccc; padding: 1.5mm 0 1mm; }
.bq .q { font-size: 12pt; line-height: 1.7; }
.bq .qn { font-weight: bold; color: #1f4e79; margin-right: 1.5mm; font-size: 13pt; }
.bq .flex { display: flex; gap: 4mm; align-items: flex-start; }
.bq .flex > div:first-child { flex: 1; }
.bgrid { display: grid; grid-template-columns: 1fr 1fr; column-gap: 5mm; }
.akh { color: #1b5e20; font-weight: bold; font-size: 12.5pt; border-bottom: 2px solid #2e7d32; margin: 1mm 0 1.5mm; }
.ac { border: 1.2px solid #bbb; border-radius: 1.5mm; padding: 1.2mm 3mm; margin-bottom: 2mm; }
.ac .rq { padding-right: 20mm !important; font-size: 10pt; color: #444; background: #f4f4f4; padding: 0.5mm 2mm; margin-bottom: 0.8mm; }
.ac .ans { margin: 0.5mm 0; }
.ac .ans .av { font-size: 13.5pt; }
.apair { display: flex; gap: 3mm; } .apair > .ac { flex: 1; min-width: 0; }
.chk { float: right; font-size: 9.5pt; color: #555; border: 1px solid #999; padding: 0 2mm; border-radius: 1mm; }
.ref { font-size: 9.5pt; color: #555; }
.choice { margin-left: 4mm; }
.ac table.calc tr { display: block; margin-bottom: 0.4mm; }
.ac table.calc td { display: block; padding: 0.2mm 0; }
.ac table.calc td.n { padding-left: 5mm; line-height: 1.3; font-size: 10pt; }
.ac table.calc td.f .katex { font-size: 1.1em; }
.tree { max-width: 62mm; }
.ac table.hs td.nt { white-space: nowrap; }
'''

JS = r"""
(function(){
  const blocks=[...document.querySelectorAll('#flow > div:not(.body)')];
  const book=document.getElementById('book');
  const tpl=document.getElementById('tpl');
  function newPage(){const p=tpl.content.firstElementChild.cloneNode(true);book.appendChild(p);return p.querySelector('.body');}
  let body=newPage();
  const over=()=>body.scrollHeight>body.clientHeight+1;
  blocks.forEach(b=>{
    if(b.classList.contains('brk')){ if(body.children.length) body=newPage(); return; }
    body.appendChild(b);
    if(over() && body.children.length>1){ b.remove(); const pv=body.lastElementChild; const keep=(pv&&pv.classList.contains('akh')&&body.children.length>1); if(keep) pv.remove(); body=newPage(); if(keep) body.appendChild(pv); body.appendChild(b); }
  });
  const ps=[...document.querySelectorAll('#book .page')];
  ps.forEach((p,k)=>{p.querySelector('.pn').textContent='- '+(k+1)+' -';});
  document.getElementById('flow').remove();
})();
"""

BRK = '<div class="brk"></div>'


def title(t1, t2=''):
    return '<div class="ttl"><span class="t1">%s</span><span class="t2">%s</span></div>' % (t1, t2)


def sec(kind, t, small=''):
    return '<div class="sec %s">%s%s</div>' % (kind, t, ('<small>%s</small>' % small) if small else '')


def space(h):
    return '<div class="space" style="height:%dmm">ここに解こう</div>' % h if h else ''


def kgroup(no, name, cells):
    """A：1つの型に2問。cells = [(問題html, 解く場所mm, 図html or '', 図幅mm)]"""
    cs = ''
    for i, c in enumerate(cells):
        q, h = c[0], c[1]
        fig = c[2] if len(c) > 2 else ''
        fw = c[3] if len(c) > 3 else 40
        inner = '<div class="q"><span class="qn">%s-%d</span>%s</div>' % (no, i + 1, q)
        if fig and fw >= 60:
            inner += '<div style="width:%dmm;margin:1mm auto 0">%s</div>' % (fw, fig)
        elif fig:
            inner = '<div style="display:flex;gap:2mm;align-items:flex-start"><div style="flex:1">%s</div><div style="width:%dmm;flex:none">%s</div></div>' % (inner, fw, fig)
        cs += '<div class="cell">%s%s</div>' % (inner, space(h))
    return '<div class="kgrp"><div class="kh"><span class="kn">%s</span>%s</div><div class="kb">%s</div></div>' % (no, name, cs)


def bq(no, q, h, fig='', fw=55):
    """B：本番と同じ形の1問"""
    inner = '<div class="q"><span class="qn">%s</span>%s</div>' % (no, q)
    if fig:
        inner = '<div class="flex"><div>%s</div><div style="width:%dmm;flex:none">%s</div></div>' % (inner, fw, fig)
    return '<div class="bq">%s%s</div>' % (inner, space(h))


def ac(no, q, ans, body='', fig='', fw=50):
    """A の答え1つ分（問題の再掲・答え・ステップ）"""
    b = body
    if fig and fw >= 60:
        b = body + '<div style="width:%dmm;margin:1mm auto 0">%s</div>' % (fw, fig)
    elif fig:
        b = '<div style="display:flex;gap:3mm;align-items:center"><div style="flex:1;min-width:0">%s</div><div style="width:%dmm;flex:none">%s</div></div>' % (body, fw, fig)
    return ('<div class="ac"><span class="chk">○ △ ×</span><div class="rq"><b>%s</b>　%s</div>%s%s</div>'
            % (no, q, answer(ans), b))


def apair(a1, a2):
    return '<div class="apair">%s%s</div>' % (a1, a2)


def akh(no, name):
    return '<div class="akh">%s　%s</div>' % (no, name)


def wrap(*parts):
    return '<div>%s</div>' % ''.join(parts)


def build(title_txt, blocks):
    tpl = ('<template id="tpl"><div class="page"><div class="body"></div><div class="foot"><span>© 2026 %s　無断転載・複製・配布を禁じます</span>'
           '<span class="pn"></span><span>%s</span></div></div></template>' % (KYOSHITSU, title_txt))
    flow = ''.join(blocks)
    # 図の長さは寸法線（点線で点と点を結ぶ）にする（先生の指示：2026-12-15）
    import os as _os, sys as _sys
    _sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
    from sunpo_svg import convert_html
    flow, _n, _miss = convert_html(flow)
    print('寸法線', _n, ('未:' + ' '.join(_miss)) if _miss else '', file=_sys.stderr)
    return """<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>%s</title>
<link rel="stylesheet" href="%s/katex/dist/katex.min.css">
<link rel="stylesheet" href="%s/@fontsource/biz-udpgothic/400.css">
<link rel="stylesheet" href="%s/@fontsource/biz-udpgothic/700.css">
<style>%s%s</style>
<script src="%s/katex/dist/katex.min.js"></script>
<script src="%s/katex/dist/contrib/auto-render.min.js"></script>
</head><body>%s<div id="book"></div><div id="flow" class="page"><div class="body" style="height:auto"></div>%s</div>
<script>
renderMathInElement(document.getElementById('flow'), {delimiters:[{left:"\\\\(",right:"\\\\)",display:false}], trust:true, strict:false, throwOnError:false});
document.fonts.ready.then(()=>{%s; window.__done=true;});
</script></body></html>""" % (title_txt, NM, NM, NM, _b.CSS, CSS2, NM, NM, tpl, flow, JS)
