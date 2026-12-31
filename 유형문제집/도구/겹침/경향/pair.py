from hard import *
D={i:q for i,t,q in SK}
import sys
for g in sys.argv[1].split('/'):
    print('----'); [print(i,cl(D[i])[:330]) for i in g.split()]
