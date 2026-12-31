import sys; sys.path[:0]=['/tmp/claude-0/s/143653487657/scratchpad/f3/scr']
from core import *
# 쪽 나눔 사이의 단 수가 홀수면 빈 단이 하나 생김
def seg(path):
    x=U(1,path); y=0; c=0; seg=[]; lab=[]; n=0; col={}
    for p in x.root.findall(H+'p'):
        e=p.find('.//'+H+'endNote')
        if p.get('pageBreak')=='1' and (y or c): seg.append((c+1,lab)); c=0;y=0;lab=[]
        elif p.get('columnBreak')=='1' and y: c+=1;y=0
        g=p.find(H+'linesegarray'); pr=x.L.p[p.get('paraPrIDRef')]
        for h in ([int(a.get('vertsize'))+int(a.get('spacing')) for a in g] if g is not None and len(g) else [x.L.height(p)]):
            if y+h-600>86173: c+=1;y=0
            y+=h
        y+=pr[1]
        if e is not None: lab.append((int(e.find('.//'+H+'autoNum').get('num')),c))
    seg.append((c+1,lab)); return seg
