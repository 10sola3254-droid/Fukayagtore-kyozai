import re,math
from fractions import Fraction as F
NV,RD,GR,OR='#1F4E79','#C00000','#2E7D32','#C07000'
def n(v): return str(v).replace('-','−')
def fr(a,b): return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'
def pt(p): return f'({n(p[0])}, {n(p[1])})'
def par(v): return f'({n(v)})' if str(v).startswith('-') else n(v)
def half(d):  # 約分つき
    return f'{fr("1",f"<s>2</s><sup class=r>1</sup>")} × <s>{d}</s><sup class=r>{d//2}</sup> = <b class=ans>{d//2}</b>'
def prods(P):
    Q=P+[P[0]]
    return [Q[i][0]*Q[i+1][1] for i in range(len(P))],[Q[i][1]*Q[i+1][0] for i in range(len(P))]
def cross(P,mode='both',w=250,pr=None,names=None):
    Q=P+[P[0]];m=len(Q);H=52;y0=26;yb=y0+H*(m-1)+20;h=yb+(34 if mode!='blank' else -4)
    R,L=pr or prods(P)
    vx,vw={'both':(-92,454),'r':(64,298),'l':(-92,298),'blank':(30,210)}[mode]
    s=[f'<svg viewBox="{vx} 0 {vw} {h}" style="width:{w}px"><defs>']
    for c,i in (('b',NV),('o',OR)): s.append(f'<marker id="m{c}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L8 4L0 8z" fill="{i}"/></marker>')
    s.append(f'</defs><rect x="68" y="{y0+H*(m-1)-17}" width="134" height="27" rx="6" fill="#FFF6B3"/>')
    for i,q in enumerate(Q):
        y=y0+H*i
        used={'r':[(105,i<m-1),(165,i>0)],'l':[(165,i<m-1),(105,i>0)]}.get(mode,[])
        for cx,u in used:
            if u: s.append(f'<rect x="{cx-17}" y="{y-16}" width="34" height="25" rx="9" fill="{"#DCE9F6" if mode=="r" else "#FBE6CC"}" stroke="{NV if mode=="r" else OR}" stroke-width="1.5"/>')
        s.append(f'<g font-size="21" text-anchor="middle"><text x="105" y="{y+4}">{n(q[0])}</text><text x="165" y="{y+4}">{n(q[1])}</text><text x="76" y="{y+4}">(</text><text x="135" y="{y+4}">,</text><text x="194" y="{y+4}">)</text></g>')
        if names: s.append(f'<text x="48" y="{y+4}" font-size="20" font-weight="700" fill="{RD}" text-anchor="middle">{names[i%len(P)]}</text>')
    def ex_(a,b,c): return f'{par(a)}×{par(b)}={n(c)}'
    fs=lambda t: round(min(20,200/len(t)),1)
    for i in range(m-1):
        a,b=y0+H*i+11,y0+H*(i+1)-19; ty=y0+H*i+31
        if mode in('both','r'):
            s.append(f'<path d="M116 {a}L154 {b}" stroke="{NV}" stroke-width="2.6" marker-end="url(#mb)"/><text x="212" y="{ty}" fill="{NV}" font-size="{fs(ex_(Q[i][0],Q[i+1][1],R[i]))}" font-weight="700">{ex_(Q[i][0],Q[i+1][1],R[i])}</text>')
        if mode in('both','l'):
            s.append(f'<path d="M154 {a}L116 {b}" stroke="{OR}" stroke-width="2.6" marker-end="url(#mo)"/><text x="58" y="{ty}" fill="{OR}" font-size="{fs(ex_(Q[i][1],Q[i+1][0],L[i]))}" font-weight="700" text-anchor="end">{ex_(Q[i][1],Q[i+1][0],L[i])}</text>')
    sm=lambda A: sum(A) if all(isinstance(z,int) for z in A) else '3p'
    def tot(x0,x1,tx,an,v,c): s.append(f'<path d="M{x0} {yb-6}H{x1}" stroke="{c}" stroke-width="2"/><text x="{tx}" y="{yb+19}" fill="{c}" font-size="21" font-weight="700" text-anchor="{an}">合計 {n(v)}</text>')
    if mode in('both','r'): tot(212,335,212,'start',sm(R),NV)
    if mode in('both','l'): tot(-66,58,58,'end',sm(L),OR)
    # p を斜体に
    return re.sub(r'>([^<>]*p[^<>]*)<',lambda z:'>'+z[1].replace('p','<tspan class="it" font-size="1.12em">p</tspan>')+'<',''.join(s))+'</svg>'
def graph(P,names,off,xr,yr,W,Hh,curve=None,lines=(),coords=True,rect=False,order=False,showO=True,clabel=None,css=None):
    x0,x1=xr;y0,y1=yr
    X=lambda x:20+(x-x0)/(x1-x0)*(W-40); Y=lambda y:Hh-14-(y-y0)/(y1-y0)*(Hh-32)
    s=[f'<svg viewBox="-32 0 {W+52} {Hh}" style="width:{css or W}px;overflow:visible"><defs><marker id="ax" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L8 4L0 8z"/></marker></defs>']
    s.append(f'<path d="M8 {Y(0)}H{W-10}" stroke="#000" stroke-width="1.3" marker-end="url(#ax)"/><path d="M{X(0)} {Hh-4}V8" stroke="#000" stroke-width="1.3" marker-end="url(#ax)"/><text class="it" x="{W-9}" y="{Y(0)+15}" font-size="14" text-anchor="middle">x</text><text class="it" x="{X(0)+11}" y="14" font-size="14">y</text>')
    if showO: s.append(f'<text x="{X(0)-12}" y="{Y(0)+(14 if yr[1]>1 else -5)}" font-size="13">O</text>')
    if rect:
        xs=[p[0] for p in P];ys=[p[1] for p in P]
        s.append(f'<rect x="{X(min(xs))}" y="{Y(max(ys))}" width="{X(max(xs))-X(min(xs))}" height="{Y(min(ys))-Y(max(ys))}" fill="none" stroke="{NV}" stroke-dasharray="5 4" stroke-width="1.5"/>')
    if curve:
        pts=[]
        for i in range(121):
            x=x0+(x1-x0)*i/120;y=curve*x*x
            if y0<=y<=y1: pts.append(f'{X(x):.1f},{Y(y):.1f}')
        s.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#444" stroke-width="1.8"/>')
    for a,b in lines:
        c=[]
        for i in range(201):
            x=x0+(x1-x0)*i/200;y=a*x+b
            if y0<=y<=y1:c.append((X(x),Y(y)))
        s.append(f'<path d="M{c[0][0]:.1f} {c[0][1]:.1f}L{c[-1][0]:.1f} {c[-1][1]:.1f}" stroke="#444" stroke-width="1.6"/>')
    s.append(f'<polygon points="{" ".join(f"{X(a):.1f},{Y(b):.1f}" for a,b in P)}" fill="#C0000018" stroke="{RD}" stroke-width="2.4" stroke-linejoin="round"/>')
    for i,(p,nm,o) in enumerate(zip(P,names,off)):
        s.append(f'<circle cx="{X(p[0]):.1f}" cy="{Y(p[1]):.1f}" r="3.6" fill="{RD}"/>')
        if nm=='O' and not order: continue
        t=nm+(pt(p) if coords and nm!='O' else '')
        if order: t='①②③④'[i]+t
        anc='start' if o[0]>0 else 'end' if o[0]<0 else 'middle'
        s.append(f'<text x="{X(p[0])+o[0]:.1f}" y="{Y(p[1])+o[1]:.1f}" font-size="13" font-weight="700" text-anchor="{anc}" class="hl">{t}</text>')
    for (x,y,t) in clabel or []: s.append(f'<text x="{X(x):.1f}" y="{Y(y):.1f}" font-size="13" class="hl">{t}</text>')
    return ''.join(s)+'</svg>'
def it(t):
    return ''.join(z if z.startswith('<svg') else it0(z) for z in re.split(r'(<svg.*?</svg>)',t,flags=re.S))
def it0(t):
    return ''.join(q if q.startswith('<') else re.sub(r'(?<![A-Za-z])([xyp])(?![A-Za-z])',r'<i>\1</i>',q) for q in re.split(r'(<[^>]*>)',t))
sq='<sup>2</sup>'
O=(0,0)
q=[]
def add(**k): q.append(k)
R_=(9,-4);L_=(-9,-4);U=(0,-9);D=(0,18);DR=(8,16);DL=(-8,16);RU=(9,-6)
add(lv='基本',P=[(1,2),(5,3),(3,6)],N='ABC',off=[DL,R_,U],xr=(-1,8),yr=(-1,8),
 t='3点 A(1, 2)、B(5, 3)、C(3, 6) を頂点とする △ABC の面積を求めなさい。',hint='A → B → C → もう一度 A の順に、縦に4つ書こう。',
 why='座標が3つともわかっている。だから、すぐに裏技が使える。',miss='最後に A(1, 2) をもう一度書くのを忘れる → <b>必ず最初の点にもどる</b>',
 ask='3つの点をむすんだ、三角形の広さ',easy='座標はもう書いてある。何も計算せずに、そのまま写そう。',tip='しりとりのように、最後は最初の点にもどる！')
add(lv='基本',P=[(-2,1),(4,-1),(2,5)],N='ABC',off=[L_,DR,RU],xr=(-5,7),yr=(-3,7),
 t='3点 A(−2, 1)、B(4, −1)、C(2, 5) を頂点とする △ABC の面積を求めなさい。',hint='マイナスの数は、かっこをつけてかけ算しよう。',
 why='座標にマイナスがあっても、やり方は同じ。符号だけていねいに見る。',miss='24 − 8 = 16 としてしまう → <b>24 − (−8) = 24 + 8 = 32</b>',
 ask='マイナスの座標がある三角形の広さ',easy='マイナスも、そのまま写す。気温の「−2度」と同じ数だよ。',tip='マイナスをひくと、たし算に変わる！')
add(lv='基本',P=[O,(4,2),(1,5)],N='OAB',off=[(-8,-8),R_,RU],xr=(-2,7),yr=(-1,7),
 t='原点 O と、2点 A(4, 2)、B(1, 5) を頂点とする △OAB の面積を求めなさい。',hint='原点 O の座標は (0, 0)。0 をかけると 0 になる。',
 why='原点 O も1つの点。(0, 0) と書けば、同じ裏技が使える。',miss='原点を書かずに A と B だけでたし算する → <b>O(0, 0) も頂点として書く</b>',
 ask='原点 O が角になっている三角形の広さ',easy='O は (0, 0)。サイフが空っぽなら、何倍しても 0円だね。',tip='原点があると、0 が増えて計算がラク！')
add(lv='標準',P=[(-2,4),(1,1),(4,16)],N='ABC',off=[L_,(9,8),(-9,2)],xr=(-6,6),yr=(-1.5,18),curve=1,cl=[(-7,16.6,'<tspan class="it">y</tspan>=<tspan class="it">x</tspan>²')],
 t=f'関数 y = x{sq} のグラフ上に3点 A、B、C があり、x 座標はそれぞれ −2、1、4 である。△ABC の面積を求めなさい。',hint=f'まず y 座標を出そう。x を y = x{sq} に代入する。',
 why='裏技には座標が必要。だから、最初に y 座標を求める。',pre=[f'A：y = (−2){sq} = 4 → A(−2, 4)',f'B：y = 1{sq} = 1 → B(1, 1)',f'C：y = 4{sq} = 16 → C(4, 16)'],
 miss=f'(−2){sq} = −4 とする → <b>(−2) × (−2) = 4</b>',ask='放物線の上にある3つの点の、三角形の広さ',easy='x を2回かけると y が出る。自動販売機のように、x を入れると y が出てくるよ。',tip='先に座標、そのあと裏技！')
add(lv='標準',P=[O,(4,8),(-2,2)],N='OBA',off=[DL,(-9,2),L_],xr=(-5.5,6),yr=(-1.5,10),curve=.5,cl=[(-7.2,9.3,'<tspan class="it">y</tspan>=½<tspan class="it">x</tspan>²')],
 t=f'関数 y = {fr(1,2)}x{sq} のグラフ上に2点 A、B があり、x 座標はそれぞれ −2、4 である。△OAB の面積を求めなさい。',hint='A と B の y 座標を出してから、O(0, 0) もいっしょに書こう。',
 why='A と B の座標を求めれば、O(0, 0) と合わせて3点がそろう。',pre=[f'A：y = {fr(1,2)} × (−2){sq} = {fr(1,2)} × 4 = 2 → A(−2, 2)',f'B：y = {fr(1,2)} × 4{sq} = {fr(1,2)} × 16 = 8 → B(4, 8)'],
 miss=f'{fr(1,2)} × 4 を先にして 2{sq} = 4 とする → <b>先に 4{sq} = 16、そのあと {fr(1,2)} をかける</b>',ask='原点と、放物線の上の2点でできる三角形の広さ',easy='x を2回かけて、半分にすると y。ケーキを半分こするのと同じだよ。',tip='2乗が先、半分はあと！')
add(lv='標準',P=[(-2,-4),(-1,-1),(3,-9)],N='ABC',off=[L_,(-9,9),(-9,8)],xr=(-5,6),yr=(-10.5,2),curve=-1,cl=[(3.3,-7,'<tspan class="it">y</tspan>=−<tspan class="it">x</tspan>²')],
 t=f'関数 y = −x{sq} のグラフ上に3点 A、B、C があり、x 座標はそれぞれ −2、−1、3 である。△ABC の面積を求めなさい。',hint='y 座標は、3つともマイナスになる。',
 why='グラフが下に開いていても、裏技のやり方は変わらない。',pre=[f'A：y = −(−2){sq} = −4 → A(−2, −4)',f'B：y = −(−1){sq} = −1 → B(−1, −1)',f'C：y = −3{sq} = −9 → C(3, −9)'],
 miss='(−4) × (−1) = −4 とする → <b>マイナス × マイナス = プラス 4</b>',ask='下向きの放物線の上にある、三角形の広さ',easy='2回かけてから、マイナスをつける。地下の階のように、0 より下にあるよ。',tip='マイナスが2つなら、かけるとプラス！')
add(lv='入試',P=[O,(3,9),(-1,1)],N='OBA',off=[DL,(-9,2),L_],xr=(-4.6,5),yr=(-1.5,11),curve=1,lines=[(2,3)],cl=[(-5.5,10,'<tspan class="it">y</tspan>=<tspan class="it">x</tspan>²'),(3.4,7.9,'<tspan class="it">y</tspan>=2<tspan class="it">x</tspan>+3')],
 t=f'関数 y = x{sq} のグラフと直線 y = 2x + 3 が、2点 A、B で交わっている。ただし、A の x 座標は負とする。△OAB の面積を求めなさい。',hint=f'交点は、x{sq} = 2x + 3 を解くとわかる。',
 why='交点は2つの式の y が同じ点。だから、式どうしを＝でつなぐ。',pre=[f'x{sq} = 2x + 3',f'x{sq} − 2x − 3 = 0　← 右の項を左へ移項',f'(x − 3)(x + 1) = 0　← かけて −3、たして −2','x = 3、−1','A の x 座標は負だから A(−1, 1)、B(3, 9)'],
 miss='x = 3、−1 を出して終わる → <b>y 座標も求めてから裏技へ</b>',ask='放物線と直線の交点と、原点でできる三角形の広さ',easy='交点は、2本の道が出会う交差点。どちらの式でも y が同じになるよ。',tip='＝でつなぐ → 解く → 座標 → 裏技！')
add(lv='入試',P=[(2,5),(-2,1),(6,-3)],N='ABC',off=[(12,0),L_,(-6,18)],xr=(-6,9),yr=(-5,7.5),lines=[(1,3),(-2,9),(-.5,0)],cl=[(-5.8,-1.6,'①'),(4.1,1.4,'②'),(-5.6,3.6,'③')],
 t=f'3つの直線 y = x + 3 …①、y = −2x + 9 …②、y = −{fr(1,2)}x …③ で囲まれた三角形の面積を求めなさい。',hint='三角形の頂点は、2つの直線の交点。連立方程式を3回解こう。',
 why='頂点はすべて直線どうしの交点。3つの交点がわかれば裏技が使える。',
 pre=[],cards=[['①と②の交点 A','x + 3 = −2x + 9','x + 2x = 9 − 3','3x = 6','x = 2','y = 2 + 3 = 5','<b>A(2, 5)</b>'],['①と③の交点 B',f'x + 3 = −{fr(1,2)}x','2x + 6 = −x　← 2倍','3x = −6','x = −2','y = −2 + 3 = 1','<b>B(−2, 1)</b>'],['②と③の交点 C',f'−2x + 9 = −{fr(1,2)}x','−4x + 18 = −x　← 2倍','−3x = −18','x = 6','y = −12 + 9 = −3','<b>C(6, −3)</b>']],
 miss='両辺を2倍するとき、9 をそのままにする → <b>9 も2倍して 18</b>',ask='3本の直線で囲まれた三角形の広さ',easy='角は3つ。2本ずつ組にして、交差点を3回さがそう。',tip='交点を3つ出せば、あとは同じ裏技！')
add(lv='入試',P=[O,(3,1),(1,'p')],num=[O,(3,1),(1,5)],N='OAB',off=[(-8,-8),R_,RU],xr=(-2,6),yr=(-1,6.5),
 t='原点 O と、2点 A(3, 1)、B(1, p) を頂点とする △OAB の面積が 7 である。p の値を求めなさい。ただし、p > 1 とする。',hint='わからない p も、そのまま縦に書いて裏技を使おう。',
 pr=([0,'3p',0],[0,1,0]),why='面積から座標を逆算する問題。裏技を式にして、方程式をつくる。',
 miss='3p − 1 = 7 とする → <b>裏技の差は面積の2倍。3p − 1 = 14</b>',ask='面積が 7 になるときの、B の高さ p',easy='p は中身の見えない箱。箱のまま、かけ算すればいいよ。',tip='ひいた数は、面積の2倍！',ansx='p = 5')
add(lv='発展',P=[(1,1),(6,2),(5,6),(0,5)],N='ABCD',off=[(6,34),R_,RU,(-9,-4)],xr=(-2.5,9),yr=(-2,8),
 t='4点 A(1, 1)、B(6, 2)、C(5, 6)、D(0, 5) を頂点とする四角形 ABCD の面積を求めなさい。',hint='A → B → C → D → A と、まわりを順番に1周しよう。',
 why='この裏技は四角形でも使える。ただし、まわりを順番に書くことが条件。',miss='A → C → B → D と順番をとばして書く → <b>図のまわりを1周する順で書く</b>',ask='四角形の広さ',easy='公園のまわりを1周するように、となりの点へ進もう。',tip='四角形は、1周する順番が大事！')
q=[q[1],q[3],q[6],q[7]]
q[0]['hint']='A → B → C → もう一度 A と縦に書く。マイナスの数は、かっこをつけてかけよう。'
def area(P):
    r,l=prods(P);return abs(sum(r)-sum(l))
def g(k,W,H,coords,order=False,css=None):
    P=k.get('num',k['P'])
    s=graph(P,k['N'],k['off'],k['xr'],k['yr'],W,H,k.get('curve'),k.get('lines',()),coords,False,order,not(order and O in P),k.get('cl'),css)
    if 'num' in k: s=s.replace('(1, 5)','(1, <tspan class="it">p</tspan>)')
    return s
def calc(k):
    if 'num' in k:return ['↘の合計は 3p、↙の合計は 1','p > 1 だから 3p の方が大きい','3p − 1 = 14　← 面積 7 の2倍','3p = 15　← −1 を移項',f'p = {fr("<s>15</s><sup class=r>5</sup>","<s>3</s><sup class=r>1</sup>")} = <b class=ans>5</b>']
    r,l=prods(k['P']);a,b=max(sum(r),sum(l)),min(sum(r),sum(l));d=a-b
    o=[f'↘の合計は {n(sum(r))}、↙の合計は {n(sum(l))}',f'{n(a)} − {par(b)} = {d}　← (大きい)−(小さい)',f'{half(d)}　← 半分にする'];return o
def mult(k,w):
    Q=k['P']+[k['P'][0]];r,l=k.get('pr') or prods(k['P'])
    v=[(par(Q[i][0]),par(Q[i+1][1]),r[i]) if w=='r' else (par(Q[i][1]),par(Q[i+1][0]),l[i]) for i in range(len(k['P']))]
    return '<br>'.join(f'{a} × {b} = {n(c)}' for a,b,c in v)
def ansof(k): return k.get('ansx') or str(area(k['P'])//2)
def head(t,s): return f'<div class="band"><span>中3 数学</span><b>{t}</b><em>{s}</em></div>'
B='座標でできる三角形の面積　たすきがけの裏技'
pages=[]
ex=[(1,1),(2,4),(-3,9)];eo=[(8,16),(10,2),(-8,-6)]
eg=lambda **k:graph(ex,'ABC',eo,(-5,5),(-1.5,11),250,250,1,clabel=[(3.3,8,'<tspan class="it">y</tspan>=<tspan class="it">x</tspan>²')],**k)
nm_=graph(ex,'ABC',eo,(-5,5),(-1.5,11),250,250,1,rect=True,css=172,clabel=[(2.2,1.5,'㋐'),(.5,7.7,'㋑'),(-2.75,2.6,'㋒')])
pages.append(head(B,'裏技の説明')+f'''<div class="goal"><b>今日の目標</b>　3つの点の座標から、三角形の面積をすばやく出せるようになる。</div>
<p>頂点の座標が3つわかれば、<b class="ans">どんな位置の三角形でも</b>面積が出せる。長方形で囲む図も、直線の式もいらない。</p>
<div class="ex"><b>例題</b>　関数 y = x{sq} のグラフ上に3点 A(1, 1)、B(2, 4)、C(−3, 9) がある。△ABC の面積を求めなさい。</div>
<div class="two" style="margin:0"><div>{eg(css=195)}</div><div class="nor"><b>ふつうの求め方</b>（長方形で囲んでひく）<div class="nr"><div>{nm_}</div><div>長方形　5 × 8 = 40<br>㋐ {fr(1,2)} × 1 × 3 = 1.5<br>㋑ {fr(1,2)} × 5 × 5 = 12.5<br>㋒ {fr(1,2)} × 4 × 8 = 16<br>40 − 1.5 − 12.5 − 16 = <b class="ans">10</b></div></div></div></div>
<p class="ura">裏技なら、下の4つの手順だけで同じ答えになる！</p>
<div class="big4">
<div><h4 style="background:{GR}">1　座標を縦に書く</h4>{cross(ex,"blank",158,names="ABC")}<p>A → B → C と書いて、<br><mark><b>最後に A をもう一度</b></mark>書く。</p></div>
<div><h4 style="background:{NV}">2　↘ にかけて、たす</h4>{cross(ex,"r",226)}<p><b>左上の数 × 右下の数</b><br>4 + 18 + (−3) = <b>19</b></p></div>
<div><h4 style="background:{OR}">3　↙ にかけて、たす</h4>{cross(ex,"l",226)}<p><b>右上の数 × 左下の数</b><br>2 + (−12) + 9 = <b>−1</b></p></div>
<div><h4 style="background:{RD}">4　ひいて、半分にする</h4><div class="last"><b style="color:{NV}">↘の合計 19</b>　<b style="color:{OR}">↙の合計 −1</b><br>(大きい) − (小さい)<br><b style="color:{NV}">19</b> − <b style="color:{OR}">(−1)</b> = 19 + 1 = 20<br>{half(20)}<br><span class="chip">答え</span> <b class="ans big">10</b></div></div>
</div>
<div class="box red"><b>間違えやすい！</b><br>・最後に最初の点を書き忘れる → <b>三角形なら4行</b>書く<br>・小さい方がマイナスのとき、19 − 1 とする → <b>19 − (−1) = 19 + 1</b><br>・20 を答えにする → <b>最後に半分</b>にする<br>・途中の説明を書く入試問題 → <b>ふつうの求め方で書き、裏技は確かめに使う</b></div>''')
def prob(i,k):
    m='<div class="wk">'+('<div class="tpl">'+'(　　 , 　　)<br>'*(len(k['P'])+1)+'</div>' if i==0 else '')+'</div>'
    return f'''<div class="q" id="mon-{i+1}"><div class="qh"><i class="num">{i+1}</i><span class="lv">{k["lv"]}</span><a href="#yasa-{i+1}">やさしい解説へ</a></div><p>{it(k["t"])}</p><div class="row"><div>{g(k,235,196,False)}</div>{m}<div class="res"><small>答え</small></div></div><div class="hint"><b>ヒント</b>　{it(k["hint"])}</div></div>'''
for j,(a,b) in enumerate([(0,2),(2,4)]):
    top='<div class="goal"><b>すすめかた</b>　まずヒントを見ずに考える。止まったらヒントを見る。終わったら、やさしい解説で丸つけ。<br><b>名前</b>（　　　　　　　　　　　　　）</div>' if j==0 else ''
    pages.append(head('練習問題','問題'+'①②③④'[j])+top+f'<div class="qs n{b-a}">'+''.join(prob(i,q[i]) for i in range(a,b))+'</div>')
def cards(k): return '<div class=cd>'+''.join('<div><b class=gr>'+c[0]+'</b><br>'+'<br>'.join(c[1:])+'</div>' for c in k['cards'])+'</div>'
def stp(i,h): return f'<div class="st"><i class="k">ステップ{i}</i><div>{h}</div></div>'
def kai(i,k):
    s=1;o='';top=''
    if 'pre' in k: o+=stp(s,'<b>座標を求める。</b><br>'+('' if 'cards' in k else '<br>'.join(k['pre'])));s+=1
    if 'cards' in k: top=o+cards(k);o=''
    P=k['P'];nm=' → '.join(list(k['N'])+[k['N'][0]])
    o+=stp(s,f'<b>縦に書く。</b>{nm}');s+=1
    o+=stp(s,f'<b>ななめにかける。</b><div class="mm"><div style="color:{NV}">↘<br>{mult(k,"r")}</div><div style="color:{OR}">↙<br>{mult(k,"l")}</div></div>');s+=1
    o+=stp(s,('<b>方程式をつくって解く。</b><br>' if 'num' in k else '<b>ひいて、半分にする。</b><br>')+'<br>'.join(calc(k)))
    return it(f'''<div class="q k2" id="kai-{i+1}"><div class="qh"><i class="num">{i+1}</i><a href="#mon-{i+1}">問題へ</a><a href="#yasa-{i+1}">やさしい解説へ</a></div><div class="re">{k["t"]}</div><p><span class="chip">答え</span> <b class="ans big">{ansof(k)}</b>　<b>考え方</b>　{k["why"]}</p>{top}<div class="kk"><div>{o}</div><div class="fg">{g(k,235,196,True,css=230 if i in(2,3) else 200)}{cross(P,w=250,pr=k.get("pr"))}</div></div><div class="box org"><b>間違えやすい！</b>　{k["miss"]}</div></div>''')
def halfsvg(k):
    d=14 if 'num' in k else area(k['P']);four=len(k['P'])==4
    if four: sh=f'<path d="M15 72L30 22L82 14L98 58z" fill="#C0000022" stroke="{RD}" stroke-width="2"/><path d="M118 72L133 22L185 14L201 58z" fill="none" stroke="#777" stroke-width="2" stroke-dasharray="4 3"/>'
    else: sh=f'<path d="M20 72L150 72L65 14z" fill="#C0000022" stroke="{RD}" stroke-width="2"/><path d="M150 72L195 14L65 14z" fill="none" stroke="#777" stroke-width="2" stroke-dasharray="4 3"/>'
    a=d//2
    return f'<svg viewBox="0 0 215 118" style="width:148px">{sh}<text x="{58 if four else 78}" y="{50 if four else 56}" font-size="20" font-weight="700" text-anchor="middle" fill="{RD}">{a}</text><text x="{160 if four else 138}" y="{50 if four else 38}" font-size="20" font-weight="700" text-anchor="middle" fill="#777">{a}</text><text x="107" y="96" font-size="15" text-anchor="middle">2つ合わせて {d}</text><text x="107" y="115" font-size="15" font-weight="700" fill="{RD}" text-anchor="middle">1つ分は {a}</text></svg>'
def yasa(i,k):
    P=k['P'];four=len(P)==4;W=186 if i in(2,3) else 176;Z='四角形' if four else '三角形'
    if 'num' in k: last='これは三角形2つ分。<br>3p − 1 = 14<br>3p = 15<br>p = <b class="ans">5</b>'
    else:
        r,l=map(sum,prods(P));a,b=max(r,l),min(r,l)
        last=(f'{n(a)} − {par(b)}<br>'+(f'= {a} + {-b} = {a-b}' if b<0 else f'= {a-b}'))+f'<br>これは{Z}2つ分。<br>半分にして <b class="ans">{(a-b)//2}</b>'
    pre='<div class="pre"><b>座標の出し方</b><br>'+(cards(k) if 'cards' in k else '<br>'.join(k['pre']))+'</div>' if 'pre' in k else ''
    return it(f'''<div class="q y" id="yasa-{i+1}"><div class="qh"><i class="num">{i+1}</i><b>何を聞かれている？</b>　{k["ask"]}<a href="#mon-{i+1}">問題へ</a></div><div class="re">{k["t"]}</div>
<div class="yt"><div>{g(k,235,196,True,True,220)}</div><div><b class="gr">絵で見てみよう</b><br>①から順番に進んで、最後は①にもどる。<br>{k["easy"]}{pre}</div></div>
<div class="pan"><div><h4>1 縦に書く</h4>{cross(P,"blank",125)}<p>黄色は、最初の点と同じ。</p></div><div><h4 style="background:{NV}">2 ↘にかける</h4>{cross(P,"r",W,k.get("pr"))}<p>左上の数 × 右下の数<br>3つたす</p></div><div><h4 style="background:{OR}">3 ↙にかける</h4>{cross(P,"l",W,k.get("pr"))}<p>右上の数 × 左下の数<br>3つたす</p></div><div><h4 style="background:{RD}">4 ひいて半分</h4>{halfsvg(k)}<p>{last}</p></div></div>
<div class="fin"><span class="chip">答え</span> <b class="ans big">{ansof(k)}</b><span class="sum">ひとことまとめ：{k["tip"]}</span></div></div>'''.replace('3つたす','4つたす' if four else '3つたす'))
for j,g0 in enumerate([(0,1),(2,),(3,)]):
    pages.append(head('やさしい解説','やさしい'+'①②③④⑤⑥'[j])+f'<div class="qs {"solo" if len(g0)==1 else ""}">'+''.join(yasa(z,q[z]) for z in g0)+'</div>')
pages[0]=it(pages[0])
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font-family:"BIZ UDPGothic";font-size:11pt;line-height:1.5;color:#111}
.pg{width:210mm;height:297mm;padding:9mm 11mm 13mm;position:relative;page-break-after:always;overflow:hidden;display:flex;flex-direction:column}.pg:last-child{page-break-after:auto}
.no{position:absolute;bottom:5mm;left:0;right:0;text-align:center;font-size:10pt}
i{font-family:"Liberation Serif",serif;font-size:1.12em}.it{font-family:"Liberation Serif",serif;font-style:italic}svg{font-family:"BIZ UDPGothic";display:block}svg .hl{paint-order:stroke;stroke:#fff;stroke-width:3px}
.band{background:#1F4E79;color:#fff;display:flex;align-items:center;gap:10px;padding:5px 10px;border-radius:5px;margin-bottom:7px;font-size:14pt;flex:none}.band span{background:#fff;color:#1F4E79;font-size:10pt;font-weight:700;padding:1px 8px;border-radius:4px}.band em{margin-left:auto;font-style:normal;font-size:10pt}
h2{font-size:13pt;color:#1F4E79;border-left:6px solid #1F4E79;padding-left:8px;margin:9px 0 5px}p{margin:3px 0}
.goal{background:#EAF1F8;border-radius:5px;padding:5px 10px}.ex{border:2px solid #1F4E79;border-radius:6px;padding:6px 10px;margin:6px 0}
.two{display:flex;justify-content:space-around;align-items:center;gap:12px;margin:4px 0}.two.t{align-items:stretch}.card{border:1.5px solid #1F4E79;border-radius:6px;padding:6px 10px;flex:1}
.st{display:flex;gap:8px;margin:5px 0}.k{flex:none;height:fit-content;font:700 9.5pt "BIZ UDPGothic";background:#1F4E79;color:#fff;border-radius:4px;padding:2px 7px;margin-top:2px}
mark{background:#FFF6B3}.ans{color:#C00000}.big{font-size:15pt}.chip{background:#C00000;color:#fff;font-size:9.5pt;font-weight:700;border-radius:4px;padding:1px 8px}
.box{border:2px solid;border-radius:6px;padding:5px 10px;margin-top:6px}.red{border-color:#C00000}.org{border-color:#C07000}
.fr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1.15;font-size:.88em;margin:0 2px}.fr>span:first-child{border-bottom:1.3px solid #111;padding:0 3px}
s{text-decoration:none;background:linear-gradient(to top right,transparent 46%,#C00000 46%,#C00000 53%,transparent 53%)}sup{font-size:.68em;line-height:0}sup.r{color:#C00000;font-weight:700;margin-left:2px}
table{border-collapse:collapse;width:100%}td,th{border:1px solid #888;padding:3px 8px}th{background:#EAF1F8}
.qs{flex:1;display:flex;flex-direction:column;gap:8px;min-height:0;margin-top:4px}.q{border:1.5px solid #9DB4CB;border-radius:7px;padding:6px 10px;flex:1;display:flex;flex-direction:column}
.qh{display:flex;align-items:center;gap:8px}.qh a{font-size:9pt;color:#1F4E79;text-decoration:none;border:1px solid #1F4E79;border-radius:10px;padding:0 8px}.qh a:first-of-type{margin-left:auto}.num{font:700 13pt "BIZ UDPGothic";background:#1F4E79;color:#fff;border-radius:50%;width:26px;height:26px;text-align:center;line-height:26px}.lv{font-size:9.5pt;border:1px solid #888;border-radius:4px;padding:0 7px}
.row{display:flex;flex:1;gap:10px;align-items:stretch}.wk{flex:1;border-left:1px dashed #aaa;padding:6px 14px}.tpl{line-height:2;color:#666;font-size:12pt}.res{align-self:flex-end;border:1.5px solid #333;width:105px;height:44px;padding:1px 5px}
.hint{color:#2E7D32;border-top:1px dashed #2E7D32;padding-top:3px;font-size:10.5pt}
.re{background:#F5F5F5;border:1px solid #ddd;border-radius:4px;font-size:10pt;padding:3px 8px;margin:4px 0}.k2 .kk{display:flex;gap:8px;flex:1}.kk>div:first-child{flex:1}.fg{flex:none;width:250px}.fg svg{margin:0 auto}.solo .q{flex:none;line-height:1.7;padding:12px 14px}.solo .fg{width:255px}.solo .st{margin:9px 0}.cd{display:grid;grid-template-columns:repeat(3,auto);gap:5px;font-size:10pt}.cd>div{white-space:nowrap;border:1px solid #9DB4CB;border-radius:5px;padding:2px 6px;background:#fff}.way{line-height:1.8;border:2px solid #1F4E79;border-radius:8px;padding:6px 16px}.way .k{margin:0}.big4{display:grid;grid-template-columns:1fr 1fr;gap:7px}.big4>div{border:1.5px solid #9DB4CB;border-radius:7px;overflow:hidden;text-align:center}.big4 h4{margin:0;color:#fff;font-size:12pt;padding:3px}.big4 svg{margin:7px auto 0}.big4 p{margin:3px 6px 6px}.last{line-height:2;padding-top:10px;font-size:12pt}.nor{border:1.5px solid #888;border-radius:7px;padding:4px 10px;font-size:10pt;line-height:1.6}.nr{display:flex;gap:10px;align-items:center}.ura{text-align:center;font-weight:700;color:#1F4E79;margin:2px 0 4px}.mm{display:flex;gap:26px}.k2{line-height:1.42}.k2 .st{margin:3px 0}
.y{border-color:#2E7D32;line-height:1.45}.y .num{background:#2E7D32}.yt{display:flex;gap:12px;margin:3px 0}.yt>div:last-child{flex:1}.gr{color:#2E7D32}.pre{background:#F1F8F1;border-radius:5px;padding:3px 8px;margin-top:4px;font-size:10pt}
.pan{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr) minmax(0,1.2fr) minmax(0,.98fr);gap:6px;flex:1}.pan>div{border:1px solid #bbb;border-radius:6px;overflow:hidden;text-align:center}.pan svg{margin:4px auto 0}.pan h4{margin:0;background:#2E7D32;color:#fff;font-size:10.5pt;padding:2px}.pan p{font-size:10pt;margin:2px 4px}
.y .cd{font-size:9pt;gap:3px}.y .cd>div{padding:2px 3px}.y .pre:has(.cd){padding:3px 4px}
.fin{display:flex;align-items:center;gap:8px;margin-top:5px}.sum{border:2px solid #2E7D32;border-radius:6px;padding:1px 10px;margin-left:auto;font-weight:700}'''
import os
html='<!doctype html><html lang=ja><meta charset=utf-8><title>座標の三角形の面積 たすきがけの裏技</title>'+''.join(f'<link rel=stylesheet href="node_modules/@fontsource/biz-udpgothic/{w}.css">' for w in(400,700))+f'<style>{css}</style>'+''.join(f'<section class=pg>{p}<div class=no>{i+1}</div></section>' for i,p in enumerate(pages))
open('k.html','w').write(html)
# 検算: 裏技とは別の方法(多角形の三角形分割+長さの公式)
def heron(a,b,c):
    d=lambda p,q:math.dist(p,q);x,y,z=d(a,b),d(b,c),d(c,a);t=(x+y+z)/2;return math.sqrt(t*(t-x)*(t-y)*(t-z))
for i,k in enumerate(q):
    P=k.get('num',k['P']);S=sum(heron(P[0],P[j],P[j+1]) for j in range(1,len(P)-1))
    ok=all(abs(k['curve']*x*x-y)<1e-9 for x,y in P) if 'curve' in k else True
    if k.get('lines') and i==3: ok=all(sum(abs(a*x+b-y)<1e-9 for a,b in k['lines'])==2 for x,y in P)
    print(i+1,ansof(k),round(S,6),ok)
print('ex',heron(*ex),area(ex)/2)
from playwright.sync_api import sync_playwright
out='数学_中3_座標の三角形の面積_たすきがけの裏技.pdf'
with sync_playwright() as p:
    b=p.chromium.launch();g_=b.new_page();g_.goto('file:///home/claude/w/k.html');g_.evaluate('document.fonts.ready')
    print(g_.evaluate('''()=>[...document.querySelectorAll('.pg')].map((s,i)=>{const n=s.querySelector('.no').getBoundingClientRect().top;let m=0;s.querySelectorAll('*:not(.no)').forEach(e=>{m=Math.max(m,e.getBoundingClientRect().bottom)});let o=[...s.querySelectorAll('.q,.pan>div')].filter(e=>e.scrollHeight>e.clientHeight+2||e.scrollWidth>e.clientWidth+2).length;return [i+1,Math.round(n-m),o]})'''))
    g_.pdf(path=out,prefer_css_page_size=True,print_background=True,tagged=True,outline=False);b.close()
