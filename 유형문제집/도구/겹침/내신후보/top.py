import sys,re,pickle,math,collections
sys.path.insert(0,'scr'); from need import X as XX,t as TT
s=open('../ebs/scr/pool2.py').read().split('Q=[]')[0]; exec(s)
Q=pickle.load(open('../ebs/pool2.pkl','rb'))
def gr(s): return collections.Counter(s[m:m+n] for n in(3,4) for m in range(len(s)-n+1))
D=[gr(q['t'][:350]) for q in Q]; df=collections.Counter(g for d in D for g in d); N=len(D)
w=lambda d:{g:(1+math.log(c))*math.log(N/(1+df[g])) for g,c in d.items() if g in df}
V=[w(d) for d in D]; L=[math.sqrt(sum(v*v for v in x.values())) or 1 for x in V]
lo,hi=int(sys.argv[1]),int(sys.argv[2]); K=int(sys.argv[3])
for x in XX[lo:hi]:
    a=TT[x['id']]; q=w(gr(nz(a['body'])[:350])); l=math.sqrt(sum(v*v for v in q.values()))
    R=sorted(((sum(v*x2.get(g,0) for g,v in q.items())/l/L[i],i) for i,x2 in enumerate(V)),reverse=True)[:K]
    print('##',x['id'],x['sum'][:150])
    for c,i in R:
        z=Q[i]; nr=z['near'][0] if z['near'] else (0,0,'','','')
        print(' ',i,z['id'],round(c,2),'|',re.sub(r'\$|LEFT|RIGHT|left|right|`','',z['q'])[:240].strip(),'|답',z['a'][:16],'|',nr[0],nr[2][:12],nr[3],nr[4])
