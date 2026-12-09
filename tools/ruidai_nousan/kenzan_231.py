# 農三 2023 第1回 類題の検算
from sympy import *
from itertools import product
a,b,x,y=symbols('a b x y')
R=Rational
def chk(name, got, want):
    ok = simplify(got-want)==0
    print(('OK ' if ok else 'NG ')+name, got, '=?', want)
chk('1-1-1', (9-3)/R(3,2)-3**2, -5); chk('1-1-2', (2-7)/R(5,4)+(-2)**2, 0); chk('1-1-B', (12-5)/R(7,2)-2**3, -6); chk('1-1-O', (8-3)/R(5,3)-2**2, -1)
chk('1-2-1', (2+sqrt(3))**2-(1-sqrt(3))*(4+2*sqrt(3)), 9+6*sqrt(3)); chk('1-2-2', (1+sqrt(2))**2-(3-sqrt(2))*(2+sqrt(2)), -1+sqrt(2)); chk('1-2-B', (2+sqrt(5))**2-(3-sqrt(5))*(4+2*sqrt(5)), 7+2*sqrt(5))
chk('1-2-O', (3+sqrt(5))**2-(2-sqrt(5))*(7+3*sqrt(5)), 15+7*sqrt(5))
chk('1-3-1', ((6*a**2*b+4*a*b**2)/(2*a*b)**2).subs({a:2,b:-1}), -1); chk('1-3-2', ((9*x**2*y-6*x*y**2)/(-3*x*y)**2).subs({x:R(1,3),y:-R(1,2)}), -4); chk('1-3-B', ((18*a**2*b-12*a*b**2)/(-6*a*b)**2).subs({a:R(1,3),b:-R(1,2)}), -2)
chk('1-4-1', (3*a-b)/2-(a+b)/3-(2*a-3*b)/6, (5*a-2*b)/6); chk('1-4-2', (a+2*b)/4-(3*a-b)/6+(a-b)/3, (a+4*b)/12); chk('1-4-B', (5*a-2*b)/3-(3*a-b)/4-(a-2*b)/6, (9*a-b)/12)
# 1⑸：第3象限を通るか（数値で）
import math
def q3(f):
    return any(f(-k/10.0) is not None and f(-k/10.0)<0 for k in range(1,200))
gs={'①y=2x+3':lambda t:2*t+3,'②y=-x-2':lambda t:-t-2,'③3x+y=-4':lambda t:-4-3*t,'④y=x^2-1':lambda t:t*t-1,'⑤y=-8/x':lambda t:-8/t,'⑥y=4/x':lambda t:4/t,'⑦x=-3':None,'⑧y=-2':lambda t:-2}
for k,f in gs.items(): print('1-5-B',k, 'x=-3 は通る' if f is None else q3(f))
# 大問2
def pairs(n): return sorted({p+n//p for p in range(1,n+1) if n%p==0} | {-(p+n//p) for p in range(1,n+1) if n%p==0}, reverse=True)
print('2-1-1', pairs(12)[:2], '2-1-B', pairs(30)[:3], '2-1-O', pairs(24)[:2])
print('2-1-2', sorted({-(p+q) for p in range(-10,11) for q in range(-10,11) if p*q==-10}))
for t in range(1,10):
    for u in range(0,10):
        N=10*t+u
        if t+u==8 and 10*u+t==N-36: print('2-2-1',N)
        if t==u+2 and 7*(t+u)==N: print('2-2-2',N)
        if t==u+3 and 7*(t+u)==N: print('2-2-B',N)
        if t==3*u+1 and 8*(t+u)==N: print('2-2-O',N)
def bag(A_,B_,c): L=[(p,q) for p in A_ for q in B_]; k=sum(1 for p,q in L if c(p+q)); return k,len(L),R(k,len(L))
print('2-3-1', bag(range(1,4),range(4,7),lambda s:s%2==0), '2-3-2', bag(range(1,5),range(5,9),lambda s:s%3==0), '2-3-B', bag(range(1,5),range(5,10),lambda s:s%4==0), '2-3-O', bag(range(1,6),range(6,11),lambda s:s%3==0))
# ⑷ 座標で確かめ
def circ(alpha, thc, thd):
    pt=lambda d:(math.cos(math.radians(d)),math.sin(math.radians(d)))
    A_,B_,E_,C_,D_=pt(alpha),pt(180),pt(0),pt(-thc),pt(-thd)
    def ang(v,p,q):
        u=(p[0]-v[0],p[1]-v[1]); w=(q[0]-v[0],q[1]-v[1]); return round(math.degrees(math.acos((u[0]*w[0]+u[1]*w[1])/math.hypot(*u)/math.hypot(*w))),3)
    x1,y1=A_;x2,y2=C_;x3,y3=B_;x4,y4=D_; d=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4); t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/d; F=(x1+t*(x2-x1),y1+t*(y2-y1))
    return dict(AFB=ang(F,A_,B_), DCF=ang(C_,D_,A_), CAE=ang(A_,C_,E_), BDC=ang(D_,B_,C_))
print('2-4-O', circ(70,58,34)); print('2-4-B', circ(66,56,30)); print('2-4-A1', circ(70,70,40)); print('2-4-A2', circ(75,64,36))
def mean(vals,f): return R(sum(v*k for v,k in zip(vals,f)), sum(f))
print('2-5-1', mean([5,15,25,35],[3,7,6,4])); print('2-5-2', mean([3,9,15,21],[2,5,8,5])); print('2-5-B', mean([2,6,10,14,18],[5,10,9,4,2])); print('2-5-O', mean([2,6,10,14,18],[7,8,12,2,1]))
# 大問3
def d3(xa,sl,xb,quad):
    aa=R(sl,xa); A_=(xa,aa*xa**2); B_=(xb,aa*xb**2); m_=(B_[1]-A_[1])/(xb-xa); k=A_[1]-m_*xa
    AOB=R(1,2)*k*(xb-xa); ADO=quad-AOB; DO=2*ADO/A_[1]; EDO=R(quad,2); AEO=ADO-EDO
    return dict(a=aa,A=A_,B=B_,m=m_,k=k,AOB=AOB,D=-DO,ratio=(AEO/gcd(AEO,EDO), EDO/gcd(AEO,EDO)))
for nm,v in [('A1',(-2,-4,1,22)),('A2',(-6,-2,3,81)),('O',(-3,-3,1,60)),('B',(-4,-2,2,60))]: print('3',nm,d3(*v))
# 大問4
def d4(r,h):
    l=sqrt(r**2+h**2); V=R(1,3)*pi*r**2*h+R(2,3)*pi*r**3; S=pi*r*l+2*pi*r**2
    return dict(l=l,V=V,S=S)
for nm,v in [('A1',(3,4)),('A2',(12,5)),('O',(6,8)),('B',(9,12))]: print('4',nm,d4(*v))
print('4-2', sqrt(R(30,5)), sqrt(R(96,8)), sqrt(R(810,15)), sqrt(R(240,10)))
