/* 直前講習ページ（2026-12-30）：「公立入試 過去問（講師用）」と同じ形の画面。回×教科の表 → 問題｜解説｜やさしい解説｜読み方｜類題 を、見ている番号のまま切りかえる。
   教材の一覧は index.html の CZ、番号の位置は下の NAV（[ページ, 上からの位置, 大問, 小問, ボタンの字]）。NAV にない解説（国語2〜5回・社会1,2,4回）は開いたときに文字を読んで作る。 */
(()=>{
const {CZ,CZ_AUDIO,loadPdfLib,pdfBytes,CZ_URA={},CZ_UINS={},URA_LV=[],uraSheet}=window.APP||{};if(!CZ)return;
const NAV=/*NAV*/{};
const SUBJ=[['jpn','国語'],['math','数学'],['eng','英語'],['sci','理科'],['soc','社会']];
const q=s=>document.querySelector(s),es=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const sn=k=>SUBJ.find(s=>s[0]===k)[1];
/* CZ の一覧 → {name, q:問題, a:解説, t:やさしい解説, y:読み方, r:[[名前,PDF]]} */
const G={};
for(const n in CZ){G[n]={};for(const k in CZ[n])G[n][k]=CZ[n][k].groups.map(([name,items])=>{const o={name:name.replace('検査問題','検査').replace('問題',''),r:[]};
  items.forEach(([l,u])=>{if(/^問題/.test(l))o.q=u;else if(l==='解説')o.a=u;else if(l==='やさしい解説')o.t=u;else if(/^読み方/.test(l))o.y=u;else o.r.push([l.replace(/^[^：]*：/,''),u])});return o})}
const X={n:0,k:'',g:0,m:'',r:0,doc:null,task:null,zoom:1,obs:null,tok:0,path:'',lay:0};
const key=p=>p.replace(/^chokuzen\//,''),nav=()=>NAV[key(X.path)]||[];
const css=`
.cv-tb{width:100%;border-collapse:collapse;table-layout:fixed;background:var(--surface)}
.cv-tb th,.cv-tb td{border:1px solid var(--line);padding:5px 4px;text-align:center;vertical-align:top}
.cv-tb th{background:var(--accent-soft);font-family:var(--display);font-weight:900;font-size:15px;vertical-align:middle}
.cv-tb thead th{padding:8px 2px}.cv-tb th:first-child{width:3.8em}
.cv-b{display:block;width:100%;min-height:46px;margin:3px 0;padding:6px 2px;border:2px solid var(--accent);border-radius:10px;background:var(--surface);color:var(--accent);font-size:15px;font-weight:700;touch-action:manipulation}
.cv-b:active{background:var(--accent);color:var(--accent-ink)}
.cv-b.y{border-color:#b8860b;background:#fff3c4;color:#5a3d00}.cv-b.r{border-style:dashed;background:var(--accent-soft)}
.cv-2{display:grid;grid-template-columns:repeat(auto-fit,minmax(58px,1fr));gap:0 4px}
.cv-card{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:12px 10px;margin-bottom:14px;box-shadow:var(--card-shadow)}
#cv{--c:#1a5fd0;--cs:#e6eefc;--ink:#172338;--sf:#5b6980;--ln:#dbe4f2;position:fixed;inset:0;z-index:60;display:flex;flex-direction:column;background:#e7e9ee;color:var(--ink);color-scheme:light}
#cv button{touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.cv-h{flex:none;display:flex;align-items:center;gap:8px;padding:7px 10px;padding-top:calc(7px + env(safe-area-inset-top,0px));background:var(--c);color:#fff}
.cv-h>b{flex:1;min-width:0;font-size:16px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.cv-h button{flex:none;min-height:42px;min-width:42px;padding:0 12px;border:0;border-radius:11px;background:#fff;color:var(--c);font-weight:700;font-size:15px}
.cv-h .pm{font-size:21px;padding:0}
.cv-t{flex:none;position:relative;z-index:3;padding:6px 10px;background:#fff;border-bottom:1px solid var(--ln);display:grid;gap:6px}
.cv-row{display:flex;gap:8px;align-items:center;min-width:0}
.cv-seg{display:flex;gap:4px;padding:3px;border-radius:13px;background:#eef1f6;overflow-x:auto;scrollbar-width:none}
.cv-seg::-webkit-scrollbar{display:none}.cv-seg.cv-fx{flex:1;min-width:0}
.cv-seg button{flex:1 0 auto;min-height:42px;padding:0 12px;border:0;border-radius:10px;background:none;color:var(--sf);font-size:15px;font-weight:700;white-space:nowrap}
.cv-seg button[aria-pressed=true]{background:var(--c);color:#fff}
.cv-seg.cv-gs{flex:none}.cv-seg.cv-gs button[aria-pressed=true]{background:#5a3d00}
.cv-o{flex:1;min-width:0;min-height:42px;display:flex;align-items:center;gap:8px;padding:0 12px;border:1.5px solid var(--c);border-radius:11px;background:#fff;color:var(--c);font-weight:700;font-size:15px;text-align:left}
.cv-o i{margin-left:auto;font-style:normal;padding:2px 10px;border-radius:99px;background:var(--cs);color:var(--ink);font-size:14px;white-space:nowrap}.cv-o i:empty{display:none}
.cv-au{flex:none;min-height:42px;padding:0 14px;border:1.5px solid #237a4a;border-radius:11px;background:#fff;color:#237a4a;font-weight:700;font-size:15px}
.cv-au[aria-expanded=true]{background:#237a4a;color:#fff}
.cv-au.cv-ur{border-color:#C07000;background:#FFF6B3;color:#6B3F00}
.cv-ul{display:block;width:100%;min-height:46px;margin:0 0 6px;padding:8px 12px;border:1px solid #cfd6e2;border-radius:10px;background:#fff;color:var(--ink);font-size:15px;text-align:left}.cv-ul.cv-all{background:#FFF6B3;font-weight:700;text-align:center}
.cv-pg.cv-up{outline:3px solid #C07000}.cv-pg.cv-up>span{bottom:auto;top:4px;color:#C07000;font-weight:700}
.cv-p{position:absolute;left:0;right:0;top:100%;max-height:62vh;overflow-y:auto;overscroll-behavior:contain;padding:8px 10px 12px;background:#fff;box-shadow:0 10px 24px rgba(20,30,60,.2)}
.cv-g{display:flex;gap:8px;padding:6px 0}.cv-g+.cv-g{border-top:1px dashed var(--ln)}
.cv-g>button{flex:none;min-width:72px;min-height:44px;border:0;border-radius:10px;background:var(--c);color:#fff;font-weight:700;font-size:15px}
.cv-g>div{flex:1;display:flex;flex-wrap:wrap;gap:6px}
.cv-s{min-width:52px;min-height:44px;padding:0 9px;border:1.5px solid #cfd6e2;border-radius:10px;background:#fff;color:var(--ink);font-weight:700;font-size:15px;white-space:nowrap}
.cv-s.now{border-color:var(--c);background:var(--cs);color:var(--c)}
.cv-a{display:grid;gap:6px;padding-top:2px}.cv-a>div{display:flex;gap:6px;overflow-x:auto;padding-bottom:2px}.cv-a .cv-s{flex:none}.cv-a audio{width:100%;height:40px}
.cv-b0{flex:1;overflow:auto;padding:10px 8px calc(28px + env(safe-area-inset-bottom,0px));-webkit-overflow-scrolling:touch;touch-action:pan-x pan-y;overscroll-behavior:contain}
.cv-st{margin:0 auto;display:grid;gap:12px;transform-origin:0 0}
.cv-pg{position:relative;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.18)}.cv-pg canvas{display:block;width:100%;height:100%}
.cv-pg>span{position:absolute;right:8px;bottom:5px;font-size:12px;color:#7b8494}
.cv-m{padding:40px 18px;text-align:center;font-weight:700;color:var(--sf)}
.cv-f{position:absolute;left:0;right:0;height:9%;background:#FFF6B3;opacity:.75;pointer-events:none;mix-blend-mode:multiply;transition:opacity .5s .7s}
@media (max-width:620px){.cv-tb th:first-child{width:2.7em}.cv-tb th{font-size:13px}.cv-tb th,.cv-tb td{padding:3px 2px}.cv-b{font-size:13px}.cv-h{gap:5px;padding-inline:6px}.cv-h button{padding:0 9px}.cv-row{flex-wrap:wrap}.cv-seg.cv-fx{flex-basis:100%}}
@media print{#cv{display:none}}`;
/* ---------- 表 ---------- */
function btn(n,k,g,m,c,t,l){return `<button type="button" class="cv-b ${c}" data-cvo="${n},${k},${g},${m}" aria-label="${es('第'+n+'回 '+sn(k)+' '+l)}">${t}</button>`}
window.czPage=(ura='')=>{
  if(!q('#cvcss')){const s=document.createElement('style');s.id='cvcss';s.textContent=css;document.head.appendChild(s)}
  let h='<div class="cv-card"><h3 style="margin:2px 4px 4px">回と教科からすぐ開く</h3><p class="muted small" style="margin:0 4px 10px">マスを押すと問題が開きます。開いたあと、上のボタンで［問題｜解説｜やさしい解説｜読み方｜類題］を切りかえると、見ていた番号と同じ所へ移ります。英語は「🔊 音声」で、問題を見ながらリスニングを流せます。</p><table class="cv-tb"><thead><tr><th scope="col">回</th>'+SUBJ.map(s=>`<th scope="col">${s[1]}</th>`).join('')+'</tr></thead><tbody>';
  for(const n of Object.keys(G))h+=`<tr><th scope="row">第${n}回</th>`+SUBJ.map(([k])=>{const gs=G[n][k]||[];if(!gs.length)return '<td>－</td>';const two=gs.length>1,sh=g=>/選択/.test(g.name)?'選択':'学力';
    return '<td><div class="cv-2">'+gs.map((g,i)=>g.q?btn(n,k,i,'q','',two?sh(g):'問題',(two?g.name+' ':'')+'問題'):'').join('')+'</div>'+
      (gs.some(g=>g.y)?'<div class="cv-2">'+gs.map((g,i)=>g.y?btn(n,k,i,'y','y','⏱'+(two?sh(g):'読み方'),(two?g.name+' ':'')+'長文の読み方マップ'):'').join('')+'</div>':'')+
      (gs[0].r.length?btn(n,k,0,'r','r','類題','類題プリント'):'')+'</td>'}).join('')+'</tr>';
  h=ura+h+'</tbody></table><p class="muted small" style="margin:8px 4px 0">「⏱」は長文の読み方マップです。</p></div>';
  if(window.saCzCard)h+='<div class="grid cz-grid">'+Object.keys(G).map(n=>`<div class="card"><h3>第${n}回　答案用紙・成績</h3>${window.saCzCard(+n)}</div>`).join('')+'</div>';
  return h};
/* ---------- 教材の画面 ---------- */
let V,pb;
function el(){if(V)return;V=document.createElement('div');V.id='cv';V.hidden=true;V.setAttribute('role','dialog');V.setAttribute('aria-modal','true');V.setAttribute('aria-label','直前講習の教材');
  V.innerHTML='<div class="cv-h"><button type="button" data-v="close">‹ もどる</button><b id="cvT"></b><button type="button" id="cvD" data-v="dl" hidden>⬇ 保存</button><button type="button" class="pm" data-v="-" aria-label="縮小">－</button><button type="button" class="pm" data-v="+" aria-label="拡大">＋</button></div>'+
   '<div class="cv-t"><div class="cv-row"><div class="cv-seg cv-gs" id="cvG" role="group" aria-label="学力検査と学校選択の切りかえ"></div><div class="cv-seg cv-fx" id="cvM" role="group" aria-label="表示の切りかえ"></div></div>'+
   '<div class="cv-seg" id="cvR" role="group" aria-label="類題プリント"></div>'+
   '<div class="cv-row" id="cvN"><button type="button" class="cv-o" id="cvO" data-v="nav" aria-expanded="false">大問・番号へジャンプ<i id="cvW"></i></button><button type="button" class="cv-au" id="cvA" data-v="au" aria-expanded="false">🔊 音声</button><button type="button" class="cv-au cv-ur" id="cvU" data-v="ura" aria-expanded="false" hidden>⚡ 裏技</button></div>'+
   '<div class="cv-a" id="cvP" hidden><div id="cvL"></div><audio controls preload="none" id="cvS"></audio></div>'+
   '<div class="cv-p" id="cvJ" hidden></div></div><div class="cv-b0" id="cvB"></div>';
  document.body.appendChild(V);pb=q('#cvB');
  V.addEventListener('click',onClick);
  let tk=0;pb.addEventListener('scroll',()=>{if(!tk)tk=requestAnimationFrame(()=>{tk=0;now()})},{passive:true});
  /* 2本指で拡大・縮小 */
  let P=null;const dist=t=>Math.hypot(t[0].clientX-t[1].clientX,t[0].clientY-t[1].clientY);
  pb.addEventListener('touchstart',e=>{const st=pb.querySelector('.cv-st');if(e.touches.length===2&&st&&X.doc){const r=pb.getBoundingClientRect(),s=st.getBoundingClientRect(),t=e.touches,cx=(t[0].clientX+t[1].clientX)/2,cy=(t[0].clientY+t[1].clientY)/2;
    P={d:dist(t),z:X.zoom,s:1,st,vx:cx-r.left,vy:cy-r.top,fx:(cx-s.left)/s.width,fy:(cy-s.top)/s.height,ox:cx-s.left,oy:cy-s.top}}},{passive:true});
  pb.addEventListener('touchmove',e=>{if(P&&e.touches.length===2){e.preventDefault();P.s=Math.max(.6/P.z,Math.min(3/P.z,dist(e.touches)/P.d));P.st.style.transformOrigin=P.ox+'px '+P.oy+'px';P.st.style.transform='scale('+P.s+')'}},{passive:false});
  const end=()=>{if(!P)return;const p=P;P=null;if(Math.abs(p.s-1)<.03){p.st.style.transform='';return}setZoom(p.z*p.s,p)};
  pb.addEventListener('touchend',end);pb.addEventListener('touchcancel',end);
  pb.addEventListener('gesturestart',e=>e.preventDefault());
  let w=innerWidth;addEventListener('resize',()=>{if(V.hidden||!X.doc||innerWidth===w)return;w=innerWidth;setZoom(X.zoom)});
  addEventListener('keydown',e=>{if(e.key==='Escape'&&!V.hidden){if(!q('#cvJ').hidden)jump(false);else close()}});
  if(window.claude&&claude.use)claude.use('downloads').then(d=>{X.dl=d;q('#cvD').hidden=!d}).catch(()=>{})}
const grp=()=>G[X.n][X.k][X.g],file=()=>{const g=grp();return X.m==='r'?g.r[X.r][1]:g[X.m]};
const MT={q:'問題',a:'解説',t:'やさしい解説',y:'読み方',r:'類題'};
const seg=(on,at,t)=>`<button type="button" ${at} aria-pressed="${on}">${es(t)}</button>`;
function bars(){const gs=G[X.n][X.k],g=grp();
  q('#cvT').textContent='第'+X.n+'回　'+sn(X.k)+(g.name?'（'+g.name+'）':'');
  q('#cvG').hidden=gs.length<2;q('#cvG').innerHTML=gs.map((x,i)=>seg(i===X.g,'data-g="'+i+'"',x.name)).join('');
  q('#cvM').innerHTML=Object.keys(MT).filter(m=>m==='r'?g.r.length:g[m]).map(m=>seg(m===X.m,'data-m="'+m+'"',MT[m])).join('');
  q('#cvR').hidden=X.m!=='r';q('#cvR').innerHTML=X.m==='r'?g.r.map((r,i)=>seg(i===X.r,'data-r="'+i+'"',r[0])).join(''):'';
  V.querySelectorAll('.cv-seg [aria-pressed=true]').forEach(b=>b.scrollIntoView({block:'nearest',inline:'nearest'}));
  const au=CZ[X.n][X.k].audio;q('#cvA').hidden=!au;if(!au)audio(false);else if(q('#cvL').dataset.n!==String(X.n)){q('#cvL').dataset.n=X.n;q('#cvS').removeAttribute('src');q('#cvS').load();
    q('#cvL').innerHTML=(CZ[X.n][X.k].audioList||CZ_AUDIO).map(([f,l])=>`<button type="button" class="cv-s" data-a="${es(au+f+'.mp3')}">▶ ${es(l)}</button>`).join('')}
  navBtn()}
function audio(o){q('#cvP').hidden=!o;q('#cvA').setAttribute('aria-expanded',o);if(!o)q('#cvS').pause()}
function groups(){const o=[];nav().forEach(m=>{let g=o.find(x=>x.d===m[2]);if(!g)o.push(g={d:m[2],s:m,i:[]});if(m[3])g.i.push(m)});return o}
/* ⚡裏技：解説・やさしい解説では間に入っている裏技へ、問題ではやさしい解説の中の裏技へ */
const uK=()=>X.k==='sci'?'sci':'math',uP=()=>CZ_UINS[X.path]?X.path:X.m==='q'&&CZ_UINS[grp().t]?grp().t:'';
function uraPanel(){const p=q('#cvJ'),L=CZ_UINS[uP()]||[],T=CZ_URA[uK()].t;p.dataset.t='u';p.hidden=false;q('#cvU').setAttribute('aria-expanded',true);
  p.innerHTML=URA_LV.map(([l,d],i)=>{const a=L.filter(x=>T[x[1]][1]===i);return a.length?`<div class="ura-lv lv${i}"><b>${es(l)}</b><span>${es(d)}</span></div>`+a.map(([,j,n])=>`<button type="button" class="cv-ul" data-u="${j}-${n}"><b>${es(T[j][2][n][2])}</b>　${es(T[j][0])}</button>`).join(''):''}).join('')+(uraSheet?'<button type="button" class="cv-ul cv-all" data-v="uall">裏技集（全部の回）をひらく</button>':'')}
function goU(k){const e=pb.querySelector('.cv-pg[data-k="'+k+'"]');if(e){pb.scrollTop=top(e)-6;now()}return !!e}
function navBtn(){const h=!nav().length;q('#cvO').hidden=h;q('#cvU').hidden=!uP();q('#cvN').hidden=h&&q('#cvA').hidden&&q('#cvU').hidden;jump(false);now()}
function jump(o){const p=q('#cvJ');p.hidden=!o;p.dataset.t='';q('#cvU').setAttribute('aria-expanded',false);q('#cvO').setAttribute('aria-expanded',o);if(!o)return;const w=at(),L=nav();
  p.innerHTML=groups().map(g=>`<div class="cv-g"><button type="button" data-j="${L.indexOf(g.s)}">大問${g.d}</button><div>${g.i.map(m=>`<button type="button" class="cv-s${m===w?' now':''}" data-j="${L.indexOf(m)}">${es(m[4])}</button>`).join('')}</div></div>`).join('')}
const top=e=>e.getBoundingClientRect().top-pb.getBoundingClientRect().top+pb.scrollTop;
/* いま見ている番号（画面の上のほうの線で決める）。動いた直後は、押した番号をそのまま使う */
function at(){const L=nav();if(!L.length||!pb.querySelector('.cv-pg'))return null;if(X.hold&&Math.abs(pb.scrollTop-X.hold[1])<4)return X.hold[0];
  const y=pb.scrollTop+pb.clientHeight*.12;let p=1,f=0,u='';pb.querySelectorAll('.cv-pg').forEach(e=>{const t=top(e);if(t<=y){u=e.dataset.k||'';if(!u){p=+e.dataset.p;f=(y-t)/e.offsetHeight}}});
  if(u){const [j,i]=u.split('-'),a=CZ_URA[uK()].t[j][2][i][2].match(/\d+/g)||[],w=L.find(m=>m[2]===+a[0]&&m[3]===+(a[1]||0));if(w)return w}
  let b=L[0];L.forEach(m=>{if(m[0]<p||(m[0]===p&&m[1]<=f))b=m});return b}
function now(){if(!V||V.hidden)return;const w=at();q('#cvW').textContent=w?'いま 大問'+w[2]+(w[4]?' '+w[4]:''):''}
function go(m,fl){const e=pb.querySelector('.cv-pg[data-p="'+m[0]+'"]');if(!e)return;pb.scrollTop=top(e)+m[1]*e.offsetHeight-6;X.hold=[m,pb.scrollTop];
  if(fl){const f=document.createElement('div');f.className='cv-f';f.style.top=m[1]*100+'%';e.appendChild(f);requestAnimationFrame(()=>requestAnimationFrame(()=>f.style.opacity=0));setTimeout(()=>f.remove(),1400)}now()}
function place(w){const L=nav();return w&&(L.find(m=>m[2]===w[2]&&m[3]===w[3])||L.find(m=>m[2]===w[2]))}
function stop(){if(X.obs)X.obs.disconnect();X.obs=null;if(X.task)try{X.task.destroy()}catch(e){}if(X.ut)try{X.ut.destroy()}catch(e){}X.ut=X.task=X.doc=null;X.hold=null}
const keep=w=>{if(X.m==='y'&&X.last&&w&&X.last[2]===w[2])return X.last;return X.last=w};
async function open(n,k,g,m,r,uk){el();
  const same=!V.hidden&&X.n===n&&X.k===k&&X.g===g&&X.m!=='r'&&m!=='r',w=same?keep(at()):null,ra=same&&pb.scrollHeight?pb.scrollTop/pb.scrollHeight:0;
  if(X.n!==n||X.k!==k)X.zoom=1;stop();Object.assign(X,{n,k,g,m,r:r||0});if(!grp()[m]||(m==='r'&&!grp().r.length)){X.m=m='q'}
  const tk=++X.tok;X.path=file();V.hidden=false;document.body.style.overflow='hidden';pb.innerHTML='<div class="cv-m">読みこみ中…</div>';bars();
  try{const lib=await loadPdfLib(),data=new Uint8Array(await pdfBytes(X.path));if(tk!==X.tok)return;
    X.task=lib.getDocument({data,isEvalSupported:false});const doc=await X.task.promise;if(tk!==X.tok)return;X.doc=doc;
    if(!NAV[key(X.path)]&&m==='a'){NAV[key(X.path)]=await autoNav(doc);if(tk!==X.tok)return;navBtn()}
    if(!await layout()||tk!==X.tok)return;const p=place(w);if(uk&&goU(uk));else if(p)go(p,true);else{pb.scrollTop=ra*pb.scrollHeight;now()}
  }catch(e){if(tk===X.tok)pb.innerHTML='<div class="cv-m">PDFを開けませんでした。<br><span style="font-size:13px">'+es(e&&e.message||e)+'</span></div>'}}
async function layout(){const doc=X.doc,id=++X.lay;if(X.obs)X.obs.disconnect();
  if(!doc.vs){const a=[],I=CZ_UINS[X.path]||[],T=I.length?CZ_URA[uK()].t:[];for(let i=1;i<=doc.numPages;i++)a.push((await doc.getPage(i)).getViewport({scale:1}));doc.vs=a;doc.ls=[];a.forEach((v,i)=>{doc.ls.push({p:i+1,h:v.height/v.width,t:(i+1)+' / '+a.length});I.filter(x=>x[0]===i+1).forEach(([,j,n])=>T[j][2][n][3].forEach(u=>doc.ls.push({u,k:j+'-'+n,h:1.41429,t:'⚡裏技'})))})}
  if(doc!==X.doc||id!==X.lay)return false;const land=doc.vs.filter(v=>v.width>v.height).length>doc.numPages/2,W=Math.round(Math.min(pb.clientWidth-16,land?1300:900)*X.zoom);
  pb.innerHTML='<div class="cv-st" style="width:'+W+'px">'+doc.ls.map((x,i)=>'<div class="cv-pg'+(x.u?' cv-up" data-k="'+x.k:'" data-p="'+x.p)+'" data-i="'+i+'" style="height:'+W*x.h+'px"><span>'+x.t+'</span></div>').join('')+'</div>';
  /* 近くのページだけ描き、離れたら消す（ページの多い教材でもタブレットが重くならないように） */
  X.obs=new IntersectionObserver(L=>L.forEach(e=>{const t=e.target;t.on=e.isIntersecting;if(t.on)draw(t,doc,W);else{const c=t.querySelector('canvas');if(c){c.width=c.height=0;c.remove()}}}),{root:pb,rootMargin:'1100px 0px'});
  pb.querySelectorAll('.cv-pg').forEach(e=>X.obs.observe(e));return true}
const uDoc=doc=>doc.ud=doc.ud||(async()=>{const lib=await loadPdfLib();return X.ut=await lib.getDocument({data:new Uint8Array(await pdfBytes(CZ_URA[uK()].f)),isEvalSupported:false}).promise})().catch(e=>{doc.ud=null;throw e});
async function draw(t,doc,W){if(t.busy||t.querySelector('canvas'))return;t.busy=1;try{const x=doc.ls[t.dataset.i],g=await (x.u?await uDoc(doc):doc).getPage(x.u||x.p),v=g.getViewport({scale:1});if(!t.on)return;
  const s=Math.min(devicePixelRatio||1,2)*W/v.width,k=Math.min(1,Math.sqrt(1.2e7/(v.width*v.height*s*s))),vp=g.getViewport({scale:s*k}),c=document.createElement('canvas');c.width=vp.width;c.height=vp.height;
  await g.render({canvasContext:c.getContext('2d'),viewport:vp}).promise;if(t.on&&t.isConnected)t.insertBefore(c,t.firstChild)}catch(e){}finally{t.busy=0}}
async function setZoom(z,p){z=Math.max(.6,Math.min(3,z));const st=pb.querySelector('.cv-st');if(!X.doc||!st)return;
  const r=pb.getBoundingClientRect(),s=st.getBoundingClientRect();p=p||{vx:pb.clientWidth/2,vy:pb.clientHeight/2,fx:(r.left+pb.clientWidth/2-s.left)/s.width,fy:(r.top+pb.clientHeight/2-s.top)/s.height};
  X.zoom=z;X.hold=null;if(!await layout())return;const n=pb.querySelector('.cv-st'),a=pb.getBoundingClientRect(),b=n.getBoundingClientRect();
  pb.scrollLeft+=b.left-a.left+p.fx*b.width-p.vx;pb.scrollTop+=b.top-a.top+p.fy*b.height-p.vy;now()}
/* 位置データのない解説：見出し「大問N」「問N」を文字から読む */
async function autoNav(doc){const o=[],seen={};let d=0;const add=(p,y,s,l)=>{if(d&&!seen[d+'-'+s]){seen[d+'-'+s]=1;o.push([p,Math.max(0,y-.008),d,s,l])}};
  for(let i=1;i<=doc.numPages;i++){const g=await doc.getPage(i),v=g.getViewport({scale:1}),R=[];
    (await g.getTextContent()).items.forEach(t=>{if(!t.str.trim())return;const h=Math.hypot(t.transform[2],t.transform[3]),x=t.transform[4],b=t.transform[5],l=R[R.length-1];
      if(l&&Math.abs(l.b-b)<.6&&Math.abs(l.h-h)<.6&&x-l.e<h*2.5&&x>=l.e-2){l.s+=t.str;l.e=x+t.width}else R.push({s:t.str,h,x,b,e:x+t.width,y:1-(b+h*.88)/v.height})});
    R.sort((a,b)=>Math.abs(a.y-b.y)<.012?a.x-b.x:a.y-b.y).forEach(l=>{const s=l.s.replace(/\s/g,'').replace(/[０-９]/g,c=>String.fromCharCode(c.charCodeAt(0)-65248));if(l.y>.8||l.x>110)return;let m;
      if((m=s.match(/^大問(\d)/))&&l.h>=8.8){d=+m[1];add(i,l.y,0,'')}else if((m=s.match(/^問(\d)(?:[・、](\d)(?!\d))?/))&&l.h>=10.5){add(i,l.y,0,'');add(i,l.y,+m[1],'問'+m[1]);if(m[2])add(i,l.y,+m[2],'問'+m[2])}})}
  return o}
async function save(b){if(!X.dl||b.disabled)return;const g=grp(),t=b.textContent;b.disabled=true;b.textContent='準備中…';let r='保存しました';
  try{await X.dl.save({filename:'直前講習第'+X.n+'回_'+sn(X.k)+(g.name?'_'+g.name:'')+'_'+MT[X.m]+(X.m==='r'?'_'+g.r[X.r][0].replace(/[^0-9A-Za-z\u3040-\u30ff\u4e00-\u9fff]+/g,'_'):'')+'.pdf',data:new Blob([await pdfBytes(X.path)],{type:'application/pdf'})})}
  catch(e){r=e&&e.code==='declined'?t:'保存できません'}b.textContent=r;setTimeout(()=>{b.textContent='⬇ 保存';b.disabled=false},1800)}
function close(){X.tok++;stop();audio(false);jump(false);V.hidden=true;pb.innerHTML='';X.n=0;const s=q('#sheet');document.body.style.overflow=s&&!s.hidden?'hidden':''}
function onClick(e){const b=e.target.closest('button');if(!b){if(!e.target.closest('#cvJ'))jump(false);return}const D=b.dataset;
  if(D.v==='nav')return jump(q('#cvJ').hidden||q('#cvJ').dataset.t==='u');
  if(D.v==='ura'){const o=q('#cvJ').hidden||q('#cvJ').dataset.t!=='u';jump(false);if(o)uraPanel();return}
  if(D.u){jump(false);if(!goU(D.u))open(X.n,X.k,X.g,'t',0,D.u);return}
  if(D.v==='uall'){const k=uK();close();uraSheet(k);return}
  if(D.j!=null){const m=nav()[+D.j];jump(false);return go(m,true)}
  jump(false);
  if(D.m){if(D.m!==X.m)open(X.n,X.k,X.g,D.m)}
  else if(D.g!=null){if(+D.g!==X.g)open(X.n,X.k,+D.g,X.m)}
  else if(D.r!=null){if(+D.r!==X.r)open(X.n,X.k,X.g,'r',+D.r)}
  else if(D.a){const s=q('#cvS');V.querySelectorAll('#cvL .now').forEach(x=>x.classList.remove('now'));b.classList.add('now');s.src=D.a;s.play().catch(()=>{})}
  else if(D.v==='au')audio(q('#cvP').hidden);
  else if(D.v==='dl')save(b);else if(D.v==='close')close();else if(D.v)setZoom(X.zoom+(D.v==='+'?.25:-.25))}
document.addEventListener('click',e=>{const b=e.target.closest('[data-cvo]');if(!b)return;const [n,k,g,m]=b.dataset.cvo.split(',');open(n,k,+g,m)});
window.__cvAuto=autoNav;
if(APP.route==='chokuzen')APP.render();
})();
