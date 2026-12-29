import sys
sys.path.insert(0,'scr'); from chk import load,T,P
from mk import DUP
SEL=[(x,x['c'][0]) for x in load() if x['c'] and x['c'][0]['n'] not in DUP]
TT={f"{x['u']}-{x['n']}":x for x in T}
