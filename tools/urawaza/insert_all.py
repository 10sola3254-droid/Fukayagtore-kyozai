"""裏技を足したとき：裏技の入っていない元のPDF（git の 429e3a3）に、ins/ の全部の裏技をはさみ直して、今の名前の次の -rN で保存する。
BASE.json＝今のPDF名 → [元のcommit, 元のPDF名]（はじめて裏技を入れるPDFは今の版が元）。"""
import json,re,os,subprocess,insplan as I,insert as X
P=I.P;R='/home/claude/fukayagtore-kyozai';M=P+'materials.json'
g=lambda c,f:subprocess.run(['git','-C',R,'show',f'{c}:public/{f}'],capture_output=True,check=True).stdout
B=json.load(open('BASE.json')) if os.path.exists('BASE.json') else None
if B is None:
    o,d=json.load(open('insert_done.json'));B={n:['429e3a3',a] for a,n in zip([x for x in o if x.endswith('.pdf')],d)}
head=subprocess.run(['git','-C',R,'rev-parse','--short','HEAD'],capture_output=True,text=True).stdout.strip()
s=open(M,encoding='utf8').read();U=sorted(set(re.findall(r'"URL": "(materials/[^"]*(?:sugaku|rika)[^"]*(?:kaisetsu|teinei)[^"]*\.pdf)"',s)));NB={};done=[]
only=set(x for x in os.environ.get('NEWK','').split() if x)   # 作り直す試験（空なら全部）
for e,qs in sorted(I.EX.items()):
    if e.startswith('K') and int(e[1:5])<2024: continue
    for u in U:
        if 'ruidai' in u or not re.match('materials/'+e.replace('K','nyushi-')+r'-(?!sentaku)',u): continue
        if only and e not in only: 
            if u in B: NB[u]=B[u]
            continue
        c,a=B.get(u,[head,u]);open('/tmp/_s.pdf','wb').write(g(c,a));js=json.loads(g(c,a.replace('.pdf','.daimon.json')))
        n='materials/'+X.newname(os.path.basename(u)[:-4])+'.pdf';r=X.run('/tmp/_s.pdf',js,qs,P+n);s=s.replace(f'"{u}"',f'"{n}"');NB[n]=[c,a];done.append(n);print(os.path.basename(n),r,len(qs))
        os.remove(P+u);os.remove(P+u.replace('.pdf','.daimon.json'))
open(M,'w',encoding='utf8').write(s);json.dump(NB,open('BASE.json','w'),indent=0);json.dump(done,open('insert_done2.json','w'))
