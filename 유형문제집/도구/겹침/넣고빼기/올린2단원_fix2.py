# 올려 주신 2단원: 85번 풀이를 새 지수(226·225·224)에 맞게, 유형 번호 07·08 → 06·07: python3 fix2.py → f11/out/02.hwpx
import sys; sys.argv=['x']; sys.path[:0]=['/tmp/claude-0/s/143653487657/scratchpad/f6/scr']
from list import *
from eqmeasure import measure
x=U(2,S+'f11/in/02.hwpx'); sl=x.P[85][0][0].find('.//'+H+'endNote').find(H+'subList'); C=[]
for p in sl.findall(H+'p'):
    ch=False
    for e in p.iter(H+'equation'):
        s=e.find(H+'script'); t=s.text; n=t
        for a,b in(('2026','226'),('2025','225'),('2024','224'),('675','75'),('674','74')): n=n.replace(a,b)
        if n!=t: s.text=n; C.append((e,t,n)); ch=True
    if ch:
        for g in p.findall(H+'linesegarray'): p.remove(g)
r,_=measure([n for _,_,n in C])
for (e,t,n),q in zip(C,r): z=e.find(H+'sz'); w=int(68.8*q[0]+61); print(t,'→',n,z.get('width'),'→',w); z.set('width',str(w))
for m,a,b,w in((55,'07','06','인수정리'),(59,'08','07','연조립제법')):
    q=[e for p in x.P[m][2] for e in p.iter(H+'t') if (e.text or '').strip()]; assert (q[0].text.strip(),q[1].text.strip())==(a,w); q[0].text=q[0].text.replace(a,b)
x.F['Contents/section0.xml']=etree.tostring(x.root,xml_declaration=True,encoding='UTF-8',standalone=True); o=zipfile.ZipFile(S+'f11/out/02.hwpx','w')
for i in x.INF: o.writestr(i,x.F[i.filename],compress_type=i.compress_type)
o.close()
