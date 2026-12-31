# 두 문제만 있던 STEP 3 유형 7개에 추천 1을 한 문제씩 넣기: python3 ins2.py → f6/out/{01,04,06,10}.hwpx, f6/map.json(옛 번호→새 번호)
import sys; sys.path[:0]=['/tmp/claude-0/s/143653487657/scratchpad/f3/scr','/home/user/CMS/유형문제집/도구/겹침/내신후보']
from core import *
from eqmeasure import measure
import l2h
D=json.load(open(S+'f6/T.json'))   # cand2.py의 추천 표(첫째 것만 씀)
BASE={1:'f4',4:'f3',6:'f5',10:'f3'}
#  단원: [(뒤에 넣을 번호, D 차례, 빈 줄(없으면 고르게), 본문 글자를 본뜰 문제)]
PLAN={1:[(39,0,None),(44,1,None)],4:[(57,2,None)],6:[(68,3,None)],10:[(35,4,None),(37,5,None),(58,6,'단')]}
FIRST={39:38,44:43,57:56,68:67,35:34,37:36,58:57}
def pm(m):
    R=[[l2h.conv(c) for c in r.split('&')] for r in m.split('\\\\')]
    return 'pmatrix{ '+' # '.join(' &~~ '.join(r) for r in R)+' }'
def conv(t):
    t=t.replace('$b(3a^2-b^2)=0$ $\\quad\\therefore\\ b^2=3a^2\\ (\\because b\\ne0)$','$b(3a^2-b^2)=0$   이때 $b\\ne0$이므로 $b^2=3a^2$').replace('\\dfrac','\\frac').replace('$\\quad\\therefore\\ ','  $\\therefore ').replace('\\therefore\\ ','\\therefore ').replace('\\ (\\because','~(\\because').replace('$\\ ','$').replace('⋯⋯','……')
    o=[]
    for i,x in enumerate(t.split('$')):
        if i%2:
            q=re.split(r'\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}',x)
            x=' '.join(pm(z) if j%2 else l2h.conv(z.replace('\\ ','~')) if z.strip(' ') not in('','=') else z.strip() for j,z in enumerate(q)).strip()
            x=re.sub(r' +',' ',x)
        o.append(x)
    return '$'.join(o)
def prep(c):
    q=[]
    for i,z in enumerate(c[2].split('@@')):
        if i%2: q.append(('T',[[a[0],a[1],[[conv(v) for v in r] for r in a[2]]] for a in json.loads(z)]))
        elif z.strip(): q.append(('P',conv(z)))
    return dict(q=q,a=conv('$'+c[3]+'$'),s=[conv(t) for t in c[4]])
NEW={n:prep(D[i][3][0]) for L in PLAN.values() for n,i,_ in L}
def eqs(d):
    for k,v in d['q']:
        for t in ([v] if k=='P' else [c for a in v for r in a[2] for c in r]): yield from t.split('$')[1::2]
    for t in [d['a'],*d['s']]: yield from t.split('$')[1::2]
al=sorted({e for d in NEW.values() for e in eqs(d)}); res,_=measure(al); EQ={}
print('못 잰 식',[a for a,r in zip(al,res) if r[3] or r[0]<3])
for sc,r in zip(al,res):
    w,h,asc=r[:3]; EQ[sc]=(int(68.8*w+61),int(max(1125,57.14*h+303)) if h>20.5 else 1313 if '^' in sc else 1125,int(max(50,min(90,111.7*(asc/h)-2.6))) if h else 85)
if __name__=='__main__' and 'show' in sys.argv:
    for n,d in NEW.items():
        print('##',n); [print('  ',v) for _,v in d['q']]; print('  답',d['a']); [print('    ',t) for t in d['s']]
    for sc in EQ:
        if 'pmatrix' in sc: print(EQ[sc],sc)
    sys.exit()
def noseg(p):
    for g in list(p.iter(H+'linesegarray')): g.getparent().remove(g)
def txt(p): return ''.join(t.text or '' for t in p.iter(H+'t'))
MAP={}
for u,todo in PLAN.items():
    x=U(u,S+f'{BASE[u]}/out/{u:02d}.hwpx'); L=x.L
    nid=[max(int(e.get('id')) for e in x.root.iter() if (e.get('id') or '').isdigit() and int(e.get('id'))<2147483000)+500]
    def ID(): nid[0]+=1; return str(nid[0])
    TBL=copy.deepcopy(next(e for e in x.P[58][0][1].iter(H+'tbl'))) if u==10 else None
    for M,_,BLK in todo:
        d=NEW[M]; b0,l0,t0=x.P[M]; hd=b0[0]; en=hd.find('.//'+H+'endNote'); sl=en.find(H+'subList')
        if M==58: hd=x.P[37][0][0]; en=hd.find('.//'+H+'endNote'); sl=en.find(H+'subList')
        ET=next(e for e in x.P[M][0][0].iter(H+'equation') if e.get('baseUnit')=='1100' and not any(a.tag==H+'endNote' for a in e.iterancestors()))
        ES=next(e for e in sl.iter(H+'equation') if e.get('baseUnit')=='1100')
        CT=next(r.get('charPrIDRef') for r in hd.findall(H+'run') if r.find('.//'+H+'endNote') is None and txt(r).strip())
        from collections import Counter
        SL=[p for p in sl.findall(H+'p')[1:] if L.p[p.get('paraPrIDRef')]==(0,0,160,0,0,0)]; sp=SL[0]; SC=sp.find(H+'run').get('charPrIDRef')
        assert L.c[CT][0]==L.c[SC][0]==1000,(M,L.c[CT],L.c[SC])
        def eq(sc,t):
            e=copy.deepcopy(t); e.tail=None; e.set('id',ID()); w,h,b=EQ[sc]; e.set('baseLine',str(b)); z=e.find(H+'sz'); z.set('width',str(w)); z.set('height',str(h)); e.find(H+'script').text=sc; return e
        def fill(r,s,t):
            for k,g in enumerate(s.split('$')):
                if k%2: r.append(eq(g,t))
                elif g: etree.SubElement(r,H+'t').text=g
        def para(ref,s=None):
            q=etree.Element(H+'p')
            for k in('id','paraPrIDRef','styleIDRef','pageBreak','columnBreak','merged'): q.set(k,ref.get(k,'0'))
            q.set('id','0'); q.set('pageBreak','0'); q.set('columnBreak','0'); r=etree.SubElement(q,H+'run'); r.set('charPrIDRef',CT)
            if s is not None: fill(r,s,ET)
            return q,r
        def table(cap,unit,rows,ws):
            t=copy.deepcopy(TBL); t.set('id',ID()); t.tail=None; noseg(t); trs=t.findall(H+'tr'); cell=copy.deepcopy(trs[1].findall(H+'tc')[0])
            for r in trs: t.remove(r)
            for i,r in enumerate(rows):
                tr=etree.SubElement(t,H+'tr')
                for j,c in enumerate(r):
                    tc=copy.deepcopy(cell); tr.append(tc); ad=tc.find(H+'cellAddr'); ad.set('colAddr',str(j)); ad.set('rowAddr',str(i)); tc.find(H+'cellSz').set('width',str(ws[j]))
                    ps=tc.find(H+'subList').findall(H+'p'); assert len(ps)==1; rr=ps[0].findall(H+'run'); [ps[0].remove(z) for z in rr[1:]]
                    for z in list(rr[0]): rr[0].remove(z)
                    fill(rr[0],c,ET)
            t.set('rowCnt',str(len(rows))); t.set('colCnt',str(len(ws))); z=t.find(H+'sz'); z.set('width',str(sum(ws))); z.set('height',str(1565*len(rows))); c=t.find(H+'caption')
            if cap:
                c.set('lastWidth',str(sum(ws))); tt=[k for k in c.iter(H+'t')]; tt[0].text=cap+' '+unit; [k.getparent().remove(k) for k in tt[1:]]
            else: t.remove(c)
            return t
        # 첫 문단(번호 + 미주)
        p=copy.deepcopy(hd); p.tail=None; noseg(p); p.set('pageBreak','0'); p.set('columnBreak','0'); n=p.find('.//'+H+'endNote'); n.set('instId',ID())
        er=next(r for r in p.findall(H+'run') if r.find('.//'+H+'endNote') is not None)
        for r in p.findall(H+'run'):
            if r is not er: p.remove(r)
        for c in list(er):
            if c.tag!=H+'ctrl': er.remove(c)
        assert len(er)==1; r=etree.SubElement(p,H+'run'); r.set('charPrIDRef',CT); fill(r,d['q'][0][1],ET)
        z=n.find(H+'subList'); Q=z.findall(H+'p'); a=Q[0]; kr=next(r for r in a.findall(H+'run') if r.find('.//'+H+'autoNum') is not None)
        for q in Q[1:]: z.remove(q)
        for r in a.findall(H+'run'):
            if r is not kr: a.remove(r)
        for c in list(kr):
            if c.tag!=H+'ctrl': kr.remove(c)
        kr.set('charPrIDRef',SC); a.set('paraPrIDRef',sp.get('paraPrIDRef')); a.set('styleIDRef',sp.get('styleIDRef')); fill(kr,' [정답] '+d['a'],ES)
        for t in d['s']:
            q=etree.SubElement(z,H+'p')
            for k in('id','paraPrIDRef','styleIDRef','pageBreak','columnBreak','merged'): q.set(k,sp.get(k,'0'))
            r=etree.SubElement(q,H+'run'); r.set('charPrIDRef',SC); fill(r,t,ES)
        body=[p]; hh=L.height(p,False)
        for k,v in d['q'][1:]:
            if k=='P': q,_=para(hd,v)
            else:
                q,r=para(x.P[58][0][1]); W=[[3500,4700],[4700,12600]] if not v[0][0] else [[4600,3600,3600]]*2
                for i,(cap,un,rows) in enumerate(v):
                    if i: etree.SubElement(r,H+'t').text='  '
                    r.append(table(cap,un,rows,W[i]))
                etree.SubElement(r,H+'t')
                if v[0][0]: hh+=2416
            body.append(q); hh+=L.height(q,False)
        F0=FIRST[M]; y0=x.vp(F0); hs=[x.h(F0),x.h(M),hh]; free=COL-y0-sum(hs)
        if BLK=='단':   # 자리가 모자라 새 단에 놓음(앞 두 문제는 그대로)
            p.set('columnBreak','1'); BLK=[len(x.P[F0][1]),len(l0)-2,20]; free+=COL-y0; assert hh+20*BL<COL
        elif BLK is None: k=int(free/3/BL); BLK=[k,k,max(3,k-3)]
        lead=free-sum(BLK)*BL; assert lead>=BL,(M,lead)
        # 빈 줄 고치기
        src=copy.deepcopy(next(q for q in l0 if L.p[q.get('paraPrIDRef')][:3]==(0,0,160) and abs(L.height(q,False)-BL)<30)); noseg(src)
        def blanks(after,k):
            i=x.root.index(after)+1
            for _ in range(k): x.root.insert(i,copy.deepcopy(src)); i+=1
        for q in x.P[F0][1]+l0: x.root.remove(q)
        blanks(x.P[F0][0][-1],BLK[0]); e=x.P[M][0][-1]; i=x.root.index(e)+1
        for q in body: x.root.insert(i,q); i+=1
        blanks(body[-1],BLK[2]); blanks(e,BLK[1])
        t=t0[0]; was=isbrk(t)
        if not was: t.set('columnBreak','1')
        print(u,M,'시작',y0,'높이',hs,'빈 줄',BLK,'남는 높이',lead,'다음 제목',txt(t)[:14],'원래 나눔' if was else '단 나눔 넣음')
    num=0
    for a in x.root.iter(H+'autoNum'):
        if a.get('numType')=='ENDNOTE': num+=1; a.set('num',str(num))
    x.F['Contents/section0.xml']=etree.tostring(x.root,xml_declaration=True,encoding='UTF-8',standalone=True)
    o=zipfile.ZipFile(S+f'f6/out/{u:02d}.hwpx','w')
    for i in x.INF: o.writestr(i,x.F[i.filename],compress_type=i.compress_type)
    o.close(); MAP.update({f'{u}-{n}':f'{u}-{n+sum(n>m for m,_,_ in todo)}' for n in x.P}); print(u,'문항',num)
json.dump(MAP,open(S+'f6/map.json','w'))
