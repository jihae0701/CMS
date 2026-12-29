from sympy import *
import itertools as I
x,y,z,a,b,c,k,m,n,p,q,t=symbols('x y z a b c k m n p q t',real=True)
def P(i,v): print(i,v)
# 1단원
s=[r for r in solve([6*x**2+6*(8-x)**2-240],x)]; P(464,[simplify(r[0]**3+(8-r[0])**3) for r in s])
P(466,"a3: "+str(simplify(5**3-3*5*((25-31)//2)+3*((25-31)//2)/Rational(-3,5)))+" + "+str((3*2-1)))
P(681,simplify(Rational(-1,2)))
P(448,simplify(((1+sqrt(5))/2)**3+(1+sqrt(5))+5))
r=(-5+sqrt(21))/2; P(805,simplify(r**3-2*r**2-3*r+7-3/r-2/r**2+1/r**3))
P(390,Poly(expand((x-1)**3+2*(x-1)*(x**2+2*x+3)+(x**2+2*x+3)**2),x).coeff_monomial(x**2))
P(874,Poly(expand((2*x**3-x**2+3*x)*(-x**3+4*x**2+x-2)),x).coeff_monomial(x**2))
P(884,[ (u,v) for u,v in I.product(range(1,60),repeat=2) if u*u+v*v==34 and 2*(u*v+4*u+4*v)==94])
P(822,(14**2-72)); P(699,('need S',(16**2-144)))
P(810,sqrt(Rational(86-6,4)**2-320)); 
ks=symbols('ks',positive=True);X=sqrt(ks+1)+sqrt(ks);Y=sqrt(ks+1)-sqrt(ks); P(830,[simplify((1/(X**2+Y**2)*(1/X**4+1/Y**4)).subs(ks,v)) for v in(3,Rational(7,2),4,Rational(9,2),5)])
P(787,simplify((sqrt(5)+1)**3-(sqrt(5)-1)**3)); P(837,simplify(expand((sqrt(5)+sqrt(2))**3+(sqrt(5)-sqrt(2))**3)))
P(877,simplify(expand((sqrt(6)-1)**3+(sqrt(6)+1)**3))); P(339,99**3+3*99**2+3*99+1); P(468,(pow(2023,2024,10)-pow(2022,2025,10))%10)
P(859,Rational((79**3+1)*(79**2+2*79-3),(79**2-1)*(79**2-79+1))); xv=sqrt(7)-2; P(471,radsimp(simplify((2*xv**4+9*xv**3-5*xv**2+3*xv+3)/(xv**3+4*xv**2-3*xv+6))))
# 245
P(245,solve([64+x**2-16-y**2,4*x+2*y-70],[x,y]))
# 440
S=solve([a+b-4],[a]); 
al,be=symbols('al be',positive=True); 
sols=solve([al**2+be**2-16, al**2*be**2-Integer(4*4*3)],[al,be]); P(440,[simplify((be/al+al/be)**2).subs({al:u,be:v}).simplify() for u,v in sols])
# 483: AB=AC=8, BP, AD
# 762
P(365,Rational(100**4-13*100**2+36,100*98+200-9)); 
