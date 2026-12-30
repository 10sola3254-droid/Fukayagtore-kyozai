
import sys;sys.path.insert(0,'.')
from tm import *
A=json.load(open('text_nav.json')); SOC1=[(1,4),(2,5),(3,5),(4,5),(5,6),(6,4)]
def job(e):
    n,k,g,b=e; S=struct(A[b][1])
    if not S: S=[(d,[(i,'問%d'%i,'q') for i in range(1,c+1)]) for d,c in SOC1]
    F=[]
    for d,it in S:
        F.append((d,0,'','h%d'%d))
        for s,l,st in it: F.append((d,s,l,st+str(s)))
    pc=fitz.open('all/%s_mondai.pdf'%b).page_count; C=[]
    ks={f[3] for f in F}
    for i in range(2,pc-1): C+=cands(b,i,ks)
    C.sort(key=lambda c:(c[0],c[1],c[4]))
    G=[]
    for c in C:
        if G and G[-1][0][0]==c[0] and c[1]-G[-1][0][1]<.009: G[-1].append(c)
        else: G.append([c])
    def sc(c,gr): return max(.05,c[3]**2-1.5*max(0,max(q[3] for q in gr)-c[3]))
    m=len(F);N_=len(G); dp=np.zeros((N_+1,m+1))
    def best(i,j):
        o=[c for c in G[i] if c[2]==F[j][3]]; return max(o,key=lambda c:c[3]) if o else None
    for i in range(N_-1,-1,-1):
        for j in range(m-1,-1,-1):
            v=max(dp[i+1,j],dp[i,j+1]); c=best(i,j)
            if c: v=max(v,dp[i+1,j+1]+sc(c,G[i]))
            dp[i,j]=v
    res={};i=j=0
    while i<N_ and j<m:
        c=best(i,j)
        if c and abs(dp[i,j]-(dp[i+1,j+1]+sc(c,G[i])))<1e-9: res[j]=c;i+=1;j+=1
        elif dp[i,j]==dp[i+1,j]: i+=1
        else: j+=1
    return b,n,k,g,[(f[0],f[1],f[2],res.get(j)) for j,f in enumerate(F)]
if __name__=='__main__':
    with cf.ProcessPoolExecutor(2) as ex: R=list(ex.map(job,[e for e in E if e[1]!='kokugo']))
    json.dump(R,open('dp.json','w'))
    for b,n,k,g,r in R: print(n,k,g,'なし',['%d%s'%(d,l or '始') for d,s,l,c in r if not c],'低い',[('%d%s'%(d,l or '始'),c[0],c[1],round(c[3],2)) for d,s,l,c in r if c and c[3]<.78])
