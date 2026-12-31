# 추천 다시 뽑기: 유형·난이도가 맞는 것만. 없으면 '맞는 문제 없음'. 교재는 바꾸지 않음
import sys,re; sys.path.insert(0,'scr')
import rec2; from rec2 import *
import collections
ALL={**{y['n']:y for v in ADD.values() for y in v if y.get('q')},**ALL}
PK=collections.OrderedDict((x['id'],[]) for x in X)
for l in open('scr/c5.txt'):
    if not l.strip(): continue
    v=[z.strip() for z in l.rstrip('\n').split('¦')]; assert len(v)==6,l; i,k,q,a,g,m=v
    n=int(k[1:]) if k[0]=='P' else None; o=dict(ALL.get(n) or {}) if n is not None else {}
    PK[i].append(dict(k=k,n=n,q=q or o.get('q'),a=a or o.get('a'),fig=g or ('G' if o.get('fig') else ''),memo=m))
def lab(y):
    if y['n'] is not None: return src(y['n'])
    s,n=y['k'].rsplit('-',1)
    return f'EBS 고난도 프린트(양명고) {"중간" if s=="mid" else "기말"} {n}번' if s in('mid','fin') else f'2026년 1학기 중간 · {s} {n}번'
WHY={'1-55':'더 가까운 문제가 있어 뺐습니다.','2-45':'더 가까운 문제가 있어 뺐습니다.','1-59':'더 가까운 문제가 있어 뺐습니다.','9-70':'CLIMATH(c) 본책 12단원 7번과 겹쳐서 뺐습니다.','9-81':'CLIMATH(m) 본책 10단원 400번과 배열이 같은 문제라서 뺐습니다.','4-36':'CLIMATH(c) 워크북 14번과 그림이 같아서 뺐습니다.','1-40':'더 잘 맞는 문제가 있어 뺐습니다.','1-42':'1단원 40번에 더 잘 맞아 그 자리로 옮겨 추천했습니다.','1-65':'더 가까운 문제가 있어 뺐습니다.','1-64':'더 가까운 문제가 있어 뺐습니다.','2-60':'더 가까운 문제가 있어 뺐습니다.','2-61':'더 가까운 문제가 있어 뺐습니다.','2-2':'더 가까운 문제가 있어 뺐습니다.','4-55':'구하는 식의 꼴이 달라 뺐습니다.'}
def F3():
    F=figs(); A,Bq,C,Dd=(22,30),(112,30),(150,12),(60,12); E=[(x,y+62) for x,y in(A,Bq,C,Dd)]
    b=poly([A,Bq,C,Dd])+L(*A,*E[0])+L(*Bq,*E[1])+L(*C,*E[2])+L(*E[0],*E[1])+L(*E[1],*E[2])+L(*Dd,*E[3],1)+L(*E[0],*E[3],1)+L(*E[3],*E[2],1)
    t=T(13,30,'A')+T(104,42,'B')+T(159,13,'C')+T(52,9,'D')+T(13,98,'E')+T(114,106,'F')+T(159,78,'G')+T(68,70,'H')
    F['box']=S(172,112,b+t); F['boxd']=S(172,112,b+L(*A,*E[2],1)+t); F['boxt']=S(172,112,b+L(*Bq,*Dd)+L(*Bq,*E[2])+L(*Dd,*E[2],1)+t)
    def pl(f,a,b,X0,Y0): return '<polyline fill="none" points="'+' '.join(f'{X0(a+(b-a)*i/80):.1f},{Y0(f(a+(b-a)*i/80)):.1f}' for i in range(81))+'"/>'
    X0=lambda x:92+x*17; Y0=lambda y:118-y*11
    f=lambda x:(x+1.5)**2; g=lambda x:9-(x-.6)**2
    ax=lambda x1,x2,y0,x0,y1,y2:f'<line x1="{x1}" y1="{y0}" x2="{x2}" y2="{y0}" marker-end="url(#ar)"/><line x1="{x0}" y1="{y1}" x2="{x0}" y2="{y2}" marker-end="url(#ar)"/>'
    F['iy14']=S(196,150,ax(8,176,118,92,146,6)+pl(f,-4.6,1.6,X0,Y0)+pl(g,-2.85,4.05,X0,Y0)+T(86,130,'O')+T(178,130,'x',1)+T(100,9,'y',1)+T(139,18,'y=f(x)')+T(176,142,'y=g(x)'))
    X1=lambda x:98+x*15; Y1=lambda y:84-y*7.2; t0=1.6
    f=lambda x:x*x-x-6; g=lambda x:9-x*x; A1=(X1(t0),Y1(f(t0)));B1=(X1(t0),Y1(g(t0)));C1=(X1(-t0),Y1(g(t0)));D1=(X1(-t0),Y1(f(t0)))
    F['eg20']=S(206,166,ax(14,184,84,98,150,6)+poly([A1,B1,C1,D1],'#ececec')+L(98,Y1(g(t0)),98,Y1(f(t0)))+L(D1[0],84,A1[0],84)+pl(f,-3.6,4.4,X1,Y1)+pl(g,-4.1,4.1,X1,Y1)+T(A1[0]+8,A1[1]+9,'A')+T(B1[0]+9,B1[1]-1,'B')+T(C1[0]-9,C1[1]-1,'C')+T(D1[0]-3,D1[1]+12,'D')+T(91,95,'O')+T(186,96,'x',1)+T(106,9,'y',1)+T(182,30,'y=f(x)')+T(186,148,'y=g(x)'))
    P={'A':(90,80),'B1':(90,46),'B2':(124,80),'B3':(90,114),'B4':(56,80),'C1':(146,24),'C2':(146,136),'C3':(34,136),'C4':(34,24)}
    ed=[('A',k) for k in('B1','B2','B3','B4')]+[('C1','B1'),('C1','B2'),('C2','B2'),('C2','B3'),('C3','B3'),('C3','B4'),('C4','B4'),('C4','B1')]
    sb=lambda k:k if len(k)==1 else f'{k[0]}<tspan font-size="8" dy="2">{k[1]}</tspan>'
    F['zone']=S(180,160,''.join(L(*P[a],*P[b]) for a,b in ed)+''.join(f'<circle cx="{x}" cy="{y}" r="11" fill="#fff"/>'+T(x,y+4,sb(k)) for k,(x,y) in P.items()))
    return F
if __name__=='__main__':
    A={};B={}
    for u in range(1,10): A[u]=pair.R(f'../skc/out/{u:02d}.hwpx'); B[u]=pair.R(f'out85/{u:02d}.hwpx')
    F=F3(); ps=open('scr/pair.py').read(); css=ps[ps.index('<style>')+7:ps.index('</style>')]
    print('빈 것',[(k,y['k']) for k,v in PK.items() for y in v if not y['q'] or not y['a']]);
    al=[y['k'] for v in PK.values() for y in v]; print('문항',len(al),'중복',[k for k,c in collections.Counter(al).items() if c>1]); assert not any(k is None or y['q'] is None or y['a'] is None for v in PK.values() for y in v for k in [y['k']])
    C=collections.Counter(len(v) for v in PK.values()); print('자리별',C,'없음',[k for k,v in PK.items() if not v],'하나',[k for k,v in PK.items() if len(v)==1])
    tx=lambda s: re.sub(r'\$([^$]+)\$',lambda m:f'<span class=m data-t="{pair.html.escape(m[1])}"></span>',s)
    cnt=collections.Counter(x['id'].split('-')[0] for x in X)
    old=open('scr/rec2.py').read(); extra=old[old.index('.o{{padding'):old.index('</style>\n<svg')].replace('{{','{').replace('}}','}')
    nones=[f"{u}단원 {new(u,n)}번" for k,v in PK.items() if not v for u,n in [map(int,k.split('-'))]]
    h=f'''<!doctype html><meta charset=utf8><title>SKYMATH 공통수학1 추천 문제(다시 뽑음)</title><link rel=stylesheet href=katex/katex.min.css><script src=katex/katex.min.js></script><style>{css}
{extra}.no{{padding:9px 12px;color:#555;font-size:12px}}.nw{{padding:5px 12px 6px;color:#555;font-size:10.8px;border-top:1px dashed #ccc}}</style>
<svg width=0 height=0 style="position:absolute"><defs><marker id=ar viewBox="0 0 8 8" refX=7 refY=4 markerWidth=7 markerHeight=7 orient=auto><path d="M0,1L8,4L0,7z" fill="#222" stroke="none"/></marker></defs></svg>
<h1>SKYMATH 공통수학1 · 바꿀 문제 추천(다시 뽑음)</h1><p class=i0>다른 교재와 겹치는 {len(X)}문제의 추천을 처음부터 다시 골랐습니다. STEP 2는 뺐습니다. 새로 올려 주신 2026년 1학기 중간고사 47개교와 EBS 고난도 프린트, 전에 올려 주신 내신 시험지에서 유형이 같은 문제를 먼저 고르고 난이도를 맞추었습니다. 답은 모두 직접 확인했습니다.<br>
맞는 문제가 하나뿐인 자리는 {C[1]}곳, 없는 자리는 {C[0]}곳({', '.join(nones)})입니다. <span class="in">지금 교재</span> 표시는 지금 파일에 이미 들어 있는 문제입니다. 번호는 새 파일의 번호이고, 번호가 달라진 것은 옛 번호를 함께 적었습니다.</p>'''
    u0=0
    for x in X:
        i=x['id']; u,n=map(int,i.split('-')); k=new(u,n); c=PK[i]; w=W.get(i)
        if u!=u0: u0=u; h+=f'<h2>{u}단원 {UN[u]} · {cnt[str(u)]}문제</h2>'
        a,z=A[u].item(n); o=oth(t[i]['other'])
        h+=f'<div class=i><div class=h>{u}단원 {k}번'+(f'<span>옛 번호 {n}번</span>' if k!=n else '')+f'<span>겹치는 곳: {o}</span></div><div class=o><div class=k>원래 문제</div>{a}<div class=a>답 {z}</div></div>'
        if not c: h+='<div class=no>맞는 문제 없음</div>'
        else: h+='<div class=g>'
        for j,y in enumerate(c):
            now=bool(w) and y['n']==w['n'] and y['n'] is not None
            if now: q,r=B[u].item(k)
            else:
                v=tx(re.sub(r'\\frac',r'\\dfrac',y['q'])).split('<br>'); q=''.join(f'<p{" class=b0" if re.match("^(ㄱ|ㄴ|ㄷ|ㄹ|ㅁ|[(][가-힣0-9][)])",s) else ""}>{s}</p>' for s in v); r=tx(y['a'])
                if y['fig']:
                    fg=F[y['n'] if y['fig']=='G' else y['fig']]; q=q.replace('</p>','</p>'+fg,1)
            h+=f'<div><div class="k n">추천 {j+1}<span>{lab(y)}</span>{"<span class=in>지금 교재</span>" if now else ""}</div>{q}<div class=a>답 {r}</div>'+(f'<div class=me>{tx(y["memo"])}</div>' if y['memo'] else '')+'</div>'
        if c: h+=('<div></div>' if len(c)==1 else '')+'</div>'
        if w and w['n'] not in [y['n'] for y in c]: h+=f'<div class=nw>지금 교재에 들어 있는 {src(w["n"])} 문제는 '+WHY.get(i,'원래 문제와 유형이나 난이도가 달라 뺐습니다.')+'</div>'; print('뺀 것',i,w['n'],src(w['n']))
        h+='</div>'
    h+=ps[ps.index("<script>document.querySelectorAll"):ps.index("</script>'''\n    open")]+'</script>'
    open('gs/rec3.html','w').write(h)
