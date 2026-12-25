import json,re,glob,os,shutil,subprocess
P='/home/claude/fukayagtore-kyozai/';M=P+'public/materials.json'
NM={'hiku':'なくなった分は、ひくだけ（気体の質量・水の量・体積）','hanbun':'2つで支えたら半分（ばね・動滑車）','tanni1':'「1つ分」にそろえる（速さ・仕事率・抵抗）','gyaku':'反比例は、ひっくり返してかける（てこ・音の高さ）','kimari':'覚えておくと計算がいらない（凸レンズ・北極星）','tani':'単位の近道（プレート・密度・気圧）','wariai':'割合は「1 とのちがい」（密度・面積）','hi':'比をそのまま使う（銅と酸素・地震）','netsu':'熱量は「水の温度」に直す','graph':'グラフは2点だけ計算する（ばね・地震）','kakudo':'30°・60° の力は 1 : 2 : √3','gaisan':'ざっくり計算（月の満ち欠け）'}
RO='hiku hanbun tanni1 gyaku kimari tani wariai graph gaisan hi netsu kakudo'.split()
def yrs(k):
    o={}
    for f in glob.glob(f'ins/{k}|*'):
        _,y,n,t=os.path.basename(f)[:-4].split('|');o.setdefault(t,{}).setdefault(y[:6],[]).append(n)
    return {t:[[y,sorted(v[y],key=lambda s:(s,))] for y in sorted(v,reverse=True)] for t,v in o.items()}
if __name__=='__main__':
    Y=yrs('rika');L=open(M,encoding='utf8').read().split('\n');i=max(j for j,x in enumerate(L) if '"公立入試対策"' in x and '"数学の裏技"' in x)
    for j,x in enumerate(L):
        if '"公立入試対策"' in x and '"数学の裏技"' in x: L[j]=x.replace('"フォルダ": "数学の裏技"','"フォルダ": "裏技集"').replace('"単元": "過去問で使える裏技"','"単元": "過去問で使える裏技", "見出し": "数学の裏技"')
    if not L[i].rstrip().endswith(','): L[i]+=','
    new=[]
    for t in RO:
        if t not in Y: continue
        shutil.copy(f'u_kakomon-urawaza-rika-{t}.pdf',P+f'public/materials/kakomon-urawaza-rika-{t}.pdf');n=sum(len(q) for _,q in Y[t])
        new.append('  '+json.dumps({"教科":"公立入試対策","フォルダ":"裏技集","単元":"過去問で使える裏技","見出し":"理科の裏技","細かい単元":f"{NM[t]}（過去問{n}問）","出題":Y[t],"URL":f"materials/kakomon-urawaza-rika-{t}.pdf"},ensure_ascii=False)+',')
    L[i+1:i+1]=new;open(M,'w',encoding='utf8').write('\n'.join(L));json.load(open(M));print('\n'.join(new))
    a=P+'public/app.js';s=open(a,encoding='utf8').read()
    def r(x,y):
        global s
        assert s.count(x)==1,(s.count(x),x);s=s.replace(x,y)
    r('order: i, from: Array','order: i, head: String(row["見出し"] || ""), from: Array')
    r('OLD_FOLDER_NAMES[norm("解き直しプリント")] = "類題プリント（大問別）";','OLD_FOLDER_NAMES[norm("解き直しプリント")] = "類題プリント（大問別）";\n  OLD_FOLDER_NAMES[norm("数学の裏技")] = "裏技集";   // 公立入試対策：理科の裏技も入れて名前を変えた（2026-12-25）')
    r('    // 「数学の裏技」は、年度と教科の表よりも','    // 「裏技集」（公立：数学＋理科）・「数学の裏技」（私立）は、年度と教科の表よりも')
    r('isNyushi && /の裏技$/.test','isNyushi && /(の裏技|^裏技集)$/.test')
    r('をえらぼう</p><ul class="list">\';\n    r.unit.topics.forEach(function (t, i) {','をえらぼう</p><ul class="list">\', head = "";\n    r.unit.topics.forEach(function (t, i) {\n      // materials.json の「見出し」が変わる所で、見出しをはさむ（裏技集：数学の裏技／理科の裏技。2026-12-25）\n      if (t.head && t.head !== head) { html += "</ul>" + \'<h2 class="topic-head">\' + esc(t.head) + \'</h2><ul class="list">\'; head = t.head; }')
    open(a,'w',encoding='utf8').write(s)
    c=P+'public/style.css';s=open(c,encoding='utf8').read();s=s.replace('.from-years {','.topic-head { margin: 22px 0 10px; font-size: 20px; line-height: 1.4; }\n.list:empty { display: none; }\n.from-years {',1);open(c,'w',encoding='utf8').write(s)
    f=P+'tools/nav_fix.json';s=open(f,encoding='utf8').read()
    for o,n in(('nyushi-2026-rika-kaisetsu-r9','nyushi-2026-rika-kaisetsu-r10'),('nyushi-2025-rika-kaisetsu-r7','nyushi-2025-rika-kaisetsu-r8'),('seichi-2026-1-sugaku-r5-kaisetsu-r4','seichi-2026-1-sugaku-r5-kaisetsu-r5')):
        nv=json.dumps(json.load(open(P+f'public/materials/{n}.daimon.json'))['nav'],ensure_ascii=False,separators=(',',':'))
        s,k=re.subn(r'"'+o+r'\.pdf": \{"all":.*?\](\})',lambda m:'"'+n+'.pdf": {"all":'+nv+'}',s);assert k==1
    json.loads(s);open(f,'w',encoding='utf8').write(s)
