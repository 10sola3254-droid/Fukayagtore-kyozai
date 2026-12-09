from sympy import *
a,b,x,y,n,c=symbols('a b x y n c')
R=Rational
def chk(name, got, want):
    ok = simplify(got-want)==0
    print(('OK ' if ok else 'NG ')+name, got, '=?', want)
chk('1-1', -2**2*(-2)**3/R((-4)**2), 2)
chk('1-2', (-3)**2*(-2)**3/R((-6)**2), -2)
chk('2-1', sqrt(27)-6/sqrt(3)+(2-sqrt(3))**2+(sqrt(3)+1)*(sqrt(3)-1), 9-3*sqrt(3))
chk('2-2', sqrt(50)-4/sqrt(2)+(sqrt(2)+1)**2, 3+5*sqrt(2))
chk('3-1', (a**2*b/3)**2*(-3/(a*b))**2/(-a/2), -2*a)
chk('3-2', (2*x/y)**3*(-y**2/4)**2/(-x/2)**3, -4*y)
chk('4-1', (a+b)/2-(a-b)/3+(a-2*b)/6, (2*a+3*b)/6)
chk('4-2', (2*a-b)/3-(a+2*b)/4-(a-3*b)/6, (3*a-4*b)/12)
X,Y=3+sqrt(2),3-sqrt(2); chk('5-1', X**2-2*X*Y+Y**2, 8)
X,Y=1+sqrt(5),1-sqrt(5); chk('5-2', X**2-2*X*Y+Y**2+3*X+3*Y, 26)
chk('B1', -2**4*(-3)**3/R((-6)**2), 12)
chk('B2', sqrt(75)-9/sqrt(3)+(2-sqrt(3))**2+(sqrt(3)+2)*(sqrt(3)-2), 6-2*sqrt(3))
chk('B3', (a**2*b/3)**3*(-3/(a*b**2))**2/(-2*a/3)**3, -9*a/(8*b))
chk('B4', (2*a-3*b)/3-(a+2*b)/4-(3*a-b)/6, (-a-16*b)/12)
X,Y=3+sqrt(5),3-sqrt(5); chk('B5', X**2-2*X*Y+Y**2-4*X-4*Y, -4)
# 原題
chk('O1', -3**2*(-3)**3/R((-9)**2), 3)
chk('O2', sqrt(48)-6/sqrt(3)+(1-sqrt(3))**2+(sqrt(3)+1)*(sqrt(3)-1), 6)
chk('O3', (a*b**2/2)**3*(-3/(2*a*b))**2/(-R(3,4)*b)**3, -R(2,3)*a*b)
chk('O4', (3*a-4*b)/2-(2*a+4*b)/3-(3*a-2*b)/4, (a-34*b)/12)
X,Y=2+sqrt(3),2-sqrt(3); chk('O5', X**2-2*X*Y+Y**2-5*X-5*Y, -8)
# 大問2(1)
def coef(k,r1,r2): e=expand(k*(x-r1)*(x-r2)); return e.coeff(x,1), e.coeff(x,0)
print('2-1-1', coef(1,2,5), '2-1-2', coef(3,-1,4), 'O', coef(2,-3,2))
print('B 2-1', coef(2,-4,3))
# (2)
def sq(dv,dh,k): s=[s for s in solve(k*(x+dv)*(x-dh)-x**2,x) if s>dh]; return s
print('2-2-1', sq(2,3,2), '2-2-2', sq(1,4,2), 'B', sq(2,4,2), 'O', sq(1,2,2))
# (3)
def card(A,C,m):
    cnt=0; hits=[]
    for p in A:
        for op in '+*':
            for q in C:
                v=p+q if op=='+' else p*q
                if v%m==0: cnt+=1; hits.append((p,op,q))
    return R(cnt,len(A)*2*len(C)), hits
for nm,A_,C_,m in [('3-1',range(1,5),[2,3],3),('3-2',range(1,4),[4,5,6],6),('B',range(1,7),[3,4,5],4),('O',range(1,6),[6,7,8],6)]:
    print(nm, card(A_,C_,m))
# (4) 内接円の影
def kage(r,cd):
    ang=atan(r/cd)  # ∠OCD
    kite=r*cd
    sector=pi*r**2*(pi-2*ang)/(2*pi)
    return nsimplify(simplify(kite-sector))
print('4-2', simplify(kage(sqrt(3),3)), 'B', simplify(kage(2,2*sqrt(3))), 'O', simplify(kage(1,sqrt(3))))
# (5)
def hist(cs): N=sum(cs); return R(sum(i*c for i,c in enumerate(cs)),N), N
print('5-1', hist([1,2,3,2,2]), 'B', hist([2,3,5,4,2,3,1]), 'B4以上', R(2+3+1,20)*100, 'O', hist([1,5,4,0,3,5,2]), R(7,20)*100)
# 大問3
def tri(ax,ay,bx):
    aa=R(ay,ax**2); by=aa*bx**2
    m=(by-ay)/(bx-ax); k=ay-m*ax
    S=R(1,2)*k*(bx-ax); px=-k/m
    return aa,by,m,k,S,px
for nm,v in [('1-1',(3,3,-6)),('1-2',(-4,2,2)),('2-1',(-2,2,4)),('2-2',(-3,3,6)),('B',(-4,2,6)),('O',(-2,1,4))]:
    print(nm, tri(*v))
# 3-1: △ABC=2△OAB=24; 3-2: 4/3*27=36; B: 4/3*15=20
for nm,(ax,ay,bx),T in [('3-1',(-2,2,4),24),('3-2',(-3,3,6),36),('B',(-4,2,6),20),('O',(-2,1,4),8)]:
    aa,by,m,k,S,px=tri(ax,ay,bx)
    sol=solve(R(1,2)*(c-px)*(by-ay)-T,c); print(nm,'C=',sol)
    # 座標で直接
    C=sol[0]; A_=Matrix([ax,ay]); B_=Matrix([bx,by]); Cc=Matrix([C,0])
    print('   shoelace', abs((B_-A_)[0]*(Cc-A_)[1]-(B_-A_)[1]*(Cc-A_)[0])/2)
# 大問4
def box(ab,ae):
    A_=Matrix([0,0,0]);C_=Matrix([ab,ab,0]);P_=(A_+C_)/2;E_=Matrix([0,0,-ae]);F_=Matrix([ab,0,-ae])
    q=symbols('q'); Q_=Matrix([ab,ab,-q]); qq=solve((E_-P_).dot(Q_-P_),q)[0]; Q_=Q_.subs(q,qq)
    CP=(C_-P_).norm(); S=R(1,2)*CP*qq
    h=abs(F_[0]-F_[1])/sqrt(2); V=R(1,3)*S*h
    return simplify(CP),qq,simplify(S),simplify(V)
for nm,v in [('1-1',(6,1)),('2-1',(4,8)),('2-2',(6,9)),('B',(6,12)),('O',(4,6))]:
    print(nm, box(*v))
