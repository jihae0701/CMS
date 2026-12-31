from sympy import *
from itertools import combinations,product
x,k,a,b,c,m,p,q,n,t=symbols('x k a b c m p q n t',real=True)
def sols(e,v): return solve(e,v,dict=True)
# A1 경기고16  a^3+b^3
D=expand((k+1)**2-(k**2-(a+b)*k-a*b+3)); print('경기고16',D, sols(Poly(D,k).coeffs(),[a,b]),'s=-2? a+b,ab')
D=expand(4*(k-1)**2-(-a*k**2+(b-1)*k-c+2)); r=sols(Poly(D,k).coeffs(),[a,b,c]); print('경기여고9',r,[(a-b-c).subs(s) for s in r])
D=expand(discriminant(-(x-(a-1))**2-2*a-(m*x+n),x)); r=sols(Poly(D,a).coeffs(),[m,n]); print('영훈15',r,[abs(n*n/m/2).subs(s) for s in r])
# B
print('백마14 b=-4,a=1', expand((x)**2), (1+8),16)
# C
r=[]
for s in (-2,2):pass
A=symbols('A',real=True) # f=x^2+Ax+5 (f-2 product 3)
for v in solve((A-2)**2-4*2-8,A):
    f=x**2+v*x+5; print('권선14 A',v,'실근',v**2-12>0,f.subs(x,3))
for v in solve((A+4)**2-4*2*4-4,A): # 2x^2+(A+4)x+4 : 차 1
    print('경기여20 A',v,'허근',v**2-8<0,2-v+1)
# D: f=(x-h)^2-d ; f(t)=4d t=h±s: s^2=5d
print('목동14 h=2,s=5,d=5 f0=',4-5); print('안양 h=5,s=6 s^2-d=5d d=6 f0=',25-6)
print('창문23 h=1,s=4: 3s^2-d=3d d=12 f5=',3*16-12)
# E 야탑16
def g(kk,aa,bb,w):
    f=lambda z:aa*(z-bb)**2; mx=max(f(kk),f(kk+w)); mn=0 if kk<=bb<=kk+w else min(f(kk),f(kk+w)); return simplify(mx-mn)
bs=symbols('B',positive=True)
