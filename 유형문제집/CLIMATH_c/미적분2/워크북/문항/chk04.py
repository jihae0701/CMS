from mpmath import *; mp.dps=40
def ok(k,v,w): print(k,'OK' if abs(v-w)<1e-9 else '### %s %s'%(nstr(v,12),nstr(mpf(w),12)))
def L(f,a): e=mpf(10)**-12; return (f(a+e)+f(a-e))/2 if True else 0
def R(f,a): return f(a+mpf(10)**-12)
Q=lambda p,q:mpf(p)/q
a=pi-asin(Q(3,5)); b=acos(sqrt(5)/3); ok(1,sin(a-b),(8+3*sqrt(5))/15)
B=asin(Q(4,5)); C=acos(sqrt(10)/10); ok(2,sin(pi-B-C),13*sqrt(10)/50); print(pi-B-C<pi/2)
r=polyroots([1,-4,-5]); ok(3,(r[0]+r[1])/(1-r[0]*r[1]),Q(2,3)); a=atan(2); ok(4,tan(atan(3)-a),Q(1,7))
r=sorted(polyroots([1,-4,-2]),key=lambda z:z.real); ok(5,tan(atan(r[1].real)-(pi+atan(r[0].real))),-2*sqrt(6)); ok(6,Q(2,5)-(Q(3,4)-Q(2,5)),Q(1,20))
th=pi+atan(Q(3,4)); r=polyroots([1,-sin(th),cos(th)]); ok(7,tan(atan(r[0].real)+atan(r[1].real)),-Q(1,3)); ok(8,tan(atan(2)-atan(Q(1,3))),1); ok(9,1.5+6*tan(atan(Q(1,4))+pi/4),11.5)
mp.dps=60
ok(10,L(lambda x:(x**3+3*x*x)/(1-cos(x)),0),6); ok(12,L(lambda x:4*x*sin(x)/(1-cos(x)),0),8); ok(13,L(lambda x:(sin(3*x)+tan(5*x))/(2*x),0),4); ok(14,R(lambda x:sin(6*x)/(3*x),0),2)
ok(15,L(lambda x:(1-cos(x)**3)/(x*sin(2*x)),0),.75); ok(16,L(lambda x:x*(exp(5*x)-1)/(1-cos(x)),0),10); ok(17,R(lambda t:2*sin(t)*(2-2*cos(t))/t**3,0),2)
ok(18,R(lambda t:(2+4*cos(t))*sin(t)/t,0),6); ok(11,L(lambda x:tan(3*x)/(x-pi/3),pi/3),3)
mp.dps=30
ok(19,diff(lambda x:6*sin(x)+tan(x),pi/3),7); ok(20,diff(lambda x:-4*sin(x)*cos(x)-1,pi/2),4); ok(21,2*diff(lambda x:(2+cos(x))*sin(x),pi/3),1); ok(22,diff(lambda x:x*cos(x),pi)/3,-Q(1,3)); ok(23,4*diff(lambda x:2*sin(x)+3*cos(x),0),8)
f=lambda x:3*exp(x)*cos(x); ok(24,R(lambda x:(3*exp(x)*sin(x))/(2*x),mpf(0)),1.5); ok(24.1,f(.3)-diff(f,.3),3*exp(.3)*sin(.3))
