import re,json,os,shutil
from reg_g import yrs,NM,RO
s=open('ka2/index.html',encoding='utf8').read();NAV,MIX=json.load(open('k_nav.json'))
for f in('kako/2022/sugaku_s_kaisetsu.pdf','kako/2022/teinei/sugaku_s.pdf'):
    for m in NAV[f]:
        if m[4]=='⚡⒀の裏技': m[4]='⚡⑸の裏技'
D=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a);s=s.replace(a,b)
m=re.search(r'const NAV=(\{.*?\});\n',s);s=s[:m.start(1)]+D(NAV)+s[m.end(1):]
r('const NAV=','// MIX：4MBをこえるPDFは、裏技のページを別ファイルに置いて、画面と保存のときに間へ入れる [裏技PDF, [前のページ,…]]（NAV のページは入れたあとの番号）\nconst MIX='+D(MIX)+';\nconst NAV=')
r('"学力・選択 大問1⒀"','"学力 大問1⒀・選択 大問1⑸"')
TT={'hiku':'ひくだけ','hanbun':'2つで支えたら半分','tanni1':'1つ分にそろえる','gyaku':'ひっくり返してかける','kimari':'覚えておくきまり','tani':'単位の近道','hi':'比をそのまま','netsu':'水の温度に直す','graph':'グラフは2点だけ','kakudo':'30°・60°','gaisan':'ざっくり計算'}
Y=yrs('rika-kako');new=''
for t in RO:
    if t not in Y: continue
    new+=','+D([TT[t],NM[t],sum(len(q) for _,q in Y[t]),'rika-'+t,Y[t],'理科']);os.makedirs('k4/kako/urawaza',exist_ok=True);shutil.copy(f'u_kakomon-urawaza-rika-kako-{t}.pdf',f'k4/kako/urawaza/rika-{t}.pdf')
shutil.copy('u_kakomon-urawaza-kako-seihoukei.pdf','k4/kako/urawaza/seihoukei.pdf')
i=s.index('const UR=');j=s.index('];\n',i);s=s[:j]+new+s[j:]
r("$('#ura').innerHTML=UR.map((u,i)=>'<button","const usub=u=>u[5]||'数学';\n$('#ura').innerHTML=UR.map((u,i)=>(!i||usub(u)!==usub(UR[i-1])?'<h3 class=\"ura-h\">'+usub(u)+'の裏技</h3>':'')+'<button")
r("'<small>数学の裏技</small>'","'<small>'+usub(UR[i])+'の裏技</small>'")
r("$('#tb').innerHTML=UR.map((u,j)=>'<button","$('#tb').innerHTML=UR.map((u,j)=>usub(u)!==usub(UR[i])?'':'<button")
r("return '数学の裏技_'+","return usub(UR[X.r])+'の裏技_'+")
r("// ---------- 数学の裏技 ----------","// ---------- 裏技集（数学・理科） ----------")
r(".ura-btn{",".ura-h{grid-column:1/-1;margin:8px 2px 0;font-size:16px;line-height:1.4}\n.ura-btn{")
# 間に入れて開く
r("const doc=await X.task.promise;if(tok!==X.tok)return;X.doc=doc;await layout();\n    const tp=","const doc=await mixDoc(await X.task.promise);if(tok!==X.tok)return;X.doc=doc;await layout();\n    const tp=")
r("async function layout(){","""async function mixDoc(doc){const x=MIX[X.path];if(!x)return doc;
  const r=await fetch(x[0]);if(!r.ok)throw new Error('裏技のページが見つかりません（'+r.status+'）');X.task2=pdfjsLib.getDocument({data:new Uint8Array(await r.arrayBuffer()),isEvalSupported:false});
  const u=await X.task2.promise,list=[];for(let i=1;i<=doc.numPages;i++){list.push([doc,i]);x[1].forEach((p,k)=>{if(p===i)list.push([u,k+1])})}
  return {numPages:list.length,getPage:i=>list[i-1][0].getPage(list[i-1][1])}}
async function mixSave(p){const x=MIX[p];if(!window.PDFLib)await new Promise((ok,ng)=>{const c=document.createElement('script');c.src='lib/pdf-lib.min.js';c.onload=ok;c.onerror=ng;document.head.appendChild(c)});
  const get=async f=>{const r=await fetch(f);if(!r.ok)throw new Error('x');return PDFLib.PDFDocument.load(await r.arrayBuffer())};
  const a=await get(p),b=await get(x[0]),pg=await a.copyPages(b,b.getPageIndices());for(let k=pg.length-1;k>=0;k--)a.insertPage(x[1][k],pg[k]);
  return new Blob([await a.save()],{type:'application/pdf'})}
async function layout(){""")
r("X.doc=null;X.task=null}","if(X.task2){try{X.task2.destroy()}catch(e){}}X.doc=null;X.task=null;X.task2=null}")
r("try{const r=await fetch(p);if(!r.ok)throw new Error('x');await DL.save({filename:dlName(p),data:await r.blob()})}","try{let b;if(MIX[p])b=await mixSave(p);else{const r=await fetch(p);if(!r.ok)throw new Error('x');b=await r.blob()}await DL.save({filename:dlName(p),data:b})}")
# 裏技のページから問題へ切りかえるときは、その問題へ
r("want=sameSet?whereAt(X.path):null;","want=sameSet?baseOf(X.path,whereAt(X.path)):null;")
r("function placeOf(","function baseOf(path,w){const mk=NAV[path]||[];let i=mk.indexOf(w);while(i>0&&mk[i][3]>=900)i--;return i>=0?mk[i]:w}\nfunction placeOf(")
open('k4/index.html','w',encoding='utf8').write(s)
