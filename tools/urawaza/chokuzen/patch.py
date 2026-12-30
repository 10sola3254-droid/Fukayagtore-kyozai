import json,pymupdf,re,sys
from loc import heads,inv
K={'1g':{'1(12)':10,'1(15)':13,'2(1)':15},'1s':{'1(5)':4,'1(7)':5,'1(10)':8,'2(1)':9,'3(3)':13,'4(1)':14,'4(2)':14,'4(3)':15},
'2g':{'1(5)':2,'1(9)':5,'1(12)':7,'1(14)':9,'1(15)':10,'1(16)':11,'2(1)':12},'2s':{'1(5)':3,'1(6)':3,'1(7)':4,'1(9)':6,'2(1)':8,'5(2)':16},
'3g':{'1(5)':2,'1(10)':6,'1(12)':8,'1(15)':11,'4(1)':17,'4(2)':18},'3s':{'1(3)':2,'1(5)':3,'1(7)':5,'4(2)':13},
'4g':{'1(5)':2,'1(8)':5,'1(9)':5,'1(10)':6,'1(12)':7,'1(14)':9,'1(16)':11},'4s':{'1(5)':3,'1(6)':3,'1(7)':4,'1(9)':6,'4(2)':13,'5(2)':15},
'5g':{'1(8)':5,'1(10)':6,'1(11)':7,'1(13)':9,'2(1)':13},'5s':{'1(6)':4,'1(7)':5,'1(8)':6,'1(9)':7,'5(1)':15}}
def kno(t):
    m=re.match(r'大問\s*(\d)\s*(?:[（(]\s*(\d+)\s*[)）]|問\s*(\d))',t);return m and f'{m[1]}({m[2] or m[3]})'
def table(f):
    H,n=heads(f);L=[];cur=None
    for a,y,x,z,t in H:
        m=re.match(r'^大問\s*(\d)',t)
        if m: cur=m[1]
        k=kno(t) or (cur and re.match(r'^問\s*(\d)',t) and f"{cur}({re.match(r'^問\s*(\d)',t)[1]})")
        if k and not any(q[0]==k for q in L): L.append((k,a,y))
    E={}
    for i,(k,a,y) in enumerate(L):
        if i+1==len(L): E[k]=n
        else:
            _,b,yb=L[i+1];E[k]=b if b==a or yb>130 else b-1
    return E
UR={};INS={}
for sj,f in(('math','math'),('sci','sci')):
    J=json.load(open(f'ura_{f}.json'));T=[]
    for t in J['order']:
        q=[]
        for a,yr,no,pp in J['ix']:
            if a!=t: continue
            i=yr[1];g='r' if '理科' in yr else 'g' if '学力' in yr else 's';b=i+g
            m=re.match(r'大問(\d)\s*(?:\((\d+)\)|問(\d))',no);k=f'{m[1]}({m[2] or m[3]})'
            q.append([int(i),{'g':'学力','s':'選択','r':''}[g],no,pp]);ref=(sj,len(T),len(q)-1)
            for s in('kaisetsu_mihon','yasashii'):
                p=f'{inv[b]}_{s}.pdf';p=p if p.startswith('chokuzen') else 'chokuzen/'+p
                E=K[b] if (s[0]=='k' and g!='r') else table('app/'+p)
                INS.setdefault(p,[]).append([E[k],len(T),len(q)-1])
        T.append([J['title'][t],['超簡単','普通','難しい'].index(J['level'][t]),q])
    UR[sj]={'f':f'chokuzen/ura_{f}.pdf','t':T}
def qn(p,x):
    sj='sci' if re.search('/(sci|rika)_',p) else 'math';a=re.findall(r'\d+',UR[sj]['t'][x[1]][2][x[2]][2]);return int(a[0])*100+int(a[1])
for p,v in INS.items(): v.sort(key=lambda x:(x[0],qn(p,x)))
print(sum(len(v) for v in INS.values()),len(INS));json.dump(INS,open('ins.json','w'))
s=open('app.html',encoding='utf8').read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:80]);s=s.replace(a,b)
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
r("/* 教材（czMat）と、答案用紙の印刷","""/* ----- 直前講習の裏技（数学・理科）2026-12-30。裏技ページは1冊のPDF（chokuzen/ura_math.pdf・ura_sci.pdf）にまとめ、
   解説・やさしい解説の「その問題のすぐ後ろ」に、ビューアーが間へ入れて表示する（容量の節約。PDF自体には入れていない）。
   CZ_URA[教科].t＝[裏技の名前, むずかしさ(0超簡単・1普通・2難しい), [[回, 学力/選択, 大問, [ura PDFのページ]]…]]
   CZ_UINS[解説のパス]＝[[この後ろに入れるページ, 裏技の番号, その中の何問目]…]。作り方は GitHub の tools/urawaza/README_chokuzen.md */
const CZ_URA="""+J(UR)+""";
const CZ_UINS="""+J(INS)+""";
const URA_LV=[['超簡単','1つ覚えれば、すぐ使える'],['普通','公式や決まりを覚えて、数を入れる'],['難しい','手順が多い・図や割合も使う']];
const uraSubj=url=>/\\/(sci|rika)_/.test(url)?'sci':'math';
const uraQ=q=>'第'+q[0]+'回 '+(q[1]?q[1]+' ':'')+q[2];
function uraSheet(k){
  const U=CZ_URA[k];if(!U)return;
  let b=`<div class="sh-head"><h3>⚡ 直前講習の裏技集　${k==='math'?'数学':'理科'}</h3><button class="btn sm" data-act="closeSheet">閉じる</button></div><div class="cz-row" style="margin-bottom:4px"><button class="btn ${k==='math'?'pri':''}" data-act="uraOpen" data-k="math">数学</button><button class="btn ${k==='sci'?'pri':''}" data-act="uraOpen" data-k="sci">理科</button><button class="btn" data-act="uraSave" data-k="${k}">保存（印刷用PDF・全部）</button></div>`;
  URA_LV.forEach(([l,d],i)=>{const T=U.t.map((t,j)=>[t,j]).filter(([t])=>t[1]===i);if(!T.length)return;
    b+=`<div class="ura-lv lv${i}"><b>${l}</b><span>${d}</span></div><div class="ura-ls">`+T.map(([t,j])=>`<button class="ura-it" data-act="uraTrick" data-k="${k}" data-t="${j}"><b>${esc(t[0])}</b><span>${t[2].map(q=>esc(uraQ(q))).join('、')}</span></button>`).join('')+`</div>`});
  sheet(b)}
/* その回・教科の裏技（教材の画面の下） */
function uraRound(n,k){const U=CZ_URA[k];if(!U)return'';let h='';
  const L=[];U.t.forEach((t,j)=>t[2].forEach((q,i)=>{if(q[0]===n)L.push([q,t,j,i])}));if(!L.length)return'';
  const gs=[...new Set(L.map(x=>x[0][1]))].sort();
  for(const g of gs)h+=`<div class="cz-g">⚡ 裏技で解ける問題${g?'（'+(g==='学力'?'学力検査':'学校選択')+'）':''}</div><div class="ura-ls">`+L.filter(x=>x[0][1]===g).sort((a,b)=>a[0][3][a[0][3].length-1]-b[0][3][b[0][3].length-1]).sort((a,b)=>uraNo(a[0][2])-uraNo(b[0][2])).map(([q,t,j,i])=>`<button class="ura-it" data-act="uraTrick" data-k="${k}" data-t="${j}" data-q="${i}"><b>${esc(q[2])}　<i class="lv${t[1]}">${URA_LV[t[1]][0]}</i></b><span>${esc(t[0])}</span></button>`).join('')+`</div>`;
  return h+`<div class="cz-row" style="margin-top:10px"><button class="btn" data-act="uraOpen" data-k="${k}">⚡ 裏技集（全部の回）を見る</button></div>`}
const uraNo=s=>{const m=s.match(/\\d+/g)||[0,0];return +m[0]*100+ +(m[1]||0)};
/* 裏技だけを開く（q を決めると、その1問だけ） */
function uraTrick(k,j,q){const U=CZ_URA[k],t=U.t[j],L=[];t[2].forEach((x,i)=>{if(q===undefined||q===i)x[3].forEach(p=>{if(!L.some(y=>y.p===p))L.push({u:1,p,k:j+'-'+i})})});
  L.sort((a,b)=>a.p-b.p);openPdf('ura:'+k+':'+j+':'+(q===undefined?'':q),'⚡ '+t[0]+(q===undefined?'':'　'+uraQ(t[2][q])),0,{file:U.f,list:L})}
async function uraSave(k){let dl=null;try{dl=await claude.use('downloads')}catch(e){}
  if(!dl){toast('この画面では保存できません。claude.ai のページで開き直してください');return}
  try{await dl.save({filename:'直前講習_裏技集_'+(k==='math'?'数学':'理科')+'.pdf',data:new Blob([await pdfBytes(CZ_URA[k].f)],{type:'application/pdf'})});toast('PDFを保存しました')}
  catch(e){toast(e&&e.code==='declined'?'保存を取りやめました':'保存できませんでした。もう一度押してください')}}
/* 教材（czMat）と、答案用紙の印刷""")
r("""（やさしい解説は、できた教科から順に入ります）</p><div class="grid cz-grid">`;""","""（やさしい解説は、できた教科から順に入ります）</p><div class="card ura-card"><h3>⚡ 裏技集（第1回〜第5回）</h3><p class="muted small" style="margin:4px 0 10px">直前講習の問題を、裏技で速く解くやさしい解説です。超簡単・普通・難しい の3つに分けてあります。解説・やさしい解説の中にも、その問題のすぐ後ろに入っています（上の「⚡裏技」ボタン）</p><div class="cz-row"><button class="btn pri" data-act="uraOpen" data-k="math">数学の裏技集</button><button class="btn pri" data-act="uraOpen" data-k="sci">理科の裏技集</button></div></div><div class="grid cz-grid">`;""")
r("""mp3"></audio></div>`).join('')+`</div>`}
  sheet(b);""","""mp3"></audio></div>`).join('')+`</div>`}
  if(CZ_URA[k])b+=uraRound(n,k);
  sheet(b);""")
r("""上のボタンで［問題｜解説｜リスニング］を切りかえます</span></div><div class="grid cz-grid">`+""","""上のボタンで［問題｜解説｜リスニング］を切りかえます</span></div><div class="card ura-card"><h3>⚡ 裏技集（数学・理科）2021〜2023</h3><p class="muted small" style="margin:4px 0 10px">開いたページのいちばん上に、裏技集（超簡単・普通・難しい）があります。数学・理科の「解説」「やさしい解説」の中にも、その問題のすぐ後ろに裏技が入っています（上の「⚡裏技」ボタン）</p><a class="btn pri" href="${KAKO_URL}" target="_blank" rel="noopener">裏技集を開く ↗</a></div><div class="grid cz-grid">`+""")
r("  czPdf:t=>openPdf(t.dataset.u,t.dataset.l),","  czPdf:t=>openPdf(t.dataset.u,t.dataset.l),\n  uraOpen:t=>uraSheet(t.dataset.k),\n  uraSave:t=>uraSave(t.dataset.k),\n  uraTrick:t=>uraTrick(t.dataset.k,+t.dataset.t,t.dataset.q===undefined?undefined:+t.dataset.q),\n  pvUra:()=>pvUraPanel(),\n  pvUraGo:t=>pvUraGo(t.dataset.g),\n  pvUraAll:()=>{const k=uraSubj(PV.url);closePdf();uraSheet(k)},")
# ---- ビューアー
r("""<button id="pvSw" data-act="pdfSwitch" hidden></button>""","""<button id="pvUra" data-act="pvUra" aria-expanded="false" hidden>⚡裏技</button><button id="pvSw" data-act="pdfSwitch" hidden></button>""")
r("""<div class="pv-b" id="pvBody"></div>';""","""<div id="pvUraPn" hidden></div><div class="pv-b" id="pvBody"></div>';""")
r("async function openPdf(url,label,page){","async function openPdf(url,label,page,ex){")
r("""sw.textContent=jp?'⇄ '+jp.label:''}""","""sw.textContent=jp?'⇄ '+jp.label:''}
  const ins=ex?null:CZ_UINS[url]||null;PV.ex=ex||null;PV.ins=ins;PV.udoc=null;$('#pvUra').hidden=!ins;$('#pvUraPn').hidden=true;$('#pvUra').setAttribute('aria-expanded','false');""")
r("const data=new Uint8Array(await pdfBytes(url));","const data=new Uint8Array(await pdfBytes(ex?ex.file:url));")
r("""if(PV.url!==url)return;PV.doc=doc;await pvLayout();
    if(page>1){""","""if(PV.url!==url)return;PV.doc=doc;PV.list=pvList(doc.numPages);await pvLayout();
    if(typeof page==='string'){const el=body.querySelector('.pv-p[data-g="'+page+'"]');if(el)body.scrollTop=el.offsetTop-body.offsetTop-4}
    else if(page>1){""")
r("""async function pvLayout(){""","""/* 表示するページの並び：解説のページ {p} と、間に入れる裏技ページ {u:1,p,k:裏技-何問目} */
function pvList(n){
  if(PV.ex)return PV.ex.list;
  const L=[],I=PV.ins||[],U=I.length?CZ_URA[uraSubj(PV.url)].t:null;
  for(let p=1;p<=n;p++){L.push({p});I.filter(x=>x[0]===p).forEach(([,j,i])=>U[j][2][i][3].forEach(q=>L.push({u:1,p:q,k:j+'-'+i,o:p})))}
  return L}
function pvUDoc(){ // 裏技のPDFは、必要になったときに1回だけ読みこむ
  if(PV.ex)return Promise.resolve(PV.doc);
  if(!PV.udoc){const f=CZ_URA[uraSubj(PV.url)].f;PV.udoc=pdfBytes(f).then(b=>{PV.utask=window.pdfjsLib.getDocument({data:new Uint8Array(b),isEvalSupported:false});return PV.utask.promise});PV.udoc.catch(()=>{PV.udoc=null})}
  return PV.udoc}
function pvUraPanel(){const pn=$('#pvUraPn'),bt=$('#pvUra');if(!pn.hidden){pn.hidden=true;bt.setAttribute('aria-expanded','false');return}
  const U=CZ_URA[uraSubj(PV.url)].t;let h='';
  URA_LV.forEach(([l],i)=>{const L=PV.ins.filter(x=>U[x[1]][1]===i);if(L.length)h+=`<div class="ura-lv lv${i}"><b>${l}</b></div>`+L.map(([,j,q])=>`<button data-act="pvUraGo" data-g="${j}-${q}"><b>${esc(U[j][2][q][2])}</b>　${esc(U[j][0])}</button>`).join('')});
  pn.innerHTML=h+`<button class="all" data-act="pvUraAll">裏技集（全部の回）をひらく</button>`;pn.style.top=($('#pdfv .pv-h').offsetHeight+4)+'px';pn.hidden=false;bt.setAttribute('aria-expanded','true')}
function pvUraGo(g){$('#pvUraPn').hidden=true;$('#pvUra').setAttribute('aria-expanded','false');const b=$('#pvBody'),el=b.querySelector('.pv-p[data-g="'+g+'"]');if(el)b.scrollTop=el.offsetTop-b.offsetTop-4}
async function pvLayout(){""")
r("""for(let i=1;i<=doc.numPages;i++)h+=`<div class="pv-p" data-p="${i}" style="width:${W}px;height:${H}px"><span>${i} / ${doc.numPages}</span></div>`;""","""PV.list.forEach((x,i)=>{h+=x.u?`<div class="pv-p pv-u" data-i="${i}" data-g="${x.k}" ${x.o?`data-o="${x.o}"`:''} style="width:${W}px;height:${W*1.41429}px"><span>${PV.ex?(i+1)+' / '+PV.list.length:x.o+' の裏技'}</span></div>`:`<div class="pv-p" data-i="${i}" data-p="${x.p}" style="width:${W}px;height:${H}px"><span>${x.p} / ${doc.numPages}</span></div>`});""")
r("pvRender(el,+el.dataset.p,W)","pvRender(el,PV.list[+el.dataset.i],W)")
r("async function pvRender(el,n,W){\n  try{const pg=await PV.doc.getPage(n);","async function pvRender(el,x,W){\n  if(!x)return;const url=PV.url;\n  try{const pg=await (x.u?await pvUDoc():PV.doc).getPage(x.p);if(PV.url!==url)return;")
r("""if(el.offsetTop-body.offsetTop<=top)n=+el.dataset.p});return n}""","""if(el.offsetTop-body.offsetTop<=top)n=+(el.dataset.p||el.dataset.o||1)});return n}
function pvCurUra(){const body=$('#pvBody'),top=body.scrollTop+body.clientHeight*.35;let g='';body.querySelectorAll('.pv-p').forEach(el=>{if(el.offsetTop-body.offsetTop<=top)g=el.dataset.g||''});return g}""")
r("const to=jp.map[pvCurPage()-1]||1;","const g=pvCurUra(),to=g&&(CZ_UINS[jp.pair]||[]).some(x=>x[1]+'-'+x[2]===g)?g:jp.map[pvCurPage()-1]||1; /* 裏技を見ているときは、相手の同じ裏技へ */")
r("PV.doc=null;PV.task=null;PV.url='';","if(PV.utask){try{PV.utask.destroy()}catch(e){}}PV.utask=null;PV.udoc=null;PV.doc=null;PV.task=null;PV.url='';")
r("#pdfv .pv-m{","""#pvUra{background:#f6c344!important;color:#1f2933!important;border-color:#f6c344!important;font-weight:700;white-space:nowrap}
#pdfv .pv-u{outline:3px solid #C07000}#pdfv .pv-u span{bottom:auto;top:4px;color:#C07000;font-weight:700}
@media(max-width:560px){#pdfv .pv-h{flex-wrap:wrap;gap:6px 6px;padding:6px 8px;padding-top:max(6px,env(safe-area-inset-top,0px))}#pdfv .pv-h b{flex:1 1 100%;order:-1;font-size:13px}#pdfv .pv-h button{font-size:13.5px;padding:0 8px;white-space:nowrap}#pdfv .pv-h [data-act=pdfZoom]{padding:0;width:38px}}
#pvUraPn{position:absolute;right:8px;top:calc(62px + env(safe-area-inset-top,0px));z-index:3;width:min(420px,calc(100% - 16px));max-height:70%;overflow:auto;background:#fff;color:#1f2933;border-radius:12px;box-shadow:0 6px 24px #0008;padding:10px}
#pvUraPn button{display:block;width:100%;text-align:left;min-height:44px;padding:8px 10px;margin:0 0 6px;border:1px solid #d5dbe1;border-radius:8px;background:#fff;color:#1f2933;font-size:14.5px;line-height:1.5}
#pvUraPn button.all{background:#FFF6B3;font-weight:700;text-align:center;margin:6px 0 0}
.ura-lv{display:flex;align-items:baseline;gap:8px;margin:12px 0 6px;font-size:13px}.ura-lv b{border-radius:6px;padding:1px 10px;color:#fff;font-size:14px;white-space:nowrap}.ura-lv.lv0 b{background:#2E7D32}.ura-lv.lv1 b{background:#1F4E79}.ura-lv.lv2 b{background:#C00000}
.ura-ls{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(260px,100%),1fr));gap:8px}
.ura-it{text-align:left;min-height:52px;padding:9px 12px;border-radius:10px;border:1px solid var(--line);background:var(--surface,#fff);color:inherit;font:inherit;line-height:1.5;cursor:pointer;min-width:0}.ura-it b{display:block;font-size:15px}.ura-it span{display:block;font-size:12.5px;opacity:.8}.ura-it i{font-style:normal;font-size:11.5px;border-radius:5px;padding:1px 7px;color:#fff}.ura-it i.lv0{background:#2E7D32}.ura-it i.lv1{background:#1F4E79}.ura-it i.lv2{background:#C00000}
.ura-card{margin-bottom:14px}
#pdfv .pv-m{""")
open('app_new.html','w',encoding='utf8').write(s);print(len(s.encode()))
