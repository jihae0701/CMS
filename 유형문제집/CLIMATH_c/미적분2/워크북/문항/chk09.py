from mpmath import *; mp.dps=30
def ok(k,v,w): print(k,'OK' if abs(v-w)<1e-9 else '### %s %s'%(nstr(v,12),nstr(mpf(w),12)))
I=lambda f,*p:quad(f,list(p)); Q=lambda a,b:mpf(a)/b
ok(1,I(lambda x:(sqrt(x)-3)**2,1,4),6.5); ok(1.2,I(lambda x:(27**x-3**x)/(9**x+3**x),0,1),2/log(3)-1); ok(2,I(lambda x:(x-1)**2/sqrt(x),1,4),Q(76,15)); ok(2.2,I(lambda x:2*cos(x)+sec(x)**2,pi/6,pi/4),sqrt(2)-sqrt(3)/3)
ok(3,I(lambda x:(2-sin(x)**3)/sin(x)**2,pi/4,pi/2),2-sqrt(2)/2); ok(4,I(lambda x:abs(sin(x)-.5),0,pi/6,pi/2),sqrt(3)-1-pi/12); ok(5,I(lambda x:abs(2**x-4),0,2,3),4+1/log(2))
ok(6,I(lambda x:3**x+4**-x,0,1),2/log(3)+3/(8*log(2))); ok(6.2,I(lambda x:(exp(2*x)-4*x*x)/(exp(x)+2*x),1,2),exp(2)-e-3); ok(7,I(lambda x:(exp(3*x)+1)/(exp(x)+1),0,log(3)),2+log(3)); ok(7.2,I(lambda x:(1+sin(x))**2+(1+cos(x))**2,0,pi/2),1.5*pi+4)
ok(8,I(lambda x:x*exp(1-x*x),0,1),(e-1)/2); ok(8.2,I(lambda x:x*x/sqrt(x**3+1),0,2),Q(4,3)); ok(8.3,I(lambda x:cos(x)/(3+sin(x)),0,pi/2),log(Q(4,3))); ok(10,I(lambda x:6*x/(x*x+3),0,3),6*log(2)); ok(11,I(lambda x:(x+2)/(x*x+4*x+5),-2,0),log(5)/2)
ok(12,I(lambda x:sin(x)+3*sin(x)**3,0,pi/3),Q(9,8)); ok(13,I(lambda x:2/(x*x+2*x),1,4),log(2)); ok(14,I(lambda x:3/((x-8)*sqrt(x+1)),15,24),log(Q(7,4))); ok(15,I(lambda x:(2*x+1)*cos(x),0,pi/2),pi-1)
ok(16,I(lambda x:x*sin(pi*x),0,1),1/pi); ok(16.2,I(lambda x:x*x*log(x),1,e),(2*e**3+1)/9); ok(16.3,I(lambda x:(2*x+3)*exp(x),0,1),3*e-1); ok(17,I(lambda x:x*log(x)**2,1,e),(e*e-1)/4)
ok(23,I(lambda y:findroot(lambda x:2*x+sin(x)-y,y/2),0,2*pi),pi**2-2); ok(18,I(lambda t:sin(pi*t/2),0,2),4/pi); ok(19,I(lambda t:t*(2*exp(t)+4),0,1),4); k=6/(2-pi); ok(20,I(lambda t:3*t*sin(t)+k,0,pi/2),k); ok(21,I(lambda t:(2*t-4)/(t*t-4*t+5),0,2),-log(5))
f=lambda x:2-2*cos(x)-x; ok(22,max(f(2*pi*mpf(i)/6000) for i in range(6001)),2+sqrt(3)-5*pi/6)
