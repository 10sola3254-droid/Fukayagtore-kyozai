#!/usr/bin/env python3
"""くわしい解説を組む。 python3 build.py 出力フォルダ [--all 全部版.pdf] [Section番号…]
  smart2-<sec>-kaisetsu.pdf ＋ .daimon.json（番号の位置）。ページ割りは下の JS（1問は1枚に収める／共通の問題文はくり返す）。"""
import sys,importlib,os,json,re
from html import escape
def FIXH(h):
    # ▱ は字が小さいので大きくする。やさしい解説は答えがあとに出るので「下の証明」→「上の証明」
    h = h.replace('▱', '<span style="font-size:1.7em;line-height:.5;vertical-align:-.12em">▱</span>')
    if not MODE['ez']: return h
    # 置きかえるのは「答え」の枠の中だけ（問題文の「下の図の」はそのまま）
    return re.sub(r'<div class="an">.*?</div>', lambda m: m[0].replace('下の証明', '上の証明').replace('下の図', '上の図').replace('下の説明', '上の説明').replace('下の表', '上の表'), h, flags=re.S)
import lib
EZM='--easy' in sys.argv
if EZM: sys.argv.remove('--easy')
lib.MODE['ez']=EZM
from lib import *
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from marks import table,TITLES,SET,PRE,GRADE,WORK,names
from playwright.sync_api import sync_playwright
if WORK:      # 学校ワーク：内容は w_○○.py
    W_=importlib.import_module('w_'+SET)
    if hasattr(W_,'RIKA'): __import__('rk').render()      # 理科
    if hasattr(W_,'EIGO'): __import__('ek').render()      # 英語（2026-12-23）
    SECS[:]=[x for x in SECS if x[0] in TITLES]
elif SET=='1':      # 中1（Section 64〜102）：内容は k1〜k5、やさしい解説の言葉は ez1
    if EZM: importlib.import_module('ez1').setup()
    for i in range(1,6): importlib.import_module(f'k{i}')
else:
    for i in range(1,7): importlib.import_module(f'c{i}')
if not WORK: importlib.import_module('st'+SET).install()      # はじめの Study・Check（2026-12-24）
RIKA=bool(WORK) and hasattr(W_,'RIKA')      # 理科：漢字すべてにふりがな（fk.py。2026-12-23）
FURI=RIKA and (getattr(__import__('marks').W,'SUBJ','')!='社会' or getattr(__import__('marks').W,'FURI',False))      # 社会は sr.py（むずかしい漢字だけ）なので fk は使わない。ファイル名も -r2 にしない
if FURI: import fk
EIGO=bool(WORK) and hasattr(W_,'EIGO')
KS='kaisetsu-r2' if FURI or WORK and hasattr(W_,'KOKU') and 'gkt' not in SET else 'kaisetsu' if WORK else 'kaisetsu-r2';YS='yasashii-r2' if FURI else 'yasashii' if WORK else 'yasashii-r3' if SET=='1' else 'yasashii-r2';BOOK=getattr(__import__('marks').W,'BOOK','学校ワーク')+' 'if WORK else 'スマートワーク';      # やさしい解説は 2026-12-22 に全ステップ図入りに作り直した（中1・中2とも -r2）
if EIGO: BOOK='英語'+BOOK
ALLT=W_.ALLT if WORK else '平面図形〜データの活用' if SET=='1' else '証明〜箱ひげ図'
out=sys.argv[1];rest=sys.argv[2:];allp=None
if '--all' in rest: k=rest.index('--all');allp=rest[k+1];del rest[k:k+2]
T_=table();HERE=os.path.dirname(os.path.abspath(__file__))
HD='<!DOCTYPE html><html lang="ja"><meta charset="utf-8"><title>%s</title><style>'+CSS+(__import__('ez').CSS if EZM else '')+(__import__('d1').CSS1+__import__('vz').CSS if SET=='1' or WORK else '')+(__import__('rk').CSS+(fk.CSS if FURI else '') if RIKA else '')+(__import__('rk').CSS+__import__('ek').CSS if EIGO else '')+'</style><body'+(' data-rika="1"' if WORK and (hasattr(W_,'RIKA') or hasattr(W_,'EIGO') or hasattr(W_,'KOKU') and 'gkt' not in SET) else '')+(' data-koku="1"' if WORK and hasattr(W_,'KOKU') else '')+(' data-nop="1"' if getattr(getattr(__import__('marks'),'W',None),'BOOK','')in('冬休み課題','期末テスト') and SET[0]=='x' else '')+'>'
def src(s):
    n,t,p,b=s;n=str(n)
    b=re.sub(r'<svg ([^>]*?)width="([\d.]+)" height="([\d.]+)"(?![^>]*viewBox)',r'<svg \1viewBox="0 0 \2 \3" width="\2" height="\3"',b)
    nm=names(n);g=[[d,nm[d][0],[[c,l] for c,l,_,_ in L],nm[d][1]] for d,_,L in T_[n]]
    return f'<div class="src" data-sec="{n}" data-np="{'1' if getattr(getattr(__import__('marks'),'W',None),'NP',False) and not EZM else ''}" data-t="{escape(fk.HT(T(t))) if FURI else T(t)}" data-rb="{escape(json.dumps({v[0]:fk.HT(v[0]) for v in nm.values()},ensure_ascii=False)) if FURI else ''}" data-hb="{escape(json.dumps({v[0]:re.sub('練習(?=[❶❷])','',v[0]).replace('やって','や').replace('練習','練').replace('仕上','仕').replace('語句','語') for v in nm.values()},ensure_ascii=False)) if EIGO else ''}" data-ht="{re.sub(r'Real Life English (.).*',r'R.L.E.\1',re.sub(r'^(Unit \S+).*',r'\1',t)) if EIGO else ''}" data-p="{p}" data-g=\'{json.dumps(g,ensure_ascii=False)}\'>{b}</div>'
JS=r'''([per,BZ,BW,FT])=>{
 const warn=[],el=(c,h='')=>{const e=document.createElement('div');e.className=c;e.innerHTML=h;return e};
 const LIM=26+52+1005; let gp=0; const pos={};
 const srcs=[...document.querySelectorAll('.src')];
 for(const S of srcs){
  const RB=JSON.parse(S.dataset.rb||'{}'),rb=x=>RB[x]||x,HB=JSON.parse(S.dataset.hb||'{}'),sec=S.dataset.sec,G=JSON.parse(S.dataset.g),pages=[];let P=null,In=null,lead=null;
  const np=()=>{P=el('page','<div class="loc"></div>');In=el('in');P.append(In);document.body.append(P);pages.push(P)};
  const fits=()=>{const l=In.lastElementChild;return !l||l.getBoundingClientRect().bottom-P.getBoundingClientRect().top<=LIM};
  np();
  let keep=[];                       // bw・共通文は次の問題と離さない
  const qend=q=>{if(!q.querySelector(':scope>.end'))q.append(el('end','― '+q.dataset.n+' ここまで ―'))};
  const again=p=>{const a=p.cloneNode(true);if(p.dataset.rep!==undefined){if(!p.dataset.rep)a.style.display='none';a.className='pb ld';a.innerHTML='<div class="tx">'+p.dataset.rep+'</div>'}a.classList.add('again');a.querySelectorAll('.mk').forEach(m=>{const s=document.createElement('span');s.innerHTML=m.innerHTML;m.replaceWith(s)});return a};
  const okl=b=>{const m=lead&&(lead.textContent.trim().match(/^\((\d)\)/)||[])[1];const n=((b.classList.contains('q')?b:b.querySelector('.q'))||{dataset:{}}).dataset.n||'';return lead&&(!m||n.startsWith('('+m+')'))},place=b=>{
   In.append(b);if(fits())return;
   // 公式だけ／注意だけのページを作らない：少しだけ小さくして同じページに入れる
   const used=()=>{b.remove();const l=In.lastElementChild;const v=l?(l.getBoundingClientRect().bottom-P.getBoundingClientRect().top)/LIM:0;In.append(b);return v};
   if(S.dataset.np||!b.classList.contains('q')&&!b.classList.contains('hq')||used()<.42){
     const z0=In.style.zoom,w0=In.style.width;
     for(const z of [.97,.94,.91,.885].concat(S.dataset.np?[.86,.83]:[])){In.style.zoom=BZ*z;In.style.width=BW/z+'px';if(fits())return}
     In.style.zoom=z0;In.style.width=w0}
   const RP=lead&&lead.dataset.rep!==undefined;      // 共通の問題文を短くくり返す単元（GKT 25〜29・34）：ページをあけずに、手順の切れ目で分ける
   const inpl=b.classList.contains('q')&&(FT?used()<.55&&b.getBoundingClientRect().height>LIM-175:RP&&used()<.62);
   if(!inpl&&In.children.length>keep.length+1){
     b.remove();keep.forEach(k=>k.remove());np();
     if(okl(b)&&!keep.includes(lead)&&(b.classList.contains('q')||b.classList.contains('hq')))In.append(again(lead));
     keep.forEach(k=>In.append(k));In.append(b);if(fits())return;}
   if(b.classList.contains('hq')){const qs=[...b.querySelectorAll('.q')];b.remove();for(const q of qs){place(q);keep=[]}return}
   if(b.classList.contains('q')){
     for(const z of [.97,.94]){b.style.zoom=z;if(fits())return}b.style.zoom='';
     const ch=[...b.children],mkq=()=>{const c=b.cloneNode(false);In.append(c);return c};b.remove();
     let cur=mkq(),n=0;
     for(const c of ch){cur.append(c);
       if((FT||RP)&&!fits()&&n>0&&c.matches('.an,.hm,.ms,.end')){const z0=In.style.zoom,w0=In.style.width;for(const z of [.97,.94,.91,.88]){In.style.zoom=BZ*z;In.style.width=BW/z+'px';if(fits())break}if(!fits()){In.style.zoom=z0;In.style.width=w0}}
       if(!fits()&&n>0&&RP&&c.matches('.end')){c.remove();continue}
       if(!fits()&&n>0){
        c.remove();const sb=cur.lastElementChild&&cur.lastElementChild.matches('.sbh')?cur.lastElementChild:null;if(sb)sb.remove();np();if(okl(b))In.append(again(lead));cur=mkq();cur.classList.add('cont');cur.append(again(ch[0]));if(sb)cur.append(sb);cur.append(c);
        if(!fits())warn.push(sec+' '+b.dataset.d+b.dataset.n+' まだ大きい')}
       n++}
     return}
   for(const z of [.97,.94,.9]){b.style.zoom=z;if(fits())return}
   warn.push(sec+' '+b.className+' 大きい '+(b.textContent||'').slice(0,20))};
  for(const b of [...S.children]){
   b.querySelectorAll('.q').forEach(qend);if(b.classList.contains('q'))qend(b);
   if(b.classList.contains('bw')&&b.dataset.d=='1'&&G[0][1]=='Study'&&In.children.length)np();      // STEP1 は新しいページから（Study・Check の続きに入れない）
   if(S.dataset.np&&b.classList.contains('bw')&&In.children.length&&P.querySelector('.q'))np();      // 冬休み課題（社会2年）：問題と同じページで切る（wk の NP）
   if(b.classList.contains('ov')){if(In.children.length)np();P.classList.add('land');In.append(b);np();keep=[];lead=null;continue}      // 国語：本文の一覧は横向きのページに1見開きずつ
   if(b.classList.contains('bw')){lead=null;keep=[b];In.append(b);continue}
   if(b.classList.contains('ld')){keep=keep.filter(k=>k.classList.contains('bw'));lead=b;In.append(b);keep.push(b);if(!fits()){keep.forEach(k=>k.remove());np();keep.forEach(k=>In.append(k))}continue}
   place(b);keep=[]}
  if(!fits())warn.push(sec+' 最後はみ出し');
  if(!In.children.length){P.remove();pages.pop()}
  // 見出しの現在地・フッター
  const flat=[];G.forEach(([d,n,L])=>{if(!L.length)flat.push([d,0]);else{const seen=new Set();L.forEach(([c])=>{const t=Math.floor(c/10);if(!seen.has(t)){seen.add(t);flat.push([d,t])}})}});
  const idx=(d,t)=>flat.findIndex(f=>f[0]==d&&f[1]==t);
  const on=pages.map(p=>{const s=new Set();
    p.querySelectorAll('.q,[data-pc]').forEach(q=>{const d=+(q.dataset.d),cs=(q.dataset.c||q.dataset.pc).split(',').map(Number);cs.forEach(c=>{let i=idx(d,Math.floor(c/10));if(i<0)i=idx(d,0);if(i<0&&c==0)flat.forEach((f,j)=>{if(f[0]==d)s.add(j)});if(i>=0)s.add(i)})});return s});
  pos[sec]=[];let mx=-1;
  pages.forEach((p,k)=>{gp++;const now=on[k];
   let h=`<div class="t">${document.body.dataset.rika?`<span>${document.body.dataset.nop?'':'p.'}${sec}　${S.dataset.t}</span>`:sec+'　'+S.dataset.t}</div>`;
   G.forEach(([d,n,L,co])=>{const it=flat.map((f,i)=>[f,i]).filter(x=>x[0][0]==d);const act=it.some(x=>now.has(x[1]));
     h+=`<div class="g d${co}${act?' on':''}"><b>${HB[n]||rb(n)}</b>`+(L.length?it.map(([f,i])=>`<span class="${now.has(i)?'now':i<=mx?'done':''}">${document.body.dataset.koku?((L.find(x=>Math.floor(x[0]/10)==f[1])||[])[1]||String(f[1])).replace(/\(.*$/,''):f[1]}</span>`).join(''):(act?'<span class="now">●</span>':''))+'</div>'});
   h+=`<div class="p">${k+1} / ${pages.length}</div>`;const loc=p.querySelector('.loc');loc.innerHTML=h;
   if(document.body.dataset.nop&&flat.length>19)loc.querySelectorAll('.g:not(.on) span').forEach(e=>e.remove());
   const t=loc.querySelector('.t');let fs=16;const mn=G[0][1]=='Study'?12.5:9;if(S.dataset.ht&&loc.scrollWidth>loc.clientWidth)t.innerHTML=`<span>${document.body.dataset.nop?'':'p.'}${sec}　${S.dataset.ht}</span>`;while(loc.scrollWidth>loc.clientWidth&&fs>mn){fs-=.5;t.style.fontSize=fs+'px';}
   if(loc.scrollWidth>loc.clientWidth){loc.classList.add('tight');fs=13;t.style.fontSize='13px'}
   if(loc.scrollWidth>loc.clientWidth){t.style.whiteSpace='normal';t.style.fontSize='11px';t.style.lineHeight='1.2';t.style.flex='1 1 60px'}
   if(loc.scrollWidth>loc.clientWidth)loc.querySelectorAll('.g:not(.on) span').forEach(e=>e.remove());  // 番号が多すぎる単元は、いまの大問の番号だけ出す
   if(loc.scrollWidth>loc.clientWidth){loc.querySelectorAll('.g').forEach(e=>{e.style.gap='1px';e.style.padding='0 2px'});loc.querySelectorAll('.g span').forEach(e=>{e.style.minWidth='9px';e.style.fontSize='8.5px';e.style.padding='0 1px'});loc.querySelectorAll('.g b').forEach(e=>{e.style.fontSize='9px'})}  // まだ入らないとき（2つの大問の番号が同じページに出る用語集など）は番号を小さく
   if(loc.scrollWidth>loc.clientWidth)warn.push(sec+' 見出し帯はみ出し '+(loc.scrollWidth-loc.clientWidth));
   if(S.dataset.ht){const o=t.innerHTML,f=t.style.cssText;t.innerHTML=`<span>${document.body.dataset.nop?'':'p.'}${sec}　${S.dataset.t}</span>`;t.style.cssText='white-space:normal;font-size:12px;line-height:1.25;flex:1 1 60px;min-width:0';if(loc.scrollWidth>loc.clientWidth||t.scrollHeight>42){t.innerHTML=o;t.style.cssText=f}}
   now.forEach(i=>mx=Math.max(mx,i));
   const SN=per&&!document.title.startsWith('スマートワーク')?(document.title.includes('学力アップ')?'問題':'単元'):' Section ';const TG=S.dataset.rb&&SN=='単元'?'<ruby>単元<rt>たんげん</rt></ruby>':SN;let nx=FT?`この${TG}はここまで！`:`この${TG}はここまで。おつかれさま！`;
   const nq=pages[k+1];if(nq){const c=nq.querySelector('.q,[data-pc]');const D=Object.fromEntries(G.map(g=>[g[0],g[1]]));
     if(c){const nm=c.dataset.n||'';nx=(c.classList.contains('cont')?'つづき ▶ ':'つぎは ▶ ')+rb(D[c.dataset.d])+(nm&&nm!=D[c.dataset.d]?' '+nm:'')}else nx='つづく ▶'}
   p.append(el('ft',`<span>© 2026 学習空間 深谷上柴教室　無断転載・複製・配布を禁じます${FT?'　'+FT:''}</span><span class="nx">${nx}</span><span class="pn">- ${per?k+1:gp} -</span>`));
   const R=p.getBoundingClientRect();
   p.querySelectorAll('a.mk,[data-pc] .sh i').forEach(m=>{const r=(m.querySelector('.no')||m).getBoundingClientRect(),q=m.closest('[data-pc],.q');const top=(m.closest('.q')||m.closest('.st')||m).getBoundingClientRect();
     const dc=m.tagName=='A'?m.getAttribute('href').split('/').slice(-2):[q.dataset.d,String(+m.textContent.replace(/\D/g,'')*10)];
     pos[sec].push([k+1,+dc[0],dc[1].split('-').map(Number),(r.right-R.left)/794,(r.top+r.height/2-R.top)/1122,(top.top-R.top)/1122])});
   // はみ出し検査
   p.querySelectorAll('.in svg,.in table,.in .tx,.in .q').forEach(e=>{const r=e.getBoundingClientRect();if(r.right>R.left+794-28)warn.push(sec+' p'+(k+1)+' 右はみ出し '+Math.round(r.right-R.left-766)+' '+e.tagName+(e.textContent||'').slice(0,18))});
  });
  pages.forEach((p,k)=>{const l=p.querySelector('.in').lastElementChild;if(l&&l.getBoundingClientRect().bottom-p.getBoundingClientRect().top>LIM+2)warn.push(sec+' p'+(k+1)+' 下はみ出し')});
  if(FT)pages.forEach((p,k)=>p.querySelectorAll('.km').forEach(m=>{const K=m.getBoundingClientRect(),f=m.querySelector('.kf'),t=m.querySelector('.kt'),nm=' p'+(k+1)+' '+(m.textContent||'').slice(0,14);
    m.querySelectorAll('.kf svg,.kf table,.kf .opr,.kf .bals').forEach(e=>{const r=e.getBoundingClientRect();if(r.right>K.right+1||r.left<K.left-1)warn.push(sec+nm+' コマから図がはみ出し '+Math.round(Math.max(r.right-K.right,K.left-r.left)))});
    if(!f)warn.push(sec+nm+' 図のないコマ');
    if(f&&t&&!m.classList.contains('wd')&&!m.closest('.kp')){const b=t.getBoundingClientRect();let mx=0;f.querySelectorAll('svg,table').forEach(e=>mx=Math.max(mx,e.getBoundingClientRect().right));if(mx>b.left+3)warn.push(sec+nm+' 図と文が重なる '+Math.round(mx-b.left))}}));
  pos[sec].n=pages.length;pos[sec].push(['fill',...pages.map(p=>{const l=p.querySelector('.in').lastElementChild;return Math.round((l.getBoundingClientRect().bottom-p.getBoundingClientRect().top)/LIM*100)})]);
 }
 srcs.forEach(s=>s.remove());document.querySelectorAll('a.mk').forEach(a=>a.removeAttribute('href'));
 return [pos,warn]}'''
def jmarks(sec,L):
    """問題の番号すべてに、解説の位置を必ず1つ割りあてる"""
    pg=lambda d,c:next((x for x in L if x[1]==d and c in x[2]),None)
    marks=[];nav=[];btn=[];miss=[];seen=set()
    DNAME={k:v[0] for k,v in names(sec).items()}
    for d,_,items in T_[sec]:
        ds=[x for x in L if x[1]==d]
        if not ds: miss.append(f'{sec} {DNAME[d]} なし');continue
        f=ds[0];y0=round(max(0,f[5]-.03),4);marks.append([f[0],y0,d,0]);nav.append([f[0],y0,d,0,DNAME[d]])
        if not items: btn.append([f[0],round(f[3],4),round(f[4],4),d,0,DNAME[d]])
        for c,lb,_,_ in items:
            x=pg(d,c) or pg(d,c//10*10) or next((x for x in ds if any(k//10==c//10 for k in x[2])),None)
            if not x:
                x=next((x for x in ds if x[2]==[0]),None)
                if not x: miss.append(f'{sec} {DNAME[d]} {lb}');x=f
            m=round(max(0,x[5]-.006),4);marks.append([x[0],m,d,c]);nav.append([x[0],m,d,c,lb])
            k=(x[0],x[4],x[3])
            if k not in seen: seen.add(k);btn.append([x[0],round(x[3],4),round(x[4],4),d,c,lb])
    n=max(x[0] for x in L);pages=[]
    for p in range(1,n+1):
        a=[m for m in marks if m[0]==p];pages.append(a[0][2] if a else (pages[-1] if pages else T_[sec][0][0]))
    if WORK:      # 解説と問題ページの番号が、ぴったり同じか
        a={(d,c) for d,_,I in T_[sec] for c in ([i[0] for i in I] or [0])};b={(x[1],c) for x in L for c in (x[2] or [0])}
        miss+=[f'{sec} 番号がちがう {DNAME.get(d,d)} {c}（{"解説" if (d,c) in a else "問題ページ"}にない）' for d,c in sorted(a^b)]
    return {"keep":True,"pages":pages,"marks":marks,"nav":nav,"btn":btn},miss
if __name__=='__main__':
    secs=[s for s in SECS if not rest or str(s[0]) in rest];tot=0;bad=[]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking','--disable-component-update','--disable-sync'])
        g=b.new_page(viewport={'width':794,'height':1122});g.emulate_media(media='print')
        def pdf(ss,title,path,per):
            tmp=f'/tmp/smart_out_{os.getpid()}.html';open(tmp,'w').write(HD.replace('%s',title,1)+('' if per else '<style>.q>.pb .mk .no{margin-right:8px!important}</style>')+(fk.HT if FURI else str)(FIXH(''.join(map(src,ss)))));g.goto('file://'+tmp);g.evaluate('document.fonts.ready')
            if FURI: NB=g.evaluate(fk.SVGJS);print('図のふりがな',NB[0],'重なり',len(NB[1]),*NB[1],sep=' | ')
            r=g.evaluate(JS,[per]+([*getattr(getattr(__import__('marks'),'W',None),'EZZ',(1,734) if EIGO else (1.2,612)),f'{BOOK}{GRADE} もっとやさしい解説'] if EZM else [*getattr(getattr(__import__('marks'),'W',None),'KSZ',(1.13,649)),'']));g.pdf(path=path,prefer_css_page_size=True,print_background=True,tagged=False);return r
        for s in secs:
            n=str(s[0]);f=f'{out}/{PRE}-{n}-'+(YS if EZM else KS)
            if SET=='2': f=f[:-3]+__import__('marks').rev2(n)
            pos,w=pdf([s],f'{BOOK}{GRADE} '+('' if WORK else 'Section ')+f'{n} '+('もっとやさしい解説' if EZM else 'くわしい解説'),f+'.pdf',True);L=pos[n];fill=L.pop()
            j,miss=jmarks(n,L);json.dump(j,open(f+'.daimon.json','w'),ensure_ascii=False,separators=(',',':'))
            tot+=len(fill)-1;print(n,fill[1:]);bad+=w+miss
        print('計',tot,'ページ');print('\n'.join(bad) or '注意なし')
        if allp: pdf(secs,f'{BOOK}{GRADE}数学 {ALLT} '+('もっとやさしい解説' if EZM else 'くわしい解説'),allp,False)
        b.close()
