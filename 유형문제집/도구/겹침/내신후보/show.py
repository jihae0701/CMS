from g import Q,re
import sys,pickle
P0,B0,M0=pickle.load(open('/tmp/claude-0/s/143653487657/scratchpad/ns/pool.pkl','rb'))
exec(open('/tmp/claude-0/s/143653487657/scratchpad/ebs/scr/pool2.py').read().split('Q=[]')[0])
def NF(q):
    s=nz(q)[:600]; C=collections.Counter()
    for g in {s[m:m+5] for m in range(len(s)-4)}:
        v=ix.get(g,())
        if len(v)<500:
            for k in v: C[k]+=1
    o=[]
    for k,_ in C.most_common(40): o.append((round(difflib.SequenceMatcher(None,s,X[k][1][:600],autojunk=False).ratio(),3),k))
    return [(r,X[k][0]) for r,k in sorted(o,reverse=True)[:2]]
ID={q['id']:q for q in Q}
c=lambda s,n: re.sub(r'\s+',' ',re.sub(r'LEFT|RIGHT|left|right|`|~|\brm\b|\bit\b','',str(s)))[:n]
for a in sys.argv[1:]:
    if a[0]=='P' and a[1:].isdigit():
        n=int(a[1:]); z=P0[n]; fz=NF(z['q'])
        print(f'### {a} {z["id"]} | {c(z["q"],560)} |답 {c(z["ans"],30)}'+''.join(f'\n    near {r} {b[5]} {b[6]} {b[7]} {c(b[1],190)}' for r,b in fz))
    else:
        z=ID[a]; print(f'### {a} im{z["im"]} | {c(z["q"],650)} |답 {c(z["a"],30)}')
        for r,e,k,u,n,tx,_ in z['near'][:2]: print('    near',r,k,u,n,c(tx,190))
