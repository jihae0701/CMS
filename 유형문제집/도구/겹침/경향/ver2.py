from fractions import Fraction as F
from itertools import *
def g(kk,aa,bb,w):
    f=lambda z:aa*(z-bb)**2; mx=max(f(kk),f(kk+w)); mn=0 if kk<=bb<=kk+w else min(f(kk),f(kk+w)); return mx-mn
R=[]
for i in range(1,2000):
    bb=F(i,100)
    if g(3,F(1),bb,2)==1 and g(2,F(1),bb,2): aa=3*bb/g(2,F(1),bb,2); R.append((aa,bb,aa+bb))
print('야탑16',R)
R=[]
for i in range(1,2000):
    bb=F(i,100)
    if g(4,F(1),bb,4)==4: aa=F(32)/(g(2,F(1),bb,4)+g(6,F(1),bb,4)); R.append((aa,bb,aa*(2-bb)**2))
print('백마20',R)
def prod(m,w0,w1,add,N=12):
    f=lambda z:(z-m)**2+add; o=[]
    for n in range(1,N):
        l,r=n+w0,n+w1; mx=max(f(l),f(r)); mn=add if l<=m<=r else min(f(l),f(r))
        if mx*mn!=f(l)*f(r): o.append(n)
    return o
for h in range(1,20):
    m=F(h,2); o=prod(m,-2,2,-m*m)
    if o==[2,3,4,5]: print('백영373 m',m,(8-m)**2-m*m)
    o=prod(m,0,2,1)
    if o==[1,2]: print('산본791 m',m,(5-m)**2+1)
    if prod(m,0,4,2,20)==[4,5,6,7]: print('효성20',m,(10-m)**2+2)
# I
pr=list(combinations('ABCD',2))
c1=c2=0
for s in product(pr,repeat=5):
    n={z:sum(z in d for d in s) for z in 'ABCD'}; ab=sum('A' in d and 'B' in d for d in s); bc=sum('B' in d and 'C' in d for d in s)
    c1+=min(n.values())>=2 and ab==0 and bc==2
    c2+=min(n.values())>=2 and max(n.values())<=3 and ab==1
print('과천499',c1,'평촌646',c2)
# J
c=0
for z in product(range(3),repeat=5):
    if set(z)=={0,1,2}: c+=3
print('소하35',c)
c=0
for z in product(range(3),repeat=3):
    for h in combinations_with_replacement(range(3),2): c+=set(z)|set(h)=={0,1,2}
print('고양206',c)
c=0
for z in product(range(5),repeat=4):
    for h in combinations_with_replacement(range(5),3): c+=set(z)|set(h)==set(range(5)) and not set(z)&set(h)
print('흥진667',c)
