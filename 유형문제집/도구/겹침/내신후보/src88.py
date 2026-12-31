# STEP 2 출처를 약속한 꼴로: 번호 오른쪽 끝에 '2021년 6월 고1 18번 [4점]' 한 줄, 문제 끝 배점은 지움.  out88/NN(10단원은 skc/out) -> out89/NN
import sys,re,os,copy,zipfile,json
sys.path[:0]=['scr']
from lxml import etree
from lay import Lay,H,HH
R2={1:(33,37),2:(24,35),3:(48,59),4:(37,48),5:(36,46),6:(39,52),7:(36,46),8:(34,44),9:(46,60),10:(30,33)}
FIX={(2,30):'2021년 6월 고1 18번',(2,32):'2022년 9월 고1 20번',(2,35):'2024년 10월 고1 28번',(3,48):'2019년 11월 고1 17번',(5,44):'2021년 6월 고1 17번',
     (6,51):'2016년 3월 고2(가) 30번',(7,40):'2018년 3월 고2(가) 21번',(7,43):'2018년 3월 고2(나) 20번',
     (9,52):'2009학년도 수능 (가) 이산수학 29번',(9,54):'2007년 6월 고3(나) 25번',(9,55):'2010년 6월 고3(나) 17번'}
PT={(5,43):4,(6,52):4,(7,41):4}      # 원래 배점이 빠진 문항(시험지의 20·30번)
def norm(s):
    s=re.sub(r'\s+',' ',s).strip(' ,'); s=re.sub(r'^(\d+년) (고\d) (\d+월)',r'\1 \3 \2',s); return s.replace('경찰대 ','경찰대학 ')
OK=r'20\d\d년 \d{1,2}월 고[123](\([가나AB]\))?( 확률과 통계)? \d+번|20\d\d학년도 경찰대학 \d+번|20\d\d학년도 수능 \(가\) 이산수학 \d+번'
inen=lambda x:any(a.tag==H+'endNote' for a in x.iterancestors())
KEEP='keep' in sys.argv; sys.argv=[a for a in sys.argv if a!='keep']; OUT='out89k' if KEEP else 'out89'   # keep: 줄 정보를 남긴 판(단 배치 확인용)
def noseg(p):
    if KEEP: return
    for g in p.findall(H+'linesegarray'): p.remove(g)
def lostline(p,st,segs):
    # 원래 줄 정보: 마지막 줄이 배점만으로 된 줄인가(글자 1, 개체·탭 8칸)
    if len(segs)<2: return False
    pos=0; tc=0
    for r in p.findall(H+'run'):
        for x in r:
            if x.tag==H+'t':
                for k in [None]+list(x):
                    if k is not None: pos+=1 if k.tag==H+'lineBreak' else 8 if k.tag==H+'tab' else 1
                    for c in (x.text if k is None else k.tail) or '':
                        if tc>=st and c not in ' \n': return segs[-1]>=pos
                        tc+=1; pos+=1
            else: pos+=8
    return False
rep=[]
for u in map(int,sys.argv[1:] or range(1,11)):
    src=f'out88/{u:02d}.hwpx' if u<10 else '../skc/out/10.hwpx'
    z=zipfile.ZipFile(src); INF=z.infolist(); F={i.filename:z.read(i.filename) for i in INF}; root=etree.fromstring(F['Contents/section0.xml']); hdr=etree.fromstring(F['Contents/header.xml']); L=Lay(hdr)
    # 번호 -> 문단
    P=root.findall(H+'p'); G={}; cur=0
    for p in P:
        e=p.find('.//'+H+'endNote')
        if e is not None: cur=int(e.find('.//'+H+'autoNum').get('num'))
        G.setdefault(cur,[]).append(p)
    d={4:-2,7:-2}.get(u,0); a,b=R2[u]; NOW={n+d:n for n in range(a,b+1)}   # 지금 번호: 옛 번호(FIX용)
    # 글자 모양 하나 더하기: 9pt 파랑(우리 교재 출처 모양)
    lab0=next(r for m in NOW for r in G[m][0].findall(H+'run') if re.search(r'\d번',''.join(r.itertext())) and r.find(H+'ctrl') is None)
    cs=next(hdr.iter(HH+'charProperties')); base=next(c for c in cs if c.get('id')==lab0.get('charPrIDRef')); nc=copy.deepcopy(base); CID=str(max(int(c.get('id')) for c in cs)+1)
    nc.set('id',CID); nc.set('height','900'); nc.set('textColor','#315F97')
    for t in('ratio','spacing','relSz','offset'):
        for k in nc.find(HH+t).attrib: nc.find(HH+t).set(k,'0' if t in('spacing','offset') else '100')
    for t in nc.findall(HH+'bold'): nc.remove(t)
    cs.append(nc); cs.set('itemCnt',str(len(cs))); L=Lay(hdr)
    pat=next(G[m][0] for m in NOW if G[m][0].find('.//'+H+'tab') is not None)
    for m,n in NOW.items():
        P0=G[m][0]; ctrun=next(r for r in P0.findall(H+'run') if r.find('.//'+H+'endNote') is not None)
        if (u,n)==(5,44):   # 번호가 본문 첫 줄 끝에, 출처는 번호 없이 윗줄에 떨어져 있던 문항
            pv=P0.getprevious(); assert ''.join(pv.itertext()).strip()=='2021년 6월 고1 17번'; old='(번호 없는 줄) 2021년 6월 고1 17번'
            ct=next(c for c in ctrun if c.tag==H+'ctrl' and c.find(H+'endNote') is not None); q=pv; keep=copy.deepcopy(ct); ctrun.remove(ct); noseg(P0)
            if len(ctrun)==0: P0.remove(ctrun)
            for r in q.findall(H+'run'): q.remove(r)
            nr=etree.SubElement(q,H+'run'); nr.set('charPrIDRef',next(r for r in pat.findall(H+'run') if r.find('.//'+H+'endNote') is not None).get('charPrIDRef')); nr.append(keep); keep.tail=None
            q.set('paraPrIDRef',pat.get('paraPrIDRef')); q.set('styleIDRef',pat.get('styleIDRef')); G[m]=[q]+G[m]; G[m-1].remove(q); P0=q; body0=1; oldw=None
        else:
            s=''.join((x.text or '')+''.join(c.tail or '' for c in x) for x in P0.iter(H+'t') if not inen(x)); assert re.search(r'20\d\d.*번',s) and not [x for x in P0.iter(H+'equation') if not inen(x)],(u,n,s)
            old=s.strip()
        # 배점
        pt=PT.get((u,n)); before={}; val=None; B=G[m][1:]
        for p in B:
            T=[(x,k) for x in p.iter(H+'t') if not inen(x) for k in([None]+list(x))]
            get=lambda c:(c[0].text if c[1] is None else c[1].tail) or ''
            full=''.join(get(c) for c in T); mm=re.search(r'\s*\[\s*(\d?)\s*점\s*\]\s*',full)
            if not mm: continue
            assert val is None,(u,n,'배점 둘'); p0c=copy.deepcopy(p)
            if mm[1]: val=mm[1]
            else:
                eqs=[e for e in p.iter(H+'equation') if e.find(H+'script').text.strip() in('3','4') and (e.getprevious() is not None and (e.getprevious().text or '').rstrip().endswith('['))]; assert len(eqs)==1,(u,n); val=eqs[0].find(H+'script').text.strip(); eqs[0].getparent().remove(eqs[0])
            i=0
            for x,k in T:
                t=(x.text if k is None else k.tail) or ''; t2=''.join(c for j,c in enumerate(t,i) if not mm.start()<=j<mm.end()); i+=len(t)
                if k is None: x.text=t2
                else: k.tail=t2
            segs=[int(g.get('textpos')) for g in p.iter(H+'lineseg') if not inen(g) and not any(a.tag in(H+'drawText',H+'tbl') for a in g.iterancestors())]; lost=lostline(p0c,mm.start(),segs)
            noseg(p); rest=[x for x in p.iter() if x.tag in(H+'equation',H+'pic',H+'tbl',H+'rect',H+'container') and not inen(x)]; tx=''.join(get(c) for c in T).strip()
            bl=next((x for x in reversed(G[m]) if not ''.join(x.itertext()).strip() and x.find('.//'+H+'ctrl') is None and x.find('.//'+H+'container') is None),None)
            if not rest and not tx: 
                if bl is not None: nb=copy.deepcopy(bl); bl.addprevious(nb); root.remove(p); act='빈 줄로'
                else: act='줄 남김'
            else:
                act=''
                # 끝에 남은 줄바꿈 지우기
                last=[x for x in p.iter(H+'t') if not inen(x)]
                k=[c for x in last[-1:] for c in x if c.tag==H+'lineBreak' and not (c.tail or '').strip() and c is x[-1]]
                for c in k: c.getparent().remove(c); act='줄바꿈'
                if lost and bl is not None: nb=copy.deepcopy(bl); bl.addprevious(nb); act+=' 한 줄 줄어 빈 줄 하나'
        if val is None: val=str(pt); act='배점 채움'; assert pt
        new=FIX.get((u,n)) or norm(old); assert re.fullmatch(OK,new),(u,n,new)
        new+=f' [{val}점]'
        # 출처 줄: 번호 run + (탭+출처) run
        num=next(r for r in P0.findall(H+'run') if r.find('.//'+H+'endNote') is not None)
        for r in P0.findall(H+'run'):
            if r is not num: P0.remove(r)
        for x in num.findall(H+'t'): num.remove(x)
        noseg(P0); r=etree.SubElement(P0,H+'run'); r.set('charPrIDRef',CID); t=etree.SubElement(r,H+'t'); w=sum(L.cw(c,CID) for c in new); tb=etree.SubElement(t,H+'tab'); tb.set('width',str(int(29620-1500-w))); tb.set('leader','0'); tb.set('type','2'); tb.tail=new
        rep.append((u,m,n,old,new,act))
    ts=[q.get('paraPrIDRef') for m in NOW for q in G[m][:1]]
    # 오른쪽 탭이 있는 문단 모양인지
    tabs={t.get('id'):[(i.get('pos'),i.get('type')) for i in t.iter(HH+'tabItem')] for t in hdr.iter(HH+'tabPr')}; pt_={p.get('id'):p.get('tabPrIDRef') for p in hdr.iter(HH+'paraPr')}
    print(u,{(x,str(tabs[pt_[x]])) for x in ts})
    F['Contents/section0.xml']=etree.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True); F['Contents/header.xml']=etree.tostring(hdr,xml_declaration=True,encoding='UTF-8',standalone=True)
    os.makedirs(OUT,exist_ok=True); o=zipfile.ZipFile(f'{OUT}/{u:02d}.hwpx','w')
    for i in INF: o.writestr(i,F[i.filename],compress_type=i.compress_type)
    o.close()
    if KEEP: continue
KEEP or json.dump(rep,open('src88.json','w'),ensure_ascii=False)
for x in rep: print(*x,sep=' | ')
print(len(rep))
