import json,re,sys,shutil,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'/home/claude/cz/pg'); import nav
Y='/home/claude/cz/r2/slim/1_soc_yasashii.pdf'
R='/home/claude/fukayagtore-kyozai/tools/chokuzen_page/'
v=nav.yasa(Y); print(len([x for x in v if x[3]]),v)
a=open('page0.js').read();k=a.index('{"',a.index('const NAV='));N,e=json.JSONDecoder().raw_decode(a[k:])
src=a[:k]+'/*NAV*/{}'+a[k+e:]; print('repo src same:',open(R+'page.src.js').read()==src)
N['1/soc_yasashii.pdf']=v
open('pub/chokuzen/page.js','w').write(a[:k]+json.dumps(N,ensure_ascii=False,separators=(',',':'))+a[k+e:]); json.dump(N,open('NAV.json','w'),ensure_ascii=False); open('page.src.js','w').write(src)
P=dict(
 eng_g=[('eg1','大問1 リスニング'),('eg2','大問2 メール（適語選択・英作文）'),('eg3','大問3 スピーチの読み取り（緑茶）'),('eg4','大問4 会話文・チラシ・スピーチ（図書館のボランティア）'),('eg5','大問5 メールの読解・英作文')],
 eng_s=[('eg1','大問1 リスニング'),('es2','大問2 会話文・グラフ（英語の勉強のしかた）'),('es3','大問3 スピーチの読み取り（アフリカの村の先生）'),('es4','大問4 自由英作文')],
 math_g=[('mg1','基本問題編 大問1 小問集合 (1)〜(8)'),('mg2','基本問題編 大問1 小問集合 (9)〜(16)'),('mg3','標準問題編 大問2 平面図形・証明'),('mg4','標準問題編 大問3 1次関数の利用'),('mg5','標準問題編 大問4 データの活用')],
 math_s=[('ms1','基本問題編 大問1 小問集合 (1)〜(5)'),('ms2','基本問題編 大問1 小問集合 (6)〜(10)'),('ms3','標準問題編 大問2 平面図形・証明'),('ms4','標準問題編 大問3 1次関数の利用'),('ms5','標準問題編 大問4 データの活用'),('ms6','標準問題編 大問5 空間図形')],
 sci=[('sc1','大問1 小問集合'),('sc2','大問2 太陽の動きと地球'),('sc3','大問3 植物の分類'),('sc4','大問4 酸素と結びつく化学変化'),('sc5','大問5 電流と磁界')],
 soc=[('so1','大問1 世界地理'),('so2','大問2 日本地理'),('so3','大問3 歴史（古代〜近世）'),('so4','大問4 歴史（近代〜現代）'),('so5','大問5 公民'),('so6','大問6 地理・歴史・公民の総合')],
 jpn=[('jp1','大問1 小説（兄のトランペット）'),('jp2','大問2 漢字・文法・話し合い'),('jp3','大問3 論説文（道に迷うこと）'),('jp4','大問4 古文（十訓抄）')])
A=dict(eng_g="['読み方マップ（長文）','chokuzen/2/eng_gakuryoku_yomikata.pdf']",eng_s="['読み方マップ（長文）','chokuzen/2/eng_sentaku_yomikata.pdf']",math_g="['やさしい解説','chokuzen/2/math_gakuryoku_yasashii.pdf']",math_s="['やさしい解説','chokuzen/2/math_sentaku_yasashii.pdf']",sci="['やさしい解説','chokuzen/2/sci_yasashii.pdf']",soc="['やさしい解説','chokuzen/2/soc_yasashii.pdf']",jpn="['読み方マップ（長文）','chokuzen/2/jpn_yomikata.pdf']")
fn=lambda k:'chokuzen/2/rui_%s.pdf'%k
s=open('idx0.html').read()
for g,L in P.items():
    assert s.count(A[g])==1,g; s=s.replace(A[g],A[g]+''.join(",['プリント：%s','%s']"%(t,fn(k)) for k,t in L))
    for k,_ in L: shutil.copy('w/op/%s.pdf'%k,'pub/'+fn(k))
o='["解説", "chokuzen/1/soc_kaisetsu_mihon.pdf"]'; assert s.count(o)==1; s=s.replace(o,o+', ["やさしい解説", "chokuzen/1/soc_yasashii.pdf"]')
s,n=re.subn(r'chokuzen/page\.js(\?v=[\w.-]*)?',lambda m:'chokuzen/page.js'+('?v=20261230b' if m.group(1) else ''),s); print('page.js refs',n,re.findall(r'.{30}chokuzen/page\.js.{20}',s))
open('pub/index.html','w').write(s)
import glob,os
for f in glob.glob('slim/*.pdf'): n,b=os.path.basename(f).split('_',1); shutil.copy(f,'pub/chokuzen/%s/%s'%(n,b))
F={x['path']:x.get('size',0) for x in json.load(open('files.json'))}; t0=sum(F.values())
U=[os.path.relpath(f,'pub') for f in glob.glob('pub/**/*',recursive=True) if os.path.isfile(f)]
for u in U: F[u]=os.path.getsize('pub/'+u)
print(len(U),'files',t0/2**20,'→',sum(F.values())/2**20,len(F)); json.dump(sorted(U),open('up.json','w'))
