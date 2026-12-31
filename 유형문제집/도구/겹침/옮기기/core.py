import sys,os,re,copy,json,struct,zipfile
S='/tmp/claude-0/s/143653487657/scratchpad/'; os.chdir(S+'ns'); sys.path[:0]=['scr','../f3/scr','/home/user/CMS/유형문제집/도구']
from lxml import etree
from lay import Lay,H,HH
HC='{http://www.hancom.co.kr/hwpml/2011/core}'
BS={u:(S+'f1/out01.hwpx' if u==1 else S+f'ns/out89/{u:02d}.hwpx') for u in range(1,11)}
COL=86173; BL=1600
top=lambda p,tag:[x for x in p.iter(tag) if not any(a.tag==H+'endNote' for a in x.iterancestors())]
def blank(p):
    return not ''.join((x.text or '')+''.join(c.tail or '' for c in x) for x in top(p,H+'t')).strip() and not any(top(p,t) for t in(H+'equation',H+'pic',H+'tbl',H+'rect',H+'container',H+'endNote',H+'ctrl'))
isbrk=lambda p:'1' in(p.get('pageBreak'),p.get('columnBreak'))
def headp(p):
    s=''.join(p.itertext()); return bool(top(p,H+'container')) and p.find('.//'+H+'endNote') is None and any(''.join(x.itertext()).strip() in('유형','개념') or 'STEP' in ''.join(x.itertext()) for x in top(p,H+'rect'))
def split(P):
    tail=next((k for k in range(1,len(P)) if isbrk(P[k]) or headp(P[k])),len(P)); b=max(k for k in range(tail) if not blank(P[k]))+1
    return P[:b],P[b:tail],P[tail:]
class U:
    def __init__(s,u,path=None):
        s.u=u; z=zipfile.ZipFile(path or BS[u]); s.INF=z.infolist(); s.F={i.filename:z.read(i.filename) for i in s.INF}
        s.root=etree.fromstring(s.F['Contents/section0.xml']); s.hdr=etree.fromstring(s.F['Contents/header.xml']); s.L=Lay(s.hdr); s.G={}; n=0; s.pre=[]
        for p in s.root.findall(H+'p'):
            e=p.find('.//'+H+'endNote')
            if e is not None: n=int(e.find('.//'+H+'autoNum').get('num')); assert n not in s.G; s.G[n]=[]
            (s.G[n] if n else s.pre).append(p)
        s.P={n:split(P) for n,P in s.G.items()}; s.hp=s.F['Contents/content.hpf'].decode()
    def h(s,n): return sum(s.L.height(p) for p in s.P[n][0])
    def vp(s,n):
        g=s.G[n][0].find(H+'linesegarray'); return int(g[0].get('vertpos')) if g is not None and len(g) else None
