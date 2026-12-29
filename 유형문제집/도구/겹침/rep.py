import pickle,collections,sys
A,P=pickle.load(open('pairs.pkl','rb'))
S=[];N=[]
for i,j,r,ej in P:
    a,b=A[i],A[j]; same=a['num']==b['num'] and len(a['num'])>=2
    (S if same else N).append((r,ej,i,j))
S.sort();N.sort(reverse=True)
print(len(S)); lab=lambda a:f"{a['subj']}|{a['book']}|{a['unit']}-{a['no']}({a['seq']})"
m=sys.argv[1]
import difflib
def D(x,y):
    o=[]
    for op,a,b,c,d in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
        if op!='equal': o.append(f"{x[max(0,a-3):b+1]}→{y[max(0,c-3):d+1]}")
    return ' ‖ '.join(o)[:230]
if m[0]=='d':
    L=[x for x in (S if m=='dsame' else N) if x[0]>=float(sys.argv[4]) and x[0]<float(sys.argv[5])]
    print(len(L))
    for r,ej,i,j in L[int(sys.argv[2]):int(sys.argv[3])]:
        a,b=A[i],A[j]; print(i,j,r,ej,lab(a),'≡',lab(b),a['ans'][:22].replace('[정답]',''),'/',b['ans'][:22].replace('[정답]','')); print('    ',a['t'][:45],'##',D(a['t'],b['t']))
    sys.exit()
L={'same':S,'near':[x for x in N if x[0]>=.9 or x[1]>=.95],'near2':[x for x in N if .82<=x[0]<.9 and x[1]<.95]}[m]
print(len(L))
for r,ej,i,j in L[int(sys.argv[2]):int(sys.argv[3])]:
    a,b=A[i],A[j]; print(r,ej,lab(a),'≡',lab(b)); print('  A',a['body'][:210],'|',a['ans'][:30]); print('  B',b['body'][:210],'|',b['ans'][:30])
