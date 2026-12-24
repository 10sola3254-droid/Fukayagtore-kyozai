from lib import *
import math
S1,S2,BU='STEP1','STEP2','Brush Up'
PG='A .75,1.5;B 0,0;C 2.4,0;D 3.15,1.5';PGO=PG+';O 1.575,.75'
def row5(n=None):
    L=[('① 2組の対辺が<br>それぞれ<b class="r">平行</b>',dict(hl={'AB':'p','DC':'p','AD':'g','BC':'g'},par=['AB','DC','AD','BC'])),('② 2組の対辺が<br>それぞれ<b class="r">等しい</b>',dict(tick={'AB':1,'DC':1,'AD':2,'BC':2})),('③ 2組の対角が<br>それぞれ<b class="r">等しい</b>',dict(ang={'BAD':'1o','BCD':'1o','ABC':'2b','ADC':'2b'})),('④ 対角線がそれぞれ<br>の<b class="r">中点</b>で交わる',dict(segs=['AC','BD'],tick={'AO':1,'OC':1,'BO':2,'OD':2})),('⑤ 1組の対辺が平行<br>で長さが<b class="r">等しい</b>',dict(tick={'AD':2,'BC':2},par=['AD','BC'],hl={'AD':'r','BC':'r'}))]
    return '<div style="display:grid;grid-template-columns:repeat(5,1fr);width:100%;text-align:center;font-size:13px;line-height:1.35">'+''.join(f'<div>{fig(PGO,["ABCD"],w=112,nolab="ABCDO",**k)}<br>{t}</div>' for t,k in L)+'</div>'
JK=formula('平行四辺形になるための条件（どれか1つがいえればよい）','',row5())
def oq(no,text,ans,body,f2,f=''): return q(no,text,ans,step(1,'5つの条件とくらべる',body,f2),f=f)
KO='A 1,2;B 0,1;D 2,1;C 1,-.5'
TR='A .6,1.2;B 0,0;C 2.8,0;D 2.2,1.2'
sec(71,'平行四辺形になる条件','p.155',JK,brow(S1),lead('次の四角形ABCDは平行四辺形である。その理由を下のア〜オから選び、記号で答えなさい。<br>ア 2組の対辺がそれぞれ平行である。　イ 2組の対辺がそれぞれ等しい。　ウ 2組の対角がそれぞれ等しい。<br>エ 対角線がそれぞれの中点で交わる。　オ 1組の対辺が平行でその長さが等しい。'),
 three(*[f'<div class="st" data-d="1" data-pc="{a[1]}0" data-n="{a}"><div class="sh"><i>{a}</i>答え <b class="r">{b}</b></div><div class="sb">{c}<div class="nt">{T(d)}</div></div></div>' for a,b,c,d in (
  ('(1)','イ',fig(PG,['ABCD'],tick={'AB':1,'DC':1,'AD':2,'BC':2},len_={'AD':'3cm','BC':'3cm','AB':'2cm','CD':'2cm'},w=150),'AB＝DC＝2cm、AD＝BC＝3cm\n向かい合う[[辺]]が2組とも等しい'),
  ('(2)','ウ',fig(PG,['ABCD'],call={'BAD':'120°','ABC':'60°','ADC':'60°','BCD':'r:①120°'},w=160),'① ∠C＝360°−120°−60°−60°＝120°\n向かい合う[[角]]が2組とも等しい'),
  ('(3)','エ',fig(PGO,['ABCD'],['AC','BD'],tick={'AO':1,'OC':1,'BO':2,'OD':2},len_={'AO':'=2','OC':'=2','BO':'=3','OD':'=3'},w=175),'OA＝OC＝2cm、OB＝OD＝3cm\n[[対角線]]が中点で交わる'))]),
 brow(S2),lead('次の四角形ABCDで、いつでも平行四辺形になるものには〇を、そうでないものには×を書きなさい。'),
 two(oq('(1)','AB＝AD＝4cm、BC＝CD＝6cm','×','等しいのは\n[[となり合う辺]]。\n対辺ではない。\n→ ならない例がある',fig(KO,['ABCD'],tick={'AB':1,'AD':1,'BC':2,'CD':2},len_={'AB':'4cm','AD':'4cm','BC':'6cm','CD':'6cm'},w=120,h=120)),
  oq('(2)','∠A＝∠C＝65°、∠B＝∠D＝115°','〇','A と C（対角）\nB と D（対角）\n2組の対角が等しい\n→ [[条件③]]',fig('A 0,1.4;B .65,0;C 3,0;D 2.35,1.4',['ABCD'],call={'BAD':'o:65°','BCD':'o:65°','ABC':'b:115°','ADC':'b:115°'},w=150))),
 two(oq('(3)','対角線の交点をOとすると、OA＝OC＝3cm、OB＝OD＝5cm','〇','対角線が\nそれぞれの中点で\n交わる\n→ [[条件④]]',fig(PGO,['ABCD'],['AC','BD'],tick={'AO':1,'OC':1,'BO':2,'OD':2},len_={'AO':'=3','OC':'=3','BO':'=5','OD':'=5'},w=175)),
  oq('(4)','AD∥BC、AB＝DC＝3cm','×','平行な辺と\n等しい辺が[[別]]。\n→ 台形になる\n　ことがある',fig(TR,['ABCD'],tick={'AB':1,'DC':1},par=['AD','BC'],len_={'AB':'3cm','CD':'3cm'},w=160))),
 brow(BU),lead('(1) 次の四角形ABCDは、平行四辺形であるといえるか。'),
 two(oq('(1)①','','いえる','∠DAC＝∠BCA＝40°\n錯角が等しい\n→ AD∥BC …①\nAD＝BC＝5cm …②\n①、②より[[条件⑤]]',fig('A .55,1.5;B 0,0;C 2.3,0;D 2.85,1.5',['ABCD'],['AC'],ang={'DAC':'1o','BCA':'1o'},hl={'AD':'r','BC':'r'},par=['AD','BC'],w=130,h=110),fig('A .55,1.5;B 0,0;C 2.3,0;D 2.85,1.5',['ABCD'],['AC'],len_={'AD':'5cm','BC':'5cm'},call={'DAC':'40°','BCA':'40°'},w=150,h=120)),
  oq('(1)②','','いえる','∠OAB＝∠OCD＝35°\n（錯角）→ AB∥DC\nOA＝OC＝4cm\n∠AOB＝∠COD(対頂角)\n→ △AOB≡△COD\n<<（1組の辺とその両端の角が\n　それぞれ等しいから）>>\n→ AB＝DC\nよって[[条件⑤]]',fig('A 0,1.4;B .9,0;C 3.3,0;D 2.4,1.4;O 1.65,.7',['ABCD'],['AC','BD'],fill={'AOB':'y','COD':'b'},tick={'OA':1,'OC':1},ang={'OAB':'1o','OCD':'1o'},hl={'AB':'r','DC':'r'},w=140,h=110),fig('A 0,1.4;B .9,0;C 3.3,0;D 2.4,1.4;O 1.65,.7',['ABCD'],['AC','BD'],len_={'AO':'=4cm','OC':'=4cm'},call={'OAB':'35°','OCD':'35°'},w=165,h=120))),
 q('(2)','四角形ABCDにおいて、次の①、②の場合、あと1つ条件を加えて四角形ABCDが平行四辺形になるようにしたい。どんな条件を加えればよいか。下のア〜カからすべて選び、記号で答えなさい。　① AB＝DC　② ∠A＝∠C\nア AB＝AD　イ AD＝BC　ウ AB∥DC　エ AD∥BC　オ ∠A＝∠B　カ ∠B＝∠D','① イ、ウ　② ウ、エ、カ',
  two(step(1,'① AB＝DC に加える',' [[イ]] AD＝BC → 2組の対辺が等しい（条件②）\n [[ウ]] AB∥DC → 1組の対辺が平行で等しい（条件⑤）','<div style="display:flex;gap:8px">'+fig(PG,['ABCD'],tick={'AB':1,'DC':1,'AD':'2b','BC':'2b'},w=125,h=85)+fig(PG,['ABCD'],tick={'AB':1,'DC':1},par=['AB','DC'],w=125,h=85)+'</div><div class="nt">× ア・エ・オ・カ は、平行四辺形にならない図がかける<br>（例：エ AD∥BC は台形になることがある）</div>'),
   step(2,'② ∠A＝∠C に加える',' [[カ]] ∠B＝∠D → 2組の対角が等しい（条件③）\n [[ウ]]・[[エ]] 平行だと、となり合う角の和が180°\n　→ ∠B も ∠D も 180°−∠A → ∠B＝∠D（条件③）','<div style="display:flex;gap:8px">'+fig(PG,['ABCD'],ang={'BAD':'1o','BCD':'1o','ABC':'2b','ADC':'2b'},w=125,h=85)+fig(PG,['ABCD'],ang={'BAD':'1o','BCD':'1o','ABC':'2b','ADC':'2b'},par=['AD','BC'],w=125,h=85)+'</div><div class="nt">× ア・イ・オ は、平行四辺形にならない図がかける</div>')),f=fig(PG,['ABCD'],w=125)))
# 72
P2='A .75,1.5;B 0,0;C 2,0;D 2.75,1.5;E 4,0'
P4='A .8,1.6;B 0,0;C 2.4,0;D 3.2,1.6;O 1.6,.8;E .8,.4;F 2.4,1.2'
def pj(no,text,base,mk,note,head,lines,end,ms,n1=1): 
    if MODE['ez']: return __import__('ez').pj(no,text,base,mk,note,head,lines,end,ms)
    b=dict(base);m=dict(base);m.update(mk);b['h']=92;m['h']=136
    nm=re.search('四角形([A-Z]{4})',head);nm=nm[1] if nm else 'ABCD'
    A,B=badges(lines,nm,nm);seen=set();bs=[]
    for x in A+B:
        k=(x[0],frozenset((x[1][0],x[1][-1])),x[1][1] if x[0]=='a' else '')
        if k not in seen and all(c in (pts(m['P']) if isinstance(m['P'],str) else m['P']) for c in x[1]): seen.add(k);bs.append(x)
    m['badge']=bs
    return q(no,text,'下の証明',two(step(1,'わかることを図に書きこむ','',fig(**m)+f'<div class="nt">{T(note)}</div>'),miss(ms),g='1.35fr 1fr'),step(2,'証明のテンプレに入れる',tmpl(head,'',lines,end)),f=fig(**b))
X4='A 0,1.3;B .9,0;C 3.4,0;D 2.5,1.3;O 1.7,.65'
PP='A .8,1.5;B 0,0;C 2.4,0;D 3.2,1.5'
sec(72,'平行四辺形になる条件の利用','p.157',JK,brow(S1),lead('次の四角形ABCDは平行四辺形である。その理由を答えなさい。'),
 two(oq('(1)','','2組の対角がそれぞれ等しい','① ∠D＝360°−130°\n　　−50°−130°＝50°\n∠A＝∠C＝130°\n∠B＝∠D＝50°',fig('A 1.2,1.2;B 0,0;C 2.6,0;D 3.8,1.2',['ABCD'],call={'BAD':'o:130°','BCD':'o:130°','ABC':'b:50°','ADC':'b:①50°'},w=150),fig('A 1.2,1.2;B 0,0;C 2.6,0;D 3.8,1.2',['ABCD'],call={'BAD':'130°','BCD':'130°','ABC':'50°'},w=150)),
  oq('(2)','AC＝10cm、BD＝6cm','対角線がそれぞれの中点で交わる','AO＝5＝{{10|2}} → OはACの中点\nBO＝3＝{{6|2}} → OはBDの中点',fig(X4,['ABCD'],['AC','BD'],len_={'AO':'r:=5cm','OC':'r:=5cm','BO':'b:=3cm','OD':'b:=3cm'},w=200),fig(X4,['ABCD'],['AC','BD'],len_={'AO':'=5cm','OB':'=3cm'},w=230))),
 brow(S2),
 pj('(1)','右の図で、2つの三角形ABCとCDAは合同である。このとき、四角形ABCDは平行四辺形であることを証明しなさい。',dict(P=PP,polys=['ABCD'],segs=['AC'],w=165),dict(fill={'ABC':'y','ACD':'b'},tick={'AB':1,'CD':1,'BC':2,'DA':2}),'対応：A↔C、B↔D、C↔A','四角形ABCD において、△ABC≡△CDA だから、',['AB＝CD|合同な図形の対応する辺','BC＝DA|合同な図形の対応する辺'],'①、②より、（[[2組の対辺がそれぞれ等しい]]から）\n四角形ABCDは平行四辺形である。','△ABC≡△CDA の[[文字の順]]を見て、等しい辺を読む。'),
 pj('(2)','右の図で、平行四辺形ABCDの辺BCの延長上に BC＝CE となる点Eをとる。このとき、四角形ACEDは平行四辺形であることを証明しなさい。',dict(P=P2,polys=['ABCD'],segs=['AC','CE','DE'],w=185),dict(fill={'ACED':'y'},tick={'AD':2,'BC':2,'CE':2},par=['AD','CE']),'ADとCEに注目（四角形ACEDの対辺）','四角形ACED において、',['*AD＝BC|平行四辺形の対辺','*BC＝CE|仮定','AD＝CE|','*AD∥BC で、Eは辺BCの延長上にあるから|','AD∥CE|'],'①、②より、（[[1組の対辺が平行でその長さが等しい]]から）\n四角形ACEDは平行四辺形である。','× 四角形ABCDの辺だけで考える\n→ 〇 証明するのは[[四角形ACED]]'),
 brow(BU),
 pj('(1)','右の図の四角形ABCDで、∠A＋∠B＝180°、∠A＋∠D＝180° のとき、四角形ABCDは平行四辺形であることを証明しなさい。',dict(P=PP,polys=['ABCD'],w=165),dict(ang={'BAD':'1o','BCD':'1o','ABC':'2b','ADC':'2b'}),'∠Bも∠Dも「180°−∠A」','四角形ABCD において、',['*∠B＝180°−∠A|仮定 ∠A＋∠B＝180°','*∠D＝180°−∠A|仮定 ∠A＋∠D＝180°','∠B＝∠D|','*∠C＝360°−(∠A＋∠B＋∠D)|四角形の内角の和は360°','*　　＝360°−(180°＋180°−∠A)|∠A＋∠B＝180°','*　　＝∠A|','∠A＝∠C|'],'①、②より、（[[2組の対角がそれぞれ等しい]]から）\n四角形ABCDは平行四辺形である。','角の和が出てきたら「[[対角が等しい]]」をねらう。'),
 pj('(2)','右の図のように、平行四辺形ABCDの対角線の交点をOとし、対角線BD上に OE＝OF となる点E、Fをとる。このとき、四角形AECFは平行四辺形であることを証明しなさい。',dict(P=P4,polys=['ABCD','AECF'],segs=['AC','BD'],w=170),dict(fill={'AECF':'y'},tick={'AO':1,'CO':1,'EO':2,'FO':2}),'四角形AECFの対角線は AC と EF','四角形AECF において、',['OA＝OC|平行四辺形ABCDの対角線は中点で交わる','OE＝OF|仮定'],'①、②より、（[[対角線がそれぞれの中点で交わる]]から）\n四角形AECFは平行四辺形である。','合同を使わなくても、[[対角線]]を見れば2行で証明できる。'))
# 73
RC='A 0,1.5;B 0,0;C 2.3,0;D 2.3,1.5';RCO=RC+';O 1.15,.75'
RH='A 1.3,1.7;B 0,.85;C 1.3,0;D 2.6,.85';RHO=RH+';O 1.3,.85'
SQ='A 0,1.8;B 0,0;C 1.8,0;D 1.8,1.8';SQO=SQ+';O .9,.9'
R4=lambda P:['DAB','ABC','BCD','CDA']
def t4(n=1): return {'AB':n,'BC':n,'CD':n,'DA':n}
TE=formula('長方形・ひし形・正方形（どれも平行四辺形の特別な形）','',
 '<div style="display:grid;grid-template-columns:repeat(3,1fr);width:100%;text-align:center;font-size:13.5px;line-height:1.4">'+''.join(f'<div>{f}<br>{t}</div>' for f,t in (
 (fig(RC,['ABCD'],['AC','BD'],rt=R4(0),w=125,h=95,nolab='ABCD'),'<b>長方形</b>：<b class="r">4つの角</b>が等しい<br>対角線の<b class="r">長さが等しい</b>'),
 (fig(RH,['ABCD'],['AC','BD'],tick=t4(),w=125,h=95,nolab='ABCD'),'<b>ひし形</b>：<b class="r">4つの辺</b>が等しい<br>対角線が<b class="r">垂直に交わる</b>'),
 (fig(SQ,['ABCD'],['AC','BD'],tick=t4(),rt=R4(0),w=95,h=95,nolab='ABCD'),'<b>正方形</b>：<b class="r">角も辺も</b>すべて等しい<br>対角線は<b class="r">長さが等しく垂直</b>')))+'</div>')
LN='A 1,1.6;D 2.6,1.6;B 1,.5;C 2.6,.5;a1 0,1.6;a2 3.3,1.6;b1 0,.5;b2 3.3,.5;c1 1,2.1;c2 1,0;d1 2.6,2.1;d2 2.6,0'
LNp=pts(LN);LNp={k.replace('a1','p').replace('a2','q').replace('b1','r').replace('b2','s').replace('c1','t').replace('c2','u').replace('d1','v').replace('d2','w'):v for k,v in LNp.items()}
lnb=dict(P=LNp,segs=['pq','rs','tu','vw'],nolab='pqrstuvw',txt=[(-.15,1.6,'a','k'),(-.15,.5,'b','k'),(1,2.3,'c','k'),(2.6,2.3,'d','k')],lab={'A':(-9,-9),'B':(-9,9),'C':(10,9),'D':(10,-9)},w=165)
def small(P,**k): return fig(P,['ABCD'],nolab='ABCD',**k)
FLOW='<svg width="520" height="205" style="font-size:13.5px">'+''.join(f'<g transform="translate({x},{y})">{g}</g>' for x,y,g in (
 (0,70,'<polygon points="22,0 92,0 70,44 0,44" fill="#F6F6F6" stroke="#222" stroke-width="1.5"/><text x="46" y="60" class="t" font-weight="bold">平行四辺形</text>'),
 (215,0,'<rect width="80" height="48" fill="#FFE9A0" stroke="#222" stroke-width="1.5"/><path d="M0,9 h9 v-9 M71,0 v9 h9 M0,39 h9 v9 M71,48 v-9 h9" fill="none" stroke="#C00000" stroke-width="1.3"/><text x="40" y="62" class="t" font-weight="bold">長方形</text>'),
 (210,118,'<polygon points="45,0 90,28 45,56 0,28" fill="#CBE3F7" stroke="#222" stroke-width="1.5"/><text x="45" y="70" class="t" font-weight="bold">ひし形</text>'),
 (425,68,'<rect width="52" height="52" fill="#D5EDD5" stroke="#222" stroke-width="1.5"/><text x="26" y="66" class="t" font-weight="bold">正方形</text>'),
 (0,0,''.join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#C00000" stroke-width="2.4" marker-end="url(#ah)"/>' for a,b,c,d in ((100,78,205,32),(100,108,203,142),(303,32,415,82),(307,142,415,108)))),
 (105,34,'<text class="t" fill="#C00000" font-weight="bold">① ア 角を90°に</text>'),(100,150,'<text class="t" fill="#C00000" font-weight="bold">② イ 辺を等しく</text>'),(428,34,'<text class="t" fill="#C00000" font-weight="bold">③ イ 辺を等しく</text>'),(425,158,'<text class="t" fill="#C00000" font-weight="bold">④ ア 角を90°に</text>')))+'<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#C00000"/></marker></defs></svg>'
sec(73,'いろいろな四角形','p.159',TE,brow(S1),
 q('(1)〜(3)','右の図の四角形ABCDで、次が成り立つとき、四角形ABCDはどんな四角形になるか。\n(1) ∠A＝∠B＝∠C＝90°　(2) AB＝BC＝CD＝DA　(3) (1)と(2)を両方みたす。','(1) 長方形　(2) ひし形　(3) 正方形',
  three(step(1,'(1) 角に注目','',fig(RC,['ABCD'],rt=R4(0),w=130,h=110)+'<div class="nt">∠D＝360°−90°×3＝90°<br>4つの角が等しい → <b class="r">長方形</b></div>'),
   step(2,'(2) 辺に注目','',fig(RH,['ABCD'],tick=t4(),w=140,h=110)+'<div class="nt">4つの辺が等しい<br>→ <b class="r">ひし形</b></div>'),
   step(3,'(3) 角と辺','',fig(SQ,['ABCD'],tick=t4(),rt=R4(0),w=110,h=110)+'<div class="nt">角も辺もすべて等しい<br>→ <b class="r">正方形</b></div>')),f=fig('A .6,1.7;B 0,0;C 3,0;D 2.3,1.5',['ABCD'],w=135,h=90)),
 brow(S2),
 pj('(1)','右の図で、a∥b、c∥d であり、2直線の交点を図のようにA、B、C、Dとする。次のことを証明しなさい。\n(1) a⊥c のとき、四角形ABCDは長方形である。',lnb,dict(fill={'ABCD':'y'},rt=['DAB']),'対辺が平行 → まず平行四辺形','四角形ABCD において、',['AD∥BC、AB∥DC|仮定 a∥b、c∥d','*[[①より、四角形ABCDは平行四辺形]]|2組の対辺が平行','∠A＝90°|仮定 a⊥c','∠C＝∠A＝90°|平行四辺形の対角','*∠B＝180°−∠A＝90°|となり合う角の和は180°','∠B＝∠D＝90°|平行四辺形の対角'],'②、③、④より、（[[4つの角がすべて等しい]]から）\n四角形ABCDは長方形である。','長方形をいうには「[[4つの角が等しい]]」までいう。'),
 pj('(2)','右の図で、a∥b、c∥d である。a⊥c、AB＝AD のとき、四角形ABCDは正方形であることを証明しなさい。',lnb,dict(fill={'ABCD':'g'},rt=R4(0),tick={'AB':1,'AD':1,'BC':1,'DC':1}),'(1)で「角」はすんだ。残りは「辺」','四角形ABCD において、',['4つの角はすべて90°|(1)より長方形','*AB＝DC、AD＝BC|平行四辺形の対辺','*AB＝AD だから|仮定','AB＝BC＝CD＝DA|'],'①、②より、（[[4つの角が等しく、4つの辺が等しい]]から）\n四角形ABCDは正方形である。','正方形は「角」と「辺」の[[両方]]をいう。'),
 brow(BU),
 q('','平行四辺形が、長方形、ひし形、正方形になるためには、それぞれどのような条件を加えればよいか。①〜④にあてはまる条件を、下のア、イの中からそれぞれ選び、記号で答えなさい。　ア ∠A＝90°　イ AB＝BC\n（① 平行四辺形→長方形　② 平行四辺形→ひし形　③ 長方形→正方形　④ ひし形→正方形）','① ア　② イ　③ イ　④ ア',
  step(1,'足りないのは「角」か「辺」か','',FLOW)+miss('長方形は[[角]]がそろっている → 足りないのは辺。ひし形は[[辺]]がそろっている → 足りないのは角。')))
# 74
def bl(k,v): return f'<b class="r">{k} {v}</b>'
PA='A .8,1.5;B 0,0;C 2.8,0;D 3.6,1.5'
pr=dict(P=PA,polys=['ABCD'],w=165)
PX='A .5,1.6;B 0,0;C 2.6,0;D 3.1,1.6'
def ten(no,P,kw,ans,body,kw2,segs=(),w=145): return q(no,'',ans,step(1,'性質を図で見る',body,fig(P,['ABCD'],segs,w=w,h=120,**kw2)),f=fig(P,['ABCD'],segs,w=w,h=110,**kw))
sec(74,'長方形','p.161',use('[[長方形]]＝[[4つの角]]が等しい四角形。対角線の[[長さが等しい]]。\n平行四辺形の仲間なので、平行四辺形の性質（対辺・対角・対角線）も使える。',t='覚えよう'),brow(S1),
 q('(1)(2)','右の図の四角形ABCDは長方形である。次のア〜オにあてはまるものを書き入れなさい。ただし、ウはどちらか正しいほうを答えなさい。\n(1) 長方形ABCDは4つの角がすべて[ア]°だから、∠A＝∠C、∠B＝[イ]　よって、長方形ABCDは2組の対角がそれぞれ等しいから、平行四辺形と[ウ いえる、いえない]。　(2) (1)の結果から、AB＝[エ]、AD＝[オ]','ア 90　イ ∠D　ウ いえる　エ DC　オ BC',
  two(step(1,'(1) 角を見る','4つの角は[[90°]]。\n∠A＝∠C、∠B＝[[∠D]]\n→ 対角が2組等しい\n→ 平行四辺形と[[いえる]]',fig(RC,['ABCD'],rt=R4(0),ang={'ABC':'1b','CDA':'1b'},w=125)),step(2,'(2) 対辺を見る','平行四辺形だから\n対辺は等しい。\nAB＝[[DC]]\nAD＝[[BC]]',fig(RC,['ABCD'],tick={'AB':1,'DC':1,'AD':2,'BC':2},w=125))),f=fig(RC,['ABCD'],w=110)),
 brow(S2),lead('(1) 次の図の四角形ABCDは長方形である。x、yの値を求めなさい。'),
 two(ten('(1)①',RC,dict(len_={'AD':'5cm','AB':'3cm','BC':'xcm'},call={'CDA':'y°'}),'x＝5、y＝90','BCの対辺はAD\n　x＝[[5]]\n長方形の角は90°\n　y＝[[90]]',dict(hl={'AD':'r','BC':'r'},len_={'AD':'r:5cm','BC':'r:x＝5'},rt=['CDA'],call={'CDA':'r:y＝90'})),
  ten('(1)②',RCO,dict(len_={'AO':'=xcm','OD':'=ycm','BD':'^10cm'}),'x＝5、y＝5','BDの半分\n　y＝{{10|2}}＝[[5]]\nAC＝BD＝10\nACの半分\n　x＝{{10|2}}＝[[5]]',dict(hl={'AO':'r','OC':'r','BO':'b','OD':'b'},len_={'AO':'r:=5','OD':'b:=5','BO':'b:=5','OC':'r:=5'}),segs=['AC','BD'])),
 pj('(2)','右の図の平行四辺形ABCDで、∠A＝90° のとき、四角形ABCDは長方形であることを証明しなさい。',pr,dict(P=RC,rt=['DAB']),'1つの角が90°なら、残りも90°になる','四角形ABCD において、',['∠A＝90°|仮定','∠C＝∠A＝90°|平行四辺形の対角','*∠B＝180°−∠A＝90°|となり合う角の和は180°','∠D＝∠B＝90°|平行四辺形の対角'],'①、②、③より、∠A＝∠B＝∠C＝∠D＝90°\n（[[4つの角がすべて等しい]]から）四角形ABCDは長方形である。','∠A だけで終わらない。[[4つの角]]すべてを90°にする。'),
 brow(BU),
 proof('(1)','右の図の平行四辺形ABCDで、AC＝BD のとき、次の問いに答えなさい。\n(1) △ABC≡△DCB を証明しなさい。','下の証明',
  dict(P=PX,polys=['ABCD'],segs=['AC','BD'],w=165),dict(fill={'ABC':'y','DCB':'b'},tick={'AB':1,'DC':1,'BC':'9g'},hl={'AC':'p','BD':'p'}),PPB('0,1.5 0,0 2.2,0','ABC','DCB',tick={'AB':1,'AC':2,'BC':'9g'}),'AB＝DC（対辺）、AC＝DB（仮定）',
  ['AB＝DC|平行四辺形の対辺','AC＝DB|仮定','BC＝CB|共通な辺'],'①、②、③より、（[[3組の辺]]がそれぞれ等しいから）\n△ABC≡△DCB','× AC＝BD と書く\n→ 〇 AC＝[[DB]]（A↔D、C↔B の順にそろえる）','ABC','DCB'),
 pj('(2)','右の図の平行四辺形ABCDで、AC＝BD である。四角形ABCDは長方形であることを証明しなさい。<<（(1)で △ABC≡△DCB を証明した）>>',dict(P=PX,polys=['ABCD'],segs=['AC','BD'],w=165),dict(P=RC,ang={'ABC':'1o','BCD':'1o'},segs=['AC','BD']),'同じ大きさの角が2つで180° → 1つは90°','(1)の結果から、',['∠ABC＝∠DCB|合同な図形の対応する角','∠ABC＋∠DCB＝180°|AB∥DC、となり合う角','*∠ABC＝∠DCB＝90°|①、②より','*∠DAB＝∠DCB＝90°|平行四辺形の対角','*∠ADC＝∠ABC＝90°|平行四辺形の対角'],'（[[4つの角がすべて等しい]]から）四角形ABCDは長方形である。','{{180°|2}}＝90° を使う。「等しい」と「和が180°」の[[2つ]]が必要。'))
# 75
PH='A .85,1.5;B 0,0;C 1.75,0;D 2.6,1.5;O 1.3,.75'
sec(75,'ひし形','p.163',use('[[ひし形]]＝[[4つの辺]]が等しい四角形。対角線が[[垂直]]に交わる。\n平行四辺形の仲間なので、平行四辺形の性質（対辺・対角・対角線）も使える。',t='覚えよう'),brow(S1),
 q('(1)(2)','右の図の四角形ABCDはひし形である。次のア〜エにあてはまるものを書き入れなさい。ただし、イはどちらか正しいほうを答えなさい。\n(1) ひし形ABCDは4つの辺がすべて等しいから、AB＝CD、AD＝[ア]　よって、ひし形ABCDは2組の対辺がそれぞれ等しいから、平行四辺形と[イ いえる、いえない]。　(2) (1)の結果から、∠A＝[ウ]、∠B＝[エ]','ア BC　イ いえる　ウ ∠C　エ ∠D',
  two(step(1,'(1) 辺を見る','4つの辺が等しい。\nAB＝CD、AD＝[[BC]]\n→ 対辺が2組等しい\n→ 平行四辺形と[[いえる]]',fig(RH,['ABCD'],tick=t4(),w=130)),step(2,'(2) 対角を見る','平行四辺形だから\n対角は等しい。\n∠A＝[[∠C]]\n∠B＝[[∠D]]',fig(RH,['ABCD'],ang={'DAB':'1o','BCD':'1o','ABC':'2b','CDA':'2b'},w=130))),f=fig(RH,['ABCD'],w=115)),
 brow(S2),lead('(1) 次の図の四角形ABCDはひし形である。x、yの値を求めなさい。'),
 two(ten('(1)①','A 1.88,1.37;B 0,.685;C 1.88,0;D 3.76,.685',dict(len_={'AB':'5cm','BC':'xcm'},call={'ABC':'40°','CDA':'y°'}),'x＝5、y＝40','4つの辺が等しい\n　x＝[[5]]\n対角は等しい\n　∠D＝∠B\n　y＝[[40]]',dict(tick=t4(),len_={'AB':'r:5cm','BC':'r:x＝5'},call={'ABC':'o:40°','CDA':'o:y＝40'}),w=155),
  ten('(1)②',RHO,dict(len_={'BO':'=5cm','OD':'=ycm'},call={'AOD':'x°'}),'x＝90、y＝5','対角線は垂直\n　x＝[[90]]\n対角線は中点で交わる\n　y＝[[5]]',dict(hl={'BO':'b','OD':'b'},rt=['AOD'],len_={'BO':'b:=5','OD':'b:=5'},call={'AOD':'r:x＝90'}),segs=['AC','BD'])),
 pj('(2)','右の図の平行四辺形ABCDで、AB＝AD のとき、四角形ABCDはひし形であることを証明しなさい。',dict(P=PH.rsplit(';',1)[0],polys=['ABCD'],w=150),dict(tick={'AB':1,'AD':1,'DC':'1b','BC':'1b'}),'赤＝仮定、青＝平行四辺形の対辺','四角形ABCD において、',['AB＝AD|仮定','AB＝DC|平行四辺形の対辺','AD＝BC|平行四辺形の対辺'],'①、②、③より、AB＝BC＝CD＝DA\n（[[4つの辺がすべて等しい]]から）四角形ABCDはひし形である。','「ひし形である」→「[[4つの辺が等しい]]」をいえばよい。'),
 brow(BU),
 proof('(1)','右の図の平行四辺形ABCDで、対角線の交点をOとする。AC⊥BD のとき、次の問いに答えなさい。\n(1) △ABO≡△ADO を証明しなさい。','下の証明',
  dict(P=PX+';O 1.55,.8',polys=['ABCD'],segs=['AC','BD'],w=160),dict(P=RHO,fill={'ABO':'y','ADO':'b'},tick={'BO':1,'DO':1,'AO':'9g'},rt=['AOB','AOD']),PPB('1.3,.85 0,0 1.3,0','ABO','ADO',tick={'BO':1,'AO':'9g'},rt='O'),'対角線が垂直（90°）になるようにかき直した図',
  ['BO＝DO|平行四辺形の対角線は中点で交わる','∠AOB＝∠AOD＝90°|仮定 AC⊥BD','AO＝AO|共通な辺'],'①、②、③より、（[[2組の辺とその間の角]]がそれぞれ等しいから）\n△ABO≡△ADO','× 斜辺と他の1辺\n→ 斜辺ABとADは、まだ等しいとわかっていない。\n〇 [[90°をはさむ2辺]]を使う','ABO','ADO'),
 pj('(2)','右の図の平行四辺形ABCDで、対角線の交点をOとする。AC⊥BD である。四角形ABCDはひし形であることを証明しなさい。<<（(1)で △ABO≡△ADO を証明した）>>',dict(P=PX+';O 1.55,.8',polys=['ABCD'],segs=['AC','BD'],w=160),dict(P=RHO,tick={'AB':1,'AD':1,'DC':'1b','BC':'1b'}),'(1)でわかった AB＝AD から広げる','四角形ABCD において、',['AB＝AD|(1)の合同な図形の対応する辺','AB＝DC|平行四辺形の対辺','AD＝BC|平行四辺形の対辺'],'①、②、③より、AB＝BC＝CD＝DA\n（[[4つの辺がすべて等しい]]から）四角形ABCDはひし形である。','(2)は[[(1)の結果]]を使う。はじめから証明し直さない。'))
# 76
sec(76,'正方形','p.165',use('[[正方形]]＝[[4つの角]]も[[4つの辺]]も等しい四角形。対角線は[[長さが等しく、垂直]]。\n平行四辺形の仲間なので、平行四辺形の性質（対辺・対角・対角線）も使える。',t='覚えよう'),brow(S1),
 q('(1)(2)','右の図の四角形ABCDは正方形である。次のア〜エにあてはまるものを書き入れなさい。ただし、イ、エはどちらか適切なほうを答えなさい。\n(1) この正方形ABCDは、∠A＝∠B＝∠C＝∠D＝[ア]°だから、[イ 長方形、ひし形]といえる。\n(2) この正方形ABCDは、AB＝BC＝CD＝[ウ]だから、[エ 長方形、ひし形]といえる。','ア 90　イ 長方形　ウ DA　エ ひし形',
  two(step(1,'(1) 角を見る','4つの角が[[90°]]\n→ [[長方形]]といえる',fig(SQ,['ABCD'],rt=R4(0),w=105)),step(2,'(2) 辺を見る','4つの辺が等しい\nAB＝BC＝CD＝[[DA]]\n→ [[ひし形]]といえる',fig(SQ,['ABCD'],tick=t4(),w=105))),f=fig(SQ,['ABCD'],w=95)),
 brow(S2),lead('(1) 次の図の四角形ABCDは正方形である。x、yの値を求めなさい。'),
 two(ten('(1)①',SQ,dict(len_={'AB':'5cm','BC':'xcm'},call={'CDA':'y°'}),'x＝5、y＝90','4つの辺が等しい\n　x＝[[5]]\n4つの角は90°\n　y＝[[90]]',dict(tick=t4(),len_={'AB':'r:5cm','BC':'r:x＝5'},rt=['CDA'],call={'CDA':'r:y＝90'}),w=115),
  ten('(1)②',SQO,dict(len_={'OD':'=3cm','AC':'^ycm'},call={'COD':'x°'}),'x＝90、y＝6','対角線は垂直\n　x＝[[90]]\nBD＝3×2＝6\n対角線の長さは等しい\n　AC＝BD\n　y＝[[6]]',dict(hl={'BO':'b','OD':'b','AC':'r'},rt=['COD'],len_={'OD':'b:=3','BO':'b:=3'}),segs=['AC','BD'],w=115)),
 pj('(2)','右の図のひし形ABCDで、∠A＝90° のとき、四角形ABCDは正方形であることを証明しなさい。',dict(P='A 1,2;B 0,1;C 1,0;D 2,1',polys=['ABCD'],w=110),dict(tick=t4(),rt=['DAB']),'辺はひし形だから等しい。残りは「角」','四角形ABCD において、',['AB＝BC＝CD＝DA|仮定、ひし形','∠A＝∠C＝90°|仮定、ひし形は平行四辺形だから対角が等しい','*∠B＝180°−∠A＝90°|となり合う角の和は180°','∠B＝∠D＝90°|対角'],'①、②、③より、（[[4つの辺が等しく、4つの角が等しい]]から）\n四角形ABCDは正方形である。','ひし形は[[平行四辺形の仲間]]。平行四辺形の性質も使える。'),
 brow(BU),lead('右の図の平行四辺形ABCDで、対角線の交点をOとする。次の条件をみたす四角形ABCDは長方形、ひし形、正方形のどれになるか。',fig(PX+';O 1.55,.8',['ABCD'],['AC','BD'],w=145)),
 two(q('(1)','∠BAO＝∠DAO','ひし形',step(1,'等しい辺をさがす','① ∠DAO＝∠BCO\n<<AD∥BC の錯角>>\n② ∠BAO＝∠BCO\n<<仮定 ∠BAO＝∠DAO と①>>\n→ △ABCは二等辺三角形\n→ AB＝BC\nとなり合う辺が等しい\n→ [[ひし形]]',fig(RHO,['ABCD'],['AC','BD'],ang={'BAO':'1o','DAO':'1o','BCO':'1o'},tick={'AB':1,'BC':1},w=125))),
  q('(2)','△ABC≡△ADC','ひし形',step(1,'対応する辺を読む','対応：A↔A、B↔D、C↔C\nAB＝[[AD]]\nとなり合う辺が等しい\n→ 4つの辺が等しい\n→ [[ひし形]]',fig(RH,['ABCD'],['AC'],fill={'ABC':'y','ADC':'b'},tick={'AB':1,'AD':1},w=125)))),
 two(q('(3)','AB＝AD、AC＝BD','正方形',step(1,'2つの条件を分けて見る','AB＝AD → [[ひし形]]\nAC＝BD（対角線が等しい）\n　→ [[長方形]]\n両方の性質をもつ\n→ [[正方形]]',fig(SQ,['ABCD'],['AC','BD'],tick={'AB':1,'AD':1},hl={'AC':'b','BD':'b'},w=105))),
  q('(4)','△ABC≡△DAB','正方形',step(1,'対応する辺を読む','対応：A↔D、B↔A、C↔B\nAB＝[[DA]] → ひし形\nAC＝[[DB]] → 長方形\n(3)と同じ条件\n→ [[正方形]]',fig(SQ,['ABCD'],['AC','BD'],fill={'ABC':'y','DAB':'b'},tick={'AB':1,'DA':1},w=105)))))
# 77
AR=formula('平行線と面積','底辺が同じで、頂点が[[底辺と平行な直線]]の上にある三角形は、[[面積が等しい]]。\n<<なぜ？：平行線のはばはどこも同じ → 高さが同じになるから。>>\n「△PAB＝△QAB」と書いて、面積が等しいことを表す。',fig('P .8,1.2;Q 2.2,1.2;A .4,0;B 2,0;l 0,1.2;m 2.8,1.2;n 0,0;o 2.8,0',['PAB','QAB'],['lm','no'],['Pxb'][:0],fill={'PAB':'y','QAB':'b'},nolab='lmno',hl={'AB':'r'},w=165,txt=[(1.2,-.28,'底辺が同じ','r')]))
def tz(P,polys,base,tris,segs,cap,w=135,par=()): return ''.join(fig(P,polys,segs,fill={t:c},hl={base:'r'},par=par,w=w,h=120) for t,c in tris)+f'<div class="nt">{T(cap)}</div>'
Z1='A .6,1.2;B 0,0;C 3,0;D 2.1,1.2'
Z2='A .7,1.2;B 0,0;C 3.2,0;D 2.3,1.2;E 3.5,1.2'
Z3='A .55,1.1;B 0,0;C 2.1,0;D 2.95,1.7'
Z4='A .7,1.3;B 0,0;C 3.3,0;D 2.4,1.3;E 1.8,0'
Z5='A .7,1.3;B 0,0;C 3.3,0;D 2.3,1.3'
def zO():
    # intersection of AC and BD
    A,B,Cc,D=(.7,1.3),(0,0),(3.3,0),(2.3,1.3);r=1.6/(1.6+3.3);return f';O {.7+(3.3-.7)*r:.3f},{1.3*(1-r):.3f}'
Z5O=Z5+zO()
pg=lambda t:None
Z6='A .75,1.5;B 0,0;C 2.6,0;D 3.35,1.5;P .5,1;Q 1.733,0'
wrap=lambda s:f'<div style="display:flex;flex-wrap:wrap;justify-content:center;gap:0 14px;width:100%">{s}</div>'
sec(77,'平行線と面積','p.167',AR,use('① 指定された三角形の辺のうち、[[平行線の上にある辺]]を底辺にする。\n② その底辺を動かさずに、頂点だけを平行線の上ですべらせる。'),brow(S1),lead('次の図で、AD∥BC のとき、△ABCと面積の等しい三角形をすべて答えなさい。'),
 ''.join((q('(1)','','△DBC',step(1,'底辺BCを固定、頂点A→D','',wrap(tz(Z1,['ABCD'],'BC',(('ABC','y'),('DBC','b')),['AC','BD'],'△ABC＝△DBC',w=185,par=['AD','BC']))),f=fig(Z1,['ABCD'],['AC','BD'],w=145)),
  q('(2)','','△DBC、△EBC',step(1,'底辺BCを固定、頂点A→D→E','',wrap(tz(Z2,['ABCE'],'BC',(('ABC','y'),('DBC','b'),('EBC','g')),['AC','BD','CD','BE'],'△ABC＝△DBC＝△EBC',w=185))),f=fig(Z2,['ABCE'],['AC','BD','CD','BE'],w=150)))),
 brow(S2),lead('次の図で、指定された三角形と面積の等しい三角形をすべて答えなさい。'),
 ''.join((q('(1)','AB∥DC のとき、△ACDと面積の等しい三角形','△BCD',step(1,'底辺DCを固定、頂点A→B','',wrap(tz(Z3,['ABCD'],'DC',(('ACD','y'),('BCD','b')),['AC','BD'],'△ACDの辺で平行線の上にあるのは CD',w=170,par=['AB','CD']))),f=fig(Z3,['ABCD'],['AC','BD'],w=125)),
  q('(2)','AD∥BC のとき、△ABDと面積の等しい三角形','△ACD、△AED',step(1,'底辺ADを固定、頂点B→E→C','',wrap(tz(Z4,['ABCD'],'AD',(('ABD','y'),('AED','b'),('ACD','g')),['AC','BD','AE','DE'],'△ABD＝△AED＝△ACD',w=185))),f=fig(Z4,['ABCD'],['AC','BD','AE','DE'],w=130)))),
 brow(BU),
 q('(1)①','右の図で、AD∥BC である。△OABと面積の等しい三角形はどれか。','△ODC',
  step(1,'等しい三角形から、同じ部分をひく','',wrap(fig(Z5O,['ABCD'],['AC','BD'],fill={'OAB':'y','OBC':'w'},hl={'BC':'r'},w=165)+'<b style="align-self:center;font-size:20px">＝</b>'+fig(Z5O,['ABCD'],['AC','BD'],fill={'ODC':'b','OBC':'w'},hl={'BC':'r'},w=165))+'<div class="nt">△ABC＝△DBC（底辺BCが同じ）。両方から△OBCをひくと　<b class="r">△OAB＝△ODC</b></div>'),f=fig(Z5O,['ABCD'],['AC','BD'],w=145)),
 q('(1)②','右の図で、AD∥BC である。①（△OABと△ODC）以外に、面積が等しい2つの三角形の組をすべて答えなさい。','△ABCと△DBC、△ABDと△ACD',
  two(step(1,'底辺BCの組','',wrap(tz(Z5O,['ABCD'],'BC',(('ABC','y'),('DBC','b')),['AC','BD'],'△ABC＝△DBC',w=130))),step(2,'底辺ADの組','',wrap(tz(Z5O,['ABCD'],'AD',(('ABD','y'),('ACD','b')),['AC','BD'],'△ABD＝△ACD',w=130)))),f=fig(Z5O,['ABCD'],['AC','BD'],w=130)),
 q('(2)','右の図のように、平行四辺形ABCDの辺AB、BC上にそれぞれ点P、Qを、PQ∥AC となるようにとる。△APCと面積の等しい三角形をすべて答えなさい。','△AQC、△APD',
  two(step(1,'PQ∥AC を使う','',wrap(tz(Z6,['ABCD'],'AC',(('APC','y'),('AQC','b')),['AC','PQ','PC','AQ','PD'],'底辺ACを固定、頂点P→Q　△APC＝[[△AQC]]',w=140,par=['PQ','AC']))),
   step(2,'AB∥DC を使う','',wrap(tz(Z6,['ABCD'],'AP',(('APC','y'),('APD','g')),['AC','PQ','PC','AQ','PD'],'底辺APを固定、頂点C→D　△APC＝[[△APD]]',w=140,par=['AB','DC'])))),
  miss('平行線は PQ∥AC だけでなく、平行四辺形の [[AB∥DC]] もある。2通りさがす。'),f=fig(Z6,['ABCD'],['AC','PQ','PC','AQ','PD'],w=165)))
# 78 constructions
def foot(a,b,c,d): # intersection of line ab & cd
    x1,y1=a;x2,y2=b;x3,y3=c;x4,y4=d;D=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)
    p=x1*y2-y1*x2;q_=x3*y4-y3*x4;return ((p*(x3-x4)-(x1-x2)*q_)/D,(p*(y3-y4)-(y1-y2)*q_)/D)
add=lambda a,v,t=1:(a[0]+v[0]*t,a[1]+v[1]*t);sub=lambda a,b:(a[0]-b[0],a[1]-b[1])
TO=formula('等積変形のしかた','△ABC＝△PBC にするには、底辺BCはそのまま。[[頂点Aを通り、BCに平行な直線]]をひく。\nその直線の上なら、どこに点Pをとっても高さが同じ → 面積は変わらない。',fig('A .8,1.2;P 2,1.2;B .3,0;C 1.8,0;l 0,1.2;m 2.6,1.2',['ABC','PBC'],[],['lmr'],fill={'ABC':'y','PBC':'b'},nolab='lm',w=150))
def co(no,text,P0,polys,segs,par_seg,f1kw,note1,f2kw,note2,ans,circ=None,w=165,ms='',base='BC',nolab=''):
    f0=fig(P0,polys,segs,circ=circ,w=w,h=125,nolab=nolab+'lmPQuvw')
    return q(no,text,ans,two(step(1,'平行な直線をひく','',fig(P0,polys,segs,circ=circ,w=w+15,h=170,nolab=nolab+'lmPQ',**f1kw)+f'<div class="nt">{T(note1)}</div>'),step(2,'交わった点がP','',fig(P0,polys,segs,circ=circ,w=w+15,h=170,nolab=nolab+'lm',**f2kw)+f'<div class="nt">{T(note2)}</div>')),ms,f=f0)
A,B,Cc=(1.1,1.95),(1.08,0.1),(2.95,1.5);l1,l2=(.1,2.5),(3.5,2.5)
v=sub(Cc,B);P=foot(A,add(A,v),l1,l2)
def ps(**k): return {n:p for n,p in k.items()}
d1=ps(A=A,B=B,C=Cc,x=l1,y=l2,P=P,l=add(A,v,-.45),m=add(A,v,.65))
A2,B2,C2=(1,1.75),(0,0),(2.2,.7);la,lb=(.1,2.75),(3.9,1.2);v2=sub(C2,B2);Pb=foot(A2,add(A2,v2),la,lb)
d2=ps(A=A2,B=B2,C=C2,x=la,y=lb,P=Pb,l=add(A2,v2,-.3),m=add(A2,v2,.95))
elab=dict(txt=[(0,2.62,'ℓ','k')])
# circle S2(1)
cir=(2.45,1.45,.85);A3,B3,C3=(.65,.95),(0,0),(1.85,0)
hx=math.sqrt(.85**2-(1.45-.95)**2)
d3=ps(A=A3,B=B3,C=C3,P=(2.45-hx,.95),Q=(2.45+hx,.95),l=(0,.95),m=(3.8,.95))
R=1.5;pa=lambda t:(R*math.cos(math.radians(t)),R*math.sin(math.radians(t)))
A4,B4,C4=pa(145),pa(203),pa(-23);v4=sub(A4,B4)
tt=-2*(C4[0]*v4[0]+C4[1]*v4[1])/(v4[0]**2+v4[1]**2);P4c=add(C4,v4,tt)
d4=ps(A=A4,B=B4,C=C4,P=P4c,l=add(C4,v4,-.35),m=add(C4,v4,tt+.35))
A5,B5,C5,D5=(1.05,2.2),(0,0),(3.1,0),(2.7,1.65);v5=sub(C5,A5);P5=foot(D5,add(D5,v5),B5,C5)
d5=ps(A=A5,B=B5,C=C5,D=D5,y=(5,0),P=P5,l=add(D5,v5,-.3),m=add(D5,v5,.95))
# rectangle
W,Hh=4.2,2;A6,B6,C6=(2.6,2),(1.75,1.05),(2.2,0);v6=sub(C6,A6);P6=foot(B6,add(B6,v6),(0,0),(1,0))
d6={'s':(0,Hh),'t':(0,0),'u':(W,0),'v':(W,Hh),'A':A6,'B':B6,'C':C6,'P':P6,'l':add(B6,v6,-.35),'m':add(B6,v6,.7)}
LB=dict(nolab='xy')
def cq(no,text,d,polys,segs,ans,k1,n1,k2,n2,ms='',circ=None,w=160,nl='xy',tx=()):
    f0=fig({k:p for k,p in d.items() if k not in 'lmPQ'},polys,segs,circ=circ,w=w,h=110,nolab=nl,txt=tx)
    return q(no,text,ans,two(step(1,'平行な直線をひく','',fig({k:p for k,p in d.items() if k not in 'PQ'},polys,segs,circ=circ,w=w+10,h=150,nolab=nl+'lm',txt=tx,**k1)+f'<div class="nt">{T(n1)}</div>'),step(2,'点Pを決めて、確かめる','',fig(d,polys,segs if 'segs' not in k2 else k2.pop('segs'),circ=circ,w=w+10,h=150,nolab=nl+'lm'+('Q' if 'Q' in d and 'Qx' in k2 else ''),txt=tx,**k2)+f'<div class="nt">{T(n2)}</div>')),ms,f=f0)
sec(78,'等積変形','p.169',TO,brow(S1),lead('次の図で、直線ℓ上に △ABC＝△PBC となる点Pをかき入れなさい。'),
 cq('(1)','',d1,['ABC'],['xy'],'下の図の点P',dict(dash=['lmr'],hl={'BC':'r'},fill={'ABC':'y'}),'黄＝もとの△ABC。<br>Aを通り、BCに平行な直線（赤の点線）',dict(dash=['lmr','PBb','PCb'],fill={'PBC':'b'},dots='P',hl={'BC':'r'}),'直線ℓとの交点がP。<br>青＝△PBC。底辺BCも高さも、もとと同じ',tx=[(0,2.65,'ℓ','k')]),
 cq('(2)','',d2,['ABC'],['xy'],'下の図の点P',dict(dash=['lmr'],hl={'BC':'r'},fill={'ABC':'y'}),'BCがななめでも同じ。Aを通り、BCに平行',dict(dash=['lmr','PBb','PCb'],fill={'PBC':'b'},dots='P',hl={'BC':'r'}),'直線ℓとの交点がP。青＝△PBC',tx=[(0,2.95,'ℓ','k')]),
 brow(S2),lead('次のような点Pをかき入れなさい。'),
 cq('(1)','円周上にあって、△ABC＝△PBC となる点P',d3,['ABC'],[],'下の図の2つの点P',dict(dash=['lmr'],hl={'BC':'r'},fill={'ABC':'y'}),'Aを通り、BCに平行な直線',dict(dash=['lmr'],dots='PQ',ren={'Q':'P'}),'円と[[2か所]]で交わる。どちらも点P',circ=cir),
 cq('(2)','円周上にあって、△ABC＝△PAB となる点P（点Pは、点Cとは異なる点）',d4,['ABC'],[],'下の図の点P',dict(dash=['lmr'],hl={'AB':'r'},fill={'ABC':'y'}),'△PABなので、底辺は[[AB]]。動かす頂点はC。\nCを通り、ABに平行な直線',dict(dash=['lmr','PAb','PBb'],fill={'PAB':'b'},dots='P',hl={'AB':'r'}),'円とのもう1つの交点がP',miss('× いつも「BCに平行」 → 〇 両方の三角形に入っている辺（ここでは[[AB]]）に平行な直線をひく。'),circ=(0,0,R)),
 brow(BU),
 cq('(1)','右の図で、四角形ABCDの辺BCの延長上に点Pをとり、四角形ABCDと面積の等しい△ABPをつくる。点Pをかき入れなさい。',d5,['ABCD'],['Cy'],'下の図の点P',dict(dash=['lmr','ACr'],fill={'ABC':'w','ACD':'b'}),'四角形を△ABCと△ACDに分ける（対角線AC）。\nDを通り、ACに平行な直線をひく',dict(dash=['lmr','ACr'],fill={'ABC':'w','ACP':'g'},dots='P',segs=['Cy','AP']),'△ACD＝△ACP（底辺AC）\n四角形ABCD＝△ABC＋△ACD＝△ABC＋△ACP＝[[△ABP]]',w=190),
 cq('(2)','右の図のように、長方形が折れ線ABCで2つの部分ア、イに分かれている。点Aを通り、それぞれの部分の面積を変えないような直線をひきなさい。',d6,['stuv'],['AB','BC'],'下の図の直線AP',dict(dash=['lmr','ACr'],fill={'ABC':'b'}),'AとCを結ぶ。Bを通り、ACに平行な直線をひく',dict(dash=['lmr','ACr'],fill={'APC':'g'},dots='P',hl={'AP':'r'}),'△ABC＝△APC（底辺AC）だから、\n折れ線ABCを[[直線AP]]にかえても、ア・イの面積は変わらない',w=180,nl='stuv',tx=[(.7,1,'ア','k'),(3.4,1,'イ','k')]))
# 79
HI=formula('高さが同じ三角形の面積の比','高さが同じなら、[[面積の比＝底辺の比]]\n△ABP：△ACP＝BP：CP\n<<なぜ？：面積＝底辺×高さ×{{1|2}}。高さが同じなら、底辺だけで決まる。>>',fig('A 1.4,1.5;B 0,0;C 2.5,0;P 1.5,0;h 1.4,0',['ABC'],['AP'],fill={'ABP':'y','ACP':'b'},hl={'BP':'r','PC':'b'},nolab='h',txt=[(.7,-.22,'底辺','r'),(2.05,-.22,'底辺','b')],w=150))
U1='A 1.85,1.5;B 0,0;C 2.5,0;P 1.5,0';U2='C 0,1.5;A .45,0;B 2.6,0;P 1.114,.857'
U3='A 1.8,1.7;B 0,0;C 2.5,0;D 1.5,0;P 1.6,.567'
U4='A .95,2.1;B 0,0;C 2.8,0;D .57,1.26;E 1.978,.933'
U5='A .5,1.4;B 0,0;C 2.6,0;D 3.1,1.4;E 1.24,.56'
def hb(t,rows):  # ratio table text
    return t
sec(79,'線分比と面積','p.171',HI,brow(S1),lead('次の図で、△ABPと△ACPの面積の比を求めなさい。'),
 two(q('(1)','','3：2',step(1,'底辺の比を見る','高さは同じ（頂点A）\n△ABP：△ACP\n＝ BP ： CP\n＝3cm：2cm\n＝[[3：2]]',fig(U1,['ABC'],['AP'],fill={'ABP':'y','ACP':'b'},len_={'BP':'r:3cm','PC':'b:2cm'},w=150)),f=fig(U1,['ABC'],['AP'],len_={'BP':'3cm','PC':'2cm'},w=145)),
  q('(2)','','4：3',step(1,'底辺の比を見る（ななめ）','高さは同じ（頂点A）\n△ABP：△ACP\n＝ BP ： CP\n＝4cm：3cm\n＝[[4：3]]',fig(U2,['ABC'],['AP'],fill={'ABP':'y','ACP':'b'},len_={'BP':'r:4cm','PC':'b:3cm'},w=150)),f=fig(U2,['ABC'],['AP'],len_={'BP':'4cm','PC':'3cm'},w=145))),
 brow(S2),
 q('(1)〜(3)','右の図のように、△ABCの辺BC上に BD：DC＝3：2 となる点Dをとり、線分AD上に AP：PD＝2：1 となる点Pをとる。次の三角形の面積の比を求めなさい。\n(1) △ABDと△ABC　(2) △ABPと△ABD　(3) △ABPと△ABC','(1) 3：5　(2) 2：3　(3) 2：5',
  two(step(1,'(1) 底辺はBC上','△ABD：△ABC\n＝ BD ： BC\n＝ 3 ：(3＋2)\n＝[[3：5]]',fig(U3,['ABC'],['AD','BP'],fill={'ABC':'b','ABD':'y'},len_={'BD':'r:③','DC':'b:②'},w=160)),
   step(2,'(2) 底辺はAD上（頂点B）','△ABP：△ABD\n＝ AP ： AD\n＝ 2 ：(2＋1)\n＝[[2：3]]',fig(U3,['ABC'],['AD','BP'],fill={'ABD':'b','ABP':'y'},hl={'AP':'r','PD':'b'},len_={'AP':'r:②','PD':'b:①'},w=160))),
  step(3,'(3) △ABDの数字がどちらも「3」→ （黄色の列）つなげる','<table class="tb hl3"><tr><th></th><th>△ABP</th><th>△ABD</th><th>△ABC</th></tr><tr><td>(1)</td><td></td><td>3</td><td>5</td></tr><tr><td>(2)</td><td>2</td><td>3</td><td></td></tr><tr><td><b>まとめ</b></td><td><b class="r">2</b></td><td>3</td><td><b class="r">5</b></td></tr></table>'.replace('\n',''),f'<div>{T("△ABP：△ABC＝[[2：5]]")}</div>'+fig(U3,['ABC'],['AD','BP'],fill={'ABC':'b','ABP':'y'},w=150)),
  f=fig(U3,['ABC'],['AD','BP'],w=150)),
 brow(BU),
 q('(1)①②','右の図のように、△ABCの辺AB上に AD：DB＝2：3 となる点Dを、辺AC上に AE：EC＝5：4 となる点Eをとる。次の三角形の面積の比を求めなさい。\n① △ADEと△ABE　② △ADEと△ABC','① 2：5　② 2：9',
  two(step(1,'① 底辺はAB上（頂点E）','△ADE：△ABE\n＝ AD ： AB\n＝ 2 ：(2＋3)\n＝[[2：5]]',fig(U4,['ABC'],['DE'],['BE'],fill={'ABE':'b','ADE':'y'},len_={'AD':'r:②','DB':'b:③'},w=155)),
   step(2,'△ABEと△ABC：底辺はAC上（頂点B）','△ABE：△ABC\n＝ AE ： AC\n＝ 5 ：(5＋4)\n＝5：9',fig(U4,['ABC'],['DE'],['BE'],fill={'ABC':'b','ABE':'y'},len_={'AE':'r:⑤','EC':'b:④'},w=155))),
  step(3,'② △ABEの数字がどちらも「5」→ （黄色の列）つなげる','<table class="tb hl3"><tr><th></th><th>△ADE</th><th>△ABE</th><th>△ABC</th></tr><tr><td>ステップ1</td><td>2</td><td>5</td><td></td></tr><tr><td>ステップ2</td><td></td><td>5</td><td>9</td></tr><tr><td><b>まとめ</b></td><td><b class="r">2</b></td><td>5</td><td><b class="r">9</b></td></tr></table>',f'<div>{T("△ADE：△ABC＝[[2：9]]")}</div>'+fig(U4,['ABC'],['DE'],['BE'],fill={'ABC':'b','ADE':'y'},w=140,h=120)),
  f=fig(U4,['ABC'],['DE'],['BE'],w=140,h=110)),
 q('(2)','右の図のように、平行四辺形ABCDの対角線BD上に BE：ED＝2：3 となる点Eをとるとき、△ABEと平行四辺形ABCDの面積の比を求めなさい。','1：5',
  two(step(1,'底辺はBD上（頂点A）','△ABE：△ABD\n＝ BE ： BD\n＝ 2 ：(2＋3)\n＝2：5',fig(U5,['ABCD'],['BD','AE'],fill={'ABD':'b','ABE':'y'},len_={'BE':'r:②','ED':'b:③'},w=165)),
   step(2,'平行四辺形は△ABDの2倍','△ABD＝5 とすると\n平行四辺形＝5×2＝10\n△ABE：平行四辺形\n＝2：10\n＝[[1：5]]',fig(U5,['ABCD'],['BD','AE'],fill={'ABCD':'b','ABE':'y'},w=165,txt=[(1.1,1.12,'5','k'),(2.1,.45,'5','k')]))),
  miss('× 2：5 で終わる → 〇 平行四辺形は、対角線で[[同じ面積の三角形2つ]]に分かれる。5を2倍して10にする。'),
  f=fig(U5,['ABCD'],['BD','AE'],w=160)))
