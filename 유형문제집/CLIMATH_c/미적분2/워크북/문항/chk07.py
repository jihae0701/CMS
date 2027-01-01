from mpmath import *; mp.dps=25
def ok(k,v,w): print(k,'OK' if abs(v-w)<1e-4 else '### %s %s'%(nstr(v,12),nstr(mpf(w),12)))
d=diff; Q=lambda a,b:mpf(a)/b
def ext(f,a,b,n=6000): v=[f(a+(b-a)*mpf(i)/n) for i in range(n+1)]; return min(v),max(v)
def roots(f,a,b,n=4000):
    v=[f(a+(b-a)*mpf(i)/n) for i in range(n+1)]; return sum(1 for p,q in zip(v,v[1:]) if p*q<0)
m,M=ext(lambda x:log(x)+3/x,1,6); ok(1,m,log(3)+1); ok(1,M,3); m,M=ext(lambda x:cos(x)/(sin(x)-2),0,2*pi); ok(3,m,-sqrt(3)/3); ok(3,M,sqrt(3)/3)
m,M=ext(lambda x:sqrt(3)*sin(x/2)+cos(x/2),0,2*pi); ok(4,m,-1); ok(4,M,2); f=lambda x:sin(x)+sqrt(3)*cos(x)+x; ok(5,d(f,pi/3),0); ok(5,d(f,pi),0); print(d(f,1)*d(f,1.1)<0,d(f,3)*d(f,3.3)<0); ok(5,ext(lambda x:log(x)-x+sqrt(3),.5,2)[1],sqrt(3)-1)
ok(6,ext(lambda x:2*exp(x)-4*x,0,2)[0],4-4*log(2)); ok(7,findroot(lambda t:d(lambda s:80*s*exp(-s/3),t),2.5),3); ok(8,findroot(lambda r:d(lambda s:2*pi*s*s+500*pi/s,r),4.5),5); ok(2,ext(lambda t:(t-3)**2+(1/t-3)**2,.2,6)[0],7)
print(9,roots(lambda x:x-4*sqrt(x-3),3,50)); print(10,roots(lambda x:x*x-8*log(x)-3,.01,50)); ok(11,ext(lambda x:3*log(x)-x,.5,9)[1],3*log(3)-3); ok(12,ext(lambda x:x**3*(1-log(x)),.5,4)[1],exp(2)/3)
f=lambda x:2*log(x*x+3)-x; a,b=4*log(2)-1,2*log(12)-3; print(13,[roots(lambda x:f(x)-k,-20,60) for k in (a-.05,(a+b)/2,b+.05)]); f=lambda x:(x*x-8)*exp(x); print(14,[roots(lambda x:f(x)-k,-30,5) for k in (-1,.07,8*exp(-4)+.01)])
ok(15,ext(lambda x:x**3*log(x),.01,2)[0],-1/(3*e)); ok(16,ext(lambda x:x-2*sin(x),0,pi)[0],pi/3-sqrt(3)); ok(17,ext(lambda x:x*log(x)-2*x,1,exp(3))[1],exp(3)); ok(18,ext(lambda x:exp(x*x-4*x)+x*x-4*x,-1,5)[0],exp(-4)-4)
g=lambda a:ext(lambda x:a*x+2-sqrt(x+3),-3,60)[0]; print(19,g(Q(1,6))>-1e-9,g(Q(1,2))>-1e-9,g(Q(1,6)-.005)<0,g(.505)<0,g(.3)>0)
S=[a for a in range(1,60) if abs(-a*a*(2*sin(a*pi/2)+cos(a*pi/2))-18)<1e-9]; print(20,S); ok(20,d(lambda t:2*sin(3*t)+cos(3*t),pi/2),3)
ok(22,sqrt(d(lambda t:4*t*t,1,2)**2+d(lambda t:exp(2*t)-exp(-2*t),1,2)**2),4*(exp(2)+exp(-2))); ok(23,4/mpf(4)+16,17); ok(23,4*4+1,17)
v=lambda t:d(lambda s:2*s-sin(s),t)**2+5*sin(t)**2; ok(24,ext(v,0,pi,600)[1],v(2*pi/3)); ok(24,sqrt(sin(2*pi/3)**2+5*cos(2*pi/3)**2),sqrt(2))
