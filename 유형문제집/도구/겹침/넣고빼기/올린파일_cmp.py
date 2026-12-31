import sys; sys.argv=['x','f9']; sys.path[:0]=['/tmp/claude-0/s/143653487657/scratchpad/f8/scr']
from tit import *
import hashlib,difflib
def sig(x,ps):
    o=[]
    for p in ps:
        for e in p.iter():
            if e.tag==H+'t': o.append((e.text or '')+''.join((c.tail or '') for c in e))
            elif e.tag==H+'script': o.append('$'+re.sub(r'\s+',' ',(e.text or '')).strip()+'$')
            elif e.tag==H+'pic':
                r=e.find('.//{*}img').get('binaryItemIDRef'); m=re.search(rf'id="{r}" href="([^"]+)"',x.hp); z=e.find(H+'sz'); o.append('〔그림'+(hashlib.md5(x.F[m[1]]).hexdigest()[:6] if m and m[1] in x.F else '?')+(z.get('width')+'x'+z.get('height') if z is not None else '')+'〕')
            elif e.tag in(H+'tbl',H+'container',H+'rect'): o.append('〔'+e.tag.split('}')[1]+'〕')
    return [t for t in o if t]
for u in (1,2):
    A=U(u,P(u)); B=U(u,S+f'f11/in/{u:02d}.hwpx'); print('##',u,'우리',len(A.P),'올린',len(B.P),sorted(B.P)==list(range(1,len(B.P)+1)),B.root.find('.//'+H+'colPr').attrib.get('colCnt'))
    ja={n:''.join(t for t in sig(A,A.P[n][0]) if t[0]!='〔') for n in A.P}; jb={n:''.join(t for t in sig(B,B.P[n][0]) if t[0]!='〔') for n in B.P}
    N=lambda s:re.sub(r'\s','',s)
    sm=difflib.SequenceMatcher(None,[N(ja[n]) for n in sorted(ja)],[N(jb[n]) for n in sorted(jb)],autojunk=False)
    for tg,a,b,c,d in sm.get_opcodes():
        if tg!='equal': print(' ',tg,'우리',list(range(a+1,b+1)),'올린',list(range(c+1,d+1)))
    # 같은 번호끼리 자세히
    if len(ja)==len(jb):
        for n in sorted(ja):
            x,y=sig(A,A.P[n][0]),sig(B,B.P[n][0])
            if x!=y:
                D=[(' '.join(x[a:b])[:160],'→',' '.join(y[c:d])[:160]) for t,a,b,c,d in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes() if t!='equal']; print('  ',n,D[:5],len(D))
    TA=[sig(A,[p]) for n in [0]+sorted(A.P) for p in (A.pre if n==0 else A.P[n][2]) if not blank(p)]; TB=[sig(B,[p]) for n in [0]+sorted(B.P) for p in (B.pre if n==0 else B.P[n][2]) if not blank(p)]
    print('  제목·개념',TA==TB,len(TA),len(TB))
    for a,b in zip(TA,TB):
        if a!=b: print('    ',[(' '.join(a[i:j])[:120],'→',' '.join(b[k:l])[:120]) for t,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if t!='equal'][:4])
    bl=[(n,len(A.P[n][1]),len(B.P[n][1])) for n in A.P if n in B.P and len(A.P[n][1])!=len(B.P[n][1])]; print('  빈 줄 바뀐 문제',len(bl),bl[:60])
