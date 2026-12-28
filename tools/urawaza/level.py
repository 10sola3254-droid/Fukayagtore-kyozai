"""裏技を、やり方・覚え方のむずかしさで3つに分ける（2026-12-28 先生の指示）。materials.json の「むずかしさ」を書き、超簡単 → 普通 → 難しい の順にならべる。
超簡単＝1つ覚えれば、すぐ使える／普通＝公式や決まりを覚えて、数を入れる／難しい＝手順が多い・図や割合も使う
新しい裏技を作ったら LV に足して python3 level.py（reg2.py のあとにも必ず動かす）。講師アプリは index.html の ULV。"""
import json,re,os
LV={'超簡単':'yuurika jigu kaikei touben hyoumen ensui kaiten himo hachimen seisu rika-hiku rika-hanbun rika-hi rika-kimari rika-kakudo',
'普通':'guusuu kari seihoukei chokusen heikou seisankaku kaku mannaka rika-tanni1 rika-gyaku rika-tani rika-graph rika-gaisan rika-netsu',
'難しい':'houbutsu taiseki tasuki tenbin rika-wariai'}
OF={t:l for l,x in LV.items() for t in x.split()}
def key(url):
    b=re.sub(r'-r\d+$','',os.path.basename(url)[:-4]);b=b.replace('kakomon-urawaza-','')
    if b.startswith('rika-'): return b
    return b.split('-',1)[1] if '-' in b else 'tasuki'
if __name__=='__main__':
    M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../public/materials.json');L=open(M,encoding='utf8').read().split('\n');G={}
    for i,x in enumerate(L):
        if 'materials/kakomon-urawaza-' in x:
            r=json.loads(x.strip().rstrip(','));l=OF[key(r['URL'])];n={}
            for k,v in r.items():
                if k=='むずかしさ': continue
                if k=='細かい単元': n['むずかしさ']=l
                n[k]=v
            G.setdefault((r['フォルダ'],r.get('見出し')),[]).append((i,list(LV).index(l),n))
    for g,a in G.items():
        for (i,_,_),(_,_,n) in zip(a,sorted(a,key=lambda z:z[1])):
            L[i]='  '+json.dumps(n,ensure_ascii=False)+(',' if L[i].rstrip().endswith(',') else '')
        print(g,[sum(z[1]==k for z in a) for k in range(3)])
    s='\n'.join(L);json.loads(s);open(M,'w',encoding='utf8').write(s)
