# 그림을 여러 개로 나눠 동시에: par.sh 이름…
S=/tmp/claude-0/s/143653487657/scratchpad; cd $S/ns; . ./env.sh; G=/home/user/CMS/유형문제집; cd $S/f3; i=0
for n in "$@"; do k=$((i%6)); L[$k]="${L[$k]} $n"; i=$((i+1)); done
for k in 0 1 2 3 4 5; do [ -z "${L[$k]}" ] && continue
 d=$S/f3/j$k; mkdir -p "$d/도구/그림" "$d/w"; ln -sfn "$G/그림규칙" "$d/그림규칙"; cp $G/도구/그림/*.py $G/도구/그림/*.json "$d/도구/그림/"
 ( cd "$d/w"; python3 "$d/도구/그림/draw_skc.py" ${L[$k]} > "$d/log" 2>&1 || echo FAIL $k ) &
done; wait
python3 - "$@" <<'P'
import json,sys,shutil,os,struct,re
G='/home/user/CMS/유형문제집/도구/그림/'; S='/tmp/claude-0/s/143653487657/scratchpad/f3/'
exec(re.search(r'^FIX = \{.*?\}',open(G+'draw_skc.py').read(),re.S|re.M)[0])
W=json.load(open(G+'sky_widths.json')); N=json.load(open(G+'label_nudge.json'))
for i,n in enumerate(sys.argv[1:]):
    d=f'{S}j{i%6}/도구/그림/'
    if not os.path.exists(d+n): print('없음',n,open(f'{S}j{i%6}/log').read()[-400:]); continue
    shutil.copy(d+n,G+n); W[n]=json.load(open(d+'sky_widths.json')).get(n); x=json.load(open(d+'label_nudge.json'))
    if n in x: N[n]=x[n]
    else: N.pop(n,None)
    b=open(G+n,'rb').read(24); w,h=struct.unpack('>II',b[16:24]); o=FIX.get(n[3:-4],(0,0)); H=h*(W[n] or 0)/w
    print(n,W[n],round(H),'원래',o,'**높음' if H>o[1] else '')
json.dump(W,open(G+'sky_widths.json','w'),indent=1,sort_keys=True); json.dump(N,open(G+'label_nudge.json','w'),indent=1,sort_keys=True,ensure_ascii=False)
P
