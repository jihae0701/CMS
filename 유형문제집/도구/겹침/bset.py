import sys
exec(open('again.py').read().split("if __name__=='__main__'")[0]); A,R=pickle.load(open('again.pkl','rb'))
S1.discard((194,2451)); S1|={(195,2451),(86,3209),(82,9957),(3357,9972),(6149,7719),(5587,7719)}
def sk(t): return re.sub(r'[\d\s+\-^_/()=<>~`]|sqrt|sum|leq?|geq?','',t)
par={}
def find(x):
    while par.get(x,x)!=x: x=par[x]
    return x
for i,j in S1:
    a,b=find(i),find(j)
    if a!=b: par[max(a,b)]=min(a,b)
fam=lambda b:'고1' if '고1' in b else b
B=[]
for i,j,r,_ in R:
    if find(i)==find(j): continue
    a,b=A[i],A[j]
    if a['book'].startswith('스토리') or b['book'].startswith('스토리'): continue
    x,y=sk(a['t']),sk(b['t'])
    if len(x)<14 or len(y)<14: continue
    s=difflib.SequenceMatcher(None,x,y,autojunk=False).ratio()
    if s>=.96 and r>=.80: B.append((i,j,r,round(s,3)))
if __name__=='__main__':
    c=collections.Counter((A[i]['subj'] if i not in gm else A[j]['subj'],)+tuple(sorted((A[i]['book'],A[j]['book']))) for i,j,_,_ in B)
    print(len(B)); [print(k,v) for k,v in sorted(c.items())]
    pickle.dump((S1,B),open('AB.pkl','wb'))
