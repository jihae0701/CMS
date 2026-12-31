from sympy import *
x,a,k,s,r,u,v=symbols('x a k s r u v')
f=3*x+2; print('영훈16',expand(f**3-(9*x**2*f+36*x**2+36*x+8)),rem(expand(f**3),x*(x-1),x))
P=-x**2-x+2;Q=-x**2-x-2;print('백영369',expand(P**3-Q**3),P.subs(x,3)-Q.subs(x,2))
# K f=2x^2+px+q,g=3x+r
p,q,rr=symbols('p q rr')
def K(A,B,d,val):
    f=A*x**2+p*x+q; g=B*x+rr; S=solve([(f+g).subs(x,0)-val,(f+g).subs(x,d)-val,discriminant(f-g,x)],[p,q,rr],dict=True); return [(f.subs(z),g.subs(z)) for z in S]
z=K(2,3,3,4);print('수리831',z,[f.subs(x,1)+g.subs(x,-1) for f,g in z])
z=K(1,3,6,8);print('관악17',z,[f.subs(x,7) for f,g in z])
z=K(2,7,3,40);print('충훈910',z,[f.subs(x,2) for f,g in z])
print('이의6',factor(x**3+a*x**2-a*x-1),'은광9',factor(x**3+(a+3)*x**2+(3*a+3)*x+2*a+2),'용호626',factor(x**3+(2*a-1)*x**2-5*a*x+3*a),'선부268',factor(x**3-(2*k+1)*x**2+(3*k+3)*x-(k+3)))
for e,nm in ((x**3+a*x**2-a*x-1,'이의'),(x**3+(a+3)*x**2+(3*a+3)*x+2*a+2,'은광'),(x**3+(2*a-1)*x**2-5*a*x+3*a,'용호')):
    for A in roots(discriminant(e,x),a): print(nm,A,roots(e.subs(a,A),x))
# 풍문11: -x^2+2=x+k ; A1C, B1C 같으면 C 중점: -k=-1/2
print('풍문11',[ (sum((z+Rational(1,2))**2/2 for z in roots(x**2+x+Rational(1,2)-2,x))).expand()])
# 권선18
kk=solve(discriminant(x**2-4*x-5-2*x-k,x),k)[0]; X=3; print('권선18',kk,2*X+kk,Rational(1,2)*6*abs(2*X+kk))
print('충훈459 16')
