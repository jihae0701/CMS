import sys,re,pickle,json
from pathlib import Path
S='/tmp/claude-0/s/143653487657/scratchpad/'
P0,_,_=pickle.load(open(S+'ns/pool.pkl','rb')); IT=[(f'P{i}',x['src'],x['q'],str(x['ans'])) for i,x in enumerate(P0)]
def SS(v): return ' '.join(SS(z) for z in v) if isinstance(v,list) else str(v)
import glob
for f in sorted(glob.glob(S+'ebs/*.json')):
    d=json.load(open(f)); L=d if isinstance(d,list) else d.get('items',list(d.values()))
    for i,x in enumerate(L):
        if isinstance(x,dict): IT.append((f'{Path(f).stem}#{i}',Path(f).stem,SS(x.get('q','')),SS(x.get('a',x.get('ans','')))))
nz=lambda s:re.sub(r'[\s`~]+|LEFT|RIGHT|left(?=[({|])|right(?=[)}|])','',s)
def main(rx,no='',mx=420):
    seen=set()
    for i,s,q,a in IT:
        c=nz(q)
        if re.search(rx,c) and not(no and re.search(no,c)) and c[:70] not in seen: seen.add(c[:70]); print('##',i,'|',re.sub(r'\s+',' ',re.sub('LEFT|RIGHT|`|~|times','',q) if 0 else re.sub(r'LEFT|RIGHT|`|~','',q))[:mx],'→',a[:25])
if __name__=='__main__': main(*sys.argv[1:3])
