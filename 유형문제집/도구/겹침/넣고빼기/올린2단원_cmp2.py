exec(open('/tmp/claude-0/s/143653487657/scratchpad/f11/scr/cmp.py').read().split('for u in (1,2):')[0])
A=U(2,P(2)); B=U(2,S+'f11/in/02.hwpx'); N=lambda s:re.sub(r'[\s`~{}]','',s)
def parts(x,n):
    ps=x.P[n][0]; c=copy.deepcopy(ps); en=c[0].find('.//'+H+'endNote'); sl=en.find(H+'subList').findall(H+'p')
    s=[' '.join(sig(x,[q])) for q in sl]; en.getparent().remove(en); return [' '.join(sig(x,[q])) for q in c],s
a={n:parts(A,n) for n in A.P}; b={n:parts(B,n) for n in B.P}
from difflib import SequenceMatcher as SM
G=lambda L:N(' '.join(L))
used=set(); 
for n in sorted(b):
    r=sorted(((SM(None,G(b[n][0]),G(a[m][0]),autojunk=False).ratio(),m) for m in a if abs(m-n)<13 or True),reverse=True)[0]; k=r[1]; used.add(k)
    pq=G(b[n][0])==G(a[k][0]); ps=G(b[n][1])==G(a[k][1])
    if n!=k or not pq or not ps: print(n,'← 우리',k,round(r[0],2),'문제','같음' if pq else '다름','풀이','같음' if ps else '다름')
print('빠진 것',sorted(set(a)-used))
json.dump({'a':{k:v for k,v in a.items()},'b':b},open(S+'f11/parts.json','w'),ensure_ascii=False)
