from pr import *
import numpy as np
def cl(q):
    q=re.sub(r'[A-Za-z0-9+/=]{25,}[\s\S]*?(?=[가-힣(①]|$)','',q); q=re.split('①',q)[0]
    q=re.sub(r'LEFT|RIGHT|[`~$]|(?<![a-z])(rm|it|bold|bar)(?![a-z])|left(?=[({|])|right(?=[)}|])|\[그림\]|\[표\]|\d{4}년.*?고사|--','',q); q=re.sub(r'\s+',' ',q)
    q=re.sub(r' ?([=+\-^<>,(){}]) ?',r'\1',q); return q.strip()
m=X.max(1); L=[]
for i,(z,j) in enumerate(zip(JJ,J)):
    if z[1]!='2026' and z[1]!='2025': continue
    p=re.search(r'\[\s*(?:총\s*)?(\d)\s*[.,]?\s*(\d)?\s*(?:rm)?\s*점',re.sub(r'[`~$]|rm','',j[2])); pt=float(f'{p[1]}.{p[2] or 0}') if p else 0
    if pt>=4.9 and m[i]<.5: L.append((z[0],pt,m[i],SK[int(X[i].argmax())][0],cl(j[2])))
if __name__=='__main__':
    a,b=map(int,sys.argv[1:3]); print(len(L))
    for x in L[a:b]: print(x[0],f'{x[1]}점({x[3]})',x[4][:190])
