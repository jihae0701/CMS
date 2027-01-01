import mpmath as mp; mp.mp.dps=60
N=mp.mpf(10)**9; s=mp.sqrt
def ok(k,v,w,t=1e-5): print(k,'OK' if abs(v-w)<t else '### %s %s'%(mp.nstr(v,10),w))
ok(1,3*5,15); 
ok(2,(3+3*2,2*3-2)==(9,4),1); ok(3,mp.mpf(-2-16)/(-8+2),3)
a=N; b=5-2*a; ok(4,(3*a-b)/(a+2*b),-mp.mpf(5)/3)
f=lambda n:4*n+1; ok(5,f(3*N)/(f(N)+f(N+1)),1.5)
n=3000; ok(6,mp.mpf((n+1)*(5*n-1))/sum(4*k-1 for k in range(1,n+1)),2.5,1e-2)
ok(7,mp.mpf(sum(7-4*(k-1) for k in range(1,n+1)))/(n*n+3*n),-2,1e-2)
ok(8,(6*N+1)/(2*N-2),3); ok(9,4/(N*N+1)*(3*N*N+5*N-2),12)
ok(10.1,(6*N**2-N+3)/(2-3*N**2),-2); ok(10.2,s(4*N*N-3*N+1)-2*N,-.75); ok(10.3,1/(s(N*N+6*N)-N),mp.mpf(1)/3)
ok(11,s(9*N*N+12*N)-3*N,2); ok(12,s(N+3)*(s(4*N+8)-2*s(N)),2)
g=lambda n:4*n-3; ok(13,(g(2),g(5))==(5,17),1); ok(13.1,s(N)*(s(g(N+3))-s(g(N))),3)
ok(14,all(4*k*k-k>0 and 4*k*k-k<4*k*k+3*k+2 for k in range(1,99)),1)
for h in (lambda n:4*n*n-n,lambda n:4*n*n+3*n+2): ok(14.1,(N*N+6*N)/h(N),.25)
ok(15,all((3*k-1)**2<=9*k*k+6*k for k in range(1,999)),1)
for h in (lambda n:(3*n-1)/(n+2),lambda n:s(9*n*n+6*n)/(n+2)): ok(15.1,(4*N*N+5*N)*h(N)/(3*N*N+1),4)
F=lambda x:2*x*x+3*x+4; ok(16,all(2*k*k+3*k<=F(k)<=2*k*k+3*k+5 for k in range(1,99)) and F(0)==4,1)
from fractions import Fraction as Q
conv=lambda r:-1<r<=1
ok(17,all((conv(x-2) and conv((3-2*x)/3))==(1<x<3) for x in (Q(k,12) for k in range(-60,100))),1)
S=lambda n:(n+1)*mp.mpf(5)**n; ok(18,(S(5000)-S(4999))/S(5000),.8,1e-3)
ok(19,(mp.mpf(2)**300+mp.mpf(6)**302)/(mp.mpf(2)**301+4*mp.mpf(6)**300),9)
for m in (1,2,7):
    x=Q(6**m+2*2**m,7); y=Q(3*6**m-2**m,7); ok(20,x+2*y==6**m and 3*x-y==2**m,1)
ok(20.1,(3*mp.mpf(6)**90-mp.mpf(2)**90)/(mp.mpf(6)**90+2*mp.mpf(2)**90),3)
sg=lambda e:sum(2**k for k in range(e+1)); ok(21,mp.mpf(sg(60))**2/sg(120),2)
h=lambda r,n=4000:(2*mp.mpf(r)**(n+1)+mp.mpf(r)**n+11)/(mp.mpf(r)**n+1)
ok(22,[r for r in [Q(k,20) for k in range(1,200)] if abs(h(mp.mpf(r.numerator)/r.denominator)-7)<1e-9]==[1,3],1)
q=lambda m,n=3000:((mp.mpf(m)/5)**(n+1)+4)/((mp.mpf(m)/5)**n+1); ok(23,sum(m for m in range(1,200) if abs(q(m)-4)<1e-9),30)
v=lambda x,n=500:(2*mp.mpf(x)**(2*n+1)+6)/(mp.mpf(x)**(2*n)+3); ok(24,v(-3)+v(-1)+v(mp.mpf(1)/3),-3)
