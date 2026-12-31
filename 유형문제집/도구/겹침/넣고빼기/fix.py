# 4-59(=4-73) 빼기, 5단원 STEP 3 유형 번호 04(두 번째)·05·06 → 05·06·07: python3 fix.py → f9/out/{04,05}.hwpx, f9/map.json
import sys; sys.argv=['x']; sys.path[:0]=['/tmp/claude-0/s/143653487657/scratchpad/f6/scr']
from list import *
def noseg(p):
    for g in list(p.iter(H+'linesegarray')): g.getparent().remove(g)
def save(x,u,F0):
    num=0
    for a in x.root.iter(H+'autoNum'):
        if a.get('numType')=='ENDNOTE': num+=1; a.set('num',str(num))
    x.F['Contents/section0.xml']=etree.tostring(x.root,xml_declaration=True,encoding='UTF-8',standalone=True); o=zipfile.ZipFile(S+f'f9/out/{u:02d}.hwpx','w')
    for i in x.INF: o.writestr(i,x.F[i.filename],compress_type=i.compress_type)
    o.close(); print(u,'문항',num)
f=lambda x,n:''.join(e.text or '' for p in x.P[n][0] for e in p.iter(H+'script') if not any(a.tag==H+'endNote' for a in e.iterancestors()))
x=U(4,S+'f8/out/04.hwpx'); print('같은지',f(x,59),'|',f(x,73))
b,l,t=x.P[59]; assert t and isbrk(t[0])
for p in b+l: x.root.remove(p)
bl=copy.deepcopy(x.P[57][1][0]); noseg(bl); k=int((COL-x.vp(57)-x.h(57)-x.h(58)-2*BL)/2/BL) if x.vp(57) else 18
for n in (57,58):
    b,l,_=x.P[n]
    for p in l: x.root.remove(p)
    i=x.root.index(b[-1])+1
    for j in range(k): x.root.insert(i+j,copy.deepcopy(bl))
print('빈 줄',k); save(x,4,0)
y=U(5,S+'f8/out/05.hwpx')
for n,a,c,w in((62,'04','05','이차방정식의 근의 분리'),(67,'05','06','이차함수의 최댓값과 최솟값'),(76,'06','07','이차함수의 그래프와 직선이 만드는 도형의 넓이')):
    q=[e for p in y.P[n][2] for e in p.iter(H+'t') if (e.text or '').strip()]; assert q[0].text.strip()==a and q[1].text.strip()==w,(n,[e.text for e in q]); q[0].text=q[0].text.replace(a,c)
save(y,5,0)
m={f'4-{n}':f'4-{n-(n>59)}' for n in range(1,100) if n!=59}; m.update({f'5-{n}':f'5-{n}' for n in range(1,104)}); json.dump(m,open(S+'f9/map.json','w'))
