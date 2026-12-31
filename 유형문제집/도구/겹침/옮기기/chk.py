import sys; sys.path.insert(0,'/tmp/claude-0/s/143653487657/scratchpad/f3/scr')
from core import *
from collections import Counter
from sim88k import sim
MAP=json.load(open(S+'f3/map.json')); N={u:U(u,None if u==2 else S+f'f3/out/{u:02d}.hwpx') for u in BS}; O={u:U(u) for u in BS}
NF={(3,2),(3,109),(5,74),(5,81),(5,101),(5,103),(5,105),(6,33),(6,105),(6,107),(7,37),(10,35)}|{(9,n) for n in(4,5,8,9,10,16,23,38,40,41,69,71,77,96,112,113,114,120,121)}
def sig(x,P,pic=True):
    o=[]
    for p in P:
        for e in p.iter():
            if e.tag==H+'t': o.append((e.text or '')+''.join('<'+c.tag.split('}')[1]+'>'+(c.tail or '') for c in e))
            elif e.tag==H+'script': o.append('$'+(e.text or ''))
            elif e.tag==H+'pic':
                r=e.find('.//{*}img').get('binaryItemIDRef'); hr=re.search(rf'id="{r}" href="([^"]+)"',x.hp)[1]; import hashlib; h=e.find(H+'sz'); h={} if h is None else h.attrib; isfig=e.find(H+'pos') is not None and int(h.get('height'))>=3300 and not any(a.tag==H+'endNote' for a in e.iterancestors())
                o.append('그림' if isfig and not pic else 'P'+hashlib.md5(x.F[hr]).hexdigest()+str(h.get('width'))+str(h.get('height')))
            elif e.tag in(H+'tbl',H+'rect',H+'container',H+'line',H+'equation') : o.append(e.tag.split('}')[1]+(e.get('baseUnit') or ''))
    return [t for t in o if t]
R=lambda u,n:MAP[f'{u}-{n}'].split('-')
bad=0; same=0; mv=0
for u in O:
    for n in O[u].P:
        k=f'{u}-{n}'; v=MAP.get(k); v=v or MAP[k]; a,b=map(int,v.split('-')); A=sig(O[u],O[u].P[n][0],(u,n) not in NF); B=sig(N[a],N[a].P[b][0],(u,n) not in NF)
        if A!=B: bad+=1; print('다름',k,v,[(x,y) for x,y in zip(A,B) if x!=y][:3],len(A),len(B))
        else: same+=1; mv+=a!=u
print('문제+해설 같음',same,'다름',bad,'옮긴 것',mv)
for u in O:
    T=lambda x:[sig(x,[p]) for n in [0]+sorted(x.P) for p in (x.pre if n==0 else x.P[n][2]) if not blank(p)]
    print(u,'제목·개념·꼬리',T(O[u])==T(N[u]),len(T(N[u])),'번호',sorted(N[u].P)==list(range(1,len(N[u].P)+1)),end=' ')
    z=zipfile.ZipFile(BS[u] if u==2 else S+f'f3/out/{u:02d}.hwpx'); assert z.testzip() is None and len(z.namelist())==len(set(z.namelist())); x=N[u]; nm=set(z.namelist())
    ids=Counter((e.tag,e.get('id')) for e in x.root.iter() if e.tag in(H+'equation',H+'tbl',H+'pic',H+'rect',H+'container')); od=Counter((e.tag,e.get('id')) for e in O[u].root.iter() if e.tag in(H+'equation',H+'tbl',H+'pic',H+'rect',H+'container'))
    dup=[i for i,c in ids.items() if c>1 and i[1]!='0' and c>od.get(i,0)]
    ref={e.get('binaryItemIDRef') for e in x.root.iter() if e.get('binaryItemIDRef')}; miss=[r for r in ref if not (m:=re.search(rf'id="{r}" href="([^"]+)"',x.hp)) or m[1] not in nm]
    have={k:{e.get('id') for e in x.hdr.iter(HH+k)} for k in('charPr','paraPr','borderFill','style','tabPr')}; nr=Counter()
    for e in list(x.root.iter())+list(x.hdr.iter()):
        for k in have:
            v=e.get(k+'IDRef')
            if v is not None and v not in have[k]: nr[k,v]+=1
    fc={f.get('lang').lower():{g.get('id') for g in f.findall(HH+'font')} for f in x.hdr.iter(HH+'fontface')}
    nf=[1 for c in x.hdr.iter(HH+'charPr') for l,v in c.find(HH+'fontRef').attrib.items() if v not in fc[l]]
    print('id 겹침',dup[:3],'그림 빠짐',miss,'서식 빠짐',dict(nr),nf[:1])
    a,_,c0=sim(BS[u]); b,s,c1=sim(BS[u] if u==2 else S+f'f3/out/{u:02d}.hwpx')
    print('    단',c0,'→',c1,'갈라진 문제',s,'원래',sim(BS[u])[1])
