from sympy import *
import numpy as np
x,a,b,c,k=symbols('x a b c k')
def P_(i,*v): print(i,*v)
r=[]
for A in range(-30,40):
    z=np.roots([1,2*A-1,A*A-6*A+4,-A*A+4*A-4])
    if max(abs(z.imag))<1e-9:
        z=sorted(z.real)
        if z[0]<-1-1e-9 and z[1]>-1+1e-9 and z[2]-z[1]>1e-6: r.append(A)
P_(87,r,sum(r))
P_(932,[p for p in range(-20,20) if (abs(1-p)<2)!=(abs(-3-p)<2)])
xs=np.linspace(0.001,10,1000000); ok=xs[(xs**2-4*xs+6+abs(2*xs*xs-6*xs))<=6]; P_(541,ok.min(),ok.max(),ok.min()+ok.max())
# 494: -3<=k-x/3<=5 → 3k-15<=x<=3k+9
P_(494,[K for K in range(-20,20) if 3*K-15==K*K-3*K-12 and 3*K+9==K*K+3],'k=3: -3<3x-2<5 → -1/3<x<7/3 합 2')
P_(30,[A for A in range(1,8) if (A-5)**2-3*(A-5)>=0])
def cnt(M): 
    f=lambda X:X*X+2*X-8
    return sum(1 for X in range(-400,60) if 2*f(X)-abs(f(X))<=M*(X-2))
P_(962,[M for M in range(1,200) if cnt(M)==7])
