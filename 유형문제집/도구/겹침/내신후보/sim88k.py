import sys; sys.path.insert(0,'scr')
from lay import *
def sim(path):
    z=zipfile.ZipFile(path); L=Lay(etree.fromstring(z.read('Contents/header.xml'))); r=etree.fromstring(z.read('Contents/section0.xml'))
    col=0;y=0;out=[];sp=[];n=0;last={}
    for p in r.findall(H+'p'):
        if (p.get('columnBreak')=='1' or p.get('pageBreak')=='1') and (y>0 or col==0 and out): col+=1;y=0
        g=p.find(H+'linesegarray')
        e=p.find('.//'+H+'endNote')
        if e is not None: n=int(e.find('.//'+H+'autoNum').get('num'))
        pr=L.p[p.get('paraPrIDRef')]
        hs=[int(a.get('vertsize'))+int(a.get('spacing')) for a in g] if g is not None and len(g) else None
        if hs is None:
            h=L.height(p); hs=[h]
        ink=bool(''.join(p.itertext()).strip()) or p.find('.//'+H+'pic') is not None or p.find('.//'+H+'container') is not None
        first=None
        for k,h in enumerate(hs):
            if y+h-600>86173: col+=1; y=0
            if first is None: first=(col,y)
            y+=h
        y+=pr[1]
        if e is not None: out.append((n,)+first)
        if ink:
            if n in last and last[n]!=col and p.find('.//'+H+'container') is None: sp.append(n)
            last[n]=col if n not in last else last[n]
    return out,sorted(set(sp)),col
if __name__=='__main__':
    for u in range(1,11):
        a,s1,c1=sim(f'../skc/out/{u:02d}.hwpx'); b,s2,c2=sim(f'out89k/{u:02d}.hwpx')
        print(u,'단 수',c1,'→',c2,'| 단 넘어 갈라진 문항 전',s1,'후',s2)
        from collections import Counter
        C=Counter(x[1] for x in b); print('   한 단 3문항 이상',[ [x[0] for x in b if x[1]==c] for c in C if C[c]>2][:20], '단 순서',sorted(set(range(c2+1))-set(C)))
