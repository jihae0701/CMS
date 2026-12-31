# 두 번 실린 문제 빼기(5-95, 1-67, 6-91, 9-100의 (1)): python3 drop.py → f4/out/NN.hwpx, f4/map.json. move.py에서 옮기기·그림을 뺀 것
import sys; sys.path.insert(0,'/tmp/claude-0/s/143653487657/scratchpad/f3/scr')
from core import *
from collections import Counter
from swappic import resize_pic
G_='/home/user/CMS/유형문제집/도구/그림/'; TW=json.load(open(G_+'sky_widths.json'))
BS.update({u:S+f'f3/out/{u:02d}.hwpx' for u in BS if u!=2}); X={u:U(u) for u in BS}; q=lambda s:tuple(map(int,s.split('-'))); H0={(u,n):x.h(n) for u,x in X.items() for n in x.P}
FIG={}
PLAN={1:[[66,68]],5:[[96,97],[98,99],[100,101],[102,103],[104],[105]],6:[[90,92],[93,94],[95,96],[97,98],[99,100],[101]]}
OUT={1:[67],5:[95],6:[91]}; AFTER={}
TO={k:u for u,P in PLAN.items() for c in P for k in c if isinstance(k,str)}
def IDs(x): x.nid=max(int(e.get('id')) for e in x.root.iter() if (e.get('id') or '').isdigit() and int(e.get('id'))<2147483000)+500
def ID(x): x.nid+=1; return str(x.nid)
for x in X.values(): IDs(x); x.new=[]; x.bin=[]
def noseg(p):
    for g in list(p.iter(H+'linesegarray')): g.getparent().remove(g)
def addbin(x,b,ext):
    i=f'image{1200+len(x.bin)}'; assert f'"{i}"' not in x.hp; x.bin.append((i,b,ext)); return i
# ---- 그림
flog=[]
def newfig(u,n,names):
    x=X[u]; L=[]
    for p in x.P[n][0]:
        for c in list(p.iter(H+'pic')):
            if c.find(H+'pos') is None or any(a.tag==H+'endNote' for a in c.iterancestors()) or int(c.find(H+'sz').get('height'))<3400: continue
            L.append(c)
    assert len(L)==len(names),(u,n,len(L))
    for c,nm in zip(L,names):
        b=open(G_+f'skc{nm}.png','rb').read(); w,h=struct.unpack('>II',b[16:24]); W=TW[f'skc{nm}.png']; HH_=round(h*W/w); oz=c.find(H+'sz'); old=(int(oz.get('width')),int(oz.get('height'))); assert HH_<=old[1] and W<=old[0],(nm,W,HH_,old)
        y=copy.deepcopy(PICT); y.tail=None
        for s in y.findall(H+'shapeComment'): y.remove(s)
        y=etree.fromstring(re.sub(r'binaryItemIDRef="[^"]*"',f'binaryItemIDRef="{addbin(x,b,"png")}"',resize_pic(etree.tostring(y,encoding='unicode'),W,HH_))); y.set('id',ID(x)); y.set('instid',ID(x))
        for k in('textWrap','textFlow','zOrder'): y.set(k,c.get(k))
        for t in('pos','outMargin'): o=y.find(H+t); o.getparent().replace(o,copy.deepcopy(c.find(H+t)))
        # 줄어든 만큼 바깥 여백을 늘려 원래와 같은 자리를 차지하게(줄 정보도 그대로)
        m=y.find(H+'outMargin'); sd='left' if y.find(H+'pos').get('horzAlign')=='RIGHT' and y.find(H+'pos').get('treatAsChar')=='0' else 'right'
        m.set(sd,str(int(m.get(sd))+old[0]-W)); m.set('bottom',str(int(m.get('bottom'))+old[1]-HH_)); y.tail=c.tail; c.getparent().replace(c,y)
        flog.append((f'{u}-{n}',nm,old,(W,HH_),y.get('textWrap'),y.find(H+'pos').get('horzAlign')))
PICT=copy.deepcopy(next(p for p in X[9].root.iter(H+'pic') if p.find(H+'pos').get('treatAsChar')=='1'))
for u,D in FIG.items():
    for n,names in D.items(): newfig(u,n,names)
# ---- 서식 옮기기
TAG={'charPr':'charProperties','paraPr':'paraProperties','borderFill':'borderFills','tabPr':'tabProperties','style':'styles'}
class Imp:
    """단원 a의 머리글(header) 서식을 단원 b로: 같은 것이 있으면 그 번호, 없으면 새로 넣음"""
    def __init__(s,a,b): s.a,s.b=a,b; s.m={}; s.add=Counter()
    def el(s,x,k,i): return next(e for e in x.hdr.iter(HH+k) if e.get('id')==i)
    def fonts(s,x): return {f.get('lang'):f for f in x.hdr.iter(HH+'fontface')}
    def tr(s,k,i):
        """a의 서식을 b의 번호로 바꾼 복사본"""
        e=copy.deepcopy(s.el(s.a,k,i)); e.tail=None
        if k=='charPr':
            fr=e.find(HH+'fontRef'); FA,FB=s.fonts(s.a),s.fonts(s.b)
            for lg in list(fr.attrib):
                fa=next(f for f in FA[lg.upper()].findall(HH+'font') if f.get('id')==fr.get(lg)); m=[f for f in FB[lg.upper()].findall(HH+'font') if f.get('face')==fa.get('face')]
                if not m:
                    f=copy.deepcopy(fa); f.set('id',str(max(int(g.get('id')) for g in FB[lg.upper()].findall(HH+'font'))+1)); FB[lg.upper()].append(f); FB[lg.upper()].set('fontCnt',str(len(FB[lg.upper()].findall(HH+'font')))); m=[f]; s.add['font']+=1
                fr.set(lg,m[0].get('id'))
        for g in e.iter():
            if g.get('borderFillIDRef'): g.set('borderFillIDRef',s.id('borderFill',g.get('borderFillIDRef')))
            if g.get('tabPrIDRef'): g.set('tabPrIDRef',s.id('tabPr',g.get('tabPrIDRef')))
        return e
    def key(s,e): return re.sub(r'\s*xmlns:\w+="[^"]*"|>\s+<',lambda m:'><' if m[0][0]=='>' else '',re.sub(r'^(<[^>]*?) id="\d+"',r'\1',etree.tostring(e,encoding='unicode',with_tail=False)))
    def id(s,k,i):
        if (k,i) in s.m: return s.m[k,i]
        if k=='style':
            n=s.el(s.a,k,i).get('name'); m=[e.get('id') for e in s.b.hdr.iter(HH+k) if e.get('name')==n]; r=m[0] if m else '0'
        else:
            e=s.tr(k,i); t=s.key(e); par=next(s.b.hdr.iter(HH+TAG[k])); r=next((c.get('id') for c in par.findall(HH+k) if s.key(c)==t),None)
            if r is None: r=str(max(int(c.get('id')) for c in par.findall(HH+k))+1); e.set('id',r); par.append(e); par.set('itemCnt',str(len(par.findall(HH+k)))); s.add[k]+=1
        s.m[k,i]=r; return r
def dom(x):
    """단원의 기본 서식: 문제 첫 줄 문단·글자, 번호 글자, 해설 문단·글자"""
    C={k:Counter() for k in('p','c','n','sp','sc','sn')}
    for n,(b,_,_) in x.P.items():
        p=b[0]; C['p'][p.get('paraPrIDRef'),p.get('styleIDRef')]+=1
        for r in p.findall(H+'run'):
            if r.find('.//'+H+'endNote') is not None: C['n'][r.get('charPrIDRef')]+=1
            elif ''.join(t.text or '' for t in r.findall(H+'t')).strip(): C['c'][r.get('charPrIDRef')]+=len(''.join(t.text or '' for t in r.findall(H+'t')))
        for s in p.find('.//'+H+'endNote').find(H+'subList').findall(H+'p'):
            C['sp'][s.get('paraPrIDRef'),s.get('styleIDRef')]+=1
            for r in s.findall(H+'run'):
                if r.find('.//'+H+'autoNum') is not None: C['sn'][r.get('charPrIDRef')]+=1
                elif ''.join(t.text or '' for t in r.findall(H+'t')).strip(): C['sc'][r.get('charPrIDRef')]+=1
    return {k:v.most_common(1)[0][0] for k,v in C.items()}
DOM={u:dom(x) for u,x in X.items() if u<9}; IMP={}
def bring(k,u):
    a,n=q(k); A,B=X[a],X[u]; I=IMP.setdefault((a,u),Imp(A,B)); da,db=DOM[a],DOM[u]; o=[]
    for p0 in A.P[n][0]:
        p=copy.deepcopy(p0); p.tail=None; noseg(p)
        if p0 is A.P[n][0][0]: p.set('pageBreak','0'); p.set('columnBreak','0')
        for e in p.iter():
            sol=any(z.tag==H+'endNote' for z in e.iterancestors())
            if e.tag==H+'p':
                pp=(e.get('paraPrIDRef'),e.get('styleIDRef')); w=db['sp'] if sol and pp==da['sp'] else db['p'] if not sol and e is p and pp==da['p'] else (I.id('paraPr',pp[0]),I.id('style',pp[1])); e.set('paraPrIDRef',w[0]); e.set('styleIDRef',w[1])
            if e.tag==H+'run':
                c=e.get('charPrIDRef'); au=e.find(H+'ctrl/'+H+'autoNum') is not None; en=e.find(H+'ctrl/'+H+'endNote') is not None
                w=db['n'] if en and c==da['n'] else db['sn'] if au and c==da['sn'] else db['sc'] if sol and c==da['sc'] else db['c'] if not sol and c==da['c'] else I.id('charPr',c); e.set('charPrIDRef',w)
            elif e.get('charPrIDRef') and e.tag!=H+'run': e.set('charPrIDRef',I.id('charPr',e.get('charPrIDRef')))
            if e.get('borderFillIDRef'): e.set('borderFillIDRef',I.id('borderFill',e.get('borderFillIDRef')))
            if e.get('binaryItemIDRef'):
                hr=re.search(rf'id="{e.get("binaryItemIDRef")}" href="([^"]+)"',A.hp)[1]; e.set('binaryItemIDRef',addbin(B,A.F[hr],hr.rsplit('.',1)[1]))
            if e.tag!=H+'p' and (e.get('id') or '').isdigit() and e.get('id')!='0': e.set('id',ID(B))
            for t in('instid','instId'):
                if e.get(t): e.set(t,ID(B))
        for s in p.iter(H+'secPr'): raise SystemExit('secPr')
        o.append(p)
    return o
log=[]; BR={k:bring(k,TO[k]) for k in AFTER}
for u,plan in PLAN.items():
    x=X[u]; ORD=sorted(x.P); VP={n:x.vp(n) for n in ORD}
    # 넣기(글은 원래 단원에서 그대로)
    NEW=BR
    def last(n): b,l,t=x.P[n]; return (b+l)[-1]
    todo=[k for k in AFTER if TO[k]==u]
    for k in todo:
        m=AFTER[k]; b,l,t=x.P[m]; i=x.root.index(last(m))
        for j,p in enumerate(NEW[k]): x.root.insert(i+1+j,p)
        x.P[k]=(NEW[k],[],t); x.P[m]=(b,l,[]); H0[u,k]=H0[q(k)]; ORD.insert(ORD.index(m)+1,k)
    # 빼기
    for n in OUT[u]:
        b,l,t=x.P[n]; i=ORD.index(n)
        for p in b+l: x.root.remove(p)
        if t: m=ORD[i-1]; assert not x.P[m][2]; x.P[m]=(*x.P[m][:2],t)
        ORD.remove(n); del x.P[n]
    # 단 배치
    BT={}
    def blk(n):
        """빈 줄 본보기: 가까운 문제의 10pt·160% 빈 문단"""
        for m in sorted((m for m in ORD if x.P[m][1]),key=lambda m:abs(ORD.index(m)-ORD.index(n))):
            for p in x.P[m][1]:
                if x.L.p[p.get('paraPrIDRef')][:3]==(0,0,160) and abs(x.L.height(p,False)-BL)<30 and p.find(H+'run') is not None and not p.findall('.//'+H+'t/*'): t=copy.deepcopy(p); noseg(t); t.set('columnBreak','0'); t.set('pageBreak','0'); return t
    TPL={n:blk(n) for c in plan for n in c}
    def setb(n,k):
        b,l,t=x.P[n]; nb=[copy.deepcopy(TPL[n]) for _ in range(k)]
        for p in l: x.root.remove(p)
        i=x.root.index(b[-1])
        for j,p in enumerate(nb): x.root.insert(i+1+j,p)
        x.P[n]=(b,nb,t)
    for c in plan:
        i=ORD.index(c[0]); assert ORD[i:i+len(c)]==c,(u,c,ORD[i:i+len(c)]); pt=x.P[ORD[i-1]][2]; assert all(not x.P[n][2] for n in c[:-1]),(u,c)
        # 제목 띠가 앞에 있으면 그 아래에서 시작(원래 그 제목 바로 뒤 문제의 세로 자리)
        y0=0
        if pt and headp(pt[-1] if not blank(pt[-1]) else next(p for p in pt[::-1] if not blank(p))):
            old=[n for n in VP if VP[n] and n>(ORD[i-1] if isinstance(ORD[i-1],int) else 0)]; y0=VP[c[0]] if isinstance(c[0],int) and VP.get(c[0]) else {(7,61):4350}.get((u,c[0])); assert y0,(u,c)
        hs=[H0[u,n] for n in c]; free=COL-y0-sum(hs)-3*BL; k=[0]*len(c)
        if len(c)==2: g=max(41000-y0-hs[0] if not y0 else free//2,0); g=min(g,free-8*BL); k=[round(g/BL),int((free-g)/BL)]
        else: k=[int(free/len(c)/BL)]*len(c)
        assert min(k)>=8,(u,c,k)
        for n,m in zip(c,k): setb(n,m)
        pv=ORD[i-1]
        if pv not in {n for d in plan for n in d}:      # 앞 단(안 바뀐 단)의 빈 줄이 단 끝을 넘으면 새 단 나눔과 겹쳐 빈 단이 생김 → 끝의 두 줄을 비움
            b,l,t=x.P[pv]; keep=[]; vs=[int(p.find(H+'linesegarray')[0].get('vertpos')) if p.find(H+'linesegarray') is not None and len(p.find(H+'linesegarray')) else None for p in l]
            for j,(p,v) in enumerate(zip(l,vs)):
                over=(v is not None and (v>COL-2*BL or (j and vs[j-1] is not None and v<vs[j-1])))
                if over or (v is None and j>=len(l)-2): x.root.remove(p)
                else: keep.append(p)
            if len(keep)<len(l): log.append((u,'빈 줄 줄임',pv,len(l),len(keep)))
            x.P[pv]=(b,keep,t)
        F0=x.P[c[0]][0][0]
        if not pt: F0.set('columnBreak','1')
        else: assert pt[0].get('pageBreak')=='1' or pt[0].get('columnBreak')=='1' or not pt[0].set('columnBreak','1')
        for n in c[1:]: x.P[n][0][0].set('columnBreak','0'); x.P[n][0][0].set('pageBreak','0')
        nx=x.P[c[-1]][2] or (x.P[ORD[i+len(c)]][0] if i+len(c)<len(ORD) else [])
        if nx and not isbrk(nx[0]): nx[0].set('columnBreak','1')
        log.append((u,c,'시작',y0,'높이',hs,'빈 줄',k))
    x.ORD=ORD
# ---- 9-100: (1)은 4-6과 같아서 빼고 (2)만 한 문제로
x=X[9]; b,l,t=x.P[100]; p0=b[0]; p2=b[-1]; assert ''.join(p2.itertext()).startswith('(2) 이차방정식')
r0=next(r for r in p0.findall(H+'run') if r.find('.//'+H+'endNote') is None); T=[e for e in r0.iter(H+'t')]; assert T[-1].text=='라 할 때, 다음을 구하시오.'
T[-1].text='라 할 때, '; r2=p2.find(H+'run'); f=r2.find(H+'t'); f.text=f.text.replace('(2) ','',1)
for e in list(r2): r0.append(e)
noseg(p0)
for p in b[1:]: x.root.remove(p)
sl=p0.find('.//'+H+'endNote').find(H+'subList'); P=sl.findall(H+'p'); assert ''.join(P[3].itertext()).find('(2)')>=0
a=P[0].find(H+'run'); ts=a.findall(H+'t'); eq=a.findall(H+'equation'); assert [e.text for e in ts[:2]]==[' [정답] (1) ',' (2) ']; ts[0].text=' [정답] '; a.remove(ts[1]); a.remove(eq[0])
Dq=[e for e in P[1].iter(H+'equation') if e.find(H+'script').text in('D','D=a  ^{2} -4b>0')]; assert len(Dq)==2
for p in P[1:3]: sl.remove(p)
k=next(e for e in P[3].iter(H+'t') if e.text=='(2)'); kr=k.getparent(); sp=P[3].findall(H+'run')[1]; assert sp.find(H+'t').text==' '; kr.remove(k); P[3].remove(sp)
c=P[4].find(H+'run'); o=c.find(H+'t'); assert o.text=='① '; o.text='① 판별식을 '; k=list(c).index(o); n1=etree.Element(H+'t'); n1.text='라 하면 '; n2=etree.Element(H+'t'); n2.text='에서 '
for j,e in enumerate((Dq[0],n1,Dq[1],n2)): e.tail=None; c.insert(k+1+j,e)
for p in sl.findall(H+'p'): noseg(p)
h=x.L.height(p0,False); m=int((COL-33670-h)/BL)-3; tp=copy.deepcopy(next(p for p in l if x.L.p[p.get('paraPrIDRef')][:3]==(0,0,160))); noseg(tp)
for p in l: x.root.remove(p)
i=x.root.index(p0); nb=[copy.deepcopy(tp) for _ in range(m)]
for j,p in enumerate(nb): x.root.insert(i+1+j,p)
x.P[100]=([p0],nb,t); x.P[101][0][0].set('columnBreak','1'); log.append((9,100,'높이',h,'빈 줄',m))
MAP={}
for u,x in X.items():
    num=0
    for a in x.root.iter(H+'autoNum'):
        if a.get('numType')=='ENDNOTE': num+=1; a.set('num',str(num))
    O=x.ORD if hasattr(x,'ORD') else sorted(x.P); assert num==len(O),(u,num,len(O))
    for i,k in enumerate(O,1): MAP[f'{u}-{k}' if isinstance(k,int) else k]=f'{u}-{i}'
    if u not in(1,5,6,9): continue
    F=x.F; F['Contents/section0.xml']=etree.tostring(x.root,xml_declaration=True,encoding='UTF-8',standalone=True)
    if any(b==u for a,b in IMP): F['Contents/header.xml']=etree.tostring(x.hdr,xml_declaration=True,encoding='UTF-8',standalone=True)
    mt={'png':'image/png','jpg':'image/jpg','jpeg':'image/jpg','bmp':'image/bmp','gif':'image/gif'}
    F['Contents/content.hpf']=x.hp.replace('</opf:manifest>',''.join(f'<opf:item id="{i}" href="BinData/{i}.{e}" media-type="{mt[e.lower()]}" isEmbeded="1"/>' for i,_,e in x.bin)+'</opf:manifest>').encode()
    o=zipfile.ZipFile(S+f'f4/out/{u:02d}.hwpx','w')
    for i in x.INF: o.writestr(i,F[i.filename],compress_type=i.compress_type)
    for i,b,e in x.bin: o.writestr(f'BinData/{i}.{e}',b,compress_type=zipfile.ZIP_DEFLATED)
    o.close(); print(u,'문항',num,'새 그림 파일',len(x.bin))
json.dump(MAP,open(S+'f4/map.json','w'))
for l in log: print(*l)
print('서식 새로 넣은 수',{k:dict(v.add) for k,v in IMP.items()}); print(len(flog)); [print(*f) for f in flog]

