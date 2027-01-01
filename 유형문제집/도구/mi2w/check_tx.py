import sys,os,glob,importlib.util
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mac import tx
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../CLIMATH_%s/미적분2/워크북/문항/w*.py' % ('c' if '--c' in sys.argv else 'm')))):
    U=[a for a in sys.argv[1:] if a.isdigit()]
    if U and f[-5:-3] not in U: continue
    sp=importlib.util.spec_from_file_location('w',f); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    for i,p in enumerate(m.PROBS,1):
        for l in p['q']+p.get('box',[])+p.get('bogi',[])+p.get('q2',[])+[p['ans']]+p['sol']:
            try: t=tx(l)
            except Exception as e: print(f[-6:],i,type(e).__name__,e); continue
            if '-v' in sys.argv: print(i,t)
    print(f[-6:],len(m.PROBS))
