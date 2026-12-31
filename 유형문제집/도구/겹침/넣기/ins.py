# 6단원 유형 05 공통근에 새 문제 2개 넣기: python3 ins.py → f5/out/06.hwpx, f5/map.json(옛 번호→새 번호)
import sys; sys.path[:0]=['/tmp/claude-0/s/143653487657/scratchpad/f3/scr','/home/user/CMS/유형문제집/도구/겹침/내신후보']
from core import *
from eqmeasure import measure
import l2h
NEW=[dict(q=r'두 방정식 $x^3-2x^2-5x+6=0$, $x^2+kx+6=0$이 공통인 근을 갖도록 하는 모든 실수 $k$의 값의 합을 구하시오.',a=r'$-7$',
 s=[r'$x^3-2x^2-5x+6=(x-1)(x+2)(x-3)$이므로 삼차방정식의 근은 $1$, $-2$, $3$이다.',
    r'이차방정식 $x^2+kx+6=0$이 이 중 하나를 근으로 가져야 하므로',
    r'(ⅰ) 근이 $1$일 때, $1+k+6=0$   $\therefore k=-7$', r'(ⅱ) 근이 $-2$일 때, $4-2k+6=0$   $\therefore k=5$', r'(ⅲ) 근이 $3$일 때, $9+3k+6=0$   $\therefore k=-5$',
    r'이상에서 모든 실수 $k$의 값의 합은', r'$-7+5+(-5)=-7$']),
 dict(q=r'두 삼차방정식 $x^3+x^2+ax+6=0$, $x^3-2x^2+bx-3=0$이 서로 다른 두 개의 공통인 근을 가질 때, 두 상수 $a$, $b$에 대하여 $a+b$의 값을 구하시오.',a=r'$5$',
 s=[r'공통인 두 근은 두 방정식을 변끼리 뺀 $3x^2+(a-b)x+9=0$의 두 근이다.',
    r'$\frac{a-b}{3}=c$라 하면 공통인 두 근은 $x^2+cx+3=0$의 근이므로 두 삼차방정식의 좌변은 모두 $x^2+cx+3$으로 나누어떨어진다.',
    r'이때 두 삼차방정식의 상수항이 각각 $6$, $-3$이므로', r'$x^3+x^2+ax+6=(x^2+cx+3)(x+2)$', r'$x^3-2x^2+bx-3=(x^2+cx+3)(x-1)$',
    r'$x^2$의 계수를 비교하면 $c+2=1$, $c-1=-2$   $\therefore c=-1$', r'$x$의 계수를 비교하면 $a=2c+3=1$, $b=3-c=4$',
    r'이때 $x^2-x+3=0$은 서로 다른 두 근을 가지므로 조건을 만족시킨다.', r'$\therefore a+b=5$'])]
M=69; x=U(6,S+'f4/out/06.hwpx'); L=x.L
for d in NEW: d['q']=l2h.text(d['q']); d['a']=l2h.text(d['a']); d['s']=[l2h.text(t) for t in d['s']]
al=sorted({e for d in NEW for t in [d['q'],d['a'],*d['s']] for e in t.split('$')[1::2]}); res,_=measure(al); EQ={}
assert not [a for a,r in zip(al,res) if r[3] or r[0]<3]
for sc,r in zip(al,res):
    w,h,asc=r[:3]; EQ[sc]=(int(68.8*w+61),int(max(1125,57.14*h+303)) if h>20.5 else 1313 if '^' in sc else 1125,int(max(50,min(90,111.7*(asc/h)-2.6))) if h else 85)
nid=[max(int(e.get('id')) for e in x.root.iter() if (e.get('id') or '').isdigit() and int(e.get('id'))<2147483000)+500]
def ID(): nid[0]+=1; return str(nid[0])
def noseg(p):
    for g in list(p.iter(H+'linesegarray')): g.getparent().remove(g)
b0,l0,t0=x.P[M]; hd=b0[0]; en=hd.find('.//'+H+'endNote'); sl=en.find(H+'subList')
ET=next(e for e in hd.iter(H+'equation') if e.get('baseUnit')=='1100' and not any(a.tag==H+'endNote' for a in e.iterancestors())); ES=next(e for e in sl.iter(H+'equation') if e.get('baseUnit')=='1100' or True)
R=hd.findall(H+'run'); CT=next(r.get('charPrIDRef') for r in R if r.find('.//'+H+'endNote') is None and ''.join(t.text or '' for t in r.findall(H+'t')).strip())
sp=sl.findall(H+'p')[1]; SC=sp.find(H+'run').get('charPrIDRef'); print('본문 글자',L.c[CT],'해설 글자',L.c[SC],'해설 문단',L.p[sp.get('paraPrIDRef')],'식 크기',ET.get('baseUnit'),ES.get('baseUnit'))
def eq(sc,t):
    e=copy.deepcopy(t); e.tail=None; e.set('id',ID()); w,h,b=EQ[sc]; e.set('baseLine',str(b)); z=e.find(H+'sz'); z.set('width',str(w)); z.set('height',str(h)); e.find(H+'script').text=sc; return e
def fill(r,s,t):
    for k,g in enumerate(s.split('$')):
        if k%2: r.append(eq(g,t))
        elif g: etree.SubElement(r,H+'t').text=g
def new(d):
    p=copy.deepcopy(hd); p.tail=None; noseg(p); p.set('pageBreak','0'); p.set('columnBreak','0'); n=p.find('.//'+H+'endNote'); n.set('instId',ID())
    er=next(r for r in p.findall(H+'run') if r.find('.//'+H+'endNote') is not None)
    for r in p.findall(H+'run'):
        if r is not er: p.remove(r)
    for c in list(er):
        if c.tag!=H+'ctrl': er.remove(c)
    assert len(er)==1; r=etree.SubElement(p,H+'run'); r.set('charPrIDRef',CT); fill(r,d['q'],ET)
    z=n.find(H+'subList'); Q=z.findall(H+'p'); a=Q[0]; kr=next(r for r in a.findall(H+'run') if r.find('.//'+H+'autoNum') is not None)
    for q in Q[1:]: z.remove(q)
    for r in a.findall(H+'run'):
        if r is not kr: a.remove(r)
    for c in list(kr):
        if c.tag!=H+'ctrl': kr.remove(c)
    fill(kr,' [정답] '+d['a'],ES)
    for t in d['s']:
        q=etree.SubElement(z,H+'p')
        for k in('id','paraPrIDRef','styleIDRef','pageBreak','columnBreak','merged'): q.set(k,sp.get(k,'0'))
        r=etree.SubElement(q,H+'run'); r.set('charPrIDRef',SC); fill(r,t,ES)
    return p
assert not isbrk(hd) and t0 and isbrk(t0[0]) and len(b0)==1
y0=x.vp(M); ps=[new(d) for d in NEW]; hs=[x.h(M)]+[L.height(p,False) for p in ps]; free=COL-y0-sum(hs)-3*BL; k=int(free/3/BL); assert k>=8
bl=copy.deepcopy(next(p for p in l0 if L.p[p.get('paraPrIDRef')][:3]==(0,0,160) and abs(L.height(p,False)-BL)<30)); noseg(bl)
for p in l0: x.root.remove(p)
i=x.root.index(hd)+1
for p in [z for q in [None]+ps for z in ([q] if q is not None else [])+[copy.deepcopy(bl) for _ in range(k)]]: x.root.insert(i,p); i+=1
print('시작',y0,'높이',hs,'빈 줄',k,'끝',y0+sum(hs)+3*k*BL)
num=0
for a in x.root.iter(H+'autoNum'):
    if a.get('numType')=='ENDNOTE': num+=1; a.set('num',str(num))
x.F['Contents/section0.xml']=etree.tostring(x.root,xml_declaration=True,encoding='UTF-8',standalone=True)
o=zipfile.ZipFile(S+'f5/out/06.hwpx','w')
for i in x.INF: o.writestr(i,x.F[i.filename],compress_type=i.compress_type)
o.close(); json.dump({f'6-{n}':f'6-{n+2*(n>M)}' for n in x.P},open(S+'f5/map.json','w')); print('문항',num)
