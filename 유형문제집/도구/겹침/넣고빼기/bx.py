import sys
A=sys.argv[1:]; sys.argv=['x']; exec(open('sm.py').read().split('for a in A')[0].replace('A=sys.argv[1:]; sys.argv=',"_=")) if 0 else None
sys.path[:0]=['/tmp/claude-0/s/143653487657/scratchpad/f6/scr']
from list import *
exec(open('/tmp/claude-0/s/143653487657/scratchpad/f7/scr/sm.py').read().split('X={}')[1].split('for a in A')[0])
X={}
for a in A:
    u,n=map(int,a.split('-')); x=X.setdefault(u,U(u,path(u))); print('##',a)
    for t in (t for p in x.P[n][0] for t in p.iter(H+'tbl')):
        print(' tbl w,h',t.find(H+'sz').get('width'),t.find(H+'sz').get('height'),'rows',[[ (c.find(H+'cellSz').get('width'),c.find(H+'cellSz').get('height')) for c in r.findall(H+'tc')] for r in t.findall(H+'tr')])
        for r in t.iter(H+'rect'):
            print('   rect sz',r.find(H+'sz').attrib.get('width'),r.find(H+'sz').attrib.get('height'),'org',dict(r.find(H+'orgSz').attrib),'cur',dict(r.find(H+'curSz').attrib),'pt',[v.attrib.values() for v in r if 'pt' in v.tag],'sca',[v.get('e1')+'/'+v.get('e5') for v in r.iter(HC+'scaMatrix')],r.find(H+'drawText').get('lastWidth'),dict(r.find(H+'drawText').find(H+'textMargin').attrib))
            for q in r.find(H+'drawText').find(H+'subList').findall(H+'p'): print('      ',q.get('paraPrIDRef'),x.L.p[q.get('paraPrIDRef')],round(x.L.height(q,False)),ln(q)[:150])
