import pickle
import difflib
def D(x,y):
    return " ‖ ".join(f"{x[max(0,a-3):b+1]}→{y[max(0,c-3):d+1]}" for op,a,b,c,d in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes() if op!="equal")
FS=open('final.py').read(); exec(FS.split("# 라이트에서")[0]); exec("def pairs"+FS.split("def pairs")[1].split("LP=[]")[0])
A,P,LP,base=pickle.load(open('fin0.pkl','rb'))
G=[a for a in A if a['book']=='고1 모의고사 특강']
N=pickle.load(open('g1m2.pkl','rb'))
for a,n in zip(G,N):
    assert a['no']==n['no']; prep(n)
    for k in('q','body','E','t','num'): a[k]=n[k]
    a['src']=n['src']; t=a['t']=cl(a['t'])
    for x in ('pa','pb','pc','pd','ph','pp','pq','pr','ps'): pass
X=[a for a in A if a['subj'] in('공통수학1','공통수학2') and a not in G and len(a['t'])>=12]+G
gi={a['i'] for a in G}
o=[x for x in pairs(X) if (x[0] in gi)!=(x[1] in gi)]
pickle.dump(o,open('g2.pkl','wb')); pickle.dump((A,P,LP,base),open('fin1.pkl','wb'))
print(len(o))
for i,j,r,_ in sorted(o,key=lambda x:-x[2]):
    if r<.7: continue
    a,b=A[i],A[j]
    print(i,j,r,a['book'][:12],a['unit'],a['no'],'≡',b['book'][:12],b['no'],a['ans'][5:18].strip(),'/',b['ans'][5:18],'|',a['t'][:26],'##',D(cl(a['t']),b['t'])[:190])
