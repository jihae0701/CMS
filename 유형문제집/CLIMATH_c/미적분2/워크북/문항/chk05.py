from mpmath import *; mp.dps=30
def ok(k,v,w): print(k,'OK' if abs(v-w)<1e-9 else '### %s %s'%(nstr(v,12),nstr(mpf(w),12)))
Q=lambda p,q:mpf(p)/q; d=diff
f=lambda x:(3*x-1)/(x*x+1); ok(1,d(lambda x:f(x**3),1),1.5); f=lambda x:(x+2)/(x*x+5); print(2,[k for k in range(-9,10) if d(f,k)>=-1e-15])
ok(3,2*d(lambda x:(tan(x)-1)/sec(x),pi/3),1+sqrt(3)); ok(4,2*d(lambda x:sec(x)+cot(x),pi/4),2*sqrt(2)-4); ok(5,d(lambda t:2/(cot(t)+1),pi/3),8-4*sqrt(3))
ok(6,d(lambda x:(-1+6*x)/(exp(2*x)+1)**2,0),2); F=lambda y:exp(2*findroot(lambda x:x**3+x-y,1)); ok(7,d(F,2),exp(2)/2); ok(8,d(lambda x:exp(5*x-10),2),5)
ok(9,2*d(lambda x:log(abs(cos(x)-3)),pi/2),Q(2,3)); ok(10,8/d(lambda x:log(4*x*x+1),1),5); ok(11,3*d(lambda x:sin(2*x)+exp(x)-1,0),9); ok(12,d(lambda x:log(exp(2*x)+sin(x)),0),3); ok(13,d(lambda t:t*sqrt(3*t)/2,3),Q(9,4))
p=lambda x,y,t:d(y,t)/d(x,t); ok(14,p(lambda t:6*t/(1+t*t),lambda t:log(1+t*t),2),-Q(10,9)); ok(15,p(lambda t:log(2*t-1),lambda t:sin(pi*t),3),-5*pi/2); ok(16,p(lambda t:2*t-1/t,lambda t:t*t+1/t,2),Q(5,3))
Y=lambda G,x0,y0:d(lambda x:findroot(lambda y:G(x,y),y0),x0)
ok(17,Y(lambda x,y:x**3-2*y**3+6*x*y-8,2,0),-1); ok(18,Y(lambda x,y:x**3-y**3-2*x*y-8,2,0),3)
inv=lambda f,y0,x0:d(lambda y:findroot(lambda x:f(x)-y,x0),y0)
ok(19,inv(lambda x:4*x+exp(x-1),5,1),.2); ok(20,inv(lambda x:2/log(x),1,exp(2)),-2*exp(2)); f=lambda x:x**3+3*x+3; ok(21,d(f,0)/inv(f,7,1),18); ok(21.1,f(-1),-1); ok(22,3*Q(1,2),1.5)
a=log(5); f=lambda x:exp(2*x)+3*exp(x)+a; ok(24,d(f,a)*inv(f,a+4,0),13)
