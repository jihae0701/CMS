import pickle
J,SK,X,Y=pickle.load(open('/tmp/claude-0/s/143653487657/scratchpad/f7/sim.pkl','rb'))
t=None
for i,ty,q in SK:
    k=(i.split('-')[0],ty)
    if k!=t: t=k; print(i,ty,end=' ¦ ')
print(sorted({z[1] for z in J})[:12])
