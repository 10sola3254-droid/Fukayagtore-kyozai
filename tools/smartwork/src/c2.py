from lib import *
S1,S2,BU='STEP1','STEP2','Brush Up'
ISO=formula('二等辺三角形の底角','2つの辺が等しい三角形を**二等辺三角形**という。\n[[二等辺三角形の底角（下の2つの角）は等しい。]]\nまた、三角形の内角の和は[[180°]]。',
 fig('A 1,1.9;B 0,0;C 2,0',['ABC'],tick={'AB':1,'AC':1},ang={'ABC':'1o','ACB':'1o'},call={'BAC':'@50,-6:頂角','ABC':'@-34,-18:o:底角','ACB':'@34,-18:o:底角'},w=120))
def iso(a):  # apex angle deg
    import math
    t=math.radians(a/2);return (0,0),(math.sin(t),math.cos(t))
def tri(a,flip=False,ext=''):
    import math
    t=math.radians(a/2);x,y=math.sin(t)*3,math.cos(t)*3
    return f'A {x:.3f},{y:.3f};B 0,0;C {2*x:.3f},0'
def ang_q(no,P,polys,given,found,steps,ans,segs=(),w=128,ms='',tick=True,h=112,text='',AB=('AB','AC')):
    if MODE['ez']: return __import__('ez').ang_q(no,P,polys,given,found,steps,ans,segs,w,ms,tick,h,text,AB)
    tk={AB[0]:1,AB[1]:1} if tick else {}
    f1=fig(P,polys,segs,call={**given,**{k:v for k,v in found.items() if v.startswith('x:')}} if 0 else given,w=w,h=h,nolab=[p for p in 'XY' if p in P])
    f2=fig(P,polys,segs,tick=tk,call={**given,**found},ang={k:'1'+(v[0] if v[1]==':' else 'k') for k,v in {**given,**found}.items()},w=w,h=h+6,nolab=[p for p in 'XY' if p in P])
    return q(no,text,ans,step(1,'わかった順に角を書きこむ',steps,f2),f=f1)
sec(61,'二等辺三角形の性質','p.135',ISO,
 use('① AB＝AC → 等しい2つの底角をさがす（**辺ABと辺ACではさんだ角Aが頂角**。BとCが底角）\n② 内角の和180°を使って残りの角を出す'),
 brow(S1),lead('次の図で、AB＝AC のとき、∠xの大きさを求めなさい。'),
 two(ang_q('(1)',tri(40),['ABC'],{'ABC':'70°','BAC':'x'},{'ACB':'b:①70°','BAC':'r:②x＝40°'},'① ∠C＝∠B＝70°\n<<二等辺三角形の底角>>\n② ∠x＝180°−70°−70°\n　　＝[[40°]]','∠x＝40°'),
  ang_q('(2)',tri(80),['ABC'],{'BAC':'80°','ABC':'x'},{'ACB':'b:②50°','ABC':'r:②x＝50°'},'① 180°−80°＝100°\n<<底角2つ分>>\n② ∠x＝{{100°|2}}\n　　＝[[50°]]','∠x＝50°')),
 brow(S2),lead('次の図で、AB＝AC のとき、∠xの大きさを求めなさい。'),
 two(ang_q('(1)',tri(50),['ABC'],{'ABC':'65°','BAC':'x'},{'ACB':'b:①65°','BAC':'r:②x＝50°'},'① ∠C＝∠B＝65°\n<<二等辺三角形の底角>>\n② ∠x＝180°−65°−65°\n　　＝[[50°]]','∠x＝50°'),
  ang_q('(2)',tri(46),['ABC'],{'BAC':'46°','ACB':'x'},{'ABC':'b:②67°','ACB':'r:②x＝67°'},'① 180°−46°＝134°\n<<底角2つ分>>\n② ∠x＝{{134°|2}}\n　　＝[[67°]]','∠x＝67°')),
 two(ang_q('(3)',tri(80)+';X 6.2,0',['ABC'],{'ABC':'50°','ACX':'x'},{'ACB':'b:①50°','ACX':'r:②x＝130°'},'① ∠ACB＝∠B＝50°\n<<二等辺三角形の底角>>\n② ∠x＝180°−50°\n<<一直線は180°>>\n　　＝[[130°]]','∠x＝130°',segs=['CX']),
  ang_q('(4)',tri(40)+';X 1.35,3.7',['ABC'],{'XAC':'140°','ABC':'x'},{'BAC':'b:①40°','ABC':'r:③x＝70°'},'① ∠BAC＝180°−140°\n　　＝40°<<（一直線）>>\n② 180°−40°＝140°\n<<底角2つ分>>\n③ ∠x＝{{140°|2}}\n　　＝[[70°]]','∠x＝70°',segs=['AX'])),
 brow(BU),lead('次の図で、AB＝AC のとき、∠xの大きさを求めなさい。　<<図が回っていても、[[Aが頂角、BとCが底角]]。>>'),
 two(ang_q('(1)','A 0,0;B 3,0;C 2.427,1.763',['ABC'],{'BAC':'36°','ACB':'x'},{'ABC':'b:②72°','ACB':'r:②x＝72°'},'① 180°−36°＝144°\n<<底角（BとC）2つ分>>\n② ∠x＝{{144°|2}}\n　　＝[[72°]]','∠x＝72°'),
  ang_q('(2)','A 0,0;B 2,0;C -1,1.732',['ABC'],{'ABC':'30°','BAC':'x'},{'ACB':'b:①30°','BAC':'r:②x＝120°'},'① ∠C＝∠B＝30°\n<<二等辺三角形の底角>>\n② ∠x＝180°−30°−30°\n　　＝[[120°]]','∠x＝120°')),
 two(ang_q('(3)','A 1.732,1;B 0,0;C 3.464,0;X 4.3,0',['ABC'],{'ACX':'150°','BAC':'x'},{'ACB':'b:①30°','ABC':'b:②30°','BAC':'r:③x＝120°'},'① ∠ACB＝180°−150°\n　　＝30°<<（一直線）>>\n② ∠B＝30°<<（底角）>>\n③ ∠x＝180°−30°−30°\n　　＝[[120°]]','∠x＝120°',segs=['CX'],w=165),
  ang_q('(4)',tri(50)+';X 1.5,3.25;Y -1,0',['ABC'],{'XAC':'130°','ABY':'x'},{'BAC':'b:①50°','ABC':'b:②65°','ABY':'r:③x＝115°'},'① ∠BAC＝180°−130°\n　　＝50°\n② ∠ABC＝{{180°−50°|2}}\n　　＝{{130°|2}}＝65°\n③ ∠x＝180°−65°\n　　＝[[115°]]','∠x＝115°',segs=['AX','BY'],w=150)),
 miss('× (1)で「下にあるAとBが底角」と考える → 〇 AB＝AC だから、[[底角はBとC]]。図の向きでなく、等しい辺で決める。'))
# 62
I1='A 1.25,2.6;B 0,0;C 2.5,0;D .75,1.56;E 1.75,1.56'
I2='A 1.25,2.6;B 0,0;C 2.5,0;M 1.25,0;D .7,1.456;E 1.8,1.456'
I3='A 1.5,1.75;B 0,0;C 3,0;D 1,0;E 2,0'
I4='A 1.3,2.6;B .5,1;C 2.1,1;D .1,.2;E 2.5,.2'
sec(62,'二等辺三角形の性質の利用','p.137',use('AB＝AC の二等辺三角形では、[[底角 ∠B＝∠C]]。',t='使うもの'),brow(S1),
 proof('','AB＝AC の二等辺三角形ABCの辺AB、AC上に AD＝AE となるように点D、Eをそれぞれとる。このとき、△ABE≡△ACD であることを証明した。ア、イをうめて証明を完成させなさい。','ア 下の①〜③　イ 2組の辺とその間の角',
  dict(P=I1,polys=['ABC'],segs=['BE','CD'],w=140),dict(fill={'ABE':'y','ACD':'b'},tick={'AD':1,'AE':1,'AB':'2','AC':'2'},ang={'BAC':'1o'}),
  PPB('1.25,2.6 0,0 1.75,1.56','ABE','ACD',tick={'AB':2,'AE':1},ang={'A':'1o'}),'∠Aは両方の三角形に入っている',
  ['AB＝AC|仮定','AE＝AD|仮定','∠BAE＝∠CAD|共通な角'],'①、②、③より、<b class="r">イ 2組の辺とその間の角</b>がそれぞれ等しいから、\n△ABE≡△ACD','重なった三角形は、[[1つずつ取り出して]]並べる。','ABE','ACD'),
 brow(S2),
 proof('','AB＝AC の二等辺三角形ABCの辺BC上に中点Mをとり、辺AB、AC上に ∠BMD＝∠CME となる点D、Eをそれぞれとる。このとき、DB＝EC であることを証明しなさい。','下の証明',
  dict(P=I2,polys=['ABC'],segs=['DM','EM'],w=140),dict(fill={'DBM':'y','ECM':'b'},tick={'BM':1,'CM':1},ang={'DBM':'1o','ECM':'1o','BMD':'2b','CME':'2b'}),
  PPB('.7,1.456 0,0 1.25,0','DBM','ECM',tick={'BM':1},ang={'B':'1o','M':'2b'},w=104),'DB、EC が入った △DBM と △ECM',
  ['BM＝CM|仮定、Mは中点','∠BMD＝∠CME|仮定','∠DBM＝∠ECM|二等辺三角形の底角'],'①、②、③より、（[[1組の辺とその両端の角]]がそれぞれ等しいから）\n△DBM≡△ECM\n合同な図形の対応する辺は等しいから、DB＝EC','AB＝AC を見たら、すぐに[[∠B＝∠C]]（底角）に印をつける。','DBM','ECM'),
 brow(BU),
 proof('(1)','AB＝AC の二等辺三角形ABCの辺BC上に、∠BAD＝∠CAE となる点D、Eをとる。このとき、AD＝AE であることを証明しなさい。','下の証明',
  dict(P=I3,polys=['ABC'],segs=['AD','AE'],w=165),dict(fill={'ABD':'y','ACE':'b'},tick={'AB':1,'AC':1},ang={'ABC':'1o','ACB':'1o','BAD':'2b','CAE':'2b'}),
  PPB('1.5,1.75 0,0 1,0','ABD','ACE',tick={'AB':1},ang={'B':'1o','A':'2b'}),'AD、AE が入った △ABD と △ACE',
  ['AB＝AC|仮定','∠BAD＝∠CAE|仮定','∠ABD＝∠ACE|二等辺三角形の底角'],'①、②、③より、（[[1組の辺とその両端の角]]がそれぞれ等しいから）\n△ABD≡△ACE\n合同な図形の対応する辺は等しいから、AD＝AE','辺ABの両はしは A と B。\n∠A側と∠B側の角が等しいから「両端の角」が使える。','ABD','ACE'),
 proof('(2)','AB＝AC の二等辺三角形ABCの辺AB、ACの延長上に、BD＝CE となる点D、Eをそれぞれとる。このとき、DC＝EB であることを証明しなさい。','下の証明',
  dict(P=I4,polys=['ABC'],segs=['BD','CE','DC','EB'],w=140),dict(fill={'ADC':'y','AEB':'b'},tick={'AB':1,'AC':1,'BD':2,'CE':2},ang={'BAC':'1o'}),
  PPB('1.3,2.6 .1,.2 2.1,1','ADC','AEB',tick={'AD':3,'AC':1},ang={'A':'1o'}),'AD＝AB＋BD、AE＝AC＋CE',
  ['AC＝AB|仮定','*AD＝AB＋BD、AE＝AC＋CE|','*AB＝AC、BD＝CE だから|仮定','AD＝AE|','∠DAC＝∠EAB|共通な角'],'①、②、③より、（[[2組の辺とその間の角]]がそれぞれ等しいから）\n△ADC≡△AEB\n合同な図形の対応する辺は等しいから、DC＝EB','× BD＝CE をそのまま使う\n→ 〇 △ADCの辺は[[AD]]。ABとBDを[[たして]]から使う（②の三本線）','ADC','AEB'))
# 63
KOZ=formula('二等辺三角形になるための条件','[[2つの角が等しい三角形は、二等辺三角形である。]]\n等しい辺の見つけ方：**等しい角の向かい側の辺**どうしが等しい。\n（右の図：∠Bの向かいは AC、∠Cの向かいは AB → AB＝AC）',
 fig('A 1,1.7;B 0,0;C 2,0',['ABC'],ang={'ABC':'1o','ACB':'1o'},hl={'AB':'r','AC':'r'},w=110))
D63='B 0,0;C 2.6,0;D 1.3,.473;A 3.296,1.199'
sec(63,'二等辺三角形になる条件','p.139',KOZ,brow(S1),lead('次の図の△ABCは二等辺三角形である。どの辺とどの辺が等しいかを答えなさい。'),
 two(q('(1)','','AB＝AC',step(1,'等しい角の向かい側を見る','∠B＝∠C＝65°\n∠Bの向かい → AC\n∠Cの向かい → AB',fig(tri(50),['ABC'],ang={'ABC':'1o','ACB':'1o'},hl={'AB':'r','AC':'r'},w=120,h=105)),f=fig(tri(50),['ABC'],call={'ABC':'65°','ACB':'65°'},w=130,h=95)),
  q('(2)','','AC＝BC',step(1,'等しい角の向かい側を見る','∠A＝∠B＝72°\n∠Aの向かい → BC\n∠Bの向かい → AC',fig('A .927,2.853;B 0,0;C 4.854,0',['ABC'],ang={'BAC':'1o','ABC':'1o'},hl={'BC':'r','AC':'r'},w=150,h=105)),f=fig('A .927,2.853;B 0,0;C 4.854,0',['ABC'],call={'BAC':'72°','ABC':'72°'},w=145,h=95))),
 brow(S2),lead('次の図の△ABCが二等辺三角形かどうかを調べ、二等辺三角形なら等しい辺を答えなさい。'),
 two(q('(1)','','AB＝AC の二等辺三角形',step(1,'残りの角を出して、くらべる','① ∠C＝180°−80°−50°\n　　＝50°\n∠B＝∠C\n→ 二等辺三角形\n向かいの辺 [[AB＝AC]]',fig(tri(80),['ABC'],call={'BAC':'80°','ABC':'o:50°','ACB':'o:①50°'},hl={'AB':'r','AC':'r'},w=140,h=100)),f=fig(tri(80),['ABC'],call={'BAC':'80°','ABC':'50°'},w=135,h=90)),
  q('(2)','','二等辺三角形ではない',step(1,'残りの角を出して、くらべる','① ∠C＝180°−66°−46°\n　　＝68°\n66°、46°、68°\n→ 等しい角が[[ない]]',fig('A 1.35,1.4;B 0,0;C 1.92,0',['ABC'],call={'BAC':'66°','ABC':'46°','ACB':'r:①68°'},w=135,h=100)),f=fig('A 1.35,1.4;B 0,0;C 1.92,0',['ABC'],call={'BAC':'66°','ABC':'46°'},w=130,h=90))),
 two(q('(3)','','AB＝BC の二等辺三角形',step(1,'残りの角を出して、くらべる','① ∠ACB＝180°−110°\n　　＝70°<<（一直線）>>\n∠A＝∠ACB\n→ 二等辺三角形\n∠Aの向かい → BC\n∠Cの向かい → AB',fig('A 2.298,1.928;B 0,0;C 3,0;X 4.2,0',['ABC'],['CX'],call={'BAC':'o:70°','ACX':'110°','ACB':'o:①70°'},hl={'AB':'r','BC':'r'},nolab='X',w=160,h=100)),f=fig('A 2.298,1.928;B 0,0;C 3,0;X 4.2,0',['ABC'],['CX'],call={'BAC':'70°','ACX':'110°'},nolab='X',w=150,h=90)),
  q('(4)','','AB＝BC の二等辺三角形',step(1,'残りの角を出して、くらべる','① ∠BAC＝180°−100°\n　　＝80°\n② ∠C＝180°−80°−20°\n　　＝80°\n∠A＝∠C → [[AB＝BC]]',fig('A 2.819,1.026;B 0,0;C 3,0;X 3.6,1.31',['ABC'],['AX'],call={'CAX':'@40,-2:100°','ABC':'20°','BAC':'o:①80°','ACB':'o:②80°'},hl={'AB':'r','BC':'r'},nolab='X',w=175,h=110)),f=fig('A 2.819,1.026;B 0,0;C 3,0;X 3.6,1.31',['ABC'],['AX'],call={'CAX':'@40,10:100°','ABC':'20°'},nolab='X',w=160,h=95))),
 brow(BU),
 q('(1)','右の図で、二等辺三角形である三角形をすべて答えなさい。','△DBC、△CAD',
  two(step(1,'小さい三角形 △DBC','∠DBC＝∠DCB＝20°\n→ △DBCは二等辺三角形\n（DB＝DC）',fig(D63,['ABC'],['DC'],fill={'DBC':'y'},call={'DBC':'o:20°','DCB':'o:20°'},hl={'DB':'r','DC':'r'},w=170,h=100)),
   step(2,'となりの三角形 △CAD','① ∠ADC＝20°＋20°＝40°\n<<△DBCの外角＝となり合わない\n2つの内角の和>>\n∠A＝∠ADC＝40°\n→ 二等辺三角形（CA＝CD）',fig(D63,['ABC'],['DC'],fill={'CAD':'b'},call={'DAC':'o:40°','ADC':'o:①40°'},hl={'CA':'r','CD':'r'},w=170,h=100))),
  step(3,'大きい三角形 △ABC も確かめる','∠A＝40°、∠B＝20°、∠C＝180°−40°−20°＝120° → 等しい角がない。二等辺三角形ではない。',E(fig(D63,['ABC'],fill={'ABC':'g'},call={'BAC':'40°','DBC':'20°','ACB':'r:120°'},w=190,h=100))),
  f=fig(D63,['ABC'],['DC'],call={'DBC':'20°','DCB':'20°','BAC':'40°'},w=190,h=100)),
 q('(2)','右の図のように、AB＝AC の二等辺三角形ABCの∠B、∠Cの二等分線の交点をPとする。このとき、△PBCは二等辺三角形であることを証明しなさい。','下の証明',
  two(step(1,'∠Bと∠Cを半分にする','',fig('A 1,2;B 0,0;C 2,0;P 1,.618',['ABC'],['PB','PC'],fill={'PBC':'y'},tick={'AB':1,'AC':1},ang={'ABP':'1o','PBC':'1o','ACP':'1o','PCB':'1o'},w=150,h=150)+'<div class="nt">○の角は4つとも同じ大きさになる</div>')+
   miss('二等辺三角形の証明は「2つの辺」か「[[2つの角]]」が等しいことをいう。ここでは合同はいらない。'),
   step(2,'証明のテンプレに入れる',tmpl('△PBC において、','',['*∠PBC＝'+fr(1,2)+'∠ABC|仮定、PBは∠Bの二等分線','*∠PCB＝'+fr(1,2)+'∠ACB|仮定、PCは∠Cの二等分線','*∠ABC＝∠ACB|二等辺三角形の底角'],'よって、∠PBC＝∠PCB\n（[[2つの角が等しい]]から）△PBCは二等辺三角形である。'),E(fig('A 1,2;B 0,0;C 2,0;P 1,.618',['ABC'],['PB','PC'],fill={'PBC':'y'},tick={'AB':1,'AC':1},ang={'ABP':'1o','PBC':'1o','ACP':'1o','PCB':'1o'},w=150,h=150))),g='1fr 1.5fr'),f=fig('A 1,2;B 0,0;C 2,0;P 1,.618',['ABC'],['PB','PC'],w=110,h=110)))
# 64
def nl(lo,hi,segs,marks=()):
    w=300;X=lambda v:20+(v-lo)/(hi-lo)*(w-40);o=[f'<line x1="6" y1="52" x2="{w-6}" y2="52" stroke="#222" stroke-width="1.5"/>']
    for v in range(lo,hi+1): o.append(f'<line x1="{X(v)}" y1="48" x2="{X(v)}" y2="56" stroke="#222"/><text x="{X(v)}" y="66" class="t" style="font-size:12.5px">{v}</text>')
    for i,(v,inc,c,t) in enumerate(segs):
        y=36-i*20;o.append(f'<path d="M{X(v)},50 V{y} H{w-8}" fill="none" stroke="{C[c]}" stroke-width="2.4"/><circle cx="{X(v)}" cy="50" r="4.5" fill="{C[c] if inc else "#fff"}" stroke="{C[c]}" stroke-width="2"/><text x="{X(v)+42}" y="{y-8}" class="t" font-weight="bold" fill="{C[c]}" style="font-size:12.5px;stroke:#fff;stroke-width:3;paint-order:stroke">{t}</text>')
    for v,t in marks: o.append(f'<circle cx="{X(v)}" cy="52" r="5" fill="#C00000"/><text x="{X(v)}" y="82" class="t" font-weight="bold" fill="#C00000" style="font-size:12.5px">{t}</text>')
    return f'<svg width="{w}" height="90">{"".join(o)}</svg>'
def venn(big,small,ex):
    return f'<svg width="290" height="92"><ellipse cx="145" cy="46" rx="140" ry="44" fill="#FFF6D8" stroke="#C07000" stroke-width="1.6"/><ellipse cx="88" cy="50" rx="72" ry="28" fill="#CBE3F7" stroke="#1769AA" stroke-width="1.6"/><text x="196" y="18" class="t" fill="#C07000" font-weight="bold" style="font-size:12.5px">{big}</text><text x="88" y="42" class="t" fill="#1769AA" font-weight="bold" style="font-size:12.5px">{small}</text><text x="88" y="61" class="t" style="font-size:12.5px">9、18、27</text><text x="215" y="56" class="t" fill="#C00000" font-weight="bold">{ex}</text></svg>'
def gy(no,a,b,rev,ok,body,f='',full=''):
    if MODE['ez']: return __import__('ez').gy(no,a,b,rev,ok,body,f,full)
    ar=f'<div style="display:flex;align-items:center;justify-content:center;gap:7px;font-size:13.5px;width:100%;margin:0 0 5px;line-height:1.3"><div style="text-align:center"><span style="display:inline-block;border:1.4px solid #1769AA;border-radius:4px;padding:1px 7px;background:#E8F2FB">{a}</span><br><b>↓ ならば</b><br><span style="display:inline-block;border:1.4px solid #C07000;border-radius:4px;padding:1px 7px;background:#FFF6E8">{b}</span></div><b class="r">⇅<br>入れかえる</b></div>'
    return q(no,full or f'{a} ならば、{b} である',f'逆：{rev}<br>{ok}',step(1,'逆が正しいか調べる',body,f)).replace('<div class="an">',ar+'<div class="an">',1)
sec(64,'ことがらの逆','p.141',
 formula('ことがらの逆','「**A** ならば **B**」の逆は「**B** ならば **A**」。[[仮定と結論を入れかえる]]だけ。\n正しくないことをいうには、あてはまらない例（[[反例]]）を**1つ**見つければよい。もとが正しくても、逆が正しいとは限らない。'),
 brow(S1),lead('次のことがらの逆を答えなさい。また、それが正しいかどうかも答えなさい。（STEP2、Brush Up も同じ）'),
 two(gy('(1)','x＝3','2x＝6','2x＝6 ならば、x＝3 である','正しい','2x＝6 を解く。\nx＝{{6|2}}\nx＝3\nいつでも x＝3 になる → [[正しい]]',E(__import__('ez').balstep('2x','6','両方を 2 でわる','x','3'))),
  gy('(2)','x≧3','x≧1','x≧1 ならば、x≧3 である','正しくない','',nl(0,6,[(3,1,'b','x≧3'),(1,1,'o','x≧1')],[(2,'反例 x＝2')])+'<div class="nt">x＝2 は x≧1 だが、x≧3 ではない</div>')),
 brow(S2),
 two(gy('(1)','x−5＝1','x＝6','x＝6 ならば、x−5＝1 である','正しい','x＝6 を x−5 に入れる。\n6−5＝1 → [[正しい]]',E(__import__('ez').jump(0,7,6,1,'5 もどる（−5）','x＝6','6−5＝1'))),
  gy('(2)','x＞7','x＞5','x＞5 ならば、x＞7 である','正しくない','',nl(3,9,[(7,0,'b','x＞7'),(5,0,'o','x＞5')],[(6,'反例 x＝6')])+'<div class="nt">x＝6 は x＞5 だが、x＞7 ではない</div>')),
 two(gy('(3)','xが9の倍数','xは3の倍数','xが3の倍数ならば、xは9の倍数である','正しくない','',venn('3の倍数','9の倍数','3、6 など')+'<div class="nt">反例：x＝6 は3の倍数だが、9の倍数ではない</div>'),
  gy('(4)','a＝b','a＋c＝b＋c','a＋c＝b＋c ならば、a＝b である','正しい','a＋c＝b＋c\na＋c−c＝b＋c−c　<<← 両辺からcをひく>>\na＝b → [[正しい]]',E(__import__('ez').balstep('a＋c','b＋c','両方から c をひく','a','b')))),
 brow(BU),
 two(gy('(1)','△ABCで AB＝AC','△ABCは二等辺三角形','△ABCが二等辺三角形ならば、AB＝AC である','正しくない','反例：\nAC＝BC の\n二等辺三角形では、\nAB＝AC とは\n限らない。',fig('A .5,2;B 0,0;C 2.6,0.4',['ABC'],tick={'AC':1,'BC':1},w=130,h=95)),
  gy('(2)','△ABCで ∠A＝90°','∠B＋∠C＝90°','△ABCで ∠B＋∠C＝90° ならば、∠A＝90° である','正しい','∠A＋∠B＋∠C＝180°\n∠A＝180°−(∠B＋∠C)\n　＝180°−90°\n　＝90° → [[正しい]]',fig('A .9,1.2;B 0,0;C 2.5,0',['ABC'],rt=['BAC'],ang={'ABC':'1o','ACB':'2b'},w=125,h=90))),
 two(gy('(3)','△ABC≡△DEF','AB＝DE','△ABCと△DEFで AB＝DE ならば、△ABC≡△DEF である','正しくない','反例：1辺だけ等しくても、形がちがうことがある。',fig('A .9,1.5;B 0,0;C 1.3,0;D 3.3,1.5;E 2.4,0;F 4.8,0',['ABC','DEF'],fill={'ABC':'y','DEF':'b'},tick={'AB':1,'DE':1},w=190,h=95),full='△ABCと△DEFで △ABC≡△DEF ならば、AB＝DE である'),
  gy('(4)','△ABCで ∠B＝∠C','AB＝AC','△ABCで AB＝AC ならば、∠B＝∠C である','正しい','AB＝AC の二等辺三角形の底角は等しい。\n→ ∠B＝∠C\n→ [[正しい]]',fig('A 1,1.8;B 0,0;C 2,0',['ABC'],tick={'AB':1,'AC':1},ang={'ABC':'1o','ACB':'1o'},w=110,h=95))))
# 65
import math
h3=math.sqrt(3)
E1=f'A 1,{h3:.3f};B 0,0;C 2,0;D 3.2,0;E 1.5,{h3/2:.3f}'
dx=2*math.tan(math.radians(20))  # compute D for BAD=20: 
# law of sines in ABD: BD/sin20 = AB/sin100
bd=2*math.sin(math.radians(20))/math.sin(math.radians(100))
E2=f'A 1,{h3:.3f};B 0,0;C 2,0;D {bd:.3f},0'
E3='A 1,1.732;B 0,0;C 2,0'
t=.38
E4=f'A 1,{h3:.3f};B 0,0;C 2,0;D {1-t:.3f},{h3*(1-t):.3f};E {2*t:.3f},0;F {2-t:.3f},{h3*t:.3f}'
BAR='''<svg width="230" height="62" style="font-size:11px">'''+''.join(f'<g transform="translate(0,{y})"><rect x="30" width="70" height="15" fill="{c1}" stroke="#444"/><rect x="100" width="115" height="15" fill="#FFE9A0" stroke="#444"/><text x="14" y="8" class="t" font-weight="bold">{n}</text><text x="65" y="8" class="t" style="font-size:12px">{a}</text><text x="157" y="8" class="t" font-weight="bold" fill="#2E7D32" style="font-size:12px">{b}</text></g>' for y,n,a,b,c1 in ((4,'AB','AD','残り DB','#eee'),(26,'BC','BE','残り EC','#eee')))+'</svg><br>全体が等しく、ひく長さも等しい → 残りも等しい③'
sec(65,'正三角形の性質','p.143',
 formula('正三角形','[[3つの辺がすべて等しい]]三角形を正三角形という。\n[[3つの角はすべて 60°]]　<<なぜ？：{{180°|3}}＝60°>>\n二等辺三角形の性質（底角は等しい）も使える。',fig(E3,['ABC'],tick={'AB':1,'BC':1,'CA':1},call={'BAC':'@44,-4:o:60°','ABC':'@-32,-18:o:60°','ACB':'@34,-18:o:60°'},w=110)),
 brow(S1),
 q('(1)〜(3)','右の図の△ABCは正三角形であり、Dは辺BCの延長上の点、Eは辺ACの中点である。次の角の大きさを求めなさい。\n(1) ∠A　(2) ∠ACD　(3) ∠AEB','(1) 60°　(2) 120°　(3) 90°',
  two(step(1,'∠A','',fig(E1,['ABC'],['CD'],call={'BAC':'r:①60°'},ang={'BAC':'1r'},w=165,h=125,nolab='E')+'<div class="nt">正三角形の角は60°</div>'),
   step(2,'∠ACD','',fig(E1,['ABC'],['CD'],call={'ACB':'b:①60°','ACD':'r:②120°'},ang={'ACD':'1r','ACB':'1b'},w=165,h=125,nolab='E')+'<div class="nt">一直線は180°\n180°−60°＝120°</div>'.replace('\n','<br>'))),
  step(3,'∠AEB','まず、BとEを結ぶ（赤の点線）。\nBA＝BC（正三角形）、AE＝CE（中点）、\nBE＝BE（共通）だから、\n△ABE≡△CBE（3組の辺がそれぞれ等しい）\n→ ∠AEB＝∠CEB\n2つ合わせて180°（一直線）だから\n∠AEB＝{{180°|2}}＝[[90°]]',fig(E1,['ABC'],['CD'],['BEr'],tick={'AE':1,'CE':1,'AB':2,'BC':2},fill={'ABE':'y','CBE':'b'},call={'AEB':'r:③90°'},w=190,h=150)),
  f=fig(E1,['ABC'],['CD'],dots='E',w=170,h=105)),
 brow(S2),
 q('(1)','右の図の△ABCは正三角形で、∠BAD＝20° のとき、次の角の大きさを求めなさい。　① ∠DAC　② ∠ADC','① 40°　② 80°',
  two(step(1,'① ∠DAC','∠BAC＝60°\n∠DAC＝60°−20°\n　　＝[[40°]]',fig(E2,['ABC'],['AD'],call={'BAD':'20°','DAC':'r:①40°'},ang={'BAD':'1k','DAC':'1r'},w=135,h=120)),
   step(2,'② ∠ADC','∠ADCは△ABDの外角。\n∠ADC＝∠BAD＋∠B\n　＝20°＋60°\n　＝[[80°]]',fig(E2,['ABC'],['AD'],fill={'ABD':'y'},call={'BAD':'20°','ABD':'b:60°','ADC':'r:②80°'},ang={'BAD':'1k','ABD':'1b','ADC':'1r'},w=135,h=120))),
  f=fig(E2,['ABC'],['AD'],call={'BAD':'20°'},w=120,h=100)),
 q('(2)','右の図の△ABCで、AB＝AC、∠A＝60° のとき、△ABCは正三角形であることを証明しなさい。','下の証明',
  two(step(1,'∠Bと∠Cを求める','',fig(E3,['ABC'],tick={'AB':1,'AC':1},call={'BAC':'@46,-4:60°','ABC':'@-34,-16:r:60°','ACB':'@34,-16:r:60°'},w=125,h=125)+'<div class="nt">底角2つ分＝180°−60°＝120°</div>')+miss('正三角形は「3つの角が等しい」ことをいえばよい。'),
   step(2,'証明のテンプレに入れる',tmpl('△ABC において、AB＝AC だから','',['∠B＝∠C|二等辺三角形の底角','*∠A＋∠B＋∠C＝180°|三角形の内角の和','*60°＋∠B＋∠B＝180°|仮定 ∠A＝60° と①','*2∠B＝120°|','*∠B＝60°|','∠A＝∠B＝∠C＝60°|'],'（[[3つの角がすべて等しい]]から）△ABCは正三角形である。'),E(fig(E3,['ABC'],tick={'AB':1,'AC':1},call={'BAC':'@46,-4:60°','ABC':'@-34,-16:r:60°','ACB':'@34,-16:r:60°'},w=125,h=125))),g='1fr 1.5fr'),f=fig(E3,['ABC'],call={'BAC':'@42,-4:60°'},w=100,h=95)),
 brow(BU),
 proof('(1)','右の図の正三角形ABCで、辺AB、BC、CA上にそれぞれ点D、E、Fを AD＝BE＝CF となるようにとる。DE＝EF であることを証明しなさい。','下の証明',
  dict(P=E4,polys=['ABC','DEF'],w=140),dict(fill={'DBE':'y','ECF':'b'},tick={'AD':1,'BE':1,'CF':1,'DB':2,'EC':2},ang={'DBE':'1o','ECF':'1o'}),
  PPB(f'{1-t:.3f},{h3*(1-t):.3f} 0,0 {2*t:.3f},0','DBE','ECF',tick={'DB':2,'BE':1},ang={'B':'1o'},w=100),BAR,
  ['BE＝CF|仮定','∠DBE＝∠ECF＝60°|正三角形の角','*DB＝AB−AD、EC＝BC−BE|','*AB＝BC、AD＝BE だから|正三角形の辺、仮定','DB＝EC|'],'①、②、③より、（[[2組の辺とその間の角]]がそれぞれ等しいから）\n△DBE≡△ECF\n合同な図形の対応する辺は等しいから、DE＝EF','全体が等しく、ひく長さも等しい → [[残りも等しい]]。','DBE','ECF'),
 q('(2)','右の図の正三角形ABCで、辺AB、BC、CA上にそれぞれ点D、E、Fを AD＝BE＝CF となるようにとる。△DEFはどんな三角形か。','正三角形',step(1,'残りの三角形も同じように見る','(1)と同じように △DBE≡△FAD もいえるので、DE＝FD。\nよって DE＝EF＝FD。[[3つの辺が等しい]]から正三角形。',fig(E4,['ABC','DEF'],fill={'DBE':'y','ECF':'b','FAD':'g'},hl={'DE':'r','EF':'r','FD':'r'},w=140,h=120)),f=fig(E4,['ABC','DEF'],w=110,h=95)))
