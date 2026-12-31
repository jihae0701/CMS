import itertools as I, sympy as sp, math
from fractions import Fraction as Fr
x=sp.symbols('x')
# 7-63 후보 962
f=lambda t:t*t+2*t-8
print('962',sum(m for m in range(1,200) if sum(2*f(t)-abs(f(t))<=m*(t-2) for t in range(-300,300))==7))
# 177
S=set()
for u,v in((4,-5),(-6,5)):
    d=math.isqrt(u*u-4*v); S|={d,-d}
print('177',3*max(S)+2*min(S))
# 569
print('569',sp.solveset(sp.Abs(3*x-2)-sp.Abs(x-4)<=2,x,sp.S.Reals))
print('638',sum(abs(t+1)+abs(t-2)<5 and 2*t+3<5 for t in range(-50,50)))
# P26
print('P26',sum('A' in p and 'B' in p and abs(p.index('A')-p.index('B'))==1 for p in I.permutations('ABCDEF',5)))
# fin-26
c=0
for k in range(1,5):
    n=6-k
    if n<=5: c+=math.perm(5,n)*math.comb(n+1,k)
print('fin26',c)
# fin-19
E=[('A',b) for b in('B1','B2','B3','B4')]+[('C1','B1'),('C1','B2'),('C2','B2'),('C2','B3'),('C3','B3'),('C3','B4'),('C4','B4'),('C4','B1')]
V=['A','B1','B2','B3','B4','C1','C2','C3','C4']; print('fin19',sum(all(d[a]!=d[b] for a,b in E) for d in (dict(zip(V,p)) for p in I.product(range(3),repeat=9))))
G=[(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)]; print('629',sum(all(p[a]!=p[b] for a,b in G) for p in I.product(range(4),repeat=6)))
# fin-8
print('fin8',min(5*n+18+n for n in range(1,300) if (5*n+18)//7==n-2))
# fin-10
r=[]
for k in range(-60,200):
    P=sp.Poly(x**3+(k-8)*x**2-(3*k-26)*x+2*k-28,x); import numpy as np; R=[z.real for z in np.roots([1,k-8,26-3*k,2*k-28]) if abs(z.imag)<1e-7]
    if len(R)==3 and min(abs(a-b) for a,b in I.combinations(R,2))>1e-3 and sum(z>1e-9 for z in R)==1 and sum(z<-1e-9 for z in R)==2: r.append(k)
print('fin10',sum(r),r)
# fin-3
# (a+2)(b+2)(c+2)=12+2k+4*8+8=90
print('fin3',(90-12-32-8)//2*2)
# mid-36, 628
print('mid36',[(m,n) for m in range(1,200) for n in range(1,20) if 2*m*n+2*m+n*n+n==132])
print('628',sum(m for m in range(-300,300) if (m**3+16*m-8)%(m*m+8)==0))
# P9
print('P9',sum(a for a in range(-50,50) if (a+1)**2-4*(a*a-a+1)<0 and a*a-8<0))
# mid-39
T=[(m,n) for m in range(1,300) for n in range(1,300) if m**3-4*m*m*n+m*n*n+6*n**3==0]
print('mid39',{n for m,n in T if m==2},all(n%2==0 for m,n in T if m%2==0),all(m%5 for m,n in T))
# 353
def pr(v): return v>1 and sp.isprime(v)
print('353',sum(n for n in range(1,31) if any(pr(k**4+4*k*k-n*n-2*n+3) for k in range(0,200))))
# 617, 86, 71
print('617',[a for a in range(1,40) if sum(t*t-(a+3)*t+3*a<0 for t in range(-50,90))==2])
# 1001 663
print('1001',sum(1 for k in range(-50,50) if k*k-k>=0 and all(t*t-2*k*t+k>0 for t in [i/10 for i in range(-1000,-49)]+[i/10 for i in range(50,1001)])))
print('663',max(k/100 for k in range(-1000,1000) if all((t/50)**2-2*(k/100)*(t/50)-3*(k/100)**2>=-1e-9 for t in range(150,251))))
print('480',[k for k in ()])
# 서울여고-18
best=[]
for c in range(-60,200):
    # P(x) deg3 = (x-1)[a+b(x-2)+c(x-2)(x-3)] , 3x^2-9x+12=3(x^2-3x+4) 나눔 -> 괄호 = c(x^2-3x+4)
    b=c*2; a=0
    q=sp.Poly(a+b*(x-2)+c*(x-2)*(x-3)-c*(x**2-3*x+4),x)
    A,B=sp.symbols('A B'); s=sp.solve(sp.Poly(A+B*(x-2)+c*(x-2)*(x-3)-c*(x**2-3*x+4),x).coeffs(),[A,B],dict=True)
    if c and s:
        a,b=s[0][A],s[0][B]; v=3*a+6*b+6*c
        if v>300: best.append(a+b+c)
print('서울여고18',min(best))
# 784
a,b,c,d=sp.symbols('a b c d'); F=a*(x-1)*(x-2)*(x-3)+b*(x-1)*(x-2)+c*(x-1)+d
s=sp.solve(sp.Poly(sp.rem(sp.expand(F),x**2-3*x+2,x)-3*x+2,x).coeffs()+sp.Poly(sp.rem(sp.expand(F),x**2-4*x,x)-2*x+10,x).coeffs(),[a,b,c,d],dict=True)[0]; print('784',s[b]+s[c])
# 477
print('477',sp.rem(sp.expand(x**24+x**12+1),x**2+x+1,x)); print('476',(7**50+7**30+8)%6+2**103%5,2027**10%2026,2025**11%2026)
# 471 448
r7=sp.sqrt(7)-2; print('471',sp.radsimp(sp.expand(2*r7**4+9*r7**3-5*r7**2+3*r7+3)/sp.expand(r7**3+4*r7**2-3*r7+6)))
r5=(1+sp.sqrt(5))/2; print('448',sp.expand(r5**3+2*r5+5)); r=(-5+sp.sqrt(21))/2; print('805',sp.nsimplify(sp.N(r**3-2*r**2-3*r+7-3/r-2/r**2+1/r**3,30),rational=True))
print('717',math.sqrt(20*22*23*25+9),'365',Fr(100**4-13*100**2+36,100*98+191),'337',99**3+3*99**2+3*99+1,101**3-99*10101,Fr(1098**3+1,1097**2+1098),Fr(2026**3+64,2028**2-8*2026+12))
al=sp.roots(x**2+x-3); print('780',sp.simplify(sum(1/(z**2+2*z-1) for z in al)),'야탑',sp.simplify((lambda p,q:2*q/(p*p+4*p-2)+2*p/(q*q+4*q-2))(*sp.solve(x**2+5*x-2))))
# mid-58
for k in(1,2,3): pass
a1,b1=sp.solve(x**2-x-1); print('58',sp.N(sp.I*sp.sqrt(-a1*b1)/(sp.sqrt(a1)*sp.sqrt(b1))-sp.sqrt(b1/a1)*sp.sqrt(a1/b1)))
a1,b1=sp.solve(x**2+8*x+1); print('운유22',sp.simplify(sp.expand((sp.sqrt(a1)+sp.sqrt(b1))**2)),sp.N((sp.sqrt(a1)+sp.sqrt(b1))**2))
print('5',[(i,j) for i in range(-9,10) for j in range(-9,10) if i*i-3*i*j+2*j*j==14 and i*i-2*i*j-3*j*j==0], '930',sp.solve(x**3-4*x**2+9*x-10))
# 태원고-5: a,b-a.. 조립제법 -1 세 번: P=((a(x+1)+R3)(x+1)+R2)(x+1)+R1
# 267
print('ok')
