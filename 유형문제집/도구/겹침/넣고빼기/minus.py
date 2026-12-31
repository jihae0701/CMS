# 등호·부등호 바로 뒤 '-' 앞에 it를 넣어 간격을 붙임(뒤 글·크기·줄 정보는 그대로): python3 minus.py 단원 받은파일 나갈파일. 앞으로 수정본을 받을 때마다 쓴다.
import sys; A=sys.argv[1:]; sys.argv=['x']; sys.path[:0]=['/tmp/claude-0/s/143653487657/scratchpad/f6/scr']
from list import *
x=U(int(A[0]),A[1]); PT=re.compile(r'((?:=|<|>|\b(?:leq?|geq?|LEQ|GEQ)\b)[ `~]*)-'); C=[]
for n in x.P:
    for p in x.P[n][0]:
        for e in p.iter(H+'script'):
            t=e.text or ''; m=PT.sub(lambda k:(k[1] if k[1].endswith(' ') else k[1]+' ')+'it -',t)
            if m!=t:
                assert re.sub(r'\s|it','',m)==re.sub(r'\s|it','',t); e.text=m; C.append((n,any(z.tag==H+'endNote' for z in e.iterancestors()),t,m))
rm=[c for c in C if re.search(r'\brm\b',c[2])]; print('고친 식',len(C),'문제 글',[c[0] for c in C if not c[1]],'해설 문항',len({c[0] for c in C if c[1]}),'고친 자리',sum(len(PT.findall(c[2])) for c in C),'rm이 있는 식(글꼴 확인)',rm)
x.F['Contents/section0.xml']=etree.tostring(x.root,xml_declaration=True,encoding='UTF-8',standalone=True); o=zipfile.ZipFile(A[2],'w')
for i in x.INF: o.writestr(i,x.F[i.filename],compress_type=i.compress_type)
o.close(); print([c[2:] for c in C][:4])
# 확인: 바뀐 것은 it뿐
a=U(int(A[0]),A[1]); b=U(int(A[0]),A[2]); K=lambda r:[(e.tag,sorted(e.attrib.items()),re.sub(r'\s|it','',e.text or '') if e.tag==H+'script' else e.text,e.tail) for e in r.iter()]
print('그 밖 같음',K(a.root)==K(b.root),all(a.F[k]==b.F[k] for k in a.F if 'section0' not in k),'남은 것',sum(len(PT.findall(e.text or '')) for e in b.root.iter(H+'script')),zipfile.ZipFile(A[2]).testzip())
