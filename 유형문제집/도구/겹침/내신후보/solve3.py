from sympy import *
import itertools as I
from fractions import Fraction as Fr
x,a,b,c,d,k,m,n,t,A=symbols('x a b c d k m n t A')
def P_(i,*v): print(i,*v)
P_(958,'a+b=4,ab=2 ->12', N(cbrt(20+14*sqrt(2)))**2+N(cbrt(20-14*sqrt(2)))**2)
P_(823,factor((x**2-2*x-1)*(x**2-2*x+2)-10)); 
s=solve(Poly(expand(x**4+2*x**3+a*x**2-2*x+4-(x-1)*(x+b)*(x**2+c*x-4)),x).coeffs(),[a,b,c],dict=True); P_(799,s,[sum(u.values()) for u in s])
P_(401,len({aa for aa in range(-60,61) for bb in[1-aa] if 1<=-aa*bb<=60}))
# 398
P_(398,'-2a-4... sum', '{-a,-a,4-a,-4-a}'); 
# 807 P=x^2+..  (P-x)^2=(u+a)(u+a+4)+k , u=x^2-ax -> u^2+(2a+4)u+a^2+4a+k 완전제곱 : k=4 -> (u+a+2)^2
for sg in(1,-1):
    P=x+sg*(x**2-A*x+A+2); aa=solve(P.subs(x,0)-5,A); P_(807,sg,aa,[P.subs(A,v).subs(x,v) for v in aa])
# 887
for l in(1,3,-1,-3,Rational(1,2)): pass
P_(887,'A=3x(x-2),B=x(x-4): P(5)=(45+5)/2=',25)
P_(845,'m=2a,n=12-a^2 : max',13)
P_(309,max(2*m_-n_ for m_ in range(-4,5) for n_ in range(-4,5) if m_*m_+n_*n_==10))
P_(764,min((aa+bb,aa,bb) for aa in range(1,40) for bb in range(1,40) if aa!=5 and (2*bb-11>=0 or False) and 10-2*aa<0))
def prime(v): return v>1 and isprime(v)
P_(353,[nn for nn in range(1,31) if any(prime(kk**4+4*kk*kk-nn*nn-2*nn+3) for kk in range(0,300))])
# 4
P=x**2-9*x+7+4*x+3; P_(905,P.subs(x,6)); P_(348,(2*(x**2-4*x+2)-4*x+1).subs(x,1)); P_(396,'(2(x²+2x+2)-x-1)/2 ->3/2')
s=[(aa,-9-aa*9*0) for aa in[0]]; P_(759,'a+b: -a-9=-b, 9a=18 → a=2,b=11 →',13); P_(860,'-a+3=5→a=-2; b=-a*3=6 →',4)
for i,poly,f in((780,x**2+x-3,lambda al,be:1/(al**2+2*al-1)+1/(be**2+2*be-1)),(367,x**2+4*x-3,lambda al,be:be/(al**2+5*al-2)+al/(be**2+5*be-2)),(322,x**2-5*x+10,lambda al,be:1/(al**2-2*al+10)+1/(be**2-2*be+10))):
    al,be=solve(poly,x); P_(i,simplify(f(al,be)))
al,be=solve(x**2+4*x+2,x); u,v=1/(al**2+5*al+2),1/(be**2+5*be+2); P_(824,simplify(-2*(u+v)),simplify(2*u*v))
P_(437,[Rational(4)+0, 'm=1+r,', solve([k+3*k-m,3*k*k-m+1],[k,m])])
L=[]
for nn in range(1,300):
    r1,r2=solve(x**2-6*x+6-nn,x); v=(Abs(max(r1,r2))-Abs(min(r1,r2)))/3; v=simplify(v)
    if v.is_Integer and v>0: L.append(nn)
    if len(L)==2: break
P_(832,L)
P_(372,'x²+3/4x+3/4 →3/4'); 
# 844 : z+zbar∈{4,-2}, zzbar=4
P_(844,'need question')
# 5
g=lambda K: max((K-1)**2+2,(K+1)**2+2); P_(267,[solve((k-1)**2-2,k),solve((k+1)**2-2,k)])
P_(327,solve((k**2-3*k)-(k-4)-16,k))
# 417: 교점 α>β; S=((α+a)^2+(β+a)^2)/2 ; α+β=-1, αβ=a-4
S=expand(((-1)**2-2*(a-4)+2*a*(-1)+2*a**2)/2); P_(417,S,S.subs(a,1))
P_(987,'교점 1,4: 높이함수 -x²+5x-4 최대 9/4; 넓이=1/2*3*9/4=',Rational(27,8))
h=x**2-6*x+8; P_(475,'a=-6,b=8 a+b=2: f=x²-4x+0,g=x²+4x-12', roots(x**2-4*x),roots(x**2+4*x-12))
f=x**2+7*x+13; mm=1; P_(332,[ (aa,expand(f-((x+aa)**2+x+4))) for aa in(3,-5)])
P_(459,36-20); pp=9-16; P_(439,'p',pp,'A,B',roots(x**2-6*x+pp),'q: line thru A(-1,0): q=1, C:',roots(x**2-7*x+pp-1),'area',Rational(1,2)*8*9)
f=-Rational(4,15)*(x+5)*(x-3); P_(326,f.subs(x,10))
P_(888,(3*(x-2)**2+2).subs(x,5)); P_(825,'A(s,s+3),B(-s/2..)', maximum((Abs(0)+(-Rational(3,2)*t))*(t+3),t,Interval(-3,0)))
f=x*(2*x-4); P_(720,f.subs(x,-2),f.subs(x,1),f.subs(x,-2)+f.subs(x,1)); P_(702,'ㄱ D=13>0; ㄴ D=36-4(k+1)<0 → k>8 → 9 X; ㄷ 25-8(4-k)=0→k=7/8 X')
