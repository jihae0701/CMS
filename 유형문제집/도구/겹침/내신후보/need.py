import sys; sys.path.insert(0,'scr'); from mk import *
from data83 import D as W
S2={1:(33,37),2:(24,35),3:(48,59),4:(37,48),5:(36,46),6:(39,52),7:(35,46),8:(34,44),9:(46,60)}
X=[]
for x in D:
    u,n=map(int,x['id'].split('-'))
    if S2[u][0]<=n<=S2[u][1]: continue
    X.append(x)
if __name__=='__main__':
    print(len(X))
    for x in X:
        a=t[x['id']]; w=W.get(x['id'])
        print(x['id'],'바꿈' if w else '안바꿈',w and w['n'],'|',x['sum'][:110],'|',[(y['n'],src(y['n']),'꼴' if y['n'] in DUP else '') for y in x['c']])
