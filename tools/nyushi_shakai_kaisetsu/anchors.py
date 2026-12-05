import fitz,sys,re
d=fitz.open(sys.argv[1])
for pi,p in enumerate(d):
    out=[]
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            t=''.join(s['text'] for s in l['spans']).strip()
            x0,y0,x1,y1=l['bbox']
            if re.match(r'^(問\s*[0-9０-９１-９]|[1-6]$|地図|資料|グラフ|表|まとめ|カード|図|ア\s|会話|レポート)',t) and x0<120:
                out.append(f"{t[:14]}@{y0:.0f}")
    print(f"P{pi+1}: "+' | '.join(out))
