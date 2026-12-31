from hard import *
u=sys.argv[1]; a,b=map(int,sys.argv[2:4]); W=int(sys.argv[4]) if len(sys.argv)>4 else 170; ty=''
for i,t,q in SK:
    v,n=i.split('-')
    if v!=u or not a<=int(n)<=b: continue
    if t!=ty: ty=t; print('==',t[:22])
    print(i,cl(q)[:W])
