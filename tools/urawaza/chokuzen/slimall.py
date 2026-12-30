import glob,os,sys,pymupdf,numpy as np
sys.path.insert(0,'cz');import slimura
from concurrent.futures import ProcessPoolExecutor
def one(f):
    o='cz/app/'+f[8:];t=f+'.tmp'
    try: slimura.go(f,t,img=0)
    except Exception as e: return f,'ERR',str(e)[:80]
    a,b,s0=os.path.getsize(f),os.path.getsize(t),os.path.getsize(o)
    A,B=pymupdf.open(o),pymupdf.open(t);assert len(A)==len(B)
    d=max(float(np.abs(np.frombuffer(p.get_pixmap(dpi=100).samples,np.uint8).astype(int)-np.frombuffer(q.get_pixmap(dpi=100).samples,np.uint8)).mean()) for p,q in zip(A,B))
    tx=all(p.get_text()==q.get_text() for p,q in zip(A,B));lk=sum(len(p.get_links()) for p in A)==sum(len(p.get_links()) for p in B)
    return f[14:],s0,a,b,round(d,2),tx,lk
if __name__=='__main__':
    F=sorted(glob.glob('cz/slim/chokuzen/*/*.pdf'));T=0
    with ProcessPoolExecutor() as ex:
        for r in ex.map(one,F):
            print(*r)
            if r[1]!='ERR': T+=r[1]-min(r[2],r[3])
    print('へった',T/2**20)
