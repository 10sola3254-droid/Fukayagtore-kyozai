from sympy import *
a,b,x,y,n=symbols('a b x y n')
R=Rational
def chk(name, got, want):
    ok = simplify(got-want)==0
    print(('OK ' if ok else 'NG ')+name, got, '=?', want)
# 大問1 A
chk('1-1', 6**2-3*(-2)**2-4**2, 8)
chk('1-2', -3**2+2*(-4)**2-5**2, -2)
chk('2-1', (2-sqrt(3))**2+sqrt(27)-6/sqrt(3), 7-3*sqrt(3))
chk('2-2', (1+sqrt(2))**2-sqrt(8)+4/sqrt(2), 3+2*sqrt(2))
chk('3-1', 2*a/(3*b)/(R(2,3)*a*b)**2*R(1,4)*a**3, 3*a**2/(8*b**3))
chk('3-2', 6*x**2/(5*y)/(R(3,5)*x*y)**2*R(3,10)*y**4, y)
chk('4-1', (2*a-b)/3-(a-2*b)/2, (a+4*b)/6)
chk('4-2', (a+3*b)/4-(a-(a-b)/2), (-a+b)/4)
chk('5-1', (2*a*b**2-8*a).subs({a:R(1,6),b:7}), 15)
chk('5-2', (3*a*b**2-3*a).subs({a:R(1,12),b:11}), 30)
# 大問1 B
chk('B1', 9**2-5*(-2)**2-7**2, 12)
chk('B2', (3-sqrt(2))**2+sqrt(50)-8/sqrt(2), 11-5*sqrt(2))
chk('B3', 9*x/(10*y)/(R(3,5)*x*y)**2*R(2,3)*x**3, 5*x**2/(3*y**3))
chk('B4', (5*a-3*b)/2-(2*a-(a-3*b)/3), (5*a-15*b)/6)
chk('B5', (2*a*b**2-32*a).subs({a:R(1,8),b:12}), 32)
# 原題
chk('O1', 8**2-4*(-3)**2-5**2, 3)
chk('O2', (1-sqrt(5))**2+sqrt(45)-10/sqrt(5), 6-sqrt(5))
chk('O3', 4*x/(15*y)/(R(3,2)*x*y)**2*R(3,8)*x**3, 2*x**2/(45*y**3))
chk('O4', (3*a-2*b)/2-(a-(2*b-a)/3), (a-2*b)/6)
chk('O5', (2*a*b**2-18*a).subs({a:R(1,8),b:13}), 40)
# 大問2 (1)
def minn(N):
    return min(k for k in range(1,N+1) if N%k==0 and sqrt(R(N,k)).is_integer)
for N,w in [(300,3),(756,21),(1176,6),(540,15)]: chk('2-1 sqrt %d'%N, minn(N), w)
# (2)
def nat(eq): return [s for s in solve(eq,n) if s>0]
chk('2-2-1', nat(n**2+(n+1)**2-n*(n+1)-31)[0], 5)
chk('2-2-2', nat(n*(n+1)-(n+(n+1))-29)[0], 6)
chk('2-2-B', nat(n**2+(n+1)**2-n*(n+1)-91)[0], 9)
chk('2-2-O', nat(n**2+(n+1)**2-n*(n+1)-57)[0], 7)
# (3) すごろく：出た目が残りより大きいと進めない
def sugo(r):
    c=0
    for d1 in range(1,7):
        for d2 in range(1,7):
            rem=r
            goal=False
            for d in (d1,d2):
                if goal: break
                if d==rem: goal=True
                elif d<rem: rem-=d
            c+=goal
    return R(c,36)
for r,w in [(7,R(1,6)),(10,R(1,12)),(9,R(1,9)),(8,R(5,36))]: chk('sugo %d'%r, sugo(r), w)
# (5) 平均
def mean(vals,f): return R(sum(v*k for v,k in zip(vals,f)), sum(f))
chk('5-1', mean([5,15,25,35],[4,7,6,3]), 19)
chk('5-2', mean([5,15,25,35],[3,2,5,2]), 20)
chk('5-B', mean([10,30,50,70,90],[1,4,5,9,6]), 62)
chk('5-O', mean([10,30,50,70,90],[2,3,2,8,5]), 61)
import math
def P(d): return (math.cos(math.radians(d)), math.sin(math.radians(d)))
def ang(v,p,q):
    a=(p[0]-v[0],p[1]-v[1]); c=(q[0]-v[0],q[1]-v[1])
    return math.degrees(math.acos((a[0]*c[0]+a[1]*c[1])/math.hypot(*a)/math.hypot(*c)))
# 大問2(4) 本番形： A234,B306,D126, E=234-2t, C=180-E
for t,w in [(31,59),(24,66)]:
    A,B,D=P(234),P(306),P(126); E=P(234-2*t); C=P(180-(234-2*t))
    print('2-4', t, round(ang(C,E,A),3), round(ang(E,D,C),3), 'want',w, 'EC水平',round(E[1]-C[1],6),'AB水平',round(A[1]-B[1],6))
# A 4-1: BD直径、∠BDC=28 → ∠CAD
B,D=P(330),P(150)
C=P(330+2*... if False else 0) if False else None
# C を ∠BDC=28 となる位置: 弧BC(Dを含まない)=56° → C=330+56=386=26°
C=P(26); A=P(230)
print('A4-1 ∠BDC',round(ang(D,B,C),3),'∠CAD',round(ang(A,C,D),3),'want 62')
# A 4-2: E150,C30,B310,A230 → EC∥AB ? sin150=sin30 ✓, sin310=sin230 ✓
for t in [40]:
    A=P(230-0); 
    # ∠ECA = 半分の弧EA → 弧EA=80 → E=230-80=150, C=30, A=230, B=310
    E,C,A,B=P(150),P(30),P(230),P(310)
    print('A4-2 ∠ECA',round(ang(C,E,A),3),'∠BEC',round(ang(E,B,C),3),'want 40')
# 大問3
for k,Bc in [(R(1,3),6),(R(1,2),4),(R(1,4),8),(R(1,5),10),(R(1,3),6)]:
    t=Bc/2; Ax,Ay=t,t
    assert k*Ax**2==Ay
    sol=[s for s in solve(k*x**2-(-x+Bc),x) if s!=Ax][0]
    Dp=(sol,k*sol**2)
    pts=[(0,0),(Ax,Ay),Dp,(-t,t)]
    S=abs(sum(pts[i][0]*pts[(i+1)%4][1]-pts[(i+1)%4][0]*pts[i][1] for i in range(4)))/2
    sl=(Dp[1]-t)/(Dp[0]-0)
    print('3', k,Bc,'D',Dp,'面積',S,'2等分 y=',sl,'x+',t)
# A 3-4-1: 正方形 O,A(3,3),B(0,6),C(-3,3), P(6,9)
print('A3-4-1 slope',R(9-3,6-0),'切片',3)
# 大問4
for AB,BC in [(4,5),(6,10),(5,13),(8,10)]:
    AC=sqrt(BC**2-AB**2); r=AB*AC/(AB+AC)
    print('4',AB,BC,'AC',AC,'r',r,'影',r**2*(1-pi/4))
for AB,AC in [(3,6),(12,4)]:
    print('4-2', AB,AC, R(AB*AC,AB+AC))
# 相似で確認 (4-r)/4 = r/3
print(solve((4-n)/4-n/3,n), solve((8-n)/8-n/6,n))
