# 사용: python3 scr/build83.py 단원  -> out88/NN.hwpx (skc/out/NN.hwpx 에서 83문항 교체 + 가우스 문항 삭제 + 단 배치)
import sys,re,os,copy,json,struct,zipfile
sys.path[:0]=['scr','/home/user/CMS/유형문제집/도구']
from lxml import etree
from data88 import D
from lay import Lay,H,HH
from eqmeasure import measure
u=int(sys.argv[1]); G_='/home/user/CMS/유형문제집/도구/그림/'
HC='{http://www.hancom.co.kr/hwpml/2011/core}'
COL=86173; BL=1600
HEAD={1:41,2:15,3:112,4:55,5:26,6:80,7:69,8:74,9:70}
CHP={1:'57',2:'0',3:'140',4:'24',5:'37',6:'37',7:'24',8:'23',9:'84'}
CONT={1:('55','1'),2:('49','2'),3:('118','0'),4:('10','0'),5:('41','2'),6:('31','2'),7:('13','0'),8:('45','0'),9:('29','2')}
SOLF={1:('6','0','12'),2:('7','0','23'),3:('5','0','22'),4:('10','0','26'),5:('11','0','14'),6:('11','0','15'),7:('9','0','15'),8:('9','0','13'),9:('11','0','15')}
COND={1:42,2:28,3:52,4:59,5:54,6:70,7:41,9:81,8:98}; BOGI={2:84,5:70,7:2}; NEMO={2:24,5:70,7:43}
DEL={4:[5,6,84,85,86],7:[4],8:[58,59,60,78,79,87]}.get(u,[])
src=f'../skc/out/{u:02d}.hwpx'; z=zipfile.ZipFile(src); F={i.filename:z.read(i.filename) for i in z.infolist()}; INF=z.infolist()
root=etree.fromstring(F['Contents/section0.xml']); hdr=etree.fromstring(F['Contents/header.xml']); L=Lay(hdr)
G={};cur=0
for p in root.findall(H+'p'):
    e=p.find('.//'+H+'endNote')
    if e is not None: cur=int(e.find('.//'+H+'autoNum').get('num'))
    G.setdefault(cur,[]).append(p)
T={n:[copy.deepcopy(p) for p in P] for n,P in G.items() if n in {HEAD[u],COND.get(u),BOGI.get(u),NEMO.get(u)}}
S2={1:(33,37),2:(24,35),3:(48,59),4:(37,48),5:(36,46),6:(39,52),7:(35,46),8:(34,44),9:(46,60)}[u]   # STEP 2는 그대로(사용자)
W={int(k.split('-')[1]):d for k,d in D.items() if k.startswith(f'{u}-') and k!='2-NEW' and not S2[0]<=int(k.split('-')[1])<=S2[1]}
XN=D['2-NEW'] if u==2 else None
# 수식 크기
al=sorted({s for d in list(W.values())+([XN] if XN else []) for f in('stem','cond','bogi','post','sol','ch') for x in(d[f] or []) for s in x.split('$')[1::2]}|{s for d in list(W.values())+([XN] if XN else []) for s in d['ans'].split('$')[1::2]})
res,_=measure(al); EQ={}; bad=[(a,r) for a,r in zip(al,res) if r[3] or r[0]<3]; assert not bad,('수식 크기 재기 실패',len(bad),bad[:3])
for sc,r in zip(al,res):
    w,h,asc=r[:3]; HH_=int(max(1125,57.14*h+303)) if h>20.5 else 1313 if '^' in sc else 1125
    EQ[sc]=(int(68.8*w+61),HH_,int(max(50,min(90,111.7*(asc/h)-2.6))) if h else 85)
nid=[max(int(x.get('id')) for x in root.iter() if (x.get('id') or '').isdigit() and int(x.get('id'))<2147483000)+100]
def ID(): nid[0]+=1; return str(nid[0])
def eqt(ps):
    return copy.deepcopy(next(e for p in ps for e in p.iter(H+'equation') if e.get('baseUnit')=='1100'))
def eq(sc,t):
    e=copy.deepcopy(t); e.tail=None; e.set('id',ID()); w,h,b=EQ[sc]; e.set('baseLine',str(b)); s=e.find(H+'sz'); s.set('width',str(w)); s.set('height',str(h)); e.find(H+'script').text=sc; return e
def run(p,cid,s,t,nemo=None):
    r=etree.SubElement(p,H+'run'); r.set('charPrIDRef',cid)
    for k,g in enumerate(s.split('$')):
        if k%2: r.append(eq(g,t)); continue
        if nemo is not None and '보기에서' in g:
            a,b=g.split('보기에서',1)
            if a: etree.SubElement(r,H+'t').text=a
            n=copy.deepcopy(nemo); n.tail=None
            for x in n.iter():
                if x.get('id') and x.tag in(H+'rect',H+'equation'): x.set('id',ID())
            r.append(n); etree.SubElement(r,H+'t').text='에서'+b
        elif g: etree.SubElement(r,H+'t').text=g
    return r
def para(pp,st):
    p=etree.Element(H+'p')
    for k,v in dict(id='0',paraPrIDRef=pp,styleIDRef=st,pageBreak='0',columnBreak='0',merged='0').items(): p.set(k,v)
    return p
def noseg(p):
    for g in list(p.iter(H+'linesegarray')): g.getparent().remove(g)
top=lambda p,tag:[x for x in p.iter(tag) if not any(a.tag==H+'endNote' for a in x.iterancestors())]
def cid_text(p): return next(r.get('charPrIDRef') for r in p.findall(H+'run') if r.find(H+'ctrl') is None and ''.join(x.text or '' for x in r.findall(H+'t')).strip())
hd=T[HEAD[u]][0]; CT=cid_text(hd); ET=eqt([hd]); HR=next(r for r in hd.findall(H+'run') if r.find('.//'+H+'endNote') is not None).get('charPrIDRef')
sp=next(q for P in G.values() for p in P[:1] for q in p.iter(H+'p') if (q.get('paraPrIDRef'),q.get('styleIDRef'))==SOLF[u][:2] and any(a.tag==H+'endNote' for a in q.iterancestors()) and any(r.get('charPrIDRef')==SOLF[u][2] and any(e.get('baseUnit')=='1100' for e in r.iter(H+'equation')) for r in q.findall(H+'run')))
ES=eqt([sp]); NEMO_=None
if u in NEMO: NEMO_=next(x for x in top(T[NEMO[u]][0] if u!=2 and u!=7 else T[NEMO[u]][1],H+'rect') ) if False else next(x for p in T[NEMO[u]] for x in top(p,H+'rect') if '보 기' in ''.join(x.itertext()) and not any(a.tag==H+'tbl' for a in x.iterancestors()))
# 선지 본보기(3+2)
def chpat(p): return re.sub(r'\s','',''.join(('$' if x.tag==H+'equation' else (x.text or '') if x.tag==H+'t' else '') for x in top(p,'{*}*') if x.tag in(H+'equation',H+'t'))+'')
CHT=None
for n,P in G.items():
    for a,b in zip(P,P[1:]):
        if a.get('paraPrIDRef')==CHP[u] and b.get('paraPrIDRef')==CHP[u] and len(top(a,H+'equation'))==3 and len(top(b,H+'equation'))==2 and ''.join(a.itertext()).strip()[:1]=='①' and ''.join(b.itertext()).strip()[:1]=='④' and not a.findall('.//'+H+'lineBreak') and all(e.get('baseUnit')=='1100' for e in top(a,H+'equation')): CHT=(copy.deepcopy(a),copy.deepcopy(b)); CHN=n; break
    if CHT: break
def choices(ch):
    o=[]; k=0
    for t in CHT:
        p=copy.deepcopy(t); noseg(p)
        for r in p.findall(H+'run'):
            for x in list(r):
                if x.tag==H+'equation':
                    c=ch[k]; k+=1
                    if c[0]=='$': n=eq(c.strip('$'),x)
                    else: n=etree.Element(H+'t'); n.text=c
                    r.replace(x,n)
        # 앞뒤 불필요한 빈칸·마지막 탭 정리
        ts=[x for x in p.iter(H+'t')]
        for x in ts[-1:]:
            for c in list(x):
                if c.tag==H+'tab': x.remove(c)
            x.text=(x.text or '').rstrip() if ts[-1] is not ts[0] else x.text
        o.append(p)
    assert k==5; return o
def box(n,lines,kind):
    P=T[n]; q=next(p for p in P if any(t.get('colCnt')==('5' if kind=='bogi' else '3') for t in top(p,H+'tbl'))); p=copy.deepcopy(q); noseg(p)
    for r in list(p.findall(H+'run')):       # 표만 남김
        if not r.findall(H+'tbl'): p.remove(r); continue
        for x in list(r):
            if x.tag!=H+'tbl': r.remove(x)
    p.set('pageBreak','0'); p.set('columnBreak','0'); assert len(p.findall(H+'run'))==1
    if p.find('.//'+H+'endNote') is not None or q.get('paraPrIDRef')==P[0].get('paraPrIDRef'): p.set('paraPrIDRef',CONT[u][0])
    t=p.find('.//'+H+'tbl'); rc=next(x for x in t.iter(H+'rect') if x.find(H+'drawText') is not None and x.find(H+'curSz') is not None and int(x.find(H+'curSz').get('width'))>20000)
    sl=rc.find(H+'drawText').find(H+'subList'); ps=sl.findall(H+'p'); q0=min(ps,key=lambda a:L.p[a.get('paraPrIDRef')][4]!=0 or L.p[a.get('paraPrIDRef')][3]!=0); cid=q0.find(H+'run').get('charPrIDRef'); pp=(q0.get('paraPrIDRef'),q0.get('styleIDRef'))
    te=copy.deepcopy(next((e for e in rc.iter(H+'equation') if e.get('baseUnit')=='1100'),ES))
    for a in ps: sl.remove(a)
    hh=0
    for s in lines:
        a=para(*pp); run(a,cid,s,te); sl.append(a); pr=L.p[pp[0]]
        w=int(rc.find(H+'curSz').get('width'))-850
        hh+=pr[0]+pr[1]+sum(max(1125,x)+int(10*(pr[2]-100)) for x in L.lines(a,w))
    hh+=567; cz=rc.find(H+'curSz'); old=int(cz.get('height')); tz=t.find(H+'sz'); dif=int(tz.get('height'))-old
    if kind!='bogi': dif=1000
    cz.set('height',str(hh)); tz.set('height',str(hh+dif)); ri=rc.find(H+'rotationInfo'); ri.set('centerY',str(hh//2)); m=rc.find('.//'+HC+'scaMatrix'); m.set('e5','%.6f'%(hh/int(rc.find(H+'orgSz').get('height'))))
    for x in t.iter():
        if x.tag in(H+'tbl',H+'rect',H+'pic'): x.set('id',ID())
    t.set('id',ID()); return p
CEN=next(p.get('id') for p in hdr.iter(HH+'paraPr') if p.find(HH+'align').get('horizontal')=='CENTER' and L.p[p.get('id')]==(0,0,160,0,0,0))
TW=json.load(open(G_+'sky_widths.json')); NEWB=[]
PICT=copy.deepcopy(next(x for x in root.iter(H+'pic') if x.find(H+'pos').get('treatAsChar')=='1'))
from swappic import resize_pic
def picp(name):
    b=open(G_+name+'.png','rb').read(); w,h=struct.unpack('>II',b[16:24]); W_=TW[name+'.png']; H_=round(h*W_/w); i=f'image{900+len(NEWB)}'; NEWB.append((i,b))
    x=copy.deepcopy(PICT); x.tail=None
    for c in x.findall(H+'shapeComment'): x.remove(c)
    s=resize_pic(etree.tostring(x,encoding='unicode'),W_,H_); s=re.sub(r'binaryItemIDRef="[^"]*"',f'binaryItemIDRef="{i}"',s); x=etree.fromstring(s); x.set('id',ID()); x.set('instid',ID())
    om=x.find(H+'outMargin'); om.set('top','200'); om.set('bottom','200')
    p=para(CEN,'0'); r=etree.SubElement(p,H+'run'); r.set('charPrIDRef',CT); r.append(x); etree.SubElement(r,H+'t'); return p
def blank(p):
    return not ''.join((x.text or '')+''.join(c.tail or '' for c in x) for x in top(p,H+'t')).strip() and not any(top(p,t) for t in(H+'equation',H+'pic',H+'tbl',H+'rect',H+'container',H+'endNote',H+'ctrl'))
def isbrk(p): return '1' in(p.get('pageBreak'),p.get('columnBreak'))
def headp(p):  # 유형·개념·STEP 제목 문단
    s=''.join(p.itertext()); return bool(top(p,H+'container')) and p.find('.//'+H+'endNote') is None and any(''.join(x.itertext()).strip() in('유형','개념') or 'STEP' in ''.join(x.itertext()) for x in top(p,H+'rect'))
def split(P):
    i=1
    tail=next((k for k in range(1,len(P)) if isbrk(P[k]) or headp(P[k])),len(P))
    b=max([k for k in range(tail) if not blank(P[k])])+1
    return P[:b],P[b:tail],P[tail:]
def vp(p):
    g=p.find(H+'linesegarray'); return int(g[0].get('vertpos')) if g is not None and len(g) else None
ORD=[n for n in G if n]; POS={n:vp(G[n][0]) for n in ORD}; TP={n:(vp(split(G[n])[2][0]) if split(G[n])[2] else None) for n in ORD}
BR={n:(isbrk(split(G[n])[2][0]) if split(G[n])[2] else False) for n in ORD}
log=[]
def btm(bl):
    c=[x for x in bl if L.p[x.get('paraPrIDRef')][:3]==(0,0,160)]; c=sorted(c,key=lambda x:abs(L.height(x,False)-1600))
    t=copy.deepcopy(c[0]) if c else para('0','0'); noseg(t)
    if t.find(H+'run') is None: r=etree.SubElement(t,H+'run'); r.set('charPrIDRef',CT)
    for r in t.findall(H+'run'):
        if L.c[r.get('charPrIDRef')][0]!=1000: r.set('charPrIDRef',CT)
    return t
assert L.c[CT][0] in(1000,1100),L.c[CT]
def blh(bl): return L.height(btm(bl),False)
def setblank(P,body,bl,m,after):
    t=btm(bl)
    for x in bl: root.remove(x)
    k=root.index(body[-1]); nb=[]
    for j in range(m): x=copy.deepcopy(t); root.insert(k+1+j,x); nb.append(x)
    return nb
def bodyh(b,new): return sum(L.height(p,seg=not new) for p in b)
shift={}
def newbody(n,d):
    P=G[n]; body,bl,tail=split(P); P0=P[0]
    ctr=next(c for c in P0.iter(H+'ctrl') if c.find(H+'endNote') is not None)
    oth=[c for p in body for c in top(p,H+'ctrl') if c is not ctr and not any(a.tag in(H+'tbl',H+'drawText') for a in c.iterancestors())]; assert not oth,(n,'다른 ctrl')
    B=[]; p=para(hd.get('paraPrIDRef'),hd.get('styleIDRef'))
    for k in('pageBreak','columnBreak'): p.set(k,P0.get(k))
    r=etree.SubElement(p,H+'run'); r.set('charPrIDRef',HR); r.append(ctr); ctr.tail=None; run(p,CT,d['stem'][0],ET,NEMO_ if d['bogi'] else None); B.append(p)
    if d['fig']: B.append(picp(d['fig']))
    if d['cond']: B.append(box(COND[u],d['cond'],'cond'))
    for s in d['post']: q=para(*CONT[u]); run(q,CT,s,ET,NEMO_ if d['bogi'] else None); B.append(q)
    if d['bogi']: B.append(box(BOGI[u],d['bogi'],'bogi'))
    if d['ch']: B+=choices(d['ch'])
    k=root.index(P0)
    for j,x in enumerate(B): root.insert(k+j,x)
    for x in body: root.remove(x)
    # 해설
    en=p.find('.//'+H+'endNote'); sl=en.find(H+'subList'); ps=sl.findall(H+'p'); a=ps[0]; noseg(a); kr=next(r for r in a.findall(H+'run') if r.find('.//'+H+'autoNum') is not None)
    for q in ps[1:]: sl.remove(q)
    for r in a.findall(H+'run'):
        if r is not kr: a.remove(r)
    for x in list(kr):
        if x.tag!=H+'ctrl': kr.remove(x)
    c0=kr.get('charPrIDRef'); run(a,c0 if c0==SOLF[u][2] or L.c[c0]==L.c[SOLF[u][2]] else SOLF[u][2],' [정답] '+d['ans'],ES)
    for s in d['sol']: q=para(*SOLF[u][:2]); run(q,SOLF[u][2],s,ES); sl.append(q)
    G[n]=B+bl+tail; return B
swapped=set()
for n in ORD:
    if n in W: newbody(n,W[n]); swapped.add(n)
def nxt(n): i=ORD.index(n); return ORD[i+1] if i+1<len(ORD) else None
def place(n,pos,rel=None):
    """n의 빈 줄 맞춤. pos=이 문항의 단 안 시작 위치. 돌려줌: 다음 것이 같은 단이면 그 새 위치"""
    body,bl,tail=split(G[n]); BL=blh(bl); h=bodyh(body,n in swapped); m=nxt(n); X=tail[0] if tail else (G[m][0] if m else None); xp=TP[n] if tail else (POS[m] if m else None)
    same=xp is not None and xp>POS[n] and not (X is not None and isbrk(X)) and rel is None
    if same:
        k=round((xp-POS[n]-h)/BL); f=''
        if k<4: k=4; f='밀림'
    else:
        k=int((COL-pos-h)/BL)-3; f=''
        if X is not None and not isbrk(X): X.set('columnBreak','1')
        if k<3: f='넘침'
    nb=setblank(G[n],body,bl,max(k,1),tail); G[n]=body+nb+tail
    log.append((n,'같은 단' if same else '단 끝',pos,h,max(k,1),f)); return pos+h+max(k,1)*BL if same else 0
np={}
for n in ORD:
    if n in swapped:
        pos=np.get(n,POS[n]); 
        if pos is None: log.append((n,'위치 모름')); continue
        r=place(n,pos); m=nxt(n)
        if r and not split(G[n])[2] and m:
            np[m]=r
            if m not in swapped and m not in DEL:   # 같은 단 아래 문항(안 바뀜)도 단 끝까지 맞춤
                b=split(G[m]); x=(TP[m] if b[2] else POS.get(nxt(m)))
                if x is not None and x<=POS[m]: place(m,r)
                elif abs(r-POS[m])>800: log.append((m,'확인 필요',r,POS[m]))
        elif r and split(G[n])[2]: log.append((n,'뒤 제목 위치',r,TP[n]))
# 삭제와 다시 짝짓기
def rm(n):
    body,bl,tail=split(G[n])
    for x in body+bl: root.remove(x)
    i=ORD.index(n)
    if tail: G[ORD[i-1]]+=tail; TP[ORD[i-1]]=TP[n]; BR[ORD[i-1]]=True
    ORD.remove(n); del G[n]
def pair(a,b):
    ba,la,ta=split(G[a]); ha=bodyh(ba,a in swapped)
    if b is None: place(a,0,1); G[a][0].set('columnBreak','1'); return
    bb,lb,tb=split(G[b]); hb=bodyh(bb,b in swapped); assert not ta,(a,'제목'); BL=blh(la)
    T_=max(41000,ha+8*BL); T_=min(T_,COL-hb-8*BL); k=round((T_-ha)/BL)
    if k<6: log.append((a,b,'좁음',ha,hb))
    G[a]=ba+setblank(G[a],ba,la,k,ta); G[a][0].set('columnBreak','1'); G[b][0].set('columnBreak','0')
    k2=int((COL-ha-k*BL-hb)/BL)-3; G[b]=bb+setblank(G[b],bb,lb,max(k2,1),tb)+tb; log.append((a,b,'짝',ha,k,hb,k2))
if u==8:
    # 유형 03(가우스 기호) 없애기: 58·59·60 삭제, 57·61은 STEP 4의 78·79 자리로, 유형 04 → 03
    for n in(58,59,60,78,79): rm(n)
    b1,l1,t1=split(G[61]); b0,l0,t0=split(G[56]); assert '가우스' in ''.join(t0[0].itertext()) and '해의 조건' in ''.join(t1[0].itertext()) and len(t0)==len(t1)==1
    no=[x for x in t1[0].iter(H+'t') if x.text=='04']; assert len(no)==1; no[0].text='03'
    root.replace(t0[0],t1[0]); G[56]=b0+l0+t1; G[61]=b1+l1
    for x in G[57]+G[61]: root.remove(x)
    k=root.index(G[80][0])
    for j,x in enumerate(G[57]+G[61]): root.insert(k+j,x)
    for n in(57,61): ORD.remove(n)
    i=ORD.index(80); ORD[i:i]=[57,61]; pair(57,61); G[80][0].set('columnBreak','1')
if u==7:
    rm(4); TP[3]=None; POS[5]=43000; place(3,POS[3])
for n in DEL:
    if n in ORD: rm(n)
if u==7:   # 옛 35번(8단원 36번과 같은 문제) 삭제: STEP 2 첫 단 36·37, 둘째 단 38·39, 셋째 단 40
    rm(35); TOP=4737; COL-=TOP; pair(36,37); G[36][0].set('columnBreak','0'); COL+=TOP; pair(38,39); pair(40,None)
RE={4:87,8:86}.get(u)
if RE:
    R=ORD[ORD.index(RE):]
    while R:
        a=R.pop(0); b=R.pop(0) if R else None; pair(a,b); 
        if b and R: G[R[0]][0].set('columnBreak','1')
if u==4:   # 34번(옛 36): 원본에 비어 있던 오른쪽 그림 자리에 반원 그림
    q=picp('skc4_34').find('.//'+H+'pic'); q.set('textWrap','SQUARE'); ps_=q.find(H+'pos')
    for k,v in dict(treatAsChar='0',flowWithText='1',allowOverlap='0',vertRelTo='PARA',horzRelTo='PARA',vertAlign='TOP',horzAlign='RIGHT',vertOffset='0',horzOffset='0').items(): ps_.set(k,v)
    om=q.find(H+'outMargin'); om.set('left','850'); om.set('top','0'); om.set('bottom','0')
    r0=[r for r in G[36][0].findall(H+'run') if r.find('.//'+H+'endNote') is None][0]; r0.insert(0,q); print('34번 그림',dict(q.find(H+'sz').attrib))
    for p in G[35]:      # 옛 34번 그림은 33번 쪽 문단에 붙어 있었다(글자 P·A·H·B) → 겹치지 않게 뺀다
        for c in list(p.iter(H+'container')):
            if c.find(H+'pos') is not None and sorted(re.findall(r'rm ([A-Z])',' '.join(x.text or '' for x in c.iter(H+'script'))))==['A','B','H','P']: c.getparent().remove(c); print('옛 34번 그림 뺌')
if u==9:   # 계승 뒤의 등호가 ≠로 찍히던 원래 식
    for x in root.iter(H+'script'):
        t=re.sub(r'(\d!)=(?=\d)',r'\1 =',x.text or '')
        if t!=x.text: print('계승 등호',x.text,'→',t); x.text=t
if XN:   # 보인고 14번: STEP 4 맨 뒤에 새 문항으로(85번 아래)
    b,bl,tail=split(G[85]); q=copy.deepcopy(b[0]); e=q.find('.//'+H+'endNote'); e.set('instId',ID()); w=[copy.deepcopy(x) for x in bl[:2]]; k=root.index((b+bl)[-1])
    for j,x in enumerate([q]+w): root.insert(k+1+j,x)
    G[85]=b+bl; G[86]=[q]+w+tail; ORD.append(86); newbody(86,XN); swapped.add(86); pair(85,86); G[85][0].set('columnBreak','1')
num=0
for a in root.iter(H+'autoNum'):
    if a.get('numType')=='ENDNOTE': num+=1; a.set('num',str(num))
# 저장
F['Contents/section0.xml']=etree.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
hp=F['Contents/content.hpf'].decode(); assert 'image900' not in hp
hp=hp.replace('</opf:manifest>',''.join(f'<opf:item id="{i}" href="BinData/{i}.png" media-type="image/png" isEmbeded="1"/>' for i,_ in NEWB)+'</opf:manifest>'); F['Contents/content.hpf']=hp.encode()
os.makedirs('out88',exist_ok=True); o=zipfile.ZipFile(f'out88/{u:02d}.hwpx','w')
for i in INF: o.writestr(i,F[i.filename],compress_type=i.compress_type)
for i,b in NEWB: o.writestr(f'BinData/{i}.png',b,compress_type=zipfile.ZIP_DEFLATED)
o.close()
wide=[(k,w[0],s[:60]) for s,w in EQ.items() if w[0]>27500 for k,d in W.items() if any(s in x for f in('stem','cond','post','sol') for x in d[f])]
print('##',u,'바꿈',len(swapped),'삭제',len(DEL),'문항',num,'그림',len(NEWB),'선지 본보기',CHN); print('\n'.join(str(x) for x in log)); print('긴 식',wide)
