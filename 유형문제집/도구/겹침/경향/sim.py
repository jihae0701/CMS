# 내신 문항마다 SKYMATH(지금 파일) 문항과의 유형 비슷함(글 낱말 + 식의 꼴) 재기 → f7/sim.pkl
import sys,pickle,re; sys.path[:0]=['/tmp/claude-0/s/143653487657/scratchpad/f6/scr','/tmp/claude-0/s/143653487657/scratchpad/f5/scr']; sys.argv=['x']
import numpy as np
from collections import Counter,defaultdict
exec(open('/tmp/claude-0/s/143653487657/scratchpad/f5/scr/find.py').read().split("if __name__")[0])
from list import path,t; from core import U
SK=[]; TY={}
for u in range(1,11):
    x=U(u,path(u)); ty=''
    for n in sorted(x.P):
        q=' '.join(t(p) for p in x.P[n][0]); SK.append((f'{u}-{n}',ty,q))
        for p in x.P[n][2]:
            z=re.sub(r'묶음 ?개체입니다\.?|사각형입니다\.?|\s+',' ',''.join(e.text or '' for e in p.iter('{http://www.hancom.co.kr/hwpml/2011/paragraph}t'))).strip()
            if z: ty=z[:40]
def cut(q): return re.split(r'①|\[\d[^\]]*점',q)[0]
def feat(q):
    q=cut(q); C=Counter(); parts=re.split(r'\$',q); ko=re.sub(r'\$[^$]*\$',' ',q)
    for w in re.findall(r'[가-힣]+',ko):
        for k in (2,3):
            for i in range(len(w)-k+1): C['k'+w[i:i+k]]+=1
    for m in re.findall(r'\$([^$]*)\$',q):
        m=re.sub(r'LEFT|RIGHT|left|right|(?<![a-z])(rm|it)(?![a-z])|[`~\s{}]','',m).replace('root','sqrt'); m=re.sub(r'\d+','#',m); m=re.sub(r'(?<![A-Za-z])[a-z](?![A-Za-z])','v',m)
        for i in range(max(1,len(m)-3)): C['e'+m[i:i+4]]+=.6
    return C
IT=[z for z in IT if z[1] not in('mid','fin','near')]; seen=set(); J=[]
for z in IT:
    k=re.sub(r'\W|[a-zA-Z]','',nz(cut(z[2])))[:60]+z[1][:22]
    if k in seen: continue
    seen.add(k); J.append(z)
A=[feat(z[2]) for z in J]; B=[feat(z[2]) for z in SK]; V={}; df=Counter(k for c in A+B for k in c); N=len(A)+len(B)
V={k:i for i,k in enumerate(k for k,d in df.items() if d>1)}
def mat(L):
    M=np.zeros((len(L),len(V)),np.float32)
    for r,c in enumerate(L):
        for k,v in c.items():
            if k in V: M[r,V[k]]=(1+np.log(v) if v>=1 else v)*np.log(N/df[k])
    n=np.linalg.norm(M,axis=1,keepdims=True); return M/np.maximum(n,1e-6)
MA,MB=mat(A),mat(B); X=MA@MB.T; Y=MA@MA.T
pickle.dump((J,SK,X,Y),open('/tmp/claude-0/s/143653487657/scratchpad/f7/sim.pkl','wb'))
m=X.max(1); print(len(J),len(SK),np.percentile(m,[5,25,50,75,95]).round(2))
