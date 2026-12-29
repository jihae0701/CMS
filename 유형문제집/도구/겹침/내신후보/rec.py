import sys,pickle; sys.path.insert(0,'scr'); from data83 import D
src_=open('scr/mk.py').read(); P=pickle.load(open('pool.pkl','rb')); 
a=src_.index('def src(n)'); b=src_.index('\n',src_.index('return',a)); 
ns={}; pre=src_[:a]
try: exec(pre,ns)
except Exception as e: print('pre',e,file=sys.stderr)
ns.setdefault('P',P[0]); exec(src_[a:b],ns); s=ns['src']
o=[x for x in range(1,99) if x not in(57,58,59,60,61,78,79,87)]; i=o.index(80); o[i:i]=[57,61]
def new(u,n): return n-sum(n>x for x in(5,6,84,85,86)) if u==4 else n-(n>4)-(n>35) if u==7 else o.index(n)+1 if u==8 else n
out=[]
for k,d in D.items():
    u,n=map(int,k.split('-')); m=new(u,n); out.append((u,n,m,s(d['n']),d['ans'].replace('$','')))
if __name__=='__main__':
    L=[]
    for u in range(1,10):
        L.append(f'  - {u}단원: '+', '.join((f'{m}(옛 {n})' if m!=n else f'{n}')+f' {q} [{a}]' for U,n,m,q,a in out if U==u))
    print('\n'.join(L))
