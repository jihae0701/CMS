from mpmath import *; mp.dps=25
def ok(k,v,w,t=1e-9): print(k,'OK' if abs(v-w)<t else '### %s %s'%(nstr(v,12),nstr(mpf(w),12)))
I=lambda f,*p:quad(f,list(p)); Q=lambda a,b:mpf(a)/b
n=4000; R=range(1,n+1)
ok(1,sum(sin(k*pi/n) for k in R)*pi/n,2,1e-3); ok(3,sum(sqrt(1+Q(3*k,n)) for k in R)*3/n,Q(14,3),2e-3); ok(4,Q(sum((n+3*k)**2 for k in R),n**3),7,5e-3); ok(7,I(lambda x:abs(cos(x))+2,0,pi/2,pi),2*pi+2)
ok(5,I(lambda x:e*x-x*exp(x),0,1),e/2-1); ok(6,I(lambda x:2/(x-1)+2*x-6,2,3),2*log(2)-1); ok(9,I(lambda y:exp(y/2)-e*y/2,0,2),e-2); ok(8,I(lambda x:exp(3*x)-exp(x),0,log(2)),Q(4,3))
ok(10,I(lambda x:sin(x)-cos(x)/sqrt(3),0,pi/3),0); a=(3*e-1)/(e*(e-1)); ok(11,I(lambda x:a*exp(x)-exp(-x)-2,0,1),0); print(a); a=(e**3+8)/3; ok(12,I(lambda x:exp(3*x)+6*x-a,0,1),0)
ok(13,I(lambda x:3/(2*x+1),0,4)*2,I(lambda x:6/(x+2),0,4)); ok(14,I(lambda x:pi*(36-(6-x)**2),0,3),45*pi); ok(15,I(lambda x:pi*(x+1)/(x*x+2*x+2),0,4),pi/2*log(13)); ok(16,sqrt(3)/4*I(lambda x:cos(x)+sec(x)**2,0,pi/4),(2*sqrt(3)+sqrt(6))/8); ok(17,I(log,1,exp(2)),exp(2)+1)
L=lambda x,y,a,b:quad(lambda t:sqrt(diff(x,t)**2+diff(y,t)**2),[a,b])
ok(18,I(lambda t:sqrt(1+t),0,8),Q(52,3)); ok(19,L(lambda t:1.5*t*t,lambda t:t**3,0,sqrt(3)),7); ok(22,L(lambda t:4*exp(t),lambda t:2*t-exp(2*t),0,log(3)),2*log(3)+8)
x=lambda t:2*cos(t)+2*t*sin(t); y=lambda t:2*sin(t)-2*t*cos(t); ok(23,L(x,y,pi,3*pi)/L(x,y,0,pi),8,1e-6); ok(20,L(lambda t:t,lambda t:t**4/4+1/(8*t*t),1,2),Q(123,32)); ok(21,I(lambda t:sqrt(1+4*t),0,2),Q(13,3))
# 24: f=2+cosh(x+c)
f=lambda x:2+cosh(x+.3); ok(24,f(.5)**2-diff(f,.5)**2,4*f(.5)-3)
