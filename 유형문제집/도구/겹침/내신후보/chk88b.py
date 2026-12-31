import sys,re,zipfile; sys.path.insert(0,'scr'); from lxml import etree
from data88 import D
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
OL={4:[n for n in range(1,104) if n not in(5,6,84,85,86)],7:[n for n in range(1,94) if n not in(4,35)]}
o=[x for x in range(1,99) if x not in(57,58,59,60,61,78,79,87)]; i=o.index(80); o[i:i]=[57,61]; OL[8]=o
S2={1:(33,37),2:(24,35),3:(48,59),4:(37,48),5:(36,46),6:(39,52),7:(35,46),8:(34,44),9:(46,60),10:(30,33)}
import difflib
for u in range(1,11):
    z0,r0,A=load(f'../skc/out/{u:02d}.hwpx'); z,r,B=load(f'out89/{u:02d}.hwpx'); ol=OL.get(u,[n for n in A if n]); ol=ol+[86] if u==2 else ol; A.setdefault(86,[]) if u==2 else 0;  assert sorted(x for x in B if x)==list(range(1,len(ol)+1)),u
    sw={int(k.split('-')[1]) for k in D if k!='2-NEW' and k.startswith(f'{u}-') and not S2[u][0]<=int(k.split('-')[1])<=S2[u][1]}; df=[]
    for new,old in enumerate(ol,1):
        same=sig(A[old])==sig(B[new])
        if S2[u][0]<=old<=S2[u][1]:   # STEP 2: 출처 줄과 배점만 다름
            f=lambda P:re.sub(r'\s|\|','',re.sub(r'\[\|?\d?\|?점\]','',re.sub(r'(20\d\d(년|학년도)[^|$]*?\d+번,?|\s*\[\d?점\]|\[\|4\|점\])','',''.join((x.text or '')+''.join(c.tail or '' for c in x) if x.tag==H+'t' else (x.text or '')+'|' if x.tag==H+'script' else x.find('.//{*}img').get('binaryItemIDRef') if x.tag==H+'pic' else '' for q in P for x in q.iter() if x.tag in(H+'t',H+'script',H+'pic')))))
            a,b=f(A[old]),f(B[new])
            if a!=b: print('  STEP2',u,old,[(a[i:j],b[k:l]) for t,i,j,k,l in difflib.SequenceMatcher(None,a,b,False).get_opcodes() if t!='equal'][:5])
            continue
        if old in sw or (u,old)==(2,86): assert not same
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
