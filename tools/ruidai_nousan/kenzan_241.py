# 農三 2024 第1回 類題の検算
from sympy import *
from itertools import combinations, permutations, product
a,b,x,y,N=symbols('a b x y N')
R=Rational
def chk(name, got, want):
    ok = simplify(got-want)==0
    print(('OK ' if ok else 'NG ')+name, got, '=?', want)
# 大問1
chk('1-1-1', R(-3**2+(-1)**2,-2), 4); chk('1-1-2', R(-2**3+(-4)**2,-4), -2); chk('1-B', R(-5**2+(-3)**2,-4), 4)
chk('1-2-1', (-R(3,4)*a*b**2)/(-3*b)/(R(1,8)*a*b), 2); chk('1-2-2', (R(4,5)*x**3*y)/(-2*x)/(R(2,5)*x*y), -x); chk('1-2-B', (-R(5,6)*a**3*b)/(-10*a)/(R(1,24)*a*b), 2*a)
chk('1-3-1', sqrt(3)*(4*sqrt(6)-sqrt(24))*6/sqrt(2), 36); chk('1-3-2', sqrt(10)*(3*sqrt(5)-sqrt(20))*4/sqrt(2), 20); chk('1-3-B', sqrt(15)*(4*sqrt(3)-sqrt(27))*10/sqrt(5), 30)
chk('1-3-O', sqrt(6)*(5*sqrt(2)-sqrt(18))*24/sqrt(3), 96)
chk('1-4-1', ((2*a-3)**2-4*a*(a-1)).subs(a,R(1,4)), 7); chk('1-4-2', ((3*x+2)**2-3*x*(3*x+1)).subs(x,-R(1,3)), 1); chk('1-4-B', ((4*a-5)**2-8*a*(2*a-3)).subs(a,R(1,8)), 23)
chk('1-5-1', (3*x+y)/4-(x-y)/2+(x+y)/8, (3*x+7*y)/8); chk('1-5-2', (x+2*y)/3-(2*x-y)/4-(x-y)/6, (-4*x+13*y)/12); chk('1-5-B', (3*x-y)/4-(2*x-y)/3+(x+y)/6, (x+y)/4)
# 大問2⑴
s=solve([2*a+b-11, 2*b+1-7],[a,b]); print('2-1-1', s)
s=solve([a*1-b*(-2)-8, b*1+3*(-2)+1],[a,b]); print('2-1-2', s, s[a]**2-s[b]**2)
s=solve([3*a-2*b-11, 3*b-8-7],[a,b]); print('2-1-B', s, s[a]**2-s[b]**2)
# ⑵
for nm,eq in [('A1',(N**2-3)-2*(2*N+1)),('A2',(N**2-12)-3*(N+2)),('B',(N**2-25)-2*(3*N+1)),('O',(N**2-4)-3*(2*N+1))]: print('2-2',nm, solve(eq,N))
# ⑶ ひし形：座標で ∠ADE
import math
def rh(beta):
    Bp=(0,0); C=(math.cos(math.radians(-beta/2)),math.sin(math.radians(-beta/2))); A=(math.cos(math.radians(beta/2)),math.sin(math.radians(beta/2)))
    D=(A[0]+C[0]-Bp[0],A[1]+C[1]-Bp[1])
    # E on BA with CE=CB=1: E=t*A, |tA-C|=1
    t=2*(A[0]*C[0]+A[1]*C[1]); E=(t*A[0],t*A[1])
    def ang(v,p,q):
        u=(p[0]-v[0],p[1]-v[1]); w=(q[0]-v[0],q[1]-v[1]); return math.degrees(math.acos((u[0]*w[0]+u[1]*w[1])/math.hypot(*u)/math.hypot(*w)))
    return dict(t=round(t,4), BCE=round(ang(C,Bp,E),3), CDE=round(ang(D,C,E),3), ADE=round(ang(D,A,E),3))
for bt in (70,72,80,76): print('2-3', bt, rh(bt))
# ⑷
P=list(product(range(1,7),repeat=2))
print('2-4 A1', R(3,5)*R(2,4), 'A2', R(2,5)*R(1,4))
print(' B① coin', R(2,4), '② ', R(sum(1 for i,j in P if i+j>=9),36), '③', R(len(list(combinations(range(5),2))),len(list(combinations(range(8),2)))), '④', R(3,6)*R(2,5))
# ⑸
for nm,c in [('A1',[2,3,6,5,4]),('A2',[1,4,3,5,4,3]),('B',[1,2,3,3,5,5,4,2]),('O',[3,5,5,1,2,6,2,1])]: print('2-5',nm,sum(c),R(sum(i*v for i,v in enumerate(c)),sum(c)))
# 大問3
def d3(bb,s,t):
    C=(-t,bb*t**2); m=C[1]/C[0]; B=(s,m*s); aa=B[1]/s**2; A=(s,bb*s**2)
    AOC=abs(A[0]*C[1]-C[0]*A[1])/2; p=-2*AOC/s
    return dict(C=C,B=B,a=aa,AOC=AOC,P=p)
for nm,v in [('A1',(R(1,2),2,4)),('A2',(R(1,3),3,6)),('B',(R(1,2),4,2)),('O',(R(1,4),2,4))]: print('3',nm,d3(*v))
# 大問4
def d4(r,deg):
    D=Matrix([-r,0]); J=Matrix([r,0]); X=Matrix([r*cos(rad(deg)),r*sin(rad(deg))])
    t=symbols('t'); Pt=D+t*(X-D); tt=solve(Pt[0]-r,t)[0]; Pp=Pt.subs(t,tt)
    PD=sqrt((Pp-D).dot(Pp-D)); PJ=Pp[1]; DJ=2*r; JH=DJ*PJ/PD
    V=R(1,3)*pi*JH**2*PD
    S=R(1,2)*r*PJ+R(1,2)*abs(X[0]*Pp[1]-Pp[0]*X[1]) - pi*r**2*R(deg,360)
    return dict(ang=R(deg,2),P=list(Pp),PD=nsimplify(simplify(PD)),V=simplify(V),S=simplify(S))
print('4 O', d4(6,60)); print('4 B', d4(6,90))
print('4-2', 6*2/sqrt(3), 8*sqrt(2)); print('4-3-1', R(1,3)*pi*R(12,5)**2*5, '4-3-2', simplify(R(1,3)*pi*3**2*4*sqrt(3)))
print('4-4', 16-pi*16/4, simplify(2*R(1,2)*3*3*sqrt(3)-pi*9/3))
