import sys,re,os,html,base64,io,zipfile
sys.path[:0]=['scr','/home/user/CMS/유형문제집/도구']
from lxml import etree; from PIL import Image
import hwp2latex
from data83 import D
from rec import out as REC
H='{http://www.hancom.co.kr/hwpml/2011/paragraph}'; HC='{http://www.hancom.co.kr/hwpml/2011/core}'
UN=['','다항식의 연산','항등식과 나머지정리','인수분해와 복소수','이차방정식','이차함수','여러 가지 방정식','일이차부등식','연립부등식','순열과 조합']
def mat(e):
    return [float(e.get(f'e{i}')) for i in range(1,7)]
def mul(a,b): return [a[0]*b[0]+a[1]*b[3],a[0]*b[1]+a[1]*b[4],a[0]*b[2]+a[1]*b[5]+a[2],a[3]*b[0]+a[4]*b[3],a[3]*b[1]+a[4]*b[4],a[3]*b[2]+a[4]*b[5]+a[5]]
ME=' marker-end="url(#a)"'; MS=' marker-start="url(#a)"'
KW='over|sqrt|root|times|circ|rm|bar|it|leq|geq|therefore|alpha|beta|cdots|left|right|cases|overline|angle|ne|le|ge|gamma|pm|plusminus|omega|triangle|cdot|div|mm'
def pre(s):
    s=re.sub(r'\b(OVER|SQRT|ROOT|TIMES|CIRC|RM|BAR|IT|LEQ|GEQ|THEREFORE|ALPHA|BETA|LEFT|RIGHT|CASES|OVERLINE|ANGLE|Rm|Over|Left|Right|Sqrt)\b',lambda m:m[1].lower(),s)
    s=re.sub(r'(\d)(over|OVER|sqrt|SQRT|root|times|TIMES|le|ge|leq|geq|LEQ|GEQ|alpha|beta)(?![a-z])',lambda m:m[1]+' '+m[2].lower()+' ',s)
    s=re.sub(r'(\d|\b)(over|sqrt|root|times|rm|SQRT|OVER)(\d)',lambda m:m[1]+' '+m[2].lower()+' '+m[3],s)
    s=re.sub(r'\broot\b','sqrt',s); s=re.sub(r'\b[cC][iI][rR][cC]\b','∘',s)
    s=re.sub(r'\brm\s+bar\s*(?:\{\s*)?([A-Z]{2})(?:\s*\})?',r'{overline {rm \1}}',s)
    s=re.sub(r'\b(?:bar|overline)\s*\{?\s*(?:rm\s*\{?|it\s*)?\s*([A-Z]{2})\s*\}?(?:\s*\})?',lambda m:(' {overline {rm '+m[1]+'}} ') if m[0].count('{')==m[0].count('}') else m[0],s)
    s=re.sub(r'(LEQ|GEQ|leq|geq)(\d)',lambda m:m[1].lower()+' '+m[2],s); s=re.sub(r'sqrt\s*-\s*(\d)',r'sqrt {-\1}',s)
    s=re.sub(r'\brm\s+bar\s*(?:\{\s*)?([A-Z]{2})(?:\s*\})?',r'{overline {rm \1}}',s); s=re.sub(r'\brm(\s+rm)+','rm',s); s=re.sub(r'\brm\s*(?=\{overline|overline)','',s); s=re.sub(r'\brm\s*(?=-?\s*\d+\s*$)','',s)
    s=re.sub(r'\b(LE|GE)\b',lambda m:m[1].lower(),s); s=re.sub(r'(?<![a-z\\])(le|ge)(?=\d)',r' \1 ',s); s=re.sub(r'(?<=[a-z])(LE|GE)(?=[a-z])',lambda m:' '+m[1].lower()+' ',s)
    s=re.sub(r'\brm([A-Z])\b',r'rm \1',s); return s
def tx(sc):
    if 'sqrt {beta over alpha' in sc: return r'\left(\sqrt{\frac{\beta}{\alpha}}-\sqrt{\frac{\alpha}{\beta}}\right)^2'
    s=pre(re.sub(r'(\d+)\s*over\s*(\w)\s*\^\s*(\d)',r'{\1} over {\2^{\3}}',sc).replace('rm P  IH','rm PIH').replace('LEFT <','〈').replace('RIGHT >','〉')).replace('LEFT <','〈').replace('RIGHT >','〉'); return re.sub(r'\brm\s*(?=\{?\\overline)','',hwp2latex.convert(s)).replace('-EFGH',r'-\mathrm{EFGH}').replace('∘',r'\circ ').replace('〈',r'\langle ').replace('〉',r'\rangle ')
def m(sc): return f'<span class=m data-t="{html.escape(tx(sc))}"></span>'
class R:
    def __init__(s,p):
        s.z=zipfile.ZipFile(p); s.r=etree.fromstring(s.z.read('Contents/section0.xml')); s.I=dict(re.findall(r'<opf:item id="([^"]+)" href="(BinData/[^"]+)"',s.z.read('Contents/content.hpf').decode())); s.G={}; n=0
        for q in s.r.findall(H+'p'):
            e=q.find('.//'+H+'endNote')
            if e is not None: n=int(e.find('.//'+H+'autoNum').get('num'))
            s.G.setdefault(n,[]).append(q)
    def img(s,ref):
        im=Image.open(io.BytesIO(s.z.read(s.I[ref]))).convert('RGB'); im.thumbnail((900,900)); b=io.BytesIO(); im.save(b,'PNG'); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
    def svg(s,c):
        W=int(c.find(H+'sz').get('width')); Q=[]; T=[]; xs=[];ys=[]
        for x in c.iter():
            if any(a.tag in(H+'drawText',H+'tbl') for a in x.iterancestors() if c in list(a.iterancestors())): continue
            t=x.tag.split('}')[1]
            if t not in('line','rect','ellipse','curve','polygon','arc','connectLine'): continue
            ri=x.find(H+'renderingInfo'); M=mat(ri.find(HC+'transMatrix')); L=list(ri)[1:]
            for a,b in zip(L[::2],L[1::2]): M=mul(M,mul(mat(b),mat(a)))
            f=lambda p:(M[0]*p[0]+M[1]*p[1]+M[2],M[3]*p[0]+M[4]*p[1]+M[5])
            g=lambda n:(float(x.find(HC+n).get('x')),float(x.find(HC+n).get('y')))
            ls=x.find(H+'lineShape'); fb=x.find('.//'+HC+'winBrush'); col=fb.get('faceColor') if fb is not None else 'none'; col='none' if col in('none','#FFFFFF') else col
            st=ls.get('style'); w=max(40,int(ls.get('width'))*1.0); at=f'fill="{col}" stroke="{ls.get("color") if st!="NONE" else "none"}" stroke-width="{w}"'+(' stroke-dasharray="180 130"' if st not in('SOLID','NONE') else '')
            pt=lambda P:' '.join('%.0f,%.0f'%p for p in P); arw=ls.get('tailStyle')!='NORMAL'; arh=ls.get('headStyle')!='NORMAL'
            if t=='line': P=[f(g('startPt')),f(g('endPt'))]; Q.append(f'<polyline points="{pt(P)}" {at}{ME if arw else str()}{MS if arh else str()}/>')
            elif t=='polygon': P=[f((float(a.get('x')),float(a.get('y')))) for a in x.findall(HC+'pt')]; Q.append(f'<polyline points="{pt(P)}" {at}/>')
            elif t in('ellipse','arc'):
                import math
                C,A,B=g('center'),g('ax1'),g('ax2'); rng=range(0,(91 if t=='arc' else 361),3)
                P=[f((C[0]+(A[0]-C[0])*math.cos(math.radians(a))+(B[0]-C[0])*math.sin(math.radians(a)),C[1]+(A[1]-C[1])*math.cos(math.radians(a))+(B[1]-C[1])*math.sin(math.radians(a)))) for a in rng]
                if t=='arc' and x.get('type')=='PIE': P=[f(C)]+P+[f(C)]
                if t=='arc': at=at.replace(f'fill="{col}"','fill="none"')
                Q.append(f'<polyline points="{pt(P)}" {at}/>')
            elif t=='curve':
                sg=x.findall(H+'seg'); d=''; P=[]
                for i,a in enumerate(sg):
                    p1=f((float(a.get('x1')),float(a.get('y1')))); p2=f((float(a.get('x2')),float(a.get('y2')))); P.append(p1) if not P else 0; P.append(p2)
                n=len(P); d='M%.0f %.0f'%P[0]
                for i in range(n-1):   # 점을 지나는 부드러운 곡선
                    a,b,c_,e=P[max(0,i-1)],P[i],P[i+1],P[min(n-1,i+2)]
                    d+=' C%.0f %.0f %.0f %.0f %.0f %.0f'%(b[0]+(c_[0]-a[0])/6,b[1]+(c_[1]-a[1])/6,c_[0]-(e[0]-b[0])/6,c_[1]-(e[1]-b[1])/6,*c_)
                Q.append(f'<path d="{d}" {at.replace(col,"none") if col!="none" else at}/>')
            else:
                P=[f(g(f'pt{i}')) for i in range(4)]; dt=x.find(H+'drawText')
                if st!='NONE' or col!='none': Q.append(f'<polygon points="{pt(P)}" {at}/>')
                if dt is not None:
                    h=''.join(s.inl(p) for p in dt.iter(H+'p'))
                    if h.strip(): T.append((sum(p[0] for p in P)/4,sum(p[1] for p in P)/4,h))
            if t!='rect' or st!='NONE': xs+=[p[0] for p in P]; ys+=[p[1] for p in P]
        xs+=[a[0] for a in T]; ys+=[a[1] for a in T]
        if not xs: return ''
        x0,x1,y0,y1=min(xs)-700,max(xs)+700,min(ys)-700,max(ys)+700; k=1/75; w,h=(x1-x0)*k,(y1-y0)*k
        lab=''.join(f'<span class=lb style="left:{(a-x0)*k:.1f}px;top:{(b-y0)*k:.1f}px">{t}</span>' for a,b,t in T)
        return f'<div class=dr style="width:{w:.0f}px;height:{h:.0f}px"><svg width="{w:.0f}" height="{h:.0f}" viewBox="{x0:.0f} {y0:.0f} {x1-x0:.0f} {y1-y0:.0f}"><defs><marker id="a" markerWidth="9" markerHeight="9" refX="6" refY="3" orient="auto-start-reverse"><path d="M0 0L7 3L0 6z"/></marker></defs>{"".join(Q)}</svg>{lab}</div>'
    def inl(s,p):
        o=[]; late=[]
        for r in p.findall(H+'run'):
            for c in r:
                t=c.tag.split('}')[1]
                if t=='t':
                    o.append(html.escape(c.text or ''))
                    for a in c: o.append({'lineBreak':'<br>','tab':'&emsp;'}.get(a.tag.split('}')[1],'')+html.escape(a.tail or ''))
                elif t=='equation': o.append(m(c.find(H+'script').text or ''))
                elif t=='pic': o.append(f'<div class=fig><img src="{s.img(c.find(".//{*}img").get("binaryItemIDRef"))}" style="width:{min(300,int(c.find(H+"sz").get("width"))/75):.0f}px"></div>')
                elif t=='container': (late if c.find(H+'pos') is not None and c.find(H+'pos').get('treatAsChar')=='0' else o).append('<div class=fig>'+s.svg(c)+'</div>')
                elif t=='rect':
                    q=''.join(c.itertext()); o.append('<span class=nb>보기</span>' if re.sub(r'\s|사각형입니다\.','',q)=='보기' else f'<span class=nb>{"".join(s.inl(a) for a in c.iter(H+"p"))}</span>' if c.find(H+'drawText') is not None and q.strip() else '')
                elif t=='tbl':
                    bo=c.get('colCnt')=='5'; bx=[x for x in c.iter(H+'rect') if x.find(H+'drawText') is not None and x.find(H+'curSz') is not None and not any(a.tag==H+'drawText' for a in x.iterancestors() if a is not c and c in list(a.iterancestors()))]
                    if bx: L=[s.inl(a) for x in bx for a in x.find(H+'drawText').find(H+'subList').findall(H+'p')]
                    else: L=[s.inl(a) for a in c.iter(H+'p')]
                    if c.get('rowCnt')!='4': o.append('<table class=tt>'+''.join('<tr>'+''.join('<td>'+''.join(s.inl(a) for a in tc.iter(H+'p'))+'</td>' for tc in tr.findall(H+'tc'))+'</tr>' for tr in c.findall(H+'tr'))+'</table>')
                    else: o.append('<div class=bx>'+('<b class=bh>보기</b>' if bo else '')+''.join(f'<div>{a}</div>' for a in L if a.strip())+'</div>')
        return ''.join(o+late)
    def item(s,n):
        o=[]; P=s.G[n]
        for i,p in enumerate(P):
            tt=''.join(p.itertext())
            if i and p.find('.//'+H+'container') is not None and re.search('유형|STEP|개념',tt): break
            h=s.inl(p); b='s' if re.match(r'\s*(→)?\s*(&emsp;)?20\d\d년 ',h) else ''
            if h.strip(): o.append(f'<p class="{b}">{h}</p>')
        sl=P[0].find('.//'+H+'endNote').find(H+'subList').findall(H+'p'); a=s.inl(sl[0]); a=re.split('<br>',re.sub(r'^\s*<br>','',a))[0]; a=re.sub(r'^\s*(<br>)?\s*\[?정답\]?\s*','',a.replace('󰂼','')).strip()
        return ''.join(o),a
if __name__=='__main__':
    A={};B={}
    for u in range(1,10): A[u]=R(f'../skc/out/{u:02d}.hwpx'); B[u]=R(f'out85/{u:02d}.hwpx')
    h='''<!doctype html><meta charset=utf8><title>바꾼 문제와 원래 문제</title><link rel=stylesheet href=katex/katex.min.css><script src=katex/katex.min.js></script><style>
@font-face{font-family:N;src:url(R.ttf)}@font-face{font-family:N;font-weight:700;src:url(B.ttf)}
body{font:11.6px/1.7 N;color:#222;margin:0;word-break:keep-all}h1{font-size:19px;margin:0 0 5px}.i0{margin:0 0 10px;font-size:12px}
h2{font-size:15px;margin:14px 0 7px;padding-bottom:3px;border-bottom:2px solid #2a4d8f;color:#2a4d8f;break-after:avoid}
.i{border:1px solid #aaa;border-radius:7px;margin:0 0 10px;break-inside:avoid;overflow:hidden}.h{background:#e9eef8;padding:3px 12px;font-size:13px;font-weight:700}.h span{font-weight:400;font-size:11px;color:#555;margin-left:8px}
.g{display:grid;grid-template-columns:1fr 1fr}.g>div{padding:7px 12px 6px;min-width:0}.g>div+div{border-left:1px solid #bbb}.k{font-weight:700;font-size:11.5px;color:#666}.k.n{color:#2a4d8f}.k span{font-weight:400;color:#555;margin-left:5px}
p{margin:0 0 2px}p.s{font-size:10.5px;color:#666}.a{font-weight:700;margin-top:4px}.fig{text-align:center;margin:4px 0}.dr{position:relative;display:inline-block}.dr svg{position:absolute;left:0;top:0;overflow:visible}.lb{position:absolute;transform:translate(-50%,-50%);white-space:nowrap;line-height:1.1;font-size:10px}
.bx{border:1px solid #888;padding:4px 9px;margin:4px 0}.bx div{padding-left:1.6em;text-indent:-1.6em}.bx *{text-indent:0}.bx>div{text-indent:-1.6em}.bh{display:block;text-align:center;font-size:10.5px;color:#555}.nb{border:1px solid #888;font-size:10px;padding:0 4px;margin:0 2px}
.nt{color:#b3261e;font-size:10.8px;margin-top:3px}.tt{border-collapse:collapse;margin:4px auto}.tt td{border:1px solid #999;padding:1px 8px;text-align:center}.katex{font-size:1.05em}</style>
<h1>SKYMATH 공통수학1 · 바꾼 53문제와 원래 문제</h1><p class=i0>왼쪽이 원래 문제, 오른쪽이 내신 시험지에서 가져와 바꾼 문제입니다. 번호는 바꾸기 전 번호이고, 가우스 기호 문제를 지워 번호가 달라진 것은 새 번호를 함께 적었습니다. STEP 2 문제는 바꾸지 않아 이 목록에 없습니다.</p>'''
    u0=0; only=sys.argv[1:] 
    NT={'1-42':'시험지 글의 ‘실수’를 뺐습니다. 조건에 맞는 실수가 없기 때문입니다.','1-59':'후보로 보여 드린 성문고 19번이 아닙니다. 그 문제는 조건에 맞는 직육면체가 없어 바꿨습니다.','2-30':'시험지의 지수를 바꿨습니다.'}
    S2={1:(33,37),2:(24,35),3:(48,59),4:(37,48),5:(36,46),6:(39,52),7:(35,46),8:(34,44),9:(46,60)}
    REC=[x for x in REC if not S2[x[0]][0]<=x[1]<=S2[x[0]][1]]; print(len(REC),[(x[0],x[1]) for x in REC])
    for u,n,k,src,_ in REC:
        if only and f'{u}-{n}' not in only: continue
        if u!=u0: u0=u; h+=f'<h2>{u}단원 {UN[u]} · {sum(1 for x in REC if x[0]==u)}문제</h2>'
        a,x=A[u].item(n); b,y=B[u].item(k)
        h+=f'<div class=i><div class=h>{u}단원 {n}번'+(f'<span>새 번호 {k}번</span>' if k!=n else '')+f'</div><div class=g><div><div class=k>원래 문제</div>{a}<div class=a>답 {x}</div>{'<div class=nt>원래 한글 파일에도 그림이 없습니다.</div>' if (u,n)==(4,36) else ''}</div><div><div class="k n">바꾼 문제<span>{src}</span></div>{b}<div class=a>답 {y}</div>{'<div class=nt>'+NT[f'{u}-{n}']+'</div>' if f'{u}-{n}' in NT else ''}</div></div></div>'
    h+='''<script>document.querySelectorAll('.m').forEach(e=>{try{katex.render(e.dataset.t,e,{throwOnError:true,strict:false})}catch(x){e.textContent='⟦'+e.dataset.t+'⟧';e.style.color='red';document.title+='!'}})</script>'''
    open('gs/pair.html','w').write(h)
