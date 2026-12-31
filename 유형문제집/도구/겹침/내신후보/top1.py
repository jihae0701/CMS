import sys,re,pickle,math,collections
sys.path.insert(0,'scr'); from need import X as XX,t as TT
s=open('../ebs/scr/pool2.py').read().split('Q=[]')[0]; exec(s)
P0,B0,M0=pickle.load(open('pool.pkl','rb'))
gr=lambda s: collections.Counter(s[m:m+n] for n in(3,4) for m in range(len(s)-n+1))
D=[gr(nz(q['q'])[:350]) for q in P0]; df=collections.Counter(g for d in D for g in d); N=len(D)
w=lambda d:{g:(1+math.log(c))*math.log(N/(1+df[g])) for g,c in d.items() if g in df}
V=[w(d) for d in D]; L=[math.sqrt(sum(v*v for v in x.values())) or 1 for x in V]
for x in XX:
    if x['id'] not in sys.argv[2:]: continue
    q=w(gr(nz(TT[x['id']]['body'])[:350])); l=math.sqrt(sum(v*v for v in q.values()))
    R=sorted(((sum(v*x2.get(g,0) for g,v in q.items())/l/L[i],i) for i,x2 in enumerate(V)),reverse=True)[:int(sys.argv[1])]
    print('##',x['id'],x['sum'][:110])
    for c,i in R:
        z=P0[i]; m=M0[i][0] if M0[i] else None
        print(' ',i,z['id'],round(c,2),'|',re.sub(r'\s+',' ',re.sub(r'\$|LEFT|RIGHT|left|right|`','',z['q']))[:230],'|답',str(z['ans'])[:16],'|',m and (m[0],B0[m[4]][5][:12],B0[m[4]][6],B0[m[4]][7]))
