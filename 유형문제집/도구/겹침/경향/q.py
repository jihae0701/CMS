from hard import *
C=[(z,cl(j[2]),j) for z,j in zip(JJ,J)]; S=[(i,cl(q)) for i,t,q in SK]
def q(nm,rx,no=None,n=30,w=150,sk=12):
    H=[(z,t) for z,t,j in C if re.search(rx,t[:420]) and not(no and re.search(no,t[:420]))]
    K=[(i,t) for i,t in S if re.search(rx,t) and not(no and re.search(no,t))]
    sc={}
    for z,t in H: sc.setdefault(z[2] if len(z)>2 else z[0],z[1])
    y={}
    for v in sc.values(): y[v]=y.get(v,0)+1
    print(f'\n### {nm}: 문항 {len(H)}, 시험 {y}, SKY {len(K)}: {" ".join(i for i,_ in K[:sk])}')
    for z,t in H[:n]: print('  ',z[0],z[1],t[:w])
