import sys
u,a,b=map(int,sys.argv[1:4]); sys.argv=['x']; sys.path[:0]=['/tmp/claude-0/s/143653487657/scratchpad/f6/scr']
from list import *
x=U(u,path(u))
for n in sorted(x.P):
    if a<=n<=b:
        bd,l,tl=x.P[n]; f=bd[0]
        print(n,'P' if f.get('pageBreak')=='1' else 'C' if f.get('columnBreak')=='1' else ' ','vp',x.vp(n),'h',x.h(n),'문단',len(bd),'빈',len(l),[round(x.L.height(q,False)) for q in l][:3],'꼬리',[( 'P' if p.get('pageBreak')=='1' else 'C' if p.get('columnBreak')=='1' else '-', round(x.L.height(p,False)), ''.join(e.text or '' for e in p.iter(H+'t')).strip()[:16]) for p in tl], [c for c in('tbl','rect','pic','container') if bd[0].getparent() is not None and any(True for q in bd for _ in q.iter(H+c))])
