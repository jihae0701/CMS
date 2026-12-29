from sympy import *
import itertools as I, numpy as np
from math import comb,factorial
x,y,a,b,c,k,m=symbols('x y a b c k m')
def P_(i,*v): print(i,*v)
s=solve([6*a**2-2*pi*b**2+2*pi*a*b-(864+64*pi)],[a]); P_(1032,[(A,B) for A in range(1,40) for B in range(1,20) if 6*A*A==864 and -2*B*B+2*A*B==64 and A>2*B])
L=[M for M in range(-500,501) if (M**3+16*M-8)%(M*M+8)==0]; P_(628,L,sum(L))

s=solve(Poly(rem(x**3+a*x**2+b*x+15,x**2-2*x+5,x),x).coeffs(),[a,b]); P_(800,s,roots((x**3+a*x**2+b*x+15).subs(s)),'다른 두 근 곱=-15/(1-2i)=')
P_(930,roots(x**3-4*x**2+9*x-10)); 
s=solve([x**2-3*x*y+2*y**2-14,x**2-2*x*y-3*y**2],[x,y]); P_(5,[simplify(u*v) for u,v in s])
s=solve([3*x**2+2*x*y-y**2,x**2+y**2-10],[x,y]); P_(968,[simplify(u+v) for u,v in s])
s=solve([x**2-4*x*y+3*y**2,3*x**2-2*y**2-10],[x,y]); P_(507,[simplify(u*u+v*v) for u,v in s])
P_(71,sum(sum(1 for X in range(-60,60) if X*X-(3*T-8)*X+2*T*T-13*T+15<=0) for T in range(-5,0)))
# 943
P_(943,[Z for Z in range(-10,11) if (5-Z)**2-2*(25-Z*Z)<=0], sum(Z for Z in range(-10,11) if (5-Z)**2-2*(25-Z*Z)<=0))
P_(50,'(a+1)(a+2) on [-1,1/7] min 0 (판별식 -7a²-6a+1>=0)'); P_(1002,sum(1 for K in range(1,101) if K*K+16*K-192>=0))
cnt=lambda A,B: sum(1 for X in range(-1,6) if abs(X-A)<B)
P_(579,cnt(1,1),max(cnt(3,B) for B in range(1,20)),[B for B in range(1,20) if cnt(3,B)==7][:1],[A for A in range(1,30) if cnt(A,2)==0][:1])
# 944 f=2(x-p)^2+x, g=-(x-q)^2+x p<q f(2)=2,g(2)=-2
P_(944,[(p,q,[X for X in range(-50,50) if 2*(X-p)**2-(X-q)**2+2*X<=0]) for p in[2] for q in(0,4) if p<q])
# 971
P_(971,'검산 아래')
for M,A,B in [(1,Rational(1,3),-1)]: pass
sols=set()
for sgn in(1,-1):
    # 해: -2<=x<=0 or 2<=x<=4 → m=1, 한쪽 |x-1|<=3 다른 쪽 |x-1|>=1
    # a>0,b<0: f<=0: (x-1)^2<=-3b/a=9 ; g<=0: (x-1)^2>=3/b.. b<0 → 항상 (3/b<0) → 불가
    pass
aa,bb=symbols('aa bb'); P_('971a',solve([-3*bb/aa-1,3/bb-9],[aa,bb]),'(a<0,b>0)',solve([-3*bb/aa-9,3/bb-1],[aa,bb]))
# 560 M=(2+√7)/9,m=-1/3
r=roots(36*k**2-0,k); P_(560,'D1:',solve((1-8*k)**2-4*(7*k**2+Rational(7,12)),k),'D2:',solve((1-4*k)**2+20*k**2-Rational(7,3),k))
P_(89,'|a²-10a|=24',solve(a**2-10*a-24),solve(a**2-10*a+24))
P_(1001,[K for K in range(-20,20) if K*K-K>=0 and -5<K<5 and 25+11*K>0 and 25-9*K>0])
P_(663,solve(9-6*k-3*k**2,k)); P_(975,'-k*2-2<=0 → k>=-1')
xs=np.linspace(-30,30,600001)
ok=xs[np.abs(1*0+ -1*xs+0)-np.abs(xs+25)<=-5+1e-9] if False else None
A_=-1.; ok=xs[np.abs(A_*xs+0)-np.abs(-A_*xs+25)<=5*A_+1e-9]; P_(520,ok.min(),ok.max())
A_=-1.;B_=-2.;C_=3.; ok=xs[np.abs(A_*xs+B_)+np.abs(B_*xs+C_)<=5+1e-9]; P_(1026,ok.min() if len(ok) else None,ok.max() if len(ok) else None)
P_(178,sum(A for A in range(-20,20) if 18-A*A>-3*A)); 
P_(985,[N for N in range(1,80) if sum(1 for X in range(-60,60) if 3*abs(X-1)+2*abs(X+2)<N)==7]); P_(1035,[N for N in range(1,80) if sum(1 for X in range(-60,60) if 3*abs(X-1)+abs(X+2)<=N)==13])
# 280
P_(280,[K for K in [i/1000 for i in range(-3000,5000)] if (lambda r:abs(r[0].imag)<1e-9 and abs(r[1].imag)<1e-9 and abs(r[0]-r[1])>1e-9 and all(0<u.real<1 for u in r))(np.roots([1,2*K-3,K*K-4*K+3]).astype(complex))][::249])
ks=[i/2000 for i in range(-20000,20000) if i]; g=[K for K in ks if (lambda r:max(abs(r.imag))<1e-9 and min(r.real)>-1 and min(r.real)<0 and 1<max(r.real)<2)(np.roots([K,-(K*K-13),-7]).astype(complex))]; P_(951,min(g),max(g),float((2+sqrt(42))/2))
P_(51,[N for N in range(1,60) if not any((X<1 or X>3) and 3*X*X-4*(N-1)*X+(N-1)**2<0 for X in range(-50,200))])
def ex(A):
    f=lambda X:10*X+5<5*X+2*A<-5*X*X+10*X+2*A*X
    X=np.linspace(-50,200,2500001); return ((10*X+5<5*X+2*A-1e-9)&(5*X+2*A<-5*X*X+10*X+2*A*X-1e-9)).any() and not any(f(v) for v in range(-50,200))
P_(581,[A for A in range(1,40) if ex(A)])
P_(473,[A for A in range(-20,20) if 9+4*(1-A)<0 and 4+4*(7-A)>0]); 
P_(534,[X for X in range(-6,7) if 2-abs(X)<X-2]); P_(638,[X for X in range(-20,20) if abs(X+1)+abs(X-2)<5 and 2*X+3<5])
P_(227,[(S,3*S+4) for S in range(3,60) if 7*(S-3)+1<=3*S+4<=7*(S-3)+3]); P_(9,[A for A in range(-20,20) if (A+1)**2-4*(A*A-A+1)<0 and A*A-8<0])
P_(237,comb(10,3)-20)
P_(68,'직선',comb(9,2)-6+2,'삼각형',comb(9,3)-2)
import itertools as it
P_(82,sum(1 for p in it.permutations('ABC') if abs(p.index('A')-p.index('B'))==1)*sum(1 for p in it.permutations('ABCD') if abs(p.index('A')-p.index('B'))==1))
P_(498,sum(1 for p in it.permutations(['1a','1b','2a','2b','3a','3b']) if all(p.index(z)%2==1 for z in('2a','2b')) and all(p[i][0]!=p[i+1][0] for i in range(5))))
P_(266,[N for N in range(1,80) if 4*(N-6)<3*N+8<=4*(N-5)])
