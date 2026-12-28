"""裏技の一覧（materials.json）を、学校ごとに「かんたんな順」で作り直す（数学の裏技の行だけ）。"""
import json,re,os,shutil,glob,subprocess
from reg_g import yrs
P='/home/claude/fukayagtore-kyozai/';M=P+'public/materials.json'
ORDER='yuurika guusuu jigu kaikei kari touben seisu ensui hyoumen kaiten himo hachimen seihoukei chokusen heikou mannaka seisankaku kaku taiseki houbutsu tasuki tenbin'.split()
NAME={'yuurika':'分母の √ は「わり算して √ をつける」','guusuu':'2次方程式：xの前が偶数なら「半分の公式」','jigu':'ジグザグの角・ブーメランの角は、たすだけ','kaikei':'2次方程式の解は「たす・かける」','kari':'平均値は、まん中を 0 にして計算','touben':'円の等分・弧の比は「1こ分の円周角」','hyoumen':'表面積は「円周 ×（半径 ＋ 高さ）」','kaiten':'三角形の回転体は「軸の長さ」だけ見る','himo':'まわりのひもは「円1周 ＋ 直線」','hachimen':'立方体の中の正八面体は6分の1','mannaka':'回転体は「面積 × まん中が動いた長さ」'}
FO={'koritsu':('公立入試対策','裏技集'),'seichi':('私立入試対策','正智深谷高校/数学の裏技'),'nousan':('私立入試対策','東京農業大学第三高校/数学の裏技'),'tokyoseitoku':('私立入試対策','東京成徳深谷高校/数学の裏技'),'honjo':('私立入試対策','本庄東高校/数学の裏技')}
def from_(k,t):  # 出題の年度・回・大問
    o={}
    for f in glob.glob(f'ins/{k}|*|{t}.pdf'):
        _,y,n,_t=os.path.basename(f)[:-4].split('|');a,b=y[:6],y[6:].strip();m=re.search(r'（学校選択は(.+?)）',n)
        if k in('koritsu','kako'):
            b={'学力検査':'学力','学校選択':'選択','学力検査・学校選択':'学力・選択'}[b];lab=f'{b} {n}' if not m else f'学力 {n.split("（")[0]}・選択 大問1{m[1]}'
        else: lab=(b+' ' if b else '')+n
        o.setdefault(a,[]).append(lab)
    return [[y,sorted(o[y])] for y in sorted(o,reverse=True)]
if __name__=='__main__':
    L=open(M,encoding='utf8').read().split('\n');R=[];
    base=NAME.copy()
    for k,(sub,fo) in FO.items():
        old={};idx=[]
        for i,x in enumerate(L):
            if f'"教科": "{sub}"' in x and f'"フォルダ": "{fo}"' in x and '理科の裏技' not in x:
                r=json.loads(x.strip().rstrip(','));t=os.path.basename(r['URL'])[len(f'kakomon-urawaza-{k}'):-4].strip('-');t=re.sub(r'-?r\d+$','',t) or 'tasuki';old[t]=r;idx.append(i)
                NAME.setdefault(t,re.sub(r'（過去問\d+問）','',r['細かい単元']))
        out=[]
        for t in ORDER:
            f=f'u_kakomon-urawaza-{k}-{t}.pdf';fr=from_(k,t)
            if t in old and not(t in base): r=old[t]
            elif os.path.exists(f) and fr:
                n=sum(len(q) for _,q in fr);u=f'materials/kakomon-urawaza-{k}-{t}.pdf';shutil.copy(f,P+'public/'+u)
                r={'教科':sub,'フォルダ':fo,'単元':'過去問で使える裏技'}
                if k=='koritsu': r['見出し']='数学の裏技'
                r.update({'細かい単元':f'{NAME[t]}（過去問{n}問）','出題':fr,'URL':u});R.append(u)
            else: continue
            out.append('  '+json.dumps(r,ensure_ascii=False)+',')
        assert set(old)<={t for t in ORDER},(k,set(old)-set(ORDER))
        if idx: at=idx[0];L=[x for i,x in enumerate(L) if i not in idx]
        else: at=min(i for i,x in enumerate(L) if '"本庄東高校/' in x)
        L[at:at]=out;print(k,len(old),'→',len(out))
    s='\n'.join(L);json.loads(s);open(M,'w',encoding='utf8').write(s);json.dump(R,open('reg2_new.json','w'))
