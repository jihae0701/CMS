# 추천 2개씩: STEP 2를 뺀 겹치는 59문제 — 원래 문제 + 추천 1·2 (교재는 바꾸지 않음)
import sys,re; sys.path.insert(0,'scr')
from need import X,D,P,DUP,src,t,oth
from data83 import D as W
import pair, rec
UN=pair.UN
def new(u,n): return n-(n>4)-(n>35) if u==7 else rec.new(u,n)
ALL={y['n']:y for x in D for y in x['c']}
ADD={}
for l in open('scr/c4.txt'):
    v=[z.strip() for z in l.rstrip('\n').split('¦')]
    if not v[0]: continue
    v+=['']*(6-len(v)); n=int(v[1]); y=dict(ALL.get(n) or dict(n=n))
    if v[2]: y['q']=v[2]
    if v[3]: y['a']=v[3]
    y['fig']=v[4] or y.get('fig',''); y['memo']=v[5] or y.get('memo',''); y['n']=n; ADD.setdefault(v[0],[]).append(y)
DROP={810}
def L(x1,y1,x2,y2,d=0): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"'+(' stroke-dasharray="4 3"' if d else '')+'/>'
def T(x,y,s,it=0): return f'<text x="{x}" y="{y}"{" font-style=italic" if it else ""}>{s}</text>'
def S(w,h,b): return f'<div class=fig><svg class=sv width="{w}" height="{h}" viewBox="0 0 {w} {h}">{b}</svg></div>'
def poly(p,f='none'): return '<polygon points="'+' '.join('%.1f,%.1f'%q for q in p)+f'" fill="{f}"/>'
def ra(p,a,b,s=6): # 직각 표시
    import math
    f=lambda q:((q[0]-p[0])/math.dist(p,q)*s,(q[1]-p[1])/math.dist(p,q)*s); u,v=f(a),f(b)
    return f'<polyline points="{p[0]+u[0]:.1f},{p[1]+u[1]:.1f} {p[0]+u[0]+v[0]:.1f},{p[1]+u[1]+v[1]:.1f} {p[0]+v[0]:.1f},{p[1]+v[1]:.1f}" fill="none"/>'
def arc(x1,y1,x2,y2,k,s,tx,ty): # 길이 점선 호
    mx,my=(x1+x2)/2,(y1+y2)/2; dx,dy=x2-x1,y2-y1; import math; r=math.hypot(dx,dy); cx,cy=mx-dy/r*k*2,my+dx/r*k*2
    return f'<path d="M{x1},{y1} Q{cx:.1f},{cy:.1f} {x2},{y2}" fill="none" stroke-dasharray="3 3"/><rect x="{tx-9}" y="{ty-7}" width="18" height="14" fill="#fff" stroke="none"/>'+T(tx,ty+4,s)
def figs():
    F={}
    # 직육면체 ABCD-EFGH, 대각선 AG
    A,Bq,C,Dd=(22,30),(112,30),(150,12),(60,12); E=[(x,y+62) for x,y in(A,Bq,C,Dd)]
    b=poly([A,Bq,C,Dd])+L(*A,*E[0])+L(*Bq,*E[1])+L(*C,*E[2])+L(*E[0],*E[1])+L(*E[1],*E[2])+L(*Dd,*E[3],1)+L(*E[0],*E[3],1)+L(*E[3],*E[2],1)+L(*A,*E[2],1)
    F[699]=S(172,112,b+T(13,30,'A')+T(114,44,'B')+T(159,13,'C')+T(52,9,'D')+T(13,98,'E')+T(114,106,'F')+T(159,78,'G')+T(68,70,'H'))
    # 사각형 AB4 BC8 ∠A=∠C=90
    import math
    sc=9.5; bb=(34,118); # B 원점, C 오른쪽, D (8,11), A: BD 지름 원 위
    CC=(34+8*sc,118); DD=(34+8*sc,118-11*sc); 
    d=math.hypot(8,11); th=math.atan2(11,8)+math.acos(4/d); AA=(34+4*sc*math.cos(th),118-4*sc*math.sin(th))
    F[245]=S(146,138,poly([AA,bb,CC,DD])+ra(AA,bb,DD)+ra(CC,bb,DD)+T(AA[0]-9,AA[1],'A')+T(29,130,'B')+T(CC[0]+9,130,'C')+T(DD[0]+9,DD[1]+4,'D')+T((AA[0]+34)/2-8,(AA[1]+118)/2+7,'4')+T(72,132,'8'))
    # 직각삼각형 ABC ∠B=90, D
    B0=(24,96); A0=(24,20); C0=(150,96); q=((A0[0]-C0[0]),(A0[1]-C0[1])); k=((B0[0]-C0[0])*q[0]+(B0[1]-C0[1])*q[1])/(q[0]**2+q[1]**2); D0=(C0[0]+k*q[0],C0[1]+k*q[1])
    F[577]=S(172,114,poly([A0,B0,C0])+L(*B0,*D0)+ra(B0,A0,C0)+ra(D0,B0,C0)+T(17,16,'A')+T(16,108,'B')+T(159,108,'C')+T(D0[0]+7,D0[1]-5,'D')+T(33,68,'2'))
    # 412
    A1=(34,14);B1=(34,86);C1=(178,86);p=.5;P1=((A1[0]+C1[0])/2,(A1[1]+C1[1])/2);Q1=(34,P1[1]);R1=(P1[0],86)
    F[412]=S(200,122,poly([A1,B1,C1])+poly([P1,Q1,B1,R1],'#e6e6e6')+ra(Q1,A1,P1)+ra(R1,P1,C1)+ra(B1,A1,R1)+arc(*B1,*A1,-15,'16',11,50).replace('Q','Q')+arc(*B1,*C1,13,'32',106,99)+T(28,11,'A')+T(24,98,'B')+T(188,92,'C')+T(P1[0]+7,P1[1]-4,'P')+T(25,P1[1]+4,'Q')+T(P1[0]-9,83,'R'))
    # 326 포물선
    f=lambda x:-4/15*(x+5)*(x-3); X0=lambda x:100+x*13; Y0=lambda y:78-y*13
    pts=' '.join(f'{X0(-6.3+i*.1):.1f},{Y0(f(-6.3+i*.1)):.1f}' for i in range(107))
    ax='<line x1="8" y1="78" x2="170" y2="78" marker-end="url(#ar)"/><line x1="100" y1="124" x2="100" y2="8" marker-end="url(#ar)"/>'
    F[326]=S(180,132,ax+f'<polyline points="{pts}" fill="none"/>'+poly([(X0(-5),78),(X0(3),78),(100,Y0(4))])+L(X0(-1),18,X0(-1),122,1)+T(X0(-5)-9,75,'A')+T(X0(3)+9,75,'B')+T(108,Y0(4)-1,'C')+T(107,90,'O')+T(172,90,'x',1)+T(107,9,'y',1)+T(68,15,'x=−1')+T(40,120,'y=f(x)'))
    # 375 정사각뿔
    O=(95,8);a=(18,104);bq=(108,122);c=(172,96);dq=(82,78); r=.45
    m=lambda q:(O[0]+(q[0]-O[0])*r,O[1]+(q[1]-O[1])*r); e,ff,g,hh=map(m,(a,bq,c,dq))
    F[375]=S(192,136,poly([a,bq,ff,e],'#e6e6e6')+L(*O,*a)+L(*O,*bq)+L(*O,*c)+L(*O,*dq,1)+L(*a,*bq)+L(*bq,*c)+L(*c,*dq,1)+L(*dq,*a,1)+L(*e,*ff)+L(*ff,*g)+L(*g,*hh,1)+L(*hh,*e,1)+L(*a,*ff)+T(103,8,'O')+T(10,108,'A')+T(108,134,'B')+T(181,99,'C')+T(82,91,'D')+T(e[0]-8,e[1]+1,'E')+T(ff[0]+9,ff[1]+10,'F')+T(g[0]+9,g[1]+3,'G')+T(hh[0]+6,hh[1]+9,'H'))
    return F
def picks(x):
    i=x['id']; w=W.get(i); c=[y for y in x['c'] if y['n'] not in DUP and y['n'] not in DROP]
    if w: c.sort(key=lambda y:y['n']!=w['n'])
    return (c+ADD.get(i,[])), w
if __name__=='__main__':
    import collections
    A={};B={}
    for u in range(1,10): A[u]=pair.R(f'../skc/out/{u:02d}.hwpx'); B[u]=pair.R(f'out85/{u:02d}.hwpx')
    F=figs(); ps=open('scr/pair.py').read(); css=ps[ps.index('<style>')+7:ps.index('</style>')]
    use=[y['n'] for x in X for y in picks(x)[0]]; print(len(X),len(use),[n for n,k in collections.Counter(use).items() if k>1],[x['id'] for x in X if len(picks(x)[0])!=2])
    NT={'1-42':'시험지 글의 ‘실수’를 뺌. 조건에 맞는 실수가 없기 때문','1-58b':1}
    tx=lambda s: re.sub(r'\$([^$]+)\$',lambda m:f'<span class=m data-t="{pair.html.escape(m[1])}"></span>',s)
    cnt=collections.Counter(x['id'].split('-')[0] for x in X)
    h=f'''<!doctype html><meta charset=utf8><title>SKYMATH 공통수학1 추천 문제</title><link rel=stylesheet href=katex/katex.min.css><script src=katex/katex.min.js></script><style>{css}
.o{{padding:6px 12px 7px;background:#fafafa;border-bottom:1px solid #bbb}}.o .k{{color:#444}}.o .k span,.k span{{font-weight:400;color:#555;margin-left:6px;font-size:10.8px}}.in{{color:#fff!important;background:#2a4d8f;border-radius:3px;padding:1px 6px;display:inline-block;line-height:1.35;font-size:10.3px!important}}.me{{color:#7a5200;font-size:10.8px;margin-top:3px}}
.sv{{stroke:#222;stroke-width:1;fill:none}}.sv text{{stroke:none;fill:#222;font:10.5px N;text-anchor:middle}}table.t{{border-collapse:collapse;margin:4px auto}}.t td{{padding:1px 9px;text-align:center}}.t .d{{border-right:1px solid #333}}.t .u td:not(.d):not(.n){{border-bottom:1px solid #333}}.t .r{{border-left:1px solid #333}}.b0{{padding-left:1.5em;text-indent:-1.5em}}</style>
<svg width=0 height=0 style="position:absolute"><defs><marker id=ar viewBox="0 0 8 8" refX=7 refY=4 markerWidth=7 markerHeight=7 orient=auto><path d="M0,1L8,4L0,7z" fill="#222" stroke="none"/></marker></defs></svg>
<h1>SKYMATH 공통수학1 · 바꿀 문제 추천 2개씩</h1><p class=i0>다른 교재와 겹치는 {len(X)}문제입니다. STEP 2는 그대로 두기로 하셔서 뺐습니다. 추천 문제는 모두 올려 주신 내신 시험지에서 골랐고, 답은 직접 풀어 확인했습니다.<br>
<span class="in">지금 교재</span> 표시가 있는 추천 1은 지금 파일에 들어 있는 문제입니다. 표시가 없는 6문제는 지금 원래 문제 그대로입니다. 번호는 새 파일의 번호이고, 번호가 달라진 것은 옛 번호를 함께 적었습니다.</p>'''
    u0=0; LST=[]
    for x in X:
        u,n=map(int,x['id'].split('-')); k=new(u,n); c,w=picks(x)
        if u!=u0: u0=u; h+=f'<h2>{u}단원 {UN[u]} · {cnt[str(u)]}문제</h2>'
        a,z=A[u].item(n); o=oth(t[x['id']]['other'])
        h+=f'<div class=i><div class=h>{u}단원 {k}번'+(f'<span>옛 번호 {n}번</span>' if k!=n else '')+f'<span>겹치는 곳: {o}</span></div><div class=o><div class=k>원래 문제</div>{a}<div class=a>답 {z}</div></div><div class=g>'
        LST.append((x['id'],k,[y['n'] for y in c]))
        for i,y in enumerate(c[:2]):
            now=bool(w) and i==0
            if now: q,r=B[u].item(k); assert y['n']==w['n']
            else:
                v=tx(y['q']).split('<br>'); q=''.join(f'<p{" class=b0" if re.match("^(ㄱ|ㄴ|ㄷ|ㄹ|ㅁ|[(][가-힣][)])",s) else ""}>{s}</p>' for s in v); r=tx(y['a'])
                if y['fig']: q+=F[y['n']]
            me=y['memo']
            if y['n']==699: me='시험지 글에는 겉넓이가 11로 적혀 있으나, 답 64에 맞게 112로 고쳐 적음'
            if x['id']=='1-42' and i==0: me=NT['1-42']
            if y['n']==1032: me='이차방정식으로 풀리는 문제. 시험지 파일 안쪽 제목에는 2023년으로 적혀 있음'
            if y['n']==577: me+='. 유형서 1단원 17번과 상황이 비슷함'
            if y['n']==468: me='수의 거듭제곱의 나머지 문제. 원래 문제보다 쉬움'
            if y['n']==818: me+='. 1단원 45번의 추천 문제와 꼴이 비슷함'
            h+=f'<div><div class="k n">추천 {i+1}<span>{src(y["n"])}</span>{"<span class=in>지금 교재</span>" if now else ""}</div>{q}<div class=a>답 {r}</div>'+(f'<div class=me>{tx(me)}</div>' if me else '')+'</div>'
        h+='</div></div>'
    h+=ps[ps.index("<script>document.querySelectorAll"):ps.index("</script>'''\n    open")]+'</script>'
    open('gs/rec2.html','w').write(h); pair.re; print(LST)
