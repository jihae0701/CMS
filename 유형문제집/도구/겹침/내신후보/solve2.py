from sympy import *
import itertools as I
x,a,b,c,d,e,k,m,n,p,q,t,r=symbols('x a b c d e k m n p q t r')
def P_(i,*v): print(i,*v)
def ident(E,vars_): return solve(Poly(expand(E),x).coeffs(),vars_,dict=True)
s=ident(6*x**2-3-a*(x+1)*(x-2)-b*(x+1)-c,[a,b,c])[0]; P_(696,s[a]*s[b]*s[c])
s=ident(a*(x+1)**3+b*(x-1)**2+c-(4*x**3+10*x**2+16*x+8),[a,b,c]); P_(388,s,[2*u[a]+3*u[b]+u[c] for u in s])
s=ident(a*(x**2+1)-b*(2*x**2-x)+c-1,[a,b,c])[0]; P_(876,sum(s.values()))
# 742: f=(x3+3x2+2x)Q+ax2+bx ; mod x2+3x+2
P_(742,ident(rem(a*x**2+b*x,x**2+3*x+2,x)-(-x-6),[a,b]))
P_(346,interpolate([(-1,3),(2,9)],x).subs(x,3))
# 725 f=quad g=lin
f=a*x**2+b*x+c; g=d*x+e
s=solve(Poly(expand(f*g-((x*g-x**2)*(-2*x**2+2*x+1)+f-2*g.subs(x,x**2))),x).coeffs(),[a,b,c,d,e],dict=True); P_(725,s,[simplify((f+g).subs(u).subs(x,2)) for u in s])
g3=d*x**3+e*x**2+p*x+q
s=solve(Poly(expand(f*g3-((f-2*x**2)*(x**2-3*x+3)+f+x*g3)),x).coeffs(),[a,b,c,d,e,p,q],dict=True); P_(906,s,[simplify(f.subs(u).subs(x,2)) for u in s])
# 418 f=(x-1)^2*2R+R, R=ax+b, f(1)=5
R=a*x+b; f=(x-1)**2*2*R+R; r3=rem(expand(f),expand((x-1)**3),x); s=solve([f.subs(x,1)-5,r3.subs(x,2)-9],[a,b],dict=True); P_(418,s,[r3.subs(u).subs(x,3) for u in s])
f=a*x**3+b*x**2+c*x-4; s=solve([f.subs(x,1)+8,diff(f,x).subs(x,1),f.subs(x,2)],[a,b,c],dict=True)[0]; P_(768,quo(f.subs(s),x-2,x).subs(x,3))
P_(482,(25-15)/2); 
s=solve([(a+b)*3-21,(-2*a+b)*(-8+12+4+1)-9],[a,b]); P_(304,2*s[a]+s[b])
P=x**2+a*x+b;Q=x+c
s=solve([P.subs(x,0)-Q.subs(x,0),discriminant(P-Q,x),(P+Q).subs(x,-3)-13],[a,b,c],dict=True); P_(307,s,[P.subs(u).subs(x,-1) for u in s])
P_(476,(7**50+7**30+7+1)%6+2**103%5)
f1=[factor_list(x**4-2*x**3-7*x**2+8*x+12)[1]]; P_(704,f1)
P_(723,factor_list(x**4+4*x**3-x**2-16*x-12)[1])
for i,F,lead,cond in((704,x**4-2*x**3-7*x**2+8*x+12,-1,lambda f:f.subs(x,4)==-10),(723,x**4+4*x**3-x**2-16*x-12,1,lambda f:f.subs(x,4)==14)):
    L=[u for u,_ in factor_list(F)[1]]; L=[u for u in roots(F,x) for _ in range(roots(F,x)[u])]
    for co in I.combinations(L,2):
        f=lead*prod([x-u for u in co]); g=cancel(F/f)
        if cond(f): P_(i,'g2',g.subs(x,2),'g0',g.subs(x,0))
f=a*(x-1)*(x-2)*(x-3)+b*(x-1)*(x-2)+c*(x-1)+d
s=solve([f.subs(x,1)-1,f.subs(x,2)-4,f.subs(x,0)+10,f.subs(x,4)+2],[a,b,c,d]); P_(784,s,s[b]+s[c])
F=x**6-2*x**4+1; P_(453,(F.subs(x,2)+F.subs(x,0))/2)
s=ident(a*(x-1)**2+b*(x-1)+c-x**2-5*x,[a,b,c])[0]; P_(672,sum(s.values()))
P_(741,'a+b=-3,ab=1 ->',-3+2)  # sqrt a sqrt b = -1 (둘 다 음수)
f=a*x**3+b*x**2+c*x+d; s=solve([f.subs(x,0)-4,f.subs(x,3)-7,f.subs(x,-1)-f.subs(x,1),f.subs(x,1)-f.subs(x,2)],[a,b,c,d]); P_(351,f.subs(s).subs(x,6))
f=(x**2+x+1)*(3*x+a)-12-6*x; s=solve(f.subs(x,-1),a); P_(399,f.subs(a,s[0]).subs(x,1))
P_(477,rem(x**24+x**12+1,x**2+x+1,x))
s=(x-1)**2*a+x+2; u=solve(s.subs(x,2)-3,a); P_(469,s.subs(a,u[0]).subs(x,3))
f=(x**3+1)*(x+3)+a*(x**2-x+1)+x-8; u=solve(f.subs(x,2)+3,a); P_(804,u,f.subs(a,u[0]).subs(x,0),rem(expand(f.subs(a,u[0])),x**3+1,x))
f=(x**3+1)*(x+2)+a*(x**2-x+1)+x-6; u=solve(f.subs(x,1)+2,a); P_(331,f.subs(a,u[0]).subs(x,0))
P_(763,(6+8)); P_(370,Poly(expand((x-1)*(x-2)*(x-3)+x+1),x).all_coeffs())
f=(x-2)*((x-1)*(x**2+x*0+0)+0)
# 903: 2단 조립제법: Q2 = x^2-2x+8, 둘째 나머지 3?  1|.. 결과 1 -2 8 3  -> x-1로 나눈 몫 x^2-2x+8, 나머지 3 ; 첫 나머지 e
P_(903,'?')
P_(783,(-2-(-2))) 
