# 農三 2024 第2回 類題の検算
from sympy import *
a,b,x,y=symbols('a b x y')
R=Rational
def chk(name, got, want):
    ok = simplify(got-want)==0
    print(('OK ' if ok else 'NG ')+name, got, '=?', want)
# 大問1
chk('1-1-1', (-2)**2*(-3)-4*(-3**2), 24); chk('1-1-2', (-1)**3*(-5)+2*(-2**3), -11); chk('1-1-B', (-2)**2*(-5)-3*(-4**2), 28); chk('1-1-O', (-3)**2*(-2)-5*(-2**2), 2)
chk('1-2-1', (2*a*b**2)**2/(a*b/2)**3*(a**2/8), 4*b); chk('1-2-2', (-x**2*y)**3/(x*y**2/3)**2*(y/(9*x**2)), -3*x**2/y); chk('1-2-B', (-2*a**3*b)**2/(a*b**2/3)**3*(b**5/18), 6*a**3)
chk('1-3-1', 4/sqrt(2)+sqrt(18)-sqrt(6)/sqrt(3), 4*sqrt(2)); chk('1-3-2', 5*sqrt(2)/sqrt(3)+2/sqrt(6)-sqrt(3)/(3*sqrt(2)), 11*sqrt(6)/6); chk('1-3-B', 2*sqrt(5)/sqrt(3)+3/sqrt(15)-sqrt(3)/(2*sqrt(5)), 17*sqrt(15)/30)
chk('1-3-O', 3*sqrt(3)/sqrt(2)+2/sqrt(6)-sqrt(2)/(2*sqrt(3)), 5*sqrt(6)/3)
chk('1-4-1', (3*b*(b-2*a)+(a+2*b)**2).subs({a:2,b:-R(1,2)}), R(13,4)); chk('1-4-2', (2*a*(a+b)-(a+b)**2).subs({a:R(1,3),b:-3}), -R(80,9))
chk('1-4-B', (6*b*(b-a)+(3*a-b)**2).subs({a:R(1,3),b:-R(1,2)}), 15*R(1,3)**2+7*R(1,4)); chk('1-4-O', (8*b*(b-a)+(2*a-b)**2).subs({a:R(1,2),b:-R(1,3)}), 4)
chk('1-5-1', (x+y)/2-R(1,3)*((x-y)/4+1), (5*x+7*y-4)/12); chk('1-5-2', (2*x-y+1)/3-R(1,2)*((x+1)/3-y), (x+y+1)/6)
chk('1-5-B', (x+2*y-1)/4-R(1,2)*((x-3)/5-y+2), (3*x+20*y-23)/20)
# 大問2⑴
op=lambda p,q: p*q-p-q+1
print('2-1-1', op(3,5), op(op(2,4),3)); st=lambda p,q: p*q+p-q
print('2-1-2', solve(st(st(a,1),2)-7,a)); print('2-1-B', solve(op(op(a,a),2)-3,a))
# ⑵
print('2-2-1', solve([x+y-300, R(5,100)*x-R(10,100)*y+3],[x,y])); print('2-2-2', solve([x+y-400, R(20,100)*x-R(15,100)*y-10],[x,y]))
s=solve([x+y-520, -R(5,100)*x+R(10,100)*y-16],[x,y]); print('2-2-B', s, s[x]*R(95,100))
# ⑶
from itertools import product
P=list(product(range(1,7),repeat=2))
c1=[(A,B) for A,B in P if B%(A+1)==0]; print('2-3-1', len(c1), R(len(c1),36))
c2=[(A,B) for A,B in P if A!=2 and R(B,2-A)>0 and R(B,2-A).q==1]; print('2-3-2', len(c2), R(len(c2),36))
def nat(v): return v>0 and v.q==1
cB=[(A,B) for A,B in P if nat(R(8-B,A+1)) and nat(8-R(8-B,A+1))]; print('2-3-B', cB, R(len(cB),36))
# ⑷：x＝θ（座標で確かめ）
import math
def circ(th,a0=45):
    pt=lambda d:(math.cos(math.radians(d)),math.sin(math.radians(d)))
    D=a0+180; C=D-2*th; F=2*a0-C; Bd=a0+th; E=Bd+180
    def ang(v,p,q):
        u=(p[0]-v[0],p[1]-v[1]); w=(q[0]-v[0],q[1]-v[1]); return math.degrees(math.acos((u[0]*w[0]+u[1]*w[1])/math.hypot(*u)/math.hypot(*w)))
    O=(0,0); Ap,Dp,Cp,Fp,Bp,Ep=map(pt,(a0,D,C,F,Bd,E))
    dotCF_AD=(Fp[0]-Cp[0])*(Dp[0]-Ap[0])+(Fp[1]-Cp[1])*(Dp[1]-Ap[1])
    return dict(CFD=round(ang(Fp,Cp,Dp),3), AOB=round(ang(O,Ap,Bp),3), EOF=round(ang(O,Ep,Fp),3), perp=round(dotCF_AD,6), ADF=round(ang(Dp,Ap,Fp),3), AOF=round(ang(O,Ap,Fp),3))
for th in (36,40,50): print('2-4', th, circ(th))
# ⑸
from statistics import mean, median, mode
for nm,d in [('A1',[3,5,2,5,7,4,5,6]),('A2',[1,4,6,3,5,6,6,2,4,7]),('O',[5,6,2,4,7,6,6,5,4,7])]: print('2-5',nm, mean(d), median(d), mode(d))
# 大問3
def d3(bb,m_,k):
    xa=sqrt(k/bb); half=xa/2; Cy=-m_*half+k; aa=Cy/half**2
    es=[s for s in solve(bb*x**2-m_*x-k,x) if s<0]; E=(es[0],bb*es[0]**2) if es else None
    M=(xa/2-half/1+0, 0)  # 使わない
    A=(xa,k); C=(-half,Cy); Mc=((A[0]+C[0])/2,(A[1]+C[1])/2)
    line=None
    if E: sl=(Mc[1]-E[1])/(Mc[0]-E[0]); line=(sl, E[1]-sl*E[0])
    return dict(A=A,C=C,B=(half,Cy),a=aa,E=E,center=Mc,line=line)
for nm,v in [('A1',(R(1,4),3,4)),('A2',(R(1,2),6,8)),('O',(R(1,4),4,9)),('B',(R(1,2),8,18))]: print('3',nm,d3(*v))
print('3-3-1 (−3,−1)→(1,1)', R(2,4), '3-3-2 (−1,−4)→(1,2)', R(6,2), 2-3)
# 大問4
def d4(s,e):
    PQ=s*sqrt(2)/2; OH=sqrt(e**2-(s*sqrt(2)/2)**2); V=R(1,3)*s**2*OH; W=R(1,3)*R(1,2)*(R(s,2))**2*OH/2
    return dict(PQ=simplify(PQ),OH=simplify(OH),V=simplify(V),W=simplify(W))
for nm,v in [('A1',(2,3)),('A2',(6,5)),('O',(4,6)),('B',(6,9)),('PQ10',(10,9))]: print('4',nm,d4(*v))
