from sympy import *
x,h,t=symbols('x h t'); X=symbols('X',positive=True)
import mpmath as mp; mp.mp.dps=50
def ok(k,v,w): print(k,'OK' if abs(N(v)-N(w))<1e-8 else '### %s %s'%(N(v),N(w)))
def L(f,a,d='+'):   # 수치 극한
    e=mp.mpf(10)**-14*(1 if d=='+' else -1); return f(a+e)
def oo_(f): return f(mp.mpf(400))
ln=mp.log; E_=mp.e
ok(1,oo_(lambda x:(4*mp.mpf(2)**x-5)/(mp.mpf(2)**x+3)),4); ok(2,oo_(lambda x:(3*mp.mpf(8)**x-mp.mpf(5)**x)/(mp.mpf(8)**x+mp.mpf(7)**x)),3)
ok(2.2,(mp.mpf(3)**-400-4)/(mp.mpf(5)**-400+2),-2); ok(2.3,L(lambda x:ln((x*x-4)/(x-2),2),2),2); z=mp.mpf(10)**20; ok(2.4,ln((18*z-1)/(2*z+5),3),2)
ok(3,oo_(lambda x:(mp.mpf(4)**(x+1)+mp.mpf(3)**x)/(mp.mpf(2)**(2*x-1)-mp.mpf(3)**x)),8); ok(4,ln((3*z+1)/(12*z-5),.5),2)
ok(5,L(lambda x:(1+3*x)**(2/x),0),E_**6); ok(5.2,L(lambda x:(1-2*x)**(1/x),0),E_**-2); ok(5.3,(1+1/(4*z))**(8*z),E_**2); ok(6,L(lambda x:(x-3)**(5/(x-4)),4),E_**5)
ok(7,L(lambda x:(mp.exp(5*x)-1)/ln(1+2*x),0),2.5); ok(8,L(lambda x:ln(1+6*x)/(mp.exp(2*x)-1),0),3); ok(8.2,L(lambda x:ln(2*x*x+3*x+1)/(x*x+6*x),0),.5)
ok(9,L(lambda x:(mp.exp(6*x)-1)/(4*x),0),1.5); ok(10,L(lambda x:ln(1+6*x)/(x*x+2*x),0),3); ok(11,L(lambda x:6*x/(mp.exp(2*x)-1),0),3)
ok(12,L(lambda x:(mp.mpf(5)**x-1)/ln(1+2*x,5),0),ln(5)**2/2); ok(13,L(lambda x:(x*x+5)*ln(x)/(x*x-1),1),3); ok(14,L(lambda x:(sum(mp.mpf(3)**(k*x) for k in range(1,9))-8)/x,0),36*ln(3))
ok(15,L(lambda x:(mp.exp(8*x)-1)/(2*x),0),4); ok(16,L(lambda x:ln(1+2*x*x+3*x)/x,0),3)
ok(17,diff((exp(8*x)-1)/4,x).subs(x,0),diff(log(1+2*x),x).subs(x,0)); ok(18,diff(exp(x+2)*log(x),x).subs(x,1),E**3)
ok(19,3*diff(exp(x)*(log(x)+3*x),x).subs(x,1),21*E); ok(20,4*diff(log(X)/log(3),X).subs(X,8/log(3)),.5)
ok(21,diff(4*3**x,x).subs(x,0),4*log(3)); f,g=-log(x)+3*x,2*exp(x-1)+1; ok(22,f.subs(x,1),g.subs(x,1)); ok(22.1,diff(f,x).subs(x,1),diff(g,x).subs(x,1))
f,g=(3*x-1)*exp(x)+5,x**2+2*x+4; ok(23,f.subs(x,0),g.subs(x,0)); ok(23.1,diff(f,x).subs(x,0),diff(g,x).subs(x,0)); ok(24,diff(exp(x)*(2+3*(x-1)),x).subs(x,1),5*E)
