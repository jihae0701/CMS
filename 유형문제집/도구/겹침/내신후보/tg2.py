import re,pickle
exec(open("xl.py").read().split("\nif __name__==")[0])
R=[r for r in rows['공통수학1'] if r[4].get('SKYMATH')]
T=[]
for r in R:
    for i in r[0]:
        if A[i]['book']=='SKYMATH' and A[i]['subj']=='공통수학1':
            T.append(dict(u=int(A[i]['unit']),n=int(A[i]['no']),i=i,q=A[i]['q'],body=A[i]['body'],ans=r[2],clue=r[1],other={k:v for k,v in r[4].items() if k!='SKYMATH'},sky=r[4]['SKYMATH'],seq=A[i]['seq']))
T.sort(key=lambda t:(t['u'],t['n'])); pickle.dump(T,open('../ns/tgt.pkl','wb'))
print(len(T),len(R))
for t in T: print(f"[{t['u']}-{t['n']}] {t['body'][:330]} => {t['ans']}")
