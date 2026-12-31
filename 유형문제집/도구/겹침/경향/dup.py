# SKYMATH 공통수학1 안에서 서로 같거나 비슷한 문제 쌍 (글+식 4글자 겹침) → 화면
from hard import *
import re
def g(q):
    q=re.split('①',cl(q))[0]; q=re.sub(r'(?i)\b(rm|it|left|right|leq|le|geq|ge|root|sqrt|cdot|times)\b|[{}`~\s_^().,?]|단|구하시오|값은|값을','',q); return {q[i:i+4] for i in range(len(q)-3)}
G=[(i,g(q)) for i,t,q in SK]; I={}
R=[]
for a in range(len(G)):
    for b in range(a):
        A,B=G[a][1],G[b][1]; 
        if min(len(A),len(B))<8: continue
        s=len(A&B)/len(A|B)
        if s>.33: R.append((round(s,2),G[b][0],G[a][0]))
for r in sorted(R,reverse=True): print(*r)
