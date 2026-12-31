from sympy import *
import mpmath as mp
from q1 import Q as A; from q2 import Q as B
from collections import Counter
Q=A+B; print(len(Q),Counter(q['u'] for q in Q),Counter((q['u'],q['step']) for q in Q))
x,t,a,b,k,n=symbols('x t a b k n'); X=symbols('X',positive=True)
def ok(nm,v,w):
    d=abs(N(v-w)); print(nm,'OK' if d<1e-7 else f'### {N(v)} {N(w)}')
# 극한·합
sa=lambda f,nn:f(nn)
ok('1-1',limit((6*n-1)/(3*n+6),n,oo),2); ok('1-1b',limit((4*n+3)/(2*n+4),n,oo),2)
ok('1-2',limit((2*n**2+n-1)/(3*n**2+1),n,oo),Rational(2,3))
ok('1-3',len([K for K in range(-20,21) if -1<K/4<=1]),8)
f=lambda m:mp.mpf(m)*(mp.mpf(4)**m-mp.mpf(2)**m)/2; ok('1-5',f(10**6+1)/f(10**6),4) if 0 else print('1-5',mp.nstr(f(2001)/f(2000),6))
g=lambda m:(mp.mpf(9)**m+4)/mp.mpf(3)**m; print('1-6',mp.nstr(g(41)/g(40),8))
# 2-1: a_n=(2-c_n)/5^n, Σc=3
c=lambda m:3*mp.mpf(1)/2**m; an=lambda m:(2-c(m))/mp.mpf(5)**m; print('2-1',mp.nstr((3*an(40)+4*mp.mpf(10)**-40)/(an(40)+mp.mpf(5)**-39),8),6/7)
an=lambda m:4+6*mp.mpf(1)/2**m; print('2-3',mp.nstr(2*an(60)-240+mp.fsum(an(j) for j in range(1,61)),8))
ok('2-4',summation((-Rational(2,5))**n,(n,1,oo)),-Rational(2,7))
s=solve([3*a+b-11,a-2*b+1]); ok('2-5',4*s[a]-s[b],10)
th=atan(Rational(12,5)); ok('2-6',sin(th)**2/(1-cos(th)),Rational(18,13)); ok('2-7',1/(1-cos(2*pi/3)),Rational(2,3)); ok('2-8',64*pi*2,128*pi)
K=mp.mpf('1e-9'); print('3-1',mp.nstr((2*mp.log(1+K)/mp.log(5))/(K-(mp.mpf(1)/5)**(mp.log(1+K)/mp.log(5))+1),8),float(1/log(5)))
ok('3-3a',limit(2*E*log(x)/(x**2+2*x-3),x,1),E/2); ok('3-3b',limit((2*exp(x)-2*E)/(x**2+2*x-3),x,1),E/2)
ok('3-4',limit((t**2+exp(6*t)-1)/(2*t),t,0),3); ok('3-5',-2*limit((X**2*log(X)-2*X+2)/(X**4-1),X,1),Rational(1,2))
av=Rational(1,2)**Rational(1,10); ok('3-6',diff(25+60*av**t,t).subs(t,10),-3*log(2)); ok('3-7',Rational(1,3)*diff(6*x*(log(x)-1),x).subs(x,E),2)
al,be=symbols('al be'); r=nsolve([3*sin(al)+cos(be)-2,3*cos(al)-sin(be)-sqrt(3)],[al,be],[0.3,0.9]); ok('4-2',sin(r[0]-r[1]),-Rational(1,2))
ok('4-3',Rational(1,2)*4*5*sqrt(2)*sin(atan(Rational(1,4))+atan(Rational(3,5))),10)
ok('4-4',sin(pi-asin(Rational(4,5))-acos(Rational(5,13))),Rational(56,65)); F=3*sin(x)-sqrt(3)*cos(x); ok('4-5a',F.subs(x,pi/6),0); ok('4-5',diff(F,x).subs(x,pi/6),2*sqrt(3))
xx,yy=1+3*cos(t),4-3*sin(t); al0=atan(Rational(1,2)); ok('5-1',(diff(yy,t)/diff(xx,t)).subs(t,al0),2); ok('5-1b',sec(al0)**2,Rational(5,4))
ok('5-2',limit(3*t**2/(2-2*cos(2*t)),t,0),Rational(3,4)); y=symbols('y'); G=2*x**3-y**3+6*x*y+8; ok('5-3a',G.subs({x:0,y:2}),0); ok('5-3',(-diff(G,x)/diff(G,y)).subs({x:0,y:2}),1)
ok('5-4',diff(sqrt(169-x**2),x).subs(x,5),-Rational(5,12)); f=1/(2*x-1); ok('5-5',diff(f,x).subs(x,1)+diff(f,x,2).subs(x,1),6); ok('5-6',diff(exp(2*x)*(sin(x)-cos(x)),x,2).subs(x,0),1)
print('6-1',[ [len([z for z in Poly(t**2-(A+2)*t+A+2,t).nroots() if abs(im(z))<1e-9])] for A in (-3,-1,1,3)], simplify(((t-2)*exp(t)+(t-1)*exp(t)*(a-t))*exp(-t)+(t**2-(a+2)*t+a+2)))
f=(x**2+5*x-5)/(x-2); print('6-2',solve(diff(f,x)),sum(f.subs(x,s) for s in solve(diff(f,x)))); f=2*sin(x)+2*cos(x)+2*x; ok('6-3',f.subs(x,3*pi/4),3*pi/2); ok('6-3a',diff(f,x).subs(x,pi/2),0); ok('6-3b',diff(f,x,2).subs(x,3*pi/4),0)
f=exp(2-2*x**2); print('6-4',solve(diff(f,x,2))); m=diff(f,x).subs(x,-Rational(1,2)); c0=f.subs(x,-Rational(1,2))+m/2; ok('6-4',c0**2/m/2,E*sqrt(E))
f=log(x**2+4); print('6-5',solve(diff(f,x,2))); m=diff(f,x).subs(x,2); ok('6-5',Rational(1,2)*4*2*m,2)
f=lambdify(x,diff(sin(x)**3,x,2)); import numpy as np; w=np.linspace(1e-4,2*np.pi-1e-4,99991); v=np.sign(f(w)); print('6-6',int((v[1:]!=v[:-1]).sum()))
f=x**2*exp(-x); print('7-1',solve(diff(f,x)),solve(diff(f,x,2))); f=x**2*sqrt(1-x**2); ok('7-2',f.subs(x,sqrt(6)/3)/sqrt(3),Rational(2,9)); print(' ',max(float(f.subs(x,i/2000)) for i in range(0,2001,4))/3**.5)
w=np.linspace(np.pi/2,np.pi,200001); print('7-3',(4*np.sin(w)*(1-np.cos(w))).max(),3*3**.5); T=symbols('T',positive=True); g=(T*log(sqrt(T)/2)-T/2); ok('7-4',diff(g,T).subs(T,4*exp(3)),Rational(3,2))
w=np.linspace(.01,20,400001); print('7-6',(4*np.sqrt(w)+2/w+3*w-3*np.log(w)).min()); w=np.linspace(0,20,400001); print('7-7',((8-w*w)*np.exp(w)).max(),4*np.e**2); ok('7-8',Rational(13,12)*2,Rational(13,6))
L=lambda f,F: float(max(abs(N((diff(F,x)-f).subs(x,p))) for p in (0.7,1.9,2.3)))
R=Rational
print('8S',[round(L(f,F),9) for f,F in [(x**R(1,5),R(5,6)*x**R(6,5)),(4/x,4*log(x)),((3*x+4)/x**2,3*log(x)-4/x),((x-4)/(sqrt(x)+2),R(2,3)*x**R(3,2)-2*x),((x+2)**3/x**2,x**2/2+6*x+12*log(x)-8/x),((x**2+5*x)/sqrt(x),R(2,5)*x**R(5,2)+R(10,3)*x**R(3,2)),
(exp(x+1)+3**(-x),exp(x+1)-3**(-x)/log(3)),(2**(3*x)-1,2**(3*x)/3/log(2)-x),((5**x-1)**2,25**x/2/log(5)-2*5**x/log(5)+x),((9**x-4)/(3**x-2),3**x/log(3)+2*x),(3*sin(x)+4*cos(x),-3*cos(x)+4*sin(x)),(csc(x)*(cot(x)+sin(x)),-csc(x)+x),
(x**3/(x**4+1),log(x**4+1)/4),(cot(2*x),log(sin(2*x)**2)/4),(exp(x)/(exp(x)+3),log(exp(x)+3)),(1/x/(log(x)+2),log(log(x)+2)),((2*x**2+7*x+1)/(x+3),x**2+x-2*log(x+3)),(5/(x-1)/(x+4),log(((x-1)/(x+4))**2)/2),(x*exp(3*x),x*exp(3*x)/3-exp(3*x)/9),(x*cos(2*x),x*sin(2*x)/2+cos(2*x)/4),((x-1)*log(x),(x**2/2-x)*log(x)-x**2/4+x),(x**3*log(x),x**4*log(x)/4-x**4/16)]])
I=lambda f,lo,hi: float(mp.quad(lambdify(x,f,'mpmath'),[lo,(lo+hi)/2,hi]))
def ck(nm,f,x0,v0,x1,w): 
    d=v0+I(f,float(x0),float(x1)); print(nm,'OK' if abs(d-float(w))<1e-7 else ('###',d,float(w)))
ck('S8-5',2*cos(x)-sin(x),0,0,pi/2,1); ck('8-1',(x-1)**2/x,1,.5,2,log(2)); ck('8-2',(2-1/sqrt(x))**2,1,0,4,4+2*log(2))
ck('8-3',(2*exp(2*x)+2*exp(-x))/2,0,0,log(2),2); ck('8-3g',(2*exp(2*x)-2*exp(-x))/2,0,0,log(3),R(10,3)); ck('8-4',(2+3*sin(x))/cos(x)**2,0,0,pi/3,2*sqrt(3)+3)
ck('8-5',sin(x)+cos(x),3*pi/4,float(3*sqrt(2)),pi/2,1+2*sqrt(2)); ck('8-6',9*x**2*log(x),1,3,E,2*E**3+4); ck('8-7',x*log(x+3),0,float(5-R(9,2)*log(3)),-2,1); ck('8-8',x**2*cos(2*x),0,0,pi,pi/2); ck('8-9',(x+1)*exp(x-2),2,5,4,4*E**2+3)
for nm,f,lo,hi,w in [('9S1',(3+x)/x**2,1,2,R(3,2)+log(2)),('2',x*(sqrt(x)-1),1,4,R(49,10)),('3',cos(x)*(tan(x)+2),0,pi/3,R(1,2)+sqrt(3)),('4',(9**x-1)/(3**x+1),1,2,6/log(3)-1),('S9-4',3/(3*x+1)**3,0,1,R(15,32)),('b',(exp(x)+2*x)/(exp(x)+x**2),0,1,log(E+1)),('S9-7',x*cos(2*x),0,pi/4,pi/8-R(1,4)),('b',x**2*exp(-x),0,1,2-5/E),('S9-8',x*sin(3*x),0,pi,pi/3),('b',x*3**x,0,1,3/log(3)-2/log(3)**2),('9-4',2*log(x)+3,1,E,3*E-1),('9-5',x*cos(x)-1,0,pi/2,-1),('10-1',8*sin(x)*cos(x),0,pi/2,4),('10-3',sin(2*x),0,pi/2,1),('10-7',sqrt((2/x)**2+(1-1/x**2)**2),1,3,R(8,3))]: ck(nm,f,lo,0,hi,w)
print('S9-3',float(mp.quad(lambda z:abs(2*mp.cos(z)-1),[0,mp.pi/3,mp.pi/2])),float(2*sqrt(3)-2-pi/6)); f=x**2-R(2,1); 
# 9-3: f=4+cx+.. ∫0..3 f=7, 확인 3f(0)-7=5
c1,c2=symbols('c1 c2'); f=4+c1*x+c2*x**2; so=solve(integrate(f,(x,0,3))-7,c1)[0]; print('9-3',simplify(integrate((x-3)*diff(f,x),(x,0,3)).subs(c1,so)))
