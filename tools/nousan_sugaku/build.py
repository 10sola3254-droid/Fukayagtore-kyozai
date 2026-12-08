# -*- coding: utf-8 -*-
"""使い方: python3 build.py out.html n2026_1"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import NM, KYOSHITSU

CSS = r'''
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; font-family: 'BIZ UDPGothic', sans-serif; color: #111; font-size: 12pt; line-height: 1.55; }
.page { width: 210mm; height: 297mm; padding: 10mm 12mm 0 12mm; position: relative; page-break-after: always; overflow: hidden; }
.page:last-child { page-break-after: auto; }
.body { height: 273mm; overflow: hidden; }
.foot { position: absolute; left: 12mm; right: 12mm; bottom: 5mm; display: flex; justify-content: space-between; font-size: 8.5pt; color: #555; }
p { margin: 0.8mm 0; }
.katex { font-size: 1.08em; }
.cover h1 { font-size: 20pt; color: #1f4e79; margin: 0 0 2mm; border-bottom: 3px solid #1f4e79; padding-bottom: 1.5mm; }
.howto { border: 1.5px solid #1f4e79; border-radius: 2mm; padding: 2mm 4mm; margin-bottom: 3mm; font-size: 11pt; }
.daimon { background: #1f4e79; color: #fff; font-weight: bold; font-size: 13pt; padding: 1mm 4mm; margin: 0 0 2.5mm; border-radius: 1mm; }
.hd { display: flex; align-items: center; gap: 3mm; border-bottom: 2.5px solid #1f4e79; padding-bottom: 1mm; margin-bottom: 2mm; }
.hk { background: #1f4e79; color: #fff; font-weight: bold; padding: 0.5mm 3mm; font-size: 12pt; }
.ht { color: #1f4e79; font-weight: bold; font-size: 15pt; }
.mondai { background: #f2f2f2; border: 1px solid #ccc; border-radius: 1.5mm; padding: 2mm 3.5mm; font-size: 11pt; line-height: 1.6; margin-bottom: 2mm; }
.mondai.flex { display: flex; gap: 3mm; align-items: center; }
.mondai .mt { flex: 1; }
.mondai .mf { flex: none; }
.ans { margin: 1mm 0 2mm; display: flex; align-items: center; gap: 3mm; }
.ans .al { background: #c00000; color: #fff; font-weight: bold; padding: 0.3mm 2.5mm; font-size: 12pt; }
.ans .av { color: #c00000; font-weight: bold; font-size: 15pt; }
.ans .av .katex { font-size: 1.15em; }
.kata { border: 2px solid #1f4e79; border-radius: 2mm; padding: 1.5mm 4mm; margin-bottom: 2mm; }
.kata .kt { font-weight: bold; margin-bottom: 0.5mm; }
.kata p { margin: 0.6mm 0; }
.first { background: #fff4e5; border-left: 5px solid #d9822b; padding: 1.5mm 4mm; margin-bottom: 2mm; }
.step { border: 1.5px solid #1f4e79; border-radius: 2mm; margin-bottom: 2.5mm; overflow: hidden; }
.sh { background: #e3ecf6; color: #1f4e79; font-weight: bold; font-size: 13pt; padding: 1mm 3mm; display: flex; align-items: center; gap: 3mm; }
.sn { background: #1f4e79; color: #fff; font-size: 11pt; padding: 0 2.5mm; border-radius: 1mm; }
.sb { padding: 2mm 4mm; }
.sflex { display: flex; gap: 4mm; align-items: center; }
.stx { flex: 1; min-width: 0; }
.sfig { flex: none; }
.sfig svg, .mf svg { width: 100%; height: auto; display: block; }
table.calc { border-collapse: collapse; margin: 1mm 0; }
table.calc td { padding: 0.9mm 0; vertical-align: middle; }
table.calc td.f { padding-right: 4mm; white-space: nowrap; }
table.calc td.f .katex { font-size: 1.22em; }
table.calc td.n { color: #2e7d32; font-size: 10.5pt; }
table.calc.sm td.f .katex { font-size: 1.1em; }
.why { color: #2e7d32; }
.g { color: #2e7d32; }
.r { color: #c00000; font-weight: bold; }
.b { color: #1f6fb5; font-weight: bold; }
.o { color: #d9822b; font-weight: bold; }
.miss { border: 1.5px solid #d9822b; border-radius: 2mm; padding: 1.5mm 4mm; margin-bottom: 2.5mm; }
.miss .mh { font-weight: bold; }
.toan { border: 2px solid #c00000; border-radius: 2mm; overflow: hidden; margin-bottom: 2.5mm; }
.toan .th { background: #c00000; color: #fff; font-weight: bold; padding: 1mm 3mm; }
.toan .tb { padding: 1.5mm 4mm; line-height: 1.75; }
.toan .tb p { margin: 0.3mm 0; }
table.ladder { border-collapse: collapse; font-size: 14pt; margin: 1mm 2mm; display: inline-table; vertical-align: top; }
table.ladder td { padding: 0.2mm 2mm; text-align: right; }
table.ladder td.v { border-left: 2px solid #000; border-bottom: 2px solid #000; }
table.ladder td.d { color: #1f6fb5; font-weight: bold; }
table.ladder td.last { font-weight: bold; }
table.grid { border-collapse: collapse; margin: 1mm 0; }
table.grid th, table.grid td { border: 1.3px solid #444; padding: 0.8mm 2.5mm; text-align: center; }
table.grid th { background: #e3ecf6; }
table.grid td.y { background: #fff59d; font-weight: bold; }
table.grid td.gr { color: #999; }
.pf { border: 1.5px solid #444; padding: 2mm 4mm; line-height: 1.9; font-size: 12pt; }
.pf .rs { color: #1f6fb5; }
.pf .no { color: #c00000; font-weight: bold; }
.tri2 { display: flex; gap: 6mm; justify-content: center; align-items: flex-end; }
.kos { border: 2px solid #6a1b9a; border-radius: 2mm; margin-bottom: 2.5mm; overflow: hidden; }
.kos .ksh { background: #f3e5f5; color: #6a1b9a; font-weight: bold; padding: 0.8mm 3mm; }
.kos .ksb { padding: 1.5mm 4mm; }
.kos .ksb p { margin: 0.5mm 0; }
table.hs { border-collapse: collapse; margin: 1.5mm 0 1.5mm 2mm; font-size: 12pt; }
table.hs td { padding: 0.8mm 1.6mm; text-align: right; white-space: nowrap; }
table.hs td.t .katex { font-size: 1.3em; }
table.hs td.lab { text-align: left; color: #1f6fb5; font-size: 10.5pt; font-weight: bold; padding-right: 3mm; }
table.hs td.op { color: #c00000; font-weight: bold; }
table.hs tr.ln td.t, table.hs tr.ln td.op { border-top: 2.2px solid #000; }
table.hs tr.mul td { color: #1f6fb5; padding-top: 0; padding-bottom: 0; }
table.hs tr.mul td.t .katex { font-size: 0.95em; color: #1f6fb5; }
table.hs td.nt { text-align: left; color: #2e7d32; font-size: 10.5pt; padding-left: 4mm; white-space: normal; }
.tc { column-count: 2; column-gap: 4mm; }
.tc .chunk { break-inside: avoid; }
.tc .step, .tc .miss, .tc .toan { break-inside: avoid; }
.tc .sflex { flex-direction: column; align-items: flex-start; gap: 1mm; }
.tc .sfig { align-self: center; max-width: 100%; width: auto !important; max-width: 50mm; min-width: 36mm; }
.tc .ksb .sfig { max-width: 46mm; min-width: 38mm; }
.tc .sfig:has(svg.angfig) { max-width: 72mm; min-width: 62mm; }
.tc table.calc td.f .katex { font-size: 1.12em; }
.tc table.calc td.n { font-size: 10pt; }
.tc .sb { padding: 1.2mm 3mm; }
.tc table.hs td.t .katex { font-size: 1.12em; }
.tc table.hs td { padding: 0.5mm 1mm; }
.tc table.calc td { padding: 0.3mm 0; }
.tc table.calc tr { display: block; margin-bottom: 0.6mm; }
.tc table.calc td.f { display: block; }
.tc table.calc td.n { display: block; padding-left: 5mm; line-height: 1.3; }
.sn { white-space: nowrap; }
.tc .sh { font-size: 12pt; padding: 0.6mm 2.5mm; }
.tc .step, .tc .kos, .tc .kata, .tc .miss { margin-bottom: 1.8mm; }
.tc p { margin: 0.4mm 0; }

.kq { border-bottom: 1px dashed #999; padding: 1.5mm 0 14mm; }
.kq .kn, .ka .kn { display:inline-block; background:#1f4e79; color:#fff; font-weight:bold; padding:0 2.2mm; border-radius:1mm; margin-right:1.5mm; }
.kq .ks { color:#1f6fb5; font-size:10pt; }
.ka { border-bottom: 1px dashed #bbb; padding: 1mm 0; }
table.rt { border-collapse: collapse; margin: 1mm 0 2mm; }
table.rt td { padding: 0.6mm 1.6mm; text-align: center; white-space: nowrap; }
table.rt tr.w td { font-size: 10.5pt; color: #1f6fb5; font-weight: bold; border-bottom: 1px dashed #999; }
table.rt tr.n td { font-size: 14pt; font-weight: bold; }
.note { font-size: 9pt; color: #333; margin-top: 3mm; }
.hl { background: #fff59d; }
.mk { background: #fff176; font-weight: bold; padding: 0 0.5mm; }
.mk sup { color:#c00000; font-weight:bold; }
.fks { display:flex; flex-wrap:wrap; gap:2mm 3mm; margin:2.5mm 0 1.5mm; }
.fk { position:relative; border:2px solid #f9a825; background:#fffde7; border-radius:3mm; padding:0.8mm 2.5mm; font-size:10.5pt; }
.fk:before { content:''; position:absolute; top:-9px; left:6mm; border:8px solid transparent; border-bottom-color:#f9a825; border-top:0; }
.fk b.n { color:#c00000; margin-right:1mm; }
'''

JS = r"""
(function(){
  const probs=[...document.querySelectorAll('#flow > .prob')];
  const book=document.getElementById('book');
  const tpl=document.getElementById('tpl');
  function newPage(){const p=tpl.content.firstElementChild.cloneNode(true);book.appendChild(p);return p.querySelector('.body');}
  let body=newPage();
  const over=()=>body.scrollHeight>body.clientHeight+1;
  probs.forEach(pr=>{
    const ch=[...pr.children];
    if(body.children.length){
      if(pr.classList.contains('pack')){
        ch.forEach(c=>body.appendChild(c));
        if(!over()) return;
        ch.forEach(c=>c.remove());
      }
      body=newPage();
    }
    const startBody=body; const startPages=book.children.length;
    ch.forEach(c=>{
      body.appendChild(c);
      if(over() && body.children.length>1){ c.remove(); body=newPage(); body.appendChild(c); }
    });
    if(book.children.length>startPages && ch.length>2 && !pr.classList.contains('nocol')){
      // 2ページ以上 → 2段組みで1ページに入るか試す
      const extra=[...book.children].slice(startPages);
      const pg=startBody.closest('.page');
      ch.forEach(c=>c.remove());
      const tc=document.createElement('div'); tc.className='tc';
      startBody.appendChild(ch[0]); startBody.appendChild(tc);
      ch.slice(1).forEach(c=>tc.appendChild(c));
      body=startBody;
      let ok=!over(); const why=[]; if(!ok) why.push('H'+(body.scrollHeight-body.clientHeight));
      if(ok){ tc.querySelectorAll('.step,.miss,.toan,.kos').forEach(b=>{ if(b.scrollWidth>b.clientWidth+2){ ok=false; why.push('W:'+b.className+':'+(b.textContent||'').slice(0,20)); } });
              tc.querySelectorAll('table,svg,.katex').forEach(t=>{ const bx=t.closest('.step,.miss,.toan,.kos'); if(bx && t.getBoundingClientRect().right>bx.getBoundingClientRect().right+2){ ok=false; why.push('T:'+(t.textContent||'').slice(0,20)); } }); }
      console.log('TC '+(ch[0].querySelector('.ht')||{textContent:''}).textContent.slice(0,24)+' ok='+ok+' '+why.slice(0,3).join(' ; '));
      if(ok){ extra.forEach(p=>{ if(!p.querySelector('.body').children.length) p.remove(); }); window.__tc=(window.__tc||0)+1; }
      else {
        ch.forEach(c=>c.remove()); tc.remove();
        body=startBody;
        ch.forEach(c=>{ body.appendChild(c); if(over() && body.children.length>1){ c.remove(); const nx=body.closest('.page').nextElementSibling; body = nx? nx.querySelector('.body') : newPage(); body.appendChild(c);} });
      }
    }
  });
  [...document.querySelectorAll('#book .page')].forEach(p=>{ if(!p.querySelector('.body').children.length) p.remove(); });
  const ps=[...document.querySelectorAll('#book .page')];
  ps.forEach((p,k)=>{p.querySelector('.pn').textContent='- '+(k+1)+' -';});
  document.getElementById('flow').remove();
})();
"""


def build(title, probs, cover):
    tpl = ('<template id="tpl"><div class="page"><div class="body"></div><div class="foot"><span>© 2026 %s　無断転載・複製・配布を禁じます</span>'
           '<span class="pn"></span><span>%s</span></div></div></template>' % (KYOSHITSU, title))
    flow = cover + ''.join(probs)
    return """<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>%s</title>
<link rel="stylesheet" href="%s/katex/dist/katex.min.css">
<link rel="stylesheet" href="%s/@fontsource/biz-udpgothic/400.css">
<link rel="stylesheet" href="%s/@fontsource/biz-udpgothic/700.css">
<style>%s</style>
<script src="%s/katex/dist/katex.min.js"></script>
<script src="%s/katex/dist/contrib/auto-render.min.js"></script>
</head><body>%s<div id="book"></div><div id="flow" class="page"><div class="body" style="height:auto"></div>%s</div>
<script>
renderMathInElement(document.getElementById('flow'), {delimiters:[{left:"\\\\(",right:"\\\\)",display:false}], trust:true, strict:false, throwOnError:false, macros:{"\\\\hl":"\\\\htmlStyle{background-color:rgb(255,245,157)}{#1}","\\\\ac":"\\\\textcolor{rgb(192,0,0)}{#1}"}});
document.fonts.ready.then(()=>{%s; window.__done=true;});
</script></body></html>""" % (title, NM, NM, NM, CSS, NM, NM, tpl, flow, JS)


if __name__ == '__main__':
    out = sys.argv[1]
    import importlib
    G = importlib.import_module(sys.argv[2])
    html = build(G.TITLE, G.PROBS, getattr(G, 'COVER', ''))
    open(out, 'w').write(html)
