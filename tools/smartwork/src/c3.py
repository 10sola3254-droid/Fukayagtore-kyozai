from lib import *
S1,S2,BU='STEP1','STEP2','Brush Up'
RT=formula('直角三角形の合同条件（直角三角形だけで使える）','[[斜辺]]＝直角の向かい側にある、いちばん長い辺。\n① [[斜辺と1つの鋭角]]がそれぞれ等しい　② [[斜辺と他の1辺]]がそれぞれ等しい',
 '<div style="display:flex;gap:14px;width:100%;justify-content:center">'+''.join('<div style="text-align:center">'+x+'</div>' for x in (
 fig('A 1.5,1.5;B 0,0;C 1.5,0',['ABC'],fill={'ABC':'y'},tick={'AB':1},ang={'ABC':'1o'},rt=['ACB'],hl={'AB':'r'},w=112,txt=[(.35,1.15,'斜辺','r')],nolab='ABC')+'<br>① 斜辺と1つの鋭角',
 fig('A 1.5,1.5;B 0,0;C 1.5,0',['ABC'],fill={'ABC':'y'},tick={'AB':1,'BC':2},rt=['ACB'],hl={'AB':'r'},w=112,txt=[(.35,1.15,'斜辺','r')],nolab='ABC')+'<br>② 斜辺と他の1辺'))+'</div>')
def rq(no,ans,f,pp,n1,n2,memo,text=''):
    if MODE['ez']: return __import__('ez').cg(no,text,ans,pp+corr(n1,n2),memo,f,True)
    return q(no,text,ans,step(1,'直角をそろえて並べる','',pp+corr(n1,n2)+f'<div class="nt">{T(memo)}</div>'),f=f)
J1,J2='直角三角形の斜辺と1つの鋭角がそれぞれ等しい','直角三角形の斜辺と他の1辺がそれぞれ等しい'
K1='A 1.55,1.35;B 0,.55;D 2.2,.55;C 1.55,-.25'
import math
def kite(th,L=2.2):
    t=math.radians(th);c,s=math.cos(t),math.sin(t);return f'A {L*c*c:.3f},{L*c*s:.3f};B 0,0;D {L},0;C {L*c*c:.3f},{-L*c*s:.3f}'
KT=kite(33)
BW='A .75,1.5;C 2.25,1.5;D 0,0;B 3,0;E 1.5,.9'
# exact bowtie: right angles at A and C, D=(0,0),B=(3,0) -> A on circle? A=foot from D to line AB ; use angle
def bow(th=33):
    t=math.radians(th);c,s=math.cos(t),math.sin(t);# A foot of D on line through B with angle th
    ax=3-3*c*c;ay=3*c*s;ex,ey=1.5,1.5*math.tan(t)
    return f'D 0,0;B 3,0;A {ax:.3f},{ay:.3f};C {3-ax:.3f},{ay:.3f};E {ex},{ey:.3f}'
BT=bow()
sec(66,'直角三角形の合同条件①','p.145',RT,brow(S1),lead('次の2つの直角三角形が合同であることを、記号≡を使って表しなさい。また、そのときに使った合同条件を書きなさい。'),
 two(rq('(1)','△ABC≡△FDE<br>'+J1,fig('A 1.2,2.08;B 0,0;C 1.2,0;D 2.6,1.2;E 2.6,0;F 4.68,0',['ABC','DEF'],len_={'AB':'5','DF':'5'},call={'ABC':'60°','EDF':'60°'},rt=['ACB','DEF'],w=200,h=125),
   pair('1.2,2.08 0,0 1.2,0','ABC','FDE',tick={'AB':1},ang={'B':'1o'},rt='C',w=90),'ABC','FDE','斜辺はどちらも5、鋭角はどちらも60°'),
  rq('(2)','△ABC≡△DFE<br>'+J1,fig('A 2.46,1.72;B 0,0;C 2.46,0;D 3.5,1.72;E 3.5,0;F 5.96,0',['ABC','DEF'],len_={'AB':'3','DF':'3'},call={'BAC':'55°','EDF':'55°'},rt=['ACB','DEF'],w=210,h=125),
   pair('2.46,1.72 0,0 2.46,0','ABC','DFE',tick={'AB':1},ang={'A':'1o'},rt='C',w=96),'ABC','DFE','斜辺はどちらも3、鋭角はどちらも55°')),
 brow(S2),
 q('','右の図で、合同な直角三角形はどれとどれか。記号≡を使って表しなさい。また、そのときに使った合同条件を書きなさい。','△DEF≡△GHI　　'+J1,
  why('斜辺の長さでしぼる。△DEFと△GHIは斜辺がどちらも6。足りない鋭角は、180°から計算する。'),
  two(step(1,'∠I を求める','① ∠I＝180°−90°−50°\n　　＝[[40°]]\n→ ∠F＝40° と同じ',fig('G 0,1.84;H .826,.857;I 2,1.84',['GHI'],fill={'GHI':'b'},rt=['GHI'],len_={'GI':'6'},call={'HGI':'50°','GIH':'r:①40°'},w=140)),
   step(2,'向きをそろえて並べる','',pair('0,1.286 0,0 1.532,0','DEF','GHI',tick={'DF':1},ang={'F':'1o'},rt='E',w=100)+corr('DEF','GHI'))),
  miss('× △ABCと△JKLも合同（7と25°が同じだから）\n→ △ABCの7は[[斜辺]]、△JKLの7は[[斜辺ではない]]（斜辺はKL）。だから合同ではない。'),
  f=fig('A 1.2,2.57;B 0,0;C 1.2,0;D 3,1.74;E 3,0;F 5.07,0;G 6.4,1.75;H 7.23,.77;I 8.4,1.75;J 9.8,1.9;K 8.95,.1;L 13.2,.3',['ABC','DEF','GHI'],['JK','KL','JL'],len_={'AB':'7','DF':'6','GI':'6','JL':'-7'},call={'BAC':'@30,20:25°','EFD':'@-6,28:40°','HGI':'@-30,8:50°','KLJ':'@-18,26:25°'},rt=['ACB','DEF','GHI','KJL'],w=560),wide=True),
 brow(BU),lead('(1) 次の図で、合同な直角三角形はどれとどれか。記号≡を使って表しなさい。また、そのときに使った合同条件を書きなさい。ただし、同じ印をつけた角は等しいとする。'),
 two(rq('(1)①','△ABD≡△CBD<br>'+J1,fig(KT,['ABD','CBD'],ang={'ABD':'1o','DBC':'1o'},rt=['BAD','BCD'],w=150,h=125),pair('1.547,1.005 0,0 2.2,0','ABD','CBD',tick={'BD':'9g'},ang={'B':'1o'},rt='A',w=100),'ABD','CBD','斜辺は直角Aの向かいの[[BD（共通）]]'),
  rq('(1)②','△ABD≡△CDB<br>'+J1,fig('A 0,1.4;B 0,0;C 2.2,0;D 2.2,1.4',['ABCD'],['BD'],ang={'ABD':'1o','CDB':'1o'},rt=['BAD','BCD'],w=150,h=125),pair('0,1.4 0,0 2.2,1.4','ABD','CDB',tick={'BD':'9g'},ang={'B':'1o'},rt='A',w=100),'ABD','CDB','斜辺は直角Aの向かいの[[BD（共通）]]')),
 q('(2)','右の図で、線分ABとCDの交点をEとする。DE＝BE、∠A＝∠C＝90° のとき、合同な直角三角形はどれとどれか。記号≡を使って表しなさい。また、そのときに使った合同条件を書きなさい。','△ADE≡△CBE　　'+J1,
  two(step(1,'印をつける','',fig(BT,['ADE','CBE'],fill={'ADE':'y','CBE':'b'},tick={'DE':1,'BE':1},ang={'AED':'1o','CEB':'1o'},rt=['DAE','BCE'],w=170,h=120)+'<div class="nt">DE、BE は直角の向かい＝斜辺。<br>∠AED＝∠CEB は対頂角で等しい</div>'),
   step(2,'向きをそろえて並べる','',pair(' '.join([BT.split(';')[2].split()[1],'0,0',BT.split(';')[4].split()[1]]),'ADE','CBE',tick={'DE':1},ang={'E':'1o'},rt='A',w=112)+corr('ADE','CBE'))),f=fig(BT,['ADE','CBE'],rt=['DAE','BCE'],w=165,h=100)))
P67='A 1.63,0;C 3.2,0;D 3.2,0.9;B 1.63,-.9'
P67=';'.join(['A 0,0','C 2,0','D 2,1.1','B 0,-1.1'])
sec(67,'直角三角形の合同条件②','p.147',use('直角三角形では、[[斜辺と他の1辺]]がそれぞれ等しければ合同。\n（Section 66 の [[斜辺と1つの鋭角]] とあわせて2つだけ。斜辺＝直角の向かい側の辺）',t='覚えよう'),brow(S1),lead('次の2つの直角三角形が合同であることを、記号≡を使って表しなさい。また、そのときに使った合同条件を書きなさい。'),
 two(rq('(1)','△ABC≡△FDE<br>'+J2,fig('A 1.5,2;B 0,0;C 1.5,0;D 2.6,1.5;E 2.6,0;F 4.6,0',['ABC','DEF'],len_={'AB':'5','AC':'4','DF':'5','EF':'4'},rt=['ACB','DEF'],w=205,h=120),pair('1.5,2 0,0 1.5,0','ABC','FDE',tick={'AB':1,'AC':2},rt='C',w=90),'ABC','FDE','斜辺5どうし、他の1辺4どうし'),
  rq('(2)','△ABC≡△DFE<br>'+J2,fig('A 2.24,2;B 0,0;C 2.24,0;D 3.6,2;E 3.6,0;F 5.84,0',['ABC','DEF'],len_={'AB':'3','AC':'2','DF':'3','DE':'2'},rt=['ACB','DEF'],w=210,h=120),pair('2.24,2 0,0 2.24,0','ABC','DFE',tick={'AB':1,'AC':2},rt='C',w=96),'ABC','DFE','斜辺3どうし、他の1辺2どうし')),
 brow(S2),
 q('','右の図で、合同な直角三角形はどれとどれか。記号≡を使って表しなさい。また、そのときに使った合同条件を書きなさい。','△ABC≡△LKJ　　'+J2,
  why('まず、直角の向かい側（斜辺）の長さをくらべる。△ABCと△JKLは斜辺がどちらも7。'),
  two(step(1,'向きをそろえて並べる','',pair('1.96,2 0,0 1.96,0','ABC','LKJ',tick={'AB':1,'AC':2},rt='C',w=105,len_={'AB':'7','AC':'5'})+corr('ABC','LKJ')),
   miss('× △DEFと△GHIも合同（6と60°が同じだから）\n→ △DEFの6は[[斜辺]]。△GHIの6（GH）は[[斜辺ではない]]（斜辺はGI）。だから合同ではない。'),g='1fr 1fr'),
  f=fig('A 1.96,2;B 0,0;C 1.96,0;D 3.5,1.5;E 3.5,.3;F 5.58,.3;G 6.5,2;H 8.1,.2;I 9.05,1.05;J 11.2,1.9;K 9.8,.2;L 12.9,.2',['ABC','DEF','GHI','JKL'],len_={'AB':'7','AC':'5','DF':'6','GH':'6','JL':'5','KL':'7'},call={'EDF':'@18,-26:60°','GIH':'@6,-40:60°'},rt=['ACB','DEF','GHI','KJL'],w=540),wide=True),
 brow(BU),lead('(1) 次の図で、合同な直角三角形はどれとどれか。記号≡を使って表しなさい。また、そのときに使った合同条件を書きなさい。ただし、同じ印をつけた辺は等しいとする。'),
 two(rq('(1)①','△ABD≡△CBD<br>'+J2,fig(KT,['ABD','CBD'],tick={'AB':2,'CB':2},rt=['BAD','BCD'],w=150,h=125),pair('1.547,1.005 0,0 2.2,0','ABD','CBD',tick={'BD':'9g','AB':2},rt='A',w=100),'ABD','CBD','斜辺は[[BD（共通）]]、他の1辺はABとCB'),
  rq('(1)②','△ABC≡△CDA<br>'+J2,fig(P67,['ABC','ACD'],tick={'AD':2,'BC':2},rt=['BAC','ACD'],w=140,h=135),pair('0,0 0,-1.1 2,0','ABC','CDA',tick={'CA':'9g','BC':2},rt='A',w=100),'ABC','CDA','斜辺はBCとDA、他の1辺は[[AC（共通）]]')),
 q('(2)','右の2つの直角三角形で、AB＝DE、∠C＝∠F＝90° である。あと1つどんな条件があれば、△ABC≡△DEF といえるか。その条件を1つ書きなさい。','AC＝DF（BC＝EF、∠A＝∠D、∠B＝∠E でも正解。どれか1つ書く）',
  step(1,'斜辺が等しいので、あと1つは「他の1辺」か「1つの鋭角」','',pair('1.5,1.4 0,0 1.5,0','ABC','DEF',tick={'AB':2,'AC':'1g'},rt='C',w=104)+'<div style="padding:0 8px">または</div>'+pair('1.5,1.4 0,0 1.5,0','ABC','DEF',tick={'AB':2},ang={'B':'1o'},rt='C',w=104)),
  f=fig('A 1.5,1.4;B 0,0;C 1.5,0;D 3.5,1.4;E 2,0;F 3.5,0',['ABC','DEF'],tick={'AB':2,'DE':2},rt=['ACB','DFE'],w=200,h=100)))
# 68
Q1='A 1,2;B 0,0;C 2,0;D 1,0'
t=math.radians(25);ob=1.9;pb=ob*math.tan(t);ax,ay=ob*math.cos(2*t),ob*math.sin(2*t)
Q2=f'O 0,0;B {ob},0;P {ob},{pb:.3f};A {ax:.3f},{ay:.3f};X {ax*1.55:.3f},{ay*1.55:.3f};Y {ob*1.5},0;Z {ob*1.35:.3f},{pb*1.35:.3f}'
# iso with feet
def feet():
    A=(1,2.3);B=(0,0);M=(1,0);L=math.hypot(1,2.3);u=(1/L,2.3/L);d=u[0];D=(u[0]*d,u[1]*d)
    return f'A 1,2.3;B 0,0;C 2,0;M 1,0;D {D[0]:.3f},{D[1]:.3f};E {2-D[0]:.3f},{D[1]:.3f}'
Q3=feet()
def q4():
    th=math.radians(40);a=2.3;A=(a*math.cos(th),a*math.sin(th));C=a/math.cos(th);e=a*math.tan(th/2)
    return f'A {A[0]:.3f},{A[1]:.3f};B 0,0;C {C:.3f},0;D {a},0;E {a},{e:.3f}'
Q4=q4()
sec(68,'直角三角形の合同条件を使った証明','p.149',use('90°があったら、直角の向かい側の[[斜辺]]をさがす。\n① 斜辺と[[1つの鋭角]]が等しい　② 斜辺と[[他の1辺]]が等しい　のどちらかを使う。',t='使うもの'),brow(S1),
 proof('','AB＝AC の二等辺三角形ABCで、Aから辺BCに垂線ADをひく。このとき、△ABD≡△ACD であることを証明した。ア、イをうめて証明を完成させなさい。','ア 下の①〜③　イ 斜辺と他の1辺',
  dict(P=Q1,polys=['ABC'],segs=['AD'],rt=['ADC'],w=130),dict(fill={'ABD':'y','ACD':'b'},tick={'AB':1,'AC':1,'AD':'9g'},rt=['ADC','ADB']),
  PPB('1,2 0,0 1,0','ABD','ACD',tick={'AB':1,'AD':'9g'},rt='D'),'直角の向かい側の AB と AC が斜辺',
  ['AB＝AC|仮定、斜辺','∠ADB＝∠ADC＝90°|仮定、AD⊥BC','AD＝AD|共通な辺'],'①、②、③より、直角三角形の<b class="r">イ 斜辺と他の1辺</b>がそれぞれ等しいから、\n△ABD≡△ACD','③を「∠B＝∠C（二等辺三角形の底角）」にして、イ を「斜辺と1つの鋭角」としてもよい。','ABD','ACD'),
 brow(S2),
 proof('','右の図のように、∠XOYの二等分線上に点Pをとり、Pから2辺OX、OYにそれぞれ垂線PA、PBをひく。このとき、PA＝PB であることを証明しなさい。','下の証明',
  dict(P=Q2,polys=['AOP','BOP'],segs=['AX','BY','PZ'],rt=['OAP','OBP'],nolab='Z',w=150),dict(fill={'AOP':'y','BOP':'b'},ang={'AOP':'1o','BOP':'1o'},tick={'OP':'9g'}),
  PPB(f'{ob},0 0,0 {ob},{pb:.3f}','AOP','BOP',tick={'OP':'9g'},ang={'O':'1o'},rt='A',w=108),'直角の向かい側の OP が斜辺（共通）',
  ['∠PAO＝∠PBO＝90°|仮定','OP＝OP|共通な辺、斜辺','∠AOP＝∠BOP|仮定、OPは∠XOYの二等分線'],'①、②、③より、（[[直角三角形の斜辺と1つの鋭角]]がそれぞれ等しいから）\n△AOP≡△BOP\n合同な図形の対応する辺は等しいから、PA＝PB','直角三角形の条件を使うときは、[[90°]]と[[斜辺]]の両方を必ず書く。','AOP','BOP'),
 brow(BU),
 proof('(1)','右の図のように、AB＝AC の二等辺三角形ABCの辺BCの中点をMとし、Mから辺AB、ACにそれぞれ垂線MD、MEをひく。このとき、MD＝ME であることを証明しなさい。','下の証明',
  dict(P=Q3,polys=['ABC'],segs=['MD','ME'],rt=['BDM','CEM'],w=140),dict(fill={'DBM':'y','ECM':'b'},tick={'BM':1,'CM':1},ang={'DBM':'1o','ECM':'1o'},h=130),
  PPB(' '.join([Q3.split(';')[4].split()[1],'0,0','1,0']),'DBM','ECM',tick={'BM':1},ang={'B':'1o'},rt='D',w=112),'直角の向かい側の BM と CM が斜辺',
  ['∠BDM＝∠CEM＝90°|仮定','BM＝CM|仮定、Mは中点、斜辺','∠DBM＝∠ECM|二等辺三角形の底角'],'①、②、③より、（[[直角三角形の斜辺と1つの鋭角]]がそれぞれ等しいから）\n△DBM≡△ECM\n合同な図形の対応する辺は等しいから、MD＝ME','△DBMの斜辺は、直角Dの向かいの[[BM]]。\nDBやDMは斜辺ではない。','DBM','ECM'),
 proof('(2)','右の図のように、∠A＝90° の直角三角形ABCの辺BC上に AB＝BD となる点Dをとり、Dを通るBCに垂直な直線と辺ACとの交点をEとする。このとき、BEは∠ABCの二等分線であることを証明しなさい。','下の証明',
  dict(P=Q4,polys=['ABC'],segs=['BE','DE'],rt=['BAC','BDE'],w=170),dict(fill={'ABE':'y','DBE':'b'},tick={'AB':1,'DB':1,'BE':'9g'}),
  PPB('2.3,0 0,0 2.3,.837','ABE','DBE',tick={'AB':1,'BE':'9g'},rt='A',w=112),'二等分線をいう → ∠ABE＝∠DBE を示す',
  ['∠BAE＝∠BDE＝90°|仮定','BE＝BE|共通な辺、斜辺','AB＝DB|仮定'],'①、②、③より、（[[直角三角形の斜辺と他の1辺]]がそれぞれ等しいから）\n△ABE≡△DBE\n合同な図形の対応する角は等しいから、∠ABE＝∠DBE\nよって、BEは∠ABCの二等分線である。','「二等分線である」の証明\n→ [[半分の2つの角が等しい]]ことをいう。','ABE','DBE'))
# 69
PG='A .75,1.5;B 0,0;C 2.4,0;D 3.15,1.5'
PGO=PG+';O 1.575,.75'
HE=formula('平行四辺形の性質','2組の対辺（向かい合う辺）がそれぞれ**平行**な四角形を平行四辺形という。','<div style="display:flex;gap:12px;width:100%;justify-content:space-around;text-align:center">'+''.join('<div>'+x+'</div>' for x in (
 fig(PG,['ABCD'],tick={'AB':1,'DC':1,'AD':2,'BC':2},w=125,nolab='ABCD')+'<br>① <b class="r">2組の対辺</b>はそれぞれ等しい',
 fig(PG,['ABCD'],ang={'BAD':'1o','BCD':'1o','ABC':'2b','ADC':'2b'},w=125,nolab='ABCD')+'<br>② <b class="r">2組の対角</b>はそれぞれ等しい',
 fig(PGO,['ABCD'],['AC','BD'],tick={'AO':1,'OC':1,'BO':2,'OD':2},w=125,nolab='ABCDO')+'<br>③ <b class="r">対角線</b>はそれぞれの<b class="r">中点</b>で交わる'))+'</div><div class="nt">となり合う角をたすと 180°（平行線だから）</div>')
B69='A 1.2,3.3;B 0,0;C 4,0;D 5.2,3.3'
def pgr(a=8,c=7,p=3,h=4,th=70,bh=4):
    t=math.radians(th);cx,sy=math.cos(t),math.sin(t);k=lambda x,u:(x+u*cx,u*sy)
    P=dict(B=k(0,0),C=k(a,0),A=k(0,c),D=k(a,c),E=k(0,c-p),F=k(a,c-p),H=k(bh,0),G=k(bh,c),P=k(bh,c-p))
    return ';'.join(f'{n} {x:.3f},{y:.3f}' for n,(x,y) in P.items())
G1=pgr()
def pgr2(a=7,c=10,p=4,th=80):
    t=math.radians(th);cx,sy=math.cos(t),math.sin(t);k=lambda x,u:(x+u*cx,u*sy)
    P=dict(B=k(0,0),C=k(a,0),A=k(0,c),D=k(a,c),E=k(0,c-p),F=k(a,c-p))
    return ';'.join(f'{n} {x:.3f},{y:.3f}' for n,(x,y) in P.items())
G2=pgr2()
SH='A .35,1.6;B 0,0;C 3,0;D 3.35,1.6'
def sq(no,P,kw,ans,body,kw2,w=160,segs=(),tx=''): return q(no,tx,ans,step(1,'どの性質か見て、計算する',body,fig(P,['ABCD'],segs,w=w-12,h=125,**kw2)),f=fig(P,['ABCD'],segs,w=w,h=110,**kw))
X4='A 0,1.3;B .9,0;C 3.4,0;D 2.5,1.3;O 1.7,.65'
sec(69,'平行四辺形の性質','p.151',HE,brow(S1),lead('次の図で、四角形ABCDは平行四辺形である。x、yの値を求めなさい。'),
 two(sq('(1)',SH,dict(len_={'AB':'x','CD':'5'},call={'ABC':'80°','ADC':'y°'}),'x＝5、y＝80','x：ABの対辺はDC\n　x＝[[5]]\ny：∠Dの対角は∠B\n　y＝[[80]]',dict(hl={'AB':'r','DC':'r'},ang={'ABC':'1o','ADC':'1o'},len_={'AB':'r:x＝5','CD':'r:5'},call={'ABC':'o:80°','ADC':'o:y＝80'})),
  sq('(2)',PGO,dict(len_={'AO':'=x','OD':'=y','OB':'=5','OC':'=3'}),'x＝3、y＝5','対角線は中点で交わる。\nOA＝OC → x＝[[3]]\nOD＝OB → y＝[[5]]',dict(tick={'AO':1,'OC':1,'BO':2,'OD':2},hl={'AO':'r','OC':'r','BO':'b','OD':'b'},len_={'AO':'r:=3','OC':'r:=3','OB':'b:=5','OD':'b:=5'}),segs=['AC','BD'])),
 brow(S2),lead('次の図で、四角形ABCDは平行四辺形である。x、yの値を求めなさい。'),
 two(sq('(1)',PG,dict(len_={'AD':'x','AB':'y','CD':'4','BC':'6'}),'x＝6、y＝4','ADの対辺はBC\n　x＝[[6]]\nABの対辺はDC\n　y＝[[4]]',dict(hl={'AD':'r','BC':'r','AB':'b','DC':'b'},len_={'AD':'r:x＝6','AB':'b:4','CD':'b:4','BC':'r:6'})),
  sq('(2)',PG,dict(call={'BAD':'x°','ABC':'y°','BCD':'110°'}),'x＝110、y＝70','① ∠A＝∠C（対角）\n　x＝[[110]]\n② ∠B＋∠C＝180°\n　y＝180−110\n　　＝[[70]]',dict(ang={'BAD':'1o','BCD':'1o','ABC':'2b'},call={'BAD':'o:①x＝110','BCD':'o:110°','ABC':'b:②y＝70'}))),
 two(sq('(3)',SH,dict(len_={'AB':'5','CD':'x','AD':'7'},call={'BAD':'y°','ADC':'80°'}),'x＝5、y＝100','① DCの対辺はAB\n　x＝[[5]]\n② ∠A＋∠D＝180°\n　y＝180−80\n　　＝[[100]]',dict(hl={'AB':'r','DC':'r'},len_={'AB':'r:5','CD':'r:①5'},ang={'BAD':'1o','ADC':'2b'},call={'BAD':'o:②y＝100','ADC':'b:80°'})),
  sq('(4)',X4,dict(len_={'AO':'=x','OB':'=3'}),'x＝5、y＝6','AOはACの半分\n　x＝{{10|2}}＝[[5]]\nBDはBOの2倍\n　y＝3×2＝[[6]]',dict(tick={'AO':1,'OC':1,'BO':2,'OD':2},hl={'AO':'r','OC':'r','BO':'b','OD':'b'},len_={'AO':'r:=5','OC':'r:=5','OB':'b:=3','OD':'b:=3',}),segs=['AC','BD'],w=190,tx='AC＝10、BD＝y')),
 brow(BU),lead('次の図で、四角形ABCDは平行四辺形である。AB∥GH、AD∥EF のとき、x、y、a、bの値を求めなさい。<br><<解説では、EFとGHの交点をPとする。平行な線で分けられた小さい四角形も、すべて平行四辺形。>>'),
 q('(1)','','x＝4、y＝4、a＝110、b＝70',
  two(step(1,'x（PF）を求める','PF＝HC\nHC＝BC−BH\n　＝8−4＝4\nx＝[[4]]',fig(G1,['ABCD'],['EF','GH'],fill={'PHCF':'y'},hl={'PF':'r','HC':'r'},len_={'AD':'^8','BH':'4','HC':'r:4'},w=165)),
   step(2,'y（PH）を求める','PH＝EB\nEB＝AB−AE\nAE＝DF＝3\nEB＝7−3＝4\ny＝[[4]]',fig(G1,['ABCD'],['EF','GH'],fill={'EBHP':'b'},hl={'PH':'r','EB':'r'},len_={'AE':'g:3','EB':'r:4','DF':'g:3'},w=165))),
  two(step(3,'a を求める','四角形AEPGは平行四辺形。\n対角は等しいから\n∠EPG＝∠A\na＝[[110]]',fig(G1,['ABCD'],['EF','GH'],fill={'AEPG':'g'},lab={'P':(13,11)},call={'DAB':'o:@-44,-14:110°','GPE':'r:@-46,30:a＝110'},ang={'DAB':'1o','GPE':'1o'},w=165)),
   step(4,'b を求める','① ∠A＋∠B＝180°\n　∠B＝180°−110°＝70°\n② AB∥GH の同位角\n　∠PHC＝∠B\nb＝[[70]]',fig(G1,['ABCD'],['EF','GH'],hl={'AB':'p','GH':'p'},call={'DAB':'110°','ABC':'b:①70°','PHC':'r:②b＝70'},ang={'ABC':'1b','PHC':'1b'},w=165))),
  f=fig(G1,['ABCD'],['EF','GH'],len_={'AD':'^8','AB':'^7','DF':'3','BH':'4','PF':'x','PH':'-y'},call={'DAB':'110°','GPE':'a°','PHC':'@26,-22:b°'},nolab='P',lab={'G':(9,11),'H':(9,12)},w=210)),
 q('(2)','','x＝7、y＝6、a＝80、b＝100',
  three(step(1,'x と y','x＝BC＝AD＝[[7]]\nDF＝AE＝4\ny＝DC−DF\n　＝10−4＝[[6]]',fig(G2,['ABCD'],['EF'],hl={'AD':'r','BC':'r'},len_={'AD':'r:7','BC':'r:7','DF':'g:4','FC':'b:6','AE':'g:4'},w=130,h=150)),
   step(2,'a','∠B＝∠D（対角）\na＝[[80]]',fig(G2,['ABCD'],['EF'],call={'ADC':'o:80°','ABC':'r:a＝80'},ang={'ADC':'1o','ABC':'1o'},w=130,h=150)),
   step(3,'b','四角形AEFDは\n平行四辺形。\n∠D＋∠DFE＝180°\nb＝180−80＝[[100]]',fig(G2,['ABCD'],['EF'],fill={'AEFD':'y'},call={'ADC':'o:80°','DFE':'r:b＝100'},ang={'ADC':'1o','DFE':'1r'},w=130,h=150))),
  f=fig(G2,['ABCD'],['EF'],len_={'AD':'7','AE':'4','DC':'^10','FC':'-y','BC':'x'},call={'ADC':'80°','ABC':'a°','DFE':'b°'},w=150,h=150)))
# 70
V1='A .8,1.6;B 0,0;C 2.4,0;D 3.2,1.6;E 1,0;F 2.2,1.6'
V2='A .8,1.6;B 0,0;C 2.4,0;D 3.2,1.6;E .4,.8;F 1.2,0;G 2.8,.8;H 2,1.6'
def v3():
    A,B,Cc,D=(.8,1.6),(0,0),(2.4,0),(3.2,1.6);L=3.2**2+1.6**2
    t=(A[0]*3.2+A[1]*1.6)/L;u=1-t
    return f'A .8,1.6;B 0,0;C 2.4,0;D 3.2,1.6;E {3.2*t:.3f},{1.6*t:.3f};F {3.2*u:.3f},{1.6*u:.3f}'
V3=v3()
V4='A .8,1.6;B 0,0;C 2.4,0;D 3.2,1.6;O 1.6,.8;E .85,.425;F 2.35,1.175'
sec(70,'平行四辺形の性質の利用','p.153',use('平行四辺形では　① [[2組の対辺]]が等しい　② [[2組の対角]]が等しい　③ [[対角線]]は中点で交わる',t='使うもの'),brow(S1),
 proof('','平行四辺形ABCDで、辺BC、AD上にそれぞれ点E、Fを ∠BAE＝∠DCF となるようにとる。このとき、△ABE≡△CDF であることを証明した。ア、イをうめて証明を完成させなさい。','ア 下の①〜③　イ 1組の辺とその両端の角',
  dict(P=V1,polys=['ABCD'],segs=['AE','CF'],w=170),dict(fill={'ABE':'y','CDF':'b'},tick={'AB':1,'CD':1},ang={'BAE':'1o','DCF':'1o','ABE':'2b','CDF':'2b'}),
  PPB('.8,1.6 0,0 1,0','ABE','CDF',tick={'AB':1},ang={'A':'1o','B':'2b'}),'平行四辺形の対辺・対角に印をつける',
  ['∠BAE＝∠DCF|仮定','AB＝CD|平行四辺形の対辺','∠ABE＝∠CDF|平行四辺形の対角'],'①、②、③より、<b class="r">イ 1組の辺とその両端の角</b>がそれぞれ等しいから、\n△ABE≡△CDF','「平行四辺形」と書いてあったら、[[対辺・対角・対角線]]が使える合図。','ABE','CDF'),
 brow(S2),
 proof('','平行四辺形ABCDで、辺AB、BC、CD、DAの中点をそれぞれE、F、G、Hとする。このとき、EH＝GF であることを証明しなさい。','下の証明',
  dict(P=V2,polys=['ABCD'],segs=['EH','FG'],w=170),dict(fill={'AEH':'y','CGF':'b'},tick={'AE':1,'CG':1,'AH':2,'CF':2},ang={'EAH':'1o','GCF':'1o'}),
  PPB('.8,1.6 .4,.8 2,1.6','AEH','CGF',tick={'AE':1,'AH':2},ang={'A':'1o'}),'等しい対辺の「半分」どうしも等しい',
  ['*AE＝'+fr(1,2)+'AB、CG＝'+fr(1,2)+'CD|仮定、中点','*AB＝CD だから|平行四辺形の対辺','AE＝CG|','*AH＝'+fr(1,2)+'AD、CF＝'+fr(1,2)+'CB|仮定、中点','*AD＝CB だから|平行四辺形の対辺','AH＝CF|','∠EAH＝∠GCF|平行四辺形の対角'],'①、②、③より、（[[2組の辺とその間の角]]がそれぞれ等しいから）△AEH≡△CGF\n合同な図形の対応する辺は等しいから、EH＝GF','× いきなり AE＝CG と書く\n→ 〇 「中点」と「対辺」の[[2つの理由]]を書く','AEH','CGF'),
 brow(BU),
 proof('(1)','平行四辺形ABCDで、頂点A、Cから対角線BDにそれぞれ垂線AE、CFをひく。このとき、BE＝DF であることを証明しなさい。','下の証明',
  dict(P=V3,polys=['ABCD'],segs=['BD','AE','CF'],rt=['AED','CFB'],w=170),dict(fill={'ABE':'y','CDF':'b'},tick={'AB':1,'CD':1},ang={'ABE':'1o','CDF':'1o'},rt=['AEB','CFD']),
  PPB(' '.join(['.8,1.6','0,0',V3.split(';')[4].split()[1]]),'ABE','CDF',tick={'AB':1},ang={'B':'1o'},rt='E'),'直角の向かい側の AB と CD が斜辺',
  ['∠AEB＝∠CFD＝90°|仮定','AB＝CD|平行四辺形の対辺、斜辺','∠ABE＝∠CDF|AB∥DC の錯角'],'①、②、③より、（[[直角三角形の斜辺と1つの鋭角]]がそれぞれ等しいから）\n△ABE≡△CDF\n合同な図形の対応する辺は等しいから、BE＝DF','× ∠ABE＝∠CDF を「対角」と書く\n→ 〇 対角線で切った角なので[[錯角]]','ABE','CDF'),
 proof('(2)','平行四辺形ABCDで、対角線AC、BDの交点をOとし、BD上に OE＝OF となる点E、Fをとる。このとき、AE＝CF であることを証明しなさい。','下の証明',
  dict(P=V4,polys=['ABCD'],segs=['AC','BD','AE','CF'],w=170),dict(fill={'AEO':'y','CFO':'b'},tick={'AO':1,'CO':1,'EO':2,'FO':2},ang={'AOE':'1o','COF':'1o'}),
  PPB('.8,1.6 .85,.425 1.6,.8','AEO','CFO',tick={'AO':1,'EO':2},ang={'O':'1o'},w=100),'AE、CF が入った △AEO と △CFO',
  ['OE＝OF|仮定','OA＝OC|平行四辺形の対角線は中点で交わる','∠AOE＝∠COF|対頂角'],'①、②、③より、（[[2組の辺とその間の角]]がそれぞれ等しいから）\n△AEO≡△CFO\n合同な図形の対応する辺は等しいから、AE＝CF','交点Oがあったら\n→ [[OA＝OC、OB＝OD]] と[[対頂角]]をさがす。','AEO','CFO'))
