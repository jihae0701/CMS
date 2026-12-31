import sys
A=sys.argv[1:]; sys.argv=['x']; sys.path[:0]=['/tmp/claude-0/s/143653487657/scratchpad/f6/scr']
from list import *
exec(open('/tmp/claude-0/s/143653487657/scratchpad/f6/scr/seg.py').read().split("from core import *")[1])
for a in A:
    s=seg(path(int(a)) if a.isdigit() else a); print('##',a,'쪽',sum((c+1)//2 for c,_ in s))
    for c,L in s:
        d={}
        for n,k in L: d.setdefault(k,[]).append(n)
        print('  단',c,*[ d.get(k,'-') for k in range(c)])
