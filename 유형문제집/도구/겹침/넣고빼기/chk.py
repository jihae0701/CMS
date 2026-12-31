src=open('/tmp/claude-0/s/143653487657/scratchpad/f3/scr/chk.py').read()
import sys; sys.path.insert(0,'/tmp/claude-0/s/143653487657/scratchpad/f6/scr'); from list import path
A,B=src.split("bad=0; same=0; mv=0")
A=A.replace("MAP=json.load(open(S+'f3/map.json')); N={u:U(u,None if u==2 else S+f'f3/out/{u:02d}.hwpx') for u in BS}; O={u:U(u) for u in BS}","MAP=json.load(open(S+'f8/map.json')); BS={u:path(u) for u in(2,3,4,5,6,9)}; O={u:U(u,BS[u]) for u in BS}; N={u:U(u,S+f'f8/out/{u:02d}.hwpx') for u in BS}").replace("NF={","NF=set()#{")
B=B.replace("k=f'{u}-{n}'; v=MAP.get(k); v=v or MAP[k];","k=f'{u}-{n}'; v=MAP.get(k)\n        if v is None: print('뺀 문제',k,end=' '); continue\n       ").replace("f3/out","f8/out").replace("BS[u] if u==2 else ","").replace("T(O[u])==T(N[u])","T(O[u])==T(N[u]),len(T(O[u]))")
exec(A+"bad=0; same=0; mv=0"+B)
