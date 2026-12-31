import pickle,re
import numpy as np
J,SK,X,Y=pickle.load(open('/tmp/claude-0/s/143653487657/scratchpad/f7/sim.pkl','rb'))
sch=[re.sub(r'\s','',z[1]) for z in J]
m=X.max(1); T=.42
def freq(i): return len({sch[j] for j in np.where(Y[i]>=T)[0]})
if __name__=='__main__':
    F=np.array([freq(i) for i in range(len(J))]); done=set(); k=0
    for i in np.argsort(-F):
        if i in done or F[i]<3: continue
        g=[j for j in np.where(Y[i]>=T)[0]]; 
        mm=np.median([m[j] for j in g])
        if mm>=.46: continue
        done|=set(g); k+=1; b=SK[int(X[i].argmax())]
        q=re.sub(r'\s+',' ',re.sub(r'LEFT|RIGHT|[`~$]','',re.split('①',J[i][2])[0]))
        print(f'[{k}] {F[i]}교 {J[i][0]} 비슷 {mm:.2f} ({b[0]} {b[1][:16]})',q[:210])
