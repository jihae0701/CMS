import sys,re,zipfile; sys.path.insert(0,'scr'); from lxml import etree
from data83 import D
from collections import Counter
H='{http://www.hancom.co.kr/hwpml/2011/paragraph}'
def load(p):
    z=zipfile.ZipFile(p); assert z.testzip() is None; r=etree.fromstring(z.read('Contents/section0.xml')); G={};n=0
    for q in r.findall(H+'p'):
        e=q.find('.//'+H+'endNote')
        if e is not None: n=int(e.find('.//'+H+'autoNum').get('num')); assert n not in G,n
        G.setdefault(n,[]).append(q)
    return z,r,G
def sig(P,noheads=True):
    o=[]
    for q in P:
        for x in q.iter():
            if x.tag in(H+'t',H+'script') and (x.text or '').strip(): o.append(x.text)
            if x.tag==H+'pic': o.append(x.find('.//{*}img').get('binaryItemIDRef'))
    return '|'.join(o)
OL={4:[n for n in range(1,104) if n not in(5,6,84,85,86)],7:[n for n in range(1,94) if n!=4]}
o=[x for x in range(1,99) if x not in(57,58,59,60,61,78,79,87)]; i=o.index(80); o[i:i]=[57,61]; OL[8]=o
for u in range(1,10):
    z0,r0,A=load(f'../skc/out/{u:02d}.hwpx'); z,r,B=load(f'out83/{u:02d}.hwpx'); ol=OL.get(u,[n for n in A if n]); assert sorted(x for x in B if x)==list(range(1,len(ol)+1)),u
    sw={int(k.split('-')[1]) for k in D if k.startswith(f'{u}-')}; df=[]
    for new,old in enumerate(ol,1):
        same=sig(A[old])==sig(B[new])
        if old in sw: assert not same
        elif not same: df.append((old,new,sig(A[old])[-60:],sig(B[new])[-60:]))
    assert sig(A[0])==sig(B[0])
    ids=Counter(x.get('id') for x in r.iter(H+'equation')); hp=z.read('Contents/content.hpf').decode(); nm=set(z.namelist())
    refs={x.get('binaryItemIDRef') for x in r.iter() if x.get('binaryItemIDRef')}
    miss=[x for x in refs if not (m:=re.search(rf'id="{x}" href="([^"]+)"',hp)) or m[1] not in nm]
    bad=[x.text for x in r.iter(H+'script') if re.search(r'<-|\d!=\d|족보',x.text or '')]
    print(u,len(ol),'안 바꾼 문항 달라짐',df,'겹친 식 id',[i for i,c in ids.items() if c>1 and i!='0'][:3],'그림 빠짐',miss,'나쁜 식',bad[:3])
    if u in(4,8):
        for n,P in B.items():
            for q in P:
                t=''.join(q.itertext())
                if '유형' in t and q.find('.//'+H+'container') is not None and q.find('.//'+H+'endNote') is None: print('   제목',n,re.sub(r'묶음 개체입니다.|사각형입니다.|\s+',' ',t)[:60])
