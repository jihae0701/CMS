# 바꾼 문제 답 검산(컴퓨터)
from sympy import *; from itertools import product; import math
x,y,a,b,c,k=symbols('x y a b c k'); O={}
def rem_(f,g): return expand(rem(Poly(expand(f),x),Poly(expand(g),x)).as_expr())
O['1-41']=[simplify(((x+1)*(x+2)*(x+4)*(x+5)).subs(x,r)) for r in solve(x**2+6*x-2)]
O['1-42']='증명: '+str([simplify(v) for v in [0]])
O['1-44']=((x-1)*sum(x**i for i in range(8))).subs(x,2)
r=[t for t in Poly(x**4-14*x**2+1).nroots() if t>0]; O['1-45']=[(t**3+4*t+4/t+1/t**3).round(6) for t in r]
s=[2,4,5]; O['1-46']=(4*sum(s),sum(t*t for t in s),4*4*25+16*25+4*16, 40)
O['1-48']=(1-2+3,1+4+9,-6,1+16+81); A=[(3-sqrt(2)+4-3-sqrt(2))/2]; aa=A[0]; bb=3-sqrt(2)-aa; cc=4-aa; O['1-50']=(simplify(bb+cc),simplify(aa**2+bb**2+cc**2+aa*bb+bb*cc+cc*aa))
O['1-55']=2**7-1; X=(sqrt(6)+sqrt(2))/2; Y=(sqrt(6)-sqrt(2))/2; O['1-56']=(simplify((X+2*Y)**2+(2*X-Y)**2),simplify(X*Y),simplify(X**5+Y**5)); O['1-58']=(2*(12+15+20),2*(9+16+25),4*12); O['1-59']=(4*sqrt(20+16))
O['1-64']=Rational('2.99')**3*10**6; O['1-65']=Rational(1098**3+1,1097**2+1098)
S=solve(Poly(expand(a*x*(x-1)+b*(x-1)*(x+2)+c*x*(x+2)-(6*x**2+x-4)),x).coeffs(),[a,b,c]); O['2-2']=S[a]-S[b]+S[c]
S=solve(Poly(expand((a*x**2+b*x*y+c*y**2-2).subs(x,3*y+1)),y).coeffs(),[a,b,c]); O['2-6']=S[a]-S[b]+S[c]
# 2-15: f(x)=x(x+1)(x-1)... f(0)=-4,f(-1)=-2,f(1)=0
f=interpolate([(0,-4),(-1,-2),(1,0)],x); O['2-15']=(rem_(f,x**2+x),rem_(f.subs(x,x+1),x**3+3*x**2+2*x))
S=solve(Poly(expand(3*x**2-5*x+4-a-b*(x-1)-c*(x-1)*(x-2)),x).coeffs(),[a,b,c]); O['2-40']=sum(S.values())
O['2-41']=max(m*m+n*n for m in range(-9,10) for n in range(-9,10) if m+n*n-2*n==0 and m*m-m==0)
f=2*x*(x-1)*(x-2); O['2-45']=(expand((x+1)*f-(x-2)*f.subs(x,x+1)),f.subs(x,3),rem_(f,x**2+x+1).subs(x,10))
f=x/2-Rational(3,2); O['2-46']=rem_(f**101,f**2-1).subs(x,9)
R=-4*x**2+9*x-2; O['2-48']=(rem_(R,x**2-x+1),R.subs(x,1),factor(x**3-2*x**2+2*x-1))
q=(x-3)*(x+7)-2; f=expand((x**2+3*x+9)*q+2*x-1); O['2-49']=rem_(f,x**3-27).subs(x,-3)
P=Poly(expand((x+2)**5+2*(x+2)**3-3),x).all_coeffs()[::-1]; O['2-60']=P[1]+P[3]+P[5]
O['2-61']=(12*Rational('1.01')**3-20*Rational('1.01')**2+5*Rational('1.01')+6)*10**6
R=2*x**3-5*x**2+2*x+5; O['2-84']=(rem_(R,(x-1)**3),R.subs(x,-1)); f=R+(x+1)*(x-1)**3*symbols('t'); t=symbols('t'); O['2-84 있음']=solve(Poly(expand(rem(Poly(expand(f),x),Poly((x+1)**2,x)).as_expr()-(3*x-1)),x).coeffs(),t)
O['2-NEW']=rem_(x**2026+2*x**2025+3*x**2024+8,x**2-x+1).subs(x,1)
import cmath
kk=2; r=[(kk+s*math.sqrt(5)*kk)/2 for s in(1,-1)]; g=lambda K:[1j*cmath.sqrt(-p*q)/(cmath.sqrt(p)*cmath.sqrt(q))-cmath.sqrt(q/p)*cmath.sqrt(p/q) for p,q in[((K+math.sqrt(5)*K)/2,(K-math.sqrt(5)*K)/2)]][0]; O['4-55']=g(2.),g(5.)
r=solve(x**2-3*x+3); O['4-56']=simplify(1/(r[0]**2+2*r[1]-3)+1/(r[1]**2+2*r[0]-3))
ks=solve(4*k**2-3*k-4); O['4-74']=(simplify(ks[0]*ks[1]),[im((solve(x**2-2*K*x+3*K+4)[0]**3)).evalf(6) for K in ks],[N(K) for K in ks])
G=lambda p:min((i/1000)**2-4*p*i/1000+p*p+6*p for i in range(2001)); O['5-70']=min(G(p/50) for p in range(-500,501))+G(4)
F=10*x**2+6*x*y+2*y**2-2*x+6*y+17; S=solve([diff(F,x),diff(F,y)],[x,y]); O['5-91']=S[x]+S[y]+F.subs(S)
O['6-37']=[(m,n) for m in range(1,200) for n in range(1,200) if 2*m*n+2*m+n*n+n==132]
f=(x-2)*(x**2+4*x+7); O['6-70']=(f.subs(x,-1),-Poly(expand(f.subs(x,x-1)),x).all_coeffs()[-1])
z=lambda K:sum(n for n in range(-60,60) if n*n-n-(K*K+7*K+12)<0); O['7-56']=[i/20 for i in range(1,200) if z(i/20)==8]
O['7-81']=sum(A for A in range(-50,50) if -A*A+18>-3*A)
import numpy as np
def t830(K):
    r=np.roots([1,K-8,-(3*K-26),2*K-28]); return all(abs(v.imag)<1e-6 for v in r) and sum(v.real>1e-6 for v in r)==1 and sum(v.real<-1e-6 for v in r)==2 and len({round(v.real,3) for v in r})==3
O['8-30']=[K for K in range(-40,41) if t830(K)]
O['8-74']=max(i/100 for i in range(-2000,2001) if abs(i-200)<=abs(i-500)<-i+700)
O['8-89']=min(6*n+18 for n in range(1,200) if (5*n+18)//7==n-2)
O['8-93']=min(A for A in range(-20,20) if 9-4*A<0 or 8*A*A-8*(A+3)**2<0)
O['9-70']=sum(all(p!=q for p,q in [(v[0],v[i]) for i in range(1,5)]+[(v[4+i],v[i]) for i in range(1,5)]+[(v[4+i],v[i%4+1]) for i in range(1,5)]) for v in product(range(3),repeat=9))
def w(m,n): return 0
cnt=0
for v in product(range(6),repeat=6):
    L=[t for t in v if t]; 
    if len(set(L))==len(L) and v.count(0)<=4 and all(not(v[i]==0==v[i+1]) for i in range(5)): cnt+=1
O['9-81']=cnt
for i,v in O.items(): print(i,v)
