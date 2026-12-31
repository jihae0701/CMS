import sys; sys.argv=['x']; sys.path[:0]=['/tmp/claude-0/s/143653487657/scratchpad/f6/scr']
from list import *
G={}
for u in range(1,11):
    x=U(u,S+f'f8/out/{u:02d}.hwpx' if u in(2,3,4,5,6,9) else path(u))
    for n in x.P:
        q=''.join((e.text or '') for p in x.P[n][0] for e in p.iter(H+'t',H+'script') if not any(a.tag==H+'endNote' for a in e.iterancestors())); q=re.split('①',q)[0]
        q=re.sub(r'(?i)\b(rm|it|left|right|leq|le|geq|ge|root|sqrt|cdot|times)\b|[{}`~\s_^().,?]|단|구하시오|값은|값을','',q); G[u,n]={q[i:i+4] for i in range(len(q)-3)}
NEW=[(2,42),(4,56),(4,66),(5,53),(5,58),(5,72),(5,77),(9,82)]
for k in NEW: print(k,sorted(((round(len(G[k]&g)/max(1,len(G[k]|g)),2),i) for i,g in G.items() if i!=k),reverse=True)[:2])
print('전체',len(G)); K=list(G); print([(round(s,2),a,b) for i,a in enumerate(K) for b in K[:i] if min(len(G[a]),len(G[b]))>7 and (s:=len(G[a]&G[b])/len(G[a]|G[b]))>.6])
