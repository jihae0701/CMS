import mpmath as mp; mp.mp.dps=40
s=mp.sqrt
def ok(k,v,w,t=1e-6): print(k,'OK' if abs(v-w)<t else '### %s %s'%(mp.nstr(v,12),w))
S=lambda f:mp.nsum(f,[1,mp.inf])
ok(1,S(lambda n:1/(n*n+3*n)),mp.mpf(11)/18); ok(2,S(lambda n:1/((4*n)**2-4)),.125); ok(3,S(lambda n:(2*n+1)/(n*n*(n+1)**2)),1)
ok(3.1,sum(1/(s(3*k+1)+s(3*k-2)) for k in range(1,301)),(s(901)-1)/3)
ok(4,S(lambda n:1/((n+2)*(n+3))),mp.mpf(1)/3); ok(4.1,sum((s(k+1)-s(k))/s(k*k+k) for k in range(1,500)),1-1/s(500))
n=4000; ok(5,mp.mpf(sum(4*k*k for k in range(1,n+1)))/sum(k*(k+1) for k in range(1,n+1)),4,5e-3)
a=lambda n:5*n+1; ok(6,S(lambda n:5/(a(n)*a(n+1))),mp.mpf(1)/6); ok(6.1,a(4),21)
def r(n): q=mp.polyroots([4*n*n-1,-10*n,6]); return abs(q[0]-q[1])
ok(7,sum(r(k)/s(4*k*k+24) for k in range(1,200)),.5*(1-mp.mpf(1)/399))
ok(8,S(lambda n:2/((n+1)*(n+2))),1); b=lambda n:2*s(2*n); ok(9,sum((s(k+1)-s(k))/(b(k)*b(k+1)) for k in range(1,400)),(1-1/s(400))/8)
ok(10,(9*mp.mpf(2)/3+1)/(3*mp.mpf(2)/3-1),7); ok(13,(8+6)/2,7); ok(14,(3+4==7)+(12-2==10),2)
q=mp.mpf(2)/5; a1=20*(1-q*q); ok(15,a1*q/(1-q*q),8)
ok(16,S(lambda n:(3**n-1)/mp.mpf(2)/7**n),mp.mpf(7)/24); ok(17,sum(x for x in range(1,30) if -1<mp.log(x,3)-2<=1+1e-20 and x<8),22)
q=mp.mpf(1)/3; ok(18,S(lambda n:(6*q**(n-1))*(6*q**(n+1))),4.5); ok(18.1,S(lambda n:(6*q**(n-1))**2),40.5)
ok(19,S(lambda n:24*q**(2*n-2)),27); ok(19.1,6/(1-q),9); ok(19.2,4/(1-q),6)
q=mp.mpf(2)/3; ok(20,S(lambda n:q**n),2); ok(20.1,S(lambda n:q**(2*n)),.8); ok(21,S(lambda k:mp.mpf(4)**(1-k)+mp.mpf(3)**(-k)),mp.mpf(11)/6)
x=mp.mpf(0);L=A=0
for i in range(200): h=(3-x)*2/3; t=h*3/(5); # 남은 삼각형 높이 h, 밑변 3-x: 변 t=h*b/(h+b)
x=mp.mpf(0)
for i in range(200):
    b_=3-x; h=b_*2/3; t=h*b_/(h+b_); L+=4*t; A+=t*t; x+=t
ok(22,L,12); ok(22.1,A,2.25); ok(23,12+2*S(lambda n:12*mp.mpf('.6')**n),48)
d=mp.mpf(12); T=0
for i in range(200): T+=mp.pi*(d/2)**2; d=d/1.5
ok(24,T,324*mp.pi/5)
