import re,sys
P='/tmp/claude-0/s/143653487657/scratchpad/'
s=open(P+'f4/scr/pv.py').read(); s=re.sub(r"\(f'f4/out/\{u:02d\}\.hwpx' if u in\(1,5,6,9\) else f'f3/out/\{u:02d\}\.hwpx'\)","(f'f8/out/{u:02d}.hwpx' if u in(2,3,4,5,6,9) else f'f6/out/{u:02d}.hwpx' if u in(1,10) else f'f3/out/{u:02d}.hwpx')",s)
s=s.replace("R('out89/02.hwpx' if u==2 else ",'R(').replace("f4/map.json","f8/map.json"); q=sys.argv[1]; sys.argv=['x']
s=s.replace("((9,100),(4,6),(8,93),(1,27),(6,47))",q).replace('gs/pv.html','gs/p8.html'); s=s.replace("exec(s)\nh=","s=s.replace(\"'out89/02.hwpx' if u==2 else \",'')\nexec(s)\nh="); exec(s)
