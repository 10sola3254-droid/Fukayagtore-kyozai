"""解説・やさしい解説の画面の［⚡裏技］ボタン用（2026-12-28 先生の指示）：.daimon.json の nav の裏技の行（小問 900〜）に、裏技の名前とむずかしさ（1 超簡単・2 普通・3 難しい）を足す。
insert_all.py（insert.py）のあとに必ず動かす。 python3 tools/urawaza/ura_label.py"""
import json,glob,re,os,pymupdf
from level import OF,LV
T={'guusuu':'半分の解の公式','tenbin':'文章題のてんびん','chokusen':'直線の式を x座標だけで出す','tasuki':'座標の三角形の面積','kaku':'角が同じ三角形の面積','seisu':'整数の直角三角形','touben':'円の等分','mannaka':'回転体は まん中','kaiten':'三角形の回転体','houbutsu':'放物線の三角形の面積','kaikei':'解は たす・かける','kari':'平均は まん中を 0','heikou':'平行なら x座標の和が同じ','taiseki':'すい体を切った体積','hyoumen':'表面積は 1回でかける','yuurika':'分母のルートはわり算','seisankaku':'正三角形の面積','seihoukei':'直角三角形の中の正方形','ensui':'円すいの側面積・中心角','hachimen':'正八面体は 6分の1','jigu':'ジグザグの角','himo':'まわりのひも',
'rika-hanbun':'2つで支えたら半分','rika-hi':'比をそのまま使う','rika-tani':'単位の近道','rika-hiku':'なくなった分は、ひくだけ','rika-wariai':'割合は「1 とのちがい」','rika-tanni1':'「1つ分」にそろえる','rika-gyaku':'反比例は逆数をかける','rika-gaisan':'ざっくり計算','rika-kimari':'覚えておくきまり','rika-netsu':'熱量は「水の温度」に直す','rika-graph':'グラフは2点だけ','rika-kakudo':'1 : 2 : √3'}
z=lambda s:re.sub(r'\s+','',s)
B={z(v):k for k,v in T.items()}
def of(pg):
    m=re.search(r'この問題の裏技(.+?)20\d\d年度',pg.get_text(),re.S);k=B[z(m[1])];return [T[k],list(LV).index(OF[k])+1]
if __name__=='__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../public/materials'));n=c=0
    for f in sorted(glob.glob('*.daimon.json')):
        s=open(f,encoding='utf8').read();j=json.loads(s);a=[m for m in j.get('nav') or [] if m[3]>=900]
        if not a: continue
        D=pymupdf.open(f.replace('.daimon.json','.pdf'));n+=1
        for m in a: m[5:]=of(D[m[0]-1]);c+=1
        open(f,'w',encoding='utf8').write(json.dumps(j,ensure_ascii=False,separators=(',',':')))
    print(n,'冊',c,'ページ')
