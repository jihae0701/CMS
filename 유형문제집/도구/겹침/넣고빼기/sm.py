import sys
A=sys.argv[1:]; sys.argv=['x']; sys.path[:0]=['/tmp/claude-0/s/143653487657/scratchpad/f6/scr']
from list import *
X={}
def ln(p):
    o=[]
    for r in p.findall(H+'run'):
        o.append('⟨'+r.get('charPrIDRef')+'⟩')
        for c in r:
            if c.tag==H+'t': o.append((c.text or '')+''.join(('⇥'+z.get('width') if z.tag==H+'tab' else '<'+z.tag.split('}')[1]+'>')+(z.tail or '') for z in c))
            elif c.tag==H+'equation': o.append('$'+c.find(H+'script').text+'$'+('' if c.get('baseUnit')=='1100' else '['+c.get('baseUnit')+']'))
            else: o.append('['+c.tag.split('}')[1]+']')
    return ''.join(o)
for a in A:
    u,n=map(int,a.split('-')); x=X.setdefault(u,U(u,path(u))); print('##',a)
    for p in x.P[n][0]:
        print(' P',p.get('paraPrIDRef'),x.L.p[p.get('paraPrIDRef')],ln(p)[:300])
        for t in p.iter(H+'tbl'):
            print('    tbl',t.get('rowCnt'),t.get('colCnt'),'w',t.find(H+'sz').get('width'),'h',t.find(H+'sz').get('height'))
            for tc in t.iter(H+'tc'):
                s=tc.find(H+'cellSz'); ps=tc.find(H+'subList').findall(H+'p')
                if any(ln(q).split('⟩',1)[1:] and ln(q).split('⟩',1)[1] for q in ps): print('      ',tc.find(H+'cellAddr').attrib.values(),s.attrib.values(),[(q.get('paraPrIDRef'),ln(q)[:120]) for q in ps])
