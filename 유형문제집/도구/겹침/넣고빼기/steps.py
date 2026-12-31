# 단원별 STEP 1·2·3·4 문제 수: 제목 띠의 'STEP n'으로 나눔 → f8/steps.json
import sys; sys.argv=['x']; sys.path[:0]=['/tmp/claude-0/s/143653487657/scratchpad/f6/scr']
from list import *
def P(u,new): return S+f'f8/out/{u:02d}.hwpx' if new and u in(2,3,4,5,6,9) else path(u)
R={}
for new in(0,1):
    for u in range(1,11):
        x=U(u,P(u,new)); c={}; rg={}; st=1; ty={}
        def see(ps):
            global st
            for p in ps:
                for r in top(p,H+'rect'):
                    m=re.search(r'STEP\s*(\d)',''.join(r.itertext()))
                    if m: st=int(m[1])
        see(x.pre); first=st
        for n in sorted(x.P): c[st]=c.get(st,0)+1; rg.setdefault(st,[n,n])[1]=n; see(x.P[n][2])
        R[f'{u}-{new}']=(c,rg); print('새' if new else '앞',u,first,c,sum(c.values()),rg)
json.dump(R,open(S+'f8/steps.json','w'))
