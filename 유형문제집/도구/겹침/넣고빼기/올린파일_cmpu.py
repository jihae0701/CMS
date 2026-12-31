import sys; UU=int(sys.argv[1]); exec(open('/tmp/claude-0/s/143653487657/scratchpad/f11/scr/cmp.py').read().split('for u in (1,2):')[0])
A=U(UU,P(UU)); B=U(UU,S+f'f11/in/{UU:02d}.hwpx'); N=lambda s:re.sub(r'[\s`~{}]','',s)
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
json.dump({'a':{k:v for k,v in a.items()},'b':b},open(S+f'f11/parts{UU}.json','w'),ensure_ascii=False)
ma={}
for n in sorted(b):
    r=sorted(((SM(None,G(b[n][0]),G(a[m][0]),autojunk=False).ratio(),-abs(m-n),m) for m in a),reverse=True)[0]
    if G(b[n][0])!=G(a[r[2]][0]) or G(b[n][1])!=G(a[r[2]][1]):
        print('=====',n,'← 우리',r[2],round(r[0],2)); 
        for t,w in((a[r[2]],'우리'),(b[n],'올린')): print('--',w); [print('Q',z) for z in t[0]]; [print('S',z) for z in t[1]]
pics=lambda x,n:[z for z in sig(x,x.P[n][0]) if z[0]=='〔']
print('제목'); 
for n,ps in [(0,B.pre)]+[(n,B.P[n][2]) for n in sorted(B.P)]:
    for p in ps:
        s=''.join(t.text or '' for t in p.iter(H+'t')).strip()
        if s and ('유형' in s or 'STEP' in s or '개념' in s): print(n,'뒤',s[:34])
cc=[]
for x in (A,B): cc.append([N(' '.join(sig(x,[p]))) for n in [0]+sorted(x.P) for p in (x.pre if n==0 else x.P[n][2]) if not blank(p)])
print('제목·개념 글 같음',cc[0]==cc[1],[ (p[:80]) for p in cc[0] if p not in cc[1]],[ (p[:80]) for p in cc[1] if p not in cc[0]])
