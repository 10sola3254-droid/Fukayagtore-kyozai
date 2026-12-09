# -*- coding: utf-8 -*-
"""使い方: python3 build.py out.html t2026_1"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tl import NM, KYOSHITSU

CSS = r'''
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; font-family: 'BIZ UDPGothic', sans-serif; color: #111; font-size: 13pt; line-height: 1.65; }
.page { width: 210mm; height: 297mm; padding: 10mm 12mm 0 12mm; position: relative; page-break-after: always; overflow: hidden; }
.page:last-child { page-break-after: auto; }
.body { height: 273mm; overflow: hidden; }
.foot { position: absolute; left: 12mm; right: 12mm; bottom: 5mm; display: flex; justify-content: space-between; font-size: 8.5pt; color: #555; }
p { margin: 1mm 0; }
.katex { font-size: 1.1em; }
.r { color: #c00000; font-weight: bold; }
.b { color: #1f6fb5; font-weight: bold; }
.g { color: #2e7d32; }
.o { color: #d9822b; font-weight: bold; }
.small { font-size: 10.5pt; }
.hlx { background: #fff176; padding: 0 1mm; font-weight: bold; }
.row { display: flex; align-items: center; gap: 5mm; }
.row .grow { flex: 1; min-width: 0; }
svg { width: 100%; height: auto; display: block; }

.cover h1 { font-size: 22pt; color: #1f4e79; margin: 6mm 0 1mm; border-bottom: 4px solid #1f4e79; padding-bottom: 2mm; }
.cover .sub { font-size: 13pt; color: #333; margin-bottom: 6mm; }
.howto { border: 2px solid #1f4e79; border-radius: 3mm; padding: 3mm 5mm; margin-bottom: 5mm; }
.howto .hh { font-weight: bold; font-size: 14pt; color: #1f4e79; margin-bottom: 2mm; }
.lg { display: flex; align-items: center; gap: 4mm; margin: 2mm 0; }
.lg .lk { width: 34mm; flex: none; }

.daimon { background: #1f4e79; color: #fff; font-weight: bold; font-size: 14pt; padding: 1.2mm 4mm; margin: 0 0 3mm; border-radius: 1.5mm; }
.hd { display: flex; align-items: center; gap: 3mm; margin-bottom: 2.5mm; }
.hno { background: #c00000; color: #fff; font-weight: bold; font-size: 16pt; padding: 0.5mm 4mm; border-radius: 1.5mm; }
.ht { color: #1f4e79; font-weight: bold; font-size: 16pt; border-bottom: 2.5px solid #1f4e79; flex: 1; }
.mondai { background: #f2f2f2; border: 1px solid #bbb; border-radius: 2mm; padding: 2.5mm 4mm; font-size: 12pt; line-height: 1.65; margin-bottom: 3mm; }
.mondai.flex { display: flex; gap: 4mm; align-items: center; }
.mondai .mt { flex: 1; }
.mondai .mf { flex: none; }
.mlab { display: inline-block; background: #555; color: #fff; font-size: 10pt; font-weight: bold; padding: 0 2mm; border-radius: 1mm; margin-right: 2mm; }
.cho { margin-top: 1.5mm; border-top: 1px dashed #aaa; padding-top: 1mm; font-size: 11.5pt; }
.cho > span { display: inline-block; min-width: 24%; margin: 0.3mm 0; }

.yaru { border: 2.5px solid #2e7d32; border-radius: 3mm; margin-bottom: 3mm; overflow: hidden; }
.yaru .yh { background: #2e7d32; color: #fff; font-weight: bold; padding: 0.6mm 4mm; font-size: 12pt; }
.yaru .yb { padding: 2mm 4mm; font-size: 14pt; }
.dougu { border: 2.5px solid #6a1b9a; border-radius: 3mm; margin-bottom: 3mm; overflow: hidden; }
.dougu .dh { background: #f3e5f5; color: #6a1b9a; font-weight: bold; padding: 0.8mm 3mm; font-size: 13pt; display: flex; gap: 3mm; align-items: center; }
.dtag { background: #6a1b9a; color: #fff; font-size: 10.5pt; padding: 0 2.5mm; border-radius: 1mm; font-weight: bold; }
.dougu .db { padding: 2mm 4mm; }
.first { border-left: 7px solid #d9822b; background: #fff4e5; border-radius: 0 2mm 2mm 0; margin-bottom: 3mm; }
.first .fh { color: #d9822b; font-weight: bold; padding: 1mm 4mm 0; font-size: 12pt; }
.first .fb { padding: 0 4mm 1.5mm; }
.st { border: 2px solid #1f4e79; border-radius: 3mm; margin-bottom: 3mm; overflow: hidden; }
.sth { background: #e3ecf6; color: #1f4e79; font-weight: bold; font-size: 14pt; padding: 1mm 3mm; display: flex; align-items: center; gap: 3mm; }
.sno { display: inline-flex; align-items: center; justify-content: center; width: 9mm; height: 9mm; border-radius: 50%; background: #1f4e79; color: #fff; font-size: 14pt; font-weight: bold; flex: none; }
.stb { padding: 2.5mm 4mm; }
table.calc { border-collapse: collapse; margin: 1mm 0; }
table.calc td { padding: 1.2mm 0; vertical-align: middle; }
table.calc td.f { padding-right: 5mm; white-space: nowrap; }
table.calc td.f .katex { font-size: 1.35em; }
table.calc.big td.f .katex { font-size: 1.6em; }
table.calc td.n { color: #2e7d32; font-size: 11.5pt; line-height: 1.4; }
.stb .row table.calc tr { display: block; margin-bottom: 0.8mm; }
.stb .row table.calc td { display: block; padding: 0.3mm 0; }
.stb .row table.calc td.n { padding-left: 6mm; }
.kotae { border: 3px solid #c00000; border-radius: 3mm; margin-bottom: 3mm; display: flex; overflow: hidden; }
.kotae .kh { background: #c00000; color: #fff; font-weight: bold; font-size: 15pt; writing-mode: vertical-rl; padding: 3mm 2mm; letter-spacing: 2mm; }
.kotae .kb { padding: 2mm 4mm; flex: 1; }
.kotae .kv { color: #c00000; font-weight: bold; font-size: 18pt; }
.kotae .kv .katex { font-size: 1.2em; }
.kcho { margin: 1.5mm 0; font-size: 11.5pt; }
.kcho > span { display: inline-block; min-width: 24%; padding: 0.5mm 1.5mm; margin: 0.4mm 0; border: 2.5px solid transparent; border-radius: 4mm; }
.kcho > span.ok { border-color: #c00000; color: #c00000; font-weight: bold; background: #ffebee; }
table.mark { border-collapse: collapse; margin: 1.5mm 0 0.5mm; }
table.mark td { border: 1.5px solid #444; text-align: center; min-width: 10mm; padding: 0.3mm 2mm; }
table.mark td.mn { background: #eee; font-size: 11pt; }
table.mark td.md { color: #c00000; font-weight: bold; font-size: 15pt; }
.miss { border: 2px solid #d9822b; border-radius: 3mm; padding: 1.5mm 4mm 2mm; margin-bottom: 3mm; }
.miss .mh { font-weight: bold; color: #d9822b; font-size: 13pt; }
.miss .mx, .miss .mo { display: flex; gap: 2.5mm; align-items: baseline; margin: 0.8mm 0; }
.bx, .bo { flex: none; display: inline-flex; width: 6.5mm; height: 6.5mm; border-radius: 50%; align-items: center; justify-content: center; color: #fff; font-weight: bold; font-size: 11pt; }
.bx { background: #1f6fb5; }
.bo { background: #c00000; }
table.grid { border-collapse: collapse; margin: 1mm 0; }
table.grid th, table.grid td { border: 1.3px solid #444; padding: 1mm 3mm; text-align: center; }
table.grid th { background: #e3ecf6; }
table.grid td.y { background: #fff59d; font-weight: bold; }
table.grid.sg { font-size: 11.5pt; }
table.grid.sg td { text-align: left; }
.order { display: flex; gap: 2mm; align-items: stretch; margin: 1mm 0; }
.order .ob { flex: 1; border: 2px solid #999; border-radius: 2mm; padding: 1mm 2mm; text-align: center; color: #777; font-size: 12pt; position: relative; }
.order .ob span { display: block; font-weight: bold; }
.order .ob.on { border-color: #c00000; color: #c00000; background: #ffebee; font-weight: bold; }
.order .ob + .ob:before { content: '→'; position: absolute; left: -4.2mm; top: 35%; color: #555; font-weight: bold; }
.blk { display: inline-block; border: 2.5px solid; border-radius: 2mm; padding: 0.5mm 2mm; margin: 0 1mm; }
.pairs td { font-size: 13pt; }
table.t2 { border-collapse: collapse; }
table.t2 th, table.t2 td { border: 1.3px solid #444; padding: 1mm 2.5mm; text-align: center; }
table.t2 th { background: #e3ecf6; }
table.t2 td.y { background: #fff59d; font-weight: bold; color: #c00000; }
.sep { border-top: 3px dashed #1f4e79; margin: 4mm 0 5mm; }
.ref { border: 1.5px dashed #888; border-radius: 2mm; padding: 1.5mm 4mm; margin-bottom: 3mm; font-size: 11.5pt; }
.ref .rh { font-weight: bold; color: #555; }
.sflex { display: flex; gap: 4mm; align-items: center; }
.stx { flex: 1; min-width: 0; }
table.grid td.gr { color: #999; }
.pf { border: 1.5px solid #444; padding: 2mm 4mm; line-height: 1.9; font-size: 12pt; }
.pf .rs { color: #1f6fb5; }
.pf .no { color: #c00000; font-weight: bold; }
table.hs { border-collapse: collapse; margin: 1.5mm 0 1.5mm 2mm; font-size: 12pt; }
table.hs td { padding: 0.8mm 1.6mm; text-align: right; white-space: nowrap; }
table.hs td.t .katex { font-size: 1.3em; }
table.hs td.lab { text-align: left; color: #1f6fb5; font-size: 10.5pt; font-weight: bold; padding-right: 3mm; }
table.hs td.op { color: #c00000; font-weight: bold; }
table.hs tr.ln td.t, table.hs tr.ln td.op { border-top: 2.2px solid #000; }
table.hs tr.mul td { color: #1f6fb5; padding-top: 0; padding-bottom: 0; }
table.hs tr.mul td.t .katex { font-size: 0.95em; color: #1f6fb5; }
table.hs td.nt { text-align: left; color: #2e7d32; font-size: 10.5pt; padding-left: 4mm; white-space: normal; }
table.rt { border-collapse: collapse; margin: 1mm 0 2mm; }
table.rt td { padding: 0.6mm 1.6mm; text-align: center; white-space: nowrap; }
table.rt tr.w td { font-size: 10.5pt; color: #1f6fb5; font-weight: bold; border-bottom: 1px dashed #999; }
table.rt tr.n td { font-size: 14pt; font-weight: bold; }
table.grid td.ok { background: #fff59d; }
.maru { display:inline-block; border:2.5px solid #c00000; border-radius:50%; min-width:7mm; text-align:center; color:#c00000; font-weight:bold; }
'''

JS = r"""
(function(){
  const probs=[...document.querySelectorAll('#flow > .prob')];
  const book=document.getElementById('book');
  const tpl=document.getElementById('tpl');
  function newPage(){const p=tpl.content.firstElementChild.cloneNode(true);book.appendChild(p);return p.querySelector('.body');}
  let body=null;
  const over=()=>body.scrollHeight>body.clientHeight+1;
  const used=()=>{const ch=[...body.children]; if(!ch.length) return 0; const l=ch[ch.length-1]; return l.offsetTop+l.offsetHeight-body.offsetTop;};
  probs.forEach((pr,pi)=>{
    if(body && pi>1 && used()<body.clientHeight*0.5){ const sep=document.createElement('div'); sep.className='sep'; body.appendChild(sep); }
    else body=newPage();
    [...pr.children].forEach(c=>{
      body.appendChild(c);
      if(over() && body.children.length>1){ c.remove(); body=newPage(); body.appendChild(c); }
      if(over()) console.log('OVERFLOW '+(c.textContent||'').slice(0,30));
    });
  });
  const ps=[...document.querySelectorAll('#book .page')];
  ps.forEach((p,k)=>{p.querySelector('.pn').textContent='- '+(k+1)+' -';});
  document.getElementById('flow').remove();
})();
"""


def build(title, probs, cover):
    tpl = ('<template id="tpl"><div class="page"><div class="body"></div><div class="foot"><span>© 2026 %s　無断転載・複製・配布を禁じます</span>'
           '<span class="pn"></span><span>%s</span></div></div></template>' % (KYOSHITSU, title.replace('東京成徳大深谷高校 ', '東京成徳深谷 ')))
    flow = ('<div class="prob"><div class="chunk">%s</div></div>' % cover if cover else '') + ''.join(probs)
    return """<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>%s</title>
<link rel="stylesheet" href="%s/katex/dist/katex.min.css">
<link rel="stylesheet" href="%s/@fontsource/biz-udpgothic/400.css">
<link rel="stylesheet" href="%s/@fontsource/biz-udpgothic/700.css">
<style>%s</style>
<script src="%s/katex/dist/katex.min.js"></script>
<script src="%s/katex/dist/contrib/auto-render.min.js"></script>
</head><body>%s<div id="book"></div><div id="flow" class="page"><div class="body" style="height:auto"></div>%s</div>
<script>
renderMathInElement(document.getElementById('flow'), {delimiters:[{left:"\\\\(",right:"\\\\)",display:false}], trust:true, strict:false, throwOnError:false, macros:{
 "\\\\hl":"\\\\htmlStyle{background-color:rgb(255,241,118)}{#1}",
 "\\\\ac":"\\\\textcolor{##c00000}{#1}",
 "\\\\bc":"\\\\textcolor{##1f6fb5}{#1}",
 "\\\\gc":"\\\\textcolor{##2e7d32}{#1}",
 "\\\\oc":"\\\\textcolor{##d9822b}{#1}",
 "\\\\BA":"\\\\fcolorbox{##1f6fb5}{##e3f2fd}{$#1$}",
 "\\\\BB":"\\\\fcolorbox{##d9822b}{##fff3e0}{$#1$}",
 "\\\\BC":"\\\\fcolorbox{##2e7d32}{##e8f5e9}{$#1$}",
 "\\\\BD":"\\\\fcolorbox{##6a1b9a}{##f3e5f5}{$#1$}"
}});
document.fonts.ready.then(()=>{%s; window.__done=true;});
</script></body></html>""" % (title, NM, NM, NM, CSS, NM, NM, tpl, flow, JS)


if __name__ == '__main__':
    out = sys.argv[1]
    import importlib
    G = importlib.import_module(sys.argv[2])
    html = build(G.TITLE, G.PROBS, getattr(G, 'COVER', ''))
    open(out, 'w').write(html)
