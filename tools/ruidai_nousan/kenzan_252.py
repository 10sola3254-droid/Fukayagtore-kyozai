# 農三 2025 第2回 類題の検算
from sympy import *
a,b,x,y,z,n,c,X=symbols('a b x y z n c X')
R=Rational
def chk(name, got, want):
    ok = simplify(got-want)==0
    print(('OK ' if ok else 'NG ')+name, got, '=?', want)
chk('1-1', 5**2-3**2+6*(-2)**2, 40); chk('1-2', 7**2-2**3-3*(-3)**2, 14)
chk('2-1', (sqrt(5)+sqrt(2))**2-(sqrt(5)-sqrt(2))*(sqrt(5)+sqrt(2)), 4+2*sqrt(10)); chk('2-2', (sqrt(2)+1)**2-(sqrt(2)-3)*(sqrt(2)+1), 4+4*sqrt(2))
chk('3-1', (2*x*y)**3/(4*x**2*y/3)**2*(x/y)**2, 9*x/(2*y)); chk('3-2', (a*b**2)**2/(3*a/b)**3*(3/b)**4, 3*b**3/a)
chk('4-1', (3*a-2*b)/2-(a+b)/3+b, (7*a-2*b)/6); chk('4-2', (2*a+b)/3-(a-3*b)/4-2*b, (5*a-11*b)/12)
print('5-1', solve([2*(x+1)-3*(y-1), R(3,10)*x+R(2,10)*y-R(12,10)],[x,y]), '5-2', solve([x-R(1,2)*y-2, 2*(x+y)-(x-1)],[x,y]))
chk('B1', 7**2-5**2+3*(-4)**2, 72); chk('B2', (sqrt(5)+sqrt(3))**2-(sqrt(5)-2*sqrt(3))*(sqrt(5)+sqrt(3)), 9+3*sqrt(15))
chk('B3', (3*a*y)**3/(9*a**2*y/b)**2*(2*b/a)**3, 8*b**5*y/(3*a**4)); chk('B4', (5*a-3*b)/4-(a+2*b)/3+2*b, (11*a+7*b)/12)
print('B5', solve([2*(x-1)-3*(y+1), x+R(1,2)*y-R(1,2)],[x,y]))
chk('O1', 6**2-4**2+8*(-2)**2, 52); chk('O2', (sqrt(3)+sqrt(2))**2-(sqrt(3)-2*sqrt(2))*(sqrt(3)+sqrt(2)), 6+3*sqrt(6))
chk('O3', (2*b*x)**3/(12*x*y**2/(a**2*b))**2*(3*y/(a*b))**4, R(9,2)*b*x); chk('O4', (4*a-5*b)/3-(a+3*b)/2+3*b, (5*a-b)/6)
print('O5', solve([3*(x-1)-2*(y-1), x+R(4,10)*y-R(2,10)],[x,y]))
# 2(1)
xs,ys,zs=symbols('xs ys zs')
print('2-1-1', simplify((3+sqrt(2))*(3-sqrt(2))), '2-1-2', simplify((sqrt(5)+1)*(sqrt(5)-1)), 'O', simplify((1+sqrt(3))*(-(1-sqrt(3)))))
print('  (x+y)(x−z) の確かめ', expand((xs+ys)*(xs-zs)))
# 2(2)
def coef(roots): e=expand((x-roots[0])*(x-roots[1])); return e.coeff(x,1), e.coeff(x,0)
r=solve(x**2-x-6,x); print('2-2-1', coef([v+1 for v in r]))
r=solve(x**2-2*x-8,x); print('2-2-2', coef([v/2 for v in r]))
r=solve(x**2-x-6,x); print('B', coef([v+3 for v in r]))
r=solve(x**2-2*x-3,x); print('O', coef([v+1 for v in r]))
# 2(3)
P=[(i,j) for i in range(1,7) for j in range(1,7)]
print('3-1', R(sum(1 for i,j in P if (i+j)%3==0),36), '3-2', R(sum(1 for i,j in P if (i*j)%2==1),36), 'B', R(sum(1 for i,j in P if abs(i-j) in (2,3,5)),36), 'O', R(sum(1 for i,j in P if isprime(i+j)),36))
# 2(4) 角度：x=∠BDC、弧BC:CD=1:k、AC 直径
def kaku(k,AEB):
    t=symbols('t'); return solve(180-(k*t+(90-t)+(180-AEB))-0, t)
print('4-B', kaku(2,125), '4-O', kaku(3,140))
print('4-2 ∠BEC', 180-50-(90-30))
# 座標で確かめ（B：弧BC=70, CD=140, A は C の反対）
import math
def P_(d): return (math.cos(math.radians(d)), math.sin(math.radians(d)))
def ang(v,p,q):
    a_=(p[0]-v[0],p[1]-v[1]); c_=(q[0]-v[0],q[1]-v[1]); return math.degrees(math.acos((a_[0]*c_[0]+a_[1]*c_[1])/math.hypot(*a_)/math.hypot(*c_)))
def inter(p1,p2,p3,p4):
    x1,y1=p1;x2,y2=p2;x3,y3=p3;x4,y4=p4; d=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)
    t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/d; return (x1+t*(x2-x1), y1+t*(y2-y1))
for nm,bc,cd in [('B',70,140),('O',50,150)]:
    C_=P_(-45); B_=P_(-45-bc); D_=P_(-45+cd); A_=P_(135); E_=inter(A_,C_,B_,D_)
    print(nm,'∠AEB',round(ang(E_,A_,B_),3),'∠BDC',round(ang(D_,B_,C_),3))
# A 4-2: ∠BDC=30, ∠DBC=50 → 弧BC=60, CD=100
C_=P_(-45); B_=P_(-45-60); D_=P_(-45+100); A_=P_(135); E_=inter(A_,C_,B_,D_); print('4-2 ∠BEC', round(ang(E_,B_,C_),3))
# 2(5)
def mean(vals,f): return R(sum(v*k for v,k in zip(vals,f)), sum(f))
X_,Y_=symbols('X_ Y_')
print('5-1', solve([2+X_+6+Y_+2-20, 2*1+3*X_+6*5+7*Y_+2*9-5*20],[X_,Y_]))
print('5-2', solve([2+X_+7+Y_+1-20, 2*5+15*X_+7*25+35*Y_+45-25*20],[X_,Y_]))
print('B', solve([2+X_+8+Y_+2-20, 2*1+3*X_+8*5+7*Y_+2*9-R(52,10)*20],[X_,Y_]))
print('O', solve([1+X_+7+Y_+1-20, 1+3*X_+35+7*Y_+9-R(55,10)*20],[X_,Y_]))
# 大問3
def d3(Ax,Ay,Bx):
    aa=R(Ay,Ax**2); By=aa*Bx**2; m_=(By-Ay)/(Bx-Ax); k=Ay-m_*Ax
    cs=[s for s in solve(aa*x**2-m_*x,x) if s!=0]; Cx=cs[0]; Cy=aa*Cx**2
    tri=lambda p,q,r: abs((q[0]-p[0])*(r[1]-p[1])-(r[0]-p[0])*(q[1]-p[1]))/2
    O=(0,0);A_=(Ax,Ay);B_=(Bx,By);C_=(Cx,Cy)
    S1=tri(O,A_,B_); S2=tri(A_,B_,C_); Sq=S1+tri(O,A_,C_)
    t=(Sq/2)/S1; Pp=(Bx+t*(Ax-Bx), By+t*(Ay-By))
    return dict(a=aa,B=B_,m=m_,k=k,C=C_,OAB=S1,ABC=S2,quad=Sq,P=Pp,slope=Pp[1]/Pp[0])
for nm,v in [('1-1/2-1/3-1/4-1',(-4,8,2)),('1-2/2-2/3-2/4-2',(-6,12,3)),('B',(-8,16,6)),('O',(-6,9,4))]: print(nm, d3(*v))
# 大問4
def d4(ab,bc,ad):
    V=R(1,2)*ab*bc*ad; L=sqrt((ab+bc)**2+ad**2); GE=R(ad*ab,ab+bc); W=R(1,3)*R(1,2)*ab*bc*GE
    # 3D で確かめ：B(0,0,0) A(-ab,0,0)? ∠ABC=90 → A(ab,0,0)?
    import math
    # 3D：B 原点、A は x 軸、C は y 軸、下向き -z。G(0,0,-g) を細かく動かして最小を探す
    best=min((math.hypot(bc,g)+math.hypot(ab,ad-g), g) for g in [ad*i/200000 for i in range(200001)])
    return dict(V=V,L=simplify(L),GE=GE,W=W,check_min=round(best[0],4),L_num=round(float(L),4),check_GE=round(ad-best[1],4))
for nm,v in [('1-1',(3,4,5)),('1-2',(6,5,8)),('2-1/3-1',(2,4,8)),('2-2/3-2',(3,6,9)),('B',(6,9,10)),('O',(4,8,6))]: print(nm, d4(*v))
