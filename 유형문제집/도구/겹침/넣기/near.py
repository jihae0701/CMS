from find import *
import difflib
B0=pickle.load(open(S+'ns/pool.pkl','rb'))[1]; D={i:(s,q,a) for i,s,q,a in IT}
W=re.compile(r'LEFT|RIGHT|left|right|(?<![a-z])(rm|it)(?![a-z])|\$|`|~|\s|[&{}]')
nz2=lambda s:W.sub('',s)
T=[(nz2(b[1])[:400],b) for b in B0]; TG=[{t[i:i+4] for i in range(len(t)-3)} for t,_ in T]
def near(q,k=3):
    q=re.split(r'①|\[\d[^\]]*점',nz2(q))[0][:400]; G={q[i:i+4] for i in range(len(q)-3)}
    c=sorted(((len(G&g)/max(1,len(G)),i) for i,g in enumerate(TG)),reverse=True)[:25]
    return sorted(((round(difflib.SequenceMatcher(None,q,T[i][0],autojunk=False).ratio(),2),round(h,2),*T[i][1][5:8],T[i][0][:130]) for h,i in c),reverse=True)[:k]
if __name__=='__main__':
    for i in sys.argv[1:]:
        s,q,a=D[i]; print('###',i,s,'→',a[:30]); print(re.sub(r'\s+',' ',q)[:1500]); [print('    near',*z) for z in near(q)]
