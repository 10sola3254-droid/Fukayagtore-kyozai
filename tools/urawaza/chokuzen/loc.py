import pymupdf,json,re
S=json.load(open('short.json'));inv={v:k for k,v in S.items()}
def heads(f):
    d=pymupdf.open(f);H=[]
    for i,p in enumerate(d):
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                t=''.join(s['text'] for s in l['spans']).strip();z=max((s['size'] for s in l['spans']),default=0)
                m=re.match(r'^(?:大問\s*(\d))?\s*(?:[（(]\s*(\d+)\s*[)）]|問\s*(\d))',t) or re.match(r'^大問\s*(\d)',t)
                if m and z>=10: H.append((i+1,round(l['bbox'][1]),round(l['bbox'][0]),round(z,1),t[:26]))
    return H,len(d)
if __name__=='__main__':
    import sys
    for v in sys.argv[1:]:
        for s in('kaisetsu_mihon','yasashii'):
            H,n=heads(f'app/chokuzen/{inv[v]}_{s}.pdf');print('##',v,s,n);print(' '.join(f'{a}@{y},{x}/{z}:{t}|' for a,y,x,z,t in H)[:1800])
