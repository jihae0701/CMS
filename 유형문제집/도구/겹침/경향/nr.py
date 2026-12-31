import sys; sys.path.insert(0,'/tmp/claude-0/s/143653487657/scratchpad/f5/scr'); ids=sys.argv[1:]; sys.argv=['x']
import pickle,os
os.chdir('/tmp/claude-0/s/143653487657/scratchpad/ns')
from near import near
J=pickle.load(open('/tmp/claude-0/s/143653487657/scratchpad/f7/sim.pkl','rb'))[0]
for i in ids:
    z=next(z for z in J if z[0]==i); print('###',i); [print('   ',*w) for w in near(z[2],2)]
