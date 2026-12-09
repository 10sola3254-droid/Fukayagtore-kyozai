# 農三 2025 第1回 類題の検算
from sympy import *
a,b,x,y,n,c=symbols('a b x y n c')
R=Rational
def chk(name, got, want):
    ok = simplify(got-want)==0
    print(('OK ' if ok else 'NG ')+name, got, '=?', want)
chk('1-1', (-3)**2*(-2)-4*(-2**2), -2); chk('1-2', (-2)**3*3-5*(-3**2), 21)
chk('2-1', (3-sqrt(2))**2+(1+sqrt(2))*(2-sqrt(2)), 11-5*sqrt(2)); chk('2-2', (1+sqrt(5))**2+(2-sqrt(5))*(1+sqrt(5)), 3+3*sqrt(5))
chk('3-1', 2*x/(3*y)/(-x*y/3)**2*y**3/4, R(3,2)/x); chk('3-2', 5*a/(2*b)/(-a*b/2)**3*a**2*b**2/10, -2/b**2)
chk('4-1', (x+y)/2-(2*x-y)/3+(x-3*y)/4, (x+y)/12); chk('4-2', (2*x-y)/4-(x+3*y)/6+(x-y)/3, (8*x-13*y)/12)
print('5-1', solve(2*(x**2-5)-(x-1)*(x+3),x), '5-2', solve((x+2)*(x-2)-3*(x-2),x))
chk('B1', (-3)**2*(-4)-2*(-4**2), -4); chk('B2', (3-sqrt(2))**2+(2+sqrt(2))*(4-sqrt(2)), 17-4*sqrt(2))
chk('B3', 4*y/(3*x)/(-x*y/3)**3*x**3/2, -18/(x*y**2)); chk('B4', (3*x+y)/4-(x+2*y)/3+(x-5*y)/6, (7*x-15*y)/12)
print('B5', solve(2*(x**2-9)-(x-3)*(x+5),x))
chk('O1', (-2)**2*(-6)-3*(-5**2), 51); chk('O2', (2-sqrt(3))**2+(1+sqrt(3))*(3-sqrt(3)), 7-2*sqrt(3))
chk('O3', 3*y/(4*x)/(-x*y/2)**3*x**3/6, -1/(x*y**2)); chk('O4', (2*x+y)/3-(3*x+2*y)/4+(x-4*y)/6, (x-10*y)/12)
print('O5', solve(3*(x**2-12)-(x-2)*(x+8),x))
def minn(N): return min(k for k in range(1,N+1) if sqrt(N*k).is_integer)
print('2-1', minn(90), minn(252), 'O', minn(850))
print('2-2', solve([x+y-10,x+2*y-16]), solve([x+y-12,50*x+80*y-750]), 'O', solve([x+y-9,2*x+3*y-20]))
def two(N, cond):
    cnt=sum(1 for i in range(1,N+1) for j in range(1,N+1) if cond(10*i+j)); return R(cnt,N*N)
print('2-3', two(4,lambda v:v%2==0), two(5,lambda v:v>40), 'B', two(6,lambda v:v>40 and v%2==1), 'O', two(5,lambda v:v>30 and v%2==0))
def ad(r1,r2,ab):
    H=symbols('H',positive=True); O=(r1,r1); O2=(ab-r2,H-r2)
    s=solve((O2[0]-O[0])**2+(O2[1]-O[1])**2-(r1+r2)**2,H); return [v for v in s if v-r2>r1]
print('2-4', ad(3,2,9), ad(6,4,18), 'B', ad(9,4,25), 'O', ad(8,5,18))
def mean(vals,f): return R(sum(v*k for v,k in zip(vals,f)), sum(f))
print('2-5', mean([5,15,25,35],[2,5,8,5]), mean([10,30,50,70],[4,6,7,3]), 'B', mean([5,15,25,35,45,55],[2,7,9,6,4,2]), 'O', mean([5,15,25,35,45,55],[3,5,12,7,2,1]))
# 大問3
def par(m_,k,bx):
    aa=(m_*bx+k)/R(bx**2); xs=solve(aa*x**2-m_*x-k,x); ax_=[s for s in xs if s!=bx][0]
    A_=(ax_,aa*ax_**2); B_=(bx,aa*bx**2); M=((A_[0]+B_[0])/2,(A_[1]+B_[1])/2)
    C_=(M[0],aa*M[0]**2); D_=(-k/m_,0)
    S=abs((B_[0]-D_[0])*(C_[1]-D_[1])-(C_[0]-D_[0])*(B_[1]-D_[1]))/2
    return dict(a=aa,A=A_,B=B_,bisect=M[1]/M[0],C=C_,D=D_,S=S)
for nm,v in [('1-1/2-1/3-1/4-1',(1,4,4)),('1-2/2-2/4-2',(2,3,3)),('3-2',(R(1,2),3,3)),('B',(1,8,8)),('O',(1,3,6))]:
    print(nm, par(*v))
# 大問4
def semi(AB,AC):
    BC=sqrt(AB**2-AC**2); CM=R(AC)/2 if isinstance(AC,int) else AC/2; BM=sqrt(CM**2+BC**2); MD=CM*CM/BM
    S1=R(1,2)*AC*BC; return dict(BC=simplify(BC),ratio=simplify(BM/MD),S=simplify(S1+S1*MD/BM))
print('4-1', semi(10,6), semi(8,4)); print('4-2', semi(5,4), semi(4*sqrt(2),4)); print('B', semi(9,6)); print('O', semi(6,4))
# 座標で D を直接求めて確かめ
def semi2(AB,AC):
    r=R(AB)/2 if isinstance(AB,int) else AB/2; A_=Matrix([-r,0]);B_=Matrix([r,0])
    t=symbols('t'); # C on circle with |AC|=AC
    cx=-r+AC**2/(2*r); cy=sqrt(r**2-cx**2); C_=Matrix([cx,cy]); M=(A_+C_)/2
    d=M-B_; s=solve((B_+t*d).dot(B_+t*d)-r**2,t); s=[v for v in s if simplify(v)!=0][0]; D_=B_+s*d
    BMl=(M-B_).norm(); MDl=(D_-M).norm()
    area=lambda P: abs(sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P))))/2
    return simplify(BMl/MDl), simplify(area([A_,B_,C_,D_]))
print('座標', semi2(6,4), semi2(9,6), semi2(5,4), semi2(4*sqrt(2),4))
print('B 2-1', minn(1350), 'B 2-2', solve([x+y-11,2*x+3*y-26]))
