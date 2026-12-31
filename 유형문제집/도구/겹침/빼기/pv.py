import re
s=open('/tmp/claude-0/s/143653487657/scratchpad/f3/scr/rep.py').read().split("MV='1-80")[0].replace('f3/map','f4/map').replace("S+f'f3/out/{u:02d}.hwpx'","S+(f'f4/out/{u:02d}.hwpx' if u in(1,5,6,9) else f'f3/out/{u:02d}.hwpx')")
t=open('/tmp/claude-0/s/143653487657/scratchpad/f3/scr/rep.py').read(); s+=t[t.index('def sol'):t.index("h=f'''")]
exec(s)
h=f'<!doctype html><meta charset=utf8><link rel=stylesheet href=katex/katex.min.css><script src=katex/katex.min.js></script>{CSS}<style>.g{{grid-template-columns:1fr 1fr}}.sol p{{font-size:10.8px}}</style>'
for u,n in((9,100),(4,6),(8,93),(1,27),(6,47)):
    x,y=B[u].item(n); h+=f'<div class=i><div class=h>{u}단원 {n}번</div><div class=g><div>{CUT(x)}<div class=a>답 {y}</div></div><div class=sol>{sol(u,n)}</div></div></div>'
h+=t[t.index("<script>document"):t.index("</script>'''")]+'</script>'
open('gs/pv.html','w').write(h)
