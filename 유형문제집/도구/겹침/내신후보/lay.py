import sys,re,zipfile; sys.path.insert(0,'scr')
from lxml import etree
H='{http://www.hancom.co.kr/hwpml/2011/paragraph}'; HH='{http://www.hancom.co.kr/hwpml/2011/head}'
CW=29620
class Lay:
    def __init__(s,hdr):
        s.c={}; s.p={}
        for c in hdr.iter(HH+'charPr'):
            h=int(c.get('height')); r=int(c.find(HH+'ratio').get('hangul'))/100; sp=int(c.find(HH+'spacing').get('hangul'))/100
            s.c[c.get('id')]=(h,r,sp)
        for p in hdr.iter(HH+'paraPr'):
            m=next(p.iter(HH+'margin')); g=lambda n:next((int(x.get('value')) for x in m if x.tag.endswith(n)),0)
            ls=next(p.iter(HH+'lineSpacing')); s.p[p.get('id')]=(g('prev'),g('next'),int(ls.get('value')),g('left'),g('intent'),g('right'))
    def cw(s,ch,cid):
        h,r,sp=s.c[cid]; o=ord(ch)
        w=1.0 if o>0x2000 else .5 if ch in ' .,:;()[]\'"!' else .55
        return h*(w*r+sp*(1 if o>0x2000 else 1))
    def lines(s,p,width=CW,shape=None):
        """[(줄 높이)] 어림: 낱말 단위 줄바꿈. shape(el)-> 글자처럼 놓인 개체 폭·높이"""
        toks=[]  # (w,h,kind)  kind: w글자묶음, s빈칸, n줄바꿈
        cur=[0,0]
        def flush():
            if cur[0]: toks.append((cur[0],cur[1],'w')); cur[0]=cur[1]=0
        for r in p.findall(H+'run'):
            cid=r.get('charPrIDRef'); ch=s.c[cid][0]
            for e in r:
                if e.tag==H+'t':
                    def put(t):
                        for x in t or '':
                            if x==' ': flush(); toks.append((s.cw(x,cid),ch,'s'))
                            else: cur[0]+=s.cw(x,cid); cur[1]=max(cur[1],ch)
                    put(e.text)
                    for c in e:
                        if c.tag==H+'lineBreak': flush(); toks.append((0,ch,'n'))
                        if c.tag==H+'tab': flush(); toks.append((1500,ch,'s'))
                        put(c.tail)
                elif e.tag in(H+'equation',H+'pic',H+'tbl',H+'rect',H+'container'):
                    po=e.find(H+'pos')
                    if po is not None and po.get('treatAsChar')=='0': continue
                    z=e.find(H+'sz'); w,h=int(z.get('width')),int(z.get('height'))
                    if e.tag==H+'equation': cur[0]+=w; cur[1]=max(cur[1],h)
                    else: cur[0]+=w; cur[1]=max(cur[1],h)
        flush()
        L=[];x=0;hh=0
        base=max([s.c[r.get('charPrIDRef')][0] for r in p.findall(H+'run')] or [1000])
        for w,h,k in toks:
            if k=='n': L.append(max(hh,base)); x=0; hh=0; continue
            if k=='w' and x and x+w>width: L.append(max(hh,base)); x=0; hh=0
            if k=='s' and x+w>width: continue
            while w>width and k=='w': L.append(max(hh,h)); w-=width; x=0
            x+=w; hh=max(hh,h)
        L.append(max(hh,base)); return L
    def height(s,p,seg=True,width=CW):
        pr=s.p[p.get('paraPrIDRef')]; g=p.find(H+'linesegarray')
        if seg and g is not None and len(g): return pr[0]+pr[1]+sum(int(a.get('vertsize'))+int(a.get('spacing')) for a in g)
        base=max([s.c[r.get('charPrIDRef')][0] for r in p.findall(H+'run')] or [1000])
        return pr[0]+pr[1]+sum(h+int(base*(pr[2]-100)/100) for h in s.lines(p,width))
if __name__=='__main__':
    from collections import Counter
    for u in range(1,10):
        z=zipfile.ZipFile(f'../skc/out/{u:02d}.hwpx'); L=Lay(etree.fromstring(z.read('Contents/header.xml'))); r=etree.fromstring(z.read('Contents/section0.xml')); C=Counter(); d=0;D=0;ex=[]
        for p in r.findall(H+'p'):
            g=p.find(H+'linesegarray')
            if g is None or len(g)<1 or not ''.join(p.itertext()).strip() or p.find('.//'+H+'container') is not None: continue
            a=len(L.lines(p)); C[a-len(g)]+=1
            h1=L.height(p); h2=L.height(p,False); D+=h1; d+=h2
            if abs(a-len(g))>1: ex.append((a,len(g),''.join(p.itertext())[:50].replace('\n','')))
        print(u,dict(C),round(d/D,3),ex[:2])
