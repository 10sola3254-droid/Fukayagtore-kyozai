import pymupdf as fitz,sys,json,re,glob,os
def spans(p):
    out=[]
    for b in p.get_text("dict")["blocks"]:
        for l in b.get("lines",[]):
            for s in l["spans"]:
                t=s["text"].strip()
                if t: out.append(dict(x=s["bbox"][0],y=s["bbox"][1],sz=round(s["size"],1),c=s["color"],f=s["font"],t=t))
    return out
def join_en(a,b):
    return (a+" "+b).strip()
def join_ja(a,b): return a+b
def parse(path):
    d=fitz.open(path)
    U=dict(file=os.path.basename(path),head=[],patterns=[],parts=[],rengo=[],extra=[])
    part=None; sen=None; ann=None; pat=None; mode="head"; kihon=None
    def newpart(t):
        nonlocal part,sen,ann
        part=dict(title=t,sub="",kihon=[],sens=[]); U["parts"].append(part); sen=None; ann=None
    for pi,p in enumerate(d):
        sp=spans(p)
        if any("連語・熟語まとめ" in s["t"] for s in sp) or mode=="tbl":
            mode="tbl"
            try:
                for tb in p.find_tables().tables:
                    for row in tb.extract():
                        row=[(c or "").replace("\n"," ").strip() for c in row]
                        if row and row[0] not in ("英語",""): U["rengo"].append(row)
            except Exception as e: U["extra"].append("tblerr "+str(e))
            U["extra"].append([pi+1]+[s["t"] for s in sp if s["sz"]>=9 ][:6])
            continue
        for s in sp:
            t,sz,c=s["t"],s["sz"],s["c"]
            if sz==6.0: continue
            if sz==9.5 and c==0xffffff:
                newpart(t); mode="body"; kihon=None; continue
            if mode=="head":
                if sz==9.2 and c==0x1f4e8c:
                    pat=dict(title=t,desc="",chunks=[],note=""); U["patterns"].append(pat); continue
                if pat is None: U["head"].append(t); continue
                if sz==8.0 and c==0x444444: pat["desc"]+=t
                elif sz==8.5 and "Inter" in s["f"]: pat["chunks"].append([t,""])
                elif sz==6.8 and c==0x555555 and pat["chunks"]: pat["chunks"][-1][1]+=t
                elif c==0xc55a11: pat["note"]+=t
                elif t=="→": pass
                else: pat.setdefault("x",[]).append(t)
                continue
            if part is None: continue
            if sz==8.5 and c==0xffffff: part["sub"]+=t; continue
            if t=="基本文" and c==0xd6336c:
                kihon=dict(en="",ja=""); part["kihon"].append(kihon); sen=None; ann=None; continue
            if kihon is not None and sen is None and ann is None:
                if sz==10.0: 
                    if kihon["ja"]: kihon=dict(en="",ja=""); part["kihon"].append(kihon)
                    kihon["en"]=join_en(kihon["en"],t); continue
                if sz==8.6: kihon["ja"]+=t; continue
                if t=="／": continue
            if sz==6.8 and c==0x777777:
                if sen is None or sen["en"]:
                    sen=dict(kana="",sp="",en="",ja="",ann=[]); part["sens"].append(sen)
                sen["kana"]=(sen["kana"]+"\n"+t).strip("\n"); ann=None; kihon=None; continue
            if sen is None:
                U["extra"].append((pi+1,sz,t)); continue
            if sz==8.0 and c==0xffffff and "Inter" in s["f"]: sen["sp"]=t; continue
            if sz==12.5: sen["en"]=join_en(sen["en"],t); continue
            if sz==8.6 and ann is None: sen["ja"]+=t; continue
            if sz==7.3 and c==0xffffff:
                ann=dict(k=t,t="",chunks=[],note=""); sen["ann"].append(ann); continue
            if ann is not None:
                if ann["k"]=="並べかえ":
                    if sz==8.5 and "Inter" in s["f"]: ann["chunks"].append([t,""])
                    elif sz==6.8 and ann["chunks"]: ann["chunks"][-1][1]+=t
                    elif t=="→": pass
                    else: ann["note"]+=t
                else:
                    ann["t"]=(ann["t"]+" "+t).strip() if re.match(r"[A-Za-z(]",t) or t in("A.",) or re.search(r"[A-Za-z.?!,]$",ann["t"]) else ann["t"]+t
                continue
            U["extra"].append((pi+1,sz,t))
    return U
if __name__=="__main__":
    os.makedirs("raw",exist_ok=True)
    for f in sorted(glob.glob("/home/claude/fukayagtore-kyozai/public/materials/english-honbun-*-sp.pdf")):
        if not re.search(r"-u\d+-sp\.pdf$", f): continue      # Part ごとに分けたもの（…-u5-1-sp.pdf）は読まない
        U=parse(f); k=os.path.basename(f)[len("english-honbun-"):-len("-sp.pdf")]
        json.dump(U,open(f"raw/{k}.json","w"),ensure_ascii=False,indent=1)
        na={}
        for p in U["parts"]:
            for s in p["sens"]:
                for a in s["ann"]: na[a["k"]]=na.get(a["k"],0)+1
        print(k,"parts",len(U["parts"]),"sens",sum(len(p["sens"]) for p in U["parts"]),"pat",len(U["patterns"]),"rengo",len(U["rengo"]),na,"extra",len(U["extra"]))
